# World Mechanics 프로젝트 발전 v0.6

작성일: 2026-11-24

## 1. 이번에 완료한 것과 결론

앞서 정리한 개선 방향을 Physical-Causal, MAPSCALE, PrePlan, TwinResolve의 실행 코드와 초기 실험으로 발전시켰다. 네 프로젝트 모두 실제 학습 또는 사전 지정된 실행 조건 검사를 수행했다. 원본 v0.5와 그 안의 v0.4는 보존했다. 방법을 추가한 것과 성능이 입증된 것을 구분했으며, 채택 조건을 충족하지 않은 후보로 기준선을 교체하지 않았다.

| 프로젝트 | 실제 구현한 발전 | 이번 실행에서 확인한 결과 | 결정 |
|---|---|---|---|
| Physical-Causal | 정확한 output projection, 배포 출력과 일치하는 loss, command별 effect vector, factual budget, 내부 adapter의 IIT × identity 학습 | Shape repair의 response 개선 신호는 있으나 factual calibration guard 실패. 지정한 intervention slot은 학습됐지만 독립 alignment의 우위는 없음 | HGB 및 factual native control 유지 |
| MAPSCALE | 같은 데이터의 direct/residual 비교, 동일 weight mass와 복제 대조군, 변환 의미 검증, 확장 region과 multiwarp의 training-only gate | Development가 original direct를 선택. 동일 새 test에서 residual보다 높은 F1 관찰. Region과 multiwarp는 사전 실행 조건 미충족 | 선택 후보와 결과 보존. 기준선 자동 교체 및 미실행 branch의 성공 주장 없음 |
| PrePlan | Full-root 입력, own-outcome을 제외한 pivotal weighting, action별 relative scale, 정확한 calibration과 별도 risk guard | 새로운 weighting과 relative scale의 고유 utility 우위 미확인. Conditional scale gate 실패 | 기존 기준선 유지 |
| TwinResolve | Target와 실제 후속 정책의 일치, signed realized continuation, exact-two 별도 target, 관측 기반 candidate summaries | Target 구현은 검증됨. Context rollout에 탐색 신호가 있으나 같은 context의 단순 정책 대비 우위 미확인 | 기존 기준선 유지 |

이 결과는 완료된 연구 프로토타입과 한정된 실험이다. 실제 산업 데이터, 대규모 foundation model, 외부 독립 재현 또는 논문 수준의 신규성 검증을 완료한 것으로 표현하지 않는다. 기존 연구 성과와 논문 상태는 수정하지 않았다.

수치의 원출처는 각 프로젝트의 저장된 입력, 모델, prediction, results.json이다. 이 보고서 끝의 증거 색인과 QA_AND_CORRECTIONS_KO.md에서 정확한 위치를 확인할 수 있다.

## 2. 보존한 기준과 실험 구조

원본 v0.5의 412개 파일과 v0.6에 포함한 baseline_reference의 같은 412개 파일을 최초 SHA-256 목록과 비교했다. 누락, 변경 및 추가 파일은 없었다. 기존 좋은 코드와 결과를 새 가설에 맞춰 수정하지 않았다.

각 프로젝트는 실행 전 protocol과 source를 고정하고, 학습·선택·평가 역할을 분리했다. 단순히 평가 root를 더 그려 좋은 숫자가 나올 때까지 반복하지 않았다. MAPSCALE의 직렬화 오류는 같은 seed의 같은 training arrays를 재생하는 별도 wrapper로만 교정했다. TwinResolve의 최초 verifier 오류는 과학적 실행 코드와 결과를 보존한 채 읽기 전용 verifier에서 교정했다.

