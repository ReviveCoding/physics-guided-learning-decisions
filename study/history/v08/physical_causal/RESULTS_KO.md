# Physical-Causal v0.8 초기 실험 결과

Protocol: PC-V08-FROZEN-CONFIRMATION-IDENTITY-FEASIBLE-20261124-01
완료 시각: 2026-11-24T20:55:24Z

## 결론

External primary 판정: NO_GO_COMBINED_GATE. 평균 기준과 tail 기준은 별도로 판정했다.
새로운 simulator root에서 실제 계산한 결과이며, 실제 차량 데이터의 성과 또는 기존 검증된 성과로 해석할 수 없다.
Native patch는 identity를 보존하면서 unpatched 대비 물리적 effect를 회복해야 한다. No-op의 identity 0은 성공으로 처리하지 않았다.

## A. 고정 모델의 독립 확인

v0.7 HGB 두 개와 shape residual 세 개를 다시 학습하지 않았다. A/B/ordinary/S/T 각 1,280개, 총 6,400개 fresh roots를 사용했다. 한 root의 두 world와 네 command를 함께 유지했다.
아래 shape는 고정 shape_vector residual ensemble이다. cap의 기준점은 projected HGB이며 원래 HGB와 구별된다.

| Policy | A/B response MAE, A | Factual MAE, A | Factual MSE, A² | P99 abs error, A |
|---|---:|---:|---:|---:|
| hgb | 2.014790 | 0.774940 | 2.475236 | 6.387311 |
| shape | 1.897985 | 0.766954 | 2.599213 | 6.891851 |
| radial_0.20 | 1.961295 | 0.763023 | 2.456708 | 6.502712 |
| joint_0.20 | 1.958637 | 0.761556 | 2.458471 | 6.494121 |

### 고정 primary joint0.20 대 HGB

Response MAE 차이와 paired root-bootstrap 95% CI: -0.056153 [-0.065222, -0.046967] A.
Factual MSE 차이와 95% CI: -0.016764 [-0.023480, -0.010134] A².
20개 group-command factual MAE 차이의 동시 bootstrap upper 중 최대: 0.051642 A. 허용 기준은 +0.1 A다.
평균 성과 기준: PASS.

### 별도로 사전 고정한 tail 평가

Endpoint는 root 내부 여덟 prediction 중 최대 절대 오차가 7 A를 넘는 사건이다. 이 threshold는 v0.7 development HGB root-max 95% 분위수 6.478132 A를 정수 ampere로 올림하여 fresh data 이전에 정했다.
검정 허용 폭은 risk difference +0.5 percentage point다. 연구 단계의 사전 허용 폭이며 실제 배포 안전 기준을 뜻하지 않는다. 그룹별 paired harm/avoidance 사건에 Clopper-Pearson bound를 적용하고 고정 동일 가중치로 합쳤다.

| Policy | Tail risk | HGB 대비 차이, pp | 보수적 단측 95% upper, pp | Tail gate |
|---|---:|---:|---:|---|
| shape | 5.4219% | 1.9375 | 3.3532 | FAIL |
| radial_0.20 | 3.6562% | 0.1719 | 0.8719 | FAIL |
| joint_0.20 | 3.6875% | 0.2031 | 0.9599 | FAIL |

HGB tail risk는 3.4844%다. Primary joint0.20의 평균+tail 결합 판정은 NO_GO_COMBINED_GATE다.
이 tail 결과는 평균 MSE 또는 P99 하나만으로 대체하지 않는다. 선택한 7 A threshold의 root-max 사건에 대해서만 해석한다.
Joint-minus-radial response 차이: -0.002658 [-0.005320, 0.000004] A. 이 비교는 기존 radial보다 추가 성과가 있는지 분리하는 사전 진단이며 승리를 가정하지 않는다.
Joint solver 12800개 point 중 certified 12800, active-set recovery 6, fallback 0.

## B. Native identity feasibility 실험

새로운 donor roots는 discovery384, development192, calibration384, test768개다. 고정 factual 및 IIT+identity adapter 각각에서 rank2 alignment 두 종류를 세 checkpoint에 학습했다. 신규 fit은 총 12개이며 100 updates씩 총 1,200 gradient updates다. Encoder, head, adapter는 고정했다.
Weighted-full은 effect Huber+identity Huber를 alpha1에서 최적화한다. Weighted-scaled는 그 동일 alignment에 train identity≤0.08 A를 만족하는 grid strength를 적용한다. Feasible-trained는 매 update 후 동일 constraint를 만족하는 최대 grid alpha를 선택하여 다음 update에 사용한다.
두 학습 arm 모두 동일 초기값, 100 gradient updates, iteration당 전체 8개 alpha identity 평가를 사용한다. 계산 호출 수와 row 수는 COMPUTE_ACCOUNTING.json에 저장했다. 정확한 FLOP 동일성은 주장하지 않는다.

| Representation | Development 선택 | Calibration | Fresh test gate | 최종 |
|---|---|---|---|---|
| factual | weighted_scaled | PASS | PASS | PASS_RESEARCH_GATE |
| iit_identity | weighted_scaled | PASS | PASS | PASS_RESEARCH_GATE |

선택은 development 8/32 A에서 완료하고 저장했다. 이후 16/24 A calibration과 fresh test를 순서대로 생성했다. 16/24는 새 alignment 목적함수의 holdout이며 과거 factual adapter가 보지 못했던 command라는 주장은 하지 않는다.
아래 표는 test 768 roots 중 changed-p512와 identity256을 사용한다. 각 root에서 세 고정 checkpoint의 오차를 평균한다. Ensemble prediction 오차와 구별된다.

