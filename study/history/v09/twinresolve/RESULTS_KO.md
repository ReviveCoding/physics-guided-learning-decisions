# TwinResolve v0.9 결과

## 최종 판단

첫 질의를 구매할지 결정하는 gate를 실제로 구현하고 검증했다. 그러나 이번 결과는 historical exploratory 범위이며 기존 baseline을 KEEP한다. 사전에 정한 14개 비교의 family-adjusted descriptive interval은 모두 0을 포함한다. 기존 10개 정책과 새 5개 gate를 모두 포함한 가상 비용 frontier에서도 새 first gate는 어느 price 조건에서도 선택되지 않았다.

이는 구현 실패를 뜻하지 않는다. 관측 경계, frozen continuation, 데이터 역할 분리, 저장 수치의 재현은 확인됐다. 새 방법의 일반적 성능 우월성, fresh confirmation, deployment 이득 및 알고리즘 참신성은 NOT VERIFIED다.

근거: `results/results.json → decision, test.*.contrasts`; `COST_COMPARATOR_AUDIT.json → per_price`; `QA.json`; `../verification/PEER_TWIN_REVIEW.json`.

## 구현한 변경과 보존한 조건

새 gate는 첫 질의를 구매하기 전의 관측 정보만으로 no-query와 기존 frozen rollout 중 하나를 선택한다. 구매하는 경우 첫 후보는 기존 pilot argmax이고, 두 번째 후보와 중단 결정은 기존 terminal 및 v0.8 on-cost 정책이다. 첫 gate가 통과하면 기존 on-cost plan과 같고, 거부하면 no-query plan과 같아야 한다.

학습 target은 `G_first = J_panel(no_query) − J_panel(frozen_rollout)`이다. 두 plan을 관측 정보만으로 확정한 뒤 학습용 outcome lattice로 값을 계산한다. 후속 정책을 포함한 전체 경로의 signed return이며, 첫 view만의 즉시 효과가 아니다. 음수 return을 보존했고 정답을 보고 첫 후보를 다시 선택하지 않았다.

Compact input은 16개 첫 후보 예측의 최대값, top-two gap, 평균, 표준편차, 양수 비율, price/5의 6개다. Context arm은 같은 6개에 선택된 후보의 관측 특징 40개를 추가한다. Scaler와 새 gate는 E24에서만 적합한다. Frozen action/pilot/terminal/continuation 모델은 재학습하지 않았다. Query budget 2, action resource budget 8, panel당 session 수 8을 유지했다.

근거: `run.py → first_state, plan, make_first_training, fit_gates`; `METHOD_KO.md`.

## 데이터 역할과 선택 순서

| 역할 | Historical roots | 실제 사용 |
|---|---:|---|
| A | 128 | Frozen action heads |
| B | 48 | Frozen pilot 및 terminal heads |
| D | 32 | Frozen v0.8 on-cost continuation |
| E | 24 | 새 first gate fitting |
| F | 24 | 고정 8개 정책 중 price별 development 선택 |
| Test | 64 | 이전에 노출된 historical OOD 평가 |

새 independent roots는 0이다. E와 F는 v0.8에서 미사용 reserve였던 48개 roots의 분할이다. 현재 fitting에서 A/B/D/E/F는 서로 겹치지 않지만, 이전 전체 개발 역사에서 미노출된 자료라고 주장하지 않는다. E의 seed별 row 수는 두 price를 포함한 48개이고 독립 roots는 24개다. 세 checkpoint/seed가 같은 roots를 사용하므로 test를 192개 independent samples로 계산하지 않는다.

Gate fit과 hash를 고정한 다음 F를 평가했고, F의 평균 objective가 가장 낮은 정책을 한 번 선택해 `selection_before_test.json`에 저장했다. 동률은 query 수와 사전 method 순서로 해소한다. 그 다음 historical test를 평가했으며 test를 보고 선택을 바꾸지 않았다.