| 프로젝트 | 이번 자료의 단위와 범위 | 불확실성의 해석 |
|---|---|---|
| Physical-Causal | 새 synthetic physical roots 7,456개. External 3-seed ensemble과 native 고정 3 checkpoints | Root bootstrap. 새로운 학습 seed와 실제 환경 변동은 포함하지 않음 |
| MAPSCALE | 생성한 새 roots 3,850개. Main train 제안 250개 중 192개 사용, dev 100, guard 3,000, test 200, region train 200, multiwarp train 100 | Main F1는 한 fit의 기술적 비교. Guard는 고정 index 설계의 평균 위험 범위 |
| PrePlan | 새 synthetic roots 5,632개. Train 1,024, calibration 512, guard 2,048, test 2,048 | 사전 비교 family를 반영한 root bootstrap. 한 fit에 조건부 |
| TwinResolve | 기존 train 256 panels를 A/B/C로 분리. 기존 evaluation 64 panels 재사용, 학습 seed 3개 | Historical exploratory comparison. Root별 seed 평균 후 64 panels bootstrap, 다중 대비 비조정 |

서로 다른 프로젝트의 root와 panel을 합쳐 하나의 표본 수나 통합 성능 점수로 제시하지 않는다. 소프트웨어 재현 PASS와 연구 가설의 채택 PASS도 별도로 판단한다.

## 3. Physical-Causal: 제약을 정확히 구현하고 내부 표현을 실제로 학습

### 3.1 개선한 기술적 문제

기존 repair의 raw 학습 출력과 clipped 평가 출력이 달라질 수 있다는 점, scalar response만으로 command별 오류를 놓칠 수 있다는 점, response 개선과 factual 보존을 동시에 만족하지 못할 수 있다는 점을 직접 시험했다. 별도 native 분기에서는 frozen representation의 사후 alignment를 찾는 데서 더 나아가 모델 내부 adapter를 실제로 업데이트했다.

외부 predictor가 사용하는 입력은 이전 8개 command와 8개 meter observation이다. 출력은 8, 16, 24, 32 A에서의 clean query response다. Latent physical parameters, partner history 및 평가 group은 추론 입력에 넣지 않았다.

### 3.2 정확한 output-space projection

원본 charging law에서 유도한 단조성, 오목성, 1-Lipschitz 조건으로 4-dimensional feasible set C를 구성했다.

1 ≥ y8/8 ≥ (y16−y8)/8 ≥ (y24−y16)/8 ≥ (y32−y24)/8 ≥ 0.

C의 다섯 vertex는 (0,0,0,0), (8,8,8,8), (8,16,16,16), (8,16,24,24), (8,16,24,32)다. 31개 nonempty face를 확인하여 output Euclidean distance가 가장 작은 feasible point를 고른다. Slope 좌표에서 다른 거리함수를 최소화하는 것으로 대체하지 않았다.

Clean truth y가 C 안에 있으면 같은 vector v의 Euclidean projection은 squared error를 증가시키지 않는다. 이 성질은 같은 v와 projection의 비교에 해당한다. MAE, paired response, 모든 command의 factual guard 및 실제 산업 시스템까지 보장하는 정리가 아니다. Learned shape arm의 seed별 projection 후 평균에도 unprojected ensemble 대비 같은 정리를 자동 적용하지 않았다.

이런 constrained layer의 일반 원리는 기존 연구에 속한다. 이번 구현의 기여는 실제 source law로부터 정확한 feasible set과 solver를 만들고, 수기 Jacobian과 모델 학습을 검증한 데 있다. OptNet 및 관련 선행연구와의 관계는 SOURCES_AND_CLAIM_BOUNDARIES_KO.md에 정리했다.

### 3.3 같은 조건의 repair 비교

Residual arms는 612 parameters, 같은 초기화 seed 17/43/97, 같은 label split, 160 epochs와 1,600 updates를 공유한다. Raw, bounded scalar, bounded effect vector, empirical factual budget, shape budget을 순서대로 분리했다. 모든 arm에 같은 feasibility penalty를 적용했으므로 raw control도 이번 자료로 다시 학습한 matched control이다.

| Test arm | Response MAE A | Factual MAE A | Factual MSE A² |
|---|---:|---:|---:|
| HGB all-labels | 2.029751 | 0.760835 | 2.417616 |
| HGB projection-only | 2.027425 | 0.754664 | 2.407285 |
| Raw scalar | 1.918462 | 0.798713 | 2.485061 |
| Bounded scalar | 1.910489 | 0.784840 | 2.494459 |
| Bounded vector | 1.908150 | 0.781832 | 2.499000 |
| Bounded budget | 1.943986 | 0.786374 | 2.509457 |
| Shape budget | 1.935383 | 0.750338 | 2.476066 |

