# 2026-12-29 깡픽스 작업 노트

실행: 08:24 KST 시작. 06:00~07:59 창이 지나 "지금부터 10~40분 뒤" 규칙 적용 (09:09 / 09:32 / 10:02, 이슈 간 20분 이상).

## Gemini 시도 기록 (08:29~08:32 KST)
- show()=false, isVisible=false, visibilityState=visible. 로그인 정상(업무 Pro). 탭은 active 없이 열림.
- kospi-tax-selloff: 전송 재시도 0회, 생성 약 51초, 캡처 재시도 없음
- han-junho-appointment: 전송 재시도 1회(버튼 재클릭으로 성공), 생성 약 49초, 캡처 재시도 없음
- bts-stalking-legal: 전송 재시도 2회(재클릭 시 버튼 없음 → Enter, user-query 1개 확인), 생성 약 40초, 캡처 재시도 없음
- 15분 재시도 예약 없음. 탭 닫음.
- han-junho 배경은 위쪽 200px를 어둡게 덮어 상단 헤더 가독성 확보.

## 이슈 1 (1순위) 경제 kospi-tax-selloff — 3장 (원인: 대주주 양도세 마지막 매도일 + 미국 수출통제법 → 과정: 개인 2조 매도 → 결과: 반도체 대형주 하락·법안 시행 여부)
- 한국경제TV https://www.wowtv.co.kr/NewsCenter/News/Read?articleId=A202612280172 — 종가 5,139.09(-2.05%), 개인 -2.171조·외국인 +5,270억·기관 +1.701조, 양도세 마지막 매도일, 기관 10거래일 연속 순매수, 트럼프 27일 트루스소셜 '서명 안 하되 거부권도 안 씀'(24일 NBC 서명 발언 번복), 블랙웰 수출 허가 금지·장비 수출 강화, 중국 상무부 강경 대응, 삼성 중국 공장 장비 허가 31일 만료
- 파이낸셜뉴스 https://www.fnnews.com/news/202612281553229969 — 시가 5,173.20·장중 5,234.55, 코스닥 737.70(+0.06%), 환율 1,335.8원(+1.7), 수급 개인 -2조1,716억·기관 +1조7,011억·외국인 +5,693억(캡션 수치는 이 기사 기준), 삼성 -2.72%·하이닉스 -3.74%, 법안 자동 성립 가능성
- 국제뉴스 https://www.gukjenews.com/news/articleView.html?idxno=3794504 — 삼성 178,700원·하이닉스 1,134,000원, 배당 마지막 매수일 + 양도세 마지막 매도일 겹침
- 아시아경제 https://view.asiae.co.kr/article/2026122809014375925 — 시가 5,173.2 출발(1.4%↓) (제목 확인)
- 동일 보도: 데일리비즈온 https://www.dailybizon.com/news/articleView.html?idxno=73141 , 한양경제 https://www.hanyangeconomy.com/news/articleView.html?idxno=80325 (제목 확인)
- 참고: 외국인 순매수는 한국경제TV 5,270억, 파이낸셜뉴스 5,693억으로 차이 → 파이낸셜뉴스 수치 사용

## 이슈 2 정치 han-junho-appointment — 1장 (단순 사실: 사퇴 요구 속 임명장 수여)
- 한국경제 https://www.hankyung.com/article/2026122852227 — 28일 오전 청와대 9명 임명장, 야당 사퇴 요구, 학력·경력 부풀리기 논란, 지지율 하락 요인으로 꼽힘
- 세계일보 https://www.segye.com/newsView/20261228513869 — 청와대 임명 철회 요구에 선 긋기, 사전 공지 안 한 이유 해명, 리얼미터 31.6%(+2.3%p, 12/21~24, 2,020명, ±2.2%p)
- SBS https://news.sbs.co.kr/news/endPage.do?news_id=N1008913176 — 지명 35일·재가 14일, 청와대 관계자 "비판은 비판대로 받으면서…", 지지율 5주 만에 반등
- 주간경향 https://weekly.khan.co.kr/article/202612281155001/ — 함께 임명된 8명 명단, 야당 사퇴 요구
- 성향: 주간경향(진보)·한국경제/세계일보(보수 성향)·SBS 공통 보도
- 제외: 세계일보 단독 정당지지도 수치(국민의힘 45.7%·민주당 31.7%)는 한 매체만 보도해 캡션에서 뺌

