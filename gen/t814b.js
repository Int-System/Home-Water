const {chromium}=require('playwright');const {prep,BASE}=require('./lib');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1400,height:950}});const err=await prep(p,{all:1});
await p.goto(BASE+'#shelter-b105');await p.waitForTimeout(2000);
const st=()=>p.evaluate(()=>({hash:location.hash,kpi:[...document.querySelectorAll('.kpi .k-v')].map(e=>e.textContent).join(' | '),ks:document.getElementById('spec-ramp').parentNode.querySelector('.k-s').textContent}));
for(const f of ['b814','b105','b814']){await p.evaluate(f=>document.querySelector('[data-sform='+f+']').click(),f);await p.waitForTimeout(700);console.log(f,JSON.stringify(await st()))}
await p.evaluate(()=>document.querySelector('[data-h="40"]').click());await p.waitForTimeout(500);console.log('h40',JSON.stringify(await st()));
console.log(err);await b.close()})();
