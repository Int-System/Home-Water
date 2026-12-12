# a still whose height map is blank (all zero) must not be flooded edge to edge: skip the water and say so
import sys,os
R=[
 ("rec.w=c.width;rec.h=c.height;rec.data=x.getImageData(0,0,c.width,c.height).data;",
  "rec.w=c.width;rec.h=c.height;rec.data=x.getImageData(0,0,c.width,c.height).data;{let mx=0;for(let q=0;q<rec.data.length;q+=4){const v=rec.data[q];if(v>mx&&v<255)mx=v}rec.blank=mx===0}"),
 ("    if(flood<0.05){waterCv.hidden=true;return}\n    if(waterCv.width!==rec.w)",
  "    if(flood<0.05){waterCv.hidden=true;return}\n    if(rec.blank){waterCv.hidden=true;stillMsg();return}\n    if(waterCv.width!==rec.w)"),
 ("  if(MODEL==='shelter'&&Math.abs(H-SH0())>0.01) parts.push(",
  "  if(flood>=0.05&&(HM_CACHE[stillKey()]||{}).blank) parts.push('ภาพนิ่งมุมนี้ยังแสดงระดับน้ำไม่ได้ ดูน้ำท่วมในภาพ 3 มิติ');\n  if(MODEL==='shelter'&&Math.abs(H-SH0())>0.01) parts.push("),
]
for p in sys.argv[1:]:
    s=open(p,encoding='utf8').read()
    if 'rec.blank' in s: print('skip',p); continue
    for a,b in R:
        assert s.count(a)==1,(p,a[:60],s.count(a)); s=s.replace(a,b)
    open(p+'.tmp','w',encoding='utf8').write(s); os.replace(p+'.tmp',p); print('ok',p)
