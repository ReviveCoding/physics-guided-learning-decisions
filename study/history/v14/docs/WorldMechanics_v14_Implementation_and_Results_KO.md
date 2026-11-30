# 네 연구 확장 v0.14: 개선 구현, 새 실험과 채택 판단

작성일: 2026-11-27

## 1. 완료한 작업과 최종 결정

앞서 정한 네 프로젝트의 이름과 기존 연구 계보를 유지하면서, v0.13에서 확인한 병목을 대상으로 새 방법을 구현하고 새로운 synthetic source에서 비교 실험을 수행했다. 이번 변경은 표현이나 프로젝트 이름만 바꾸는 작업이 아니다. 새로운 conditional head, action-cost regressor, repair selector, decision-boundary objective와 prequery routing feature를 실제로 구현·학습·검증했다.

네 프로젝트 모두 기존 최종 정책을 유지한다. 일부 지표에서는 개선을 확인했지만 기존 성능·보호·일반화 조건을 함께 충족한 새 primary는 없었다. 개선한 구현과 실험 설계, 긍정적인 관측, 실패한 조건을 모두 보존했다. 채택 실패를 감추거나 확인 결과에 맞춰 기준을 완화하지 않았다.

| 프로젝트 | 실제로 적용한 변경 | 확인한 이득 | 남은 실패 | 결정 |
|---|---|---|---|---|
| Physical-Causal-Intervention, Representation | Root 최대 null 손상과 초과량 보호 제약, 같은 root의 네 command 교차 평가 | Null 손상이 크게 감소 | 효과 복원 오차 증가, output 대조군 우위 미충족 | 기존 정책 유지 |
| Physical-Causal-Intervention, Output | Local action별 response/MSE/tail 비용 회귀와 hard 선택 | Frozen v13 binary 대비 response 오차 감소 | 원래 tail 조건 실패, 더 강한 v12 대비 우위 미입증 | 기존 정책 유지 |
| MAPSCALE-RepairSelect | 중복 raw code 제거, raw-relative target, 기준 후보별 선택 분리 | 일부 OOD에서 v13 대비 회복 | Raw보다 큰 OOD 손실, 원래 좋은 조건 손실, ID8 강한 대조군 미달 | Original repair 유지 |
| PrePlan-Boundary | 학습 절차를 맞춘 세 대조군, 희소 opportunity 정규화 | 효과와 절차의 혼동 감소, 한 replica의 진전·위험 개선 | 다른 replica에서 성능·새 unsafe 악화 | 기존 정책 유지 |
| TwinResolve-ValueRoute | 관측 가능한 배분 geometry, root bagging과 OOF guard | 단일 geometry head의 평균 비용 개선 신호 | Primary의 on_cost 대비 우위 미입증, guard 기여 없음 | 기존 정책 유지 |

원래 이력서와 실제 데이터 성과는 수정하지 않았다. 새 결과를 PHT LSTM RUL, Probabilistic/ABC Bounding-Box, 실제 Waymo 또는 ACN 연구의 새로운 실측 성과로 옮겨 적지 않았다.

## 2. 실험 규모와 보존 범위

| 프로젝트/분기 | 새 source roots | 새 학습/최적화 호출 | 고정한 원래 모델 |
|---|---:|---:|---|
| Physical Representation | 1,920 | Conditional heads4 | 물리 predictor, encoder, adapter와 방향 기저 |
| Physical Output | 14,080 | Action-cost regressors9 | 원래 predictor와 v13 reference |
| MAPSCALE | 500 | HGB3 | 원래 repair, 확률지도, v11·v12·v13 control |
| PrePlan | 33,792 | Head optimizer24 | Forecaster, backbone, geometry와 기존 ensemble |
| TwinResolve | 1,664 | Ridge50 | 원래 action/query/teacher 모델 |

