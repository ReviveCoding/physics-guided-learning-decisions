# Physical-Causal-Intervention v0.14 결과와 검증

## 1. 결론

두 분기의 개선을 실제 구현하고 새로운 synthetic root 16,000개로 검증했다. Representation 보호 제약은 null 손상을 크게 줄였지만 효과 복원 오차가 증가했다. Output의 local action-cost 정책은 동결 v13 binary보다 response 오차를 줄였으나 기존 tail 안전 기준을 통과하지 못했다. 두 분기 모두 기존 최종 채택 결정을 유지한다. 새 후보를 기존 최종본으로 승격하지 않는다.

이 결과는 실험을 하지 않은 제안이 아니다. 네 개의 34-parameter intervention head와 아홉 개의 local cost regressor를 새로 학습했고, 별도 개발·보정·확인 root에서 평가했다. 물리 예측기, encoder, adapter와 방향 기저는 그대로 동결했다. 소스, 데이터 namespace, 학습 예산, 기준을 새 데이터 생성 전에 고정했다.

## 2. 실행 범위

| 분기 | 학습 | 개발 | 보정 | 확인 | 새 fit |
|---|---:|---:|---:|---:|---:|
| Representation | 512 roots | 256 | 384 | 768 | 4 heads |
| Output | 3,840 roots | 1,280 | 2,560 | 6,400 | 9 regressors |

Representation의 8/16/24/32 command, 8개 crossed cell, 양쪽 world는 각 root 내부의 반복 조건이다. 독립 표본 수에 더하지 않았다. Output의 response 통계는 A/B 두 그룹의 2,560 confirmation roots를 사용하며 MSE·tail·전체 cell 분석은 6,400 roots를 사용한다. 동일한 frozen predictor에 대한 조건부 검증이며, 별도 training seed 반복 검증은 하지 않았다.

기존 v08–v13 데이터와 ID 전체 및 seed-key prefix의 겹침을 확인했다. 새 root 사이도 겹침이 없다. 원본 소스와 결과 파일을 변경하지 않았다. 개발/보정 실패 뒤 confirmation을 진행하는 것은 사전에 정한 진단 절차였으며, 그 결과를 이용한 후보 변경이나 재학습은 하지 않았다.

## 3. Representation: 무엇을 바꿨는가

기존 rank-2 conditional rotation과 정확히 같은 16개 관측 feature, 34개 parameter, objective, optimizer, 8/32 학습 command를 유지했다. 보호 후보에만 root별 null 손상의 smooth maximum과 0.1 A 초과량에 대한 학습 평균 제약을 추가했다. 비교용 output head에도 같은 보호 제약을 적용했다. 새 모델 네 개가 모두 단일 SLSQP 실행, 최대 600 iteration 내에서 수렴했다. 평균 제약은 모든 개별 case에 대한 상한 보장이 아니다.

| 새 head | 수렴 | Iterations | 학습 constraint 최대 초과 |
|---|---|---:|---:|
| standard_rotation | True | 545 | 0 |
| protected_rotation | True | 283 | 4.68e-11 |
| standard_output | True | 262 | 3.37e-10 |
| protected_output | True | 231 | 5.21e-12 |

모든 stage에서 동일 root에 4개 command를 모두 평가했다. 원래 dev 8/32, cal/confirmation 16/24 gate는 그대로 두고, 4-command 결과는 별도로 기록했다. 동결 v13 rotation, 두 output control, random/orthogonal/full-hidden 및 학습 identity-matched control을 보존했다.

### 3.1 Confirmation의 같은 768 roots, 4 commands

| 방법 | Effect MAE A | Null identity 평균 A | Root 최대 null 평균 A | Root 최대 null >0.1 A |
|---|---:|---:|---:|---:|
| frozen_v13_rotation | 1.613258 | 0.027180 | 0.227770 | 317/768 |
| standard_rotation | 1.589070 | 0.027096 | 0.202862 | 284/768 |
| protected_rotation | 1.867534 | 0.003299 | 0.032864 | 67/768 |
| standard_output | 1.636471 | 0.029035 | 0.179798 | 278/768 |
| protected_output | 1.855154 | 0.004262 | 0.030639 | 56/768 |

보호 rotation은 동결 v13 대비 root 최대 null 평균을 0.227770 A에서 0.032864 A로, 0.1 A 초과 root를 317개에서 67개로 줄였다. 동시에 effect MAE는 1.613258 A에서 1.867534 A로 증가했다. 손상 억제는 확인되었지만, 성능과 손상을 함께 개선한 후보라고 해석할 수 없다.

- protected_minus_frozen_effect_all4_a: 0.254275, paired-root 95% CI [0.236878, 0.272146].
- protected_minus_frozen_rootmaxnull_a: -0.194906, paired-root 95% CI [-0.218918, -0.171985].
- standard_minus_frozen_effect_all4_a: -0.024188, paired-root 95% CI [-0.031962, -0.016300].

