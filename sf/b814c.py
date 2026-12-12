# ฉบับ 47c: 14 × 8 house per the owner's marks: only the 3 rooms are walled (8 × 4 m at the back right);
# the L-shaped rest is an open roofed veranda with railings (no walls), open kitchen on it; no extra front deck.
# Adds spec field ex0 (x where the walled block starts) to the generic builder, and room flag r[6]==='o' (open room).
import sys,os,re
NEW=r"""b814:{n:'14 × 8 ม.',big:1,gen:1,h0:3,r0:'shed',ex0:19,s:'14 × 8 ม.',d:'บ้านหน้ากว้าง 14 ม. ลึก 8 ม. (ด้านยาวติดถนน) พื้นสูง +3.00 ม. ห้องนอน 2 ห้อง ห้องน้ำ 1 ห้อง ระเบียงหลบน้ำโล่งรูปตัว L มีราวกันตก ไม่มีผนัง ครัวเปิดบนระเบียง',
   bound:[13,22,27,30],fy:26,rowY:26,
   rooms:[[19,26,22,30,'ห้องนอน 2'],[22,26,25,30,'ห้องนอน 1'],[25,26,27,30,'ห้องน้ำ'],[13,26,19,30,'ครัวเปิด + กินข้าว','k','o']],
   walls:[[22,26,22,30],[25,26,25,30]],
   deck:[[13,22,27,26,'ระเบียงหลบน้ำ','14.00 × 4.00 ม. · มีหลังคา ไม่มีผนัง']],
   doors:[[21.05,26,21.9,26],[22.1,26,22.95,26],[25.15,26,25.95,26]],open:[],
   stair:[25.1,26.3,22],cols:[[13,16.5,20,23.5,27],[23,26,29]],beds:[[19.6,27.7,21.4,29.8],[23.0,27.7,24.8,29.8]],ctr:[[18.5,26.4,18.95,29.0]],frg:[18.3,29.2,18.95,29.85],misc:[[15.0,23.0,18.6,23.9],[14.6,27.4,16.6,28.6]],
   glassF:[],fwin:[[19.4,20.7,0.9],[23.3,24.7,0.9],[26.2,26.8,1.6]],bwin:[[19.8,21.2],[23.0,24.4],[25.6,26.4,1.6]],lwin:[[27.0,29.0]],rwin:[[27.6,28.4,1.6]],furn:[[15.0,23.0,18.6,23.9,0.45],[14.6,27.4,16.6,28.6,0.76,0.72]],
   tank:[27.9,29],area:112,refuge:56,piles:15,seat:48,doorsN:3,baths:1,nBed:2,encl:32,wallM2:83,
   rtxt:'ห้องนอน 1 ขนาด 3.00 × 4.00 ม. · ห้องนอน 2 ขนาด 3.00 × 4.00 ม. · ห้องน้ำ 2.00 × 4.00 ม. · ระเบียงหลบน้ำ 14.00 × 4.00 ม. ไม่มีผนัง มีราวกันตก · ครัวเปิด + กินข้าว 6.00 × 4.00 ม. บนระเบียง',
   ftxt:'ระเบียงหลบน้ำ 14.00 × 4.00 ม. + ครัวเปิด 24 ตร.ม. มีหลังคา นั่งหลบรวมได้ราว 48 คน',stxt:'เสา 15 ต้น ระยะ 3.5 × 3.0 ม. พื้นยื่นหน้า-หลัง 1 ม.',g4:'(8.0 × 4.0 ม.)',
   labels:[{p:[17,24,4.0],h:'<b>ระเบียงหลบน้ำ</b> 14 × 4 ม. ไม่มีผนัง'},{p:[25.7,18.5,2.0],raw:true,h:'<b>บันได</b>'},{p:[23,28,6.0],h:'<b>ห้องนอน 2 ห้อง</b> ห้องน้ำ 1'},{p:[16,28,4.4],h:'<b>ครัวเปิด</b> บนระเบียง'},{p:[27.9,29,1.9],raw:true,h:'<b>ถังเก็บน้ำฝน</b>'},{p:[20,26,1.6],raw:true,h:'<b>ใต้ถุนโล่ง</b>'}]},"""
