"""Launch a private loopback-only InfluxDB / Grafana / Python lab. Ctrl+C stops it."""
from pathlib import Path
import json, os, sys, time, subprocess as sp, socket, hashlib, zipfile, shutil
from urllib.request import urlopen, Request

root = Path(__file__).resolve().parent
runtime = Path(os.environ.get('MARKER_RUNTIME',root/'.runtime')).resolve()
runtime.mkdir(exist_ok=True,parents=True)
os.chdir(root)
children = []

def install(name,url,sha,path):
    archive = runtime/(name+'.zip')
    exe = runtime/name/path
    if not archive.exists():
        print('Downloading',name,flush=True)
        sp.run(['curl.exe','-fSL','--retry','2',url,'-o',str(archive)+'.part'],check=True)
        Path(str(archive)+'.part').replace(archive)
    with archive.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=sha:
            raise RuntimeError('Checksum mismatch: '+name)
    if not exe.exists() or not (runtime/(name+'.ready')).exists():
        with zipfile.ZipFile(archive) as z:
            z.extractall(runtime/name)
        (runtime/(name+'.ready')).touch()
    return exe

def start(label,cmd,env,cwd):
    log=(runtime/(label+'.log')).open('ab')
    child=sp.Popen(cmd,cwd=cwd,env=env,stdout=log,stderr=sp.STDOUT)
    children.append(child)
    return child

def wait_for(child,url):
    for _ in range(120):
        if child.poll() is not None:
            raise RuntimeError('Service exited. Inspect local logs in '+str(runtime))
        try:
            with urlopen(url,timeout=2) as r:
                return json.load(r)
        except OSError:
            time.sleep(1)
    raise RuntimeError('No response from '+url)

def main():
    for port in (8086,3000,8765):
        with socket.socket() as sock:
            sock.bind(('127.0.0.1',port))
    if not (root/'.env').exists():
        sp.run([sys.executable,'setup_env.py'],check=True)
    env=os.environ.copy()
    for row in (root/'.env').read_text(encoding='utf-8-sig').splitlines():
        if '=' in row and not row.startswith('#'):
            k,v=row.split('=',1)
            env[k]=v.strip()
    influx=install('influx','https://dl.influxdata.com/influxdb/releases/influxdb2-2.7.11-windows.zip',
        '9946db1ac5f2bd34a416dcc49beabd60079a71aef6728a071afb17f659abd0ab','influxd.exe')
    grafana=install('grafana','https://dl.grafana.com/oss/release/grafana-11.0.0.windows-amd64.zip',
        'd9d6a4492a3cf54b155efc5a7f16881b87e5550b98c3dac8521dfb5473187ae1','grafana-v11.0.0/bin/grafana.exe')
    db=start('influx',[influx,'--http-bind-address=127.0.0.1:8086','--reporting-disabled',
        '--bolt-path='+str(runtime/'influx.bolt'),'--engine-path='+str(runtime/'engine'),
        '--sqlite-path='+str(runtime/'influx.sqlite')],os.environ.copy(),runtime)
    setup='http://127.0.0.1:8086/api/v2/setup'
    if wait_for(db,setup)['allowed']:
        values={k:env['INFLUX_'+v] for k,v in [('username','USER'),('password','PASSWORD'),
                                               ('token','TOKEN'),('org','ORG'),('bucket','BUCKET')]}
        with urlopen(Request(setup,json.dumps(values).encode(),{'Content-Type':'application/json'}),timeout=30) as r:
            print('Initialized database',r.status,flush=True)
    print('InfluxDB ready',flush=True)
    prov=runtime/'provisioning'
    for folder in ('datasources','dashboards','plugins','alerting','notifiers'):
        (prov/folder).mkdir(parents=True,exist_ok=True)
    for path in ('datasources/influx.yaml','dashboards/provider.yaml'):
        data=json.loads((root/'monitoring'/path).read_text())
        if 'datasources' in data:
            data['datasources'][0]['url']='http://127.0.0.1:8086'
        else:
            folder=runtime/'dashboards'
            folder.mkdir(exist_ok=True)
            shutil.copyfile(root/'monitoring/marker.json',folder/'marker.json')
            data['providers'][0]['options']['path']=folder.as_posix()
        (prov/path).write_text(json.dumps(data),encoding='utf8')
    for subdir in ('data','logs','plugins'):
        (runtime/subdir).mkdir(exist_ok=True)
    gfenv=dict(env,GF_SERVER_HTTP_ADDR='127.0.0.1',GF_SECURITY_ADMIN_PASSWORD=env['GRAFANA_PASSWORD'],
               GF_PATHS_DATA=str(runtime/'data'),GF_PATHS_LOGS=str(runtime/'logs'),
               GF_PATHS_PLUGINS=str(runtime/'plugins'),GF_PATHS_PROVISIONING=str(prov),
               GF_ANALYTICS_REPORTING_ENABLED='false',GF_ANALYTICS_CHECK_FOR_UPDATES='false',
               GF_ANALYTICS_CHECK_FOR_PLUGIN_UPDATES='false',GF_NEWS_NEWS_FEED_ENABLED='false')
    gf=start('grafana',[grafana,'server','--homepath',grafana.parents[1]],gfenv,grafana.parents[1])
    print('Grafana',wait_for(gf,'http://127.0.0.1:3000/api/health')['version'],flush=True)
    hmi=start('hmi',[sys.executable,'server.py'],env,root)
    wait_for(hmi,'http://127.0.0.1:8765/api')
    print('HMI http://127.0.0.1:8765/   Grafana http://127.0.0.1:3000/d/marker-line',flush=True)
    while all(p.poll() is None for p in children):
        time.sleep(2)

if __name__=='__main__':
    try: main()
    except KeyboardInterrupt: pass
    finally:
        for p in reversed(children):
            if p.poll() is None: p.terminate()


