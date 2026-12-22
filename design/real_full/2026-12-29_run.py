# 12/29 선택약정 + 추가지원금 (전 장면 실사, 저장소 clips만 사용)
import os,sys,shutil
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from PIL import ImageFont,ImageDraw
import fullreal as F; S=F.S
if not os.path.exists(F.B):  # Noto CJK가 없는 환경: WenQuanYi + 같은 색 외곽선으로 굵게
    WQ='/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
    F.f=lambda p,s: ImageFont.truetype(WQ,s)
    _t=ImageDraw.ImageDraw.text
    def text(self,xy,t,font=None,fill=None,stroke_width=0,stroke_fill=None,**k):
        b=max(1,round(font.size/38))
        if stroke_width: _t(self,xy,t,font=font,fill=stroke_fill,stroke_width=stroke_width+b,stroke_fill=stroke_fill,**k)
        _t(self,xy,t,font=font,fill=fill,stroke_width=b,stroke_fill=fill,**k)
    ImageDraw.ImageDraw.text=text
F.MODE='hyudaebbom'
U='unbox_topdown_62s.mp4'; P='pack_parcel_10s.mp4'
sc=[
S(U,19.5,'요금 25% 할인받으면|[지원금은 0원]?','아직 이렇게 알고 계세요?'),
S(U,27.5,'매장 [추가지원금]은|같이 받을 수 있어요','2025년 7월 22일부터 바뀐 규칙'),
S(U,40,'통신사 지원금 ↔ 25% 할인|여기선 [하나만] 선택','공통지원금과 선택약정은 중복 안 돼요'),
S(U,42.3,'추가지원금은|[매장마다] 달라요','기종·요금제에 따라 없을 수도 있어요'),
S(U,44.6,'고르기 전 [계산]은 이렇게','월 요금 × 25% × 약정 개월 수\nvs 통신사 지원금'),
S(U,2.0,'계약 전 [꼭] 물어보세요','누가 · 얼마를 · 어떤 조건으로 주는지'),
S(U,59.4,'말로만 한 약속 말고|[계약서]에 적어 두기','요금제 유지 조건까지 확인'),
S(P,3.2,'폰 바꿀 땐|[휴대뽐]',"기기 먼저 받고 개통 · 카톡 '휴대뽐' 검색",blur=True),  # 송장 번호 가림
]
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
print(F.build(sc,out+'/reel.mp4',tmp=out+'/w'))
