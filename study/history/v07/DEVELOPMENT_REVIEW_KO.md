# World Mechanics 프로젝트 v0.7 개발 및 실험 검토

작성일: 2026-11-24

## 1. 이번 발전의 결과

네 프로젝트의 v0.7 코드와 초기 실험을 완료했다. v0.6의 601개 파일을 그대로 보존하고, 앞선 분석에서 지적된 대조군 누락과 학습 조건 교란을 통제했다. Calibration 관련성 가설을 검증하는 대조와 target을 추가하고, 조회 정책과 첫 조회 target의 계산을 일치시켰다. 성능이 좋아질 것이라는 가정을 결과로 대신하지 않았다.

Physical-Causal의 제한된 correction과 MAPSCALE의 direct modeling에서 새로운 성능 근거를 확보했다. 사전 선택한 joint δ0.20은 새 합성 test에서 평균 response와 factual MAE/MSE를 함께 개선했다. 다만 단순 radial보다 response가 좋아졌다는 근거가 없고 P99 오차는 악화됐다. MAPSCALE의 direct는 세 training draw 모두 residual보다 F1이 높았으나 차이는 작고, temporal 정보 자체의 이익이 훨씬 컸다. Native alignment, PrePlan의 새 weighting, TwinResolve의 calibration/rollout에는 채택할 우월성 근거가 없다.

| 프로젝트 | 완료한 발전 | 실험에서 확인된 것 | 현재 결정 |
|---|---|---|---|
| Physical-Causal | shape×dual 2×2, bounded correction, native objective×initialization | cap의 평균 오차 개선, native identity gate 실패 | cap은 독립 재확인 후보, 활성 baseline 유지 |
| MAPSCALE | train-only frozen bins, original-unit coalescing, 세 training draw, F1 oracle와 sensor stress | 작은 direct 우위와 큰 temporal 정보 이익을 구분 | 제한된 source의 direct 후보 유지, region branch: STOP_INSUFFICIENT_ACTION_HEADROOM |
| PrePlan | local-preserving blend, 4-way crossfit, 동일 weight intensity, calibration allocation | eta0 유지, importance g 0/4 fold 개선, 모든 advance gate 실패 | NO ADVANCE, 기존 baseline 유지 |
| TwinResolve | 독립 selected-path calibration, 정책과 맞춘 target, residual control | 조회 수 감소, 22개 조정 objective 구간 모두 0 포함 | historical 진단만 유지, baseline 교체 없음 |

코드 검증 PASS와 연구 성능의 gate 통과를 구분했다. 실제 source의 현실성, 새로운 foundation model의 학습, 상용 운영 성과, 방법론의 최초 신규성은 이번 실험으로 확인하지 않았다.

## 2. 어떤 부분을 유지하고 바꿨는가

| 대상 | 보존 | 의미 있는 변경 |
|---|---|---|
| 원본 | v0.6 코드, 데이터, 모델, 보고서, 평가 결과 전부 | 별도 v0.7 디렉터리와 재생 가능한 결과 추가 |
| 데이터와 모델 구분 | 실제 source, synthetic 범위, baseline 이름과 측정 단위 | 새 root와 과거 manifest overlap 검사, 선택 전후 freeze 강화 |
| Physical-Causal | 물리 simulator와 원래 HGB 비교, frozen native checkpoints | 빠진 shape/no-dual arm, correction cap, objective/init 분리 |
| MAPSCALE | old experts, 데이터 생성 원리, threshold와 위험 기준 | duplicate의 bin/leaf 교란 통제, 같은 예산의 nested oracle |
| PrePlan | source/forecaster, 네 action, geometry와 실제 clearance | local endpoint 보존, H 전체 label 제외, weight multiset 동일화 |
| TwinResolve | A128/C64, action budget8, query budget2, 기존 관측 feature | B64를 B48/D16으로 분리, signed selected return calibration |

