# 2026-12-25 깡픽스 작업 노트

실행: 10:08 KST 시작. 06:00~07:59 창이 지나 "지금부터 10~40분 뒤" 규칙 적용.

## Gemini 시도 기록
- 1차 10:11 KST: show()=false, isVisible=false, visibilityState=visible. 로그인 상태 정상(업무 Pro 계정).
  - student-march: 첫 클릭 후 user-query 미표시 → 재클릭으로 전송, 생성 약 50초, 캡처 재시도 없음
  - gabi-news: 첫 클릭 후 user-query 미표시 → 재클릭으로 전송, 생성 약 51초, 캡처 재시도 없음
- 재시도(15분 예약) 없음. 탭 닫음.
- 참고: npm i 전에 1차 렌더링을 해 기본 폰트로 찍혀서, npm i 후 다시 렌더링함.

## 이슈 1 (1순위) 정치 student-march — 3장 (원인: 탄핵소추 → 과정: 대학생 행진·학생총회 → 결과: 여야 엇갈린 대응)
- 노컷뉴스 https://nocutnews.co.kr/news/6626573 — 23일 신촌 연세로 출정, 20시 출발·21:52 국회 도착, 주최 '민주헌정질서 수호를 위한 전국 대학 총학생회 공동행동', 32개 대학 시국선언("사법부에 가한 정치 보복", 국회는 대법원 상급기관 아님), 김민석 대표 대화 추진·탄핵 대상은 조 대법원장 개인, 학생 측 당일 정치인 면담 거절·이른 시일 대화 자리, 장동혁 "정치 아닌 정의", 정점식 반성 발언, 29일 본회의
- 이투데이 https://www.etoday.co.kr/news/view/2664848 — 주최 측 추산 5000명(신촌)·8500명(22시 국회 앞), 약 4km, 22:53 종료·부상자 없음, 전남대 2103명 중 1914명(91.0%) 찬성, 24일 오전 기준 20개 대학 의결
- 뉴스핌 https://www.newspim.com/news/view/20261224000760 — 장동혁 4박 5일 도보 행진 일정(24~28일), 서울 출근길 피켓 시위, 민주당 "무겁게 받아들인다"
- 부산일보 https://www.busan.com/view/busan/view.php?code=2026122410274982389 — 공주→국회 약 194km, 28일 도착 예정
- 아주경제 https://www.ajunews.com/view/20261224163305725 — 민주당 탄핵소추단 기자간담회, 국힘 장외 여론전
- 머니투데이 https://www.mt.co.kr/politics/2026/12/23/2026122321474165582 — 국민의힘 반응 (제목 확인)
- 성향: 노컷뉴스(중도진보), 이투데이·머니투데이(경제지), 뉴스핌·부산일보·아주경제 공통 보도

## 이슈 2 연예 gabi-news — 1장 (본인 공식 발표, 단순 사실)
- SPOTV뉴스 https://www.spotvnews.co.kr/news/articleView.html?idxno=1026702 — 24일 유튜브 채널 글·영상, 3살 연하 싱어송라이터 장태인, 피넛 소개, 약 2년 교제, 18주 차, 결혼식 2년 뒤, "내 인생 최고의 남자", 커리어 육아 중심으로 안 바꿈
- 조이뉴스24 https://www.joynews24.com/view/9992002 , https://www.joynews24.com/view/9992042 — 결혼식 2년 뒤, "예비 신랑·아이에게 안 좋은 말은 아껴달라"
- 스타뉴스 https://www.starnewskorea.com/star/2026/12/24/2026122417510990150 — 18주 차, 결혼 발표 (제목 확인)

## 제외한 후보
- 경제: 24일 코스피 0.4% 상승(화제성 낮음), '1인당 GDP 5만 달러' 기사(서울신문 자체 추산·S&P 3일자 자료라 24시간 내 새 사건 아님) → 오늘 경제 이슈 없음

## 이미지 프롬프트 (S = 공통 문구, 실제 프롬프트 끝에 모두 붙임)
### student-march
1. [추천·생성] 현장감 — 밤 다리를 건너는 학생들 뒷모습 실루엣: "Editorial illustration of a long crowd of young students seen only from behind as silhouettes, walking across a wide river bridge at night toward a distant domed parliament building, many of them holding small glowing orange lights, cinematic wide angle, symbolic graphic style, S" — 이유: 표지 '국회까지' 행진 장면을 그대로 보여줌
2. 개념적 — 책·가방에서 정부 건물로 이어지는 오렌지 발자국: "Symbolic editorial illustration of a pile of open textbooks and backpacks in the foreground with a single glowing orange path of footprints leading from them toward a distant domed government building, minimal graphic style, S"
3. 직관적 상징 — 대학 학사모 위에 놓인 의사봉: "Symbolic editorial illustration of a graduation cap resting on a dark table beside a wooden gavel, a thin orange light beam falling across both, clean graphic style, S"
- 생성 결과의 돔 건물이 실제 부다페스트 국회의사당과 비슷한 모양. 글자·로고 없음.
### gabi-news
1. [추천·생성] 직관적 상징 — 결혼반지 두 개와 아기 털신: "Symbolic editorial illustration of two simple wedding rings resting beside a tiny pair of knitted baby shoes on a dark velvet surface, soft warm glow, a single small orange heart-shaped light above them, clean minimal graphic style, S" — 이유: '결혼+임신' 겹경사를 한 장면에 담음
2. 개념적 — 두 개의 빛줄기가 만나 작은 별 하나를 만드는 장면: "Conceptual editorial illustration of two ribbons of warm light curving through darkness and meeting to form one small glowing orange star, minimal graphic style, S"
3. 현장감 — 조명 켜진 연습실에 놓인 댄스화와 아기 털신(뒷모습 없이 소품만): "Editorial illustration of an empty dance studio at night with a pair of sneakers and a tiny pair of knitted baby shoes side by side on the wooden floor under a single orange spotlight, cinematic, S"

## 예약 결과
- student-march: 2026-12-25 10:34 KST — https://app.metricool.com/planner/calendar?blogId=8479271&openWithPostUuid=-3945397150711264169
- gabi-news: 2026-12-25 10:54 KST — https://app.metricool.com/planner/calendar?blogId=8479271&openWithPostUuid=1582704582151654620