### factual

| Patch | Raw effect MAE, A | Identity change MAE, A | Absolute physical CF MAE, A | Test gate |
|---|---:|---:|---:|---|
| noop | 2.829629 | 0.000000 | 2.935715 | FAIL |
| weighted_full | 0.697154 | 0.350630 | 0.709187 | FAIL |
| weighted_scaled | 2.542845 | 0.045584 | 2.625869 | PASS |
| feasible_trained | 2.606345 | 0.059077 | 2.684618 | PASS |
| configured_full | 2.426599 | 0.167161 | 2.483094 | FAIL |
| configured_scaled | 2.776662 | 0.057249 | 2.855375 | PASS |
| old_learned_full | 0.680223 | 0.377001 | 0.666736 | FAIL |
| old_learned_scaled | 2.607578 | 0.041044 | 2.693539 | PASS |
| random_scaled | 2.884191 | 0.040656 | 2.985219 | FAIL |

기반 factual MAE는 changed-p donor에서 0.537432 A다. Effect target b+y_source−y_base가 출력 범위 [0,u] 밖에 있는 비율은 11.8164%이며, 이 범위 제약만으로 생기는 effect MAE 하한은 0.084810 A다.
이 하한을 raw score에서 빼거나 alignment가 회복한 성과로 계산하지 않았다. 기반 factual prediction의 편향을 별도로 보여 준다.
Feasible-trained의 noop 대비 effect 차이와 95% CI: -0.223284 [-0.238871, -0.207643] A.
Feasible-trained의 strength-only 대비 effect 차이와 95% CI: 0.063500 [0.059069, 0.067972] A.
Feasible-trained identity의 사전 gate upper: 0.066565 A. Noop 대비 effect 차이 gate upper: -0.205329 A.

### iit_identity

| Patch | Raw effect MAE, A | Identity change MAE, A | Absolute physical CF MAE, A | Test gate |
|---|---:|---:|---:|---|
| noop | 2.829629 | 0.000000 | 2.909936 | FAIL |
| weighted_full | 0.754574 | 0.439454 | 0.664695 | FAIL |
| weighted_scaled | 2.485622 | 0.058267 | 2.533520 | PASS |
| feasible_trained | 2.527485 | 0.059186 | 2.579157 | PASS |
| configured_full | 1.086529 | 0.328929 | 1.084732 | FAIL |
| configured_scaled | 2.451444 | 0.066174 | 2.503918 | PASS |
| old_learned_full | 0.785741 | 0.439334 | 0.672982 | FAIL |
| old_learned_scaled | 2.567700 | 0.045282 | 2.623268 | PASS |
| random_scaled | 2.737843 | 0.042340 | 2.809660 | PASS |

기반 factual MAE는 changed-p donor에서 0.549450 A다. Effect target b+y_source−y_base가 출력 범위 [0,u] 밖에 있는 비율은 12.8743%이며, 이 범위 제약만으로 생기는 effect MAE 하한은 0.105592 A다.
이 하한을 raw score에서 빼거나 alignment가 회복한 성과로 계산하지 않았다. 기반 factual prediction의 편향을 별도로 보여 준다.
Feasible-trained의 noop 대비 effect 차이와 95% CI: -0.302144 [-0.322629, -0.281504] A.
Feasible-trained의 strength-only 대비 effect 차이와 95% CI: 0.041863 [0.037448, 0.046306] A.
Feasible-trained identity의 사전 gate upper: 0.066743 A. Noop 대비 effect 차이 gate upper: -0.278852 A.

## 해석과 다음 판단

Identity constraint를 train에서 만족시킨 것과 새 command/root에서 identity가 일반화하는 것은 다르다. 효과를 거의 제거하면 identity 오차는 작아질 수 있으므로 noop 대비 effect 개선을 함께 요구했다. Feasible-trained가 strength-only보다 낫다는 주장도 별도 비교 결과가 뒷받침할 때만 가능하다.
Calibration에서 실패한 정책을 test 결과만 보고 선택하지 않았다. Test에서 일부 진단 정책의 gate가 통과하더라도 이번 사전 선택 절차의 채택 성공으로 바꾸지 않는다.
External mean/tail 결과와 native mechanistic patch 결과는 서로 다른 가설이다. External 성과가 native causal abstraction을 입증하지 않는다. Simulator labels와 explicit intervention metadata가 존재하는 환경의 초기 결과이며 actual deployment, sensor fusion, video world model에 대한 검증은 남아 있다.
참신성은 NOT VERIFIED다. 알려진 제약 투영, activation interchange, subspace alignment를 결합한 bounded 방법론 실험이며 신규 알고리즘 우선권 또는 논문 기여가 확립됐다고 주장하지 않는다.

## QA와 변경 기록

기계적 QA: PASS. 세부 결과는 QA.json에 있다. 실험 실행의 정확성과 연구 가설의 성공 여부를 구별했다.
v0.7 HGB fit 표기의 8개는 잘못된 설명이었다. 실제 저장된 객체는 query command를 공통 feature로 사용하는 HGB 2개다. 원본은 수정하지 않고 이번 compute ledger에서 바로잡았다.
Tail 표본 수는 fresh draw 전 1,024/group에서 1,280/group으로 고정했다. 1,024에서는 discordance가 전혀 없어도 보수적 upper가 0.5pp를 넘는 설계 문제를 해결했다. 결과를 보고 표본 수 또는 grid를 확장하지 않았다.
실제 계산값, raw predictions, donor roots, frozen model, source hashes, development/calibration 결정 시점은 함께 보존했다.