새 architecture라는 이유만으로 기존 모델을 대체하지 않았다. 부정적인 결과와 실행 중 발견한 검증 오류도 원본과 함께 보존했다. 자세한 최초/수정 비교는 QA_AND_CORRECTIONS_KO.md와 각 CORRECTION_LEDGER.json에 있다.

## 3. Physical-Causal: 평균 위험을 제한하는 보정

### 3.1 구조적 개선

출력 shape projection 유무와 empirical dual budget 유무를 2×2로 비교했다. 각 arm은 동일한 612개 파라미터, 세 seed, 1,600 update와 같은 label을 사용했다. 네 arm의 factual, response, effect-vector, feasibility loss 구성은 동일하다. 새 physical roots 7,200개를 사용했고 접근 가능한 이전 root ID 21,856개와 교집합이 없었다.

추가로 새 all-label HGB를 물리 shape 집합 C에 투영한 bC 주변에서 correction을 δ 이하로 제한했다. 단순 radial은 bC에서 후보 q 방향으로 이동량만 줄이고, joint는 C와 bC 주위 infinity-norm box의 교집합에 q를 투영한다. δ는 결과를 보기 전 0.05, 0.10, 0.20 A로 고정했다.

이 cap은 projected bC 대비 coordinate별 이동과 absolute-error 증가를 δ 이하로 제한한다. 두 세계의 32−8 contrast 이동 한계는 4δ다. 원래 HGB b와 bC가 다를 수 있으므로 원래 HGB에 대한 factual guard는 별도로 적용했다. MSE nonincrease나 tail 개선이 수학적으로 보장된다는 주장은 하지 않는다.

### 3.2 실제 test 결과

| 후보 | Response MAE A | Factual MAE A | Factual MSE A² | P99 absolute error A |
|---|---:|---:|---:|---:|
| hgb_all_labels | 1.946519 | 0.787301 | 2.570946 | 6.525367 |
| hgb_shape | 1.943196 | 0.784031 | 2.565227 | 6.525367 |
| bounded_vector | 1.815653 | 0.797749 | 2.680868 | 7.125358 |
| bounded_budget | 1.852531 | 0.803302 | 2.689732 | 7.179175 |
| shape_vector | 1.837880 | 0.769004 | 2.665224 | 7.245615 |
| shape_budget | 1.843193 | 0.767770 | 2.646485 | 7.084407 |
| radial_0.20 | 1.898049 | 0.773820 | 2.543640 | 6.580851 |
| joint_0.20 | 1.897991 | 0.771534 | 2.543656 | 6.571379 |

사전에 development에서 선택한 joint0.20의 response 차이는 -0.048527 A, 95% 구간은 [-0.064955, -0.032086]다. MSE 차이는 -0.027290 A², 구간은 [-0.039646, -0.014695]다. 독립 calibration에서 정한 연구 gate를 통과했고 test에서도 같은 개선 방향을 보였다.

그러나 joint와 같은 δ의 radial 간 response 차이는 약 −0.000057 A이며 구간은 0을 포함한다. Joint가 최적 projection이라는 성질과 downstream 예측이 더 좋다는 주장은 다르다. Radial을 다음 확인 실험의 필수 대조군으로 유지한다. P99가 HGB보다 커진 사실도 보존한다. Test 결과를 보고 radial로 정책을 바꾸지는 않았다.

Dual multiplier는 clip cap5에 닿지 않았다. 따라서 dual cap을 확대하면 문제가 풀릴 것이라는 진단은 현재 결과로 지지되지 않는다. Training constraint를 맞추는 것과 새로운 root에서 factual guard를 통과하는 것은 별개였다.

### 3.3 Native 해석가능성 gap

기존 factual/IIT adapter를 고정하고, alignment의 absolute counterfactual/effect 목적함수와 random/configured 초기화를 모두 교차했다. 총 24개 alignment를 학습했다. Identity loss와 rank, update 수를 맞췄으며 test에서 모든 learned alignment가 identity≤0.1 A 기준을 실패했다. 같은 objective/init의 네 비교 모두 IIT의 effect MAE가 factual adapter보다 높았다.