R=[
 ("const [x0,y0,x1,y1]=sp.bound, fy=sp.fy, ry=sp.rowY, [sa,sb]=sp.stair; deck(x0,x1,y0,y1); cols(sp.cols[0],sp.cols[1]);\n    const fd=sp.doors[0]; wl(x0,fd[0],fy,fy+0.1); wl(fd[2],x1,fy,fy+0.1); box(fd[0],fd[2],fy,fy+0.1,H+2.1,H+2.6,P.wall); door(fd[0]+0.05,fd[2]-0.05,fy);\n    wl(x0,x1,y1-0.1,y1); wl(x0,x0+0.1,fy,y1); wl(x1-0.1,x1,fy,y1); ceil(x0,x1,fy,y1);",
  "const [x0,y0,x1,y1]=sp.bound, fy=sp.fy, ry=sp.rowY, [sa,sb]=sp.stair, ex0=sp.ex0||x0; deck(x0,x1,y0,y1); cols(sp.cols[0],sp.cols[1]);\n    const fds=sp.ex0?sp.doors.filter(d=>d[1]===fy&&d[3]===fy).sort((a,b)=>a[0]-b[0]):[sp.doors[0]]; {let xa=ex0;fds.forEach(fd=>{if(fd[0]-xa>0.01)wl(xa,fd[0],fy,fy+0.1);box(fd[0],fd[2],fy,fy+0.1,H+2.1,H+2.6,P.wall);door(fd[0]+0.05,fd[2]-0.05,fy);xa=fd[2]});wl(xa,x1,fy,fy+0.1)}\n    wl(ex0,x1,y1-0.1,y1); wl(ex0,ex0+0.1,fy,y1); wl(x1-0.1,x1,fy,y1); ceil(ex0,x1,fy,y1);"),
 ("    sp.doors.slice(1).forEach(d=>d[1]===d[3]?door(d[0],d[2],d[1]-0.05):doorX(d[0],d[1],d[3]));\n    (sp.glassF",
  "    sp.doors.filter(d=>!fds.includes(d)).forEach(d=>d[1]===d[3]?door(d[0],d[2],d[1]-0.05):doorX(d[0],d[1],d[3]));\n    (sp.glassF"),
 ("(sp.lwin||[]).forEach(w=>winX(x0,w[0],w[1],w[2]?H+w[2]:undefined));","(sp.lwin||[]).forEach(w=>winX(ex0,w[0],w[1],w[2]?H+w[2]:undefined));"),
 ("    deckRails(x0,y0,x1,fy,sa,sb);\n","    deckRails(x0,y0,x1,fy,sa,sb); if(sp.ex0){rail(x0,fy,x0,y1);rail(x0,y1,ex0,y1)}\n"),
 ("const sideFill=(top)=>[x0,x1-0.1].forEach(","const sideFill=(top)=>[ex0,x1-0.1].forEach("),
 ("    lampAt=[(x0+x1)/2,y0+1.3];\n  } else if(sp.big){",
  "    if(sp.ex0){const top=y=>BROOF==='shed'?H+2.65+(y1-y)*0.095-0.06:H+2.75;[[x0+0.07,fy],[x0+0.07,y1-0.07],[(x0+ex0)/2,y1-0.07]].forEach(([x,y])=>box(x-0.07,x+0.07,y-0.07,y+0.07,H,top(y),P.rail))}\n    lampAt=[(x0+x1)/2,y0+1.3];\n  } else if(sp.big){"),
 ("R(r[0],r[1],r[2],r[3],r[5]==='h'?'wood':'room',.08)","R(r[0],r[1],r[2],r[3],r[5]==='h'||r[6]==='o'?'wood':'room',r[6]==='o'?.02:.08)"),
 ("cy=r[1]+d*.4,bg=r[5]==='h'?'wood':'room';","cy=r[1]+d*.4,bg=r[5]==='h'||r[6]==='o'?'wood':'room';"),
 ("sUnion(s.rooms.map(r=>side?[r[1],r[3]]:[r[0],r[2]]))","sUnion(s.rooms.filter(r=>r[6]!=='o').map(r=>side?[r[1],r[3]]:[r[0],r[2]]))"),
]
for p in sys.argv[1:]:
    s=open(p,encoding='utf8').read()
    if 'ex0:19' in s: print('skip',p); continue
    i=s.index("b814:{n:'14 × 8 ม.'"); j=s.index("b105:{n:'10.5",i); s=s[:i]+NEW+"\n   "+s[j:]
    for a,b in R:
        assert s.count(a)==1,(p,a[:70],s.count(a)); s=s.replace(a,b)
    # inside the generic builder only: full-width wall/glass strips start at the walled block
    gi=s.index("} else if(sp.gen){"); ge=s.index("} else if(sp.big){",gi); seg=s[gi:ge]; n=seg.count('box(x0,x1,')
    seg=seg.replace('box(x0,x1,','box(ex0,x1,').replace("for(let x=x0+1;x<x1;x+=2)box(x-0.04","for(let x=ex0+1;x<x1;x+=2)box(x-0.04"); s=s[:gi]+seg+s[ge:]
    open(p+'.tmp','w',encoding='utf8').write(s); os.replace(p+'.tmp',p); print('ok',p,'strips',n)