새 source root 수의 장부상 합계는 51,956이고 학습·최적화 호출의 합계는 90이다. 서로 다른 시뮬레이터와 역할을 합친 표본으로 통계 추론하지 않는다. 특히 MAPSCALE의 후보 행, Physical의 command/cell/world, PrePlan의 action/component, Twin의 context/future/checkpoint는 독립 N에 더하지 않았다.

각 모듈은 새 데이터를 보기 전에 source namespace, 학습 예산, primary, 역할별 표본 수와 채택 기준을 동결했다. 기존 v08–v13 파일 6,651개, 2,645,582,741 bytes에 대해 최종 SHA256 비교를 수행했다. 변경·누락·추가가 없는지는 `verification/BASELINE_FINAL_QA.json`과 전체 QA에 기록했다.

Physical과 MAPSCALE은 앞 단계 실패 후에도 예정된 확인 데이터를 한 번 분석하는 진단 절차를 사전에 정했다. 해당 결과로 후보를 다시 선택하지 않았다. PrePlan은 개발 단계 실패 후 confirmation을 중단했다. Twin은 개발 실패 후 사전 명시한 calibration 진단까지 수행하고 ID/OOD confirmation을 중단했다.

## 3. Physical-Causal-Intervention

### 3.1 Representation: 부수 손상은 줄었지만 효과의 대가가 컸다

기존 rank-2 conditional rotation의 16개 관측 feature, 34개 parameter와 기본 목적함수를 유지했다. 보호 후보에 root별 null 손상의 smooth maximum과 0.1 A 초과량에 대한 학습 평균 제약을 추가했다. 같은 보호 제약을 적용한 output head도 새로 학습해 비교했다. 네 head는 단일 SLSQP 실행에서 모두 수렴했다.

보호 제약은 학습 평균 조건이다. 모든 새로운 case에서 null 손상이 0.1 A 이하라는 보장이 아니다. 실제로 확인 데이터에서도 초과 사례가 남았다.

같은 768 confirmation roots에 8/16/24/32 A command를 적용한 결과는 다음과 같다.

| 방법 | Effect MAE A | Root 최대 null 평균 A | Root 최대 null >0.1 A |
|---|---:|---:|---:|
| Frozen v13 rotation | 1.613258 | 0.227770 | 317/768 |
| New standard rotation | 1.589070 | 0.202862 | 284/768 |
| New protected rotation | 1.867534 | 0.032864 | 67/768 |
| New standard output | 1.636471 | 0.179798 | 278/768 |
| New protected output | 1.855154 | 0.030639 | 56/768 |

Protected rotation은 frozen v13보다 root 최대 null 평균을 0.194906 A 줄였다. 사후 paired-root 95% 구간은 [−0.218918, −0.171985] A다. 동시에 effect MAE는 0.254275 A 증가했으며 구간은 [+0.236878, +0.272146] A다. 같은 절차의 new standard와 비교해도 effect 손실은 +0.278464 A다. 손상 억제와 효과 복원을 함께 개선한 결과라고 해석할 수 없다.

New standard rotation은 frozen v13보다 effect MAE가 0.024188 A 낮았다. 그러나 원래 16/24 confirmation null upper가 0.109380 A로 기존 0.1 A 기준을 넘었다. Protected rotation의 해당 upper는 0.007622 A로 통과했지만 output 대조군보다 0.02 A 이상 우수해야 하는 조건을 통과하지 못했다. 모든 조건을 함께 만족하는 새 후보는 없었다.

이번 설계의 추가 가치는 command 효과를 root 표본 차이와 분리한 점이다. 같은 roots에서 standard rotation minus standard output은 8 A +0.006757, 16 A +0.067455, 24 A −0.348055, 32 A +0.084239 A였다. 큰 이득이 24 A에 집중됐다. 따라서 일부 command에서의 이득을 전체 물리적 개입의 우월성으로 일반화하지 않는다. 16/24는 이번 head fitting에서 제외됐지만 과거 adapter가 본 command이므로 완전히 새로운 command 일반화라고 부르지 않는다.

