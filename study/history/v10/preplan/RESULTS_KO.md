# PrePlan v0.10 실제 실행 및 재검수 결과

## 1. 결론

NO ADVANCE, KEEP BASELINE. 두 개의 관측 기반 그룹에 대한 유한 가중치 교란, 실제 HGB 재학습, 독립 보정과 hard-action 평가를 구현하고 끝까지 실행했다. 개발에서 선택된 selected_fragile_plus는 세 번의 개발 반복에서 양의 효과를 보였으나 세 번의 독립 확인에서는 효과 방향이 바뀌었다. 기존 0.05 m practical margin과 동시 비교 기준을 만족하지 못했다. 기존 v0.9의 연구 결론과 baseline을 유지한다.

검수 PASS는 구현 및 결과 재현의 PASS다. 방법의 성능 개선, 현실 효과 또는 novelty의 PASS가 아니다.

## 2. 실행 범위와 보존

| 항목 | 실제 실행 |
|---|---|
| 새 source roots | 24,576 |
| 제외한 과거 source seeds | 52,418 |
| HGB fitting 호출 | 168 |
| 전체 실행 시간 | 149.028초 |
| 개발 | 독립 train1024 / inner-cal512 / inner-validation1024를 3회 |
| 확인 | 독립 train1024 / calibration512 / guard2048 / test2048을 3회 |
| CPU | process당 numerical threads1; GPU 및 외부 계산 없음 |
| v0.8 / v0.9 보존 | snapshot의 2,023개 파일 hash 동일 |
| 실행 후 tuning | 없음 |

세 반복은 새 head-training 및 calibration 자료에 대해 독립이다. 기반 forecaster, node, geometry, source 생성기는 공유된 고정 자원이다. 전체 시스템의 모든 학습 불확실성을 포괄하는 반복 실험은 아니다. 세 반복의 root를 합쳐 training uncertainty가 반영된 신뢰구간을 주장하지 않았다.

## 3. 최소 변경한 알고리즘

기존 네 역할 H/T1/T2/T3를 보존했다. H의 outcome은 H의 pilot, q, g 또는 group weight를 만드는 데 사용하지 않는다. 기존 D와 C/g 진단은 유지하되 새 가중치는 C/g 예측으로 만들지 않았다. g 구조나 용량을 확대하지 않았다.

두 그룹은 결과를 보기 전에 고정했다. missed_faster는 현재 pilot-selected action보다 빠르고 lower가 [-0.5,0)에 있는 action이다. selected_fragile은 현재 선택된 action 중 lower가 [0,0.5]에 있는 action이다. 미인증 fallback은 후자에서 제외한다.

각 H fold에서 binary mask의 평균을 빼고 최대 절대값으로 나눈 방향 b를 만들었다. 가중치는 1±0.25b다. fold 질량은 평균1, 범위는 [0.75,1.25]이며 동일 root의 4개 action 구조를 유지한다. action-only, within-action permutation, whole-root-vector permutation을 각각 같은 parent weight 분포에 대한 대조군으로 구성했다. whole-root permutation은 joint vector multiset과 root total의 분포를 보존하며 같은 원래 root에 붙는 총질량을 보존하는 것은 아니다.

유한 그룹 효과는 [U(plus 재학습, 자신의 재보정)-U(minus 재학습, 자신의 재보정)]/0.5다. 미소 미분이나 개별 training sample influence로 해석하지 않는다.

## 4. 개발 결과와 사전 고정된 선택

| 고정 후보 | 개발0 Δprogress m | 개발1 | 개발2 | 반복 평균 | 신규 unsafe 합계 | 적격 |
|---|---:|---:|---:|---:|---:|---|
| missed_faster_plus | +0.04101562 | -0.01171875 | +0.02929688 | +0.01953125 | 0 | True |
| missed_faster_minus | +0.02929688 | +0.01171875 | +0.01757812 | +0.01953125 | 0 | True |
| selected_fragile_plus | +0.02343750 | +0.04687500 | +0.01757812 | +0.02929688 | 0 | True |
| selected_fragile_minus | -0.02343750 | -0.01171875 | -0.02343750 | -0.01953125 | 0 | False |

