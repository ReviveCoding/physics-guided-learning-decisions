# TwinResolve-ValueRoute v0.14 결과와 재현 근거

## 1. 결론

새 조회 전 자원 배분 특징을 구현하고 1,664개의 새 synthetic root에서 학습·개발·보정 실험을 완료했다. 36-feature 단일 Ridge는 같은 데이터로 학습한 20-feature 대조군보다 두 평가 집합의 평균 비용이 낮았다. 그러나 사전 primary인 bagged geometry router는 개발과 보정에서 가장 강한 고정 정책 on_cost 대비 우위를 입증하지 못했다. 기존 최종 정책을 유지하며 confirmation은 실행하지 않았다.

OOF에서 선택된 불확실성 multiplier는 0이다. 따라서 실제 primary geometry_guard는 geometry_bagged와 정확히 같은 정책이다. 양의 불확실성 guard가 성능을 개선했다는 주장은 하지 않는다. 다른 대조군의 결과를 본 뒤 primary를 바꾸지 않았다.

## 2. 개선한 구조

기존 20개 특징에 16개 관측 가능 특징을 추가했다. 추가 특징은 제약 없는 행동과 실제 knapsack 배분의 차이, 예산 압박과 잔여량, 7·8·9 단위 예산의 예측 가치 차이, 각 context의 단일 행동 교체 여유, 배분된 가치의 분포, context별 손실과 이미 관측한 변동성의 관계다. 기존 view0과 이미 계산한 action gains만 사용하며 추가 query 모델 출력, 비구매 관측, latent state 또는 미래 정답을 입력하지 않는다.

코드의 feasible_swap_margin은 현재 잔여 예산에서 한 context의 행동만 바꾸는 여유다. 여러 context를 함께 재배분했을 때의 전역 최적 교체 비용으로 해석하지 않는다. 별도의 budget_values는 예측 utility에 대해 각 예산의 정확한 knapsack 값을 계산한다.

원래 Ridge와 새 Ridge의 손실, alpha10, checkpoint 편차 shrinkage0.25, root별 총 weight1을 맞췄다. 특징 차이는 모델 폭도 늘리므로 비교의 처치는 정보와 용량의 결합이다. 두 출력 각각의 design 폭은 84에서 148로 증가한다. 고정 capacity에서 순수한 정보 효과를 입증한 실험은 아니다.

추가로 root bootstrap Ridge 8개를 평균했다. Margin 선택에는 5-fold OOF를 사용했다. Held-out root의 세 checkpoint를 모두 같은 fold에 두고, scaler와 모델은 해당 root를 제외한 데이터로 학습했다. Reference teacher와 제안 행동 간 예측 이득이 multiplier × bootstrap 표준편차를 초과할 때만 제안 행동을 허용한다. 이 표준편차는 보정된 신뢰구간이 아니다.

## 3. 데이터와 선택

| 항목 | 값 |
|---|---|
| 고정 조건 | p=5, acquisition cost c=0.01 |
| 새 training / development / calibration roots | 768 / 384 / 512 |
| Root 내부 구성 | 8 contexts, 32 conditional futures, 3 fixed checkpoints |
| 새 Ridge fit | 50 = 전체 데이터 대조군2 + OOF40 + final bags8 |
| 원래 action/query/teacher 모델 재학습 | 0 |
| 새 confirmation ID/OOD roots | 0 / 0 |

p=5,c=0.01은 이전 v13 개발 결과를 토대로 새 실험 전에 정한 한 조건이다. 다른 다섯 조건이나 OOD 전체로 일반화하지 않는다. 학습 future 32개, 개발·보정 source count와 새 feature가 함께 변했으므로 v13 frozen head와의 차이를 feature 하나의 효과라고 부르지 않는다. 각 model/condition/future 행은 추가 독립 표본이 아니다.

