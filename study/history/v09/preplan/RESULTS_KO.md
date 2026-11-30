# PrePlan v0.9 초기 실험 결과

## 1. 결론

동점 동일-weight 처리와 고정 0.5 수축, whole-root-vector permutation control을 실제 구현하고 새 자료에서 실행했다. 구현과 독립 계산 replay는 PASS다. 그러나 사전 candidate Tie + shrink는 최종 재보정 후의 utility advance gate를 통과하지 못했다. 기존 baseline을 유지한다.

C/g의 별도 training-only matched-transport gate는 네 조건 모두 PASS였다. 이는 이번 개선에서 확인한 긍정적 진단이다. 기존 small-pilot OOF signal gate는 여전히 FAIL이므로 g 구조 확대나 새 C-weight final arm을 실행하지 않았다. 이 둘의 판단을 합쳐 연구 전체 성공으로 처리하지 않는다.

원본 v0.8 전체 1,452개 파일의 hash는 실행 전후와 독립 replay에서 동일했다. 첫 실행이 성공했고 중단·교정·재실행은 없었다.

## 2. 실제 시행 범위

| 항목 | 실제 값 |
|---|---:|
| 새 독립 roots | 13,568 |
| Main train / calibration / guard / test | 1,024 / 512 / 2,048 / 2,048 |
| Training-only transport roots | 7,936 |
| 독립 final training sample | 1 |
| Final head fits | 12 |
| 전체 model fit calls | 36 |
| 성공 실행 wall time, CPU numerical thread1 | 59.61초 |
| 독립 replay의 추가 fit / roots | 0 / 0 |
| 차단한 과거 source seeds | 38,850 |

36 fits는 OOF pilot4 + g4, final12, H-outcome poisoning pilot4 + g4, matched transport pilot4 + g4다. Anchor는 main full head를 재사용하므로 추가 fit이 없다. Roots를 action cells나 tracks 수로 부풀리지 않았다.

## 3. Weight 변경은 의도대로 구현되었는가

새 main train의 raw direct score는 2,880/4,096 cells, 70.3125%가 정확히 0이다. 각 H 안의 같은 score는 tie-aware 두 arm에서 정확히 같은 weight를 받는다. All-constant score 입력은 정확히 neutral ones를 반환한다. Mixed-score fold에서 0점 weight가 반드시1인 것은 아니다.

| Arm | Variance | Weight range | Zero-score weight range |
|---|---:|---|---|
| Original | 0.083333254 | [0.500488, 1.499512] | [0.500488, 1.206543] |
| Original + shrink | 0.020833313 | [0.750244, 1.249756] | [0.750244, 1.103271] |
| Tie only | 0.054362524 | [0.848145, 1.499512] | [0.848145, 0.853516] |
| Tie + shrink | 0.013590631 | [0.924072, 1.249756] | [0.924072, 0.926758] |

Zero-score range는 네 fold를 합친 범위다. Fold 안에서는 같지만 fold 간 raw 분포가 달라 공통 weight가 다를 수 있다. 모든 arm의 전체 mass는4,096, mean은1이다. Tie와 shrink가 variance를 줄였으므로 모든 효과를 tie 처리 하나의 독립 효과로 돌리지 않는다. Original-shrink arm을 함께 두어 2×2 경로를 분리했다.

Action-only는 action mean만, within-action은 action별 multiset을, whole-root permutation은 완전한 네-action vector multiset과 root 총 weight 분포를 정확히 보존했다. Whole-root control은 같은 원래 root에 배정된 총량을 보존하지 않는다.

## 4. Held-out test 전체 성능

각 모델은 독립 external calibration512 roots로 자기 q를 따로 계산한 뒤 같은 test2,048 roots에서 평가했다.

| Policy | Mean progress m | Unsafe / 2,048 | Joint margin coverage |
|---|---:|---:|---:|
| Legacy covariance | 21.574219 | 1 | 91.650% |
| Legacy HGB | 21.536133 | 2 | 92.041% |
| Local neutral | 21.615234 | 3 | 90.479% |
| Full neutral | 21.591797 | 3 | 91.992% |
| Original direct | 21.588867 | 2 | 91.064% |
| Original + shrink | 21.591797 | 3 | 91.162% |
| Tie only | 21.562500 | 1 | 91.943% |
| Tie + shrink | 21.580078 | 2 | 91.553% |
| New action-only | 21.559570 | 3 | 91.943% |
| New within-action | 21.577148 | 2 | 91.943% |
| New whole-root | 21.565430 | 2 | 92.188% |
| Old action-only | 21.559570 | 2 | 91.553% |
| Old within-action | 21.574219 | 2 | 91.406% |
| Old whole-root | 21.553711 | 3 | 91.650% |
| Global scale control | 21.591797 | 3 | 91.992% |

Guard는 Legacy covariance를 test 생성 전에 선택했다. Test에서 가장 높은 숫자를 보인 다른 policy로 재선택하지 않았다. Global-scale control은 full neutral과 lower 및 행동이 정확히 같다.

## 5. 사전 지정 paired comparisons12개

