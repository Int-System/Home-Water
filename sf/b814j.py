# roof clicks keep the floor height of designs with a fixed default height (h0), e.g. the 14 × 8 house at +3.00
import sys,os
a="else if(was==='shed'&&BROOF!=='shed'&&Math.abs(H-3)<0.01){selectHeight(4);writeHash()}"
b="else if(was==='shed'&&BROOF!=='shed'&&Math.abs(H-3)<0.01&&!(SF[SFORM]&&SF[SFORM].h0)){selectHeight(4);writeHash()}"
for p in sys.argv[1:]:
    s=open(p,encoding='utf8').read()
    if b in s: print('skip',p); continue
    assert s.count(a)==1; s=s.replace(a,b); open(p+'.tmp','w',encoding='utf8').write(s); os.replace(p+'.tmp',p); print('ok',p)
