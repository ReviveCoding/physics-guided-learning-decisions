# World Mechanics v0.12: 개선 적용 및 최종 검증

작성일: 2026년 11월 26일, America/New_York.

## 1. 실행 결과

이전 분석에서 정한 Physical-Causal, MAPSCALE, PrePlan, TwinResolve의 개선안을 실제 코드에 적용하고, 별도의 새 simulation roots에서 학습·평가·실행 검증을 마쳤다. 네 프로젝트의 구현 및 데이터 무결성 QA는 모두 PASS다. 새 후보 중 사전에 고정한 모든 채택 기준을 충족한 후보는 없었다. 기존 v0.11 결과와 채택 상태를 유지한다.

이번 작업의 성과는 교차 조건, 비교군, 목적함수, 제약, 실제 실행 경로를 더 정확하게 구현하고 검증한 데 있다. 일부 수치 개선을 전체 우월성으로 확대하지 않는다. 특히 평균 개선과 조건별 보존, 모델 계산의 일관성과 정책의 통계적 우월성, 학습 제약과 실제 선택 행동의 안전성을 따로 판단했다.

| 연구 항목 | 실제 적용한 핵심 변경 | 확인한 결과 | 채택을 막은 결과 | 최종 상태 |
|---|---|---|---|---|
| Physical-Causal native | p·history·noise의 2×2×2 교차, discovery identity를 맞춘 보간 대조군 | 기존 weighted 개입의 여러 effect 비교 개선, identity 기준 충족 | output interpolation 대비 최소 0.02 A 우월성의 보정 상한 실패 | 기존 native 결과 유지 |
| Physical-Causal external | raw HGB를 중심으로 한 정확한 cap 교집합 projection, 새 target에 맞춘 root policy | cap 0.20 A 준수, response·MSE 기준 통과 | tail 차이 상한 0.536751 pp가 0.5 pp 한도 초과 | 새 후보 미채택 |
| MAPSCALE | 밝기와 periodic pattern의 교차, matched full19 및 invariant18 학습 | 8개 ID 조건 mixture의 frozen v11 대비 +8.905431 pp, primary routing의 밝기 일관성 | clean 보존 실패와 OOD clean 두 조건의 추가 개선 부재 | 기존 v11 및 repair 유지 |
| PrePlan | 84D에서 80D로 정확한 재매개변수화, 목적함수와 temperature의 2×2 실험 | 동등성·gradient 검증, 일부 hard progress 증가, soft constraint 준수 | paired new unsafe 발생 및 changed-support headroom 부족 | 기존 정책 유지 |
| TwinResolve | D1=B×D0 목표, matched D0/D1 및 hurdle, 상수 정책 비교, 구조적 early-stop | target·계산량 항등식과 실제 실행 경로 일치 | always no-query를 포함한 동시 비교 기준 실패; 구조적 exit 0건 | 기존 정책 유지 |

근거: 각 모듈의 results.json, 고정 protocol, FINAL_QA 또는 INDEPENDENT_QA. 전체 수치와 조건별 결과는 아래 부록에 원문 그대로 포함했다. 모든 새로운 결과는 연구용 생성 데이터에 관한 결과이며 실제 운영 성과로 표시하지 않았다.

## 2. 보존과 변경 범위

기존 frozen/과 project_methods_v11/의 4,974개 파일, 2,086,085,561 bytes를 작업 전후 SHA256으로 비교했다. 누락, 내용 변경, 추가 파일 모두 0개였다. 이전 PASS 또는 NO_GO 판정도 수정하지 않았다. 검증된 기존 연구 성과는 변경하지 않았다.

각 모듈의 protocol, 모델·threshold 후보, root 역할, 실험 seed 계획과 실행 소스를 새 scientific draw 전에 고정했다. 결과를 본 뒤 실패 조건을 완화하거나 primary 후보를 바꾸지 않았다. 추가 분석과 독립 검수는 저장된 배열·모델을 사용했다. 이 검수는 새 독립 실험이나 새 학습으로 계산하지 않았다.

초기 오류는 최초본과 함께 보존했다. MAPSCALE의 fixture 길이 오류와 mixture 범위 수정은 첫 scientific draw 이전에 이루어졌다. Physical-Causal의 검수 JSON 직렬화와 finite-check 범위 보완은 실험 수치를 바꾸지 않았다. 자세한 최초 표현, 수정 내용, 영향 범위는 별도 QA 문서에 기록했다.

## 3. 실험 단위와 실제 계산

| 항목 | 새 독립 root 수 | 역할별 배분 | 새 학습·최적화 | 독립 confirmation |
|---|---:|---|---|---|
| Physical-Causal native | 1,728 | discovery 384 / dev 192 / cal 384 / confirm 768 | 새 encoder·adapter·direction fit 0 | 사전 지정 diagnostic 수행 |
| Physical-Causal external | 15,360 | train 5,120 / dev 1,280 / cal 2,560 / confirm 6,400 | root optimizer 1, 초기 classifier 1 | 사전 지정 diagnostic 수행 |
| MAPSCALE | 280 | train 80 / dev 40 / cal 60 / confirm 100 | HGB 2 | 수행 |
| PrePlan | 7,680 | 3 replicas 각각 train 1,024 / external cal 512 / eval 1,024 | 연구 HGB 72, residual heads 72, optimizer calls 120 | development gate 실패로 미수행 |
| TwinResolve | 448 | fit 256 / dev 192 | regressions 123, classifiers 16 | development gate 실패로 미수행 |

PrePlan의 별도 QA에는 HGB 6, residual heads 6, optimizer calls 6이 있으며 scaler fits는 18이다. Annealing의 optimizer stage 수와 독립 모델 수를 혼합하지 않았다. Physical external의 projection preflight SLSQP 8회는 policy fit이 아니다. Native의 strength matching 역시 새 encoder 학습이 아니다.

한 root의 여러 조건, checkpoint, action, pair와 future 반복은 독립 표본으로 세지 않는다. 프로젝트별 데이터 생성 과정과 추정 대상이 다르므로 전체 root 수를 합쳐 하나의 성과 신뢰구간이나 유효 표본 수로 사용하지 않았다. Physical external의 response 통계는 confirmation 입력 pool 6,400 중 A/B 2,560 roots를 실제 resampling 단위로 사용한다.

## 4. 결과가 바꾼 기술적 판단

### 4.1 Native: 단순 출력 보간을 넘는 기여를 아직 분리하지 못했다

Weighted 개입의 confirmation effect MAE는 2.741013147 A, output interpolation은 2.764414002 A다. 차이는 −0.023400855 A로 평균은 유리하지만 보정 upper는 −0.015322172 A다. 사전 기준인 upper < −0.02 A를 만족하지 못한다. 따라서 평균만 보고 우월성이나 고유한 내부 인과 메커니즘을 확정할 수 없다.

Discovery에서 같은 identity target에 strength를 맞춰도 새 조건과 command에서 actual distortion이 다시 같아지지는 않았다. Confirmation identity mean은 weighted 0.018703505 A, output interpolation 0.015226467 A다. 이번 결과는 단일 matched-strength 설정의 증거다. 전체 distortion-effect frontier에서의 우월성은 검증되지 않았다. 미래 연구에서는 discovery에서만 각 control의 전체 frontier를 고정하고, 새로운 latent dynamics·source 조건에서 비교하는 설계가 필요하다. 이는 후속 가설이며 이번에 추가 학습하거나 확인한 성과가 아니다.

