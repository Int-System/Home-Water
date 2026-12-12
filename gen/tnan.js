const {chromium}=require('playwright');const {BASE}=require('./lib');const lib=require('./lib');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1366,height:900}});const err=await lib.prep(p);let last='';
p.on('console',m=>{if(m.type()==='error')console.log('ERR at',last,m.text().slice(0,80))});
await p.goto(BASE);await p.waitForTimeout(2000);
for(const h of ['#shelter-b105','#shelter-b814-rshed-h30','#shelter-b814-rshed-nc-h30','#shelter-b105-rshed-h30','#shelter-big1','#shelter-b814-rshed-h30','#shelter-gable','#cars-3','#shelter-b814-rshed-h30','#shelter-b135-psl']){last=h;await p.evaluate(h=>{location.hash=h},h);await p.waitForTimeout(900)}
await b.close()})();
