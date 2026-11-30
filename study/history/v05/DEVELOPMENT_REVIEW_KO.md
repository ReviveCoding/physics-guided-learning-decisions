# World Mechanics 관련 프로젝트 발전 v0.5

2026-11-24

## 1. 실행 결과와 채택 판단

네 프로젝트의 개선 방향을 실제 코드와 비교 실험으로 발전시켰다. 기존 v0.4는 동결한 채 별도 버전에서 실행했다. 앞선 분석에서 확인한 구조·비교 조건·평가 논리의 문제를 수정했다.

| 프로젝트 | 실제로 발전시킨 부분 | 확인된 결과 | 현재 판단 |
|---|---|---|---|
| Physical-Causal | 반응/공통 모드 분리, factual recovery, 출력 제한을 지키는 shared shift | 반응 보존 계약 개선. HGB 대비 반응 오차 감소는 관측했지만 factual 보호 실패 | 성능 기준선 유지. 개선된 출력 계약은 보존 |
| MAPSCALE | 동일 threshold 기회, root 표본 설계, nonlinear residual과 direct-posterior 통제 | Synthetic test에서 강한 비교군 대비 작은 추가 F1 이득. 손상 augmentation은 오히려 악화 | Original-history residual을 제한된 후속 연구 후보로 보존 |
| TwinResolve | 첫 조회 후 관측에 반응하는 두 단계 가치 학습, nested root exclusion, exact-two 통제 | 구조·접근 제한 검증 완료. 같은 용량의 depth1 대비 성능 우위 미확인 | 기준선 유지 |
| PrePlan | 조건부 상위 꼬리 보정, 교차적합 boundary weighting, 새 calibration/LTT | Covariance 대비 작은 진행 거리 개선. HGB와 무가중 quantile 대비 고유 이득 미확인 | 기준선 유지 |

MAPSCALE의 위험 상한은 고정된 3,000개 guard index/occlusion 조건 설계의 평균 기대 loss에 한정된다. 임의의 미래 분포나 실제 영상에 대한 안전 인증으로 확대하지 않는다. 자세한 교정은 4절과 mapscale/correction/CORRECTION_KO.md에 있다.

## 2. 공통 구현 원칙

각 변경에 대한 대조군과 판단 기준을 먼저 고정했다. Physical-Causal, MAPSCALE, PrePlan에는 새로운 synthetic namespace를 사용했다. TwinResolve는 필요한 원본 calibration 자료가 없어 historical support cohort를 사용하는 범위를 유지했다.

Substantive candidate와 단순 기준선을 같은 평가 root 위에서 비교했다. Pixel, 한 root의 증강 variant, 반복 미래, 모델 seed를 독립 root처럼 세지 않았다. 결과가 실패한 실험과 교정 전 자료도 보존했다. 모델이나 정책을 test 결과에 맞춰 다시 고르지 않았다.

새 결과가 논문 수준 성과 또는 실세계 성과를 자동으로 입증하는 것은 아니다. 이 버전의 synthetic pilot과 기존 프로젝트의 검증된 성과는 별개의 증거다.

## 3. Physical-Causal

### 3.1 구조를 어떻게 바꿨는가

관측 이력 H로 예측하는 HGB 위에 4-output residual을 두되, 8 A와 32 A endpoint의 차이를 바꾸는 성분과 그 차이를 보존하는 성분을 직교 기저로 분리했다. 두 성분은 별도 branch를 사용한다. Factual recovery에서 response branch 전체를 동결하므로 공유 encoder를 통한 우회 변화도 없다.

비교군은 HGB frozen, 동일한 전체 2,560 supervised root를 학습한 HGB all-labels, pointwise residual, paired stage1, unrestricted factual recovery, null-only factual recovery다. 주요 잔차 대조군은 같은 612-parameter 구조, 초기화, 총 200 epochs를 사용한다. Stage1은 120 epochs인 ablation으로 별도 구분한다.

### 3.2 최초 실험과 실패 원인

| 최초 test 지표 | HGB all-labels | Null recovery |
|---|---:|---:|
| A/B response MAE | 2.033343 A | 1.943327 A |
| 후보 − HGB | 기준 | -0.090016 A |
| Paired 95% CI | 기준 | [-0.153402, -0.025666] A |

