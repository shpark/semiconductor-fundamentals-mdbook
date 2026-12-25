# 한국어판 번역 지침 (Korean translation guide)

## 문체
- 본문은 **합니다체**, 표 칸과 그림 라벨은 명사형으로 짧게 씁니다. 제목은 명사형이나 "-다/-는가"로 끝냅니다.
- 영어 문장을 단어 순서대로 옮기지 말고, 한국인 엔지니어가 처음부터 한국어로 쓴 글처럼 옮깁니다. 문장은 짧게 유지합니다.
- "당신"은 쓰지 않습니다. 주어를 생략하거나 "여러분"을 드물게 씁니다. "우리는"도 되도록 생략합니다.
- 피할 표현: "~에 대하여", "~되어진다", "~것이다"의 반복, "가지다"(have), "만약 ~라면"의 남용, 불필요한 "그것", "~들".
- 뜻, 단서, 확신의 정도(may, usually, about, illustrative, invented)를 그대로 옮깁니다. 내용을 더하거나 빼지 않습니다.
- 큰따옴표와 굵은 글씨는 유지합니다. 한글에는 기울임이 없으므로 `*...*`는 정말 필요할 때만 남겨도 됩니다.
- 굵은 글씨 바로 뒤에 조사가 올 때 `**용어(term)**는`처럼 닫는 `**` 앞이 문장 부호이면 Markdown이 굵게 표시하지 못합니다. `**용어**(term)는`으로 씁니다.

## 용어
처음 설명하는 장에서 한 번 "셋업 타임(setup time)"처럼 영어를 함께 쓰고, 그다음에는 한국어만 씁니다. 신호와 핀 이름, 약어, 도구 보고서, 코드, 단위는 영어 그대로 둡니다.