직접 근거: `physical_causal/SUMMARY.json`, `native/confirmation_predictions.npz`, `native/results.json`, `POSTHOC_DIAGNOSTICS.json`. 추가 CI는 사후 진단이며 기존 gate를 대체하지 않는다.

### 3.2 Output: 선택 비용을 더 잘 학습했지만 absolute tail 조건은 남았다

Raw/half/full의 기존 capped action 메뉴를 유지했다. 한 history의 action 비용을 만들 때 상대 history는 frozen v13 reference action에 고정했다. 학습에는 paired truth를 사용하지만 실제 추론에는 해당 history의 기존 local feature16개만 입력한다. Response, MSE, tail에 대해 작은 HGB 모델9개를 학습하고 예측 비용으로 deterministic action을 선택했다. 직접적인 policy-gradient 또는 pairwise ranking 알고리즘이라고 표현하지 않는다.

Confirmation에서 response의 유효 표본은 A/B 그룹 2,560 roots다. MSE와 tail은 전체 6,400 roots로 평가했다.

| 방법 | Response MAE A | MSE delta A² vs raw | Tail delta pp vs raw |
|---|---:|---:|---:|
| Raw | 2.051308 | 0 | 0 |
| Frozen v12 | 1.977497 | −0.005960 | +0.062500 |
| Frozen v13 binary | 1.982599 | −0.006592 | +0.109375 |
| Frozen v13 menu | 2.019544 | −0.004488 | +0.125000 |
| New local-cost hard policy | 1.977627 | −0.012893 | +0.093750 |

Frozen v13 binary 대비 response 차이는 −0.004972 A, paired 95% 구간 [−0.007514, −0.002462] A다. V13 menu 대비 차이는 −0.041917 A다. 반면 v12 대비 +0.000130 A, 구간 [−0.004398, +0.004493] A로 더 강한 기존 정책을 능가했다고 입증하지 못했다.

보정 tail delta가 +0.1953125 pp로 기존 비증가 조건을 통과하지 못했다. Confirmation의 raw 대비 harm10, avoid4는 tail delta +0.09375 pp다. 기존 보수적 groupwise CP upper는 0.694739 pp로 허용 0.5 pp를 넘었다. Response, MSE와 shape의 개선으로 이 실패를 상쇄하지 않았다.

남은 문제의 위치도 더 구체화했다. 새 정책의 raw 대비 harm10개는 모두 frozen reference에도 있었고 reference에만 있던 harm2개는 제거했다. 하지만 T 그룹 harm6개는 그대로였다. 학습 action-tail label이 0이 아닌 독립 root는 3,840개 중 21개였다. Reference 대비 개선과 raw 대비 절대 안전성은 다른 조건이며, 희귀 tail 사례에 대한 학습 정보도 제한적이다. 이것은 실패 원인의 진단이며 단일 원인을 증명한 결과는 아니다.

Joint oracle의 response 1.840526 A와 risk-aware oracle 1.877071 A는 paired truth를 보고 고른 진단 값이다. Local policy의 달성 가능한 성능이나 새로운 실험 성과로 사용하지 않는다. Soft action 기대 loss와 평균 output의 loss도 구분해 저장했다.

직접 근거: `physical_causal/external/results.json`, `confirmation_predictions.npz`, `POSTHOC_DIAGNOSTICS.json`, `METADATA_SCOPE_CLARIFICATION.json`.

## 4. MAPSCALE-RepairSelect

### 4.1 무엇을 분리해 비교했는가

64개 action code에서 중복된 all-raw 한 항목만 제거해 63개를 만들었다. 같은 160 training roots와 feature225개로 절대 F1의64/63 후보 회귀, raw 대비 F1 차이의63 후보 회귀를 각각 학습했다. 세 모델에 original-repair 또는 raw reference를 조합한 정책5개를 비교했다. Primary는 advantage63_rawref로 사전에 고정했다.

