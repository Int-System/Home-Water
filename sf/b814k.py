# inside-stair design: elderly-stair / stair-roof ticks never apply (remembered for the next design); meter position from stair length
import sys,os
R=[("function selectSOpt(k,v,noHash){\n  if(k==='canopy')SCAN=v;",
    "function selectSOpt(k,v,noHash){\n  if(k!=='canopy'&&SF[SFORM]&&SF[SFORM].istair){if(window.__ist)window.__ist[k==='easy'?'e':'s']=v;return}\n  if(k==='canopy')SCAN=v;"),
   ("const mx=stt.swap?st.sy-(st.sy-st.y0)-0.4:","const mx=stt.swap?st.sy-st.LS-0.4:")]
for p in sys.argv[1:]:
    s=open(p,encoding='utf8').read()
    if 'window.__ist[k===' in s: print('skip',p); continue
    for a,b in R: assert s.count(a)==1,(a[:50],s.count(a)); s=s.replace(a,b)
    open(p+'.tmp','w',encoding='utf8').write(s); os.replace(p+'.tmp',p); print('ok',p)