| Price | F에서 고정한 선택 | F objective | Test objective | Test queries/panel |
|---:|---|---:|---:|---:|
| 0 | first_context_cost | 8.087740933 | 8.932531230 | 0.697917 |
| 5 | v08_raw | 16.853936337 | 17.259110840 | 1.994792 |

Training과 F development는 paired bank의 original outcomes를 사용한다. Test primary는 기존 future-means B이고, original outcomes의 test replay는 진단용으로 따로 저장했다. 따라서 F와 test 수치의 차이를 동일 target에서의 순수한 일반화 오차로 해석하지 않는다.

근거: `results/protocol_frozen.json → roles, development_selection, test`; `results/before_development.json`; `results/selection_before_test.json`; `results/test_plans.npz`.

## 실제 objective와 query 수

Objective는 낮을수록 좋다. Price0은 unmet kWh/session, price5는 unmet+5×electricity cost의 kWh-equivalent/session이다. 여기서 5는 질의 구매 가격이 아니다. Query 수는 panel당 평균이다.

| Policy | Price0 objective | Price0 queries | Price5 objective | Price5 queries |
|---|---:|---:|---:|---:|
| no_query | 8.935273539 | 0.000000 | 17.258089765 | 0.000000 |
| v08_raw | 8.927066400 | 1.989583 | 17.259110840 | 1.994792 |
| v08_on_cost | 8.928515962 | 1.588542 | 17.259270301 | 1.515625 |
| first_constant | 8.928515962 | 1.588542 | 17.259270301 | 1.515625 |
| first_ridge | 8.930297131 | 1.338542 | 17.259318444 | 1.354167 |
| first_cost | 8.929892529 | 1.281250 | 17.259416292 | 1.390625 |
| first_sign | 8.933912111 | 0.348958 | 17.259226779 | 0.958333 |
| first_context_cost | 8.932531230 | 0.697917 | 17.259847145 | 0.963542 |

Price0에서 first-cost는 no-query보다 objective 점추정치가 0.005381 낮지만, frozen on-cost보다 0.001377 높다. Query 수는 on-cost의 1.588542에서 1.281250으로 줄었다. Query 감소와 objective 개선은 별도로 평가해야 한다. Price5에서는 first-cost가 no-query보다 0.001327 높은 objective를 보였다.

Price0에서 F가 선택한 context arm은 test에서 compact first-cost보다 objective가 0.002639 높았다. 46 features를 24 independent fitting roots로 학습한 context 추가가 일반화 이득을 제공했다는 증거는 확보되지 않았다. 해당 차이의 family 구간 역시 0을 포함한다.

근거: `results/results.json → test.*.objectives, resources`; `results/test_plans.npz → p{price}_{method}_metrics, p{price}_{method}_{seed}_views`에서 수치를 다시 확인했다.

## 사전 정의한 14개 paired contrast

차이는 candidate minus comparator이며 음수는 candidate의 objective가 낮다는 뜻이다. 각 panel 안에서 세 seed의 차이를 먼저 평균한 후 64 panels를 20,000회 paired bootstrap했다. 일반 95% 구간과 family14 구간을 함께 표시한다. Family 구간의 percentile은 0.025/14와 1−0.025/14이며 모두 historical descriptive 구간이다.

