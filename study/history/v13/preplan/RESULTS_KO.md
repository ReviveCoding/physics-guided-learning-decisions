# PrePlan v0.13: 최종 ensemble head와 boundary 학습의 결과

## 판단

새 구조와 loss를 실제 구현하고 15,360개 fresh synthetic roots로 실행했다. 최종 결정은 NO_ADVANCE_KEEP_BASELINE이다. 구현·원본 보존·결과 재계산 QA는 PASS다. 연구 채택 여부와 구현 정확성은 별개의 판단이다.

Confirmation 상태는 NOT_RUN_DEVELOPMENT_GATE_FAILED다. Development gate 실패를 새 독립 confirmation에서 실패한 것처럼 표현하지 않는다.

## 1. 실제 변경과 보존

| 항목 | 적용 내용 |
|---|---|
| 최종 ensemble 단위의 head | 네 frozen pilot center를 평균한 뒤 80-parameter action residual을 적용 |
| Matched ordinary 비교군 | 같은 최종 center, feature, fresh rows, cap, ridge로 pinball ordinary head 학습 |
| Boundary objective | 안전한 더 빠른 거절 action의 progress-weighted hinge, unsafe-action hinge, baseline margin anchor |
| 학습 내부 calibration | Exact own-q와 hard selector를 training-only 내부 역할에서 평가 |
| Hard checkpoint 선택 | Training 내부에서만 comparator별 new unsafe와 progress로 feasible iterate 선택 |
| Component placement 비교군 | 같은 fresh rows로 네 ordinary component head를 refit한 뒤 평균, 총320 parameters |
| 보존 | 기존 v12 ensemble, source, forecaster, geometry, action, scale, cap0.5, 모든 이전 결과 |

Final ordinary와 final boundary는 모두80 parameters라서 새로운 loss의 비교는 같은 표현과 fresh training data에서 이루어진다. Matched component ordinary는320 parameters이고 frozen v12 recipe는 학습자료도 다르다. 따라서 모든 차이를 순수한 placement 효과로 단정하지 않는다.

## 2. 데이터와 실제 실행

세 replica에서 각각 head-training2,048 roots, 외부 calibration1,024 roots, evaluation2,048 roots를 사용했다. Training은 fit1,024, inner calibration512, inner decision512로 나눴다. Feature scaler는 fit에만 맞췄다. 모델을 동결한 뒤 외부 calibration을 생성하고, q를 동결한 뒤 evaluation을 생성했다.

Blocked historical source seeds 92,354개와 신규 seed 중복은0이다. Action, optimizer iterate, component와 같은 root의 agent trajectory를 독립 표본으로 늘리지 않았다.

새 optimizer 호출은 18회이며 backbone·forecaster·geometry fit은0회다. 실행 시간은 90.71초였다. 모든 수치는 공유 CPU 환경의 이번 실행 기록이고 production throughput은 아니다.

## 3. 실제 hard-policy 성능

Progress 단위는 m/root다. 각 열은 독립 evaluation roots2,048개를 사용한다. 3-replica 평균은 기술 통계이며 training uncertainty를 포괄한 신뢰구간은 아니다.

| Policy | Replica0 | Replica1 | Replica2 | 3-replica mean | Unsafe counts0/1/2 |
|---|---:|---:|---:|---:|---|
| full_unweighted | 21.641602 | 21.659180 | 21.515625 | 21.605469 | 2 / 1 / 4 |
| pilot_ensemble | 21.606445 | 21.647461 | 21.533203 | 21.595703 | 1 / 1 / 5 |
| residual_ordinary | 21.650391 | 21.653320 | 21.544922 | 21.616211 | 2 / 1 / 4 |
| residual_utility_legacy | 21.562500 | 21.577148 | 21.448242 | 21.529297 | 1 / 1 / 4 |
| residual_utility_fixed | 21.530273 | 21.583008 | 21.445312 | 21.519531 | 2 / 1 / 4 |
| residual_constrained_fixed | 21.673828 | 21.670898 | 21.568359 | 21.637695 | 3 / 1 / 5 |
| residual_constrained_anneal | 21.703125 | 21.682617 | 21.577148 | 21.654297 | 3 / 2 / 5 |
| matched_component_ordinary | 21.615234 | 21.659180 | 21.568359 | 21.614258 | 1 / 1 / 4 |
| final_ordinary | 21.621094 | 21.662109 | 21.574219 | 21.619141 | 1 / 1 / 4 |
| final_boundary | 21.635742 | 21.647461 | 21.600586 | 21.627930 | 1 / 1 / 4 |

