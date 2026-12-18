const {chromium}=require('playwright'),assert=require('node:assert')
;(async()=>{
 const b=await chromium.launch({channel:'chrome'})
 try{
 const p=await b.newPage();p.setDefaultTimeout(4500)
 const base=process.argv[2]||'http://127.0.0.1:8765/'
 const errors=[]
 p.on('pageerror',e=>errors.push(e.message))
 for(const name of ['index','game','game1','game2','game3','line','versions','docs','homework','monitor']){
  const res=await p.goto(base+name+'.html')
  assert.equal(res.status(),200)
  for(const width of [390,768,1360]){
   await p.setViewportSize({width,height:900})
   assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&[...document.images].every(i=>i.naturalWidth)),name+' width '+width)
  }
  if(name.startsWith('game')){
   await p.click('#action');await p.keyboard.press('ArrowLeft')
   await p.waitForTimeout(450)
   assert(await p.evaluate(()=>lane===0&&state==='playing'&&cars.every(c=>c.naturalWidth)&&y> -200&&speed()===(version===1?6:3)))
   await p.click('[data-lane="1"]');await p.keyboard.press('p')
   assert(await p.evaluate(()=>state==='paused'&&lane===1))
   await p.click('#action')
   await p.evaluate(()=>{for(let i=0;i<3;i++){rival=lane;y=620;tick()}})
   assert.equal(await p.textContent('#action'),'Restart')
   await p.keyboard.press('r')
   assert(await p.evaluate(()=>lives===3&&state==='playing'))
  }
  if(name==='monitor'){
   await p.click('#incident')
   assert.equal(await p.textContent('#phase'),'Unscheduled Downtime')
   assert((await p.textContent('#total')).includes('8 packed'))
   await p.click('#playback')
   await p.waitForTimeout(1200)
   assert.equal(await p.textContent('#playback'),'Pause')
  }
  if(name==='line'){
   await p.click('[data-c="reset"]');await p.click('[data-c="start"]')
   await p.waitForFunction(()=>s.components>0)
   await p.click('[data-c="fault"]');await p.waitForFunction(()=>s.state==='Unscheduled Downtime')
   await p.click('[data-c="clear"]');await p.waitForFunction(()=>s.state==='Standby')
  }
  console.log(name,'PASS')
  if(process.env.PROOF&&['index','game','line'].includes(name))await p.screenshot({path:process.env.PROOF+'/'+name+'.png'})
 }
 assert.deepEqual(errors,[])
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
