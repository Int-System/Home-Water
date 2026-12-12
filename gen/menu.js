const {chromium}=require('playwright');const {prep,BASE}=require('./lib');
(async()=>{const b=await chromium.launch();for(const [w,h,n] of [[1400,1100,'d'],[390,844,'m']]){const p=await b.newPage({viewport:{width:w,height:h}});const err=await prep(p);
await p.goto(BASE+'#shelter-b814-rshed-h30');await p.waitForTimeout(2500);
await p.evaluate(()=>{const d=document.querySelector('details[data-m45=blay]');d.open=true});await p.waitForTimeout(400);
await (await p.$('details[data-m45=blay]')).screenshot({path:'shots/menu-'+n+'.png'});console.log(n,await p.evaluate(()=>document.documentElement.scrollWidth),err)}
await b.close()})();
