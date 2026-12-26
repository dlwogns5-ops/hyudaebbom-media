import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import fullreal as F; S=F.S
out=sys.argv[1]
U='unbox_topdown_62s.mp4'
sc=[
 S('face_stop_hand_3s.mp4',0,'중고폰 사기 전|[잠깐!]','산 뒤에 갑자기 막힐 수 있어요'),
 S(U,40.3,'판매자가 나중에|[분실신고] 하면?','산 사람은 폰을 못 쓰게 돼요'),
 S('face_point_screen_3s.mp4',0,'먼저 [*#06#]','전화 앱에 누르면\n폰 고유번호(IMEI)가 나와요'),
 S('two_phones_tap_4s.mp4',1.2,'[분실·도난] 조회|돈 보내기 전에','스마트초이스에서 IMEI로 확인'),
 S('face_look_phone_up_4s.mp4',1.2,'여기서 끝이 아니에요|[확인서]도 받으세요',"이름은 '거래사실 확인서'"),
 S('phone_place_4s.mp4',0.6,'부당하게 막혀도|[차단 해제] 요청 가능','판매자·구매자 둘 다 본인확인'),
 S('face_point_camera_8s.mp4',5.2,'중고폰 살 친구에게|[공유]해 주세요','저장해 두고 거래할 때 꺼내 보세요'),
 S('pack_parcel_10s.mp4',5.5,'새 폰 고민되면|[휴대뽐]',"기기 먼저 받고 개통 · 카톡 '휴대뽐' 검색"),
]
print(F.build(sc,out,tmp=os.path.join(os.path.dirname(out),'w')))
