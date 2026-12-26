import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import fullreal as F; S=F.S
out=sys.argv[1]
sc=[
 S('face_surprised_2s.mp4',0,'2년 약정 끝났는데|[폰값]이 남았다고요?'),
 S('two_phones_tap_4s.mp4',0.6,'[약정]과 [할부]는|따로예요','약정 24개월 + 할부 36개월이면\n폰값은 1년 더 내요'),
 S('contract_pen_circle_3s.mp4',0,'100만원 · 36개월 할부|2년 뒤 [약 35만원] 남아요','연 5.9% 원리금 균등 계산 예시',blur=True),
 S('face_show_phone_back_4s.mp4',0,'할부가 길면|[이자]도 늘어요','100만원 기준 24개월 약 6만3천원\n36개월 약 9만4천원'),
 S('face_look_phone_up_4s.mp4',0.8,'통신사 옮겨도|[남은 할부금]은 그대로'),
 S('face_point_screen_3s.mp4',0,'내 할부 남은 기간|[지금 확인]','통신사 앱 또는 고객센터 114'),
 S('face_point_camera_8s.mp4',5.2,'새 폰 계약 전|[할부 개월 수] 꼭 보기','저장해 두고 계약할 때 꺼내 보세요'),
 S('pack_parcel_10s.mp4',5.5,'폰 바꿀 땐|[휴대뽐]',"기기 먼저 받고 개통 · 카톡 '휴대뽐' 검색"),
]
_b=F.subprocess.run
def run(a,**k):  # 가격표는 기본 블러로 숫자가 읽혀서 더 세게
    return _b([x.replace('boxblur=10:2','boxblur=28:3') if isinstance(x,str) else x for x in a],**k)
F.subprocess.run=run
print(F.build(sc,out,tmp=os.path.join(os.path.dirname(out),'w')))