20,000 root-paired bootstrap의 family12 interval이다. 한 final fit에 조건부이며 training uncertainty를 포함하지 않는다. New/avoided unsafe는 같은 root의 정책 변경을 paired 비교한 것이다.

| Left minus right | Mean m | Family interval m | Changed roots | New / avoided unsafe |
|---|---:|---|---:|---|
| Tie only − Original direct | -0.026367 | [-0.073242, +0.011719] | 7 | 0 / 1 |
| Tie + shrink − Tie only | +0.017578 | [-0.032227, +0.070312] | 8 | 1 / 0 |
| Original + shrink − Original direct | +0.002930 | [-0.046875, +0.052734] | 9 | 1 / 0 |
| Tie + shrink − Original + shrink | -0.011719 | [-0.067383, +0.038086] | 10 | 0 / 1 |
| Tie + shrink − Full neutral | -0.011719 | [-0.055664, +0.020508] | 4 | 0 / 1 |
| Tie + shrink − Original direct | -0.008789 | [-0.061523, +0.041016] | 9 | 1 / 1 |
| Tie + shrink − New action-only | +0.020508 | [-0.032227, +0.076172] | 10 | 0 / 1 |
| Tie + shrink − New within-action | +0.002930 | [-0.043945, +0.046875] | 7 | 1 / 1 |
| Tie + shrink − New whole-root | +0.014648 | [-0.035156, +0.065436] | 9 | 1 / 1 |
| Original direct − Old action-only | +0.029297 | [+0.000000, +0.070312] | 5 | 0 / 0 |
| Original direct − Old within-action | +0.014648 | [-0.029297, +0.061523] | 7 | 1 / 1 |
| Original direct − Old whole-root | +0.035156 | [-0.011719, +0.093750] | 9 | 0 / 1 |

Tie + shrink는 neutral 대비 −0.011719m, original direct 대비 −0.008789m였다. New action-only 및 permutation controls보다 일부 점추정은 높지만 모두 practical threshold0.05m와 양의 family-adjusted lower를 동시에 충족하지 못했다. Original direct 대비 및 두 permutation control 대비에서는 new unsafe도 각각1개 생겼다.

Tie only는 original 대비 −0.026367m이고, tie에 shrink를 더하면 +0.017578m였다. Original에 shrink만 더하면 +0.002930m다. 각각의 interval은0을 포함하며, 이를 특정 처리의 확정적 우열로 바꾸어 설명하지 않는다.

## 6. q 증가가 모든 실패의 원인은 아니다

| Arm | Own q | Test pinball, descriptive |
|---|---:|---:|
| Full neutral | 0.547187 | 0.05078746 |
| Original direct | 0.500089 | 0.05117310 |
| Original + shrink | 0.490959 | 0.05029505 |
| Tie only | 0.538600 | 0.05069310 |
| Tie + shrink | 0.494571 | 0.05043523 |

이번 새 표본에서는 Tie + shrink의 q0.494571이 neutral q0.547187보다 낮고, pinball도0.05043523으로 neutral0.05078746보다 낮다. 그럼에도 최종 mean progress는 낮다. 따라서 v0.8에서 관측한 q 증가에 의한 상쇄를 모든 실패의 원인으로 일반화할 수 없다. 평균 prediction loss, q의 크기, 특정 root의 action threshold 변화는 다른 양이다.

결과 배열에는 center 변화, q-scale 변화, 최종 lower 변화를 action별로 분해해 보존했다. Old q를 새 head에 끼워 넣은 정책을 성과로 선택하거나 safety를 주장하지 않았다. Pinball과 분해는 사전 설명용 진단이며 추가 primary 검정이 아니다.

## 7. C/g matched transport는 긍정적이지만 범위가 제한된다

네 matched pilot은 각각 train1,024/cal512를 사용한다. g는 기존 HGB40으로 target256에서 학습한다. Common probe256과 한 anchor head를 공유한다.

| Replicate | Matched C→anchor rho | Top10 overlap | g anchor MSE | Action-mean MSE | Context-mean MSE | g action-conditional rho |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 0.818576 | 66.02% | 0.00321458 | 0.00350614 | 0.00350588 | +0.378696 |
| 1 | 0.810000 | 70.87% | 0.00410512 | 0.00413119 | 0.00416496 | +0.031829 |
| 2 | 0.741599 | 66.02% | 0.00328876 | 0.00354815 | 0.00354869 | +0.362011 |
| 3 | 0.834559 | 76.70% | 0.00340336 | 0.00372980 | 0.00373572 | +0.375695 |

평균 anchor MSE는 g 0.00350296, action mean 0.00372882, context mean 0.00373881다. Action mean 대비 기술통계상 6.06% 낮고 네 replicate 모두 두 baseline보다 낮았다. 평균 within-action rho도 네 replicate에서 양수다. 전체 rank, top-budget overlap, MSE, 조건부 rank의 사전 exploratory gate가 모두 PASS다.