이 결과는 현재 frozen representation과 정해진 rank-2 discovery procedure에서 no-go다. 모든 가능한 alignment가 존재하지 않는다는 증명은 아니다. 16/24 A는 intervention-only holdout이며 기존 factual supervision에는 포함돼 있었다. 완전히 새로운 command에 대한 일반화라고 부르지 않는다.

Blind diagnostic에서는 같은 관측 history를 가진 두 상태가 다른 response를 냈다. 이 경우 passive deterministic predictor가 같은 출력을 내는 것은 구현 오류가 아니다. 실제 state transition을 반영한 probing의 최소 설계와 진입 gate를 별도 PROBING_DESIGN_KO.md에 작성했다. Probe policy나 set coverage는 이번에 실행하지 않았다.

근거: physical_causal/results/results.json, native/test_results.json, COMPUTE_ACCOUNTING.json, QA.json, verification/cross_review_physical_by_decision.json.

## 4. MAPSCALE: 학습 교란과 수정 headroom 분리

### 4.1 Duplicate를 같은 데이터로 취급하기 위한 통제

같은 original unit을 세 번 복제하고 가중치를 1/3로 나눠도 HGB 학습은 자동으로 동일하지 않았다. 첫 training draw의 original unit은 72,659개이며 triplication은 217,977행이다. 이때 native bin subsampling이 켜져 23개 feature의 bin 경계가 달라졌다. Leaf30은 복제된 행을 기준으로 동작하므로 원래 unit 수에 대한 규제도 약해질 수 있다.

Train-only cutpoint를 고정하고, 원래 ID 안의 완전히 동일한 view를 coalesce해 x/y/weight를 원래 값으로 되돌리는 경로를 추가했다. Coalesced와 같은 frozen baseline의 prediction 차이는 정확히 0이었다. Frozen bin+leaf90 triplication의 차이는 1e−8 수준으로 작았지만 완전 동일성으로 보고하지 않았다. 서로 다른 transformed view에 대한 일반적인 unique-unit leaf 제약을 구현했다고 주장하지 않는다.

| 통제 | Direct | Residual |
|---|---:|---:|
| Exact coalescing 최대 train score 차이 | 0.000e+00 | 0.000e+00 |
| Frozen bins + leaf90 triplication 최대 train score 차이 | 1.273e-08 | 5.726e-09 |

Raw histogram과 ordinal 표현의 정수 bin ID가 달라도 훈련 데이터의 ordered partition은 같을 수 있다. 첫 실행은 이를 지나치게 강한 동일성으로 검사해 중단됐다. 검사만 수정하고 같은 데이터/학습 설정으로 재실행했다. Train partition이 같다는 사실만으로 모든 미관측 raw value에서 동일한 boundary라고 주장하지 않는다.

### 4.2 Direct, residual, temporal 비교

서로 다른 세 training root draw를 고정된 optimizer seed로 학습했다. 아래 primary 비교는 세 모델의 score를 먼저 평균한 ensemble prediction의 비교다. 각 모델 loss의 평균과 다른 estimand다. 같은 tree budget을 맞췄지만 residual offset은 function class를 바꾼다. Training draw 세 개를 학습 모집단 전체의 통계적 보장으로 해석하지 않는다. 공통 development100, guard3000, test200을 사용했다.

| 비교 | F1 차이 | Percentage-point 차이 | 4개 family 조정 구간 |
|---|---:|---:|---|
| direct_minus_residual_locked | 0.00043420 | 0.043420 pp | [0.00030406, 0.00056437] |
| temporal_minus_current_locked | 0.01500931 | 1.500931 pp | [0.01149435, 0.01879070] |
| direct_minus_residual_tuned | 0.00035421 | 0.035421 pp | [0.00023611, 0.00047955] |
| temporal_minus_current_tuned | 0.01442999 | 1.442999 pp | [0.01102149, 0.01797314] |