63은 action code 수다. 가능한 모든243개 혼합 조합 또는 실제 서로 다른 mask 수를 뜻하지 않는다. 중복 제거는 학습 weight뿐 아니라 행 수와 HGB의 min_samples_leaf 조건에도 영향을 준다. 이 비교를 순수한 weight 효과라고 해석하지 않는다.

과거 v13의 canonical mean, model, margin은 그대로 사용했다. 정책별로 개발 데이터에서 선택된 margin이 다르므로 최종 선택 정책의 차이에는 margin 효과도 포함된다. 이를 구분하기 위해 개발 선택을 보기 전에 동일 margin0/0.005/0.01/0.02/0.05 전수 진단을 추가로 고정했다. 새 fit이나 primary 변경은 없었다.

### 4.2 일부 OOD 회복은 있었지만 충분하지 않았다

새 confirmation source roots160개의 결과다. ID8은 같은 root의 normal4개와 periodic-ID4개를 평균한 뒤 source roots를 평균한 값이다. OOD는 이 평균에 섞지 않는다.

| 항목 | Raw | Frozen v13 | V14 primary | 중요한 비교 |
|---|---:|---:|---:|---|
| ID8 평균 F1 | 0.424607 | 0.432985 | 0.432546 | V13 대비 −0.0440 pp |
| Periodic OOD clean low | 0.424607 | 0.178131 | 0.268147 | V13 대비 +9.0015 pp, raw 대비 −15.6460 pp |
| Periodic OOD clean high | 0.424607 | 0.317526 | 0.337049 | V13 대비 +1.9523 pp, raw 대비 −8.7558 pp |

ID8에서 frozen v12 full19는 0.433911로 primary보다 높았다. Primary minus v12는 −0.1365 pp이고 기술용 paired 95% 구간은 [−0.2319, −0.0408] pp다. Normal clean high에서는 original repair0.491679가 primary0.487785로 낮아져 −0.3894 pp의 보호 손실이 발생했다. Legacy 조건의 작은 손실도 원래 gate에서 제외하지 않았다.

확인 source는 fresh지만 periodic OOD regime 자체는 과거 v13에서 분석했다. 이번 v14 학습·개발·보정에서 제외한 조건이라는 범위로 해석한다. 역사적으로 처음 본 OOD를 검증했다고 표현하지 않는다.

### 4.3 왜 raw reference만으로 해결되지 않았는가

OOD clean low에서 raw를 선택한 비율은 0%, clean high에서는 0.625%였다. Clean low에서 primary는 선택한 후보의 raw 대비 이득을 +8.0173 pp로 예측했지만 실제 이득은 −15.6460 pp였다. 잘못된 높은 점수가 fallback을 막았다. Raw reference가 존재한다는 사실 자체는 나쁜 후보를 거르는 보장이 아니었다.

같은 margin0.01에서 target을 advantage로 바꾼 효과는 ID8 +0.0218 pp였지만 OOD clean low에서는 −4.5662 pp였다. 같은 advantage model의 reference만 raw로 바꾸면 normal clean high는 −0.9535 pp 변했다. Target 중심화, reference 선택과 점수의 신뢰도는 별개 문제라는 근거다.

실제 repair부터 출력까지의 작은 고정 측정 median은 v13 91.512 ms, primary91.888 ms였다. Upstream 확률지도 생성은 제외한다. 비용 감소를 주장할 근거도 없었다. 신규 primary는 채택하지 않고 원래 기본 동작을 유지한다.

직접 근거: `mapscale/confirmation_evaluation.json`, `matched_diagnostics.json`, `confirmation_diagnostics.json`, `cost_results.json`, `QA.json`, `verification/MAPSCALE_CROSS_REVIEW.json`.

## 5. PrePlan-Boundary

### 5.1 학습 절차의 혼동을 줄이고 희소 신호를 확대했다

이전 ordinary와 boundary는 objective뿐 아니라 optimizer와 iterate 선택 절차도 달랐다. 이번 세 final80 head는 같은 roots·split·scaler·zero 초기화·SLSQP 예산·own-q risk constraint·hard-iterate 선택을 공유한다. Objective 차이를 v14 내부에서 비교할 수 있게 했다.