근거: physical_causal/native/의 단계별 결과와 physical_causal/RESULTS_KO.md. 내부 표현의 인과적 해석은 고수준·저수준 개입의 대응을 요구한다는 점에서 causal abstraction 문헌을 참고했지만, 이 실험이 그 일반적 보장을 입증한 것은 아니다.[1]

### 4.2 External: cap의 기준점은 수정됐지만 희귀 tail 손상은 남았다

새 projection은 raw HGB를 중심으로 한 L∞ ball과 shape constraint의 교집합을 사용한다. Confirmation 12,800 histories 중 11,972개는 certificate를 확보했고, 828개는 교집합 infeasible로 raw 값을 그대로 반환했다. Numerical fallback은 0개였다. 최대 이동 0.20000000000000107 A는 부동소수점 허용 범위에서 cap 0.20 A와 일치한다.

Matched root policy의 raw 대비 response와 MSE는 개선됐지만 tail harm/avoid는 4/1 roots였다. Tail point difference는 +0.046875 pp이고 adjusted upper는 +0.536751 pp다. 같은 데이터의 frozen v11 root는 response MAE가 더 높았으나 tail harm/avoid가 3/8이었다. 따라서 새 target 정합성은 response 개선으로 연결되었지만 보호 지표까지 개선하지는 못했다.

다음 연구의 분리 과제는 관측 가능한 boundary slack·uncertainty와 paired harm의 관계다. Truth나 다른 world의 결과를 gate 입력으로 쓰면 안 된다. 위험 조건에서 raw로 돌아가는 정책을 새 학습 자료에서 설계하고, 독립 자료에서 risk difference를 검증해야 한다. 이 방향은 현재 tail 기준 실패에서 도출한 가설이다. 이번 데이터로 재선택한 정책을 confirmation 성공으로 포장하지 않았다.[2]

근거: physical_causal/external/confirmation.json, FINAL_QA.json, METADATA_SCOPE_CLARIFICATION.json.

### 4.3 MAPSCALE: 밝기는 gate의 단서이면서 repair 실패의 실제 설명 변수가 될 수 있다

같은 contrast field에 0.30 또는 0.55를 더한 paired views에서 labels와 raw probability를 유지했다. 평균 밝기를 제외한 18개 feature의 최대 차이는 2.22×10⁻¹⁶이고 primary invariant18의 3,000개 paired routing decisions 중 불일치는 0개였다. 반면 frozen v11은 3,000개, matched full19는 610개가 달랐다. 이는 지정한 additive brightness shift에 대한 routing의 안정성을 확인한 결과다.

그러나 frozen repair 자체의 출력도 밝기에 따라 바뀌었다. 같은 labels와 raw predictions라도 repair의 오류가 달라지면 raw와 repair 중 더 나은 선택도 달라진다. 따라서 평균 밝기를 무조건 불필요한 shortcut으로 취급하는 설계는 충분하지 않다. Router의 불변성이 segmentation의 불변성 또는 최적 선택의 불변성을 뜻하지 않는다. 이 차이는 REPAIR_BRIGHTNESS_DIAGNOSTIC.json의 저장 mask·target 재계산으로 확인했다.[3]

Invariant18의 8개 ID crossed cells mixture는 frozen v11 대비 +8.905431 pp, family-adjusted lower +7.803789 pp였다. 그러나 repair 대비 legacy clean이 −0.446640 pp, normal clean high가 −0.057179 pp였고 보존 한도를 넘었다. OOD clean low/high는 improvement가 0이었다. Original clean과 injected alias는 같은 root의 동일 출력이므로 독립 실패 사건 두 건으로 해석하지 않는다. Full19는 대조군이며 결과를 본 뒤 primary로 올리지 않았다.

후속 방법은 관측값의 invariance와 전문가 repair의 sensitivity를 함께 다뤄야 한다. 가능한 두 분기에는 repair 자체의 brightness 안정화와, repair의 출력·잔차에 대한 관측 가능한 신호로 routing benefit을 예측하는 설계가 있다. 선택한 분기에는 기존 clean 보호와 실제 OOD pattern의 별도 검증이 필요하다. 이번에 성공한 universal router가 있다는 결론은 아니다.

근거: mapscale/confirmation_evaluation.json, confirmation_brightness_audit.json, REPAIR_BRIGHTNESS_DIAGNOSTIC.json, FINAL_QA.json.

### 4.4 PrePlan: 학습 제약의 성공과 hard action 선택의 안전성은 분리된다

84D에서 80D로 바꾸면서 speed 상수와 intercept의 네 중복 방향을 제거했고 원래 minimum-norm ridge를 정확히 유도했다. Mapping prediction error 1.39×10⁻¹⁷, objective 차이 0, mapped gradient 차이 7.11×10⁻¹⁵, finite-difference gradient 최대 오차 3.36×10⁻⁹를 확인했다. 이는 알려진 중복 방향 제거에 대한 검증이며 나머지 design의 full rank나 global optimum 증명이 아니다.

Constrained fixed의 ordinary 대비 평균 hard progress gain은 +0.005859 m, annealed는 +0.019531 m였다. Fixed arm의 최종 12 optimizer stages는 모두 성공했고 constrained 최종 24 component ceilings도 모두 통과했다. 그러나 fixed는 full comparator 대비 새 unsafe 1/1/0, annealed는 1/2/0이었다. Ordinary와 fixed의 총 unsafe가 같은 replica에서도 새 harm 1건과 avoided harm 1건이 상쇄됐다. 전체 개수만 비교하면 이 손상을 놓친다.

따라서 실패를 단순 optimizer 미수렴이나 중복 parameter 탓으로 돌릴 수 없다. Soft risk ceiling은 학습 제약이고 실제 hard selector의 paired non-harm을 보장하지 않는다. 후속 과제는 selector boundary와 changed-support 영역에서의 paired harm을 직접 다루는 목적·제약이다. 적은 support에서 과도하게 학습하는 위험을 함께 확인해야 한다. Marginal coverage와 선택 action의 안전성은 별도 추정 대상이다.[4][5][6]

근거: preplan/results/dev_0/training_audit.json, preplan/results/dev_1/training_audit.json, preplan/results/dev_2/training_audit.json, preplan/TRAINING_AND_POLICY_QA.json, preplan/FINAL_QA.json, preplan/RESULTS_KO.md.

### 4.5 TwinResolve: 실제 downstream 목표를 맞춰도 적응형 정보 획득의 가치는 별도 증명해야 한다

D1=B×D0와 query compute=16+14B를 8,064개 records에서 정확히 확인했다. Hurdle은 continuation probability와 continuation 조건부 payoff의 곱으로 구현했고, continuation이 없거나 희소한 조건의 fallback도 사전 규칙대로 실행했다. Fit checkpoint의 continuation counts가 [0,11,92]/256인 조건이 있어 fallback은 실제 사용됐다.

D1 대 D0는 같은 모델·조건 18개 비교에서 9개 개선, 9개 악화였다. Price=0, cost=0.05의 D1 expanded Ridge는 full stage1 대비 loss 차이 −0.00281888, one-sided upper −0.00134450이지만 always no-query 대비 upper는 +0.00039745였다. 목표 정합성이 적응형 정보 획득의 유효성을 자동으로 증명하지는 않는다.

구조적 bound는 18개 조건에서 모두 불충분하여 full teacher로 돌아갔다. Certified early exit는 0건이다. 같은 query rows를 수행한 structural branch의 작은 wall-time 차이를 알고리즘 계산 절약으로 해석하지 않았다. Learned gate의 시간 단축도 성과 gate 실패와 함께 보고했다.

