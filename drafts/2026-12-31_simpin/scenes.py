from PIL import Image, ImageDraw, ImageFont
import os
OUT=os.environ.get('OUT','/home/claude/build/r31'); os.makedirs(OUT,exist_ok=True)
W,H=1080,1920
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'; R='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'; M='/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'
f=lambda p,s: ImageFont.truetype(p,s,index=1)
BG=(244,241,246); BRAND=(169,34,86); INK=(33,26,37); LINE=(234,223,231); WHITE=(255,255,255); SUB=(110,98,116); PINK=(250,232,240); YEL=(254,229,0)
NAVY=(22,36,84); ORANGE=(255,122,24); RED=(222,36,48); GREY=(130,130,140); LGREY=(222,222,228); BYEL=(255,214,0)
N=8

def header(d,dark=False):
    if not dark: d.rectangle((0,0,W,170),fill=WHITE); d.line((0,170,W,170),fill=LINE,width=3)
    lf=f(B,60); tw=d.textlength("휴대뽐",font=lf); x=(W-(96+18+tw))/2
    d.rounded_rectangle((x,37,x+96,133),radius=26,fill=BRAND)
    gf=f(B,62); gw=d.textlength("ㅎ",font=gf); d.text((x+48-gw/2,38),"ㅎ",font=gf,fill=WHITE)
    d.text((x+114,40),"휴대뽐",font=lf,fill=WHITE if dark else INK)

def dots(d,i,y=1345):
    w=34; g=14; total=N*w+(N-1)*g+40; x=(W-total)/2
    for k in range(N):
        ww=w+40 if k==i else w; d.rounded_rectangle((x,y,x+ww,y+12),radius=6,fill=BRAND if k==i else LINE); x+=ww+g

def rich(d,y,lines,size,gap=22,font=B):
    fo=f(font,size)
    for segs in lines:
        tw=sum(d.textlength(t,font=fo) for t,_ in segs); x=(W-tw)/2
        for t,col in segs: d.text((x,y),t,font=fo,fill=col); x+=d.textlength(t,font=fo)
        y+=size+gap
    return y

def ctext(d,y,text,fo,fi,gap=18):
    for l in text.split("\n"):
        w=d.textlength(l,font=fo); d.text(((W-w)/2,y),l,font=fo,fill=fi); y+=fo.size+gap
    return y

def xicon(d,y,size=180):
    cx=W/2; r=size/2; d.ellipse((cx-r,y,cx+r,y+size),fill=PINK)
    k=size*0.22; d.line((cx-k,y+r-k,cx+k,y+r+k),fill=BRAND,width=20); d.line((cx+k,y+r-k,cx-k,y+r+k),fill=BRAND,width=20)
    return y+size+40

def card(i,tag,title_lines,body,big=None,x=False,cta=False,body_size=50):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); header(d)
    d.rounded_rectangle((60,220,W-60,1400),radius=56,fill=WHITE,outline=LINE,width=3)
    tf=f(R,44); tw=d.textlength(tag,font=tf)
    d.rounded_rectangle(((W-tw)/2-40,280,(W+tw)/2+40,365),radius=42,fill=PINK); d.text(((W-tw)/2,289),tag,font=tf,fill=BRAND)
    def content(d,y):
        if x: y=xicon(d,y)
        if big: y=rich(d,y-10,[[(big,BRAND)]],200,0)+40
        y=rich(d,y,title_lines,92,20)
        if title_lines: d.rounded_rectangle((W/2-55,y+30,W/2+55,y+42),radius=6,fill=BRAND)
        y=ctext(d,y+90,body,f(M,body_size),SUB,18)
        if cta:
            bf=f(B,56); bt="카카오톡 상담"; bw=d.textlength(bt,font=bf)
            d.rounded_rectangle(((W-bw)/2-70,y+30,(W+bw)/2+70,y+150),radius=60,fill=YEL); d.text(((W-bw)/2,y+48),bt,font=bf,fill=INK)
            y=ctext(d,y+180,"hyudaebbom.netlify.app",f(M,42),SUB)
        return y
    hgt=content(ImageDraw.Draw(Image.new('RGB',(W,H))),0)
    y=content(d,max(410,410+(1310-410-hgt)/2))
    print(i,'content bottom',y)
    dots(d,i); return im