Primary는 positive opportunity 항을 training progress weight의 합으로 정규화했다. Unsafe20, anchor0.01, ridge와 standardized cap0.5는 유지했다. 이 변경은 population risk를 보존하는 정규화가 아니라, 희소 positive 항의 상대 가중치를 키우는 목적함수 변경이다. D=0에서는 해당 항을 정확히0으로 처리했다.

Training roots는 replica당 8,192로 사전에 확대했다. Inner decision2,048 roots 가운데 positive opportunity roots는52/62/76개, 가중치 증폭은82.75/67.70/55.35배였다. 이전 v13과의 차이를 loss 하나의 효과라고 부르지 않는다. 독립 outer calibration1,024와 evaluation2,048은 fitting에서 제외했다.

### 5.2 희소 신호 증폭이 일관된 이득으로 이어지지 않았다

| Replica | Matched ordinary progress | Matched boundary progress | Normalized primary progress | Primary minus matched boundary | Unsafe: boundary → primary |
|---|---:|---:|---:|---:|---|
| 0 | 21.489258 | 21.489258 | 21.503906 | +0.014648 m/root | 4 → 2 |
| 1 | 21.594727 | 21.603516 | 21.533203 | −0.070313 m/root | 1 → 3 |
| 2 | 21.477539 | 21.477539 | 21.433594 | −0.043945 m/root | 1 → 1 |

세 고정 replica의 기술 평균 차이는 matched boundary 대비 −0.033203 m/root, 원래 full_unweighted 대비 −0.042969 m/root다. Full 대비 새로운 unsafe roots는0/2/1개였다. 총 unsafe 수가 같거나 줄어도 baseline-safe case의 새로운 unsafe 발생은 별도 실패로 계산했다.

Candidate가 실제 action을 바꾼 support의 낙관적인 truth-safe headroom은0.046875/0.035156/0.073242 m/root였다. 각 replica0.05 이상이라는 기존 조건도 첫 두 replica에서 충족하지 못했다. Confirmation을 실행하지 않았다.

Training에서 eligible iterate를 골랐다는 표시는 외부 성능 개선 인증이 아니다. Replica1의 matched ordinary는 eligible iterate가 없어 zero fallback을 유지했다. Primary의 선택 절차도 보호 조건 안의 후보 중 상대적으로 가장 나은 iterate를 고르는 방식이며 positive gain 자체를 보장하지 않는다. 이러한 의미를 최종 보고서에서 명확히 했다.

### 5.3 q 재보정이 유일한 원인이라는 설명은 지지하지 못했다

모든 root/action에 동일한 standardized 상수 이동을 주고 zero clipping이 비활성일 때 center와 q의 이동이 상쇄되는 수학적 항등식은 수치 검증을 통과했다. 일반적인 root별·action별 이동은 그 항등식에 해당하지 않는다.

실제 primary의 q를 zero-head q로 고정한 진단에서 replica1은 action 차이가0이었다. Replica2에서는 progress가 +0.084961 m/root 늘지만 new unsafe1이 생겼다. 이 변형은 새로 보정된 정책도 아니다. 따라서 q를 고정하면 성능·안전 문제가 해결된다고 결론 내리지 않는다.

직접 근거: `preplan/results/results.json`, 각 `dev_*/evaluation_arrays.npz`, `training_audit.json`, `QA.json`, `REPORT_REVISION_LOG.json`.

## 6. TwinResolve-ValueRoute

### 6.1 조회 전 배분 정보를 추가했다

기존20개 feature에 예산 압박, 제약 없는 선택과 실제 배분의 차이, 7/8/9 단위 예산 가치, 단일 context의 교체 여유 등16개를 추가했다. 입력은 이미 관측한 view0과 계산된 action gains뿐이다. 새로운 query 결과나 latent truth를 특징으로 사용하지 않았다.