후속 연구에서는 continuation과 conditional benefit을 학습하는 표본 효율, always no-query보다 이득이 남는 관측 가능한 context, 더 강한 local bound를 분리해야 한다. 실제 학습을 추가한다면 calibration과 confirmation 역할을 다시 고정해야 한다. 이번 development를 새 독립 검증으로 재사용하지 않는다.

근거: twinresolve/results/protocol_frozen.json, results.json, INDEPENDENT_QA.json, timing 원시 records.

## 5. 검증 범위와 남는 제한

| 구분 | 상태 | 정확한 범위 |
|---|---|---|
| 실행·배열·출력 재검산 | PASS | 모듈별 사전 계약, 저장 결과 및 실제 실행 경로 |
| 기존 자료 보존 | PASS | 4,974개 파일 SHA256 동일, 추가·누락 없음 |
| Physical raw cap | PASS | 지정된 확인 자료에서 cap 및 infeasible fallback 검증 |
| MAP 밝기 routing 일관성 | PASS | 지정한 additive shift와 저장된 paired data |
| PrePlan parameter mapping | PASS | 네 redundant directions와 induced ridge의 동등성 |
| Twin target/runtime 항등식 | PASS | 8,064개 records, 1,440개 timed replay, 36개 branch checks |
| 모든 새 후보의 채택 기준 | FAIL | 각 모듈의 실패 항목을 보존하며 기존 baseline 유지 |
| 새 알고리즘의 문헌상 참신성 | NOT VERIFIED | 선행연구 대비 novelty claim을 확정하지 않음 |
| Source 밖 실세계 일반화 | NOT VERIFIED | 실제 장비·사용자·운영 실험 없음 |
| Production latency 우월성 | NOT VERIFIED | 공유 CPU의 작은 timing cohort; 모델별 성과도 다름 |
| Exact population risk guarantee | NOT VERIFIED | Bootstrap은 근사이며 학습 제약과 배포 위험을 구분 |

MAP의 actual mask replay는 1,008개, Twin의 actual planner replay는 1,440개 모두 저장 결과와 일치했다. 이 횟수는 독립 root 수가 아니다. 모든 시간은 이번 CPU 실행에 대한 관측값이며 외부 서비스나 GPU 성능으로 환산하지 않았다.

후속 아이디어는 위 결과의 해석으로 분리했다. 이번 연구를 계속 재시도해 기준을 통과한 숫자만 선택하지 않았고, conditional stop을 지켰다. 채택된 모델 교체는 없으며 개선된 실험·검증 도구와 실패 원인에 대한 근거를 보존했다.

## 6. 외부 근거

아래 자료는 방법과 주장 범위를 검토하기 위한 선행연구·공식 문서다. 새 실험 결과의 수치는 이 프로젝트의 실제 저장 결과에서 가져왔다. 논문의 보장을 이 프로젝트에 자동으로 이전하지 않았다.

1. Geiger et al. Causal Abstraction: A Theoretical Foundation for Mechanistic Interpretability. JMLR 26, 2025. https://jmlr.org/papers/v26/23-0058.html
2. Bates et al. Distribution-Free, Risk-Controlling Prediction Sets. https://arxiv.org/abs/2101.02703
3. Geirhos et al. Shortcut Learning in Deep Neural Networks. https://arxiv.org/abs/2004.07780
4. End-to-End Conformal Calibration for Optimization Under Uncertainty. https://arxiv.org/abs/2409.20534
5. Vovk. Conditional Validity of Inductive Conformal Predictors. https://proceedings.mlr.press/v25/vovk12.html
6. SciPy official documentation, minimize(method='SLSQP'). https://docs.scipy.org/doc/scipy/reference/optimize.minimize-slsqp.html . 실제 실행 SciPy는 1.17.0이며 현재 문서 버전과 구분했다.

## 7. 상세 결과 원문

다음 네 부록은 각 모듈의 최종 결과 문서를 그대로 포함한다. 잘 작성된 기존 결과 문장을 형식적 통일을 이유로 다시 작성하지 않았다. 이 문서 앞부분은 모듈 간 공통 결론과 해석을 추가한 부분이다.


# 부록 A: physical_causal

# Physical-Causal v0.12 개선 적용 및 검증 결과

## 결과와 범위

Native: `NO_ADVANCE_CROSSED_NATIVE_CONTROLS`. External: `NO_ADVANCE_RAW_CENTERED_ROOT`. 기존 v0.11 native PASS와 external NO_GO는 보존했다.

Frozen synthetic predictor에서 새 독립 root를 사용한 전향적 연구다. 실제 운영, 인과 메커니즘의 유일성, 새 알고리즘의 참신성은 NOT VERIFIED다. Calibration이 실패해도 사전 지정된 diagnostic confirmation을 한 번 수행하며, 이 결과로 앞 단계 실패를 취소하지 않는다.

## Native: 교차 조건과 보간 대조군

p 변화, command-history 변화, observation-noise 독립성을 2×2×2로 교차했다. 같은 latent root에서 모든 p/history 조합의 초기 상태가 실현 가능한 경우에만 전체 root를 채택했다. 각 root의 여덟 조건은 독립 표본이 아니다.

Discovery/development/calibration/confirmation은 384/192/384/768 independent roots다. 총 1728 roots와 13824 condition views이며 checkpoint97 factual 하나만 사용했다. Encoder, adapter, direction 신규 학습은 0회다.

Discovery commands8/32에서 기존 weighted α=.1의 identity mean과 .08A 중 작은 값을 target으로 정하고 모든 방법의 α를 해당 identity에 맞췄다. α 선택에 effect 성과를 사용하지 않았다. 16/24는 현재 strength matching에서만 제외됐고 역사적 adapter 학습에서는 사용됐다.

| 방법 | 고정 α | Confirmation effect MAE, A | Absolute CF MAE, A | Identity mean, A |
|---|---:|---:|---:|---:|
| noop | 0.000000000 | 2.975200307 | 3.057037800 | 0.000000000 |
| old_weighted_alpha_0p1 | 0.100000000 | 2.741013147 | 2.801904526 | 0.018703505 |
| weighted | 0.100000000 | 2.741013147 | 2.801904526 | 0.018703505 |
| random | 0.124066933 | 3.060283615 | 3.139948175 | 0.034451488 |
| orthogonal | 0.296951377 | 2.823172080 | 2.889046493 | 0.024724017 |
| hidden_interpolation | 0.061316150 | 2.829797207 | 2.899666089 | 0.021020273 |
| output_interpolation | 0.071223107 | 2.764414002 | 2.843312627 | 0.015226467 |

독립 calibration/confirmation에서 실제 identity가 다시 정확히 같다는 보장은 없다. 위 actual distortion 차이를 함께 해석해야 하며, discovery matching을 confirmation의 동일 왜곡 증명으로 표현하지 않았다.

| 단계 | Preregistered gate |
|---|---|
| development | PASS |
| calibration | FAIL |
| confirmation | FAIL |

Confirmation의 최대 null-cell/command identity upper는 0.065467023 A다. 아래 upper는 20,000회 paired-root bootstrap의 1−.05/12 분위수다. 근사적 fixed-model conditional 구간이며 모든 effect contrast upper가 −.02A 미만이어야 한다.

