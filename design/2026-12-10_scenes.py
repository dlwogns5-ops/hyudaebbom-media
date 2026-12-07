import os
FD=os.environ.get('FONT_DIR','/usr/share/fonts/opentype/noto')+'/'
from PIL import Image, ImageDraw, ImageFont
import os
import sys; OUT=sys.argv[1] if len(sys.argv)>1 else '/home/claude/build/out'; os.makedirs(OUT,exist_ok=True)
W,H=1080,1920
B=FD+'NotoSansCJK-Black.ttc'; R=FD+'NotoSansCJK-Bold.ttc'; M=FD+'NotoSansCJK-Medium.ttc'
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

scenes=[]
# 0 hook (dark)
im=Image.new('RGB',(W,H),INK); d=ImageDraw.Draw(im); header(d,dark=True)
tf=f(R,46); t="Apple · 삼성 공식 안내"; tw=d.textlength(t,font=tf)
d.rounded_rectangle(((W-tw)/2-40,300,(W+tw)/2+40,392),radius=46,fill=BRAND); d.text(((W-tw)/2,311),t,font=tf,fill=WHITE)
y=rich(d,480,[[("폰 팔기 전,",WHITE)],[("'초기화'",YEL),("만 하면",WHITE)],[("끝일까요?",WHITE)]],100,26)
y=ctext(d,y+50,"순서 틀리면 내 정보가 남거나\n새 주인 폰이 잠길 수 있어요",f(R,54),(220,210,226),18)
print('hook bottom',y)
scenes.append(im)
scenes.append(card(1,"순서가 중요해요",[[("백업 → 계정 정리",INK)],[("→ 초기화",BRAND)]],"① 데이터 백업·옮기기\n② 계정 로그아웃·삭제\n③ 설정에서 전체 초기화\n④ 유심·메모리카드 빼기",body_size=46))
scenes.append(card(2,"① 백업 먼저",[[("초기화하면",INK)],[("되돌릴 수 없어요",BRAND)]],"아이폰: iCloud 또는 컴퓨터에 백업\n갤럭시: Smart Switch로 새 폰에 옮기기\n메신저 대화는 앱 안에서\n따로 백업했는지 확인!",body_size=44))
scenes.append(card(3,"② 계정 정리",[[("로그아웃부터",INK)],[("먼저 하세요",BRAND)]],"아이폰: Apple Watch 페어링 해제\niCloud·App Store 로그아웃\n갤럭시: 구글·삼성 계정 로그아웃\n(로그아웃 전 백업 필수)",body_size=44))
scenes.append(card(4,"계정 그대로 두면?",[[("새 주인 폰이",INK)],[("잠길 수 있어요",BRAND)]],"초기화 후 이전 계정 비밀번호를\n물어볼 수 있어요\n(아이폰 활성화 잠금 · 구글 FRP)\n비밀번호도 미리 확인해 두세요",x=True,body_size=44))
scenes.append(card(5,"③ 전체 초기화",[[("설정 메뉴에서",INK)],[("이렇게 지워요",BRAND)]],"아이폰: 설정 → 일반 →\n전송 또는 iPhone 재설정 →\n모든 콘텐츠 및 설정 지우기\n갤럭시: 설정 → 일반 관리 →\n초기화 → 디바이스 전체 초기화",body_size=42))
scenes.append(card(6,"④ 마지막 체크",[[("건네기 전",INK)],[("이것만 확인",BRAND)]],"□ 유심·메모리카드 뺐나요?\n□ eSIM도 함께 지웠나요?\n□ 켜 보면 첫 설정 화면인가요?\n※ 메뉴 이름은 기종·버전마다 달라요",body_size=44))
scenes.append(card(7,"폰 바꿀 땐 휴대뽐",[[("새 폰 개통 궁금하면,",INK)],[("카톡으로 물어보세요",BRAND)]],"전국 택배개통 · 기기 먼저 받고 개통",cta=True,body_size=46))
bn=banner(); bn.save(f'{OUT}/banner.png')
for i,s in enumerate(scenes): s.save(f'{OUT}/s{i}.png')
cov=scenes[0].convert('RGBA'); cov.alpha_composite(bn); cov.convert('RGB').save(f'{OUT}/cover.jpg',quality=93)