개발 기준은 평균효과 양수, 3회 중 2회 이상 양수, neutral 대비 신규 unsafe0, boundary oracle opportunity 평균0.05 m 이상이었다. 적격 후보 중 평균효과가 가장 큰 selected_fragile_plus를 외부 calibration/guard/test 생성 전에 고정했다. 개발 prerequisite은 최종 채택 기준과 다르며 이를 최종 개선으로 해석하지 않았다.

### 개발에서 확인한 실제 유한 그룹 효과

| 그룹 | 개발0 | 개발1 | 개발2 | 단위와 범위 |
|---|---:|---:|---:|---|
| missed_faster | +0.02343750 | -0.04687500 | +0.02343750 | m / weight-direction unit; 유한 group procedure |
| selected_fragile | +0.09375000 | +0.11718750 | +0.08203125 | m / weight-direction unit; 유한 group procedure |

selected_fragile의 plus-minus 방향은 세 개발 반복 모두 일치했다. 이는 plus가 neutral 또는 기존 방법보다 새로운 데이터에서 우수하다는 명제와는 다르다.

## 5. 기회가 있다는 것과 실제 학습이 기회를 활용하는 것

| 개발 반복 | 전체 safe oracle 상한 m | boundary oracle 상한 m | boundary 기회 roots | 후보 changed roots | 후보 support의 truth-safe 상한 m |
|---|---:|---:|---:|---:|---:|
| 0 | 0.84375000 | 0.48046875 | 39 | 4 | 0.04101562 |
| 1 | 0.71484375 | 0.46289062 | 37 | 4 | 0.04687500 |
| 2 | 0.76171875 | 0.49218750 | 40 | 5 | 0.04101562 |

넓은 boundary에 개선 가능한 truth-safe action은 존재했다. 그러나 선택된 후보가 실제 바꾼 root support의 truth-safe 상한은 세 개발 반복 모두0.05 m 미만이었다. 따라서 기회 자체가 전혀 없다는 설명은 약해졌지만, 실제 학습 변화가 충분한 기회를 활성화하지 못한다는 병목은 남았다. oracle은 outcome을 사용하는 연구 진단이며 배포 가능한 정책이 아니다.

개발 prerequisite은 넓은 boundary opportunity를 사전에 명시했으므로 확인 실험을 계속했다. 실제 결과를 본 뒤 support 상한을 새로운 중단 조건으로 소급 적용하지 않았다.

## 6. center와 q의 hard-action 기여 분해

개발에서 (m0,q0),(m1,q0),(m0,q1),(m1,q1) 네 조합을 평가했다. 두 순서의 평균으로 center와 q 기여를 분해했으며 둘의 합은 실제 전체 progress 차이와 root별로 정확히 일치했다. 교차 q 조합은 진단용이며 인증된 정책으로 취급하지 않았다.

| 선택 후보의 개발 반복 | center 기여 m | q 기여 m | 합계 m |
|---|---:|---:|---:|
| 0 | +0.00585938 | +0.01757812 | +0.02343750 |
| 1 | -0.01757812 | +0.06445312 | +0.04687500 |
| 2 | +0.01757812 | +0.00000000 | +0.01757812 |

개발1에서는 center 기여가 음수였지만 q 변화의 이익이 이를 초과했다. 개발2에서는 progress 증가가 center 경로에 귀속되었다. 동일한 그룹 방향도 다른 training/calibration sample에서 같은 내부 경로로 작동한다고 볼 수 없다.

기존 C/g signal gate는 개발3회와 확인3회 모두 FAIL이었다. v0.9의 별도 matched transport 진단과 이번 실제 그룹 교란 효과는 구분한다. 이번 결과로 C predictor가 실제 training-weight influence를 예측한다고 주장하지 않는다.

## 7. 독립 확인 결과