| Weighted minus comparator | Mean, A | Adjusted upper, A |
|---|---:|---:|
| noop | -0.234187160 | -0.217307128 |
| random | -0.319270467 | -0.298528645 |
| orthogonal | -0.082158933 | -0.074079873 |
| hidden_interpolation | -0.088784059 | -0.082153904 |
| output_interpolation | -0.023400855 | -0.015322172 |
| cell_0_vs_noop | -0.233988097 | -0.216686215 |
| cell_1_vs_noop | -0.233829543 | -0.216565484 |
| cell_2_vs_noop | -0.234432277 | -0.217325695 |
| cell_3_vs_noop | -0.234498723 | -0.217393727 |

## External: raw comparator와 일치하는 cap

새 candidate는 C∩B∞(raw HGB,.20)의 Euclidean projection이다. 4D active-set KKT enumeration으로 feasible optimum을 확인하고, 미확인 행은 독립 linear program으로 교집합 infeasibility와 numerical failure를 구분했다. 교집합이 없거나 numerical certificate가 없으면 raw HGB를 정확히 반환했다. 이 fallback 때문에 모든 output이 shape-feasible이라는 주장은 하지 않는다. Shape violation은 raw baseline보다 증가하지 않는다.

동일한 16 history-local feature 정의로 raw-cap candidate의 차이를 다시 계산했다. 하나의 17-parameter root policy를 새 학습 자료에서 최적화하고 development threshold를 고정했다. Frozen v11 root/history 정책은 옛 feature를 그대로 사용한 대조군과 출력만 새 cap으로 바꾼 대조군으로 함께 평가했다.

Train/dev/cal/confirm independent roots는 5120/1280/2560/6400, 총 15360개다. Confirmation cap certificates=11972, infeasible raw fallbacks=828, numerical fallbacks=0, histories=12800다. Raw HGB 대비 최대 이동은 0.200000000000 A다.

| 방법 | A/B response MAE, A | MSE delta, A² | Tail difference, pp | Harm / avoid roots |
|---|---:|---:|---:|---:|
| hgb | 1.991317941 | 0.000000000 | 0.000000 | 0 / 0 |
| projected_hgb | 1.988771111 | -0.006568458 | 0.000000 | 0 / 0 |
| old_joint | 1.924525610 | -0.022685937 | 0.015625 | 12 / 11 |
| raw_cap | 1.925800926 | -0.012801773 | 0.015625 | 12 / 11 |
| frozen_v11_root | 1.939956142 | -0.012101807 | -0.078125 | 3 / 8 |
| frozen_v11_root_repaired | 1.942191841 | -0.005904066 | -0.078125 | 3 / 8 |
| frozen_v11_history | 1.930030744 | -0.027496571 | -0.031250 | 6 / 8 |
| frozen_v11_history_repaired | 1.931323162 | -0.017641397 | -0.031250 | 6 / 8 |
| matched_root | 1.927457420 | -0.003719280 | 0.046875 | 4 / 1 |

Primary response-delta upper=-0.056129933 A; MSE-delta upper=-0.000371416 A²; maximum cell upper=0.022528727 A; tail-difference upper=0.536751 pp. Original limits는 −.02A,0A²,.1A,.5pp다.

Response bootstrap의 effective sample은 A/B 2,560 roots이며 전체 입력 pool은 6,400 roots다. Legacy helper의 n_roots=6400은 입력 길이이며, 실제 resampling은 A/B만 사용한다. METADATA_SCOPE_CLARIFICATION.json에 이 차이를 명시했고 계산된 평균·구간은 바꾸지 않았다.

## 최종 QA와 보존

Final QA: PASS. 독립 배열 재계산, source/protocol hash, root disjointness, crossed-history 조건, raw-cap/fallback, metadata/truth poison invariance, other-world independence를 검사했다.

총 학습/최적화: external root optimizer 1회와 initialization classifier 1회. 별도의 projection contract preflight SLSQP 8회는 성과 학습에 포함하지 않는다. Native alpha matching은 신규 모델 학습이 아니며 각 방법의 root solve와 grid profile을 보존했다.

Run source와 raw results를 고치지 않았다. Frozen previous versions, comparison data, prior gates는 보존했다. 출력 scope metadata의 해석 보완은 별도 파일에 기록했으며 원본 수치를 재작성하지 않았다.

## 재현

원본 frozen/ 및 project_methods_v11/ dependency tree를 동일 상대 경로로 놓고 새 복사본에서 `PYTHONDONTWRITEBYTECODE=1 python project_methods_v12/physical_causal/run.py`, 이어 `python project_methods_v12/physical_causal/verify_and_report.py`를 실행한다. 실행한 디렉터리에서는 silent rerun을 금지한다. protocol_frozen.json의 source hashes와 initial_source/run.py를 보존했다.

## 참고 문헌

- Geiger et al., Causal Abstraction: A Theoretical Foundation for Mechanistic Interpretability, JMLR26(83),2025. https://jmlr.org/papers/v26/23-0058.html
- Bates et al., Distribution-Free,Risk-Controlling Prediction Sets. https://arxiv.org/abs/2101.02703

# 부록 B: mapscale

# MAPSCALE v0.12 구현 및 검증 결과

최종 판정: `NO_ADVANCE_KEEP_V11_AND_REPAIR`.

## 적용한 변경

기존 source, probability maps, labels, repair, v11 router를 유지했습니다. 각 normal/periodic 및 clean/noisy grayscale에서 전체 sequence 평균을 빼고 최대 절댓값을 0.25로 정규화했습니다. 같은 contrast field에 0.30 또는 0.55를 더한 low/high 쌍을 만들었습니다. Clipping은 사용하지 않았습니다.

두 새 HGB는 같은 자료와 설정으로 학습했습니다. Full19는 기존 19개 feature를 유지하고, primary invariant18은 평균 밝기 한 열만 제외합니다. 두 모델의 학습 목표는 기존 pair F1 차이로 유지했습니다. Root F1의 비가산성과 exact oracle의 구분도 유지했습니다.

비교군은 frozen repair, raw probability, frozen v11 cheap router, 고정된 밝기 규칙(gray_mean >0.4), matched full19입니다. 임계값 후보는 실행 전에 고정했고 development만으로 선택했습니다.

## 실행 규모와 평가 범위

- 새 독립 source roots: train80, development40, calibration60, confirmation100, 합계280.
- 새 모델 fit: 2회. Root당 총 training weight는1이며 12 views×5 pairs는 독립표본60개로 계산하지 않습니다.
- Calibration과 confirmation의 mixture는 동일한8개 ID crossed cells입니다. Confirmation의 wavelength3/5는 별도4개 조건으로 검사했습니다.
- Bootstrap은 source-stratified paired-root20,000회, family13/17의 근사 percentile interval입니다. Exact finite-sample 보장은 아닙니다.
- Diagnostic confirmation은 개발·보정 실패 여부와 관계없이 수행하도록 처음부터 지정했습니다. 채택에는 세 단계의 gate가 모두 필요합니다.

## 선택과 gate

| 항목 | 결과 |
| --- | --- |
| Primary threshold | 0.2 |
| Development eligible | True |
| Calibration gate | True |
| Confirmation gate | False |
| 최종 상태 | NO_ADVANCE_KEEP_V11_AND_REPAIR |

## Confirmation의 condition별 root F1