def banner():
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    L,Rr=50,W-50; bottom=H-110; strip=96; white_h=250; top=bottom-strip-white_h
    # shadow
    d.rounded_rectangle((L+4,top+8,Rr+4,bottom+8),radius=36,fill=(0,0,0,60))
    d.rounded_rectangle((L,top,Rr,bottom),radius=36,fill=NAVY)
    d.rounded_rectangle((L,top,Rr,bottom-strip),radius=36,fill=WHITE)
    d.rectangle((L,bottom-strip-40,Rr,bottom-strip),fill=WHITE)
    # row1
    d.text((L+40,top+22),"놓치면 손해!",font=f(B,56),fill=NAVY)
    pf=f(B,38); pt="지원금 혜택"; pw=d.textlength(pt,font=pf)
    d.rounded_rectangle((Rr-40-pw-56,top+28,Rr-40,top+92),radius=32,fill=ORANGE); d.text((Rr-40-pw-28,top+34),pt,font=pf,fill=WHITE)
    # row2
    cols=[("인터넷 · TV","52만원",NAVY),("정수기 렌탈","30만원",NAVY),("휴대폰 지원금","최대 지원",RED)]
    cw=(Rr-L)/3; ry=top+112
    for k,(lab,val,col) in enumerate(cols):
        cx=L+cw*k+cw/2
        lf=f(R,32); lw=d.textlength(lab,font=lf); d.text((cx-lw/2,ry),lab,font=lf,fill=GREY)
        vf=f(B,52); vw=d.textlength(val,font=vf); d.text((cx-vw/2,ry+46),val,font=vf,fill=col)
        if k: d.line((L+cw*k,ry+6,L+cw*k,ry+112),fill=LGREY,width=3)
    sf=f(B,40); st="카톡 '휴대뽐' 검색 · 전국 택배개통"; sw=d.textlength(st,font=sf)
    d.text(((W-sw)/2,bottom-strip+16),st,font=sf,fill=BYEL)
    print('banner top',top)
    return im


def overlay(path,lines,sub=None,top=230):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for yy in range(0,900):
        a=int(215*max(0,1-yy/900)); d.line((0,yy,W,yy),fill=(20,14,24,a))
    header(d,dark=True)
    y=rich(d,top,lines,104,24)
    if sub: y=ctext(d,y+30,sub,f(R,54),(240,232,244),16)
    print(path,'text bottom',y); im.save(path)

def overlay_low(path,lines,sub=None,top=1080):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for yy in range(950,1470):
        a=int(225*min(1,(yy-950)/160)); d.line((0,yy,W,yy),fill=(20,14,24,a))
    for yy in range(0,200):
        a=int(160*(1-yy/200)); d.line((0,yy,W,yy),fill=(20,14,24,a))
    header(d,dark=True)
    y=rich(d,top,lines,100,20)
    if sub: y=ctext(d,y+18,sub,f(R,50),(240,232,244),14)
    print(path,'low text bottom',y); im.save(path)

