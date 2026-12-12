# ฉบับ 47b: 14 × 8 house defaults to the shed roof; stair KPI stays "บันได" in shelter mode when the height changes
import sys,os
R=[
 ("b814:{n:'14 × 8 ม.',big:1,gen:1,h0:3,","b814:{n:'14 × 8 ม.',big:1,gen:1,h0:3,r0:'shed',"),
 ("if(ch&&MODEL==='shelter'){if(ready3d)init3D();refreshCosts();updateStill()}\n  if(!noHash) writeHash();\n}",
  "if(ch&&!noHash&&SF[f].r0&&BROOF!==SF[f].r0)selectBRoof(SF[f].r0,true);\n  if(ch&&MODEL==='shelter'){if(ready3d)init3D();refreshCosts();updateStill()}\n  if(!noHash) writeHash();\n}"),
 ("const sr=document.getElementById('spec-ramp'); if(sr) sr.innerHTML=fmtL(L)+' ม. <small>ชัน '+S+'%</small>';",
  "const sr=document.getElementById('spec-ramp'); if(sr){if(MODEL==='shelter'){sr.innerHTML='บันได <small>1.20 ม.</small>';sr.parentNode.querySelector('.k-s').textContent=(SEASY?stairDims(H).nE+' ขั้น มีชานพัก':stairDims(H).nS+' ขั้น')+' · ไม่มีทางรถขึ้น'}else sr.innerHTML=fmtL(L)+' ม. <small>ชัน '+S+'%</small>'}"),
]
for p in sys.argv[1:]:
    s=open(p,encoding='utf8').read()
    if "r0:'shed'" in s: print('skip',p); continue
    for a,b in R:
        assert s.count(a)==1,(p,a[:70],s.count(a)); s=s.replace(a,b)
    open(p+'.tmp','w',encoding='utf8').write(s); os.replace(p+'.tmp',p); print('ok',p)