| 조건 | Repair | Raw | Frozen v11 | 밝기 규칙 | Full19 | Invariant18 |
| --- | --- | --- | --- | --- | --- | --- |
| legacy_clean | 0.997302 | 0.441279 | 0.997302 | 0.997302 | 0.987285 | 0.992835 |
| legacy_noise | 0.930611 | 0.441279 | 0.930611 | 0.930611 | 0.930611 | 0.930611 |
| legacy_clean_injected | 0.997302 | 0.441279 | 0.997302 | 0.997302 | 0.987285 | 0.992835 |
| legacy_noise_injected | 0.930611 | 0.441279 | 0.930611 | 0.930611 | 0.930611 | 0.930611 |
| normal_clean_low | 0.104695 | 0.441279 | 0.104695 | 0.104695 | 0.441279 | 0.108911 |
| normal_clean_high | 0.515402 | 0.441279 | 0.441279 | 0.441279 | 0.510767 | 0.514830 |
| normal_noise_low | 0.235032 | 0.441279 | 0.235032 | 0.235032 | 0.441279 | 0.235032 |
| normal_noise_high | 0.419858 | 0.441279 | 0.441279 | 0.441279 | 0.446606 | 0.419858 |
| periodic_id_clean_low | 0.180349 | 0.441279 | 0.180349 | 0.180349 | 0.441279 | 0.434824 |
| periodic_id_clean_high | 0.184504 | 0.441279 | 0.441279 | 0.441279 | 0.441279 | 0.416325 |
| periodic_id_noise_low | 0.003285 | 0.441279 | 0.003285 | 0.003285 | 0.441279 | 0.436406 |
| periodic_id_noise_high | 0.210198 | 0.441279 | 0.441279 | 0.441279 | 0.441279 | 0.434726 |
| periodic_ood_clean_low | 0.121039 | 0.441279 | 0.121039 | 0.121039 | 0.121039 | 0.121039 |
| periodic_ood_clean_high | 0.187432 | 0.441279 | 0.441279 | 0.441279 | 0.187432 | 0.187432 |
| periodic_ood_noise_low | 0.004739 | 0.441279 | 0.004739 | 0.004739 | 0.441279 | 0.441279 |
| periodic_ood_noise_high | 0.206518 | 0.441279 | 0.441279 | 0.441279 | 0.441279 | 0.441279 |

F1은0–1 비율입니다. Condition view는 같은100개 roots에서 반복 측정했습니다. Legacy injection 두 조건은 supplied registration을 사용하지 않는 repair와 gate에 대해 정확히 같은 출력의 dependent aliases입니다.

## 밝기 변화 검사

| 정책 | Low/high routing이 다른 pair 수 |
| --- | --- |
| v11 | 3000 |
| full19 | 610 |
| invariant18 | 0 |
| brightness_rule | 3000 |

전체 비교 pair decisions는 3000개이며 독립표본 수가 아닙니다. Confirmation의18-feature 최대 변화는 2.22e-16입니다. 모든 단계 전체를 재검수한 최대 변화는 2.22e-16입니다.

이 검사는 공통 additive brightness shift에 대한 관측 feature 및 routing의 안정성을 다룹니다. Contrast 정규화, source 고유 texture, pairwise target의 한계까지 제거했다는 주장은 하지 않습니다. 원래와 다른 contrast를 갖는 crossed benchmark이므로 과거 점수와 직접 차감하지 않았습니다.

중요한 추가 결과: 고정 repair 자체는 밝기에 따라 출력이 변했습니다. Labels와 raw probability는 같아도 repair의 오류가 바뀌므로 routing의 최적 target도 달라질 수 있습니다. 따라서 brightness feature의 제거가 항상 유리하다는 가정은 성립하지 않습니다. Invariant18의 정확한 routing 불변성과 전체 segmentation output의 불변성은 다른 주장입니다. Full19의 성과를 함께 보고하되 사후에 primary로 교체하지 않았습니다.

## Primary 비교의 불확실성

| 조건/비교 | Mean gain, pp | Adjusted lower, pp | Gate |
| --- | --- | --- | --- |
| legacy_clean | -0.446640 | -1.786561 | False |
| legacy_noise | 0.000000 | 0.000000 | True |
| legacy_clean_injected | -0.446640 | -2.233202 | False |
| legacy_noise_injected | 0.000000 | 0.000000 | True |
| normal_clean_low | 0.421580 | 0.000000 | True |
| normal_clean_high | -0.057179 | -0.197404 | False |
| normal_noise_low | 0.000000 | 0.000000 | True |
| normal_noise_high | 0.000000 | 0.000000 | True |
| periodic_id_clean_low | 25.447562 | 21.504098 | True |
| periodic_id_clean_high | 23.182118 | 21.291317 | True |
| periodic_id_noise_low | 43.312168 | 40.891254 | True |
| periodic_id_noise_high | 22.452763 | 20.939424 | True |
| periodic_ood_clean_low | 0.000000 | 0.000000 | False |
| periodic_ood_clean_high | 0.000000 | 0.000000 | False |
| periodic_ood_noise_low | 43.653999 | 41.310798 | True |
| periodic_ood_noise_high | 23.476141 | 22.331510 | True |
| crossed_mixture_vs_v11 | 8.905431 | 7.803789 | True |

교차조건 mixture의 비교군은 frozen v11이며 나머지 조건별 비교군은 repair입니다. Baseline과 평가 범위를 섞지 않았습니다. Legacy periodic views는 추가로 저장했지만 primary preservation gate에는 넣지 않았으므로 모든 과거 stress endpoint를 대체할 승인은 아닙니다.

## 계산 비용

| 정책 | Median, ms | Mean direct model calls |
| --- | --- | --- |
| repair | 249.8333 | 4.2500 |
| v11 | 154.1024 | 2.3036 |
| invariant18 | 170.2024 | 2.5357 |

1008개 실행에서 실제 lazy pipeline의 mask가 저장된 계산과 정확히 일치했습니다. 값은8개 confirmation roots,3회 교대 순서 반복의 shared-host CPU 설명 통계입니다. 이미 제공된 probability map을 생성하는 비용은 포함하지 않았습니다. Frozen v11과 새 모델의 정확도가 다른 조건에서 속도만 비교해 우월성을 주장하지 않습니다.

## QA, 초기 오류와 보존

최종 독립 QA: PASS. 4320개 condition rows를 원시 packed masks와 저장 feature로 재계산했습니다. 최대 metric 차이는 0입니다.

첫 standalone fixture가 실제 pair index 범위보다 짧아 IndexError가 발생했습니다. 실제 source draw나 fit 전에 fixture 길이를 pair_indices에서 계산하도록 수정했습니다. 같은 사전 검토에서 confirmation mixture가 ID8조건에 유지되도록 범위를 명시했습니다. 초기 코드와 protocol은 preflight_initial_source에, 수정 전후 설명은 PREFLIGHT_CORRECTIONS.json에 보존했습니다.

Frozen runtime code와 protocol은 첫 scientific draw 전에 고정한 뒤 변경하지 않았습니다. Direct v10 method/protocol은 global baseline manifest에 포함되어 있었으며 supplemental dependency receipt에도 명시했습니다. 기존 v11 PASS와 원본 파일은 변경하지 않았습니다.

전달 검수에서 absolute workspace prefix가 다르면 같은 dependency도 실패하는 verifier 문제를 수정했습니다. 기존 freeze와 runtime은 유지하고 verifier에서 prefix만 정규화합니다. 상대 경로 집합과 SHA256은 정확히 비교하며, 실제 별도 경로와 hash·경로 불일치 negative controls를 PORTABILITY_QA.json에 검증했습니다. 최초 verifier와 결과 문서를 initial_versions/ 폴더의 before_portability 접두 파일에 보존했습니다.

## 산출물과 재현

