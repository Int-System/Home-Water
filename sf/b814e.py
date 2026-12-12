# the 14 × 8 house opens with its stair at the front-left corner, as on the owner's sketch
import sys,os
R=[("b814:{n:'14 × 8 ม.',big:1,gen:1,h0:3,r0:'shed',ex0:19,","b814:{n:'14 × 8 ม.',big:1,gen:1,h0:3,r0:'shed',p0:'fl',ex0:19,"),
   ("if(ch&&!noHash&&SF[f].r0&&BROOF!==SF[f].r0)selectBRoof(SF[f].r0,true);","if(ch&&!noHash&&SF[f].r0&&BROOF!==SF[f].r0)selectBRoof(SF[f].r0,true);\n  if(ch&&!noHash&&SF[f].p0&&SPOS!==SF[f].p0)selectSPos(SF[f].p0,true);")]
for p in sys.argv[1:]:
    s=open(p,encoding='utf8').read()
    if "p0:'fl'" in s: print('skip',p); continue
    for a,b in R: assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
    open(p+'.tmp','w',encoding='utf8').write(s); os.replace(p+'.tmp',p); print('ok',p)