Development가 선택한 shape_budget의 calibration response 차이는 HGB 대비 −0.101296 A, 95% CI [−0.177299, −0.026838]였다. 그러나 factual simultaneous upper 0.153988 A가 사전 0.1 A 한도를 넘었다. Test를 보기 전에 HGB 유지가 결정됐다.

Test의 response 차이는 −0.094368 A, CI [−0.150238, −0.037668]였고 전체 factual MAE도 HGB보다 낮았다. 이 수치로 calibration 실패를 뒤집지 않았다. 평균 factual 개선과 가장 불리한 stratum/command의 불확실성은 다른 질문이다. Calibration의 가장 큰 factual point delta는 +0.056824 A였지만 simultaneous uncertainty를 포함한 upper는 한도를 넘었다.

Projection-only는 factual MSE를 낮췄으나 response 개선 약 0.0023 A가 materiality 0.02 A에 미달했다. 추가 arm별 사후 비교에서는 bounded forward와 shape projection의 factual 개선 신호가 있었다. Vector의 추가 이익은 불확실했고 empirical dual budget만 추가한 arm은 response를 악화시켰다. 모든 구성요소가 기여했다고 결론 내리지 않는다.

### 3.4 Native representation 학습

Archived native network의 attention/FFN와 head는 고정하고, head 직전 24→8→24 adapter의 416 parameters를 학습했다. Full encoder fine-tuning이나 대규모 world model training은 아니다.

Factual, identity, IIT, IIT+identity의 2×2를 같은 세 checkpoints에서 비교했다. IIT 학습에 지정한 rank-2 slot과, 학습 뒤 별도 discovery roots로 찾은 rank-2 alignment를 각각 저장하고 평가했다. 16/24 A는 intervention objective에서만 held out이며 일반 factual supervision에는 포함된다.

| 독립 alignment의 test arm | Changed-p effect MAE A | Identity effect MAE A |
|---|---:|---:|
| Factual adapter | 0.750612 | 0.375528 |
| Identity | 0.771766 | 0.390907 |
| IIT | 0.973625 | 0.469066 |
| IIT + identity | 0.791063 | 0.397632 |

지정 slot의 effect MAE는 factual 2.454224 A에서 IIT 1.285227 A, IIT+identity 1.117236 A로 줄었다. 학습한 intervention 경로에서 변화가 생겼다는 증거다. 반면 별도로 찾은 alignment에서는 factual control보다 나빴고 identity leakage 및 다른 채택 조건도 통과하지 못했다. 따라서 인과적 abstraction을 발견하거나 일반화했다고 주장할 근거는 없다.

이번 단계에서 보존할 발전은 정확한 source-law 제약, 실제 내부 학습 코드, configured/discovered route를 분리한 평가다. 채택할 새로운 우수 predictor 또는 causal representation은 아직 확정하지 않았다.

증거: physical_causal/METHOD_KO.md, RESULTS_KO.md, results/results.json, results/fixed_arm_descriptive_comparisons.json, results/compute_accounting.json, QA.json.

## 4. MAPSCALE: Residual, augmentation, threshold 효과를 분리

### 4.1 같은 데이터의 direct control과 복제 대조군

Direct prediction과 residual prediction을 같은 새 train roots, feature extractor, estimator budget에서 비교했다. 각각 original, identity3, legacy3, typed3, lossy3 조건을 학습했다. Original 75,779 units와 three-view 227,337 rows의 총 weight mass를 모두 75,779로 맞췄다. 복제 rows를 독립 표본으로 계산하지 않았다.

Threshold 0.5를 고정한 비교와, 같은 development menu에서 threshold를 고른 비교를 함께 보존했다. 모델 용량 통제는 estimator budget 통제이며 direct와 residual의 function class까지 동일하다는 뜻은 아니다.

