const {chromium}=require('playwright');const {prep,BASE}=require('./lib');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1400,height:950}});const err=await prep(p,{all:1});
await p.goto(BASE+'#shelter-b814-rshed-h30');await p.waitForTimeout(2500);
const st=async l=>{await p.waitForTimeout(1500);const r=await p.evaluate(()=>{const i=document.getElementById('still');return {key:location.hash,w:i.naturalWidth,len:(i.src||'').length,note:document.getElementById('stillNote').textContent.slice(0,80),
 vis:[...document.querySelectorAll('input[data-sopt]')].map(x=>x.dataset.sopt+':'+(x.offsetParent?'shown':'hidden')).join(',')}});console.log(l,JSON.stringify(r))};
await st('start');
await p.evaluate(()=>{const c=document.querySelector('.menu45 input[data-sopt=canopy]');c.click()});await st('canopy off');
await (await p.$('#viewer')).screenshot({path:'shots/nc.png'});
await p.evaluate(()=>{const c=document.querySelector('.menu45 input[data-sopt=canopy]');c.click()});await st('canopy on');
await p.evaluate(()=>document.querySelector('[data-broof=gable]').click());await st('gable roof');
console.log(err);await b.close()})();
