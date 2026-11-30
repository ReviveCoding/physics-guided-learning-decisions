# TwinResolve v0.7 결과와 판단

작성일: 2026-11-24

## 1. 결정

기존 baseline을 유지한다. 12개 정책, 3개 학습 seed, 2개 가격 조건을 실행했다. 64개 historical panel에서 사전 정의한 11개 objective 비교를 가격별로 수행했으며, 22개 조정 구간이 모두 0을 포함했다. 조회 수 감소는 관찰됐지만 의사결정 objective의 개선으로 확인되지 않았다. 새로운 평가 cohort, population calibration guarantee, 알고리즘의 독창성은 입증하지 않았다.

근거: `results/results.json`, `results/plans_and_metrics.npz`, `QA.json`.

## 2. 실제 구현

기존 A128과 C64를 유지하고, B64를 terminal/pilot 학습 B48과 calibration D16으로 분리했다. 같은 v0.7 안의 모든 정책은 동일한 역할 분할, terminal argmax, 52개 관측 feature, HGB 130회 학습 예산을 공유한다. v0.6과는 B 크기가 달라 순수 방법 효과를 직접 비교할 수 없다.

D에서는 frozen terminal이 선택한 실제 경로의 signed return을 학습한다. 실현값이 가장 큰 후속 행동을 label로 고르지 않는다. affine 보정과 6-feature context 보정은 선택 행동의 순서를 바꾸지 않고 stop 여부만 변경한다. 각 보정 정책에 맞춰 C의 첫 조회 target을 다시 만들었다. 음수 후속 return은 그대로 보존했다.

추가 residual arm은 frozen B pilot을 기준으로 C residual을 학습한다. lambda 0, 0.5, 1은 평가 전 고정했으며 평가 후 최적 lambda를 선택하지 않았다. lambda 0.5는 두 head를 호출하므로 동일 계산량이라고 주장하지 않는다.

## 3. Historical objective 결과

가격 0 objective는 session당 unmet kWh, 가격 5 objective는 unmet kWh + 5 × cost USD다. 5는 조회 비용이 아니라 비용과 unmet을 결합하는 교환계수다. 아래 수치는 동일 panel 안에서 3개 seed를 평균한 기술통계이며 값이 작을수록 좋다.

| 정책 | 가격 0 objective | 가격 0 조회 수 | 가격 5 objective | 가격 5 조회 수 |
|---|---:|---:|---:|---:|
| no_query | 8.93527354 | 0.0000 | 17.25808977 | 0.0000 |
| raw_immediate | 8.92839700 | 1.9271 | 17.25562880 | 1.9896 |
| raw_rollout | 8.93003315 | 1.8177 | 17.25585134 | 1.9323 |
| affine_immediate | 8.92831086 | 1.7969 | 17.25562765 | 1.7760 |
| affine_rollout | 8.92943032 | 1.6979 | 17.25673057 | 1.7135 |
| context_immediate | 8.92922668 | 1.6146 | 17.25595981 | 1.5677 |
| context_rollout | 8.92995740 | 1.5990 | 17.25641774 | 1.5417 |
| context_residual_immediate | 8.93259988 | 1.6042 | 17.25615493 | 1.5729 |
| context_residual_half | 8.92935144 | 1.5729 | 17.25523236 | 1.5573 |
| context_residual_rollout | 8.92916649 | 1.6146 | 17.26021463 | 1.5260 |
| raw_rollout_exact | 8.92901957 | 2.0000 | 17.25806557 | 2.0000 |
| context_rollout_exact | 8.92901957 | 2.0000 | 17.25806557 | 2.0000 |

## 4. 주요 대조 결과

candidate minus comparator이며 음수가 개선이다. 구간은 root 단위 paired bootstrap 4,000회와 가격별 11개 사전 비교에 대한 Bonferroni percentile 조정이다. 64개 이미 사용한 panel에 대한 기술적 불확실성 요약이며, 반복 개발에 의한 선택 효과나 학습 모집단 변동을 제거하지 않는다.

| 비교 | 가격 | 차이 | 조정 구간 |
|---|---:|---:|---|
| context_rollout__vs__context_immediate | 0 | 0.00073073 | [-0.00497179, 0.00583729] |
| context_rollout__vs__raw_rollout | 0 | -0.00007574 | [-0.00542420, 0.00603536] |
| context_rollout__vs__affine_rollout | 0 | 0.00052709 | [-0.00544167, 0.00642713] |
| context_residual_half__vs__context_rollout | 0 | -0.00060596 | [-0.00596454, 0.00499271] |
| context_residual_rollout__vs__context_residual_immediate | 0 | -0.00343339 | [-0.00904256, 0.00211262] |
| context_rollout__vs__context_immediate | 5 | 0.00045793 | [-0.00476322, 0.00548203] |
| context_rollout__vs__raw_rollout | 5 | 0.00056640 | [-0.00433433, 0.00515824] |
| context_rollout__vs__affine_rollout | 5 | -0.00031283 | [-0.00518750, 0.00433521] |
| context_residual_half__vs__context_rollout | 5 | -0.00118538 | [-0.00518298, 0.00341160] |
| context_residual_rollout__vs__context_residual_immediate | 5 | 0.00405969 | [-0.00087360, 0.00899718] |