| 같은 새 test 200 roots | 고정 threshold 0.5 F1 | Development 선택 threshold의 F1 |
|---|---:|---:|
| Original direct | 0.996896696 | 0.997254512, t=0.55 |
| Original residual | 0.996788605 | 0.996827360, t=0.40 |
| Identity3 direct | 0.997118824 | 0.997273928, t=0.60 |
| Typed3 direct | 0.997112381 | 0.997258445, t=0.60 |
| Lossy3 direct | 0.997112381 | 0.997258445, t=0.60 |

Development는 original_direct 0.55를 선택했고 이 정책을 guard와 test에서 그대로 평가했다. Test에서 identity3 direct의 수치가 조금 더 높았지만 사후 교체하지 않았다.

선택된 direct와 같은 새 데이터로 학습한 original residual의 F1 차이는 0.000427152, 즉 0.0427152 percentage points였다. 같은 새 test에서 평가한 동결 v0.5 residual과의 차이는 0.000330281, 즉 0.0330281 percentage points였다. 후자는 training data가 다르므로 구조 변화만의 효과로 해석하지 않는다. 한 fit의 관찰이며 통계적 우월성이나 모든 regime에서의 개선은 확정하지 않았다.

### 4.2 변환 의미를 검증한 결과

Reflection은 입력과 target의 좌표를 함께 바꿨고, 정보소실 damage는 확률 입력을 손상시키되 geometry observation과 target의 의미를 보존했다. 960 pairs의 검수에서 estimator 부호, target 역변환 및 geometry 관측 불변성 오류는 0이었다.

중요한 결과는 현재 extractor에서 sampled reflection features가 원본과 정확히 같았다는 것이다. Typed3와 lossy3의 training inputs 및 test masks도 같았다. 따라서 이번 reflection은 이 표현에 새 정보를 공급하지 못했다. 별도 learned equivariance loss도 구현하지 않았다. Typed augmentation을 새로운 consistency-learning 알고리즘으로 보고하지 않는다.

Identity3의 원본 복제만으로도 일부 수치가 달라졌다. Row 구성, histogram training 등의 구현 효과를 augmentation의 정보 효과와 혼동하지 않도록 하는 유용한 control이다. 그 원인 중 하나를 개별적으로 식별한 결과는 아니다.

### 4.3 Region과 multiwarp의 실행 조건 검사

Region은 같은 네 seed에서 patch와 edge-aware의 25-pixel disjoint 영역 네 개를 만들었다. Root당 제안 support 100 pixels, 최대 active support 50 pixels, 33개 joint threshold menus를 같게 했다. 여러 지역의 F1 gain을 더하는 대신 최종 전체 mask에서 실제 F1를 계산했다.

| Training-only gate | Fixed patch | Edge-aware |
|---|---:|---:|
| Roots | 200 | 200 |
| 오류 support coverage | 19.286% | 22.440% |
| Full-root oracle mean F1 gain | 0.000310882 | 0.000331933 |
| 사전 필요 gain | 0.000500000 | 0.000500000 |
| 실제 최대 edited pixels | 9 | 11 |
| 결정 | STOP | STOP |

영역이 오류를 포함해도 threshold action으로 바꿀 수 있는 pixel이 제한됐다. Oracle도 기준을 통과하지 못했으므로 utility learner와 region dev/guard/test는 실행하지 않았다. 이 결과는 해당 고정 proposal/action menu의 한계이며 모든 region 방법의 불가능성을 뜻하지 않는다.

Multiwarp는 별도 100 roots, 500 pairs에서 관측 ambiguity와 wrong-shift가 모두 0이었다. 기존 오류 767개가 있어도 잘못된 shift에 해당한 것은 없었다. 관측 ambiguity support에서의 optimistic oracle gain도 0이므로 learned multiwarp를 실행하지 않았다. 더 큰 motion이나 반복 texture를 가진 실제 영상에서의 필요성은 미검증이다.

### 4.4 Guard와 해석 범위

3,000개 독립 root의 고정 index 설계에서 lost-TP upper는 0.001435193으로 한도 0.01 이하였고, added-FP upper는 0.001752044로 한도 0.002 이하였다. 한 번 선택한 정책의 이 설계에 대한 평균 위험 bound를 통과한 것이다. 미래 임의 video 분포에 대한 보증은 아니다.