| OOF multiplier | OOF mean net loss | No-query / teacher / on_cost records |
|---|---:|---|
| 0.0 | 16.738460283 | 824 / 622 / 858 |
| 0.5 | 16.738535884 | 613 / 1058 / 633 |
| 1.0 | 16.738528934 | 416 / 1466 / 422 |
| 2.0 | 16.738732271 | 160 / 1982 / 162 |
| 4.0 | 16.738840066 | 13 / 2271 / 20 |
| infinity | 16.738857601 | 0 / 2304 / 0 |

OOF rows는 같은 training roots의 종속 checkpoint 기록이다. 이 표에서 선택한 0을 개발 데이터 생성 전에 동결했다. 개별 OOF 모델 가중치는 저장하지 않았으며 OOF 점수, fold ID 및 모든 bootstrap training root index를 보존했다. 따라서 이번 QA는 개별 fold 학습을 다시 수행하지 않고 source 구조, fold 제외, 저장 점수와 선택 산술을 확인한다.

## 4. 동일 roots의 결과

Net loss는 8 contexts 평균 목적값에 cQ/8을 한 번 더한 값이며 작을수록 좋다. Q는 실제 관측 구매 수다. Query-model 평가행 수와 구분한다.

| 정책 | Development N384 | Calibration N512 |
|---|---:|---:|
| no_query | 16.727741503 | 16.734953719 |
| teacher | 16.726471470 | 16.734605501 |
| on_cost | 16.725732759 | 16.734216547 |
| frozen_v13_ridge | 16.725984009 | 16.733886511 |
| original20_ridge | 16.725888182 | 16.733504051 |
| geometry36_ridge | 16.725270924 | 16.733067126 |
| geometry_bagged | 16.725664347 | 16.733555277 |
| geometry_guard | 16.725664347 | 16.733555277 |

### Primary의 원래 gate

| 비교군 | Development 차이 | 95% one-sided upper | Calibration 차이 | 기존 alpha .05/18 upper |
|---|---:|---:|---:|---:|
| no_query | -0.002077156 | -0.001142162 | -0.001398442 | -0.000147251 |
| teacher | -0.000807124 | -0.000118803 | -0.001050224 | -0.000045464 |
| on_cost | -0.000068413 | +0.000777664 | -0.000661270 | +0.000671399 |

Primary의 on_cost 대비 평균 차이는 두 집합에서 음수지만 두 상한 모두 0을 넘는다. 이는 우위가 입증되지 않았다는 뜻이며, primary가 on_cost보다 열등하다고 확정하는 결과는 아니다. Query-row 절감, 양쪽 행동의 최소 수, checkpoint 방향 조건만으로 이 실패를 상쇄하지 않았다.

Development에서 실패했어도 calibration을 한 번 평가하는 진단 절차는 새 데이터 생성 전에 명시했다. Calibration에서 좋은 숫자가 나와도 실패한 개발 gate를 복구할 수 없게 했다. 최종 ID/OOD confirmation은 이전 두 gate를 모두 통과해야 하며 실제로 실행하지 않았다.

### 변경 요소별 paired 비교

| 차이: 앞 정책 minus 뒤 정책 | Development | Calibration |
|---|---:|---:|
| geometry36_ridge_minus_original20_ridge | -0.000617259 | -0.000436924 |
| geometry_bagged_minus_geometry36_ridge | +0.000393423 | +0.000488151 |
| geometry_guard_minus_geometry_bagged | +0.000000000 | +0.000000000 |
| geometry_guard_minus_frozen_v13_ridge | -0.000319662 | -0.000331234 |

36-feature 단일 Ridge의 20-feature 대비 development 상한은 −0.000146821이다. Calibration의 기존 alpha .05/18 상한은 +0.000211856이므로 보수적인 검증 수준에서 같은 우위가 확정되지 않았다. Bagging은 단일 geometry head보다 두 집합의 평균 비용을 높였다. Guard는 선택된 multiplier0 때문에 별도 기여가 없다. 이는 이번 고정 조건의 결과이며 bagging이나 불확실성 규칙이 일반적으로 불리하다는 결론은 아니다.

## 5. Conditional future noise 진단

| 진단 | Development | Calibration |
|---|---:|---:|
| 독립 16-future 두 절반의 action-advantage 차이 RMS | 0.023942 | 0.022782 |
| 두 절반의 상관 | 0.630771 | 0.651114 |
| Active checkpoint-root 기록의 부호 일치 | 77.585% | 75.489% |

