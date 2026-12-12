# wiring plan: the meter post sits next to the inside stair's foot (design-frame point transposed)
import sys,os
a="const mx=stt.kx*(SEASY?st.f1a-0.5:st.sa-0.5)+stt.cx, my=stt.ky*(st.sy-0.6)+stt.cy;"
b="const mx=stt.swap?st.sy-(st.sy-st.y0)-0.4:stt.kx*(SEASY?st.f1a-0.5:st.sa-0.5)+stt.cx, my=stt.swap?st.sa-0.5:stt.ky*(st.sy-0.6)+stt.cy;"
for p in sys.argv[1:]:
    s=open(p,encoding='utf8').read()
    if 'stt.swap?st.sy-(st.sy-st.y0)' in s: print('skip',p); continue
    assert s.count(a)==1; s=s.replace(a,b); open(p+'.tmp','w',encoding='utf8').write(s); os.replace(p+'.tmp',p); print('ok',p)
