# 2026-12-27 깡픽스 작업 노트

실행: 07:31 KST 시작. 06:00~07:59 창 중 남은 시간이 짧아 "지금부터 10~40분 뒤" 규칙 적용 (07:53 / 08:16).

## Gemini 시도 기록
- 07:32 KST: show()=false, isVisible=false, visibilityState=visible. 로그인 정상(업무 Pro).
  - boc-sejong-question: 07:34 전송(재시도 없음), 생성 약 37초, 캡처 재시도 없음
  - kim-younghee-daesang: 07:35 전송(재시도 없음), 생성 약 40초, 캡처 재시도 없음
- 15분 재시도 예약 없음. 탭 닫음.

## 이슈 1 (1순위) 정치 boc-sejong-question — 3장 (원인: 174곳 이전 발표 → 과정: 대통령 공개질의 → 결과: 국민의힘 반박·연말 국회)
- 아시아경제 https://view.asiae.co.kr/article/2026122615195993315 — 26일 오후 X 게시 '국민의힘에 드리는 공개질의', 2022년 김진태 후보 춘천 유치 공약·당 지도부 강원 주요 공약, "이전을 재검토할 수도 있다", 한은 독립성 우려 반대, 금융위 내년 하반기 세종 이전과 연계
- 아시아경제 https://view.asiae.co.kr/article/2026122617092443672 — 민주당 23일 한은법 개정안 발의, 국민의힘 다음 날 한은 제외 법안, 청년고용촉진특별법 필버 철회 요청, 정점식 원내대표 탄핵소추 취소 결의안 요구
- 디지털타임스 https://www.dt.co.kr/article/12102453 — 박성훈 수석대변인 "일방통행식 의사결정"·"물타기", 장동혁 대표 "결정해 놓고 책임 전가", 청년고용법 3% 의무고용 2029년 말까지 연장안, 29일 본회의
- 서울경제 https://www.sedaily.com/article/20131179 — X 게시 확인, 김진태 지사 취임 후 이전 요청 발언
- 더팩트 https://news.tf.co.kr/read/ptoday/2404732.htm — 23일 2차 이전 계획: 340곳 중 174곳·약 3만5천 명, 2027년 하반기 시작, 한은 세종(시기·범위 미정), 세종행 27곳
- 동일 보도: 뉴스토마토 http://www.newstomato.com/ReadNews.aspx?no=1325398 , 아이뉴스24 https://m.inews24.com/v/9992157 , 경기일보 https://www.kyeonggi.com/article/20261226580086 , 강원도민일보 https://www.kado.net/news/articleView.html?idxno=2093814 (제목 확인)
- 성향: 디지털타임스(보수 성향 경제지)·뉴스토마토(진보 성향)·아시아경제·서울경제 공통 보도

## 이슈 2 연예 kim-younghee-daesang — 1장 (공식 시상 결과, 단순 사실)
- 엑스포츠뉴스 https://www.xportsnews.com/article/2232637 — 26일 KBS홀, KBS 40주년, MC 신동엽·나연·성시경, 2009 MBC·2010 KBS 공채, 맥줏집 스탠드업·코미디 연극 애드리브, 대상 후보 7인, 최고의 프로그램상 '살림하는 남자들', 인기상 김재중·이찬원
- 텐아시아 https://www.tenasia.co.kr/article/2026122733664 — "긴 시간 터널 속에서 제가 누구보다 저를 미워했는데", "지독하게 외로웠고 힘들었다", 후배들에게 지치지 않는 힘
- 한국경제 https://www.hankyung.com/article/202612273372H — 대상 수상 (제목 확인)

## 제외한 후보
- 경제: 토요일이라 장 없음, 공공기관 이전(23일)은 24시간 밖 → 이슈 1 배경으로만 사용
- 29일 본회의·일몰법: 12/26 게시와 중복

## 이미지 프롬프트 (S = 공통 문구, 모든 프롬프트 끝에 붙임)
### boc-sejong-question
1. 직관적 상징 — 크레인에 매달려 옮겨지는 은행 건물: "Symbolic editorial illustration of a classical columned bank building hanging from a giant crane hook, being carried over a dark landscape toward a distant glowing orange horizon, minimal flat graphic style, S"
2. [추천·생성] 개념적 — 두 도시 사이 저울 위 은행 건물과 오렌지 물음표: "Conceptual editorial illustration of a small classical columned bank building placed on one pan of a large antique balance scale, the scale hovering between two miniature landscapes, one a lakeside city surrounded by mountains, the other a modern planned administrative town, a giant glowing orange question mark rising behind the scale, symbolic flat graphic style, S" — 이유: '춘천은 되고 세종은?'이라는 질문 구도를 한 장면에 담음
3. 현장감 — 밤 고속도로를 달리는 트럭 위 은행 정면: "Editorial illustration of a flatbed truck carrying a classical bank facade along an empty night highway, orange tail lights streaking, distant city glow, cinematic graphic style, S"
### kim-younghee-daesang
1. 직관적 상징 — 빈 무대 위 트로피와 스포트라이트: "Symbolic editorial illustration of a single trophy on an empty stage under one vivid orange spotlight, dark curtains, minimal graphic style, S"
2. [추천·생성] 개념적 — 긴 터널 끝에 빛나는 마이크와 트로피: "Conceptual editorial illustration of a long dark tunnel seen from inside, at the far exit a single vintage stage microphone on a stand glows in a burst of vivid orange spotlight, a simple trophy silhouette resting at the foot of the stand, symbolic flat graphic style with soft grain, S" — 이유: 수상 소감의 '긴 터널'과 첫 대상을 함께 보여줌
3. 현장감 — 작은 맥줏집 무대의 스탠드업 뒷모습: "Editorial illustration of a comedian seen only from behind as a silhouette, standing at a microphone on a tiny pub stage facing a dim crowd, warm orange stage light, cinematic graphic style, S"

## 예약 결과
- boc-sejong-question: 2026-12-27 07:53 KST, Metricool id 487418072 — https://app.metricool.com/planner/calendar?blogId=8479271&openWithPostUuid=8461861441595852831
- kim-younghee-daesang: 2026-12-27 08:16 KST, Metricool id 487418084 — https://app.metricool.com/planner/calendar?blogId=8479271&openWithPostUuid=7069950437203397216
