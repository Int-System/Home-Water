# inside-stair design: still sets with and without the under-deck canopy
import sys,os
a="const SKEY=()=>SF[SFORM]&&SF[SFORM].istair?'S-'+SFORM+'-r'+SF[SFORM].sr+'-h'+Math.round(SH0()*10):"
b="const SKEY=()=>SF[SFORM]&&SF[SFORM].istair?'S-'+SFORM+'-r'+SF[SFORM].sr+(SCAN?'':'-nc')+'-h'+Math.round(SH0()*10):"
c="if(MODEL==='shelter'&&SF[SFORM].istair&&(BROOF!==SF[SFORM].sr||!SCAN)) parts.push('ภาพนิ่งเป็นหลังคา'+BROOFS[SF[SFORM].sr]+' มีกันสาด · แบบที่เลือกดูได้ในภาพ 3 มิติ');"
d="if(MODEL==='shelter'&&SF[SFORM].istair&&BROOF!==SF[SFORM].sr) parts.push('ภาพนิ่งเป็นหลังคา'+BROOFS[SF[SFORM].sr]+' · หลังคา'+BROOFS[BROOF]+'ดูได้ในภาพ 3 มิติ');"
for p in sys.argv[1:]:
    s=open(p,encoding='utf8').read()
    if "(SCAN?'':'-nc')+'-h'+Math.round(SH0()*10):" in s and 'istair?' in s and d in s: print('skip',p); continue
    assert s.count(a)==1 and s.count(c)==1; s=s.replace(a,b).replace(c,d); open(p+'.tmp','w',encoding='utf8').write(s); os.replace(p+'.tmp',p); print('ok',p)