그러나 사전에 정한 calibration factual guard의 최대 upper는 +0.270243 A로 한도 +0.1 A를 넘었다. 따라서 test에서 response 개선을 관측했어도 active policy는 HGB로 유지했다. 평균 하나만 보호하지 않고 5개 stratum ×4개 command의 20개 cell을 확인했다. 이 guard의 bootstrap은 근사적인 sampling 평가이며 distribution-free 유한 표본 안전 인증은 아니다.

구조 검사에서는 clipping 전 반응 차이 보존 오차가 7.11e-15 A였지만, 두 endpoint에 독립적으로 clipping을 적용한 뒤에는 차이가 최대 0.554856 A 바뀌었다. 선형 null-space 제약이 후처리의 비선형성까지 통제하지는 못한 것이다.

### 3.3 발견한 문제에 대한 보완

기존 학습 weights는 동결하고, stage1의 clipped endpoint에 같은 shift를 더하도록 보완했다. 허용 shift는 다음 두 구간의 교집합이다.

\[
[ -b_8,\;8-b_8]\cap[-b_{32},\;32-b_{32}].
\]

0 shift가 항상 가능하므로 교집합이 비어 있지 않다. 두 출력은 각각의 범위를 지키면서 차이는 그대로 유지한다. 새로운 calibration/test namespace에서 최대 endpoint 차이 보존 오차는 1.07e-14 A였고, 학습 범위보다 훨씬 큰 shift를 넣은 계약 검사도 통과했다.

| 보완 test 지표 | HGB all-labels | Bounded projection 후보 |
|---|---:|---:|
| A/B response MAE | 1.872675 A | 1.788162 A |
| 후보 − HGB | 기준 | -0.084513 A |
| Paired 95% CI | 기준 | [-0.145884, -0.021736] A |

이 response는 구조적으로 stage1의 response와 같다. 따라서 HGB 대비 이득을 새 projection이 만들어 낸 response 개선이라고 귀속하지 않는다. Projection이 확인한 것은 반응 보존과 출력 범위의 양립이다.

보완의 calibration response CI는 [-0.105340, +0.054564] A로 채택 기준을 통과하지 못했고, factual upper도 +0.285550 A로 실패했다. 보완의 추론 제약을 학습 loss 안에 반영한 새로운 방법까지 실행한 것은 아니다.

### 3.4 관측 가능성의 한계

256개의 blind root에서는 두 세계의 관측 H가 완전히 같고 32 A 정답은 다르다. 두 세계가 같은 가중치일 때 어떤 동일 입력 예측기도 평균 MAE가 두 정답 간격의 절반보다 작을 수 없다. 이 실험의 평균 하한은 3.887733 A였다.

실제 HGB MAE는 12.644305 A이므로 현재 오류 전체를 이 하한으로 설명하지 않는다. 일부는 정보 부족의 문제지만 모델 적합성·분포 차이에 관한 추가 오차도 남아 있다. 단순히 더 복잡한 residual을 넣는 것만으로 관측 불가능한 두 세계를 구별할 수는 없다.

