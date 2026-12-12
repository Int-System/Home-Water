# menu hint for the 14 × 8 house describes its open veranda instead of a living room
import sys,os
a="ห้องนอน 2 ห้อง ห้องน้ำ 1 ห้อง นั่งเล่นกว้าง ครัวเปิดโล่ง ระเบียงหน้าบ้านไว้หลบน้ำ':"
b="'+(s.hint||'ห้องนอน 2 ห้อง ห้องน้ำ 1 ห้อง นั่งเล่นกว้าง ครัวเปิดโล่ง ระเบียงหน้าบ้านไว้หลบน้ำ'):"
c="b814:{n:'14 × 8 ม.',big:1,gen:1,h0:3,r0:'shed',ex0:19,"
d="b814:{n:'14 × 8 ม.',big:1,gen:1,h0:3,r0:'shed',ex0:19,hint:'ห้องนอน 2 ห้อง ห้องน้ำ 1 ห้อง ที่เหลือเป็นระเบียงโล่งรูปตัว L มีราวกันตก ไม่มีผนัง ครัวเปิดบนระเบียง ใช้หลบน้ำได้ทั้งหมด',"
for p in sys.argv[1:]:
    s=open(p,encoding='utf8').read()
    if 's.hint||' in s: print('skip',p); continue
    assert s.count(a)==1 and s.count(c)==1; s=s.replace(a,b).replace(c,d)
    open(p+'.tmp','w',encoding='utf8').write(s); os.replace(p+'.tmp',p); print('ok',p)