위 추가 CI는 결과 해석을 위한 사후 기술 통계다. 기존 채택 gate를 대체하거나 추가 다중검정 보장을 주장하지 않는다.

### 3.2 Command 효과가 분리되었는가

| Command A | Standard rotation | Standard output | Rotation minus output |
|---|---:|---:|---:|
| 8 | 0.014009 | 0.007253 | +0.006757 |
| 16 | 0.674399 | 0.606944 | +0.067455 |
| 24 | 2.097481 | 2.445536 | -0.348055 |
| 32 | 3.570391 | 3.486151 | +0.084239 |

24 A에서만 rotation의 큰 이득이 나타났고 8/16/32 A에서는 output control의 오차가 더 작았다. 같은 roots를 사용했으므로 이전처럼 command 차이와 root 표본 차이가 완전히 섞여 있지 않다. (16/24 평균 차이) minus (8/32 평균 차이)는 -0.185798 A, paired 95% CI [-0.214482, -0.157112]였다. 이 결과는 이번 fixed-model synthetic 실험의 command 의존성을 보여준다. 모든 물리계에 일반화한 결론은 아니다.

### 3.3 기존 gate 판정

| 후보 | 원래 confirmation 16/24 null upper A | All4 null upper A | 최종 채택 |
|---|---:|---:|---|
| standard_rotation | 0.109380 | 0.132754 | NO ADVANCE |
| protected_rotation | 0.007622 | 0.027318 | NO ADVANCE |

보호 후보의 null gate는 통과했지만 unrestricted output control 대비 effect 우위가 사라졌다. 보호 output과의 16/24 차이도 upper −0.003538 A로 기존 −0.02 A 기준을 충족하지 못했다. 표준 rotation은 효과가 좋지만 null upper가 기존 0.1 A를 초과했다. 따라서 기존 모든 핵심 조건을 함께 만족한 신규 후보는 없다.

## 4. Output: action별 비용으로 hard decision을 구성

raw/half/full의 기존 capped action 세 개를 보존했다. 양쪽 history의 paired response를 사용해 학습 label을 만들되, 한쪽 action을 평가할 때 다른 쪽은 동결 v13 binary reference action에 고정했다. 각 history의 기존 16개 local feature로 response/MSE/tail action-cost를 예측하는 작은 모델 아홉 개를 학습했다. 실제 추론에는 상대 history, truth, group label을 넣지 않았다.

Reference action의 예측 상대 비용은 0으로 고정했다. 예측 MSE와 tail 악화가 없는 대안 중 response 이득이 threshold 이상인 action만 선택했다. Threshold 후보는 학습 gain quantile로 정하고 fresh development에서 기존 hard gate를 통과한 최소 response 후보를 선택했다. 선택된 threshold는 0이며 보정 이후 바꾸지 않았다. action-label 변경 3,738 histories 가운데 실제 예측이 달라진 것은 3,306 histories다. 0 gain tie 때문에 바뀐 action은 0개다.

### 4.1 Confirmation

| 방법 | Response MAE A | MSE delta A² vs raw | Tail delta pp vs raw |
|---|---:|---:|---:|
| hgb | 2.051308 | +0.000000 | +0.00000 |
| frozen_v12 | 1.977497 | -0.005960 | +0.06250 |
| frozen_v13_binary | 1.982599 | -0.006592 | +0.10938 |
| frozen_v13_menu | 2.019544 | -0.004488 | +0.12500 |
| selected_policy | 1.977627 | -0.012893 | +0.09375 |
| soft_mean_output | 1.980704 | -0.014286 | +0.12500 |
| oracle_joint | 1.840526 | -0.093029 | -0.14062 |
| oracle_root_risk | 1.877071 | -0.100739 | -0.14062 |

새 hard policy는 v13 binary보다 0.004972 A 낮은 response MAE를 얻었다. 두 방법을 같은 A/B roots에서 비교한 95% CI는 [−0.007514, −0.002462] A다. v13 menu 대비 차이는 −0.041917 A, CI [−0.047828, −0.036126] A다. 그러나 동결 v12 대비 차이는 +0.000130 A, CI [−0.004398, +0.004493] A이므로 더 강한 이전 정책을 능가했다고 주장할 수 없다.

### 4.2 Oracle, soft, hard, fallback 분해

Joint oracle의 response MAE는 1.840526 A, root별 MSE/tail 악화를 막는 oracle은 1.877071 A다. 두 oracle 모두 true paired labels를 이용해 9개 action pair를 선택하므로 local policy가 달성할 수 있는 성능이라고 해석할 수 없다.