Native model 내부의 causal abstraction, IIT 또는 white-box representation improvement는 이번에 실행하지 않았다. [IIT 선행연구](https://proceedings.mlr.press/v162/geiger22a.html)의 목표와 외부 output residual을 구분한다.

근거: physical_causal/results, projection_supplement, METHOD_KO.md, RESULTS_KO.md 및 verification/PC_INDEPENDENT_REVIEW_KO.md.

## 4. MAPSCALE

### 4.1 비교 구조를 어떻게 바꿨는가

Mixing만 threshold를 조정할 수 있었던 비교 문제를 해결했다. Current-only, joint, fixed mix, current residual, temporal residual, direct posterior에 모두 threshold 0.40/0.45/0.50/0.55/0.60의 기회를 제공했다. Risk reference는 current 0.5로 고정했다.

잔차 및 direct 비교는 40-tree, 7-leaf budget을 사용한다. Root에서 희귀 disagreement를 우선 표집하고, 선택된 root 안에서도 pixel inclusion probability를 기록했다. 확률이 0인 stratum을 만들지 않았으며, 실제 표본 설계에 대한 역확률 weight를 사용했다. 정규화된 모델 fit이나 증강 loss 전체가 자연분포 위험의 unbiased estimator라는 주장은 하지 않는다.

80개 expert root, 250개 training proposal root, 100개 development, 3,000개 guard, 200개 test를 분리했다. 실제 residual training에는 189개 proposal root가 포함됐다. Training seed는 17 하나다.

### 4.2 확인된 성능

| Test 방법 | Root macro F1 |
|---|---:|
| Fixed current 0.5 | 0.977450 |
| Threshold를 조정한 current | 0.980187 |
| Current-only residual | 0.981843 |
| Original-history temporal residual | 0.996717 |
| Augmented temporal residual | 0.996548 |
| Augmented direct posterior | 0.996317 |

| 비교 | F1 차이 | Descriptive 95% CI |
|---|---:|---|
| 같은 augmented 자료의 temporal residual − current residual | +0.014706 | [+0.013168, +0.016291] |
| 같은 augmented 자료의 residual − direct posterior | +0.000231 | [+0.000090, +0.000380] |
| Augmented residual − original residual | -0.000169 | [-0.000281, -0.000068] |
| Development에서 고른 best residual − best simple | +0.000400 | [+0.000227, +0.000577] |

모든 비교는 동일한 200개 test root를 사용했다. F1 차이 +0.000400은 0.0400 percentage points다. 이를 0.04% 상대 개선으로 바꾸지 않는다. 손상 augmentation은 이 실험에서 이득이 없어 채택하지 않았다.

Original-only direct posterior 대조군과 동일 label budget의 uniform sampler 대조군은 실행하지 않았다. 따라서 선택된 original residual의 이득을 residual parameterization 또는 root enrichment 각각의 고유 기여로 완전히 분해할 수는 없다. Same-augmented residual/direct 비교에서 확인한 작은 이득은 별도로 구분한다.

### 4.3 위험 상한과 정확한 범위

선택된 original residual의 threshold는 0.6이다. Development 선택을 동결한 뒤 고정 3,000-root guard를 한 번 평가했다. 두 loss에 전체 δ=0.05를 나누어 각각 0.025를 사용했다.

| Guard loss | 평균 | Upper bound | 한도 |
|---|---:|---:|---:|
| Lost-TP fraction | 0.0001803 | 0.0018260 | 0.0100000 |
| Added-FP fraction | 0.0001665 | 0.0017903 | 0.0020000 |

분모는 각각 실제 positive 및 negative label 수에 기반하며 baseline TP 수로 바꾸지 않았다. V0.4와는 guard 표본 수 및 confidence allocation도 다르므로, 이전 실패에서 이번 통과로 바뀐 사실을 알고리즘 하나의 효과로 설명하지 않는다.

독립 검토에서 generator의 occluder 위치가 root index에도 의존함을 확인했다. Root는 독립적이어도 단순한 iid five-regime draws는 아니다. 계산된 KL bound는 3,000개 고정 index/occlusion 조건의 평균 기대 loss에 관한 것이다. 200-root test 조건이나 미래의 임의 index/occlusion 분포에 대한 population-risk 인증은 NOT VERIFIED다. Bootstrap CI도 descriptive 범위를 유지한다.

### 4.4 발견하고 교정한 진단 오류

과거 프레임을 오른쪽으로 13 pixels 이동시킨 variant에서 geometry label이 원래 shift를 사용했다. 변형 뒤 필요한 shift는 d−13+k×64인데, 실제 d와 estimator의 [-3,3] 범위에서는 정합 가능한 값이 없다.

| 항목 | 최초 | 교정 |
|---|---:|---:|
| Rolled sampled units | 74,995 | 74,995 |
| Geometry-valid label | 6,637 | 0 |

이 auxiliary label은 최종 policy에 사용되지 않았다. 원래 sampler도 변형 전 자료만 사용하므로 sampling probability와 residual 학습은 영향을 받지 않는다. Corrected diagnostic labels와 auxiliary head만 별도로 생성했고, 그 시점의 25개 main artifact hash가 그대로임을 확인했다. 이후 현재 보고서 4개에 교정 자료 연결 문구만 추가했다. Code/model/numeric artifacts 21개는 계속 동일하며, 실제 최초 보고서 4개와 원래 labels·auxiliary head도 보존했다.

독립 검토자는 새로운 auxiliary head도 별도 weighted normal equation으로 확인했다. 최대 차이는 1.03e-12였다. 정책 성능이 유지된다는 사실과 진단 라벨이 처음부터 정확했다는 주장은 구분한다.

### 4.5 지역 단위 보완

전체 finite menu의 oracle headroom이 남아 있다는 사실을 단일 지역 정책의 기회로 바로 해석하지 않았다. 별도로 새 200개 training root를 생성해, 관측 score uncertainty로 root당 하나의 8-connected region을 제안하는 구현을 실행했다. Action은 기존 0.60 threshold 유지, 그 영역 내부만 0.45로 변경, 그 영역 내부만 0.75로 변경하는 세 가지로 고정했다.

정답을 아는 oracle이 이 실제 menu에서 얻는 평균 F1 이득은 +0.00019707로, 사전 최소 +0.0005에 못 미쳤다. Nontrivial menu는 173개 root에 있었고 oracle 이익이 가능한 root는 87개였다. Foreground가 없는 한 root의 F1은 기존 정의대로 undefined여서 F1 평균의 분모는 199/200이다.

사전 gate에 따라 utility learner, 추가 development, guard, test는 생성하지 않고 STOP했다. 이 값은 해당 200개 학습 root와 고정 menu의 낙관적 관측 이득이지, 모든 지역 설계나 모집단의 최대 개선 가능성에 대한 수학적 상한은 아니다. 최소 0.0005는 사전 개발 우선순위 기준이며 연구 불가능성을 판정하는 보편적 기준도 아니다.

실제 mask의 연결성, 영역 밖 불변, root F1 delta와 stop 결정을 재생한 오차는 0이다. 결과는 mapscale/region_supplement에 보존했다.

근거: mapscale/results, correction/CORRECTION_KO.md, CORRECTION_QA.json 및 verification/MAPSCALE_INDEPENDENT_REVIEW_KO.md. F1의 point loss와 전체 의사결정 구조가 다르다는 배경은 [Waegeman et al.](https://www.jmlr.org/papers/v15/waegeman14a.html)을 참조했다. 이번 구현에 Bayes optimality를 주장하지 않는다.

## 5. TwinResolve

### 5.1 새로 구현한 정책

첫 조회를 평가할 때 당장 얻는 효과에, 그 조회 결과를 받은 뒤 선택할 수 있는 두 번째 조회의 예측 가치를 더했다. 첫 조회 후에는 실제 구매한 view를 반영해 두 번째 조회를 다시 결정한다.

Continuation target은 root-excluded teacher의 예측값 중 최대다. 미래 실제 outcome의 최대를 label로 사용하지 않는다. 이를 위해 query train 128개 root를 두 outer fold로 나누고, teacher 안의 action label도 다시 교차적합했다.

Depth1과 conditional 정책은 같은 130-iteration first head와 공통 130-iteration terminal head를 쓴다. 같은 root 안에서 continuation을 섞은 대조군, 사전 고정 static pair, 두 조회를 반드시 수행하는 exact-two 대조도 구현했다.

### 5.2 실제 결과

평가는 기존 64개 support panel의 B future means를 사용했다. 같은 panel에서 미래를 반복했다고 새 support cohort가 되지는 않는다. 세 seed를 panel별로 먼저 평균하고 64개 panel을 bootstrap했다.

| Price 0 비교 | Unmet 차이 kWh/session | Paired 95% CI |
|---|---:|---|
| Conditional − capacity-matched depth1 | +0.001438 | [-0.001612, +0.004561] |
| Conditional exact-two − depth1 exact-two | +0.001310 | [-0.001738, +0.004426] |
| Conditional − static pair | +0.000856 | [-0.003866, +0.005725] |
| Conditional − permuted continuation | -0.002033 | [-0.005475, +0.001412] |

Unmet는 작을수록 좋다. 모든 주요 비교에서 개선 근거를 확보하지 못했다. Price 5 보조 분석도 같은 결론이다. 결과가 좋은 가격이나 정책만 선택하지 않았다.

At-most-two 조건에서 평균 조회 수는 depth1 1.9375, conditional 1.96875, static pair 1.72396회/panel이었다. Exact-two 비교에서는 실제 조회 수가 모두 2회다. Static pair는 query model 평가 row가 128개이고 adaptive 방식은 약 30개이므로 전체 계산량 동등성을 주장하지 않는다.

### 5.3 남은 논리적 한계

Teacher는 64-root와 root당 네 개 first-state를 사용하지만 최종 terminal learner는 128-root와 16개 state를 사용한다. Final action backbone도 256-root 학습 모델이다. 이 차이는 완전히 동일한 Bellman operator를 구현한 것과 다르다. 예측값의 최대화 편향도 남아 있다.

원본 operational benefit에는 조회에 따른 실제 적응·제어 결과가 포함된다. 순수 EVSI로 부르지 않는다. Price는 전력 비용의 tradeoff 계수이며 조회 자체의 금전 비용은 측정하지 않았다.

3,072개 plan의 결과 재생 오차는 0이었다. 구매하지 않은 view를 크게 변조해도 같은 경로의 정책 결과는 변하지 않았고, query/action budget과 exact-two 계약을 통과했다. 구현의 정확성은 확인했지만 성능 우위와 독립 확인 cohort는 확보하지 못했다.

관련 계열은 [fitted Q iteration](https://www.jmlr.org/beta/papers/v6/ernst05a.html)과 [active acquisition](https://proceedings.mlr.press/v258/li25h.html)이다. 이번 구현을 새로운 보편적 알고리즘으로 주장하지 않는다.

근거: twinresolve/results, QA.json, METHOD_KO.md, RESULTS_KO.md 및 verification/TWIN_INDEPENDENT_DESIGN_REVIEW_KO.md.

## 6. PrePlan

### 6.1 새 목적함수와 검증 순서

기존 trajectory forecaster와 covariance geometry를 동결하고, predicted center와 실제 minimum clearance의 차이에 대한 상위 분위수 보정기를 추가했다. 경계 부근을 강조하는 weight는 학습 내부 교차적합으로 만들었다. 각 held root의 정답은 그 root의 weight를 만드는 fit·pilot calibration에서 제외했다.

같은 feature, 새 학습 root, 80 iterations와 nine-leaf budget을 쓰는 mean correction, unweighted quantile, boundary-weighted quantile을 비교했다. 기존 frozen HGB와 covariance는 새 1,024-root 보정기와 label budget이 같지 않으므로, 가중치의 고유 효과는 같은 새 자료를 쓴 unweighted quantile과의 비교에서 판단한다.

학습 1,024, development 512, calibration 512, guard 2,048, test 2,048, 별도 미래 진단 64 root로 총 6,208개의 새 root를 사용했다. Development는 미리 정한 설정의 진단에만 사용했다.

### 6.2 결과

| Weighted quantile 비교군 | 진행 거리 차이 | Paired 95% CI |
|---|---:|---|
| Frozen covariance | +0.043945m | [+0.011719, +0.082031] |
| Frozen HGB geometric | +0.041016m | [-0.020508, +0.102539] |
| 같은 자료의 mean correction | +0.061523m | [+0.020508, +0.108398] |
| 같은 자료의 unweighted quantile | +0.014648m | [-0.023438, +0.055664] |

가중 방법은 covariance와 mean correction 대비 작은 이득을 보였지만, 강한 HGB와 unweighted quantile 대비 고유 이득은 확인하지 못했다. 단순 quantile을 넘는 weighting의 가치가 입증되지 않았으므로 채택 상태는 KEEP_BASELINE이다.

### 6.3 위험 검증과 같은 오류의 해석

새 guard 2,048개 root에서 고정된 다섯 정책에 전체 δ=0.05, 정책당 0.01의 Bonferroni 기준을 적용했다. 모든 정책이 허용 unsafe risk 1%를 통과했고, weighted 정책의 one-sided 동시 상한은 0.489641%였다. Guard가 weighted 정책을 선택한 뒤 test를 생성했다.

Test에서 weighted와 covariance의 unsafe는 각각 1/2,048이었다. 동일한 rare-event indicator의 bootstrap CI [0,0]은 모집단 위험의 동일성을 증명하지 않는다. 별도의 보수적 exact risk-difference upper는 covariance 대비 +0.002475다. 모집단 위험 무증가는 NOT VERIFIED로 남긴다.

조건부 분위수 뒤 새 calibration을 하는 구조는 [conformalized quantile regression](https://proceedings.neurips.cc/paper_files/paper/2019/hash/5103c3584b063c431bd1268e9b5e76fb-Abstract.html)과 관련되고, 정책 위험의 family 검정은 [Learn then Test](https://arxiv.org/html/2110.01052v5)를 따른다. Marginal all-action coverage와 선택된 action의 위험은 서로 다른 계약이다.

### 6.4 미래 반복 진단

별도 64개 root에서 원본 generator의 exact replay를 확인하고 root마다 32개의 미래를 반복했다. 256개 root-action 중 8개에서는 미래 draw에 따라 안전 여부가 달라졌다.

이 진단은 실제 latent state Z와 observed history H가 고정된 P(Y|Z,H)에 관한 것이다. H만 주어졌을 때의 전체 P(Y|H)를 추정하지 않는다. 반복 미래를 독립 guard 표본 2,048개로 추가하는 식으로 표본 수를 부풀리지 않았다. 실제 안전 범위도 4개 직선 action과 3초 discrete trajectory에 한정된다.

근거: preplan/results, QA.json, RESULTS_KO.md 및 verification/PREPLAN_INDEPENDENT_REVIEW_KO.md.

## 7. World Mechanics JD 관점의 진전과 남은 gap

Research Scientist 직무의 기술 책임과 이번 연구에서 확인한 증거의 관계를 정리했다.

| JD 책임 | 이번에 강화한 실제 증거 | 아직 확인되지 않은 부분 |
|---|---|---|
| Find, test, validate physical representations | 반응 보존 실패와 관측 불가능성의 명시적 검사 | Native 내부 representation의 causal fidelity |
| White-box failure diagnostics | 출력 제약의 실패 원인, 변형된 geometry label의 오류, risk target의 범위 분리 | 내부 circuit·activation 기반 failure localization |
| Interpretability-informed training loop | Paired objective와 제약된 recovery의 비교, 실패 gate에 따른 baseline 유지 | 발견한 native mechanism을 foundation-model 학습으로 환류 |
| Multimodal/physical data | Synthetic temporal observations, simulator query, trajectory uncertainty의 실행 가능한 비교 | 실제 산업·영상·robotics 데이터로의 전이 |
| Empirical rigor and research infrastructure | Freeze, root exclusion, independent replay, failure preservation, 실제 budget 통제 | 외부 재현, 새로운 cohort, 독립적인 publication-level novelty |

실험·평가 실행력과 오류 진단은 구체적으로 강화됐다. 이 결과만으로 mechanistic interpretability 또는 physical foundation-model 연구 경험의 gap이 모두 채워졌다고 말할 수는 없다.

## 8. 다음 개발의 우선순위

MAPSCALE은 확인된 nonlinear temporal 후보를 유지하고, same-original-data direct posterior와 uniform sampling ablation으로 효과의 원인을 분리하는 것이 우선이다. Risk target도 명시적인 iid 장면 생성 또는 고정 조건 분포로 다시 정의해야 한다. 현재 검증한 분포보다 넓은 배포 주장은 먼저 하지 않는다.

Physical-Causal은 bounded projection을 학습 목적에 포함했을 때 factual 보호와 response를 동시에 만족할 수 있는지가 다음 질문이다. Observability가 부족한 경우 필요한 추가 관측을 실제 비용과 함께 정의해야 한다. 이번 output 구조만으로 native interpretability 단계가 끝났다고 취급하지 않는다.

TwinResolve는 더 큰 lookahead head를 추가하기 전에 정확한 simulator calibration과 새 support cohort, teacher/final operator의 정합성을 확보해야 한다. PrePlan은 weighted 방법을 채택하기 전에 unweighted quantile 대비 안정적인 incremental utility와 위험 차이를 확인해야 한다.

이 항목들은 후속 가설이다. 이번 버전에서 완료한 구현·실험에 포함되지 않은 일을 완료 성과로 적지 않았다.

## 9. 보존과 전달물

기존 v0.4의 242개 파일과 패키지에 포함한 복사본을 각각 hash로 확인했다. 원래 코드, 수치와 프로젝트 귀속은 이 작업의 수정 대상이 아니었다.

패키지에는 실행 코드, frozen protocol, 학습 모델, root-level arrays, 실제 결과, 최초 실패와 교정 자료, 독립 검토와 재생 명령을 포함했다. 교정 내역은 QA_AND_CORRECTIONS_KO.md를 먼저 읽으면 된다. 선행연구와 novelty 범위는 SOURCES_AND_CLAIM_BOUNDARIES_KO.md에 정리했다.
