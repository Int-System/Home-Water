# ฉบับ 47f: 14 × 8 house stair as on the owner's sketch: inside the front-left corner of the veranda, running along the road,
# through a 1 × 3 m floor opening. Implemented as stair position 'in' = the straight design-frame stair transposed (x'=y, y'=x),
# so every existing drawing path (plan, columns, wiring, 3D) places it through stXf/stWrap; risers 20 cm, treads 22 cm.
import sys,os
R=[
 # spec: transposed stair (design x-range = world y, design top y = world x 16), floor opening, still roof; no p0
 ("b814:{n:'14 × 8 ม.',big:1,gen:1,h0:3,r0:'shed',p0:'fl',ex0:19,","b814:{n:'14 × 8 ม.',big:1,gen:1,h0:3,r0:'shed',istair:1,sr:'shed',io:[13,22,16,23],ex0:19,"),
 ("   stair:[25.1,26.3,22],cols:[[13,16.5,20,23.5,27],[23,26,29]],beds:[[19.6,27.7,21.4,29.8]","   stair:[22.05,22.85,16],cols:[[13,16.5,20,23.5,27],[23,26,29]],beds:[[19.6,27.7,21.4,29.8]"),
 ("misc:[[15.0,23.0,18.6,23.9],[14.6,27.4,16.6,28.6]],","misc:[[16.6,23.5,20.2,24.4],[14.6,27.4,16.6,28.6]],"),
 ("furn:[[15.0,23.0,18.6,23.9,0.45],[14.6,27.4,16.6,28.6,0.76,0.72]],","furn:[[16.6,23.5,20.2,24.4,0.45],[14.6,27.4,16.6,28.6,0.76,0.72]],"),
 ("{p:[25.7,18.5,2.0],raw:true,h:'<b>บันได</b>'},{p:[23,28,6.0]","{p:[22.45,14.2,1.7],raw:true,h:'<b>บันได</b> ในมุมระเบียง'},{p:[23,28,6.0]"),
 # stair position: 'in' (transposed) for designs with an inside stair
 ("function stXf(s){s=s||SF[SFORM]||SF.gable;const p=s.big?SPOS:'fr',","function stXf(s){s=s||SF[SFORM]||SF.gable;if(s.istair)return{p:'in',swap:1,kx:1,cx:0,ky:1,cy:0,yt:s.deck[0][3]};const p=s.big?SPOS:'fr',"),
 ("const xs=[t.kx*b[0]+t.cx,t.kx*b[2]+t.cx],ys=[t.ky*b[1]+t.cy,t.ky*b[3]+t.cy],r=[Math.min(...xs),Math.min(...ys),Math.max(...xs),Math.max(...ys)];",
  "const xs=[t.kx*b[0]+t.cx,t.kx*b[2]+t.cx],ys=[t.ky*b[1]+t.cy,t.ky*b[3]+t.cy],r=t.swap?[b[1],b[0],b[3],b[2]]:[Math.min(...xs),Math.min(...ys),Math.max(...xs),Math.max(...ys)];"),
 ("function stWrap(t,R,L,T,P){const tx=","function stWrap(t,R,L,T,P){if(t.swap){const id=v=>v,fl=str=>String(str).replace(/[↑↓]/g,m=>m==='↑'?'→':'←');\n  return {tx:id,ty:id,R:R&&((x0,y0,x1,y1,...a)=>R(Math.min(y0,y1),Math.min(x0,x1),Math.max(y0,y1),Math.max(x0,x1),...a)),L:L&&((a,b,c,d,...r)=>L(b,a,d,c,...r)),T:T&&((x,y,str,...r)=>T(y,x,fl(str),...r)),P:P&&((pts,...r)=>P(pts.map(q=>[q[1],q[0]]),...r))}}\n  const tx="),
 ("return L.map((l,i)=>i===1?Object.assign({},l,{p:[t.kx*l.p[0]+t.cx,t.ky*l.p[1]+t.cy,l.p[2]]})","return L.map((l,i)=>i===1?Object.assign({},l,{p:t.swap?[l.p[1],l.p[0],l.p[2]]:[t.kx*l.p[0]+t.cx,t.ky*l.p[1]+t.cy,l.p[2]]})"),
 # stair dimensions: building-code minimum geometry for the inside stair
 ("function stairDims(h){const nE=2*Math.max(8,Math.round(h/0.308)),kE=nE/2,nS=Math.max(12,Math.round(h/0.174));return {nE,kE,rE:h/nE,LE:(kE-1)*0.30,nS,rS:h/nS,LS:(nS-1)*0.28,mid:h/2}}",
  "function stairDims(h){const nE=2*Math.max(8,Math.round(h/0.308)),kE=nE/2,ist=SF[SFORM]&&SF[SFORM].istair,nS=ist?Math.ceil(h/0.2-1e-9):Math.max(12,Math.round(h/0.174));return {nE,kE,rE:h/nE,LE:(kE-1)*0.30,nS,rS:h/nS,LS:(nS-1)*(ist?0.22:0.28),mid:h/2}}"),
 # 3D
 ("const stair=(xa,xb,y0)=>{const n=stairDims(H).nS,run=0.28,","const stair=(xa,xb,y0)=>{const n=stairDims(H).nS,run=stairDims(H).LS/(n-1),"),
 ("    if(!SEASY){TGT=SG;stair(sa,sb,y0);TGT=G}};","    if(t.p==='in'){TGT=SG;stair(sa,sb,sp.stair[2]);TGT=G;return}\n    if(!SEASY){TGT=SG;stair(sa,sb,y0);TGT=G}};"),
 ("    if(t.p[0]==='f'){const a=t.p==='fl'?x0+x1-sb:sa,b=t.p==='fl'?x0+x1-sa:sb;rail(x0,y0,a,y0);rail(b,y0,x1,y0);rail(x0,y0,x0,fy);rail(x1,y0,x1,fy)}\n    else{",
  "    if(t.p==='in'){const o=sp.io;rail(x0,y0,x1,y0);rail(x0,y0,x0,fy);rail(x1,y0,x1,fy);rail(o[0],o[3],o[2],o[3])}\n    else if(t.p[0]==='f'){const a=t.p==='fl'?x0+x1-sb:sa,b=t.p==='fl'?x0+x1-sa:sb;rail(x0,y0,a,y0);rail(b,y0,x1,y0);rail(x0,y0,x0,fy);rail(x1,y0,x1,fy)}\n    else{"),
 ("SG.matrixAutoUpdate=false;SG.matrix.set(t.kx,0,0,20*t.kx+t.cx-20, 0,1,0,0, 0,0,t.ky,20-20*t.ky-t.cy, 0,0,0,1);",
  "SG.matrixAutoUpdate=false;if(t.swap)SG.matrix.set(0,0,-1,0, 0,1,0,0, -1,0,0,0, 0,0,0,1);else SG.matrix.set(t.kx,0,0,20*t.kx+t.cx-20, 0,1,0,0, 0,0,t.ky,20-20*t.ky-t.cy, 0,0,0,1);"),
 ("else gs=[t.yt-1.45","else if(t.p[0]==='s')gs=[t.yt-1.45"),
 # 2D elevation: transposed stair shows its profile from the road
 ("rails=side?[[by0,Math.min(...s.rooms.map(r=>r[1]))]]:(stt.p==='fl'?","rails=side?[[by0,Math.min(...s.rooms.map(r=>r[1]))]]:stt.p==='in'?[[bx0,bx1]]:(stt.p==='fl'?"),
 ("const y=st.y0+0.28*i,","const y=st.y0+(st.sy-st.y0)/(st.nS-1)*i,"),
 ("T((sa+sb)/2,sy-2.15,'บันได 1.20 ม. ↓',.28)","T((sa+sb)/2,sy-2.15,s.istair?'บันได '+(sb-sa).toFixed(2)+' ม. ↓':'บันได 1.20 ม. ↓',s.istair?.2:.28)"),
 # state: inside-stair designs have no elderly stair, no stair roof, no stair position
 ("(isBig()&&SPOS!=='fr'?'-p'+SPOS:'')","(isBig()&&SPOS!=='fr'&&!SF[SFORM].istair?'-p'+SPOS:'')"),
 ("if(MODEL==='shelter'&&isBig()&&SPOS!=='fr'&&!(SCAN&&SSTAIR&&SEASY))","if(MODEL==='shelter'&&SF[SFORM].istair&&(BROOF!==SF[SFORM].sr||!SCAN)) parts.push('ภาพนิ่งเป็นหลังคา'+BROOFS[SF[SFORM].sr]+' มีกันสาด · แบบที่เลือกดูได้ในภาพ 3 มิติ');\n  if(MODEL==='shelter'&&isBig()&&!SF[SFORM].istair&&SPOS!=='fr'&&!(SCAN&&SSTAIR&&SEASY))"),
 ("classList.toggle('m-big',","classList.toggle('m-istair',MODEL==='shelter'&&!!(SF[SFORM]&&SF[SFORM].istair)); document.documentElement.classList.toggle('m-big',"),
]
def apply(s):
    for a,b in R:
        assert s.count(a)==1,(a[:70],s.count(a)); s=s.replace(a,b)
    # KPI width text (2 places)
    a="'บันได <small>1.20 ม.</small>'"; assert s.count(a)==2; s=s.replace(a,"'บันได <small>'+(SF[SFORM]&&SF[SFORM].istair?'0.80':'1.20')+' ม.</small>'")
    # still key for inside-stair designs: one still per design (its own roof)
    a="const SKEY=()=>'S'+"; assert s.count(a)==1; s=s.replace(a,"const SKEY=()=>SF[SFORM]&&SF[SFORM].istair?'S-'+SFORM+'-r'+SF[SFORM].sr+'-h'+Math.round(SH0()*10):'S'+")
    # gen builder: floor with the stair opening
    a="deck(x0,x1,y0,y1); cols(sp.cols[0],sp.cols[1]);"; assert s.count(a)==1
    s=s.replace(a,"if(sp.io){const o=sp.io;deck(x0,x1,o[3],y1);deck(o[2],x1,y0,o[3]);box(x0-0.3,o[2],y0-0.5,o[3],0,0.05,Mc)}else deck(x0,x1,y0,y1); cols(sp.cols[0],sp.cols[1]);")
    # elevation: profile/front branch swap for the transposed stair
    a="    if(!side){\n      if(SEASY){const M=st.mid;"; assert s.count(a)==1; s=s.replace(a,"    if(!(stt.swap?!side:side)){\n      if(SEASY){const M=st.mid;")
    # selecting an inside-stair design: elderly stair and stair roof off (restored when leaving)
    a="SFORM=f; if(SF[f].big)lastBig=f;"; assert s.count(a)==1
    s=s.replace(a,"SFORM=f; {const sync=()=>document.querySelectorAll('input[data-sopt]').forEach(b=>{b.checked=b.dataset.sopt==='canopy'?SCAN:b.dataset.sopt==='easy'?SEASY:SSTAIR});if(SF[f].istair){if(!window.__ist)window.__ist={e:SEASY,s:SSTAIR};SEASY=false;SSTAIR=false;sync()}else if(window.__ist){SEASY=window.__ist.e;SSTAIR=window.__ist.s;window.__ist=null;sync()}} if(SF[f].big)lastBig=f;")
    # hide the controls that do not apply
    a="html:not(.m-custom) .custom-only{display:none!important}"; assert s.count(a)==1
    s=s.replace(a,a+"\nhtml.m-istair details[data-m45=spos],html.m-istair label.chk:has(input[data-sopt=stair]),html.m-istair label.chk:has(input[data-sopt=easy]){display:none!important}")
    return s
for p in sys.argv[1:]:
    s=open(p,encoding='utf8').read()
    if 'istair:1' in s: print('skip',p); continue
    s=apply(s); open(p+'.tmp','w',encoding='utf8').write(s); os.replace(p+'.tmp',p); print('ok',p)