보존할 개선은 비교의 공정성, 변환 semantics, 전체 mask utility 계산, 사전 headroom gate다. 현재 source에서 근거가 없는 복잡한 branch를 실제 성능 개선으로 포장하지 않았다.

증거: mapscale/METHOD_KO.md, RESULTS_KO.md, main_results, region_results, QA.json, verification/independent_mapscale_v06.json.

## 5. PrePlan: 결정을 바꿀 수 있는 학습 신호와 상대 scale을 시험

### 5.1 구현한 변화

Local 19-feature head와 full-root 80-feature head를 비교하고, full-root 안에서는 unweighted, proximity, pivotal을 같은 model capacity와 자료로 학습했다. Pivotality D_a는 한 action의 eligibility만 뒤집었을 때 실제 선택이 달라지는지 계산한다. 더 느린 속도가 항상 더 안전하다는 가정은 추가하지 않았다.

Weight를 만드는 pilot은 held root 자신의 outcome을 제외했다. 정규화 뒤 모든 fit의 weight mass는 4,096이다. 다만 proximity와 pivotal의 분산과 강도까지 맞춘 것은 아니다. 따라서 두 방법의 차이를 순수한 pivotal location 효과라고 해석하지 않는다.

또한 action별 scale multiplier의 기하평균을 1로 고정한 아홉 후보를 training 내부에서 비교했다. 모든 scale을 같은 상수로 키우면 calibration q가 역비례하여 lower가 그대로인 점을 negative control로 실제 검증했다.

### 5.2 결과

| 같은 새 test 2,048 roots | Progress m | Unsafe roots | Joint margin coverage |
|---|---:|---:|---:|
| Local unweighted | 21.911133 | 3 | 91.3574% |
| Full-root unweighted | 21.840820 | 1 | 92.2363% |
| Full-root proximity | 21.881836 | 1 | 91.6504% |
| Full-root pivotal | 21.864258 | 1 | 92.4805% |
| Relative constant | 21.861328 | 1 | 92.7246% |

| Paired contrast | Progress 차이 m | 사전 family 조정 bootstrap 구간 m |
|---|---:|---|
| Full − local | −0.070313 | [−0.138684, −0.005859] |
| Proximity − full | +0.041016 | [−0.005859, +0.093750] |
| Pivotal − full | +0.023438 | [−0.011719, +0.070313] |
| Pivotal − proximity | −0.017578 | [−0.064453, +0.026367] |
| Relative constant − full | +0.020508 | [−0.011719, +0.058594] |

Full-root는 local보다 progress가 낮았지만 unsafe 두 건을 피했다. 전체적으로 열등하다고 판단하지 않는다. 새 weighting과 relative scale의 고유 utility 우위는 조정 구간에서 확인되지 않았다.

Pivotal은 2,048 roots 중 여섯 개의 action만 바꿨다. Raw root-actions의 70.3613%에서 D_a가 0이었다. 같은 weight mass에도 pivotal 정규화 범위는 약 [0.964858, 2.874628], proximity는 [0.924295, 4.583265]여서 강조 강도까지 다르다.

### 5.3 Conditional scale을 중단한 근거

Training 내부 640 fit, 192 calibration, 192 development roots에서 relative scale을 선택했다. 선택한 action0_down은 8 m/s에 약 0.594604, 나머지 세 action에 약 1.189207을 적용했다.

Inner progress는 +0.0625 m였지만 action 변경은 1/192였고 조정 구간은 [0, 0.25] m였다. 두 dev 절반 중 하나의 개선은 0이었다. 양의 하한, 최소 여덟 action 변경, 두 절반 모두 양의 개선이라는 사전 조건을 통과하지 못해 conditional scale은 실행하지 않았다.

선택한 constant rule은 전체 1,024 training roots로 refit한 최종 head에 적용하고 fresh external calibration했다. 640-root inner pilot에서 관측한 utility가 최종 head에 이전되는 것은 보장되지 않는다.