# ===== 2026-12-31 유심 비밀번호(SIM PIN): 폰은 잠갔는데 유심은? (실사: face_stop_hand 0~3.4 / two_phones_tap 0.3~3.7) =====
overlay_low(OUT+'/o0.png',[[("폰은 잠갔는데",WHITE)],[("유심",YEL),("은요?",WHITE)]],"유심만 빼 가면 다른 폰에서 쓸 수 있어요",top=1060)
overlay_low(OUT+'/o5.png',[[("이건 몰랐죠?",YEL)],[("PIN 3번 틀리면 ",WHITE),("PUK",YEL)]],"PUK 10번 틀리면 유심 폐기 (삼성 안내)",top=1060)
cards={}
cards[1]=card(1,"유심 비밀번호 · PIN",[[("유심에도",INK)],[("비밀번호가 있어요",BRAND)]],"'SIM 카드 잠금'을 켜 두면\n폰을 다시 켜거나 유심을 빼면\nPIN을 넣어야만 쓸 수 있어요\n(Apple 안내)",body_size=46)
cards[2]=card(2,"갤럭시 · 삼성 안내",[[("갤럭시는",INK)],[("여기서 켜요",BRAND)]],"설정 → 연결 → SIM 관리자 →\n추가 SIM 카드 설정 →\nSIM 카드 보안 → SIM 카드 잠금\n(기종·버전마다 메뉴가 다를 수 있어요)",body_size=42)
cards[3]=card(3,"아이폰 · Apple 안내",[[("아이폰은",INK)],[("셀룰러에서",BRAND)]],"설정 → 셀룰러 → SIM PIN 켜기\n듀얼 SIM이면 번호를 먼저 고르고\nSIM PIN을 켜요",body_size=46)
cards[4]=card(4,"처음 PIN은?",[[("처음 번호는",INK)],[("보통 0000",BRAND)]],"삼성전자서비스 안내 기준이에요\n모르면 절대 추측하지 말고\n통신사에 먼저 확인하세요 (Apple)\n켠 뒤엔 나만 아는 번호로 변경",body_size=44)
cards[6]=card(6,"잠겼다면 · 삼성 안내",[[("PUK 번호는",INK)],[("유심 카드에",BRAND)]],"유심이 붙어 있던 플라스틱 카드의\n8자리 번호, 또는 통신사 홈페이지\n(SKT: my T › 나의 가입 정보)\n어려우면 대리점 방문",body_size=42)
cards[7]=card(7,"휴대뽐 택배개통",[[("기기 먼저 받고",INK)],[("확인 후 개통",BRAND)]],"전국 어디서나 · 카톡에서 '휴대뽐' 검색",cta=True,body_size=44)
for k,v in cards.items(): v.save(f'{OUT}/s{k}.png')
bn=banner(); bn.save(f'{OUT}/banner.png')

import subprocess
CD=os.environ.get('CLIPS',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','clips'))
def run(a): subprocess.run(['ffmpeg','-loglevel','error','-y']+a,check=True)
D=3.4
for k,clip,ss in ((0,'face_stop_hand_3s.mp4',0.0),(5,'two_phones_tap_4s.mp4',0.3)):
    run(['-ss',str(ss),'-t',str(D),'-i',os.path.join(CD,clip),'-i',f'{OUT}/o{k}.png','-filter_complex','[0:v]scale=1080:1920,fps=30,setsar=1,tpad=stop_mode=clone:stop_duration=1[v];[v][1:v]overlay=0:0,format=yuv420p','-an','-t',str(D),'-c:v','libx264','-preset','veryfast','-crf','20',f'{OUT}/c{k}.mp4'])
for k in cards:
    run(['-loop','1','-i',f'{OUT}/s{k}.png','-vf',"zoompan=z='min(zoom+0.0006,1.04)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=102:s=1080x1920:fps=30,format=yuv420p",'-frames:v','102','-c:v','libx264','-preset','veryfast','-crf','20',f'{OUT}/c{k}.mp4'])
ins=[]
for k in range(N): ins+=['-i',f'{OUT}/c{k}.mp4']
fc=''; prev='[0:v]'
for k in range(1,N):
    off=round(k*(D-0.4),2); lab=f'[x{k}]'
    fc+=f"{prev}[{k}:v]xfade=transition=slideleft:duration=0.4:offset={off}{lab};"; prev=lab
fc+=f"{prev}[{N}:v]overlay=0:0,format=yuv420p[out]"
total=N*D-(N-1)*0.4
run(ins+['-i',f'{OUT}/banner.png','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-filter_complex',fc,'-map','[out]','-map',f'{N+1}:a','-t',str(total),'-c:v','libx264','-preset','veryfast','-crf','21','-r','30','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',f'{OUT}/reel.mp4'])
run(['-ss','1.5','-i',f'{OUT}/reel.mp4','-frames:v','1','-q:v','2',f'{OUT}/cover.jpg'])
print('done',total)