## 4. 새 boundary head의 paired 비교

| Comparator | Gain0, m | Gain1, m | Gain2, m | Mean gain, m | New unsafe0/1/2 | Avoided unsafe0/1/2 |
|---|---:|---:|---:|---:|---|---|
| full_unweighted | -0.005859 | -0.011719 | 0.084961 | 0.022461 | 0 / 0 / 0 | 1 / 0 / 0 |
| residual_ordinary | -0.014648 | -0.005859 | 0.055664 | 0.011719 | 0 / 0 / 0 | 1 / 0 / 0 |
| residual_utility_legacy | 0.073242 | 0.070312 | 0.152344 | 0.098633 | 0 / 0 / 1 | 0 / 0 / 1 |
| residual_utility_fixed | 0.105469 | 0.064453 | 0.155273 | 0.108398 | 0 / 0 / 1 | 1 / 0 / 1 |
| matched_component_ordinary | 0.020508 | -0.011719 | 0.032227 | 0.013672 | 0 / 0 / 0 | 0 / 0 / 0 |
| final_ordinary | 0.014648 | -0.014648 | 0.026367 | 0.008789 | 0 / 0 / 0 | 0 / 0 / 0 |

총 unsafe count가 같아도 paired root에서 new unsafe와 avoided unsafe가 동시에 존재할 수 있으므로 두 수를 별도로 검사했다.

## 5. 사전 gate와 채택 여부

| Gate | Result |
|---|---|
| full_unweighted_mean_positive | PASS |
| full_unweighted_positive_2_of_3 | FAIL |
| full_unweighted_no_new_unsafe | PASS |
| residual_ordinary_mean_positive | PASS |
| residual_ordinary_positive_2_of_3 | FAIL |
| residual_ordinary_no_new_unsafe | PASS |
| residual_utility_legacy_mean_positive | PASS |
| residual_utility_legacy_positive_2_of_3 | PASS |
| residual_utility_legacy_no_new_unsafe | FAIL |
| residual_utility_fixed_mean_positive | PASS |
| residual_utility_fixed_positive_2_of_3 | PASS |
| residual_utility_fixed_no_new_unsafe | FAIL |
| matched_component_ordinary_mean_positive | PASS |
| matched_component_ordinary_positive_2_of_3 | PASS |
| matched_component_ordinary_no_new_unsafe | PASS |
| final_ordinary_mean_positive | PASS |
| final_ordinary_positive_2_of_3 | PASS |
| final_ordinary_no_new_unsafe | PASS |
| changed_support_headroom_ge005_each | FAIL |
| all_observable_poison_checks | PASS |

Changed-support truth-safe headroom(m/root): 0.073242, 0.020508, 0.120117. 각 replica 요구치는0.05m다. 이는 해당 changed support에서의 낙관적 기회 상한이며 실제 달성 가능한 성능으로 보고하지 않는다.

Cap 필요조건의 전체 낙관적 headroom은 0.436523, 0.325195, 0.354492m/root다. 하나의 관측 feature 함수가 이를 달성할 수 있는지, 모든 unsafe action을 배제할 수 있는지는 검증되지 않았다.

실패한 gate를 삭제하거나 cap, loss weight, iteration, seed, sample size를 결과에 맞춰 다시 선택하지 않았다. 기존 positive result도 삭제하거나 새 실패의 근거로 소급 무효화하지 않았다.

## 6. Optimizer와 checkpoint