학습 비용의 temperature 0.02 soft probability를 두 world에서 독립적으로 샘플링했을 때 기대 response MAE는 1.981252 A다. Soft 평균 prediction의 loss는 1.980704 A이며, deterministic hard policy는 1.977627 A다. 기대 loss와 평균 prediction의 loss는 다른 양이므로 별도로 계산했다. 이번 selected threshold는 0이어서 unthresholded hard와 thresholded hard가 같다. 개발 gate를 통과했으므로 global raw fallback은 활성화되지 않았다. 보정 실패 후 정책을 다시 선택하지 않았다.

### 4.3 왜 승격되지 않았는가

보정 tail delta는 +0.1953125 pp로 기존 비증가 조건을 통과하지 못했다. Confirmation에서는 raw 대비 새 harm 10 roots, avoid 4 roots로 tail delta +0.09375 pp가 나왔다. 기존 groupwise Clopper–Pearson 구성의 보수적 upper는 0.694739 pp이며 기존 허용 0.5 pp를 초과한다. Response, MSE, 20-cell, shape 검증은 통과했지만 이 실패를 평균 성능 개선으로 상쇄하지 않았다.

새 정책의 raw 대비 harm 10개는 모두 동결 reference에도 있었고, reference만 가진 harm 2개는 제거했다. 동시에 reference 대비 harm 1개, avoid 2개가 존재한다. T 그룹의 raw 대비 harm 6개는 그대로 남았다. 학습 tail action-cost label이 0이 아닌 독립 root는 3,840개 중 21개뿐이었다. 이것은 희귀 tail 정보의 제한과 reference-relative 정책이 절대 안전 조건을 자동으로 보장하지 않는다는 문제를 보여주는 진단이다. 실패의 유일한 원인을 증명한 것은 아니다.

## 5. QA와 보존

독립 산술 재계산 최대 오차는 1.78e-15, rank-2 orthonormality 최대 오차는 7.77e-16다. 저장한 모델과 array를 다시 읽어 예측을 재생했으며 truth/metadata/group poisoning, local-history 순서 교환, raw 0.2 A cap, shape 비악화, source hash, 이전 데이터 비중복, 사전 freeze 순서를 확인했다. 모두 PASS다. 과학적 채택 gate의 실패와 구현 QA의 PASS는 다른 판단이다.

기존 bootstrap helper의 n_roots metadata는 A/B response에도 전체 입력 6,400을 표시하는 관례가 있다. 원본 산술과 결과는 보존하고 METADATA_SCOPE_CLARIFICATION.json에 response 유효 N=2,560을 명시했다. 새 reports에는 n_response_roots를 따로 기록했다. 이 metadata 정정은 interval, point estimate, threshold를 바꾸지 않는다. 실행 오류로 인한 코드 재작성, 숨긴 재시작 또는 새 data draw는 없다. HiGHS threads option forwarding 경고는 원본 dependency의 경고이며 로그를 보존했다.

## 6. 다음에 개선할 지점

Representation은 rank-2를 유지한 채 command별 손상/효과 비율을 학습하고, root maximum에 일괄 제약을 가하는 대신 observable-only risk estimate의 불확실성을 포함한 선택적 attenuation을 다음 후보로 검토할 가치가 있다. 이번 결과에서는 24 A 이득을 줄이는 것이 보호 비용의 큰 부분이므로 command별 공정한 matched-output comparison을 먼저 유지해야 한다. 새로운 후보는 새 protocol와 roots에서 검증해야 하며, 이번 confirmation을 tuning에 재사용하지 않는다.

Output은 새 action menu 확대보다 현재 absolute raw-reference tail 조건을 직접 모델링하는 것이 우선이다. 상대 비용만 0으로 두는 reference를 무조건 안전하게 취급하지 않고, training-only uncertainty와 tail-focused data 확보를 결합한 conservative action allowance가 다음 후보가 될 수 있다. T 그룹 label은 진단에만 쓰고 local inference 계약을 유지한다. 목표 분포를 바꾸는 tail oversampling을 사용한다면 importance weighting과 원래 분포의 별도 보정이 필요하다. 이 부분은 아직 구현하거나 검증한 성과가 아니다.

## 7. 근거와 재현 파일

실험 숫자의 직접 근거는 native/results.json, external/results.json, 저장 prediction NPZ와 QA.json이다. POSTHOC_DIAGNOSTICS.json의 추가 CI 및 실패 분해는 사후 진단으로 표시했다. 원본 source, protocol, fitted models, training labels, root arrays를 함께 보존했다.

방법론 배경은 다음 원문으로 확인했다. [Minimizing Collateral Damage in Activation Steering](https://arxiv.org/abs/2605.01167)은 비대상 feature 손상과 제약된 intervention의 배경이다. 여기서 실행한 root-null 제약과 동일한 알고리즘을 재현했다고 주장하지 않는다. [Causal Abstractions of Neural Networks](https://arxiv.org/abs/2106.02997)는 representation의 causal 역할을 intervention으로 검증하는 배경이다. 이번 작은 synthetic 실험으로 unique causal abstraction 또는 새로운 원천 알고리즘을 입증하지 않았다.
