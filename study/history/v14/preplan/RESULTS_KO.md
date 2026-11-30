# PrePlan-Boundary v0.14 결과 및 독립 검수

결정: NO_ADVANCE_KEEP_BASELINE. Confirmation: NOT_RUN_DEVELOPMENT_GATE_FAILED.

Primary는 matched boundary 대비 평균 −0.033203 m/root, 원래 full_unweighted 대비 −0.042969 m/root로 악화됐다. Full_unweighted 대비 새로운 unsafe roots는 R0/R1/R2에서 0/2/1개였다. 이번에 채택할 개선은 비교 절차의 명확성과 진단 가능성이고, opportunity-normalized policy는 기존 baseline을 대체하지 않는다.

이번 변경은 기존 PrePlan 프로젝트의 final-ensemble bounded residual head를 발전시켰다. 기존 v08-v13의 소스, 모델, 결과와 real-data 이력은 수정하지 않았다. Primary는 사전에 정한 normalized_boundary이며 실제 실행 결과를 본 후 후보, loss 계수, cap, iteration budget 또는 gate를 바꾸지 않았다.

## 1. 실제로 바꾼 부분

첫째, v13의 final ordinary와 boundary는 optimizer, own-q의 사용 역할과 checkpoint 선택이 달라 loss만의 비교로 해석할 수 없었다. v14에서는 세 final80 arm이 동일한 training roots, split, scaler, zero initialization, SLSQP budget, own-q soft-risk constraint, hard-iterate 선택을 사용한다. 비교의 처치는 objective 전체의 차이다. Boundary auxiliary target은 동일한 training truth에서 계산하며 추가 데이터나 외부 calibration label을 사용하지 않는다.

둘째, positive opportunity loss를 희소한 경계 사례의 progress weight 합으로 정규화했다. Inner-decision training roots에서 w_ia를 truth-safe, zero-head보다 빠름, zero-head에 거절됨, cap의 필요조건 envelope 내부라는 네 조건과 progress 증가량/24로 정의한다. D = mean_i sum_a w_ia를 optimization 전에 고정한다. 기존 항 mean_i sum_a w_ia hinge(margin-lower_ia)를 primary에서 D로 나눈다. D=0이면 항은 정확히 0이다.

이 변경은 positive 항의 unsafe 항 대비 상대적 가중치를 1/D배 키운다. Unsafe coefficient20, anchor.01, pinball, ridge, standardized cap.5와 risk constraint는 유지한다. 원래 분포에서 데이터를 생성했고 선택적 enrichment 또는 population importance weighting은 하지 않았다. 따라서 이 정규화는 목적함수 재가중이지 population risk의 불변성 보장이 아니다.

셋째, training roots를 replica당 2,048에서 8,192로 사전에 확대했다. v13과 v14의 차이는 training 규모와 절차를 모두 포함하므로 loss 효과를 해석하는 기본 비교는 v14 내부의 matched arms다. Frozen v13 head는 같은 신규 outer calibration과 evaluation에서 추가 대조군으로만 평가한다.

| Arm | 학습/선택 절차 | Objective | 모수 |
| --- | --- | --- | --- |
| matched_ordinary | 공통 SLSQP + own-q risk + hard checkpoint | pinball + ridge | 80 |
| matched_boundary | 동일 | base + 기존 positive/unsafe/anchor | 80 |
| normalized_boundary | 동일 | base + D로 정규화한 positive + 동일 unsafe/anchor | 80 |
| final_ordinary | L-BFGS-B endpoint | pinball + ridge | 80 |
| matched_component_ordinary | 4개 component별 L-BFGS-B endpoint | pinball + ridge | 4 × 80 |
| frozen_v13_final_* | 기존 head 고정, 신규 own outer q | 재학습 없음 | 기존 80씩 |

## 2. 데이터와 실제 계산량

| 항목 | 값 |
| --- | --- |
| 고유 fresh source roots | 33792 |
| Replica별 head training | 8192 = fit4096 + inner calibration2048 + inner decision2048 |
| Replica별 independent outer calibration | 1024 |
| Replica별 evaluation | 2048 |
| 새 head optimizer calls | 24 |
| 새 forecaster / backbone / geometry fit | 0 / 0 / 0 |
| Confirmation roots | 0 |
| 실행 시간(초) | 345.602623 |
| 스레드 / GPU | BLAS 1 / 미사용 |

Optimizer call은 replica당 endpoint ordinary1, matched3, component ordinary4로 총8개다. 3개의 frozen ensemble을 조건으로 서로 다른 source roots에서 학습·평가했다. 한 root의 4개 action, checkpoint, component를 독립 표본이나 추가 replica로 세지 않았다. Training inner calibration은 objective 및 constraint에 사용되는 training 역할이며 independent outer calibration으로 부르지 않는다.