Locked threshold에서 direct−residual은 +0.04342pp, 같은 메뉴의 tuned 비교에서는 +0.03542pp이며 두 조정 구간의 하한이 양수다. 세 개별 training draw에서도 방향은 모두 양수였다. 다만 residual이라고 구조적으로 우월하다는 가설을 지지하지 않는 현재 source의 근거이며, 어느 모델 계열이 일반적으로 더 좋다는 결론은 아니다. Temporal residual과 current-only residual의 차이는 약1.44~1.50pp로 모델 형식 차이보다 컸다.

Development 선택은 draw2_direct, threshold 0.45이다. Chosen test macro F1은 0.99716141다. Main guard 통과 여부는 True다. Guard는 별도로 고정한 이 branch의 index/occlusion 조건에서 bounded loss의 평균 기대값을 다룬다. 다른 test index 분포나 임의의 미래 영상에 대한 인증이 아니다.

### 4.3 강한 direct baseline 이후 남는 headroom

Development에서 가장 높은 F1의 direct candidate를 region oracle 기준으로 고정했다. 네 개의 겹치지 않는 25-pixel region 중 최대 두 개를 수정한다. Global oracle은 임의의 최대50 pixel, support oracle은 선택된 최대두 region 안의 완벽한 수정, action oracle은 실제 threshold/expert menu만 허용한다. 이 포함관계를 원시 mask와 F1 분모로 재검증했다.

| Region family | Global oracle gain | Support oracle gain | Threshold menu gain | Extended menu gain | Threshold gate | Extended gate |
|---|---:|---:|---:|---:|---|---|
| patch | 0.00241559 | 0.00038803 | 0.00020435 | 0.00026491 | False | False |
| edge | 0.00241559 | 0.00041060 | 0.00021465 | 0.00026556 | False | False |
| reachable_patch | 0.00241559 | 0.00047223 | 0.00023512 | 0.00030023 | False | False |
| reachable_edge | 0.00241559 | 0.00050698 | 0.00024327 | 0.00030021 | False | False |

Region branch 최종 상태: STOP_INSUFFICIENT_ACTION_HEADROOM. 이번 region branch는 training headroom gate에서 중단했다. Utility learner fitting과 region development, guard, test는 실행하지 않았다. Oracle은 정답을 알고 선택하는 상한 진단이며 deployable policy 성능으로 적지 않는다. Threshold menu의 headroom이 없을 때 utility learner만 복잡하게 하는 방향은 정당화되지 않는다.

### 4.4 Alignment stress

같은 physical root40개에 original/noise/periodic/periodic+noise 네 grayscale 조건을 적용했다. Segmentation probability와 target은 보존했다. 네 조건160행은 독립 root160개가 아니다. Source motion은 synthetic 관측 생성에만 사용하고 inference feature에 true shift를 전달하지 않는다.

| 조건 | Base F1 | Optimistic multiwarp gain | Ambiguous roots /40 | Wrong frame-pairs /200 | Gate |
|---|---:|---:|---:|---:|---|
| original | 0.99813074 | 0.00000000 | 0 | 0 | STOP |
| noise | 0.90418480 | 0.01193269 | 39 | 0 | ELIGIBLE_FOR_FRESH_MATCHED_STUDY |
| periodic | 0.20399060 | 0.03423911 | 40 | 8 | ELIGIBLE_FOR_FRESH_MATCHED_STUDY |
| periodic_noise | 0.18986114 | 0.05523665 | 40 | 145 | ELIGIBLE_FOR_FRESH_MATCHED_STUDY |

Multiwarp 결과는 학습된 selector 성능이 아니라 optimistic headroom이다. 양수 gate가 있어도 새로운 matched train/development/guard/test 실험 없이 selector의 성과로 바꾸지 않는다. 실제 영상과 물리적으로 충실한 optical model에 대한 검증은 아니다.

### 4.5 사후 진단에서 발견한 appearance 교란

