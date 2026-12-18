"""Regenerate the public portfolio pages using only Python's standard library."""
from pathlib import Path
from html import escape
root = Path(__file__).parent
repo = 'https://github.com/MoAmine-ui/MoAmine-ui.github.io/'
pages = dict(index='Home',game='Pygame',line='Production line',monitor='Grafana',versions='Versions',homework='Homework',docs='Docs')
branches = ['game-baseline','v1-double-speed','v2-background-colour','v3-year-2026']
names = ['Original','Double speed','Blue roadside','2026 title']
notes = ['Three lives, two lanes and an opponent that accelerates every ten points.',
         'The enemy starts at six pixels per frame instead of three. The speed increase still comes every ten points.',
         'The roadside changes from green to blue. The movement and scoring rules stay the same.',
         'The title screen adds the year 2026. The baseline speed and colours remain unchanged.']

def page(key,title,content,version=0):
    links=''.join(f'<a href="{k}.html" class="{"active" if key==k else ""}">{name}</a>' for k,name in pages.items())
    file='game'+str(version) if version else key
    (root/(file+'.html')).write_text(f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · Mohamed Amin Ben Ameur</title>
<link rel="stylesheet" href="style.css"><link rel="stylesheet" href="site.css"></head>
<body data-version="{version}"><header><nav><a class="brand" href="index.html">AL<span>.</span></a>{links}</nav></header>
<main>{content}</main><footer>Mohamed Amin Ben Ameur &nbsp; / &nbsp; Applied Mechatronics · SRH Berlin &nbsp; · &nbsp; 2026 &nbsp; <a href="{repo}">GitHub ↗</a></footer></body></html>""",encoding='utf8')

def play(i):
    return 'game'+(str(i) if i else '')+'.html'

def buttons(i):
    return ''.join(f'<a class="{"selected" if i==n else ""}" href="{play(n)}">{name}</a>' for n,name in enumerate(names))

weeks=[
 ('01','Project portfolio','Explore two projects and their source files.','index.html#projects'),
 ('02','Game versions','Compare independent changes to the same Pygame baseline.','versions.html'),
 ('04','Golden Pen merge','Inspect a resolved Git conflict and the separate pancake exercise.','homework.html#merge'),
 ('05','Grafana dashboard','Replay the timed fault and inspect the six Grafana panels.','homework.html#monitoring'),
 ('06','Define a product','Follow an ink marker from components to packaging.','homework.html#product')]
weeklinks=''.join(f'<a class="week" href="{url}"><small>WEEK {num}</small><strong>{name}</strong><span>{desc}</span><b>↗</b></a>' for num,name,desc,url in weeks)
road="""<div class="road" aria-hidden="true"><div class="asphalt"></div><img src="original/car.png" alt=""><img src="original/otherCar.png" alt=""></div>"""
page('index','Advanced Programming',f"""
<div class="hero"><div><small>SRH BERLIN &nbsp; / &nbsp; APPLIED MECHATRONICS &nbsp; / &nbsp; 2026</small>
<h1>Advanced<br>Programming<span>.</span></h1>
<p>I'm Mohamed Amin Ben Ameur. I study how code controls moving systems, from a two-lane driving game to a four-stream assembly line.</p>
<div class="actions"><a class="cta" href="game.html">Play the car game ↗</a><a href="line.html">Run the production line →</a></div></div>
<div class="drawing"><img src="marker.svg" alt="Exploded drawing of the four marker components"><small>FIG. 01 &nbsp; / &nbsp; INK MARKER</small></div></div>
<section id="projects"><small>01 / PRACTICAL WORK</small><h2>Featured projects</h2><div class="duo">
<a class="project" id="game" href="game.html">{road}<article><small>PYTHON &nbsp; / &nbsp; PYGAME</small><h3>Two-lane car game ↗</h3>Dodge traffic, beat your best score and try three variations.</article></a>
<a class="project" id="line" href="line.html"><div class="preview"><img src="evidence/hmi.png" alt="Python operator controls"></div><article><small>AUTOMATION &nbsp; / &nbsp; PYTHON</small><h3>Ink marker production line ↗</h3>Start the conveyors, simulate a fault and inspect the batch.</article></a></div></section>
<section id="homework"><small>02 / COURSEWORK</small><h2>Weekly assignments</h2>{weeklinks}</section>
<section><h2>About this portfolio</h2><p>My Advanced Programming coursework brings together object-oriented Python, version control and industrial monitoring. The <a href="docs.html">engineering notes</a> include the test records, source downloads, references and AI disclosure.</p></section>
<script>const routes={{'#game':'game.html','#line':'line.html','#git':'homework.html#merge','#docs':'docs.html'}};if(routes[location.hash])location.replace(routes[location.hash])</script>""")
for i,b in enumerate(branches):
    source='game.py' if not i else f'version{i}.py'
    page('game',names[i],f"""
<section class="gameview"><div><small>PYGAME / BUILD 0{i}</small><h1>Two-lane<br>car game<span>.</span></h1>
<div class="tabs">{buttons(i)}</div><h3>{names[i]}</h3><p>{notes[i]}</p>
<p>Switch lanes with <kbd>←</kbd> <kbd>→</kbd> or A and D. Press Space to start, P to pause and R after game over. On a phone, use the buttons under the road.</p>
<p class="fine">This browser edition uses JavaScript and the supplied PNGs. Download the Python game for the native Pygame experience.</p>
<div class="actions"><a href="{repo}blob/{b}/game.py">Python source ↗</a><a href="{repo}archive/refs/heads/{b}.zip">Download game ZIP ↓</a></div></div>
<div class="arcade"><div id="summary" aria-live="polite"></div><canvas width="600" height="800" aria-label="Two-lane driving game"></canvas>
<div class="pad"><button data-lane="0">← Left</button><button id="action">Start game</button><button data-lane="1">Right →</button></div></div></section>
<section><small>GAMEPLAY / RULES</small><h2>How it works</h2><div class="grid"><article><h3>Traffic</h3>Each opponent appears above the road in a random lane. Pass it safely for one point.</article><article><h3>Difficulty</h3>Every ten points adds two pixels per simulation step. The game runs at 60 steps per second.</article><article><h3>Game over</h3>Three collisions end the run. The browser remembers the best score per version when storage is available.</article></div></section>
<section><h2>Inside the Python project</h2><p><b>PlayerCar</b> snaps between lanes. <b>EnemyCar</b> moves and respawns. <b>Road</b> draws the markings. <b>ScoreBoard</b> tracks score and lives. <b>Game</b> handles input, collisions and restart.</p>
<p>Extract the <a href="{repo}archive/refs/heads/main.zip">complete project</a>. Keep the original folder beside the Python files. In PowerShell, run</p>
<pre>python -m pip install pygame==2.6.1
python {source}</pre><p>The supplied README credits <strong>Mohamed Amine Ben Ameur</strong>. The working copy corrects asset paths and restart behaviour. <a href="versions.html">Compare all builds →</a></p></section><script src="play.js"></script>""",i)

cards=''.join(f"""<article><img src="evidence/{b}.png" alt="{name} Pygame capture"><h3>{name}</h3>{notes[i]}
<a href="{play(i)}">Play this build →</a><a href="{repo}blob/{b}/game.py">Python source ↗</a><a href="{repo}tree/{b}">Branch ↗</a><a href="{repo}commits/{b}">Commit history ↗</a></article>""" for i,(name,b) in enumerate(zip(names,branches)))
page('versions','Version control',f"""<section><small>WEEK 02 / GIT</small><h1>Four builds<span>.</span></h1><p>Each variation starts from the same corrected game. Select a build to play it or inspect its independent history.</p><div class="grid">{cards}</div></section><section><h2>Branch history</h2><pre>{escape((root/'evidence/history.txt').read_text(encoding='utf8'))}</pre></section>""")
panel=(root/'panel.html').read_text(encoding='utf8').replace('<div class="plant">','<div class="factory"><canvas width="940" height="278" id="machine" aria-label="Animated component feeds, quality checks, assembly and packaging"></canvas></div><div class="plant">')
page('line','Ink marker production line',panel+"""<section><h2>Try a blocked feed</h2><p>Set Reservoir defects to 100%, select Reset &amp; apply and start. Watch the other buffers fill. Restore Reservoir to 9% and reset to resume normal operation. A fault requires Clear fault before Start.</p><p><a href="docs.html">Run the local Python backend →</a> &nbsp; <a href="monitor.html">Replay the Grafana test →</a></p></section><script src="factory.js"></script><script src="app.js"></script>""")
page('homework','Weekly homework',f"""<section><small>ADVANCED PROGRAMMING / 2026</small><h1>Coursework<span>.</span></h1>{weeklinks}</section>
<section id="merge"><small>WEEK 04</small><h2>Golden Pen · practice merge</h2><p>The course schedule names the exercise. Its full instructions remain unconfirmed. In this practice run, pen-finish changed the finish and pen-qc added an ink flow test on the same line. Resolving the conflict kept both changes.</p>
<pre>pen-finish  →  gold finish   ┐
                             ├─ 7ec476e  Gold finish + ink flow test
pen-qc      →  ink flow test ┘</pre><a href="{repo}commit/7ec476e">Inspect the merge ↗</a>
<h3>Pancake recipe</h3><p>The master branch added chocolate chips. A vegan branch replaced milk and egg. After merging, the deleted recipe was recovered with <code>git restore pancakes.txt</code>.</p><a href="{repo}commit/01dc8fc">Recipe merge ↗</a> · <a href="{repo}blob/main/pancakes.txt">Final recipe ↗</a></section>
<section id="monitoring"><small>WEEK 05</small><h2>Industrial monitoring</h2><p>Python samples the line once per second. InfluxDB stores the measurements. Grafana queries them with Flux for six panels covering temperature, machine state, finished units, production and rejects, OEE and time by state.</p><p>The live Windows test returned all eleven fields and six Grafana queries. <a href="monitor.html">Replay the recorded batch →</a></p><a href="{repo}blob/main/monitoring/marker.json">Dashboard JSON ↗</a> · <a href="docs.html">Setup guide →</a></section>
<section id="product"><small>WEEK 06</small><h2>Define a product</h2><div class="duo"><img src="marker.svg" alt="Marker assembly drawing"><p>The barrel houses the ink reservoir. The porous tip draws ink by capillary action, and the cap limits drying. Independent queues preserve accepted parts while a faulty part is replaced. Final inspection rejects uneven ink flow, tip misalignment and loose caps before packaging.<br><br><a href="line.html">Open the production line →</a></p></div></section>""")
page('docs','Engineering notes',f"""<section><small>TECHNICAL DOCUMENTATION</small><h1>Engineering notes<span>.</span></h1><div class="actions"><a class="cta" href="{repo}archive/refs/heads/main.zip">Download Python project ↓</a><a href="{repo}">Repository ↗</a></div>
<h2>Local Python HMI</h2><p>Extract the archive, open PowerShell in the folder containing server.py and run these commands. The backend uses the Python standard library.</p><pre>python -m unittest -v
python server.py</pre><p>Open http://127.0.0.1:8765/ and check for the Python label. The public browser demo uses a separate JavaScript simulation.</p><img class="shot" src="evidence/hmi.png" alt="Captured Python HMI during a marker batch"></section>
<section><h2>Efficiency and traceability</h2><p>Availability divides running seconds by planned seconds, including stops after Start. Performance compares assemblies to one per running second. Quality divides packed units by assemblies. Multiplying the three gives OEE. The seeded acceptance run packed 40 markers in 52 seconds for 76.92% OEE.</p><p>Export the trace before Reset. Each marker references its four part records. The batch UUID keeps serials distinct across runs.</p>
<h2>InfluxDB and Grafana</h2><p>The Windows lab ran InfluxDB 2.7.11 and Grafana 11.0.0 on loopback. Run <code>python run_windows.py</code> from the extracted source, then <code>python verify_live.py</code> in a second terminal. <a href="monitor.html">Review the six verified panels</a> or open the <a href="{repo}blob/main/README.md">Windows guide</a>. Docker Compose is a separate, untested launch option.</p><a href="{repo}blob/main/PROJECT_STATUS.md">Test evidence and limitations ↗</a></section>
<section><h2>Sources and credits</h2><p><a href="https://advancedprogrammingsrh.github.io/production-line.html">SRH production line</a> · <a href="https://advancedprogrammingsrh.github.io/version-control.html">Git lesson</a> · <a href="https://hamza25aamir-sudo.github.io/hamza25aamir.github.io/index.html">Hamza Aamir’s portfolio</a></p><p>Codex generated the simulation, website, browser adaptation, tests and documentation. The supplied Pygame README credits Mohamed Amine Ben Ameur. Original files remain available in <a href="{repo}tree/main/original">the archive</a>.</p></section>""")


# Preserve a portable view of the measured batch. The browser never receives a token.
import csv, json
with (root/'evidence/marker-run.csv').open() as stream:
    samples=list(csv.DictReader(stream))
page('monitor','Grafana evidence',f"""
<section><small>WEEK 05 / 18 DEC 2026 / RECORDED DATA</small><h1>Inside a fault<span>.</span></h1>
<p>Python sent eleven fields to InfluxDB. Grafana read the same batch through six panels. Replay the 67 measured samples from this run. The public page has no connection to the local database.</p>
<div class="console"><div class="row"><strong id="phase" aria-live="polite"></strong><span id="clock"></span></div>
<svg viewBox="0 0 650 135" width="100%" role="img" aria-label="Temperature drops during the jam, then recovers. The packed count pauses at eight."><g id="plot"></g><line id="cursor" y1="0" y2="135" stroke="white" stroke-width="2"/></svg>
<div class="row"><button id="playback">Play</button><button id="incident">Jump to fault</button><input id="seek" type="range" min="0" max="{len(samples)-1}" value="0" aria-label="Sample" style="flex:1;min-width:100px"></div>
<div class="row"><strong style="color:#ffb18e" id="degrees"></strong><strong style="color:#85e1c7" id="total"></strong><strong id="eff"></strong></div></div>
<h2>What changed?</h2><p>The jam held output at eight markers for eight sampled seconds. Clearing the fault returned the machine to Standby. After restart the line reached 40 good markers in 63 planned seconds. The no-stop comparison took 52 seconds. OEE fell from 76.92% to 63.49%.</p>
<a href="evidence/grafana.png"><img src="evidence/grafana.png" alt="Grafana capture showing 40 finished markers, 63.5% OEE and eight downtime samples"></a>
<p>The pie chart counts snapshots across the full recording. It includes idle samples before and after the batch. The last production tick changes the state to Standby before sampling, so 51 Productive samples correspond to 52 running ticks.</p>
<div class="actions"><a href="evidence/marker-run.csv" download>Download the measurements ↓</a><a href="evidence/grafana-results.json">Grafana query results</a><a href="evidence/fault.png">HMI alarm capture</a><a href="docs.html">Run locally →</a></div></section>
<script id="measured" type="application/json">{json.dumps(samples)}</script><script src="replay.js"></script>""")