| Replica | Ordinary success | Boundary success | Boundary iterations | Selected checkpoint | Endpoint selected | Inner status |
|---|---|---|---:|---:|---|---|
| 0 | True | True | 98 | 19 | False | INNER_ELIGIBLE_HARD_CHECKPOINT |
| 1 | True | True | 76 | 0 | False | INNER_ELIGIBLE_HARD_CHECKPOINT |
| 2 | True | True | 65 | 9 | False | INNER_ELIGIBLE_HARD_CHECKPOINT |

Checkpoint0은 zero head다. 이를 선택했으면 해당 replica에서 boundary 학습으로 얻은 비영점 head가 채택된 것으로 표현하지 않는다. 최종 optimizer endpoint와 training 내부 hard-policy 기준으로 선택한 iterate가 다르면 둘을 분리해 기록했다.

Training soft-risk ceiling은 학습 제약이다. 외부 q와 hard selector를 거친 실제 unsafe 성능을 보증하지 않는다. Exact quantile은 nonsmooth이므로 success flag가 global/KKT optimum을 뜻하지 않는다.

| Replica | Faster-safe opportunity roots in inner decision | Unsafe action cells | Final boundary cap maximum |
|---|---:|---:|---:|
| 0 | 17 | 84 | 0.483367 |
| 1 | 11 | 96 | 0.000000 |
| 2 | 12 | 80 | 0.488238 |

## 7. 독립 QA

총 162개 paired comparison을 저장 배열에서 재계산했다. 저장 model에서 192개 evaluation roots를 replay했고 center 최대 오차는 0였다.

| Check | Result |
|---|---|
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
| replay_and_arithmetic | PASS |
| cap_and_training_risk | PASS |
| outer_calibration_isolated | PASS |

Preflight는 실제 source draw와 fit 전에 objective와 constraint의 finite-difference gradient, zero-head identity, own-q translation, action contract를 확인했다. 최초 데이터 준비 단계에서 future와 scene label을 바꾸어도 관측 feature가 같았고, 각 replica의 evaluation에서 truth를 바꾸어도 inference output이 같았다. 단순히 코드를 읽은 결과를 실행 검증으로 표시하지 않았다.

## 8. 보존 및 변경 기록

동결한 dependency 580개와 네 core source hash가 유지됐다. 최초 source는 initial_source/에 있다. 결과를 확인한 뒤의 protocol 변경, 조건 완화, 학습 재실행은0건이다. 보고서와 설명 파일은 결과를 정리하기 위한 파일이며 학습에 사용하지 않았다.

기존 정량 성과, PHT·ABC 연구 성과와 기존 real-data 결과를 변경하지 않았다. 이번 synthetic 결과를 새로운 실제 운영 성과로 추가하지 않았다.

## 9. 해석 범위

실제 개선 여부는 위 comparator별 root 결과와 원래 gate로만 판단한다. Foundation model 규모, 실데이터 전이, 생산 운영의 성능, exact conditional coverage, population risk nonincrease와 알고리즘 참신성은 NOT VERIFIED다. 부가 action-wise gate나 새로운 root enrichment는 이번 gate에 의해 정당화되지 않으면 추가하지 않는다.

## 10. 근거

- protocol.json 및 results/protocol_before_any_draw.json: 사전 고정한 설계·seed namespace·source hash.
- method.py 및 run.py: 실행 구현과 모델·외부 calibration·evaluation의 생성 순서.
- results/dev_0..2: 모델, optimizer iterate, root-level calibration/evaluation 배열, paired 결과.
- PREFLIGHT_QA.json 및 FINAL_QA.json: 수학적 계약과 별도 재검증.
- [End-to-End Conformal Calibration for Optimization Under Uncertainty](https://arxiv.org/abs/2409.20534): downstream calibration 학습의 선행 연구. 본 실험의 성공 또는 보장 근거로 대체하지 않는다.
- [Decision-Focused Learning: Through the Lens of Learning to Rank](https://proceedings.mlr.press/v162/mandi22a.html): 결정 품질을 학습목표와 연결하는 관련 문헌. 본 구현의 독창성 증거로 주장하지 않는다.
