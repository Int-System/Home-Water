const {chromium}=require('playwright');const {prep,BASE}=require('./lib');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1400,height:950}});const err=await prep(p,{all:1});
await p.goto(BASE+'#shelter-b814-rshed-h30');await p.waitForTimeout(2500);
const st=()=>p.evaluate(()=>({hash:location.hash,h:document.querySelector('[aria-labelledby=lbl-h] .opt[aria-pressed=true] b')?.textContent,note:document.getElementById('stillNote').textContent.slice(0,90),kpi:[...document.querySelectorAll('.kpi .k-v')].map(e=>e.textContent).join(' | '),hint:document.getElementById('sformHint').textContent.slice(0,120)}));
console.log(JSON.stringify(await st()));
await p.screenshot({path:'shots/b814-over.png'});
for(const t of ['plan','elev','struct','mep']){await p.click('#tab-'+t);await p.waitForTimeout(700);const el=await p.$('#p-'+t);await el.screenshot({path:'shots/b814-'+t+'.png'})}
await p.click('#tab-overview');await p.click('#go3d');await p.waitForTimeout(6000);await (await p.$('#viewer')).screenshot({path:'shots/b814-3d.png'});
// switch to b105 and back: heights
await p.evaluate(()=>document.querySelector('[data-sform=b105]').click());await p.waitForTimeout(800);console.log('to b105',JSON.stringify(await st()));
await p.evaluate(()=>document.querySelector('[data-sform=b814]').click());await p.waitForTimeout(800);console.log('back b814',JSON.stringify(await st()));
console.log('errors',err);await b.close()})();