같은768 training roots, 같은 Ridge loss와 alpha10으로20/36-feature 모델을 학습했다. Feature가 늘면서 design 폭도84→148로 커졌으므로 정보와 용량이 함께 바뀌는 비교다. 별도로 root-bootstrap 모델8개를 만들고5-fold OOF에서 multiplier를 선택했다. 전체 fit50개 가운데40개는 OOF용이다.

선택된 multiplier는0이었다. 따라서 primary guard는 bagged router와 정확히 같고 별도 guard 효과는0이다. Bootstrap model 편차를 calibrated confidence라고 부르지 않는다.

### 6.2 정보 개선 신호와 primary 실패를 구분한다

이번 실험은 p=5,c=0.01 한 조건이다. Net loss는 작을수록 좋다.

| 정책 | Development N384 | Calibration N512 |
|---|---:|---:|
| No query | 16.727741503 | 16.734953719 |
| Teacher | 16.726471470 | 16.734605501 |
| On_cost | 16.725732759 | 16.734216547 |
| Fresh20-feature Ridge | 16.725888182 | 16.733504051 |
| Fresh36-feature Ridge | 16.725270924 | 16.733067126 |
| Bagged / primary guard | 16.725664347 | 16.733555277 |

36-feature 단일 Ridge minus20-feature Ridge는 개발 −0.000617259, 보정 −0.000436924였다. 개발의95% one-sided upper는 −0.000146821이지만 보정의 기존 alpha0.05/18 upper는 +0.000211856이었다. 두 집합의 평균 개선 신호는 있으나 보수적인 보정 수준에서 같은 우위를 확정하지 못했다.

Bagging은 단일 geometry head 대비 두 집합의 평균 비용을 각각+0.000393423,+0.000488151 높였다. Primary의 on_cost 대비 상한도 개발+0.000777664, 보정+0.000671399로0을 넘었다. 평균값이 낮아졌다는 이유만으로 gate를 통과시킬 수 없다. 우위 미입증은 열등성 확정과도 구분한다.

Teacher 대비 primary의 query-model 평가행 절감은 개발 평균8.114583개, 보정6.557292개였다. 실제 관측 구매 또는 전체 실행 시간이 같은 비율로 줄었다는 의미는 아니다. Geometry 계산과8개 head 비용이 추가된다. 작은 공유 호스트 측정에서 동일한 bagged/guard의 시간 차이도 있었으므로 확정적인 속도 향상을 주장하지 않는다.

두16-future 절반의 행동 가치 label 부호 일치는 active 기록에서 개발77.585%, 보정75.489%였다. Monte Carlo noise가 남는다는 진단이며 실패의 단일 원인을 입증하지 않는다. 유한32-future 사후 oracle 역시 실제 expected-loss의 달성 가능한 하한으로 해석하지 않는다.

Development 실패 후 사전 정한 calibration 진단만 수행했고 새 ID/OOD confirmation은 실행하지 않았다. 다른 조건과 새로운 base-model seed, 실제 ACN 환경은 이번에 검증하지 않았다.

직접 근거: `twinresolve/results/fit_audit.json`, `development_report.json`, `calibration_report.json`, `runtime_replay.json`, `CROSS_REVIEW.json`.

## 7. 이번 단계에서 확보한 연구 가치와 다음 판단

이번 단계에서 가장 분명한 성과는 성능 개선의 조건과 실패 지점을 더 좁힌 것이다. Representation은 root tail 보호의 효과와 성능 비용을 같은 표본에서 분리했다. MAPSCALE은 raw fallback의 존재보다 선택 gain의 OOD 오판이 핵심인 사례를 확인했다. PrePlan은 optimizer·선택 절차의 혼동을 줄이고 희소 목적함수 증폭이 만드는 위험을 수치로 확인했다. Twin은 사전 관측 배분 정보와 bagging/guard의 효과를 분리했다.

다음 변경을 검토할 때 우선할 방향은 다음과 같다. 아래는 이번에 이미 달성한 성과가 아니라, 새 protocol과 독립 데이터가 필요한 후속 가설이다.