## 이슈 3 연예 bts-stalking-legal — 1장 (소속사 공식 공지 하나)
- 스타뉴스 https://www.starnewskorea.com/star/2026/12/28/2026122818423055202 — 28일 위버스 4분기 법적 대응 현황, 공항·숙소 추적·과도한 촬영, 국내외 불문 즉각 조치, "어떠한 합의나 선처 없이…"
- 마이데일리 https://www.mydaily.co.kr/page/view/2026122814074551047 — 숙소 찾아가 동선 파악, 사생활 침해·안전 위협, 구약식 벌금형 확정, 신규 고소 이송
- 텐아시아 https://www.tenasia.co.kr/article/2026122858144 — 3분기 구약식 벌금형 확정, 4분기 신규 고소 주소지 관할 이송, 허위사실·사칭·영상 무단 게시
- 동일 보도: 조이뉴스24 https://www.joynews24.com/view/9992545 , 톱스타뉴스 https://www.topstarnews.net/news/articleView.html?idxno=16312008

## 제외한 후보
- 29일 본회의·일몰법 8건, 조희대 탄핵심판 첫 변론준비기일(29일 15시): 12/24·12/26 게시와 겹치고 아직 일어나지 않은 일 → 이슈 2 캡션 배경으로만 사용
- 에이티즈 산 열애설 부인, 톱스타 커플 데이트 포착: 루머·사생활

## 이미지 프롬프트 (S = 공통 문구, 모든 프롬프트 끝에 붙임)
### kospi-tax-selloff
1. 직관적 상징 — 어둠을 가르며 꺾이는 오렌지 하락 화살표와 흩어지는 사람들: "Symbolic editorial illustration of a giant glowing vivid orange downward arrow plunging through a dark sky, crowds of tiny silhouetted figures scattering away from it, minimal flat graphic style, S"
2. [추천·생성] 개념적 — 금화를 짊어지고 금 간 막대그래프 탑을 떠나는 개미 행렬: "Conceptual editorial illustration of a long line of tiny ants carrying small gold coins and blank paper slips away from a tall cracked tower shaped like a rising bar chart, the top bar glowing vivid orange and tilting downward, symbolic flat graphic style, S" — 이유: '개미 2조 던진 날'과 '꺾인 지수'를 한 장면에 담음
3. 현장감 — 하락 그래프가 뜬 어두운 트레이딩룸과 뒷모습: "Editorial illustration of a dark trading floor with rows of glowing screens showing steep falling orange lines, silhouetted traders seen from behind, cinematic graphic style, S"
### han-junho-appointment
1. [추천·생성] 직관적 상징 — 종이 폭풍 속에서 오렌지 리본 두루마리를 내미는 손: "Symbolic editorial illustration of an anonymous hand in a dark suit sleeve holding out a single rolled appointment scroll tied with a vivid orange ribbon, while a fierce storm of torn paper notes swirls around it against the wind, minimal flat graphic style, S" — 이유: '사퇴 요구(종이 폭풍)'와 '임명장'을 동시에 보여 줌
2. 개념적 — 맞바람을 뚫고 오렌지 문으로 걸어가는 뒷모습: "Conceptual editorial illustration of a lone silhouetted figure seen from behind walking forward into a strong headwind of flying papers toward a glowing vivid orange doorway, symbolic flat graphic style, S"
3. 현장감 — 오렌지 조명 하나가 비추는 빈 의전 홀: "Editorial illustration of an empty formal ceremony hall with a long polished table and a single vivid orange spotlight on one empty chair, cinematic graphic style, S"
### bts-stalking-legal
1. 직관적 상징 — 공항 통로를 걷는 실루엣 일행과 어둠 속 렌즈들, 오렌지 빛 방패: "Symbolic editorial illustration of a small group of anonymous silhouetted figures seen from behind walking through an airport corridor while dozens of camera lenses loom from the darkness around them, a vivid orange shield of light protecting them, minimal flat graphic style, S"
2. [추천·생성] 개념적 — 숙소 문 앞으로 몰려든 카메라들을 막는 오렌지 바닥선: "Conceptual editorial illustration of a closed hotel room door at the end of a dark hallway, many camera lenses on long arms crowding toward it from the shadows, a glowing vivid orange barrier line on the floor stopping them in place, symbolic flat graphic style, S" — 이유: '숙소까지' 따라붙는 문제와 '선을 넘지 말라'는 무관용 메시지를 한 장면에
3. 현장감 — 밤 공항 입국장에 치켜든 스마트폰 숲: "Editorial illustration of a crowded airport arrival gate at night, a sea of raised smartphones and cameras seen from behind the crowd, flashes of orange light, cinematic graphic style, S"

## 예약 결과
- kospi-tax-selloff: 2026-12-29 09:09 KST, Metricool id 491069058 — https://app.metricool.com/planner/calendar?blogId=8479271&openWithPostUuid=7155494204401993513
- han-junho-appointment: 2026-12-29 09:32 KST, Metricool id 491069491 — https://app.metricool.com/planner/calendar?blogId=8479271&openWithPostUuid=7159434035484640731
- bts-stalking-legal: 2026-12-29 10:02 KST, Metricool id 491069508 — https://app.metricool.com/planner/calendar?blogId=8479271&openWithPostUuid=-8222286840266537636
