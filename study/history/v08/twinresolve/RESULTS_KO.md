# TwinResolve v0.8 초기 실험 결과

## 판정

KEEP BASELINE. 상태 생성 정책을 맞추고 signed 이득 가중 분류를 실제 적합했지만, 16개 사전 비교의 family-adjusted descriptive interval이 모두 0을 포함했다. 질의 감소는 관찰했으나 효용 개선 또는 비열등성은 입증되지 않았다. 이 데이터는 과거에 노출된 historical simulator panels이므로 새로운 확인 결과로 사용하지 않는다.

## 실제 실행

- 신규 Ridge/logistic optimizer fitting 75회: 최종 15회, root-held CV 60회. Price별 상수 규칙 fitting 15회는 별도로 집계한다.
- Frozen action/terminal/pilot 재학습 0회. First-query C head 재학습 0회.
- D32 독립 training panels, 64 historical evaluation panels, 3 model seeds. Seed를 panel 안에서 평균한다.
- 열 가지 고정 정책, 두 price 설정, 20,000 paired panel bootstrap. Price별 8개 비교, 총 family 16.
- 핵심 run wall time 119.198초. 검수 실행 시간은 별도다.
- 원본 코드, 최초 protocol, fitting 데이터, 모델, 평가 plan 및 전체 metric vector를 보존했다.

## 최종 historical replay

목적값은 낮을수록 좋다. Price 0은 unmet kWh/session, price 5는 unmet + 5 × electricity cost의 kWh-equivalent/session이다. Query는 panel당 획득 횟수다.

| Policy | Price 0 objective | Price 0 queries | Price 5 objective | Price 5 queries |
|---|---:|---:|---:|---:|
| no_query | 8.93527354 | 0.000000 | 17.25808977 | 0.000000 |
| raw | 8.92706640 | 1.989583 | 17.25911084 | 1.994792 |
| constant_price | 8.92875302 | 1.666667 | 17.25918819 | 1.666667 |
| on_ridge | 8.92912420 | 1.557292 | 17.25882864 | 1.473958 |
| ex_ridge | 8.92711483 | 1.671875 | 17.25890809 | 1.781250 |
| on_cost | 8.92851596 | 1.588542 | 17.25927030 | 1.515625 |
| ex_cost | 8.92760955 | 1.682292 | 17.25869347 | 1.791667 |
| on_sign | 8.93028031 | 1.281250 | 17.25938149 | 1.166667 |
| stop | 8.93054051 | 1.000000 | 17.25892686 | 1.000000 |
| continue | 8.92706950 | 2.000000 | 17.25905503 | 2.000000 |

on은 고정 first pilot이 실제 도달한 상태로 학습, ex는 같은 D32에서 가능한 16개 first 상태를 모두 사용한 학습이다. Raw는 원래 terminal 예측이 양수면 진행한다. Stop과 continue도 동일 first pilot을 사용하고 두 번째 질의만 항상 중단하거나 진행한다.

## 사전 핵심 비교

차이는 candidate − baseline이다. 음수이면 objective 개선이다. 아래 구간은 family 16을 반영한 historical percentile interval이며 exact coverage 또는 fresh confirmation을 뜻하지 않는다.

| Price | Candidate vs baseline | Difference | Family-adjusted interval |
|---:|---|---:|---|
| 0 | on_cost vs no_query | -0.00675758 | [-0.01362631, +0.00059299] |
| 0 | on_cost vs raw | +0.00144956 | [-0.00164351, +0.00480798] |
| 0 | on_cost vs on_ridge | -0.00060823 | [-0.00224524, +0.00065349] |
| 0 | on_cost vs on_sign | -0.00176435 | [-0.00479569, +0.00094920] |
| 0 | on_cost vs ex_cost | +0.00090641 | [-0.00187353, +0.00371052] |
| 0 | on_ridge vs no_query | -0.00614934 | [-0.01272886, +0.00077267] |
| 0 | on_ridge vs raw | +0.00205780 | [-0.00131732, +0.00613077] |
| 0 | on_ridge vs ex_ridge | +0.00200937 | [-0.00108658, +0.00546918] |
| 5 | on_cost vs no_query | +0.00118054 | [-0.00344132, +0.00600022] |
| 5 | on_cost vs raw | +0.00015946 | [-0.00338512, +0.00429542] |
| 5 | on_cost vs on_ridge | +0.00044166 | [-0.00097988, +0.00226537] |
| 5 | on_cost vs on_sign | -0.00011119 | [-0.00266473, +0.00247465] |
| 5 | on_cost vs ex_cost | +0.00057683 | [-0.00278803, +0.00411442] |
| 5 | on_ridge vs no_query | +0.00073887 | [-0.00442267, +0.00601349] |
| 5 | on_ridge vs raw | -0.00028220 | [-0.00343428, +0.00365470] |
| 5 | on_ridge vs ex_ridge | -0.00007945 | [-0.00326418, +0.00304452] |