모든 사전 비교와 6개 원래 metric의 수치는 원시 JSON에 포함했다. 보고서에 일부만 표시해 유리한 비교를 고른 것이 아니며, 다른 비교에서도 개선을 확인하지 못했다.

## 5. Calibration 진단

D16을 root 기준 4개 fold로 나눠 진단했다. 각 root에는 여러 첫 조회와 가격 행이 있지만 독립 panel은 16개다. 아래 MSE는 3개 고정 seed의 진단값 평균이다. constant는 각 학습 fold의 signed target 평균을 예측하는 단순 진단 비교군이다. constant 정책을 실제 실행한 결과는 아니다.

| 가격 | raw MSE | constant MSE | affine MSE | context MSE |
|---|---:|---:|---:|---:|
| 0 | 0.46617629 | 0.37639904 | 0.40344584 | 0.46885554 |
| 5 | 0.22858991 | 0.19929238 | 0.23064843 | 0.24416623 |

context 보정은 selected return의 평균 bias를 줄이는 경우가 있지만 MSE에서 constant를 일관되게 앞서지 못했다. 보정된 평균의 작은 bias만으로 conditional calibration이나 안전한 stopping을 선언할 수 없다. D16의 표본 크기와 가격 간 차이를 고려하면 추가 복잡도를 채택할 근거가 부족하다.

C에서 실제 실행하는 음수 후속 target은 raw 2,378개, affine 1,786개, context 1,367개였다. 이는 여러 가격과 seed에서 나온 훈련 행 수이며 독립 사례 수가 아니다. 음수 실현값이 존재한다는 사실만으로 조건부 기대수익이 음수라고 단정하지 않았다.

## 6. 검증된 논리와 자원

두 forced-exact 정책은 같은 forced-target head와 terminal argmax를 사용하고 calibrator stop을 건너뛴다. 두 정책의 모든 저장 view/action 배열이 같았다. 따라서 두 이름의 성능을 독립 개선으로 해석하지 않는다.

저장 모델을 다시 읽어 576개 훈련 경로의 원래 비용 차이와 telescope를 재계산했다. 최대 label 오차는 3.908e-14였다. 4,608개 평가 plan의 metric 재계산 오차는 0이었고, 구매하지 않은 관측을 바꾼 144개 반사실 검사는 plan을 바꾸지 않았다. prediction replay 오차는 0이다.

context_residual_half는 가격 0에서 평균 query-head 입력 행이 61.34375개이고 context_rollout은 44.97917개다. 실제 조회 수와 모델 계산량을 구분해야 한다. 원시 access log에는 query rows/calls, auxiliary rows, calibration rows, action-view rows를 보존했다.

## 7. 이번 결과가 지지하는 발전 방향

1. A/B/D/C 역할 분리와 selected-path signed target은 유지한다. 이는 성능과 별개로 다음 연구의 비교 가능성과 누출 방지에 필요한 구현이다.
2. 더 복잡한 calibration head는 보류한다. 새로운 독립 D에서 단순 constant/affine 대비 root-held-out 예측 신호를 먼저 확인해야 한다.
3. 첫 조회 정책이 만드는 successor 분포와 D의 exhaustive-first-query 분포가 다를 수 있다. 향후에는 독립 pilot-policy data를 모아 distribution overlap과 effective sample size를 먼저 점검한다. 현재 결과에 가중치를 사후 적용하지 않는다.
4. action-conditioned fresh source와 검증된 generator를 복구하기 전에는 새 cohort 검증을 주장하지 않는다. 평가 seed만 바꾸거나 같은 64개 panel의 future를 추가 추출해도 새 panel 근거가 되지 않는다.
5. 향후 head를 고를 때 objective와 query compute를 함께 평가한다. 평균 조회 수가 줄었다는 이유로 같은 utility가 보장된다고 가정하지 않는다.

## 8. 근거와 선행연구

- 실행 근거: `run_v07.py`, `results/protocol_frozen.json`, `results/before_evaluation.json`, `results/model_17.joblib` 등 3개 모델, `results/first_training_17.npz` 등 전체 label과 split, `results/query_access_log.json`.
- 검증 근거: `verify.py`, `QA.json`. 이 검증은 구현 계약과 저장 결과 재현을 확인하며 현실 배포 안전성은 검증하지 않는다.
- [Tree-Based Batch Mode Reinforcement Learning](https://www.jmlr.org/beta/papers/v6/ernst05a.html): tree 기반 반복 supervised target을 이용한 value 학습은 기존 연구에 있다.
- [Double Q-learning](https://proceedings.neurips.cc/paper/2010/hash/091d584fced301b442654dd8c23b3fc9-Abstract.html): 추정값 최대 선택의 bias 문제를 다룬다. 이번 selected-path 보정이 해당 알고리즘을 재현하거나 같은 보장을 갖는다고 주장하지 않는다.

본 실험의 구현상 기여 후보는 선택 경로의 signed calibration, 정책과 일치하는 첫 target, matching control 및 보류 gate를 함께 검증한 구조다. 학술적 신규성은 NOT VERIFIED다.
