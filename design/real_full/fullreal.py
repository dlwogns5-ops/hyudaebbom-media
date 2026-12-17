# 풀 실사 릴스 템플릿: 모든 장면이 실사 영상 + 자막형 큰 글씨 (흰 카드 없음)
import os, subprocess, json, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
REPO=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src=open(os.path.join(REPO,'design/2026-12-17_scenes.py'),encoding='utf-8').read().split('# =====')[0]
exec(src)
CL=os.path.join(REPO,'clips')

def tline(d,y,segs,size,stroke=7):
    fo=f(B,size); tw=sum(d.textlength(t,font=fo) for t,_ in segs); x=(W-tw)/2
    for t,col in segs:
        d.text((x,y),t,font=fo,fill=col,stroke_width=stroke,stroke_fill=(15,10,18)); x+=d.textlength(t,font=fo)
    return y+size+18

def caption_png(path,lines,sub=None,pos='mid',size=96):
    """lines: [[(text,color),...],...]  pos: mid(얼굴 없는 영상) / low(얼굴이 위쪽인 영상)"""
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for yy in range(0,230):  # 위쪽 로고 뒤 살짝 어둡게
        d.line((0,yy,W,yy),fill=(10,8,14,int(150*(1-yy/230))))
    header(d,dark=True)
    n=len(lines); h=n*(size+18)+(len(sub.split('\n'))*62+12 if sub else 0)
    top={'mid':560,'low':1440-h-40,'high':300}[pos]
    # 글씨 뒤 반투명 띠
    pad=34
    box=Image.new('RGBA',(W,H),(0,0,0,0)); bd=ImageDraw.Draw(box)
    bd.rounded_rectangle((40,top-pad,W-40,top+h+pad-10),radius=40,fill=(12,8,16,150))
    im=Image.alpha_composite(box,im); d=ImageDraw.Draw(im)
    y=top
    for segs in lines: y=tline(d,y,segs,size)
    if sub:
        sf=f(R,50); 
        for s in sub.split('\n'):
            sw=d.textlength(s,font=sf); d.text(((W-sw)/2,y+6),s,font=sf,fill=(235,228,240),stroke_width=4,stroke_fill=(15,10,18)); y+=62
    im.save(path); return top,y

def build(scenes,out,dur=2.3,tmp='/tmp/rf'):
    """scenes: list of dict(clip, ss, lines, sub, pos, blur)"""
    os.makedirs(tmp,exist_ok=True)
    banner().save(f'{tmp}/banner.png')
    parts=[]
    for i,s in enumerate(scenes):
        png=f'{tmp}/cap{i}.png'; caption_png(png,s['lines'],s.get('sub'),s.get('pos','mid'),s.get('size',96))
        mp4=f'{tmp}/p{i}.mp4'
        blur=',boxblur=10:2' if s.get('blur') else ''
        # 살짝 줌인(1.00→1.06) + 글씨는 0.15초 페이드인
        vf=(f"[0:v]scale=1080:1920,setsar=1,fps=30{blur},"
            f"scale=1188:2112,crop=1080:1920:'(iw-1080)/2*(1-t/{dur})+ (iw-1080)/2*0':'(ih-1920)/2',"
            f"zoompan=z='1+0.06*on/{int(dur*30)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30[v];"
            f"[1:v]format=rgba,fade=in:st=0:d=0.15:alpha=1[c];[v][c]overlay=0:0,format=yuv420p")
        subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(s['ss']),'-t',str(dur),'-i',f"{CL}/{s['clip']}",
                        '-loop','1','-t',str(dur),'-i',png,'-filter_complex',vf,'-an','-r','30',
                        '-c:v','libx264','-preset','veryfast','-crf','20',mp4],check=True)
        parts.append(mp4)
    lst=f'{tmp}/list.txt'; open(lst,'w').write(''.join(f"file '{p}'\n" for p in parts))
    total=round(dur*len(scenes),2)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',lst,'-i',f'{tmp}/banner.png',
                    '-f','lavfi','-t',str(total),'-i','anullsrc=r=44100:cl=stereo',
                    '-filter_complex','[0:v][1:v]overlay=0:0,format=yuv420p[o]','-map','[o]','-map','2:a',
                    '-t',str(total),'-r','30','-c:v','libx264','-preset','veryfast','-crf','21','-c:a','aac','-movflags','+faststart',out],check=True)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss','1.2','-i',out,'-frames:v','1','-q:v','2',out.replace('.mp4','_cover.jpg')],check=True)
    return total
