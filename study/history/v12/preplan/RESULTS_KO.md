# PrePlan v0.12 개선 적용 및 독립 검증 결과

## 최종 판단

기존 v0.11의 원본과 판정을 보존하고, 80D 재매개변수화와 목표·temperature의 2×2 실험을 실제 구현하여 새 자료로 실행했다. 구현 및 독립 QA는 PASS다. 두 constrained arm은 평균 hard progress를 일부 회복했지만, 관측 new unsafe와 changed-support 조건을 통과하지 못했다. 최종 채택은 NO_ADVANCE_KEEP_BASELINE이며, 사전 규칙대로 새 confirmation을 생성하지 않았다.

`STOP_NO_HARD_POLICY_IMPROVEMENT`라는 저장 상태명은 채택 가능한 hard-policy 개선을 입증하지 못했다는 의미다. 수치상 progress 개선이 전혀 없다는 뜻으로 해석하지 않는다.

## 1. 실제 적용한 개선

| 대상 | 적용 | 검증 |
|---|---|---|
| Action-constant speed와 intercept 중복 | 84D에서80D로 표현하고 minimum-norm induced ridge 보존 | Prediction·objective·mapped gradient 동등성 PASS |
| Soft objective와 hard selector 불일치 | 각 정책의 hard progress·unsafe와 세 temperature의 soft 통계를 별도 저장 | 원시 배열 재계산 PASS |
| Scalar penalty와 risk constraint 혼합 | Utility와 constrained objective를 common SLSQP에서 비교 | 24개 최종 constrained component의 training risk ceiling PASS |
| Temperature 효과와 objective 효과 혼합 | 고정.25와 사전.5/.25/.1 schedule의2×2 | Candidate·budget·source 사전 동결 |
| 안전성 aggregate가 paired harm을 가릴 가능성 | Comparator별 new unsafe와 avoided unsafe 분리 | 동일 총 unsafe여도 새 사건을 검출 |
| 검증 범위 과장 | Independent root, external calibration, STOP, NOT VERIFIED 유지 | Seed·원본 hash·기록된 gate 독립 재계산 PASS |

알고리즘 채택 기준, correction cap0.5, 기존 hard selector, 기존 forecaster·geometry·source와 H/T1/T2/T3 역할은 유지했다. Action별 정규화 강도를 같게 하는 추가 변경은 적용하지 않았다.

## 2. 실험 범위와 실제 비용

새 독립 source roots는 7,680개다. 세 replica가 각각1,024 training roots,512 외부 calibration roots,1,024 evaluation roots를 사용했다. 기존84,674 source seeds와 중복이 없었다. 같은 root의 세 agent trajectories, 네 action, 네 fitted component는 독립 표본으로 늘리지 않았다.

실제 실행 시간은 355.91초였다. CPU1 조건의 공유 실행 환경이며 production 처리량은 아니다.

| 항목 | 연구 실행 | QA 실행 |
|---|---:|---:|
| HGB fits | 72 | 6 |
| Residual head fits | 72 | 6 |
| Optimizer 호출 | 120 | 6 |

Optimizer 호출에는 annealing의 같은 head에 대한 여러 stage가 포함된다. 따라서 호출 수를 독립적으로 학습된 model 수와 혼동하면 안 된다. Scaler fitting18회는 위 HGB/head fit 수와 별도다.

## 3. Hard policy 결과

아래 숫자는 각 replica의1,024개 새 evaluation roots에 대한 평균 progress다. 마지막 열은 같은 순서의 unsafe 사건 수다.

| 정책 | Replica0, m | Replica1, m | Replica2, m | Unsafe counts 0/1/2 |
|---|---:|---:|---:|---|
| full_unweighted | 21.750000 | 21.562500 | 21.744141 | 1 / 2 / 1 |
| pilot_ensemble | 21.761719 | 21.539062 | 21.720703 | 2 / 2 / 1 |
| residual_ordinary | 21.820312 | 21.591797 | 21.720703 | 2 / 3 / 1 |
| residual_utility_legacy | 21.697266 | 21.480469 | 21.556641 | 2 / 2 / 1 |
| residual_utility_fixed | 21.673828 | 21.480469 | 21.568359 | 2 / 2 / 1 |
| residual_utility_anneal | 21.814453 | 21.603516 | 21.679688 | 2 / 4 / 1 |
| residual_constrained_fixed | 21.826172 | 21.591797 | 21.732422 | 2 / 3 / 1 |
| residual_constrained_anneal | 21.878906 | 21.585938 | 21.726562 | 2 / 4 / 1 |