| 반복 | 후보−neutral Δprogress m | 22-family 조정 CI | 후보/neutral unsafe | 신규/회피 unsafe | changed roots | 절대 guard | 최종 gate |
|---|---:|---|---|---|---:|---|---|
| 0 | -0.00878906 | [-0.05273438, +0.03515625] | 1/1 | 0/0 | 6 | PASS | NO ADVANCE |
| 1 | -0.03222656 | [-0.09375000, +0.01252108] | 4/6 | 0/2 | 7 | PASS | NO ADVANCE |
| 2 | +0.03808594 | [-0.00585938, +0.10253906] | 0/0 | 0/0 | 6 | PASS | NO ADVANCE |

독립 training 반복 세 개의 기술적 평균은 -0.0009765625 m다. 이 평균에 root-pooled 신뢰구간을 붙여 전체 학습 불확실성을 검증했다고 주장하지 않는다. 세 번 모두 point estimate가0.05 m 미만이고, 조정 CI는0을 포함한다.

### 모든 사전 선언 비교군

| 후보의 comparator | 확인0 Δm | 확인1 Δm | 확인2 Δm |
|---|---:|---:|---:|
| full_unweighted | -0.00878906 | -0.03222656 | +0.03808594 |
| full_direct_v08 | -0.01464844 | -0.05859375 | +0.02050781 |
| full_direct_v08_shrink | -0.02343750 | -0.04980469 | +0.05859375 |
| full_direct_shrink_action_only | -0.03808594 | -0.04687500 | +0.01171875 |
| full_direct_shrink_within_action | -0.05566406 | -0.04394531 | +0.03222656 |
| full_direct_shrink_root_permuted | -0.04980469 | -0.03808594 | +0.07617188 |
| full_direct_shrink | -0.04687500 | -0.03222656 | +0.02929688 |
| group_selected_fragile_plus_action_only | +0.00585938 | -0.04980469 | +0.02929688 |
| group_selected_fragile_plus_within_action | -0.02050781 | -0.03808594 | +0.02343750 |
| group_selected_fragile_plus_root_permuted | -0.00292969 | -0.03222656 | +0.04980469 |

원래 여섯 comparator를 삭제하지 않았다. 여기에 기존 v0.9 후보와 새 후보의 세 matched weight control을 추가했다. 새 후보가 자신의 control을 안정적으로 이긴다는 증거도 부족하다.

## 8. 이전 gate와 새 family를 별도 보고

기존 v0.9 후보는 원래14-policy guard와12-family 비교를 유지해 재평가했다. 새 후보는 사전에 선언한18-policy guard와22-family 비교를 사용했다. 원래12개 contrast도 확장22-family 결과에 별도로 저장했다. 양쪽 모두 세 확인 반복에서 NO ADVANCE다.

최종 조건은 guard PASS, 모든 comparator 대비 평균 gain≥0.05 m, family-adjusted lower>0, new unsafe0다. 성공한 일부 comparator만 골라 채택하지 않았다. 3회 모두 통과해야 한다는 추가 조건 역시 사전에 고정했으며, 실제로는 각 반복이 자체 조건부터 실패했다.

절대 guard의 후보 위험 상한은 확인0/1/2에서 각각 0.286995%, 0.653351%, 0.653351%로 모두1% 아래다. 그러나 neutral 대비 relative-risk difference 상한은 +0.330504 pp, +0.328137 pp, +0.330504 pp로0보다 크다. 관측된 신규 unsafe0을 population risk nonincrease 증명으로 바꾸지 않는다.

## 9. 독립 재검수와 수정 기록

read-only verifier는 15개 evaluation role, 282개 saved-model prediction 배열, 6개 finite group effect를 다시 계산했다. own-q, hard action, raw outcomes, 역할 분리, 그룹 가중치 및 control, seed 중복, oracle 진단, center/q 항등식, 선택과 paired statistic을 확인했다. fitting이나 새 root 생성 없이 PASS했다.

held-label poison은 각 replica에서 한 개의 전체 H fold에 적용했다. 그 H의 모든 outcome에1000을 더한 뒤 pilot/g를 다시 fitting해 lower, q, D, 기존 weight, g prediction이 그대로임을 확인했다. 네 fold 전체의 disjoint role 구조는 별도로 검사했다. 모든 fold를 실제 poison refit했다는 주장은 하지 않는다.

