const el=id=>document.getElementById(id)
const data=JSON.parse(el('measured').textContent), slider=el('seek')
const fault=data.findIndex(r=>r.state==='Unscheduled Downtime')
const x=i=>5+640*i/(data.length-1)
const line=(key,max,color)=>'<polyline fill="none" stroke="'+color+'" stroke-width="3" points="'+data.map((r,i)=>x(i)+','+(128-120*r[key]/max)).join(' ')+'"/>'
el('plot').innerHTML='<rect x="'+x(fault)+'" y="0" width="'+(x(fault+8)-x(fault))+'" height="135" fill="#aa4343" opacity=".6"/>'+line('temperature',70,'#ffb18e')+line('finished',40,'#85e1c7')
let timer
function render(){
 const i=+slider.value,r=data[i]
 el('phase').textContent=r.state
 el('clock').textContent=r._time.slice(11,19)+' UTC · '+(i+1)+' / '+data.length
 for(const k of ['x1','x2'])el('cursor').setAttribute(k,x(i))
 el('degrees').textContent=r.temperature+' °C'
 el('total').textContent=r.finished+' packed'
 el('eff').textContent='OEE '+(100*r.oee).toFixed(2)+'%'
}
function pause(){clearInterval(timer);timer=null;el('playback').textContent='Play'}
slider.oninput=render
el('incident').onclick=()=>{pause();slider.value=fault;render()}
el('playback').onclick=()=>{
 if(timer)return pause()
 if(+slider.value===data.length-1)slider.value=0
 render();el('playback').textContent='Pause'
 timer=setInterval(()=>{slider.value=+slider.value+1;render();if(+slider.value===data.length-1)pause()},1000)
}
render()