Constrained fixed의 평균 개선은 ordinary 대비0.005859m, legacy utility 대비0.138672m, full_unweighted 대비0.031250m다. Constrained anneal의 평균 개선은 ordinary 대비0.019531m, legacy utility 대비0.152344m, full_unweighted 대비0.044922m다. 이는 세 replica 평균의 기술 통계이며, 독립 confirmation이나 training-uncertainty를 포함한 신뢰구간이 아니다.

Utility에 비해 progress가 회복된 부분의 대부분은 ordinary 기준으로 보면 작다. 따라서 새로운 objective가 강한 독립 성능을 입증했다고 해석할 수 없다.

## 4. 왜 채택하지 않았는가

| 후보 | Full 대비 new unsafe, replica0/1/2 | Ordinary 대비 new unsafe | Changed-support safe headroom, m |
|---|---|---|---|
| constrained_fixed | 1 / 1 / 0 | 0 / 1 / 0 | 0.093750 / 0.029297 / 0.035156 |
| constrained_anneal | 1 / 2 / 0 | 0 / 1 / 0 | 0.123047 / 0.011719 / 0.046875 |

두 후보 모두 zero-new-unsafe 조건을 통과하지 못했고, replica1과2에서 changed-support truth-safe headroom0.05m 조건도 통과하지 못했다. 평균 progress와2/3 positive 조건은 통과했다. 실패 원인을 단순히 progress 부호 실패로 요약하면 잘못이다.

Replica1에서 constrained_fixed와 ordinary는 총 unsafe가 각각3개로 같지만, paired 비교에서는 new unsafe1개와 avoided unsafe1개가 있었다. 총 사건 수의 일치가 같은 root에서의 위험 비증가를 의미하지 않는다는 실제 사례다.

원래 hard policy의 stringent no-new-harm 조건과 학습의 soft-risk 제약은 다른 사건이다. 이번 결과에서는 training soft-risk constraint를 충족해도 독립 calibration 뒤 ensemble의 hard policy에는 그 제약이 전달되지 않았다.

## 5. 재매개변수화와 optimizer 검증

Artificial preflight의 prediction mapping 최대 오차는 1.39e-17, ridge norm 오차는 0였다. Objective 차이는0, mapped gradient 최대 차이는7.11e-15, finite-difference 최대 차이는3.36e-9였다. 모든 검사는 source draw와 실제 model fit 전에 끝났다.

Action별 induced intercept ridge coefficient는0.00301724,0.00972222,0.00795455,0.00416667이다. 원래 중복 계수의 minimum-norm penalty를 보존했다. 알려진 네 중복 방향을 제거했으며 남은 design의 full-rank 또는 coefficient identifiability를 주장하지 않는다.

| Arm | Heads | Optimizer stages | Success stages | Iterations | Function evaluations |
|---|---:|---:|---:|---:|---:|
| ordinary | 12 | 12 | 12 | 469 | 524 |
| utility_legacy | 12 | 12 | 12 | 493 | 1708 |
| utility_fixed | 12 | 12 | 12 | 846 | 1626 |
| utility_anneal | 12 | 36 | 10 | 1507 | 3334 |
| constrained_fixed | 12 | 12 | 12 | 606 | 1303 |
| constrained_anneal | 12 | 36 | 29 | 1248 | 3036 |

같은150-iteration 상한은 같은 실제 compute budget을 의미하지 않는다. Utility anneal은36 stages 중10개, constrained anneal은36개 중29개만 optimizer success로 종료했다. 사전 규칙에 따라 finite·feasible·objective-improved iterate를 유지했으며 종료 flag를 숨기지 않았다. Constrained anneal에서는 temperature 전환 후 risk ceiling을 위반한6개 stage에서 사전 규칙대로 feasible zero origin으로 돌아갔다. 결과를 보고 iteration budget을 늘리거나 다시 실행하지 않았다.

Constrained fixed는12개 stages 모두 success로 종료했고, independent audit에서도24개 constrained 최종 component 전체가 해당 training soft-risk ceiling을 충족했다. 그러므로 현재 채택 실패를 단순히 solver가 끝나지 않았기 때문이라고 설명할 수 없다. Exact order-statistic q의 non-smoothness가 남아 있으므로 global optimum과 KKT optimality는 NOT VERIFIED다.