run.py, protocol.json, freeze.json, planned_root_manifest.json, 두 model.pkl, compact raw NPZ, 모든 단계의 결과 JSON, cost_records.json, FINAL_QA.json, initial source를 포함했습니다. Full pixel arrays는 seed·source·transformation으로 재생성하며, 불필요한 full-bank 복제는 하지 않았습니다.

새 source study를 실행할 때는 별도의 workspace와 namespace를 사용해야 합니다. 같은 namespace의 deterministic regeneration은 재현이며 새 독립 실험으로 세지 않습니다.

## 참고 문헌

Geirhos et al., Shortcut Learning in Deep Neural Networks: https://arxiv.org/abs/2004.07780 . 이번 밝기 교차 설계는 benchmark 단서와 intended task를 구분하기 위한 검사이며, 논문의 새로운 보장을 구현했다고 주장하지 않습니다.

알고리즘 참신성: NOT VERIFIED. Real-world transfer: NOT VERIFIED. Deployment certification: NOT VERIFIED.

# 부록 C: preplan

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

# 부록 D: twinresolve

# TwinResolve v0.12: downstream 목표 정합성 개선과 독립 검수

## 1. 최종 상태

실행 판정: STOP_NO_MATCHED_ADAPTIVE_VALUE. 구현 및 저장 결과 무결성 QA: PASS.

Calibration 상태: NOT RUN, 사전 고정한 development gate 실패에 따른 중단. Confirmation 상태: NOT RUN.

새로운 독립 simulation roots 448개를 사용했습니다. 모델 checkpoint, 가격, 획득 비용, root 안의 8개 context, future 반복을 독립 표본 수에 더하지 않았습니다. 실제 regression fits 123회, classifier fits 16회였으며 frozen action/query/stage1 모델은 재학습하지 않았습니다.

기존 v0.11 결과와 STOP 판정은 보존했습니다. 이번 실행은 새로운 namespace, 새로운 regime draw와 future draw를 사용하는 별도 실험입니다. 실험 source는 기존 empirical simulator이며 실제 운영 배포 또는 새로운 ACN 현장 성과를 의미하지 않습니다.

동일 모델·feature의 D1 대 D0 비교 18개 중 평균 loss가 낮아진 경우는 9개, 높아진 경우는 9개였습니다. 이는 서로 독립적인 18회 반복실험이 아니며 유의성 판정으로 사용하지 않습니다. 목표 정합성 수정은 구현됐지만 일관된 성능 향상은 확인되지 않았습니다.

대표적으로 price=0,cost=0.05의 D1 expanded Ridge는 full stage1 대비 Δloss -0.00281888, one-sided95% upper -0.00134450였지만, always no-query 대비 Δloss -0.00025890, upper +0.00039745였습니다. Teacher만 비교하면 좋아 보이는 결과를 두 상수 정책 대조가 걸러냈습니다. 이것은 사후 설명이며 새 후보 채택은 아닙니다.

## 2. 실제 적용한 변경

- Teacher의 실제 정책 목표 D1 = B·D0를 direct regression target으로 사용했습니다. 동일 feature·model·training roots를 쓰는 D0 head를 대조군으로 유지했습니다.
- Cheap Ridge, expanded Ridge, expanded HGB 각각에 대해 D0와 D1을 비교하고, teacher continuation 확률과 continuation 조건부 payoff를 곱하는 hurdle Ridge를 별도 ablation으로 추가했습니다.
- Hurdle의 continuation 관측이 20개 미만이면 조건부 payoff 평균으로 fallback하고, continuation이 없으면 occupancy/payoff를 0으로 두었습니다. 완전한 한 클래스 occupancy도 상수로 처리합니다.
- 각 root 안의 regime을 ID 또는 OOD menu에서 독립적으로 균등 추출했습니다. 이전의 root-index 순환 배정은 사용하지 않았습니다.
- No-query, full stage1, on_cost를 모두 대조군으로 두었습니다. 비싼 teacher만 이기는 결과를 adaptive selection 성공으로 처리하지 않습니다.
- Query 획득 비용과 inference 계산량을 분리했습니다. C_query = 16 + 14B를 저장된 모든 계획에서 검사하고 실제 end-to-end planner latency도 측정했습니다.
- Global extreme-leaf bounds와 teacher의 affine heads를 사용한 구조적 early-stop 검사를 구현했습니다. Bound가 불충분하면 teacher 전체 실행으로 fallback합니다.
- Protocol, 실행 코드와 dependency hashes를 새로운 root draw 및 새 fit 이전에 고정했습니다. Development 실패 시 calibration/confirmation을 생성하지 않습니다.

## 3. 목표와 평가 계약

L0는 no-query loss, Lon은 on_cost loss, L1은 frozen stage1 loss입니다. B는 frozen stage1의 초기 continue indicator입니다. 현재 구현에서는 L1=(1−B)L0+B·Lon이 정확히 성립하므로 D1=L0−L1=B·D0입니다. 양수 D1이면 teacher 진행이 유리합니다. 모든 학습 gate는 score>0일 때 frozen stage1을 실행하고, 그 외에는 no-query를 실행합니다.

Hurdle은 P(B=1|X)·E[D0|B=1,X]를 추정합니다. E[B|X]·E[D0|X]로 잘못 분해하지 않았습니다. D0 arm도 최종 실행에서는 동일한 stage1/no-query 선택을 하므로 target 차이만 통제하여 비교합니다.

개별 root의 loss는 future-mean outcome의 첫 metric + price×둘째 metric + acquisition_cost×Q/8입니다. Acquisition cost는 모델 추론 시간의 가격이 아닙니다.

Development 조건: no-query, full stage1, on_cost 각각보다 평균 loss와 one-sided 95% paired-root bootstrap upper가 모두 낮고, 각 비교에서 3개 고정 checkpoint 중 적어도 2개가 개선되며, continue/stop이 각각 최소 8 checkpoint-root records 존재하고 query-row saving이 양수여야 합니다. 이는 후보 선택용 exploratory gate입니다.

Calibration은 선택된 arm과 threshold 0을 고정하고 α=0.05/18을 사용합니다. Confirmation은 원래의 네 comparator와 추가 stage1 조건을 그대로 적용합니다. 기존 위험 한계를 완화하지 않았습니다. Bootstrap은 근사 방법이며 empirical zero만으로 정확한 무해성을 인증하지 않습니다.

## 4. Development 전체 결과

아래 차이는 candidate minus comparator입니다. 음수가 유리합니다. U95는 checkpoint 평균을 root 안에서 먼저 계산한 뒤 얻은 one-sided bootstrap upper입니다. 후보 선택 이전 42개 비교를 보정한 confirmatory 유의성으로 해석하지 않습니다.

