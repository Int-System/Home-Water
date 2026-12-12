const {chromium}=require('playwright');const {prep,BASE}=require('./lib');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1400,height:950}});const err=await prep(p,{all:1});
await p.goto(BASE+'#shelter-b814-rshed-pfl-h30');await p.waitForTimeout(2500);await (await p.$('#viewer')).screenshot({path:'shots/fl-still.png'});
await p.click('#tab-plan');await p.waitForTimeout(700);await (await p.$('#plan')).screenshot({path:'shots/fl-plan.png'});console.log(err);await b.close()})();
