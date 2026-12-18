const {chromium}=require('playwright'),assert=require('assert');
(async()=>{let b=await chromium.launch({channel:'chrome',headless:true});try{
for(let url of process.argv.slice(2)){
let p=await b.newPage({viewport:{width:1360,height:1000}});p.on('pageerror',e=>console.log(e));let res=await p.goto(url.endsWith('/')?url+'line.html':url);console.log(url,res.status());p.setDefaultTimeout(5000)
let click=async c=>p.click('[data-c="'+c+'"]'), state=async t=>p.waitForFunction(t=>document.querySelector('#state').textContent===t,t)
await p.fill('#target','12');await click('reset');await click('start');await state('Productive');await p.waitForTimeout(3300)
await p.locator('.console').screenshot({path:url.includes('8765')?'hmi.png':'demo.png'})
await click('fault');await state('Unscheduled Downtime');await click('start');await p.waitForTimeout(1200);await state('Unscheduled Downtime');await click('clear');await state('Standby');await click('start');await state('Productive');await click('stop');await state('Standby')
for(let width of [390,768,1360]){await p.setViewportSize({width,height:900});assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));assert(await p.evaluate(()=>[...document.querySelectorAll('a[href^="#"]')].every(a=>document.querySelector(a.hash))&&[...document.images].every(i=>i.naturalWidth)))}
await p.evaluate(()=>scrollTo(0,0));await p.screenshot({path:'portfolio.png'});console.log('PASS controls, anchors, images and widths 390/768/1360');await p.close()
}}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1})