| 영어 | 한국어 | 영어 | 한국어 |
|---|---|---|---|
| setup time / hold time | 셋업 타임 / 홀드 타임 | slack, setup slack | 슬랙, 셋업 슬랙 |
| skew / jitter | 스큐 / 지터 | clock / edge | 클록 / 에지 |
| rising, falling edge | 상승, 하강 에지 | period / cycle | 주기 / 사이클 |
| launch / capture (edge) | launch / capture 에지, "보내는 / 받는 에지"로 풀이 | clock-to-Q | clock-to-Q 지연 |
| flip-flop / latch | 플립플롭 / 래치 | transparent (latch) | 투명한 (상태) |
| propagation / contamination delay | 전파 지연 / 최소 지연(contamination delay) | delay | 지연 |
| long route / short route | 긴 경로 / 짧은 경로 | critical path | 크리티컬 패스 |
| path / false path / multicycle path | 경로 / false path / 멀티사이클 경로 | violation | 위반 |
| forbidden window | 금지 구간 | safe skew window | 안전한 스큐 범위 |
| metastability / synchronizer | 메타스테빌리티(준안정 상태) / 동기화기 | clock domain crossing | 클록 도메인 크로싱(CDC) |
| static timing analysis | 정적 타이밍 분석(STA) | clock uncertainty | 클록 불확실성 |
| corner / process corner | 코너 / 공정 코너 | on-chip variation | 온칩 변동(OCV) |
| variation / mismatch | 변동 / 미스매치 | typical / slow / fast | 표준 / 느린 / 빠른 |
| gate (logic) / gate (MOSFET) | 게이트 | source / drain / body | 소스 / 드레인 / 바디 |
| threshold voltage | 문턱 전압 | overdrive | 오버드라이브 전압 |
| leakage / subthreshold | 누설 (전류, 전력) / 문턱 이하 | dynamic / switching power | 동적 / 스위칭 전력 |
| activity factor | 활성도 | load | 부하 |
| doping / depletion region | 도핑 / 공핍 영역 | hole (semiconductor) / hole (shmoo) | 정공 / 구멍 |
| mobility | 이동도 | junction | 접합 |
| wafer / die / lot | 웨이퍼 / 다이 / 로트 | skew lot, split lot | 스큐 로트, 스플릿 로트 |
| part | 칩 (문맥에 따라 부품, 시료) | yield / binning | 수율 / 비닝 |
| escape / overkill | 불량 유출(escape) / 과잉 불량 판정(overkill) | guardband / margin | 가드밴드 / 마진 |
| silicon / post-silicon validation | 실리콘 / 포스트 실리콘 검증 | characterization | 특성 평가 |
| bring-up | 브링업 | shmoo plot | 슈무 플롯 |
| resistor / capacitor / inductor | 저항 / 커패시터 / 인덕터 | capacitance / inductance / impedance | 커패시턴스 / 인덕턴스 / 임피던스 |
| characteristic impedance | 특성 임피던스 | transmission line | 전송선 |
| termination / reflection | 종단 / 반사 | driver / receiver | 드라이버 / 리시버 |
| crosstalk / aggressor / victim | 크로스토크 / 가해 배선 / 피해 배선 | loss / channel | 손실 / 채널 |
| intersymbol interference | 심볼 간 간섭(ISI) | equalizer, equalization | 이퀄라이저, 이퀄라이제이션 |
| eye diagram / bit error rate | 아이 다이어그램 / 비트 오류율(BER) | bathtub curve | 욕조 곡선 |
| ringing / overshoot / damping | 링잉 / 오버슈트 / 감쇠 | time constant | 시정수 |
| rise time | 상승 시간 | noise / ripple | 노이즈 / 리플 |
| comparator / offset / hysteresis | 비교기 / 오프셋 / 히스테리시스 | reference voltage | 기준 전압 |
| power supply / rail / regulator | 전원 / 전원 레일 / 레귤레이터 | power delivery | 전력 공급 |
| IR drop / droop / load line | IR 드롭 / 드룹 / 로드 라인 | decoupling capacitor | 디커플링 커패시터 |
| clock gating / power gating / retention | 클록 게이팅 / 파워 게이팅 / 리텐션 | isolation cell | 아이솔레이션 셀 |
| break-even time | 손익분기 시간 | reset / release a reset | 리셋 / 리셋 해제 |
| delay line / lock | 딜레이 라인 / 락 | phase | 위상 |
| temperature inversion | 온도 역전 | junction temperature | 접합 온도 |
| case / ambient / heat sink | 케이스 / 주변 / 방열판 | thermal resistance | 열저항 |
| thermal runaway / hotspot | 열 폭주 / 핫스팟 | throttling / power capping | 스로틀링 / 전력 제한 |
| steady state | 정상 상태 | shunt / sense wire | 션트 저항 / 센스 배선 |
| aging / burn-in / stress | 노화 / 번인 / 스트레스 | acceleration factor / activation energy | 가속 계수 / 활성화 에너지 |
| accuracy / precision / resolution | 정확도 / 정밀도 / 분해능 | calibration | 보정(캘리브레이션) |
| mean / sigma / spread | 평균 / 시그마 / 산포 | confidence / rule of three | 신뢰 수준 / 3의 법칙 |
| pass / fail / failure | 통과(pass) / 실패(fail) / 불량, 고장 (문맥) | symptom / cause / evidence | 증상 / 원인 / 근거 |
| workload | 워크로드 | tester / board / bench | 테스터 / 보드 / 벤치 |
| ground / ground clip | 접지 / 그라운드 클립 | global / local variation | 글로벌 / 로컬 변동 |
| oscillator / ring oscillator | 오실레이터 / 링 오실레이터 | measurement uncertainty | 측정 불확도 |
| power budget / cooler | 전력 예산 / 냉각 장치 | one stage / two stages | 1단 / 2단 |
| decision level / divider (clock) | 판정 레벨 / 분주기 | settling time | 안정 시간 |
| teaching label | 이 책에서만 쓰는 이름 | illustrative / invented | 설명용 / 가상의 |

요청하는 문장은 "-세요"로 끝냅니다(하십시오 아님).

자주 나오는 제목: Worked example = 예제 풀이, Exercises = 연습 문제, Solution(s) = 풀이, Answer = 답, Question = 질문, Official term or teaching label? = 공식 용어인가, 이 책의 표현인가?, Silicon validation case = 실리콘 검증 사례, Symptom = 증상, Common = 널리 쓰는 용어, Teaching label(s) = 이 책에서만 쓰는 이름, Assumptions = 가정, Not uniform = 통일되지 않은 용어, What software sees = 소프트웨어에는 어떻게 보이는가, Competing explanations = 가능한 설명, It predicts = 맞다면 보일 현상, Differs = 쓰임이 다른 용어, Statement = 결론, Repair = 해결, Read the figure / Calculate / Diagnose / Decide = 그림 읽기 / 계산하기 / 진단하기 / 판단하기, Next = 다음, Check yourself = 스스로 확인하기, Chapter 5 = 5장.

## 바꾸지 않는 것
- 문단(빈 줄로 나뉜 덩어리)의 수와 순서, 표의 행과 열, 목록 항목 수, HTML 태그, 링크 주소, 그림 줄과 `<figure>` 전체.
- 숫자, 단위, 수식 기호. 수식 안의 `\text{...}`에서 영어 낱말은 한국어로 옮기고, 변수의 아래 첨자(`t_{\text{setup}}`, `V_{\text{GS}}`)는 그대로 둡니다.
- 참고 자료의 문서 제목과 주소.