| 조건 | Arm | Mean net | Δ no-query | U95 no-query | Δ full stage1 | U95 full stage1 | Δ on_cost | Continue / stop | Eligible |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| p0_c0.0 | d0_ridge_cheap | 8.233367465 | -0.005481996 | -0.003343641 | -0.000161981 | +0.000425038 | +0.000203602 | 512 / 64 | False |
| p0_c0.0 | d1_ridge_cheap | 8.233309362 | -0.005540099 | -0.003412160 | -0.000220084 | +0.000339959 | +0.000145500 | 523 / 53 | False |
| p0_c0.0 | d0_ridge_expanded | 8.233667611 | -0.005181850 | -0.003108578 | +0.000138164 | +0.000925388 | +0.000503748 | 478 / 98 | False |
| p0_c0.0 | d1_ridge_expanded | 8.233675561 | -0.005173900 | -0.003091845 | +0.000146115 | +0.000937287 | +0.000511699 | 485 / 91 | False |
| p0_c0.0 | d0_hgb_expanded | 8.235414564 | -0.003434897 | -0.001427564 | +0.001885118 | +0.003050408 | +0.002250701 | 402 / 174 | False |
| p0_c0.0 | d1_hgb_expanded | 8.235696281 | -0.003153180 | -0.001181142 | +0.002166834 | +0.003367906 | +0.002532418 | 394 / 182 | False |
| p0_c0.0 | hurdle_ridge_cheap | 8.233319725 | -0.005529735 | -0.003399554 | -0.000209721 | +0.000350080 | +0.000155863 | 521 / 55 | False |
| p0_c0.01 | d0_ridge_cheap | 8.235673904 | -0.003175556 | -0.001099037 | +0.000094299 | +0.000809139 | +0.000489642 | 478 / 98 | False |
| p0_c0.01 | d1_ridge_cheap | 8.235762305 | -0.003087156 | -0.001054618 | +0.000182699 | +0.000942491 | +0.000578043 | 486 / 90 | False |
| p0_c0.01 | d0_ridge_expanded | 8.235603209 | -0.003246252 | -0.001237307 | +0.000023604 | +0.000988640 | +0.000418947 | 424 / 152 | False |
| p0_c0.01 | d1_ridge_expanded | 8.235447343 | -0.003402118 | -0.001470848 | -0.000132262 | +0.000820411 | +0.000263081 | 423 / 153 | False |
| p0_c0.01 | d0_hgb_expanded | 8.237360138 | -0.001489322 | +0.000301395 | +0.001780533 | +0.003061542 | +0.002175876 | 359 / 217 | False |
| p0_c0.01 | d1_hgb_expanded | 8.236576479 | -0.002272982 | -0.000433527 | +0.000996873 | +0.002137305 | +0.001392217 | 362 / 214 | False |
| p0_c0.01 | hurdle_ridge_cheap | 8.235693406 | -0.003156055 | -0.001113781 | +0.000113801 | +0.000880777 | +0.000509144 | 481 / 95 | False |
| p0_c0.05 | d0_ridge_cheap | 8.238878932 | +0.000029472 | +0.000390015 | -0.002530511 | -0.000902797 | -0.004386927 | 54 / 522 | False |
| p0_c0.05 | d1_ridge_cheap | 8.238851940 | +0.000002480 | +0.000321377 | -0.002557503 | -0.000957912 | -0.004413919 | 152 / 424 | False |
| p0_c0.05 | d0_ridge_expanded | 8.238679184 | -0.000170277 | +0.000507735 | -0.002730259 | -0.001247752 | -0.004586675 | 136 / 440 | False |
| p0_c0.05 | d1_ridge_expanded | 8.238590563 | -0.000258898 | +0.000397450 | -0.002818880 | -0.001344499 | -0.004675296 | 212 / 364 | False |
| p0_c0.05 | d0_hgb_expanded | 8.239993063 | +0.001143602 | +0.002285205 | -0.001416380 | -0.000186015 | -0.003272796 | 195 / 381 | False |
| p0_c0.05 | d1_hgb_expanded | 8.239681866 | +0.000832405 | +0.001818107 | -0.001727577 | -0.000418378 | -0.003583993 | 251 / 325 | False |
| p0_c0.05 | hurdle_ridge_cheap | 8.238843608 | -0.000005853 | +0.000295038 | -0.002565835 | -0.000951320 | -0.004422252 | 232 / 344 | False |
| p5_c0.0 | d0_ridge_cheap | 16.846203454 | -0.001593558 | -0.000392104 | +0.000505476 | +0.001547924 | +0.000202883 | 357 / 219 | False |
| p5_c0.0 | d1_ridge_cheap | 16.846524081 | -0.001272930 | -0.000030163 | +0.000826103 | +0.001880685 | +0.000523511 | 368 / 208 | False |
| p5_c0.0 | d0_ridge_expanded | 16.845807613 | -0.001989398 | -0.000835814 | +0.000109635 | +0.001189502 | -0.000192957 | 324 / 252 | False |
| p5_c0.0 | d1_ridge_expanded | 16.845595127 | -0.002201884 | -0.001013626 | -0.000102851 | +0.000939074 | -0.000405443 | 346 / 230 | False |
| p5_c0.0 | d0_hgb_expanded | 16.846268915 | -0.001528096 | -0.000337572 | +0.000570938 | +0.001681699 | +0.000268345 | 315 / 261 | False |
| p5_c0.0 | d1_hgb_expanded | 16.846795245 | -0.001001766 | +0.000200903 | +0.001097268 | +0.002202404 | +0.000794675 | 326 / 250 | False |
| p5_c0.0 | hurdle_ridge_cheap | 16.846466480 | -0.001330531 | -0.000106349 | +0.000768503 | +0.001818285 | +0.000465910 | 369 / 207 | False |
| p5_c0.01 | d0_ridge_cheap | 16.847910963 | +0.000113951 | +0.001044142 | +0.000649480 | +0.001738360 | -0.000055753 | 288 / 288 | False |
| p5_c0.01 | d1_ridge_cheap | 16.847345209 | -0.000451802 | +0.000601414 | +0.000083726 | +0.001033800 | -0.000621507 | 340 / 236 | False |
| p5_c0.01 | d0_ridge_expanded | 16.847663638 | -0.000133373 | +0.000777154 | +0.000402156 | +0.001500376 | -0.000303078 | 257 / 319 | False |
| p5_c0.01 | d1_ridge_expanded | 16.846852045 | -0.000944967 | +0.000117533 | -0.000409438 | +0.000610596 | -0.001114672 | 321 / 255 | False |
| p5_c0.01 | d0_hgb_expanded | 16.847197551 | -0.000599460 | +0.000352213 | -0.000063931 | +0.001074871 | -0.000769165 | 272 / 304 | False |
| p5_c0.01 | d1_hgb_expanded | 16.847329138 | -0.000467874 | +0.000591093 | +0.000067655 | +0.001134723 | -0.000637579 | 320 / 256 | False |
| p5_c0.01 | hurdle_ridge_cheap | 16.847388281 | -0.000408730 | +0.000631238 | +0.000126799 | +0.001100257 | -0.000578435 | 333 / 243 | False |
| p5_c0.05 | d0_ridge_cheap | 16.847841134 | +0.000044123 | +0.000120266 | -0.001027346 | -0.000319135 | -0.007990165 | 36 / 540 | False |
| p5_c0.05 | d1_ridge_cheap | 16.848169808 | +0.000372796 | +0.000834814 | -0.000698672 | -0.000135852 | -0.007661492 | 126 / 450 | False |
| p5_c0.05 | d0_ridge_expanded | 16.847927401 | +0.000130390 | +0.000411365 | -0.000941079 | -0.000280170 | -0.007903899 | 69 / 507 | False |
| p5_c0.05 | d1_ridge_expanded | 16.848231469 | +0.000434458 | +0.000913592 | -0.000637011 | -0.000097312 | -0.007599830 | 141 / 435 | False |
| p5_c0.05 | d0_hgb_expanded | 16.847787713 | -0.000009298 | +0.000377338 | -0.001080767 | -0.000478670 | -0.008043586 | 126 / 450 | False |
| p5_c0.05 | d1_hgb_expanded | 16.848041610 | +0.000244599 | +0.000753436 | -0.000826870 | -0.000320660 | -0.007789689 | 168 / 408 | False |
| p5_c0.05 | hurdle_ridge_cheap | 16.848089830 | +0.000292819 | +0.000641312 | -0.000778650 | -0.000142170 | -0.007741469 | 53 / 523 | False |