같은 probe에 놓은 existing small pilots의 C→anchor rho는0.375342∼0.474341이었다. Matched pilots에서는0.741599∼0.834559다. 다만 학습 자료, pilot training size, calibration size가 함께 달라졌으므로 표본수 하나의 인과효과가 분리된 실험은 아니다.

Anchor q는 별도 training-only calibration에서 0.462183였다. 실제 external calibration의 full q는 0.547187다. Anchor는 같은 fitted full head지만 calibration realization이 다르다. 이 gate는 training-only target transport의 결과이며 실제 배포 calibration까지 고정한 일반화 보증이 아니다.

기존 small-pilot main OOF g의 평균 MSE는 0.00102185로 action mean 0.00103424보다 낮았지만, 개선 fold는 1/4뿐이어서 원래 signal gate는 FAIL이다. 평균 수치 개선만으로 기존 gate를 무시하지 않았다. g architecture 확대, 새 calibration-weight arm, main weights의 transport-probe 재튜닝은 실행하지 않았다.

이번 matched gate는 다음 독립 확인의 근거로 사용할 수 있다. Shared probe와 anchor에 조건부인 초기 결과이며 네 개의 독립 외부 test cohort, 실제 training-weight influence, physical deployment 성과로 표현하지 않는다.

## 8. Safety와 advance

14개 fixed policy 모두 absolute risk guard를 통과했다. Candidate는 guard unsafe1/2,048, family14 upper 0.380751%로1% 이하이다. Test unsafe는2/2,048이다.

Candidate와 neutral의 test new harm0, avoided harm1이지만 보수적 risk-difference upper는 +0.300899pp다. 상대적 population risk nonincrease는 NOT VERIFIED다. Guard PASS는 utility advance나 상대 위험 비열등성과 같은 주장이 아니다.

Candidate advance의 여섯 comparator 조건은 모두 FAIL이다. 최종 결정은 NO_ADVANCE_KEEP_BASELINE이다. Matched-transport PASS만으로 이 결정을 바꾸지 않는다.

## 9. 최종 QA

| 검수 항목 | 결과 |
|---|---|
| frozen_protocol_code_and_complete_v08_preservation | PASS |
| seed_and_role_isolation | PASS |
| candidate_calibration_and_selection_frozen_before_test | PASS |
| old_formula_exact_ties_neutral_shrink_and_control_multisets | PASS |
| finite_raw_targets_features_and_weights | PASS |
| four_way_H_exclusion | PASS |
| H_outcome_poisoning | PASS |
| observation_only_features | PASS |
| fixed_model_predictions_independent_recalibration_and_decisions | PASS |
| identical_full_head_learner_budget | PASS |
| global_scale_negative_control | PASS |
| family14_guard_and_family12_root_paired_comparisons | PASS |
| training_only_matched_transport_targets_predictions_controls_and_gates | PASS |
| research_advance_success | FAIL |
| training_uncertainty | NOT VERIFIED |
| population_relative_risk_nonincrease | NOT VERIFIED |
| real_world_effect | NOT VERIFIED |
| novelty | NOT VERIFIED |

새 source와 protocol, prior 전체 파일, root 역할 격리, label poisoning, raw 값의 finiteness, tie equality, neutral degenerate case, root-vector multiset, 각 head의 재보정, exact decisions, guard와 모든 paired interval, transport targets와 gates를 저장 자료에서 독립 replay했다. Replay에는 fit이나 source draw가 없다. Artifact correctness와 연구 effectiveness를 구분한다.

## 10. 이후의 제한된 결론

이번 변경은 zero-score 동점에 임의 차등 강도가 생기는 구조와 비교 control의 혼입을 줄였다. 현재 표본에서는 더 좋은 최종 policy를 만들었다는 증거가 없다. Tie + shrink를 baseline으로 채택하지 않는다.

다음 진행의 가장 구체적인 근거는 matched-scale C/g의 재현 가능한 training-only 신호다. 독립 anchor와 probe를 늘려 이를 확인하고, 최종 재보정 후 행동 효용으로 연결되는지 검증할 수 있다. 이번 결과를 본 뒤 같은 test로 새 weight나 λ를 선택해서는 안 된다.

Novelty, 실제 현장 효과, final training uncertainty, population relative-risk nonincrease는 계속 NOT VERIFIED다.

## 근거 파일

- results.json 및 results/results.json: 전체 숫자, gate, q, paired 비교와 설명용 분해.
- protocol.json, results/protocol_before_any_draw.json: 자료 전 동결한 설계와 source hashes.
- results/models.joblib, training_arrays.npz, calibration_arrays.npz, guard_arrays.npz, test_arrays.npz: 계산 replay 자료.
- results/transport_probe.npz, transport_anchor_cal.npz, transport_0_arrays.npz부터 transport_3_arrays.npz: matched transport 자료.
- results/inputs와 data_manifest.json: 모든 원시 source roots와 roles.
- QA.json, verification.log: 독립 replay 결과.
- run_attempt_01.log, CORRECTION_LEDGER.json: 최초 성공 실행과 교정 없음의 기록.
- METHOD_KO.md: 새 weight, controls, 통계 평가 및 해석 범위.
