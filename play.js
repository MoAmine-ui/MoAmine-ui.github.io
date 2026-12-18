// Browser adaptation of the supplied Pygame game. One simulation step = 1/60 s.
const canvas=document.querySelector('canvas'), ctx=canvas.getContext('2d')
const cars=['car','otherCar'].map(name=>{const img=new Image();img.src='original/'+name+'.png';return img})
const version=Number(document.body.dataset.version)
const action=document.querySelector('#action'),summary=document.querySelector('#summary')
let state='ready',lane=1,rival=0,y=-200,score=0,lives=3,best=0,steps=0,last=0,elapsed=0
try{best=Number(localStorage.getItem('road-best-'+version))||0}catch{}
const x=l=>l?375:225
const speed=()=> (version===1?6:3)+2*Math.floor(score/10)
function spawn(){y=-200;rival=Math.random()<.5?0:1}
function status(){
 action.textContent={ready:'Start game',playing:'Pause',paused:'Resume',over:'Restart'}[state]
 summary.textContent='Score '+score+'   ·   Best '+best+'   ·   Lives '+lives+'   ·   Speed '+speed()
}
function toggle(){
 if(state==='playing')state='paused'
 else{
  if(state!=='paused'){score=steps=0;lives=3;lane=1;spawn()}
  state='playing';last=performance.now();elapsed=0
 }
 status()
}
function move(n){if(state==='playing')lane=n}
action.onclick=toggle
for(const b of document.querySelectorAll('[data-lane]'))b.onclick=()=>move(+b.dataset.lane)
window.addEventListener('keydown',e=>{
 if(e.altKey||e.ctrlKey||e.metaKey)return
 const k=e.key.toLowerCase()
 if(!['arrowleft','arrowright','a','d',' ','r','p'].includes(k))return
 if(k===' '&&e.target.tagName==='BUTTON')return
 e.preventDefault();if(e.repeat)return
 if(k==='a'||k==='arrowleft')move(0)
 else if(k==='d'||k==='arrowright')move(1)
 else if(k===' '||k==='p'||(k==='r'&&state==='over'))toggle()
})
document.addEventListener('visibilitychange',()=>{if(document.hidden&&state==='playing')toggle()})
function tick(){
 steps+=speed();y+=speed()
 if(rival===lane&&Math.abs(y-640)<150){
  lives--;spawn();if(!lives)state='over';status()
 }else if(y>878){
  score++;best=Math.max(score,best)
  try{localStorage.setItem('road-best-'+version,best)}catch{}
  spawn();status()
 }
}
function rect(c,x,y,w,h){ctx.fillStyle=c;ctx.fillRect(x,y,w,h)}
function car(i,l,t){if(!cars[i].naturalWidth)return;ctx.save();ctx.translate(x(l),t);ctx.rotate(Math.PI/2);ctx.drawImage(cars[i],-78,-40.5);ctx.restore()}
function label(s,y,size){ctx.font='bold '+size+'px Arial';ctx.fillStyle='white';ctx.textAlign='center';ctx.fillText(s,300,y)}
function frame(now){
 elapsed+=Math.min(100,now-last);last=now
 while(elapsed>=1000/60){if(state==='playing')tick();elapsed-=1000/60}
 rect(version===2?'#1455b4':'#23834e',0,0,600,800)
 rect('#364450',113,0,374,800)
 for(const i of [127,466])rect('#f9faf2',i,0,7,800)
 for(let t=steps%100-100;t<800;t+=100)rect('#efeee1',296,t,8,52)
 car(0,lane,640);car(1,rival,state==='ready'?146:y)
 if(state!=='playing'){
  rect('#0c1a28ee',26,275,548,184)
  label(state==='ready'?"AMINE'S CAR GAME"+(version===3?' 2026':''):state==='paused'?'PAUSED':'GAME OVER',350,36)
  label(state==='over'?'Score '+score+'   /   R to restart':'Space or tap '+action.textContent,405,25)
 }
 requestAnimationFrame(frame)
}
status();requestAnimationFrame(frame)