Noise 조건은 wrong shift가 0인데도 oracle gain이 양수였고, periodic 조건의 baseline F1이 약0.20까지 무너졌다. 이를 정렬 복구의 증거로 잘못 해석하지 않도록 같은40 root를 재생해 기존 단순 예측과 비교했다. 새 모델을 fit하거나 threshold/gate를 변경하지 않았다. 이 진단은 원래 실험 결과를 본 뒤 수행했으므로 사후 분석으로 구별한다.

| 조건 | Raw probability≥0.5 | Current expert | Joint expert | Strong direct | Optimistic warp oracle |
|---|---:|---:|---:|---:|---:|
| original | 0.43561977 | 0.97961700 | 0.98025860 | 0.99813074 | 0.99813074 |
| noise | 0.43561977 | 0.93007815 | 0.90173113 | 0.90418480 | 0.91611749 |
| periodic | 0.43561977 | 0.28326115 | 0.22918136 | 0.20399060 | 0.23822970 |
| periodic_noise | 0.43561977 | 0.21545308 | 0.19896164 | 0.18986114 | 0.24509780 |

Noise의 oracle가 고친1,096개 오류는 모두 이미 shift가 맞는 frame-pair에서 발생했다. Periodic에서도 wrong-shift pair의 수정은461/16,321개, 약2.82%뿐이었다. 따라서 이 두 조건의 대부분의 headroom은 정렬 오류의 복구가 아니다. Noise oracle0.916117은 current expert0.930078보다 낮고, periodic oracle0.238230도 current expert0.283261보다 낮다. Periodic+noise에는 실제 wrong shift가 많지만 oracle0.245098은 변화하지 않은 raw probability baseline0.435620보다 낮다.

즉 grayscale stress는 appearance/class evidence도 바꾸고 있으며, optimistic gate 통과만으로 multiwarp learner의 개발 우선순위가 정당화되지는 않는다. Frozen gate 결과 자체는 보존했다. 다음 실험은 정렬 오류와 관측 표현의 분포 이동을 분리하고, 단순 current/fallback 후보를 포함해야 한다. 원래 probability baseline은 normal 조건에서 나쁘므로 stress의 사후 결과만 보고 모든 입력에 채택하지 않는다.

접근 가능한 이전 namespace/declared split seed와의 교집합은 root manifest에서 0으로 검사했고 이번 고유 root 기록은 4290개다. 최초 실패의 draw0 재실행은 독립 추가 replicate로 세지 않는다.

근거: mapscale/main_results/results.json, duplication_audit.json, region_results/headroom_gates.json, stress_results/results.json, root_manifest.json, verification/root_map_review.json.

## 5. PrePlan: 직접 utility와 calibration 기여의 구분

### 5.1 구현한 논리적 개선

Local19 feature와 full80 feature의 예측 center를 eta∈{0,0.25,0.5,1}로 결합하고, eta마다 별도 exact inner calibration을 적용했다. Eta0은 기존 local 동작을 정확히 보존한다. Lower bound를 평균하거나 feature scaling을 tree shrinkage로 부르는 방식을 사용하지 않았다.

Calibration allocation g는 T1 pilot fitting, T2 quantile/scale reference, T3 outcome-dependent importance target fitting, H의 예측으로 분리했다. H 전체 label은 H의 pilot/g/raw score/최종 weight 계산에서 제외했다. Rank와 weight normalization도 각각의 H 내부에서만 수행해 cross-fold label 유입 경로를 막았다.

Proximity, direct-pivotal, calibration, combined, permuted control에는 H별로 같은 mean1 weight multiset을 배정했다. 다섯 arm의 weight mass, variance, range, row concentration ESS가 정확히 같았다. 행 단위 ESS가 independent root 수를 늘리는 것은 아니다.

### 5.2 실제 결과