조건부 미래를 유한하게 시뮬레이션하기 때문에 행동 가치 label에도 변동이 남는다. 이 진단은 정책의 관측 정보 부족과 Monte Carlo label noise를 구분하는 자료다. Noise가 실패의 유일한 원인이라고 증명하지 않으며, 이 수치로 개별 결정을 보증하지 않는다.

32-future 비용에서 정답을 보고 고른 oracle mean은 development 16.717966743, calibration 16.725780744다. Teacher는 root별로 no-query 또는 on_cost와 같은 결과를 고르므로 세 행동 oracle은 두 행동 oracle을 확장하지 않는다. 이 oracle은 유한 표본의 사후 진단값이며 실제 expected-loss의 불편 추정 하한 또는 달성 가능한 정책이라고 해석하지 않는다.

## 6. 실행 자원과 시간

Primary는 teacher 대비 query-model 평가행을 development에서 평균 8.114583개, calibration에서 6.557292개 줄였다. 실제 구매 수나 전체 CPU 시간이 같은 비율로 감소했다는 뜻은 아니다. 추가 geometry 계산과 8개 Ridge head 비용도 발생한다.

| 실행 정책 | 작은 고정 측정의 median ms |
|---|---:|
| teacher | 20.459 |
| on_cost | 20.666 |
| original20_ridge | 6.783 |
| geometry36_ridge | 17.873 |
| geometry_bagged | 17.833 |
| geometry_guard | 20.678 |

측정은 사전 고정한 development 2 roots × 고정 checkpoint3 × 왕복 순서2다. 한 번의 추론은 요청받은 checkpoint만 평가하고 선택한 행동만 실행한다. 96개 branch의 view/action/query-row를 저장 계획과 정확히 비교했다. 공유 호스트의 작은 표본이며 동일한 geometry_bagged와 geometry_guard의 시간 차이도 측정 변동에 포함된다. 이 표로 guard의 속도 효과나 생산 환경 속도 향상을 주장하지 않는다.

## 7. 검수와 한계

CROSS_REVIEW.json과 CROSS_REVIEW_KO.md에 독립 검수 결과를 기록한다. 저장된 raw futures에서 비용을 재계산하고, checkpoint를 root 내부에서 평균한 bootstrap, OOF margin 산술, 배포 함수의 branch, 관측 접근 계약, 모델과 의존 파일 hash를 확인한다. 새 fit나 threshold 조정 없이 수행한다.

이번 작업에서 유지할 연구 방향은 조회 전에 이미 알 수 있는 배분 geometry의 정보 가치다. 새 후보를 만들면 단일 geometry head를 사전에 primary로 정하고 고정 예산의 다른 조건과 OOD에서 새 검증을 해야 한다. 현재 확인 데이터를 다시 tuning에 사용하고 독립 confirmation이라고 부르지 않는다. 신규 feature의 capacity 효과와 conditional future의 노이즈도 별도로 평가할 과제다. 이는 후속 방향이며 이미 완료된 성과로 기록하지 않는다.

실제 ACN 데이터 재평가, 상용 배포, 여러 query policy의 보편적 우월성, 독립적인 새 원천 방법론의 novelty는 NOT VERIFIED다. Root bootstrap model dispersion의 confidence calibration 역시 입증하지 않았다.

## 8. 근거

직접 근거는 results/fit_audit.json, development_report.json, calibration_report.json, 각 bank/plans/evaluation 배열, fitted_heads.joblib, protocol_frozen.json과 runtime_replay.json이다.

[Mastering Multiple-Expert Routing: Realizable H-Consistency and Strong Guarantees for Learning to Defer, ICML 2025](https://proceedings.mlr.press/v267/mao25c.html)은 여러 expert 선택을 학습 문제로 다루는 선행 연구다. 여기서 실행한 Ridge router가 논문의 이론적 보장을 만족하거나 논문보다 새롭다는 주장은 하지 않는다.