| Replica | Positive roots /2048 | Positive action cells | D | 1/D | Unsafe training cells |
| --- | --- | --- | --- | --- | --- |
| 0 | 52 | 52 | 0.012085 | 82.747475 | 332 |
| 1 | 62 | 62 | 0.014771 | 67.702479 | 344 |
| 2 | 76 | 77 | 0.018066 | 55.351351 | 330 |

## 3. 외부 평가 결과

Progress 단위는 meter/root다. 아래 평균은 동결된 3개 replica의 기술통계이며 training-seed 모집단 추론이나 pooled-root 유의성 검정이 아니다. 각 replica의 evaluation은 2,048개 paired roots다. Unsafe는 fallback을 포함한다.

| Replica | Policy | Mean progress (m/root) | Unsafe roots | Selected checkpoint | Optimizer success |
| --- | --- | --- | --- | --- | --- |
| 0 | matched_ordinary | 21.489258 | 4 | 0 | True |
| 0 | matched_boundary | 21.489258 | 4 | 0 | True |
| 0 | normalized_boundary | 21.503906 | 2 | 9 | True |
| 1 | matched_ordinary | 21.594727 | 2 | 0 | True |
| 1 | matched_boundary | 21.603516 | 1 | 29 | True |
| 1 | normalized_boundary | 21.533203 | 3 | 2 | True |
| 2 | matched_ordinary | 21.477539 | 1 | 0 | True |
| 2 | matched_boundary | 21.477539 | 1 | 0 | True |
| 2 | normalized_boundary | 21.433594 | 1 | 56 | True |

Matched ordinary는 세 replica에서 zero checkpoint를 반환했다. R1은 안전 조건을 만족하는 iterate가 없어 사전 규칙에 따라 zero를 보존했으며, 이 zero 자체를 training eligible로 통과시킨 것은 아니다. Matched boundary는 R1의 checkpoint29만 비영(非零)이고 나머지는 zero다. 기존 boundary objective는 matched ordinary 대비 0/+0.008789/0 m/root, R1 unsafe2→1로 작은 신호를 보였으나 2/3 양수 조건을 충족하지 않는다.

Primary의 training checkpoint 선택은 feasible·paired-safe iterate 중 minimum comparator gain이 가장 큰 것을 고른다. 이 값이 반드시 양수여야 한다는 내부 조건은 없으며 실제 R1 training minimum gain은 −0.131836 m/root였다. 최종 채택은 별도의 엄격한 outer gate가 결정하므로 이 training 선택을 성능 개선 인증으로 해석하지 않는다. R0/R2 training minimum gain은 +0.002930/+0.049805였지만 outer full 비교는 모두 음수였다.

### Primary와 필수 대조군의 paired 비교

| Comparator | R0 gain | R1 gain | R2 gain | 3-replica mean | New unsafe R0/R1/R2 | Changed actions R0/R1/R2 |
| --- | --- | --- | --- | --- | --- | --- |
| full_unweighted | -0.017578 | -0.082031 | -0.029297 | -0.042969 | 0/2/1 | 18/31/29 |
| residual_ordinary | -0.017578 | -0.114258 | -0.035156 | -0.055664 | 0/1/0 | 17/32/30 |
| residual_utility_legacy | 0.073242 | -0.005859 | 0.064453 | 0.043945 | 0/2/1 | 22/23/28 |
| residual_utility_fixed | 0.049805 | -0.064453 | 0.070312 | 0.018555 | 0/1/1 | 22/21/29 |
| matched_component_ordinary | -0.026367 | -0.102539 | -0.049805 | -0.059570 | 0/2/0 | 18/36/33 |
| final_ordinary | -0.020508 | -0.111328 | -0.087891 | -0.073242 | 0/2/0 | 17/37/35 |
| matched_ordinary | 0.014648 | -0.061523 | -0.043945 | -0.030273 | 0/2/0 | 21/30/28 |
| matched_boundary | 0.014648 | -0.070312 | -0.043945 | -0.033203 | 0/3/0 | 21/30/28 |
| frozen_v13_final_ordinary | -0.020508 | -0.087891 | -0.043945 | -0.050781 | 0/2/0 | 17/34/34 |
| frozen_v13_final_boundary | 0.020508 | -0.061523 | -0.111328 | -0.050781 | 0/2/0 | 22/30/37 |

양의 gain과 observed new-unsafe 0은 구별해서 해석한다. New unsafe는 baseline에서는 안전했지만 candidate에서 unsafe인 root 수다. 총 unsafe가 줄어도 새 unsafe root가 발생할 수 있다. Observed0 또한 population risk nonincrease를 증명하지 않는다.

### Changed-support headroom

