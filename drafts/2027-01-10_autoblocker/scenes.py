from PIL import Image, ImageDraw, ImageFont
import os
OUT=os.environ.get('OUT','/home/claude/build/r0109'); os.makedirs(OUT,exist_ok=True)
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

# ===== 2027-01-09 갤럭시 '보안 위험 자동 차단'(Auto Blocker): 출처 불명 앱·USB 악성 명령·악성 이미지 차단, 예전 폰은 꺼져 있을 수 있음 (실사: face_point_screen 0~2.4 슬로우, unbox 44.0~47.4) =====
overlay_low(OUT+'/o0.png',[[("모르는 앱이",WHITE)],[("몰래 깔린다?",YEL)]],"갤럭시엔 막는 스위치가 있어요",top=1060)
overlay(OUT+'/o6.png',[[("누가 전화로",WHITE)],[("'이거 꺼 주세요'",YEL)],[("하면 끊으세요",WHITE)]],"설치 막는 스위치를 끄라는 건\n앱을 깔게 하려는 거예요",top=250)
cards={}
cards[1]=card(1,"갤럭시 · 삼성 공식 안내",[[("보안 위험",INK)],[("자동 차단",BRAND)]],"Play 스토어 · 갤럭시 스토어가 아닌\n곳에서 받은 앱은 설치를 막아요\n문자 링크로 받은 설치 파일도요",body_size=44)
cards[2]=card(2,"같이 막아 주는 것",[[("케이블 · 사진까지",INK)],[("막아 줘요",BRAND)]],"USB 케이블로 들어오는 악성 명령\n메시지로 온 악성 의심 이미지\n삼성이 인증하지 않은 비공식 업데이트",body_size=44)
cards[3]=card(3,"켜는 법 · 1분",[[("설정에서",INK)],[("스위치 하나",BRAND)]],"설정 → 보안 및 개인정보 보호\n→ 보안 위험 자동 차단 → 켜기\n(기종 · 버전에 따라 메뉴 이름이\n조금 다를 수 있어요)",body_size=44)
cards[4]=card(4,"이건 몰랐죠?",[[("예전 폰은",INK)],[("꺼져 있을 수도",BRAND)]],"One UI 6.1.1 이상으로 나온 폰은\n처음부터 켜져 있지만\n예전 버전에서 업데이트한 폰은\n원래 설정이 그대로 남아요",body_size=44)
cards[5]=card(5,"더 강하게 · 최대 제한",[[("최대 제한은",INK)],[("알고 켜세요",BRAND)]],"앱 검사 · 메시지 링크 미리보기 차단\n보안 없는 와이파이 자동 연결 차단\n대신 일부 업무 앱이 안 될 수 있고\n2G만 되는 곳에선 통화가 안 돼요",body_size=42)
cards[7]=card(7,"휴대뽐 택배개통",[[("새 폰 받으면",INK)],[("보안 설정부터",BRAND)]],"기기를 먼저 받고 확인 후 개통\n전국 어디서나 · 카톡에서 '휴대뽐' 검색",cta=True,body_size=42)
for k,v in cards.items(): v.save(f'{OUT}/s{k}.png')
bn=banner(); bn.save(f'{OUT}/banner.png')


import subprocess
CD=os.environ.get('CLIPS',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','clips'))
def run(a): subprocess.run(['ffmpeg','-loglevel','error','-y']+a,check=True)
D=3.4
for k,clip,ss,dur,sp in ((0,'face_point_screen_3s.mp4',0.0,2.4,D/2.4),(6,'unbox_topdown_62s.mp4',44.0,D,1.0)):
    run(['-ss',str(ss),'-t',str(dur),'-i',os.path.join(CD,clip),'-i',f'{OUT}/o{k}.png','-filter_complex',f'[0:v]setpts={sp:.4f}*PTS,scale=1080:1920,fps=30,setsar=1,tpad=stop_mode=clone:stop_duration=1[v];[v][1:v]overlay=0:0,format=yuv420p','-an','-t',str(D),'-c:v','libx264','-preset','veryfast','-crf','20',f'{OUT}/c{k}.mp4'])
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