Final constant scale은 실제 action별 lower 배분을 바꿨다. Global ×2 control은 q가 정확히 절반이 되고 lower와 action이 같았다. 따라서 구현이 단순한 전역 상수 재조정에 머물지는 않았지만, 유용한 policy 개선은 아직 입증되지 않았다.

### 5.4 Risk와 utility의 구별

Fresh guard는 실제 일곱 정책을 평가하면서 사전 예약 family M=8을 유지했다. 모든 정책이 동일 synthetic source의 절대 risk 1% 기준을 통과했고, 선택 정책은 covariance_remainder였다.

Test에서 full, proximity, pivotal, relative constant의 unsafe indicator가 같아도 population risk 차이가 0이라고 결론 내릴 수 없다. 별도 harm/avoid 감사의 risk-difference upper는 +0.267252 percentage points였다. 상대적 risk 비증가는 NOT VERIFIED다.

새 test에서 8 m/s는 안전하지만 4 m/s는 unsafe인 root도 21개였다. 안전 제약의 의미를 편의상 단조화하지 않은 점을 유지했다.

증거: preplan/METHOD_KO.md, RESULTS_KO.md, results/inner_selection.json, results/results.json, QA.json, verification/independent_preplan_v06.json.

## 6. TwinResolve: 학습 target와 실제 acquisition 경로를 일치

### 6.1 구현한 핵심 수정

256개 train panels를 action model A 128, terminal/pilot B 64, first-head C 64로 분리했다. C의 target을 만들 때와 실제 evaluation 때 같은 A/B 모델을 사용했다. First head를 학습한 뒤 후속 모델을 바꿔 target의 의미가 달라지는 경로를 제거했다.

두 번째 조회는 현재 구입한 observation만으로 예측값이 가장 큰 항목을 선택한다. 선택한 뒤 해당 경로의 실제 signed G2를 평가한다. 실제 가능한 G2 중 정답 최대값으로 target을 바꾸지 않는다. Stop에만 0을 부여하고 선택한 조회의 음수 결과는 유지한다. 정확히 두 번 조회하는 정책에는 stop 없는 별도 target을 학습했다.

기존 40 features에 관측 기반 12 summaries를 추가했다. B에서 학습한 predictor로 다른 후보의 top values, 평균, 분산, 양수 비율, view별 정보 등을 요약한다. 미구매 view의 실제 값과 outcome은 입력하지 않는다. 모든 first heads는 같은 HGB130이지만 context는 별도 predictor와 계산량을 사용하므로 전체 비용이 같다고 표현하지 않는다.

Fitted value learning과 permutation-invariant summaries는 기존 연구와 연결된다. 이번 구성은 유한 예산의 acquisition task에 맞춘 구현이며 새로운 일반 Bellman 알고리즘이나 Deep Sets의 학습 구현으로 주장하지 않는다.

### 6.2 Price 0의 주요 비교

| 정책 | Unmet kWh/session | Electricity USD/session | 조회 수/panel | Query model rows/panel |
|---|---:|---:|---:|---:|
| Base immediate | 8.926940 | 1.671157 | 1.9635 | 29.7812 |
| Base predicted continuation | 8.929757 | 1.671226 | 1.9948 | 30.0000 |
| Base rollout | 8.930988 | 1.670590 | 1.8958 | 29.2708 |
| Context immediate | 8.928734 | 1.671053 | 1.9740 | 45.8542 |
| Context predicted continuation | 8.929280 | 1.670890 | 1.9948 | 46.0000 |
| Context rollout | 8.925856 | 1.671598 | 1.9010 | 45.3438 |

Context rollout − base rollout의 unmet 차이는 −0.005132 kWh/session, CI [−0.009440, −0.001048]였다. Context-shuffled 대비도 비조정 구간이 0 아래였다. 탐색 신호는 실제 존재하며 모든 구간이 0을 포함한다고 보고하면 부정확하다.

하지만 같은 context를 쓰는 immediate 대비는 −0.002878, CI [−0.006840, +0.001014]였고 predicted continuation 대비는 −0.003424, CI [−0.007358, +0.000628]였다. 정확히 두 번 조회하는 비교에서도 matched immediate 대비 우위를 확인하지 못했다. 추가 predictor의 계산량까지 고려하면 현재 결과로 rollout을 기준선으로 채택할 근거는 부족하다.

