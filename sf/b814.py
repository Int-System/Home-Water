# ฉบับ 47: add the 8 × 14 m permanent house (owner's sketch), long side to the road, floor +3.00
import sys,os
SPEC=r"""b814:{n:'14 × 8 ม.',big:1,gen:1,h0:3,s:'14 × 8 ม.',d:'บ้านหน้ากว้าง 14 ม. ลึก 8 ม. (ด้านยาวติดถนน) พื้นสูง +3.00 ม. ห้องนอน 2 ห้อง ห้องน้ำ 1 ห้อง ห้องโถงยาวตลอดหน้าบ้าน ครัวเปิดโล่ง ระเบียงหน้าบ้าน 1.50 ม.',
   bound:[13,22,27,31.5],fy:23.5,rowY:27.5,
   rooms:[[13,23.5,27,27.5,'ห้องโถง'],[13,27.5,19,31.5,'ครัว + กินข้าว','k'],[19,27.5,22,31.5,'ห้องนอน 2'],[22,27.5,25,31.5,'ห้องนอน 1'],[25,27.5,27,31.5,'ห้องน้ำ']],
   walls:[[19,27.5,27,27.5],[19,27.5,19,31.5],[22,27.5,22,31.5],[25,27.5,25,31.5]],
   deck:[[13,22,27,23.5,'ระเบียงหน้าบ้าน','14.00 × 1.50 ม. · มีหลังคา']],
   doors:[[19.4,23.5,20.6,23.5],[21.0,27.5,21.85,27.5],[22.15,27.5,23.0,27.5],[25.15,27.5,25.95,27.5]],open:[[13,27.5,19,27.5]],
   stair:[25.1,26.3,22],cols:[[13,16.5,20,23.5,27],[23,26.75,30.5]],beds:[[19.6,28.8,21.4,31.3],[22.6,28.8,24.4,31.3]],ctr:[[13.05,27.9,13.5,30.6]],frg:[13.05,30.75,13.7,31.4],misc:[[20.9,24.2,24.5,25.1],[13.3,22.3,13.8,23.2]],
   glassF:[[21.6,25.6]],fwin:[[15.2,18.4,1.0]],bwin:[[14.6,17.6,1.0],[19.6,21.4],[22.6,24.4],[25.55,26.45,1.6]],lwin:[[24.2,26.8,0.3],[28.3,30.3,1.0]],rwin:[[24.2,26.8,0.3],[29.05,29.95,1.6]],furn:[[20.9,24.2,24.5,25.1,0.45],[15.2,28.8,16.8,30.2,0.76,0.72]],
   tank:[27.9,30],area:133,refuge:21,piles:15,seat:45,doorsN:4,baths:1,encl:112,wallM2:166,
   rtxt:'ห้องนอน 1 ขนาด 3.00 × 4.00 ม. · ห้องนอน 2 ขนาด 3.00 × 4.00 ม. · ห้องน้ำ 2.00 × 4.00 ม. · ห้องโถง 14.00 × 4.00 ม. · ครัว + กินข้าว 6.00 × 4.00 ม. ต่อกับห้องโถง',
   ftxt:'ระเบียงหน้าบ้าน 14.00 × 1.50 ม. มีหลังคา + ห้องโถง 56 ตร.ม. นั่งหลบรวมได้ราว 45 คน',stxt:'เสา 15 ต้น ระยะ 3.5 × 3.75 ม. พื้นยื่นหน้า-หลัง 1 ม.',g4:'(14.0 × 8.0 ม.)',
   labels:[{p:[20,22.75,4.0]},{p:[25.7,18.5,2.0],raw:true,h:'<b>บันได</b>'},{p:[23.5,29.5,6.2],h:'<b>ห้องนอน 2 ห้อง</b> ห้องน้ำ 1'},{p:[16,27.5,5.6],h:'<b>ห้องโถง</b> · ครัว'},{p:[27.9,30,1.9],raw:true,h:'<b>ถังเก็บน้ำฝน</b>'},{p:[20,27,1.6],raw:true,h:'<b>ใต้ถุนโล่ง</b>'}]},
   """
ICON='<svg class="m45-ic" width="64" height="58" viewBox="0 0 64 58" aria-hidden="true"><rect x="8.2" y="20.8" width="47.6" height="27.2" rx="2" fill="var(--accent-soft)" stroke="currentColor" stroke-width="1.6"/><path d="M8.2 53h47.6" stroke="currentColor" stroke-width="1" opacity=".5"/><path d="M4 55h56" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="3 3"/></svg>'
CARD='<button type="button" class="opt" data-sform="b814" aria-pressed="false">'+ICON+'<b>14 × 8 ม.</b><small>ด้านยาวติดถนน พื้น +3.00</small><small id="sfcost-b814">—</small></button>'
R=[
 ("b105:{n:'10.5 × 15 ม.',big:1,gen:1,", SPEC.strip()+"\n   b105:{n:'10.5 × 15 ม.',big:1,gen:1,"),
 ("function SH0(){return isBig()&&BROOF==='shed'?3:4}", "function SH0(){const s=SF[SFORM];return s&&s.h0?s.h0:isBig()&&BROOF==='shed'?3:4}"),
 ("const ch=f!==SFORM, pb=!!(SF[SFORM]&&SF[SFORM].big), nb=!!SF[f].big; SFORM=f;", "const ch=f!==SFORM, pb=!!(SF[SFORM]&&SF[SFORM].big), nb=!!SF[f].big, h0o=SH0(); SFORM=f;"),
 ("if(pb!==nb&&MODEL==='shelter'){grpH[pb?'b':'s']=H;const w=grpH[nb?'b':'s']||SH0();if(Math.abs(w-H)>0.01)selectHeight(w)}",
  "if(pb!==nb&&MODEL==='shelter'){grpH[pb?'b':'s']=H;const w=grpH[nb?'b':'s']||SH0();if(Math.abs(w-H)>0.01)selectHeight(w)}\n  else if(ch&&pb&&nb&&MODEL==='shelter'&&!noHash&&Math.abs(H-h0o)<0.01&&Math.abs(SH0()-h0o)>0.01)selectHeight(SH0());"),
 ("const rows=['big1','big2','b105','b135','custom'].map(", "const rows=['big1','big2','b105','b135','b814','custom'].map("),
 ("k==='b105'||k==='b135'?sp.s.replace(' ม.',''):", "k==='b105'||k==='b135'||k==='b814'?sp.s.replace(' ม.',''):"),
 ("SF_ORDER.concat(['big1','big2','b105','b135','custom'])", "SF_ORDER.concat(['big1','big2','b105','b135','b814','custom'])"),
 ('<button type="button" class="opt" data-sform="custom" aria-pressed="false" style="grid-column:1/-1">', CARD+'<button type="button" class="opt" data-sform="custom" aria-pressed="false">'),
]
for p in sys.argv[1:]:
    s=open(p,encoding='utf8').read()
    if "b814:{n:" in s: print('skip',p); continue
    for a,b in R:
        assert s.count(a)==1,(p,a[:70],s.count(a)); s=s.replace(a,b)
    open(p+'.tmp','w',encoding='utf8').write(s); os.replace(p+'.tmp',p); print('ok',p)