새 root는 5,632개이며 기존 seed 24,258개를 차단했다. 선택 eta는 0.0였다. Importance g의 OOF MSE는 0.000718252, 단순 action-mean baseline은 0.000668325로 개선 fold가 0/4였다. 사전 signal gate가 실패해 추가 architecture를 실행하지 않았다.

| Policy | Test 진행 거리 m | Unsafe roots |
|---|---:|---:|
| covariance_remainder | 21.641602 | 0/2048 |
| local_unweighted | 21.606445 | 1/2048 |
| full_unweighted | 21.571289 | 1/2048 |
| full_proximity | 21.600586 | 1/2048 |
| full_direct | 21.612305 | 1/2048 |
| full_calibration | 21.597656 | 1/2048 |
| full_combined | 21.603516 | 1/2048 |
| full_permuted | 21.600586 | 1/2048 |

Direct−full의 mean은 +0.041016m, 12개 family 조정 구간은 [−0.011719,+0.099609]m다. Proximity 대비 이익도 확인되지 않았다. Combined−permuted는 +0.002930m, 구간은 [−0.051764,+0.063483]m다. 사전에 정한 +0.05m materiality와 adjusted-comparison 기준을 충족하지 못했다.

10개 후보 모두 별도 guard의 절대1% 위험 기준은 통과했고 guard utility에서는 direct가 선택됐다. 그러나 절대 위험 기준을 통과하는 것과 상대 성능이 좋아지는 것은 다른 질문이다. 모든 advance gate는 실패했다. Test에서 legacy covariance/remainder가 가장 높은 기술적 진행 거리를 보였다는 사실도 그대로 보고한다.

모든 primary pair에서 새/회피 unsafe 관측 수는 각각0이었다. 일반 상대위험 차이의 upper는 +0.003010, 즉 +0.3010pp여서 population risk nonincrease가 증명된 것은 아니다. Eta0/local만은 모든 입력에서 같은 policy라는 별도의 algebraic identity가 성립한다.

### 5.3 왜 D=0만으로 training importance를 없앨 수 없는가

현재 action의 permission을 바꿔도 선택이 달라지지 않는 action은 직접 utility 민감도 D가0일 수 있다. 그러나 그 action이 root-max conformity score나 calibration order statistic을 정하면 q를 통해 다른 lower bound에 영향을 줄 수 있다. 실제 calibration binding 사례에서 그런 경로를 확인했다. 이 존재 사실이 이번 성능 차이의 주원인임을 입증하는 perturbation 실험은 하지 않았다.

따라서 다음 접근은 proxy를 더 복잡하게 만들기 전에 target의 안정성과 관측 가능성을 검증해야 한다. Calibration과 downstream decision을 함께 학습하는 방향은 이미 선행연구가 있으므로 방법론 자체의 신규성을 선언하지 않는다. 이번 g는 정확한 influence function이나 unbiased quantile gradient가 아니다.

근거: preplan/results/results.json, training_contract_checks.json, importance_signal.json, calibration_binding_diagnostics.json, REPLAY.json, verification/cross_review_preplan_by_physical.json.

## 6. TwinResolve: 선택 경로에 맞춘 calibration과 target

### 6.1 새로 맞춘 계산 구조

Action A128, terminal/pilot B48, calibration D16, 첫-query C64로 데이터를 분리했다. B64에서 D16을 떼었으므로 v0.6과의 차이는 순수 알고리즘 효과가 아니다. v0.7 내부의 arm은 같은 분할, 52개 observed feature, HGB130회 학습, query/action budget을 공유한다.

Calibrator의 target은 frozen terminal이 argmax로 선택한 후속 조회의 signed actual return이다. 실제로 가장 좋은 조회의 실현 return을 label로 고르지 않는다. Affine/context 보정은 terminal ranking을 유지하고 stop 판단만 바꾼다. 그 stop policy에 맞춰 C의 첫 target을 G1+후속 signed return으로 다시 구성했다. 음수 continuation도 보존했다.