최초 작성본은 source_v1_before_review에 보존했다. 실행 전 검토에서 boolean mask에 대한 np.ptp 상수 검사를 all-equal 비교로 수정했다. 이때 새 과학적 outcome이나 fitting은 없었다. 실제 실험 attempt는1회였으며 exit0으로 완료했다. 첫 outcome 이후 코드나 threshold를 수정하지 않았다.

| 검수 범주 | 결과 |
|---|---|
| protocol_and_code_frozen_before_data | PASS |
| fresh_seed_exclusion | PASS |
| v08_v09_byte_preservation | PASS |
| H_T1_T2_T3_roles | PASS |
| held_label_poison_invariance_tested_one_fold_per_replica | PASS |
| weight_mass_range_root_controls | PASS |
| actual_refit_own_q_hard_action | PASS |
| finite_group_effect_not_individual_influence | PASS |
| center_q_attribution_identity | PASS |
| independent_development_and_confirmation_roles | PASS |
| original_six_comparators_and_margin_preserved | PASS |
| old_and_expanded_families_separated | PASS |
| candidate_selection_before_external | PASS |
| no_test_tuning | PASS |
| unchanged_scientific_decision | PASS |
| population_relative_risk_nonincrease | NOT VERIFIED |
| full_system_training_uncertainty | NOT VERIFIED |
| real_world_effect | NOT VERIFIED |
| novelty | NOT VERIFIED |

별도 수치 검산도 PASS했다. saved-model prediction264개,15개 role의 own-q/action,30개 후보 interval과 old/expanded family, 기존6개 comparator를 직접 재현했으며 최대 오차는0이었다. peer 증거는 상위 verification/PEER_PREPLAN.json에 저장되어 있다.

## 10. 이번 단계에서 해결한 것과 남은 것

해결한 것은 proxy만 보고 training effect를 추정하던 연결의 공백이다. 제한된 두 그룹에 대해서는 실제 reweight→refit→recalibrate→hard action의 유한 효과를 직접 측정하고, center/q 기여를 분리하고, 독립 training 반복에서 확인했다.

남은 것은 새 방향의 성과 일반화와 실질적 action support 확장이다. 개발의 같은 방향 효과가 확인에서 유지되지 않았으며 matched control 대비 우위도 일관되지 않았다. 그룹 정의, 희소성, q의 표본 변동과 HGB의 비매끄러운 반응을 분리하는 추가 연구는 가능하지만, 이번 확인 결과로 epsilon이나 threshold를 조정해 재시험하지 않았다.

현재의 결과는 더 큰 g 모델이나 더 많은 test 반복을 정당화하지 않는다. 새로운 알고리즘 주장은 새 사전등록과 별도 검증을 거쳐야 하며, 이번 baseline replacement는 하지 않는다.

## 11. 관련 기존 방법과 해석 범위

아래는 이미 알려진 연구 기반이다. 이번 코드가 이 논문들의 보장이나 독창성을 자동으로 물려받는다는 의미가 아니다.

- Smart Predict then Optimize: https://arxiv.org/abs/1710.08005
- End-to-End Conformal Calibration for Optimization Under Uncertainty: https://arxiv.org/abs/2409.20534
- Learn then Test: https://arxiv.org/abs/2110.01052

참신성, 물리 현장 효과, foundation model 해석 가능성, individual influence는 이번 실험으로 입증하지 않았다.

## 12. 결과 추적 위치

- protocol.json과 results/protocol_before_any_draw.json: 사전 고정 및 hash.
- results/dev_0, dev_1, dev_2: 개발 원시값, 모델, 그룹 효과, oracle 진단과 분해.
- results/candidate_selection_before_external.json: 외부 데이터 생성 전 선택.
- results/confirmation_0, confirmation_1, confirmation_2: 각각의 독립 확인.
- results/inputs와 results/prepared: source track, feature, 실제 synthetic outcome.
- results.json, QA.json, verification.log: 결과와 재검수.
- CHANGE_LEDGER.json, source_v1_before_review, run_attempt_01.log: 최초 버전과 수정/실행 이력.