Price 0의 on_cost vs no_query nominal 95% 구간은 0 아래였지만, 사전 family 구간은 0을 포함한다. 유리한 nominal 구간만 골라 개선으로 판정하지 않는다. Price 5에서 on_cost의 점추정은 no_query보다 나쁘다. On-policy 보정이 exhaustive 보정보다 항상 우월하다는 결과도 없다. 두 절차의 scaler는 각각 적합되므로 raw-feature 공간의 정규화 geometry도 달라진다. 순수 state distribution 하나만의 효과로 해석하지 않는다.

## D32 root-held 진단

아래는 seed별 진단 값을 평균한 두 번째 질의의 signed return이다. 단위는 panel 전체이며 최종 session 평균 objective와 다르다. 독립 표본 수는 row 수나 seed 수가 아니라 D32 roots다. 이 표는 모델 선택에 사용하지 않았다.

| Rule | Price 0 signed return/panel | Price 5 signed return/panel |
|---|---:|---:|
| raw | +0.01105696 | +0.00094526 |
| constant_price | -0.02005393 | -0.02244096 |
| on_ridge | -0.00269450 | +0.00341776 |
| ex_ridge | -0.00702574 | -0.04884959 |
| on_cost | -0.01336097 | +0.00859594 |
| ex_cost | -0.01183528 | -0.00801623 |
| on_sign | +0.02552108 | -0.00408089 |
| stop | +0.00000000 | +0.00000000 |
| continue | +0.01105696 | +0.00094526 |

Price 0에서 cost 가중 모델은 CV signed return이 음수였고 sign 대조군이 양수였다. Price 5에서는 cost 모델이 양수였으나 historical 최종 replay에서 raw/no-query 우위를 확인하지 못했다. 목적함수의 논리적 정렬만으로 작은 표본의 추정 오차나 distribution 차이가 해결되지 않는다. Classifier probability를 return 예측값처럼 취급해 MSE를 계산하지 않았다.

## 자원 결과와 해석

| Price | Rule | Queries/panel | Query model rows/panel | Action view rows/panel | Mean wall ms/plan |
|---:|---|---:|---:|---:|---:|
| 0 | no_query | 0.000000 | 0.000000 | 8.000000 | 3.181 |
| 0 | raw | 1.989583 | 30.000000 | 9.989583 | 20.558 |
| 0 | on_ridge | 1.557292 | 30.000000 | 9.557292 | 18.854 |
| 0 | on_cost | 1.588542 | 30.000000 | 9.588542 | 18.607 |
| 5 | no_query | 0.000000 | 0.000000 | 8.000000 | 3.669 |
| 5 | raw | 1.994792 | 30.000000 | 9.994792 | 21.500 |
| 5 | on_ridge | 1.473958 | 30.000000 | 9.473958 | 19.985 |
| 5 | on_cost | 1.515625 | 30.000000 | 9.515625 | 19.990 |

보정된 정책도 질의를 멈출지 판단하기 위해 terminal 후보들을 예측한다. 따라서 query 횟수 감소가 query model rows 감소를 의미하지 않는다. Wall time은 공유 CPU에서 측정한 기술값으로, 격리된 latency benchmark나 속도 보장은 아니다. 가격 계수 5를 query 획득 비용으로 해석하지 않는다.

## 채택하지 않은 주장과 다음 근거

- 신규 방법의 최적성, 새로운 이론, 실세계 효과, 새로운 cohort 확인은 NOT VERIFIED다.
- 현재 실험은 source 복구 없이 historical support를 다시 쓴다. Exact simulator calibration과 새로운 panel 생성이 다음 확인 실험의 선행 조건이다.
- First pilot을 공통 사용하면서 calibration-state mismatch를 통제한 비교는 완료했다. 이번 결과만으로 모든 상태 분포 차이가 사라졌다고 주장하지 않는다.
- No-query 대비 utility, 사전 정의한 최소 실용 효과와 비열등성 margin, 전체 추론 비용을 새 panel에서 함께 확인하기 전에는 query 감소를 제품 성과로 채택하지 않는다.
- 효과가 확인되지 않았으므로 더 큰 네트워크나 threshold 탐색을 자동 추가하지 않았다.

## 검수와 보존

QA.json은 원자료 replay, frozen components 불변, role 분리, 공통 first-policy trace, 구매하지 않은 관측의 poison 검사를 담는다. 최초 verification에서 JSON list와 Python tuple의 표현 차이가 equality 검사에 걸렸다. 초기 검사 코드/로그를 initial_verification_attempt에 보존하고, JSON 정규화만 추가했다. 실험 코드와 수치 결과는 바꾸지 않았다.

근거 위치: results/results.json, results/calibration_17.npz 등, results/cv_17.npz 등, results/plans_and_metrics.npz, results/query_access_log.json, results/protocol_frozen.json, QA.json. 방법과 문헌 근거는 METHOD_KO.md에 있다.