Residual arm은 같은 frozen B pilot을 fitting과 inference 모두에서 사용했다. Lambda0/0.5/1은 사전 고정이고, 0.5 arm은 두 C head를 호출해 계산량이 더 든다. Forced-exact 두 정책은 calibrator를 우회하므로 저장된 모든 계획이 정확히 같아야 하며 실제로 같았다.

### 6.2 Historical 결과

| 정책 | 가격0 objective | 가격0 조회 수 | 가격5 objective | 가격5 조회 수 |
|---|---:|---:|---:|---:|
| no_query | 8.93527354 | 0.0000 | 17.25808977 | 0.0000 |
| raw_immediate | 8.92839700 | 1.9271 | 17.25562880 | 1.9896 |
| raw_rollout | 8.93003315 | 1.8177 | 17.25585134 | 1.9323 |
| affine_rollout | 8.92943032 | 1.6979 | 17.25673057 | 1.7135 |
| context_immediate | 8.92922668 | 1.6146 | 17.25595981 | 1.5677 |
| context_rollout | 8.92995740 | 1.5990 | 17.25641774 | 1.5417 |
| context_residual_half | 8.92935144 | 1.5729 | 17.25523236 | 1.5573 |
| context_residual_rollout | 8.92916649 | 1.6146 | 17.26021463 | 1.5260 |

가격0은 session당 unmet kWh, 가격5는 unmet+5×cost이며 값이 작을수록 좋다. 5는 비용 교환계수이며 조회 비용이 아니다. 같은 historical panel64개 안에서 3개 seed를 평균하고 paired panel bootstrap을 계산했다. 가격마다11개 비교를 조정한22개 interval 모두0을 포함했다.

Context calibration은 조회 횟수를 줄였지만 objective 우월성이 확인되지 않았다. D16 root-held-out 진단에서 context MSE는 가격0 평균0.468856, 가격5 평균0.244166으로 단순 constant의0.376399/0.199292보다 나빴다. Bias가 줄거나 조회 횟수가 줄었다는 사실을 calibrated utility 또는 정책 이익으로 바꾸지 않는다.

기존에 노출된 historical panel은 독립 새 cohort가 아니다. Price별 multiplicity 조정과 여러 모델 seed는 이 한계를 없애지 못한다. 필요한 정확한 simulation_calibration.csv는 접근한 자료에서 복구하지 못했으며, metadata 검색의 무결과를 파일 부재의 증명으로 취급하지 않았다. 새로운 action-conditioned source와 재생 가능한 generator가 확보되기 전에는 fresh-cohort confirmation을 선언하지 않는다.

근거: twinresolve/results/results.json, protocol_frozen.json, first_training_17/43/97.npz, plans_and_metrics.npz, QA.json, SOURCE_RECOVERY_V07.json, verification/cross_review_twin_by_mapscale.json.

## 7. 연구적 기여 후보와 남은 gap

| 방향 | 기존에 알려진 요소 | 이번에 구체화한 기여 후보 | 아직 필요한 증거 |
|---|---|---|---|
| Physical-Causal | Convex projection, QP layers, IIT/DAS | source에 맞는 correction 계약과 완전한 factorial, 실패하는 native alignment의 분해 | 새 분포의 tail-aware 확인, 실제 데이터, native identity 회복 |
| MAPSCALE | Histogram boosting, sample weighting, F1 utility/oracle | original-ID coalescing과 bin/leaf 교란의 분리, nested headroom으로 학습 중단 결정 | 현실 영상에서 같은 병목과 수정 이익, observable multiwarp의 실효성 |
| PrePlan | Conformal training, decision-focused calibration | 전체 held-fold label 제외와 intensity-matched direct/calibration allocation 비교 | 학습 가능한 안정적 importance signal, strong baseline 대비 실질 이익 |
| TwinResolve | Batch value estimation, selected-value bias, residual fitting | signed selected-path calibration과 실제 후속 policy에 맞춘 첫 target | 독립 calibration/source cohort, 단순 policy 대비 utility/compute 개선 |