이것은 이미 확인했던 64개 historical panels의 비교다. 세 seed를 독립 192개 표본으로 계산하지 않고 panel별 평균 후 resample했다. 비조정 descriptive 구간이며 새로운 confirmation cohort가 아니다. 원 simulator calibration과 연결된 새 cohort의 provenance는 확보하지 못했다.

### 6.3 Target 수정의 확인

세 seed에서 총 2,298개의 음수 continuation labels를 그대로 보존했다. C training에서 예측 continuation 평균은 약 0.204∼0.235였고, 실제 선택 경로의 signed 평균은 약 0.020∼0.056이었다. 이 차이는 후속 predictor가 낙관적으로 예측하는 사례를 보여주지만 calibration 오차와 selection 효과의 원인을 개별적으로 식별한 실험은 아니다.

이 평균은 price 0/5가 섞인 panel benefit 단위다. 순수 kWh/session 수치와 섞지 않는다. Price는 unmet와 전력 비용의 tradeoff coefficient이며 조회 비용이 아니다. Query model rows도 실제 latency나 달러 비용과 같지 않다.

이번에 확정한 발전은 정책과 target의 정합성, signed path 처리, 조회 예산과 미구매 관측 제한을 검증할 수 있는 실행 구조다. Rollout의 성능 우위는 별도 과제로 남는다.

증거: twinresolve/METHOD_KO.md, RESULTS_KO.md, results/results.json, results/query_access_log.json, QA.json, verification/independent_twin_v06.json.

## 7. 참신성의 위치와 현재 한계

| 발전시킨 아이디어 | 이번에 확인한 독립적인 구현 가치 | 아직 주장할 수 없는 것 |
|---|---|---|
| Source-law projection + guarded repair | 실제 법칙에 맞는 4D solver, gradient, 동일 출력의 squared-error 계약과 별도 factual guard | Projection 자체의 최초 제안, 모든 error metric 개선 |
| Configured와 discovered alignment의 분리 | 지정 경로의 학습과 독립 abstraction 발견을 다르게 평가 | Causal abstraction의 성립 또는 on-manifold patch |
| Direct/residual와 정보 유형별 augmentation control | Row 복제, weight mass, threshold 기회, 변환 의미를 분리 | Augmentation의 새로운 학습 목적 또는 실제 영상 우위 |
| Decision pivotality와 relative scale | Action 변경 가능성에 따른 weight와 상대 bound 배분을 실제 실행 | Pivotality만의 causal effect, utility 우위 및 risk 감소 |
| Policy-consistent realized rollout | 같은 후속 모델의 실제 signed 경로를 target으로 사용 | 일반적인 optimality, bias 제거, EVSI의 정확한 추정 |

논문 수준의 신규성은 NOT VERIFIED다. 기존 방법을 새로운 이름으로 바꾼 것을 신규성의 근거로 삼지 않았다. 이번 실험에서 가장 유용한 연구 기여 후보는 어떤 학습·평가 변경이 독립적으로 효과를 냈는지, 또는 왜 효과를 분리하지 못했는지 확인할 수 있는 설계다.

## 8. World Mechanics 직무와의 연결

World Mechanics Research Scientist 직무의 기술 책임은 내부 표현의 발견·개입·검증, white-box failure diagnosis, interpretability-informed training, physical 및 multimodal data, 재현 가능한 연구 구현을 포함한다. 아래는 이러한 연구 목표와 이번 결과의 연결이다.

| JD 방향 | 이번에 추가한 확인 가능한 증거 | 남은 gap |
|---|---|---|
| 내부 표현과 causal tests | Physical의 actual adapter training, matched identity controls, 별도 discovery | 독립 alignment 우위와 실제 world model에서의 재현 |
| White-box evaluation | Configured-route 개선과 independent-route 실패의 구분, native hidden replay | 산업 모델의 실제 failure signature |
| Training → discover → evaluate | Physical에서 이 순서를 실행하고 실패 gate를 유지 | Training 신호가 새로운 model capability로 이어지는 증거 |
| 물리·영상·시계열 | Synthetic charging, temporal mask, planning, acquisition 실험 | 실제 영상·sensor 자료 및 cross-domain transfer |
| Research infrastructure | Frozen protocol, 모델·raw input·mask·CI replay, 오류 이력, 독립 구현 검수 | 외부 사용자 재현, 배포 또는 고객 성과 |