| 대상 | 다음에 해결할 문제 | 현재 근거 | 필요한 검증 |
|---|---|---|---|
| Representation | Command별 이득을 보존하면서 null 손상을 선택적으로 억제 | 24 A에 집중된 효과와 보호 손실 | 관측 feature만 쓰는 제약·attenuation, 같은 parameter의 output control |
| Output | Reference-relative 개선을 raw 대비 tail 조건과 연결 | 남은 T harm6, tail label nonzero21/3840 | 희귀 tail 정보 확보, 원래 분포 보정, local inference 유지 |
| MAPSCALE | 과대평가된 OOD gain이 fallback을 막는 문제 | 예상+8.0173 pp, 실제−15.6460 pp | Candidate gain의 검증 가능한 신뢰도, 강한 original 조건 보호 |
| PrePlan | 총 soft risk와 baseline-safe root의 새 unsafe 전이 불일치 | R1/R2 new unsafe, 작은 changed support | Paired transition을 다루는 목적함수·제약, 접근 가능한 boundary 진단 |
| TwinResolve | Geometry의 이득을 단순한 정책에서 재검증 | 단일 geometry 평균 개선, bagging 손실 | 새 primary 사전 고정, 다른 조건·새 OOD, 정보와 용량 분리 |

기존 기준을 완화하거나 확인 데이터를 재사용해 승격시키는 방법은 채택하지 않았다. 향후 알고리즘의 학술적 참신성은 단순한 새 이름이나 조합만으로 결정하지 않는다. 기존 방법 대비 독립된 기술적 기여와 새 검증이 필요하다.

## 8. 근거, QA와 재현

독립 검수는 raw array에서 산술을 다시 계산하고 모델 점수·선택·예산·관측 접근·frozen hash를 확인했다. Physical의 전체 module 산술 최대 오차1.78e-15, 별도 통합 재검산 최대4.44e-16, MAPSCALE과 Twin의 독립 산술 오차0, PrePlan의 저장 모델 replay 오차0이었다. QA PASS는 과학적 채택 PASS와 다르다.

방법론 배경은 다음 원문으로 확인했다. 외부 논문은 설계 배경이며 위 실험 성능의 근거는 저장된 모델과 데이터다.

- [Minimizing Collateral Damage in Activation Steering](https://arxiv.org/abs/2605.01167): 비대상 손상과 intervention 제약을 검토하는 배경. 본 프로젝트의 원천적 novelty를 입증하지 않는다.
- [Decision-Focused Learning: Through the Lens of Learning to Rank, ICML2022](https://proceedings.mlr.press/v162/mandi22a.html): 의사결정 품질과 후보 순위를 연결하는 배경. 현재 MAPSCALE은 HGB 회귀이며 이 논문의 ranking loss를 재현했다고 주장하지 않는다.
- [End-to-End Conformal Calibration for Optimization Under Uncertainty](https://arxiv.org/abs/2409.20534): calibration과 downstream decision을 함께 다루는 선행 방향. 이번 작은 residual-head 실험의 보편적 coverage 또는 신규성을 대신 증명하지 않는다.
- [Mastering Multiple-Expert Routing, ICML2025](https://proceedings.mlr.press/v267/mao25c.html): 여러 expert 선택을 학습하는 선행 연구. 현재 router에 해당 논문의 이론적 보장을 부여하지 않는다.

최초본과 정정은 `WorldMechanics_v14_QA_and_Corrections_KO.md`에서 비교할 수 있다. 전체 raw/model/source는 두 실험 archive에 나누어 보존했다. 의존 파일 링크, 명령, 검증 순서는 `WorldMechanics_v14_Reproduction_README_KO.md`에 있다. Synthetic 결과의 실제 데이터 이전, 상용 배포, 전체 반복 연구의 오류율 통제, 새로운 방법론의 학술적 novelty는 NOT VERIFIED다.