## 5. 같은 모델에서 D1 목표 변경의 효과

다음은 direct D1 policy와 같은 feature/model의 D0 policy 사이 평균 loss 차이입니다. 새로운 검정이나 gate가 아닌 기존 고정 후보의 기술적 비교입니다.

| 조건 | Cheap Ridge: D1−D0 | Expanded Ridge: D1−D0 | Expanded HGB: D1−D0 |
|---|---:|---:|---:|
| p0_c0.0 | -0.000058103 | +0.000007951 | +0.000281717 |
| p0_c0.01 | +0.000088400 | -0.000155866 | -0.000783660 |
| p0_c0.05 | -0.000026992 | -0.000088621 | -0.000311197 |
| p5_c0.0 | +0.000320627 | -0.000212486 | +0.000526330 |
| p5_c0.01 | -0.000565754 | -0.000811593 | +0.000131587 |
| p5_c0.05 | +0.000328674 | +0.000304069 | +0.000253897 |

목표 정합성을 교정한 것과 학습된 선택이 상수 정책을 이기는 것은 별도 조건입니다. D1−D0가 유리해도 no-query와 full stage1을 모두 이기지 못하면 채택하지 않습니다.

## 6. Hurdle의 표본 수와 fallback

| 조건 | Fit continuation: checkpoints 17/43/97 | Development continuation: 17/43/97 | Conditional-payoff fallback |
|---|---|---|---|
| p0_c0.0 | [203, 256, 253] | [149, 192, 191] | [False, False, False] |
| p0_c0.01 | [154, 254, 252] | [114, 192, 189] | [False, False, False] |
| p0_c0.05 | [1, 184, 199] | [1, 150, 150] | [True, False, False] |
| p5_c0.0 | [150, 204, 248] | [115, 146, 187] | [False, False, False] |
| p5_c0.01 | [76, 166, 238] | [62, 118, 182] | [False, False, False] |
| p5_c0.05 | [0, 11, 92] | [0, 12, 79] | [True, True, False] |

Checkpoint별 자료가 희소하다는 사실을 pooling으로 숨기지 않았습니다. 세 checkpoint가 동일 root에서 평가되므로 checkpoint rows를 독립 N으로 취급하지 않습니다.

## 7. 실제 planner 시간과 계산량

4 prespecified development roots,3 fixed checkpoints,6 conditions,2 alternating-order repeats,all input and gate costs; shared-host descriptive CPU measurements, no runtime confidence claim.

| 방법 | Median ms | Mean ms | Mean query-model rows | Timed runs |
|---|---:|---:|---:|---:|
| full_stage1 | 145.9745 | 163.2054 | 25.5278 | 144 |
| always_no_query | 30.9167 | 44.7556 | 0.0000 | 144 |
| d0_ridge_cheap | 112.6428 | 135.4015 | 15.9444 | 144 |
| d1_ridge_cheap | 113.5347 | 161.7374 | 17.4722 | 144 |
| d0_ridge_expanded | 110.4698 | 168.9999 | 16.1944 | 144 |
| d1_ridge_expanded | 110.2779 | 139.2634 | 16.8333 | 144 |
| d0_hgb_expanded | 67.4738 | 109.9710 | 14.1389 | 144 |
| d1_hgb_expanded | 64.9907 | 118.8508 | 13.0556 | 144 |
| hurdle_ridge_cheap | 121.4892 | 142.3024 | 17.8889 | 144 |
| structural_bound | 136.2379 | 166.2932 | 25.5278 | 144 |

이 시간에는 초기 action prediction, observable features, learned gate, 실제 teacher fallback이 포함됩니다. Query-row 절약률을 latency 절약률로 대체하지 않았습니다. Shared host의 작은 고정 timing cohort이므로 production throughput이나 안정적인 배율 보장은 아닙니다.

Structural-bound branch는 실제로 early stop을 인증하지 못했으므로 full stage1과 같은 계산 경로를 실행합니다. 이 두 행의 median 차이는 계산 절약 성과가 아닙니다. 또한 학습 gate의 일부 시간이 짧아도 위험·성과 gate를 통과하지 못했으므로 배포 채택 근거로 사용하지 않습니다.

## 8. 구조적 early-stop bound

구조적으로 중단할 수 있다고 판정한 고정 checkpoint/price/cost 조건: 0 / 18.

각 HGB tree의 가능한 leaf contribution을 모두 포함하는 pilot prediction bounds를 구성하고, max·top-gap·mean·standard deviation·positive fraction의 interval을 teacher ridge heads에 전달했습니다. Standard deviation에는 bounded variable의 Popoviciu bound를 적용했습니다. Net upper가 엄격히 음수이거나 pilot upper가 엄격히 음수인 경우에만 teacher 중단과 일치하는 branch를 허용합니다. 1e−9 수치 margin을 포함하지만 검증된 interval-arithmetic 라이브러리의 formal certificate를 주장하지 않습니다.

Global bounds가 넓어 결정하지 못하면 원래 teacher를 실행합니다. 학습 classifier의 observed accuracy 또는 zero bootstrap interval을 구조적 증명으로 대체하지 않았습니다.

## 9. Independent QA

| 항목 | 결과 |
|---|---|
| frozen_code_hash | PASS |
| dependencies_unchanged | PASS |
| initial_source_preserved | PASS |
| root_ids_unique | PASS |
| entropy_unique | PASS |
| root_count_matches_result | PASS |
| policy_target_and_threshold_integrity | PASS |
| conditional_roles_not_drawn_on_failure | PASS |
| no_frozen_model_refits | PASS |
| D1=B·D0 및 C=16+14B 저장 record 검사 | 8064 records |
| Deterministic runtime branch 검사 | 36 comparisons |
| 실제 timed output와 저장 plan 일치 | 1440 comparisons |
| Novelty | NOT VERIFIED |
| 실제 운영 효과 | NOT VERIFIED |
| 유한 표본의 정확한 population risk 인증 | NOT VERIFIED |

## 10. 보존과 재현

기존 frozen source tree와 project_methods_v11은 수정하지 않았습니다. 실행 코드 초안은 run_initial.py로 보존했으며, 변경 내역은 CHANGE_LEDGER.json에 기록합니다. 전체 source 보존 검사는 상위 통합 QA에서 추가 수행합니다.

주요 근거: results/protocol_frozen.json, results/results.json, results/development_report.json, results/development_evaluation_arrays.npz, results/fit_audit.json, results/structural_bounds.json, results/end_to_end_timing_rows.json, results/INDEPENDENT_QA.json. Root seed와 x, original/future outcomes, split-half future means, regime metadata는 각 role의 bank.npz에 보존되어 있습니다. 미래 day 전체는 고정 source와 seed recipe로 재생성할 수 있습니다.

통계적 설계의 관련 문헌: [Learn then Test](https://arxiv.org/abs/2110.01052), [Distribution-Free, Risk-Controlling Prediction Sets](https://arxiv.org/abs/2101.02703). 현재 구현의 percentile bootstrap은 이 문헌의 정확한 유한 표본 인증으로 대체되어 있지 않습니다.

실제 실행 시간: 1534.80 seconds. 결과 파일 작성 시점의 신규 artifact 크기: 10.44 MB.