| Price | Candidate vs comparator | 차이 | 일반 95% 구간 | Family14 구간 |
|---:|---|---:|---|---|
| 0 | first_cost vs no_query | -0.005381010 | [-0.009652678, -0.001153055] | [-0.011598906, +0.000762237] |
| 0 | first_cost vs v08_on_cost | +0.001376567 | [-0.000475309, +0.003184259] | [-0.001394722, +0.004093176] |
| 0 | first_cost vs v08_raw | +0.002826130 | [+0.000190192, +0.005686967] | [-0.001031575, +0.007150884] |
| 0 | first_cost vs first_constant | +0.001376567 | [-0.000475309, +0.003184259] | [-0.001394722, +0.004093176] |
| 0 | first_cost vs first_ridge | -0.000404602 | [-0.002073185, +0.001084991] | [-0.002957956, +0.001780228] |
| 0 | first_cost vs first_sign | -0.004019582 | [-0.007441745, -0.000713003] | [-0.009090057, +0.000753746] |
| 0 | first_context_cost vs first_cost | +0.002638701 | [-0.000072533, +0.005391019] | [-0.001342909, +0.006699802] |
| 5 | first_cost vs no_query | +0.001326526 | [-0.001796197, +0.004444593] | [-0.003297518, +0.006025663] |
| 5 | first_cost vs v08_on_cost | +0.000145991 | [-0.000945731, +0.001155481] | [-0.001670226, +0.001660670] |
| 5 | first_cost vs v08_raw | +0.000305452 | [-0.002303970, +0.003186853] | [-0.003455574, +0.004611883] |
| 5 | first_cost vs first_constant | +0.000145991 | [-0.000945731, +0.001155481] | [-0.001670226, +0.001660670] |
| 5 | first_cost vs first_ridge | +0.000097847 | [+0.000000000, +0.000270071] | [+0.000000000, +0.000402283] |
| 5 | first_cost vs first_sign | +0.000189512 | [-0.001921166, +0.002307916] | [-0.002981383, +0.003301825] |
| 5 | first_context_cost vs first_cost | +0.000430853 | [-0.001589765, +0.002409411] | [-0.002481707, +0.003410400] |

14개 family 구간은 모두 0을 포함한다. 모든 일반 95% 구간이 0을 포함한다는 뜻은 아니다. 예를 들어 price0의 first-cost vs no-query와 first-cost vs first-sign 일반 95% 구간은 음수이고, first-cost vs v0.8 raw 일반 95% 구간은 양수다. 사전 family 결과와 분리해 해석해야 한다. 0 포함은 동등성의 증명도 아니다.

이 bootstrap은 고정된 historical panels와 이미 적합한 모델의 paired uncertainty를 기술한다. Training uncertainty, 과거 자료 노출, 새 population 일반화 또는 정확한 finite-sample coverage를 보장하지 않는다.

근거: `results/results.json → test.*.contrasts`; `run.py → paired_contrast`; `../verification/PEER_TWIN_REVIEW.json → details.paired_contrast_means`.

## 모든 legacy 비교군을 보존한 비용 진단

새 run에는 8개 정책이 있지만 비용 분석은 이 목록에 한정하지 않았다. 별도 사후 진단에서 기존 v0.8 정책 10개와 새 first gate 5개를 합친 15개를 비교했다. Legacy exhaustive ridge인 `legacy_ex_ridge`를 포함했고, 공통 no-query/raw/on-cost의 original objective와 query 단위가 새 run과 일치함을 확인했다.

가상 비용은 `J + c×Q/8`이다. J는 session당 objective이고 Q는 panel당 view 수다. c는 panel에서 view 하나를 얻는 가상의 kWh-equivalent 비용이며 측정된 실제 가격이 아니다. c는 비음수로 제한한다.

| Price | 가상 c 범위 | Full15-policy point frontier |
|---:|---|---|
| 0 | 0 ≤ c ≤ 0.001219422 | legacy_raw |
| 0 | 0.001219422 ≤ c ≤ 0.039039819 | legacy_ex_ridge |
| 0 | c ≥ 0.039039819 | legacy_no_query |
| 5 | 모든 c ≥ 0 | legacy_no_query |

경계점에서는 인접 정책이 동률이다. 어느 price에서도 새 first gate가 이 frontier에 없다. 이 결과는 고정 point means와 선형 가상 비용에 관한 사후 진단이다. Population dominance, 실제 현금 절감, 최적 adaptive cost policy를 증명하지 않으며 development 선택을 바꾸는 데 사용하지 않았다.

