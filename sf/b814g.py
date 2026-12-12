# inside stair: real width in the area table; stair KPI refreshes when the design changes
import sys,os
R=[("['','บันไดคนเดิน '+sd.nS+' ขั้น','1.20 × '+f2_(sd.LS),a1(1.2*sd.LS)]","['','บันไดคนเดิน '+sd.nS+' ขั้น'+(s.istair?' (ในมุมระเบียง ลูกตั้ง '+(sd.rS*100).toFixed(1)+' ซม.)':''),(s.istair?f2_(s.stair[1]-s.stair[0]):'1.20')+' × '+f2_(sd.LS),a1((s.istair?s.stair[1]-s.stair[0]:1.2)*sd.LS)]"),
   ("if(ch&&MODEL==='shelter'){if(ready3d)init3D();refreshCosts();updateStill()}\n  if(!noHash) writeHash();\n}",
    "if(ch&&MODEL==='shelter'){if(ready3d)init3D();refreshCosts();updateStill()}\n  {const sr=document.getElementById('spec-ramp');if(sr&&MODEL==='shelter'){sr.innerHTML='บันได <small>'+(SF[SFORM].istair?'0.80':'1.20')+' ม.</small>';sr.parentNode.querySelector('.k-s').textContent=(SEASY?stairDims(H).nE+' ขั้น มีชานพัก':stairDims(H).nS+' ขั้น')+' · ไม่มีทางรถขึ้น'}}\n  if(!noHash) writeHash();\n}")]
for p in sys.argv[1:]:
    s=open(p,encoding='utf8').read()
    if 'ในมุมระเบียง ลูกตั้ง' in s: print('skip',p); continue
    for a,b in R: assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
    open(p+'.tmp','w',encoding='utf8').write(s); os.replace(p+'.tmp',p); print('ok',p)
