// Whole-site check: every still set (from FH_NGRP) on desktop + phone, day image loads, labels present, no errors;
// evening/night on one design per night file; main house options. Prints ISSUES n.
const {chromium}=require('playwright');const {prep,BASE}=require('./lib');
(async()=>{const b=await chromium.launch();const issues=[];
for(const [n,w,h,sc] of [['desk',1366,900,'light'],['mob',390,844,'dark']]){
 const p=await b.newPage({viewport:{width:w,height:h},colorScheme:sc});const err=await prep(p);
 await p.goto(BASE);await p.waitForTimeout(2500);
 const keys=await p.evaluate(()=>Object.keys(window.FH_NGRP));const grp=await p.evaluate(()=>window.FH_NGRP);
 const hashOf=k=>{if(!k.startsWith('S'))return null;const a=k.split('-').slice(1);const hh=a.pop();const f=a[0]&&!/^(r|p|nc|ns|ss)/.test(a[0])&&a[0]!=='nc'?a.shift():'';
   return '#shelter'+(f?'-'+f:'')+(a.length?'-'+a.join('-'):'')+(hh==='h40'?'':'-'+hh)};
 const seenN=new Set();let cnt=0;
 for(const k of keys){const hs=hashOf(k);if(!hs)continue;
  await p.evaluate(hs=>{location.hash=hs},hs);await p.waitForTimeout(450);
  let r=await p.evaluate(()=>{const i=document.getElementById('still');return {w:i.naturalWidth,src:(i.currentSrc||i.src).slice(0,10),tags:document.querySelectorAll('#stillTags .tag').length,note:document.getElementById('stillNote').textContent,key:location.hash}});
  if(r.w===0){await p.waitForTimeout(1500);r=await p.evaluate(()=>{const i=document.getElementById('still');return {w:i.naturalWidth,src:(i.currentSrc||i.src).slice(0,10),note:document.getElementById('stillNote').textContent}})}
  if(r.w!==1200||!r.src.startsWith('data:image'))issues.push([n,k,hs,'day',JSON.stringify(r)]);
  if(/ไม่สำเร็จ/.test(r.note||''))issues.push([n,k,'note',r.note.slice(0,60)]);
  if(!seenN.has(grp[k])){seenN.add(grp[k]);
   for(const t of ['eve','night']){await p.evaluate(t=>document.getElementById('dn-'+t).click(),t);await p.waitForTimeout(1500);
    const q=await p.evaluate(()=>{const i=document.getElementById('still');return {w:i.naturalWidth,wait:document.getElementById('imgbox').classList.contains('fh-wait')}});
    if(q.w!==1200||q.wait)issues.push([n,k,t,JSON.stringify(q)])}
   await p.evaluate(()=>document.getElementById('dn-day').click());await p.waitForTimeout(300)}
  cnt++}
 // main house
 for(const hs of ['#cars-3','#cars-4-h35','#cars-5-h45-r','#cars-3-h30-r']){await p.evaluate(hs=>{location.hash=hs},hs);await p.waitForTimeout(900);
  const r=await p.evaluate(()=>document.getElementById('still').naturalWidth);if(r!==1200)issues.push([n,hs,r])}
 console.log(n,'checked',cnt,'designs + 4 house; errors',err.length);err.forEach(e=>issues.push([n,e]));await p.close()}
console.log('ISSUES',issues.length);issues.slice(0,40).forEach(i=>console.log(' ',JSON.stringify(i)));await b.close()})();