## 6. Cap과 남은 기회

| Replica | Cap 필요조건 안의 opportunity roots | 낙관적 safe headroom, m/root |
|---|---:|---:|
| 0 | 32 | 0.392578 |
| 1 | 29 | 0.339844 |
| 2 | 25 | 0.281250 |

이 값은 correction cap과 own-q의 Lipschitz envelope로 계산한 필요조건이다. 하나의 실제 feature 함수가 모든 correction을 구현할 수 있는지, 더 빠른 unsafe action을 막을 수 있는지는 포함하지 않은 낙관적 상한이다. 달성 가능한 policy 성능 또는 신규 성과로 쓰지 않는다.

## 7. 보존한 항목과 변경 기록

원본 frozen/과 project_methods_v11/preplan의 모든 검사 대상 파일 hash가 유지됐다. 첫 core source는 initial_source/에 보존했다. 실제 실행 중 과학적 protocol 변경, candidate 추가, threshold/penalty/temperature 선택, fit 재시도는 없었다. 별도 reporting script와 독립 audit script를 추가했지만 training/inference/selection code는 동결 상태 그대로다.

PHT·ABC 결과 또는 다른 원래 연구 성과는 수정하지 않았다. 이번 연구 결과를 실제 운영 성과나 새로운 검증 수치로 자동 승격하지 않았다.

## 8. 최종 QA

| 항목 | 결과 |
|---|---|
| Preflight parameter/objective/gradient 계약 | PASS |
| Whole-H poison refit과 inference future/label poison | PASS |
| Fresh seeds와 historical seeds 분리 | PASS |
| Frozen source·code·protocol 보존 | PASS |
| 저장된 hard action·progress·unsafe·paired 비교 재계산 | PASS |
| Retained constrained head의 training risk ceiling | PASS |
| Original adoption gate | FAIL |
| Confirmation | NOT RUN, development gate 실패 |
| Global/KKT optimum | NOT VERIFIED |
| Real-world transfer·deployment effect·algorithm novelty | NOT VERIFIED |

## 9. 다음 연구에서 분리할 문제

다음 개선은 이번 실험의 성공을 선언하는 방식으로 적용하면 안 된다. 현재 확인된 문제는 component의 own-q 아래 성립한 soft constraint가 arithmetic ensemble, 외부 recalibration, hard selector를 거치면서 유지되지 않는 것이다. 새로운 프로토콜에서는 최종 배포 단위인 calibrated ensemble과 그 comparator를 같은 단계에서 다루는 training-only decision objective가 필요하다. 그 연구에서는 외부 calibration을 학습에 재사용하지 않도록 별도 internal ensemble calibration·held development 역할을 마련해야 한다.

특히 ordinary보다 평균 progress가 거의 같으면서 새 unsafe만 발생한 root와, full baseline과 pilot ensemble의 차이에서 이미 발생한 harm을 구분해야 한다. 이번 root별 risk-origin 진단은 TRAINING_AND_POLICY_QA.json에 남겼다. 그 진단은 다음 가설의 근거이고, 이번 evaluation에 맞춰 fallback threshold를 선택하는 용도로 사용하지 않았다.

## 10. 근거 파일과 문헌

- protocol.json, results/protocol_before_any_draw.json: 사전 계약과 freeze.
- method.py, run.py: 실제 구현과 실행 순서.
- results/dev_0, dev_1, dev_2: 모델, calibration/evaluation 배열, training audit.
- FINAL_QA.json, TRAINING_AND_POLICY_QA.json: 재계산과 독립 검증.
- [End-to-End Conformal Calibration for Optimization Under Uncertainty](https://arxiv.org/abs/2409.20534): Downstream optimization에 맞춘 conformal uncertainty 학습의 선행 연구. 이번 실험은 해당 논문의 이론 보장을 새로 증명한 것이 아니다.
- [Conditional Validity of Inductive Conformal Predictors](https://proceedings.mlr.press/v25/vovk12): Marginal coverage와 conditional validity를 구분한다. Joint margin coverage와 selected-action unsafe는 다른 estimand다.
- [SciPy SLSQP](https://docs.scipy.org/doc/scipy/reference/optimize.minimize-slsqp.html): ftol과 success의 API 의미를 참고했다. 실제 실행 version은1.17.0이며 runtime receipt에 보존했다.