근거: `COST_COMPARATOR_AUDIT.json`; `cost_audit.py`; `../verification/PEER_TWIN_REVIEW.json → details.all_policy_frontier`.

## 실제 fit과 검증 비용

새 optimizer fits는 12개이고 price별 상수 rule을 담은 constant fits는 3개다. 세 seed마다 ridge, cost logistic, sign logistic, context cost logistic 네 모델을 적합했다. Frozen model refits와 새 independent roots는 모두 0이다. 실행 elapsed는 70.71초이며 공유 CPU에서의 기술통계로만 사용한다. Numerical threads는 1이고 GPU는 사용하지 않았다.

Query 수 외에 action units, query-model rows/calls, calibrator rows, action-view rows와 wall time을 저장했다. 새 gate 자체의 계산도 추가되므로 query 수 감소를 총 계산량 또는 latency 감소와 동일시하지 않는다.

## 구현 QA와 과학적 주장의 구분

| 항목 | 결과 | 근거 |
|---|---|---|
| Code/model/data freeze와 현재 role 분리 | PASS | QA.json 및 frozen hashes |
| 144개 signed label와 panel/session 단위 재계산 | PASS | Peer 최대 오차 3.89e−14 |
| Initial 미구매 feature poisoning 144건 | PASS | Compact6/context46 불변 |
| Frozen continuation 또는 no-query contracts 2,640건 | PASS | 저장 plan의 정확한 일치 |
| 저장 metric panel scores 7,296개 | PASS | 직접 재계산 차이 0 |
| 미구매 view plan poisoning | PASS | 원 검증96건, 독립 추가120건 |
| 14개 contrast와 selection-before-test | PASS | 재계산 및 선택 유지 |
| 신규 방법의 일반적 성능 우월성 | NOT VERIFIED | 모든 family 구간이 0 포함 |
| Fresh confirmation 및 deployment 이득 | NOT VERIFIED | 새 independent roots 0 |
| 알고리즘 참신성 | NOT VERIFIED | 기존 원리의 제한된 적용 실험 |

원 구현 QA와 별도로 39항목 peer review가 통과했다. 검토 과정에서 새 fit/data 생성은 없었고 기존 Twin 파일의 hash를 보존했다. 실제 채택 판정은 결과와 관계없이 기존 baseline KEEP이다.

근거: `QA.json`; `../verification/PEER_TWIN_REVIEW.json`; `../verification/PEER_TWIN_REVIEW_KO.md`.

## 최초 구현 실패와 보존 이력

첫 실행은 기존 두 번째 단계의 feature helper가 14개 remaining candidates를 요구하는데 첫 단계의 16개 후보를 전달해 중단됐다. 첫 label과 신규 fit을 만들기 전이었다. 최초 코드, verify 코드, frozen protocol과 실패 log는 `attempts/attempt_01_initial_feature_contract/`에 보존했다.

수정은 첫 단계용 16-candidate summary 함수를 명시적으로 추가한 것이다. 기존 v0.8 helper를 바꾸지 않았고 같은 6개 summary 정의를 사용한다. 수정 후 code/protocol을 다시 고정한 다음 현재 결과를 생성했다. 이 구현 교정을 성능 탐색 또는 실패한 성능 실험의 삭제로 표현하지 않는다.

근거: `CORRECTION_LEDGER.json`; `attempts/attempt_01_initial_feature_contract/run.log`; 현재와 최초 `run.py` 및 protocol.

## 자료와 재검증

현재 보고서는 저장 결과를 설명하는 새 문서다. Code, protocol, checkpoints, raw arrays, 기존 METHOD 및 최초 attempt는 수정하지 않았다. 상세 방법은 `METHOD_KO.md`, 실행 및 원본 보존 방법은 `README_KO.md`를 따른다. Model과 metric의 확정된 자료는 `results/`에 있다.