| Replica | Global truth-safe oracle upper | Primary changed roots vs full | Changed-support safe upper | 필요 기준 |
| --- | --- | --- | --- | --- |
| 0 | 0.685547 | 18 | 0.046875 | >=0.05 each |
| 1 | 0.585938 | 31 | 0.035156 | >=0.05 each |
| 2 | 0.793945 | 29 | 0.073242 | >=0.05 each |

Changed-support upper는 candidate가 실제로 action을 바꾼 roots에 한정해 가능한 truth-safe progress 증가의 낙관적 상한을 계산한다. 전체 oracle headroom이 커도 현재 head가 바꾼 사례에 실제로 접근 가능한 gain이 충분하다는 뜻은 아니다. Truth-only diagnostic을 실제 deployable policy로 사용하지 않는다.

## 4. 공통 이동과 q 재보정 진단

Standardized center change를 root별 action 평균 c_i와 action-specific residual r_ia로 분해하면, standardized lower change는 r_ia + c_i - delta_q다. 이는 계산상의 항등식이며 어떤 실패 기제를 인과적으로 입증한 결과가 아니다. 모든 roots/actions에 동일한 standardized 상수 이동을 가하고 q의 zero clipping이 비활성인 경우에만 center 이동과 q 이동이 정확히 상쇄되는 unit check를 수행했다. 일반적인 root별 또는 action별 이동은 이 상쇄 정리에 해당하지 않는다.

| Replica | Primary common RMS | Action-specific RMS | delta_q | Common-after-q RMS | Cap max |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.121812 | 0.216951 | -0.052328 | 0.143226 | 0.499989 |
| 1 | 0.207464 | 0.185574 | 0.002853 | 0.207138 | 0.499970 |
| 2 | 0.148904 | 0.262453 | 0.116737 | 0.162847 | 0.500000 |

| Replica | Fixed-zerohead-q diagnostic gain vs actual own-q | Changed roots | New unsafe | 해석 |
| --- | --- | --- | --- | --- |
| 0 | -0.005859 | 1 | 0 | calibrated alternative 아님 |
| 1 | 0.000000 | 0 | 0 | calibrated alternative 아님 |
| 2 | 0.084961 | 13 | 1 | calibrated alternative 아님 |

R0에서는 own-q를 사용한 실제 policy가 fixed-q 진단보다 +0.005859 m/root였고, R1은 action 차이가 0이었다. R1의 성능 저하를 q 이동만으로 설명할 수 없다. R2에서는 fixed-q 진단의 progress가 +0.084961 높지만 실제 own-q policy보다 새로운 unsafe가 1개 늘었다. 따라서 q를 고정하면 문제를 해결한다는 결론도 지지되지 않는다.

## 5. 사전 gate 판정

| Gate | PASS/FAIL |
| --- | --- |
| full_unweighted_mean_positive | FAIL |
| full_unweighted_positive_2_of_3 | FAIL |
| full_unweighted_no_new_unsafe | FAIL |
| residual_ordinary_mean_positive | FAIL |
| residual_ordinary_positive_2_of_3 | FAIL |
| residual_ordinary_no_new_unsafe | FAIL |
| residual_utility_legacy_mean_positive | PASS |
| residual_utility_legacy_positive_2_of_3 | PASS |
| residual_utility_legacy_no_new_unsafe | FAIL |
| residual_utility_fixed_mean_positive | PASS |
| residual_utility_fixed_positive_2_of_3 | PASS |
| residual_utility_fixed_no_new_unsafe | FAIL |
| matched_component_ordinary_mean_positive | FAIL |
| matched_component_ordinary_positive_2_of_3 | FAIL |
| matched_component_ordinary_no_new_unsafe | FAIL |
| final_ordinary_mean_positive | FAIL |
| final_ordinary_positive_2_of_3 | FAIL |
| final_ordinary_no_new_unsafe | FAIL |
| matched_ordinary_mean_positive | FAIL |
| matched_ordinary_positive_2_of_3 | FAIL |
| matched_ordinary_no_new_unsafe | FAIL |
| matched_boundary_mean_positive | FAIL |
| matched_boundary_positive_2_of_3 | FAIL |
| matched_boundary_no_new_unsafe | FAIL |
| frozen_v13_final_ordinary_mean_positive | FAIL |
| frozen_v13_final_ordinary_positive_2_of_3 | FAIL |
| frozen_v13_final_ordinary_no_new_unsafe | FAIL |
| frozen_v13_final_boundary_mean_positive | FAIL |
| frozen_v13_final_boundary_positive_2_of_3 | FAIL |
| frozen_v13_final_boundary_no_new_unsafe | FAIL |
| changed_support_headroom_ge005_each | FAIL |
| all_observable_poison_checks | PASS |
| primary_optimizer_success_all | PASS |