World Mechanics가 요구한 내부 표현 검증, 오류 진단, 연구 인프라와 clean experiment에 연결되는 실행 증거는 늘었다. 특히 성능 손실을 숨기지 않고 모델 내부와 출력 보정을 구분하는 진단은 연구 능력을 설명하는 근거다. 그러나 foundation model의 신뢰할 수 있는 causal representation을 확보했다는 gap까지 메운 것은 아니다. 검증된 bounded scope를 넘어서는 성과는 주장하지 않는다.

## 8. 다음 실행의 우선순위와 중단 조건

| 우선순위 | 다음 최소 작업 | 성공 판단 | 중단/보류 조건 |
|---|---|---|---|
| 1 | Physical cap의 새 confirmation을 사전 고정. HGB, radial0.20, joint0.20 유지 | 평균 response/factual와 미리 정한 tail 기준을 함께 만족 | P99/심각 오류가 악화하거나 joint가 계산비용을 정당화하지 못함 |
| 2 | MAPSCALE stress에서 appearance 변화와 alignment 오류를 분리하고 단순 current/fallback 대조 추가 | 순수 alignment 조건에서 같은 비용의 강한 기준보다 실제 수정 이익 | Oracle만 좋아지고 단순 baseline보다 낮거나 appearance 교란이 남음 |
| 3 | PrePlan 중요도 target의 fold 간 안정성과 단순 predictor의 식별 가능성 진단 | 별도 OOF에서 단순 action mean보다 일관된 예측 신호 | 신호 없이 network 크기나 hyperparameter search만 확대해야 하는 경우 |
| 4 | TwinResolve 원래 action-conditioned source 복구와 새 calibration panel 확보 | Role 분리, calibration의 단순 baseline 개선, fresh policy utility | 같은 historical64에 반복 튜닝하거나 source 대응을 검증할 수 없는 경우 |
| 별도 진입 gate | Physical blind pair의 state-transition-aware fixed probing | 같은 energy/time budget에서 response 정보가 실제로 증가 | admissible probe가 두 상태를 분리하지 못하거나 transition 구현 미검증 |

위 표는 후속 설계이며 이미 실행된 실험으로 세지 않는다. 현재 test 결과를 다시 독립 검증이라고 부르는 재사용을 하지 않는다. 후속 개발에서 이 데이터를 쓰면 development evidence로 명시하고 평가용 root를 새로 분리해야 한다.

## 9. 문헌 근거와 자료 위치

구현 결과는 위에 지정한 원시 파일과 independent replay로 뒷받침한다. 선행연구와 novelty boundary의 상세 표는 SOURCES_AND_CLAIM_BOUNDARIES_KO.md에 있다.

- [OptNet, ICML2017](https://proceedings.mlr.press/v70/amos17a.html)
- [Interchange Intervention Training, ICML2022](https://proceedings.mlr.press/v162/geiger22a.html)
- [Distributed Alignment Search, CLeaR2024](https://proceedings.mlr.press/v236/geiger24a.html)
- [scikit-learn1.8 HGB 공식 문서](https://scikit-learn.org/1.8/modules/ensemble.html)
- [F-Measure Maximizers, JMLR2014](https://www.jmlr.org/papers/v15/waegeman14a.html)
- [End-to-End Conformal Calibration, TMLR2025](https://arxiv.org/abs/2409.20534)
- [Conformal Risk Minimization with Variance Reduction, UAI2026](https://proceedings.mlr.press/v337/noorani26a.html)
- [Tree-Based Batch Mode Reinforcement Learning, JMLR2005](https://www.jmlr.org/beta/papers/v6/ernst05a.html)

전체 패키지에는 baseline_reference, 실험 코드와 protocol, 원시 데이터, 저장 모델, 결과, 최초 실패 기록, 교차 검토, SHA-256 manifest가 있다. 메인 결과와 초기 실패/수정본을 구별해서 보존했다. 다운로드용 독립 보고서와 complete ZIP은 같은 최종 내용을 담는다.
