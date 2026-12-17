import sys; sys.path.insert(0,'/home/claude/hyudaebbom-media/design/real_full')
from fullreal import *
Y=YEL; Wt=WHITE
scenes=[
 dict(clip='face_two_phones_4s.mp4',ss=0.0,pos='low',lines=[[("통신사 포인트,",Wt)],[("12월 31일",Y),("에 사라져요",Wt)]]),
 dict(clip='unbox_topdown_62s.mp4',ss=2.0,lines=[[("올해 남은 포인트",Wt)],[("지금 ",Wt),("확인",Y),("하세요",Wt)]]),
 dict(clip='unbox_topdown_62s.mp4',ss=40.0,lines=[[("SKT · LG U+",Y)],[("12/31 자정 소멸",Wt)]],sub="1월 1일 지급, 남은 건 이월 안 돼요"),
 dict(clip='phone_place_4s.mp4',ss=0.2,lines=[[("KT는",Y)],[("앱에서 꼭 확인",Wt)]],sub="정책·가입 시점마다 달라요"),
 dict(clip='unbox_topdown_62s.mp4',ss=46.0,lines=[[("포인트만이",Wt)],[("아니에요",Y)]],sub="영화·편의점 '연 ○회' 혜택도\n해를 넘기면 끝나요"),
 dict(clip='unbox_topdown_62s.mp4',ss=28.0,lines=[[("1분 확인법",Y)]],sub="T멤버십 · KT멤버십 · U+one 앱\n남은 포인트·혜택 횟수 확인",size=104),
 dict(clip='unbox_topdown_62s.mp4',ss=52.0,lines=[[("받은 포인트",Wt)],[("절반 넘게 ",Y),("버려져요",Wt)]],sub="한 해 8만1천 점 받아 3만3천 점 사용\n(한국소비자원 2017)"),
 dict(clip='pack_parcel_10s.mp4',ss=2.0,lines=[[("부모님 포인트도",Wt)],[("같이 확인",Y),(" 해 드리세요",Wt)]]),
 dict(clip='pack_parcel_10s.mp4',ss=5.5,lines=[[("폰 바꿀 땐",Wt)],[("휴대뽐",Y)]],sub="기기 먼저 받고 개통 · 카톡 '휴대뽐' 검색"),
]
print(build(scenes,'/tmp/rf/reel_1218.mp4'))