이번 작업은 구현 및 연구 판단의 근거를 강화했다. 아직 실패하거나 미검증인 항목을 새로운 연구 성과로 추가하지 않았다.

## 9. 결과가 지지하는 다음 발전 방향

다음 내용은 이번 실행에서 도출한 후속 우선순위다. 새 실험을 이미 수행한 것으로 해석하지 않는다. 같은 test를 보면서 조건을 고치는 반복은 피하고 새로운 protocol과 별도 평가 자료가 필요하다.

| 우선 과제 | 이번 결과가 주는 근거 | 다음에 분리해야 할 질문 |
|---|---|---|
| Physical의 identity leakage 원인 | 지정 slot은 개선됐지만 독립 alignment가 나빠짐 | Adapter 학습이 다른 변수·query 정보를 함께 옮기는지, factual control과 동일한 identity 제약 아래에서도 유효한지 |
| Physical factual guard의 민감 cell | 선택된 shape_budget의 20개 point delta는 허용 범위이나 simultaneous upper가 큼 | 실제 손상과 불확실성을 더 정밀하게 구분할 수 있는 별도 calibration 설계 |
| MAPSCALE의 더 어려운 관측 조건 | 현재 source에서 shift 오류와 ambiguity가 0 | 반복 texture, 더 큰 motion 등의 사전 정의된 source가 실제로 alignment 병목을 만드는지 |
| PrePlan의 weight 강도 통제 | 같은 총 mass라도 pivotal/proximity의 범위와 분산이 다름 | 강조 강도를 맞췄을 때 pivotal 위치에 추가 이익이 있는지 |
| Twin의 새로운 cohort와 continuation calibration | Historical 신호는 있으나 matched simple policy 우위 없음 | Source provenance를 유지한 독립 panels에서도 관측 context가 이익을 주는지 |

현재 source에서 oracle gain이 부족한 MAPSCALE utility branch, inner gate가 실패한 PrePlan conditional scale, matched simple policy를 이기지 못한 Twin rollout을 바로 더 복잡한 모델로 확대하는 것은 이번 결과가 지지하지 않는다. 다음 투자 판단은 실제 병목을 분리하는 증거를 먼저 요구한다.

## 10. 증거 색인과 완료 범위

| 파일 또는 디렉터리 | 내용 |
|---|---|
| README_KO.md | 패키지 구조와 읽기 전용 검수 명령 |
| QA_AND_CORRECTIONS_KO.md | 최초 실패, 교정, 보존 검사, 과학적 주장 한계 |
| SOURCES_AND_CLAIM_BOUNDARIES_KO.md | 공개 원문 출처와 이번 구현의 관계 |
| INTEGRATED_QA.json | 원본 불변성 및 네 프로젝트의 최종 검수 상태 |
| FROZEN_V05_SHA256.json | 작업 시작 시 원본 v0.5의 412개 파일 hash |
| MANIFEST_SHA256.json | 최종 배포 파일의 hash 목록 |
| 각 프로젝트/METHOD_KO.md | 목적함수, split, comparison, gate, 수학적 범위 |
| 각 프로젝트/RESULTS_KO.md | 전체 초기 실험 결과와 해석 |
| 각 프로젝트/QA.json | 구현 및 수치 replay 결과 |
| verification/independent_…_v06.json | 구현과 별도로 수행한 코드·수치 검수 |
| baseline_reference | 변경하지 않은 v0.5와 그 안의 이전 기준선 |

실행 코드, 초기 실험, 결과 해석, 오류 교정 및 검수 기록까지 완료했다. 후속 gate에서 중단한 모델을 학습 완료로 기록하지 않았고, 연구 가설이 지지되지 않은 부분을 문장 수정만으로 성공으로 바꾸지 않았다.
