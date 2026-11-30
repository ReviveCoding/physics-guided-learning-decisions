# TwinResolve v0.3 결과와 사용 범위

## 결론

추가 관측을 학습해 선택하는 정책은 과거에 노출된 B future-mean replay에서 fixed discrepancy와 uniform query보다 낮은 unmet demand를 보였다. 그러나 새로 제안한 adaptation/reallocation 분해가 더 단순한 learned local-query 또는 total-effect query 모델보다 유용한지는 입증되지 않았다. 전력 비용도 증가했다. 기존 연구 기준선을 성능 개선본으로 교체하지 않는다.

## 새로 구현한 부분

모든 view/action에 base-view joint16이라는 같은 원점을 적용했다. Whole-panel cross fitting으로 학습한 teacher의 실제 paired outcome을 사용해 query 효과를 두 부분으로 나눴다. 하나는 action을 유지한 채 추가 관측으로 보정이 달라지는 효과이고, 다른 하나는 전체 panel의 예산 재배분 효과다. Exact knapsack의 leave-one-case 기회비용을 관측 전 입력에 추가했다. 관측은 한 번에 하나씩, 최대 네 개만 구매한다.

원본과 v0.2 코드는 변경하지 않았다. 수식, 정확한 등식의 조건, 가까운 선행연구, 반례와 한계는 `METHOD_KO.md`에 있다.

## 실제 결과

B array는 동일한 64개 OOD support panel마다 과거에 만든 32개 future fleet의 평균이다. 아래는 세 fitted seed를 먼저 평균한 결과다. 독립 panel 수를 64×32×3으로 늘려 계산하지 않았다.

| 정책 | Unmet demand, kWh/session | Electricity cost, USD/session | 평균 query 수/panel |
|---|---:|---:|---:|
| Fixed-query joint16 | 8.915590140 | 1.668069417 | 4.0000 |
| Common action model, no query | 8.918319008 | 1.672557610 | 0.0000 |
| Common action model, fixed discrepancy | 8.919607548 | 1.674053766 | 4.0000 |
| Uniform query | 8.912568521 | 1.672989974 | 4.0000 |
| Learned local query | 8.900185928 | 1.674836534 | 3.5156 |
| Budget total-effect query | 8.899462255 | 1.674742375 | 3.1094 |
| Budget decomposed query | 8.898871840 | 1.675424226 | 3.4219 |
| Adaptation-only query | 8.902040149 | 1.675082398 | 2.9427 |

| Decomposed candidate와 비교군 | Unmet 차이, kWh/session | 기술적 95% paired panel bootstrap 구간 |
|---|---:|---|
| Candidate minus joint16 | -0.0167183 | [-0.0272413, -0.0064009] |
| Candidate minus fixed discrepancy | -0.0207357 | [-0.0286969, -0.0126453] |
| Candidate minus uniform query | -0.0136967 | [-0.0201186, -0.0075215] |
| Candidate minus local query | -0.0013141 | [-0.0055505, +0.0032419] |
| Candidate minus total-effect query | -0.0005904 | [-0.0052078, +0.0038792] |
| Candidate minus adaptation-only | -0.0031683 | [-0.0071736, +0.0007089] |

Primary comparator tables were planned; the extra ablation intervals were computed after the run from saved predictions and are explicitly post-hoc descriptive. No model, feature, threshold, or policy was refitted from these results. Bootstrap intervals do not remove historical cohort exposure or multiple-comparison concerns.

Candidate minus joint16 electricity cost는 +USD0.0073548/session, 구간 [+0.0046072, +0.0101080]다. 낮은 unmet demand만 보고 경제적 우위를 주장할 수 없다. 모든 family/seed에서 development selection은 λ=0을 선택했다. Cost guard USD0.02/session은 충족했지만 그 guard가 사용자나 실제 고객의 경제적 허용 범위라고 확인된 것은 아니다.

Original single-future OOD에서 candidate minus joint16은 -0.0384691 kWh/session, 구간 [-0.0699008, -0.0045092]다. ID에서는 -0.0137669, 구간 [-0.0526159, +0.0290025]로 불확실하다. B에서 관측된 효과를 모든 분포로 일반화하지 않는다.

## Headroom과 불확실성 진단

같은 fixed views에서 실제 outcome을 미리 아는 oracle의 unmet demand는 8.856498254로 joint16 대비 0.059091886 kWh/session의 개선 여지가 있다. Query까지 실제 outcome을 보고 고르는 oracle은 8.802622307로, 추가로 0.053875947이 낮다. 두 oracle은 B/Q 예산만 적용하고 USD0.02 electricity-cost guard는 적용하지 않은 완화된 상한이다. 이 oracle은 미래를 사용하므로 deployable baseline이 아니며, 그 개선이 비용 제약 안에서 가능하거나 history에서 학습 가능하다는 증거도 아니다.

Archived A/B 32-fleet means 사이 action-contrast RMSE는 0.126876958 kWh/session이고 각 view에서 best action 일치율은 58.8542%다. 이는 action ranking의 불안정성을 보여주는 진단이다. 학습 label 한 개의 noise variance나 32개의 독립 support 평가 결과라고 해석할 수 없다.

## 독립 검토와 QA

9개 property/interface 검사가 통과했다. 작은 문제의 exhaustive enumeration과 DP 일치, 기회비용 분해 등식, query-effect telescoping, query budget 및 중복 구매 금지, outcome-aware oracle이 reference를 포함하는지 검사했다.

저장된 action/query models를 표준 sklearn estimator dictionary로 추가 export했다. 별도 process에서 모든 seed의 selected action/value prediction 표본과 대표 panel policy를 재생했으며 오차는 0이다. 원래 serialized model 파일도 보존했다. 2,304개의 panel plan에 query/action budget을 검사했고, 저장한 3,840개의 panel metric row를 outcome lattice에서 다시 계산한 최대 오차는 0이었다.

별도 코드 검토는 관측 경계, teacher fold 분리, 부호와 등식에서 blocking issue를 찾지 않았다. 남은 한계는 random-mask training state와 learned policy state의 차이, tree 수를 맞춰도 동일한 function class가 되지 않는 점, 추상 resource cost다. 이 검토는 학술 peer review나 독립 실환경 실험을 뜻하지 않는다.

## 다음 단계

새 분해 모듈의 우위를 확인하려면 learned local-query와 total-effect 모델을 주요 baseline으로 유지해야 한다. 이번에 드러난 수치 차이만으로 decomposition을 기본값으로 승격하지 않는다. 원래 calibration source를 복구하고 새 support/future roots, 측정한 query/compute 비용, training-only policy-state collection으로 다음 protocol을 고정한 뒤 평가해야 한다. 현재 결과를 새로운 검증 성과로 채택하지 않았다.

## 재현

프로젝트 폴더에서 `python3 -m unittest discover -s . -p 'test_*.py' -v`를 실행한다. `python3 export_and_audit.py`는 저장된 모델과 결과를 검증하고 portable export를 만든다. `python3 budget_query.py --out reproduced_run`은 별도 경로에 동일 historical replay를 재현한다. 동일 seed 재현은 새 독립 실험이 아니다.

`results/protocol_frozen.json`, `selection_frozen.json`, `plans_and_metrics.npz`, `query_access_log.json`, `posthoc_ablation_comparisons.json`, `independent_audit.json`에 선택, 관측 횟수, 수치 및 감사 근거가 있다. 이 작은 CPU run은 약 444초였으며 실제 시스템 inference latency를 측정한 값이 아니다.
