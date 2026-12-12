const {chromium}=require('playwright');const {prep,BASE}=require('./lib');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1400,height:950}});const err=await prep(p);
for(const h of ['#shelter-b105','#shelter-b814-rshed-h30','#cars-3']){await p.goto(BASE+h);await p.waitForTimeout(2500);
await p.evaluate(()=>{const f=document.getElementById('flood');f.value='1.0';f.dispatchEvent(new Event('input',{bubbles:true}))});await p.waitForTimeout(1500);
await (await p.$('#viewer')).screenshot({path:'shots/water-'+h.replace(/[^a-z0-9]/g,'').slice(0,14)+'.png'})}
console.log(err);await b.close()})();