기존 6개 comparator의 평균 양수, 2/3 이상 양수, 모든 replica new-unsafe0와 각 replica changed-support headroom0.05를 유지했다. 추가 matched 및 frozen-v13 comparators에도 같은 기준을 적용했고 primary optimizer success를 추가했다. 하나라도 실패하면 confirmation을 실행하지 않는다.

## 6. 검수 결과

| 항목 | 결과 |
| --- | --- |
| new_seeds_unique | PASS |
| no_historical_seed_reuse | PASS |
| source_count_exact | PASS |
| frozen_source_hashes | PASS |
| dependencies_unchanged | PASS |
| preflight | PASS |
| feature_poison | PASS |
| selection_recomputed | PASS |
| development_gate_not_relaxed | PASS |
| stop_respected | PASS |
| development_call_ledger_exact | PASS |
| replay_and_arithmetic | PASS |
| cap_and_training_risk | PASS |
| outer_calibration_isolated | PASS |
| matched_procedure_and_normalizer | PASS |

| 수치 검사 | 최대 절대오차 |
| --- | --- |
| matched_ordinary | 1.263e-10 |
| matched_boundary | 1.516e-10 |
| normalized_boundary | 2.036e-10 |
| risk_constraint | 7.742e-11 |
| Uniform standardized translation | 4.441e-16 |
| Saved model replay | 0.000e+00 |

저장된 279개 paired comparison을 다시 계산했고, 192개 저장 roots에서 모델을 재실행했다. 이 QA는 새로운 source draw와 model fit를 수행하지 않았다. Matched arm의 공유 split, scaler, feature hash, risk ceiling, cap와 checkpoint 선택을 확인했다. D=0 처리와 boundary arms 간 unsafe/anchor 불변도 수치적으로 확인했다.

기존 dependency 646개와 동결한 실행 소스의 해시가 유지되었다. 수정 전 설계 기록은 INITIAL_REPORT_KO.md, 동결 소스는 initial_source에 보존했다. 사후 source 변경 및 outcome-driven 변경은 CHANGE_LEDGER.json에서 확인한다.

## 7. 해석 가능한 범위와 후속 방향

이 실험은 희소한 positive boundary signal의 희석을 줄인 목적함수가 같은 training 절차에서 행동과 성과를 어떻게 바꾸는지 평가한다. SLSQP success는 solver 종료 상태이며 전역 최적성이나 유일한 해를 보장하지 않는다. 같은 150 iteration 상한은 각 loss가 같은 최적화 난도를 갖는다는 뜻도 아니다.

개선된 experimental design과 성능 개선 채택은 별개의 판단이다. Primary가 원래 baseline과 사전 safety/progress gate를 모두 넘기 전까지 기존 policy를 대체하지 않는다. Boundary loss의 추가가 항상 유리하다거나 증가한 training 데이터만으로 개선되었다고 주장하지 않는다.

다음 변경을 검토한다면 현재 결과에서 가장 직접적인 미해결 조건에 초점을 둔다. 총 soft unsafe 제약과 paired new-unsafe gate가 어긋나는 경우 baseline-safe root에서의 새로운 unsafe 전이를 별도로 다루는 training objective/constraint를 검토할 수 있다. 행동 변화 support 자체가 작은 경우 관측 가능한 boundary feature의 추가 정보와 cap 내부에서의 도달 가능성을 먼저 진단할 수 있다. 이러한 다음 후보는 이번 version의 실험 결과가 아니며 새 protocol과 독립적인 평가를 필요로 한다. 이번 결과를 본 후 현 version의 coefficient나 cap을 변경하지 않았다.

이 데이터는 synthetic research이며 real-world robot deployment, customer validation, 조건부 coverage, 전체 반복 연구 과정의 오류율 제어, population risk nonincrease 또는 새로운 방법론의 학술적 novelty를 입증하지 않는다. 모두 NOT VERIFIED다.

## 8. 선행 연구와 근거

Yeh et al., End-to-End Conformal Calibration for Optimization Under Uncertainty는 downstream decision loss를 uncertainty-set 학습에 연결하는 선행 방향을 제시한다. 따라서 calibration을 내부 목적함수에 넣었다는 사실만으로 새 연구 기여라고 주장할 수 없다. https://arxiv.org/abs/2409.20534

Mandi et al., Decision-Focused Learning: Through the Lens of Learning to Rank는 feasible solution의 순위 학습과 pointwise/pairwise/listwise loss를 다룬다. 본 실험은 이 논문의 방법을 재현하거나 우월성을 검증한 것이 아니다. https://proceedings.mlr.press/v162/mandi22a.html

모든 실제 수치의 직접 근거는 results/results.json, replica별 training_audit.json, evaluation_arrays.npz, calibration_arrays.npz와 models.joblib다. 외부 논문은 배경을 뒷받침하며 이번 실험 성능의 근거를 대체하지 않는다.
