# World Mechanics v0.11: 구현·실험·결과 분석

작성일: 2026-11-26, America/New_York 기준.

## 1. 완료 결과

이전 분석에서 정한 네 개선 방향을 실제 코드로 구현하고, 사전 고정한 개발·calibration·confirmation 순서에 따라 실행했다. 모든 후보를 성공으로 채택한 것은 아니다. 승격 기준을 통과한 후보는 새 확인 자료까지 평가했고, 개발 또는 calibration에서 탈락한 후보는 정해 둔 지점에서 중단했다.

| 프로젝트·branch | 최종 과학적 판정 | 실제 발견 |
|---|---|---|
| Physical-Causal external | NO_GO_CONFIRMATION | Root 목적함수로 바꾸면 같은 training의 history gate보다 새 harm14→6, avoidance5→3으로 바뀌지만, tail 상한0.594820pp가 허용0.5pp를 넘음 |
| Physical-Causal native factual | 선택된 checkpoint의 연구 gate PASS | 기존 checkpoint97·weighted subspace·alpha0.1이 평균 및 command별 identity와 no-op/random/orthogonal 대비 효과 기준 통과 |
| Physical-Causal native IIT | Calibration FAIL | Command24 identity upper0.106437A가0.1A를 초과 |
| MAPSCALE | RESEARCH_GATE_PASS | Main 실제 mask400views 동일, synthetic ambiguity 평균 F1 +22.5892~24.3028pp, 새 파장 parameter holdout 포함 |
| PrePlan | NO_ADVANCE_KEEP_BASELINE | Decision head의 progress가 세 replica 모두 감소, 평균−0.130859m vs full baseline |
| TwinResolve | STOP_NO_OBSERVABLE_POLICY_VALUE | 54probe fits 후18arm-condition 모두 개발 이익 상한 기준 실패 |

이 보고서의 PASS는 정의된 synthetic/frozen-model 연구 기준의 통과다. 실제 배포, 현실 데이터 일반화, causal uniqueness, 신규 논문 또는 학술적 참신성의 검증을 뜻하지 않는다. 기존 PHT/ABC, 산업 경력과 과거 실제 데이터 성과를 이 실험의 성과에 합치지 않았다.

## 2. 왜 이런 결과가 나왔는가

### Physical-Causal

기존 history harm 분류와 paired-root 위험 사이의 목표 불일치를 실제로 수정했다. 같은16개 관측 feature와 같은 training5120roots를 사용한 선형 sigmoid 정책이 네 world-choice 조합의 root 비용을 직접 최적화했다. 따라서 이번 비교는 sampling enrichment 효과와 섞이지 않은 목적함수 변경 비교다.

Root-aware 정책은 최종 표본의 새로운 harm을 줄였지만 원래 피하던 harm도 일부 잃었고 response MAE는 history gate보다0.005722A 커졌다. Tail point 개선은 관찰되었으나 HGB 대비 primary tail guard와 엄격한 tail 우월성은 입증하지 못했다. 평균 성능 개선을 근거로 실패한 tail gate를 무시하지 않았다.

Native는 실제 하나의 checkpoint를 선택해 평가 단위 문제를 해결했다. 기존 frozen subspace가 선택된 checkpoint에서 효과를 보였다는 증거이며, 새로운 representation을 학습한 성과는 아니다. Factual mean identity가0.038780A여도 identity CVaR90은0.148271A이고27/256 identity roots의 mean이0.1A를 넘었다. 평균 guard 통과와 개별 root의 제약 충족을 구분해야 한다.

### MAPSCALE

가장 직접적인 구조 개선은 raw를 선택할 수 없었던 경로를 확장한 것이다. 같은 base probability를 보존할 수 있는 선택지를 추가한 뒤, 관측 feature19개로 raw와 repair의 상대 F1을 예측했다. 기존 repair가 잘 작동하는 Main에서는 실제 출력이 같았고, reference가 모호한 조건에서는 실패한 후처리를 우회했다.

Confirmation에서 repair F1 약0.19~0.20이 cheap router 약0.43으로 회복되었다. +22~24pp라는 큰 상대 차이가 stress의 절대 성능이 높다는 뜻은 아니다. Holdout clean stress에서는1/100 root가 열화했다. Raw route 추가와 supervised selection의 결합은 유효했지만, 학습 모델이 단순 deterministic routing보다 반드시 낫다는 추가 ablation은 이번 범위에 없다.

### PrePlan

예측 center만 개선하는 목적에서 own-q를 거친 decision loss로 실제 학습 목표를 바꿨다. 그러나 training soft utility가 개선된12개 decision component 모두 제외된 H에서 hard progress가 낮아졌고, 최종 독립 calibration을 거친 ensemble도 세 replica 모두 열화했다.

Final action 변경34건이 전부 느린 action으로 이동했다. 일부 관측 unsafe를 피했지만, progress 개선 목적과 현재 실용 기준을 충족하지 못했다. 이는 soft 학습 목적이 hard action으로 전달되지 않은 구체적인 실패다. Penalty, temperature, q순위, head표현력과 ensemble을 개별 조작해 비교하지 않았으므로 단일 실패 원인을 확정하지 않았다.

### TwinResolve

사후 최선 경로와 실제 관측으로 고를 수 있는 경로를 분리했다. 세 probe 구조 중 단순 cheap Ridge의 일부 point는 개선되었으나 독립 development128roots의 모든 단측 upper가0보다 컸다. 현재 정보·정책군에서 실행 가능한 선택 이익을 확인하지 못했으므로 stage0 복잡도를 확대하지 않았다.

같은 future 결과로 선택하고 평가한 oracle의 이익은0.0078~0.0105 objective units였지만, 두 future batch로 교차 평가하면0.0035~0.0055로 작아졌다. 이 교차 oracle도 미래 정보가 필요한 진단이며 실제 gate가 달성한 성과가 아니다. 잡음이 실패의 유일 원인이라고 결론 내리지 않았다.

## 3. 새 자료와 실행량

| 프로젝트 | 실제 새 source roots | 핵심 확인 N | 새 fit/optimization | 본 실행 초 |
|---|---:|---|---|---:|
| Physical external |15360|Tail/MSE6400, A/B response2560|History Logistic1 + SLSQP1|Native 포함53.454|
| Physical native |1728|Identity256, effect512|0|위 행 포함|
| MAPSCALE |280|Confirmation100 roots,8 dependent condition views|HGB2|877.738|
| PrePlan |7680|Development1024roots ×3 independently fitted replicas|HGB78 + optimizer30, 이 중12QA fits|109.516|
| TwinResolve |320|Development128 roots|Ridge36 + HGB18|515.671|

전체 새 source root의 장부 합계는25,368개다. 서로 다른 프로젝트·역할의 표본을 하나의 성능 표본 N으로 pooling하지 않는다. 전체 model/optimizer fit 장부는166회이며 그중12회는 PrePlan poison QA다. Scaler fit은 별도이고 이 합계에 포함하지 않았다. Native backbone, adapter, subspace 및 Twin action/query/stage1 재학습은0이다.

각 프로세스 numerical threads1, CPU만 사용했다. 여러 프로젝트를 병렬 실행했으므로 표의 시간을 합산해 전체 walltime 또는 운영 latency로 설명하지 않는다. Twin 본 실행은 중단 없이 완료되어515.671초가 해당 본 실행 전체 시간이다.

## 4. 실제 비용을 확인한 범위

MAPSCALE은8개 timing roots,조건별3회 반복에서 실제 lazy/full-bank 코드를 실행하고576개 mask를 저장 출력과 exact 비교했다.

| 범위 | Repair median ms | Cheap median ms | Repair direct calls | Cheap direct calls |
|---|---:|---:|---:|---:|
| Main |53.718|53.237|2.5|2.5|
| ID ambiguity |46.187|3.534|2.125|0|
| 파장 holdout |45.071|3.677|2.5|0|

Cheap feature와 gate 비용을 포함한 postprocessor 범위다. Base probability와 입력 reference를 제공받는 조건이며 전체 영상모델 pipeline 지연이 아니다. Main의 작은 median 차이를 별도의 속도 개선으로 주장하지 않는다. Shared host의 기술통계이며 timing roots8개를576개 독립 측정 사례로 확대하지 않는다.

Twin의 새 stage0는 개발 gate 실패로 학습하지 않았으므로 새로운 compute 절감 성과를 보고하지 않는다.

## 5. 검증과 원본 보존

V08/V09/V10의4,006개 복구 원본을 SHA256 manifest로 보존했다. 전역 대조에서 변경·삭제·추가0을 확인했다. 각 프로젝트는 첫 fresh draw와 fit 전에 source/code/protocol을 고정했다. 결과를 본 뒤 threshold, scientific gate 또는 모델을 바꾸어 실험을 다시 성공시키지 않았다.

| 검수 | 범위 |
|---|---|
| Physical 자체 QA |33checks, soft/hard policy·binomial tail·native endpoint 재계산|
| Physical 별도 검산 |144checks, 최대 오차2.082e−16.20-cell 동시 inflation의 독립 재계산은 범위 밖|
| MAPSCALE 자체 QA |19항목(종합포함), F1 17360개, feature1880개, learned mask2320개, 실제 cost replay576개|
| PrePlan 자체 QA |17checks,64512 policy-root rows,lower 오차0, 명시된 H-poison 범위|
| Twin 별도 검산 |113checks,320roots,108cached blocks/17280plan records,18개 probe선택·CI 재현|

별도 MAPSCALE 검산 결과와 전역 최종 점검은 함께 제공하는 QA·정정 보고서에 정리했다. 재검산 PASS는 과학적 우위 PASS와 다르다. Calibration 또는 confirmation을 실행하지 않은 경로를 검증 완료로 표시하지 않았다.

표시상 정정은 과학적 원시 결과를 보존하면서 별도 ledger에 기록했다. Physical IIT의 generic status, external response의 유효 N, MAPSCALE 최초 보고서의 범위 설명, PrePlan의 실험 전 toy QA 수정 내용을 원문과 함께 제공한다.

## 6. 이 결과가 정하는 다음 우선순위

이번 실행의 채택 판단은 이미 완료했다. 아래는 향후 연구 질문이며 이 보고서에 없는 추가 실험을 실행한 것으로 해석하지 않는다.

1. MAPSCALE: 동일 source에서 단순 관측 규칙과 learned router를 비교해 학습의 추가 가치를 분리한다. 이후 probability도 변화하는 전체 pipeline 평가가 필요하다.
2. Physical: Root-aware 정책의 response·tail tradeoff를 유지한 채 무엇을 더 관측해야 하는지 검토한다. Native는 선택 checkpoint의 mean 효과를 넘어 tail·개입 범위 일반화를 별도로 검증해야 한다.
3. PrePlan: Soft utility와 hard action의 차이를 분리하는 objective/temperature/ensemble 대조가 우선이다. 이번 결과에 맞춘 penalty 재튜닝을 기존 성공으로 바꾸지 않는다.
4. Twin: Future Monte Carlo 잡음과 관측 feature의 정보량을 구분하는 실험이 우선이다. 고정 모델을 더 복잡하게 만들기 전에 기존 작은 point 이익의 불확실성을 줄일 설계가 필요하다.

## 7. 근거와 문헌

실험 수치의 권위 있는 근거는 이 패키지의 동결 protocol, 원시 배열, saved models, 결과 JSON과 검수 script다. 아래 논문은 설계 배경이며 해당 논문의 이론 보장이나 성과를 이 실험의 성과로 가져오지 않았다.

- Angelopoulos et al., Learn then Test: https://arxiv.org/abs/2110.01052
- Yeh et al., End-to-End Conformal Calibration for Optimization Under Uncertainty: https://arxiv.org/abs/2409.20534
- Mao et al., Mastering Multiple-Expert Routing: https://proceedings.mlr.press/v267/mao25c.html
- Hay et al., Selecting Computations: Theory and Applications: https://arxiv.org/abs/1207.5879
- Li et al., On the Identifiability of Causal Abstractions: https://proceedings.mlr.press/v258/li25g.html

다음 부록은 네 프로젝트의 전체 방법·표본·비교·결과·검수 보고서다.

## 부록 A. Physical-Causal

원문 근거: `physical_causal/RESULTS_KO.md`.


### 1. 결과와 채택 판정

External root-aware gate는 실제 구현과 새 확인 실험까지 완료했지만 최종 tail 기준을 통과하지 못했다. 최종 판정은 NO_GO_CONFIRMATION이며 기존 기준선을 유지한다.

Native는 실제 하나의 checkpoint를 선택한 후 그 checkpoint의 command별 identity와 대조 subspace 대비 효과를 검증했다. Factual checkpoint97, frozen weighted subspace, alpha0.1은 calibration과 confirmation의 연구 기준을 모두 통과했다. IIT checkpoint97, configured subspace, alpha0.1625는 calibration24A identity 상한에서 실패하여 confirmation 채택 평가를 진행하지 않았다.

이 결과는 새로운 subspace·encoder·adapter 학습의 성과가 아니다. 기존 동결 모델에서의 선택·검증 연구이며, v0.10 결과와 실패 판정은 보존했다.

### 2. 실제 변경

#### External

기존16개 history-local 관측 feature와 HGB/joint0.20 predictor를 고정했다. 동일한 새 training5120roots로 두 gate를 학습했다.

- History comparator: StandardScaler와 class-balanced LogisticRegression,17개 선형 파라미터.
- Root-aware policy: 동일 scaler와17개 선형 sigmoid 파라미터. 두 world 각각 HGB/joint를 선택하는 네 조합의 실제 root 비용을 계산하고, 그 확률적 기대 response를 제약하에서 최적화했다.

Root-aware 학습 제약은 paired-root7A tail event 차이<=0, MSE차이<=0, 각20cell MAE차이<=0.1A다. SLSQP 한 번,141 iterations로 수렴했다. Analytic gradient의 finite-difference 최대 오차는1.6821e-11이다. Soft expected tail차이는5.4224e-12로 수치 허용 내에 있었고, response차이는−0.078933A였다. 이 수치는 training soft policy의 값이며 실제 hard policy 성과와 구분한다.

새 training에 자연분포에서 얻은 harmful history는18/10240이었다. 특별한 event oversampling은 없고 두 gate의 training 자료가 같으므로 목적함수 변경과 sampling변경을 섞지 않았다. 학습된 score는 실제 harm 발생 확률이나 보장으로 해석하지 않는다.

Development에서 train-score quantile 후보 중 hard threshold를 선택했고, 새 calibration에서 고정 정책의 point guard를 확인했다. Root gate는 두 단계를 통과한 후에만6400 새 confirmation roots를 생성했다. 확인 결과로 threshold를 다시 고르지 않았다.

#### Native

세 기존 checkpoint17/43/97 및 factual/IIT representation의 frozen weighted/profiled/configured 방향을 비교했다. Discovery384roots에서 기존57-alpha grid로 각 command의 mean identity<=0.08A를 만족하는 strength를 골랐다. Development192roots에서 하나의 checkpoint/direction/alpha를 선택했다.

대조군은 no-op, frozen random subspace, 해당 후보와 직교하는 고정 rank-two subspace다. Random/orthogonal control은 후보와 같은 alpha를 사용한다. 실제 달성한 identity가 같은 대조군은 아니다. 직교 방향을 의미론적인 nuisance causal variable로 부르지 않는다.

선택 후 calibration384roots와 confirmation768roots에서16/24A command를 평가했다.16/24A는 이번 선택에서 제외되었지만 과거 adapter학습에 포함된 값이다.

### 3. 새 자료와 실행 범위

| Branch | Training/discovery | Development | Calibration | Confirmation | 합계 |
|---|---:|---:|---:|---:|---:|
| External |5120|1280|2560|6400|15360|
| Native |384|192|384|768|1728|

총17088개의 새 독립 root를 생성했다. 두 branch를 통합한 성능 표본 수로 사용하지 않는다. External은 각 group에 같은 수를 생성하고 root 안의 두 world와 네 command를 함께 평가한다. Native confirmation은 identity256roots와 effect512roots다.

- History classifier fit1, root-policy SLSQP optimization1.
- Predictor/encoder/adapter/subspace fit0.
- Numerical threads1/process, CPU, GPU 사용0.
- 본 실행 elapsed53.4541초. 공유 host 시간이며 production benchmark가 아니다.
- 모든 새 root full ID와 first64-bit seed key를 접근 가능한 v08/v09/v10 및 새 role과 비교해 중복0을 확인했다.

### 4. External 확인 결과

모든 수치는 동일6400confirmation roots에서 HGB 대비 비교다. 응답 오차는 A/B response를 사용한다.

| Policy | Response MAE A | Response Δ upper A | MSE Δ upper A² | Max20cell Δ upper A | Root harm | Root avoidance | Tail Δ point pp | Tail Δ upper pp | 최종 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 새 history gate |1.948229|−0.055940|−0.020610|0.049661|14|5|0.140625|0.792534|FAIL|
| 새 root-aware gate |1.953952|−0.051081|−0.007521|0.027699|6|3|0.046875|0.594820|FAIL|
| Frozen v10 gate |1.945546|−0.058066|−0.017319|0.052621|24|8|0.250000|0.994071|FAIL|

기존 tail 허용 상한은0.5pp다. Root-aware gate의 상한0.594820pp가 이를 넘기 때문에 평균 성과와 shape 조건을 통과해도 채택하지 않는다.

같은 새 training 자료의 history gate와 비교하면 root harm이14건에서6건으로 줄었지만 avoidance도5건에서3건으로 감소했다. Net tail point 차이는−0.09375pp다. 이에 대응하여 response MAE는0.005722A 커졌고 기술적95% paired interval은[0.000997,0.010365]A다.

Root-aware minus history tail difference의 보수적 상한은+0.460897pp다. 따라서 tail point가 낮다는 이유로 통계적으로 엄격한 tail 우월성을 주장하지 않는다. 해당 비교의0.5pp noninferiority 표시는 HGB 대비 primary gate의 실패를 대체하지 않는다.

Root-aware 방법은 현재 표본에서 tail과 response의 tradeoff를 바꿨다. 모든 성능 지표를 개선한 것으로 해석하지 않는다.

### 5. Native 확인 결과

각 단계의 여섯 endpoint와 두 representation에 대해1−0.05/12=0.9958333 one-sided bootstrap upper를 사용했다. 선택은 development에서 고정했다. Bootstrap은 fixed simulator/model조건의 근사 추론이다.

#### Factual checkpoint97, weighted U, alpha0.1

| Endpoint | Confirmation point | One-sided upper | 기준 |
|---|---:|---:|---|
| Mean identity A |0.038780|0.046898|<=0.1|
| 16A mean identity A |0.010420|0.016413|<=0.1|
| 24A mean identity A |0.067141|0.081119|<=0.1|
| Effect minus no-op A |−0.235204|−0.215944|<−0.02|
| Effect minus random A |−0.305175|−0.282060|<−0.02|
| Effect minus orthogonal A |−0.188432|−0.173837|<−0.02|

Raw effect MAE는2.717142A다. Calibration과 confirmation 모두 여섯 조건을 통과했다.

다만 mean/per-command mean guard가 모든 root의 identity를 제한하는 것은 아니다. Identity CVaR90은0.148271A이고, identity root mean이0.1A를 초과한 비율은10.546875%, 한 world-command라도0.1A를 초과한 비율은32.421875%다. 이런 tail을 숨기지 않으며 operational safety나 causal uniqueness를 주장하지 않는다.

#### IIT checkpoint97, configured U, alpha0.1625

Calibration mean identity는0.045645A이고,24A mean identity는0.082712A였다. 하지만24A identity 상한0.106437A가0.1A를 넘었다. 따라서 calibration FAIL이며 확인 단계의 채택 대상에서 제외했다.

현재 results.json의 해당 confirmation status는 helper의 일반 문구 NO_DEVELOPMENT_SELECTION이다. 실제 이유는 development 탈락이 아니라 calibration 실패다. 원래 값을 보존하고 PRESENTATION_CORRECTIONS.json에 NO_CONFIRMATION_ADOPTION_AFTER_CALIBRATION_FAIL로 정확히 설명했다. 수치·판정·배열·동결 코드는 변경하지 않았다. 공유 confirmation 배열에는 이 branch의 사용되지 않은 동결 예측이 있지만, 추가 선택이나 확인 통과 주장에 사용하지 않았다.

### 6. 해석과 다음 조건

1. Root 단위 목적함수 정렬은 실제로 gate의 선택을 바꾸고 일부 위험을 줄였다. 하지만 최종0.5pp tail tolerance는 충족하지 못했으므로 external baseline은 유지한다.
2. 현재 자료에서 response 손실과 tail 감소가 함께 관찰된다. 다른 threshold를 confirmation에서 다시 선택하거나 실패를 표본 부족만으로 설명하지 않는다.
3. Native factual의 단일 checkpoint 결과는 실제 사용 단위에서 효과·identity·대조 subspace를 확인한 제한적 연구 증거다. 학습된 새 causal representation, 모든 checkpoint 일반화, matched-identity superiority, real-world transfer를 증명하지 않는다.
4. IIT calibration 실패를 유지한다. 기존 v10의 direction optimizer 확대 prerequisite도 소급 변경하지 않는다. 이번에 새 native optimizer는 실행하지 않았다.
5. 후속 연구에는 각 변경에 맞는 새 사전 고정 설계와 독립 자료가 필요하다. 이번 결과를 확정된 신규 알고리즘 성과로 자동 전환하지 않는다.

### 7. QA

verify.py의33개 검사가 통과했다. 동결 코드와 source hashes, fresh-root disjointness, training-only scaler, analytic gradient, soft objective, hard policy replay, source-independent binomial tail 계산, native calibration/confirmation의 모든 endpoint를 확인했다.

Development1280roots의 truth/group/id를 바꾸고 원래 observed history만 유지했을 때 external feature와 predictor 출력이 정확히 동일했다. 이는 해당 정보가 inference에 들어가지 않음을 검증한다. 전반적인 연구적 재현·외부 독립 실험 또는 finite-sample coverage 증명과는 구분한다.

Run code, 초기 code copy, protocol, raw arrays, fitted gate model, solver trace, events, 전체 결과와 correction ledger를 보존했다. 확인 후 source/threshold/gate 수정0, 과학적 실행 재시도0이다.

## 부록 B. MAPSCALE

원문 근거: `mapscale/RESULTS_KO.md`.


### 1. 결과와 해석

최종 연구 상태: `RESEARCH_GATE_PASS`.

본 실험은 base probability와 target을 고정한 synthetic segmentation postprocessing 연구다. 기존 photometric repair를 유지하면서 raw probability 경로를 선택할 수 있게 만들고, 관측 정보만 사용하는 cheap selector를 학습했다. 실제 영상·native MAPSCALE·physical dynamics·production 성능·방법론 참신성은 NOT VERIFIED다.

### 2. 고정한 설계

- Baseline predictor, 기존 repair, v09 selector는 고정했다. 새 학습은 cheap selector와 full-bank diagnostic selector 두 개다.
- 두 selector는 동일한 HistGradientBoostingRegressor 설정을 사용한다. Cheap 입력은 image/probability/photometric 관측량 19개, full diagnostic 입력은 74개다.
- Training에는 중복 reference view를 제외한 4개 view × 5 pairs를 사용하며 source root 총 weight는 1이다.
- Pair target은 raw F1 minus repair F1이고, 정책 선택·확인은 root 전체 F1로 수행한다.
- Main 네 조건은 기존 구성이다. ID stress는 파장 2/4, 새 confirmation의 parameter holdout은 파장 3/5다. Root, phase, noise는 모두 새로 생성한다.
- Stress 생성 시 source motion을 사용하되 gate에는 실제 motion, wavelength, group, condition, root ID, truth를 넣지 않는다.
- Cheap gate는 direct-model 실행 전에 경로를 고른다. Full diagnostic은 전체 bank가 필요한 별도 비교군이다.

### 3. 자료와 계산

| 역할 | 실제 independent roots | 조건 수 | 역할 |
|---|---:|---:|---|
| train | 80 | 6 | train |
| development | 40 | 6 | development |
| calibration | 60 | 6 | calibration |
| confirmation | 100 | 8 | 새 독립 확인 |

새 source roots 280개, 새 selector fits 2개. CPU numerical threads 1, GPU 사용 0. 본 실행 elapsed 877.74초이며 별도 QA 시간은 포함하지 않는다.

5개 pair와 condition view는 같은 root의 반복 측정이다. 조건 수나 pair 수를 독립 표본 수에 곱하지 않는다.

### 4. Training과 development

Training coherent raw/repair oracle의 stress 평균 headroom은 22.609045pp이며, 양의 headroom은 80/80 roots였다. 이는 truth 기반 진단이고 실제 정책 성능이 아니다.

- cheap: eligible=True, threshold=0.1. Threshold는 predicted F1 difference 단위이며 사건 확률이 아니다.
- full: eligible=True, threshold=0.01. Threshold는 predicted F1 difference 단위이며 사건 확률이 아니다.

Main development 조건별 평균 ΔF1≥−0.0001은 기존 guard를 유지한 것이다. 새 stress 조건의 최소 이익과 calibration/confirmation family는 첫 fresh draw 이전에 protocol에 고정했다. Confirmation 결과로 threshold를 다시 고르지 않았다.

### calibration: root 단위 결과

Primary 전체 gate: PASS. Family=6, one-sided alpha=0.05/6, 20,000 stratified paired-root bootstrap.

| 조건 | Repair F1 | Cheap F1 | Cheap Δ pp | 조정 하한 pp | 음의 변화 roots | Full diagnostic F1 | Gate |
|---|---:|---:|---:|---:|---:|---:|---|
| clean_registration | 0.997163240 | 0.997163240 | 0.000000 | 0.000000 | 0/60 | 0.997163240 | PASS |
| noise_registration | 0.930467911 | 0.930467911 | 0.000000 | 0.000000 | 0/60 | 0.930467911 | PASS |
| clean_injected | 0.997163240 | 0.997163240 | 0.000000 | 0.000000 | 0/60 | 0.997163240 | PASS |
| noise_injected | 0.930467911 | 0.930467911 | 0.000000 | 0.000000 | 0/60 | 0.930467911 | PASS |
| periodic_id | 0.185028555 | 0.422629793 | 23.760124 | 21.264304 | 2/60 | 0.423000760 | PASS |
| periodic_noise_id | 0.200376939 | 0.422794677 | 22.241774 | 20.860775 | 0/60 | 0.422413716 | PASS |

Main은 adjusted lower≥−0.0001, stress는 adjusted lower>0 및 평균 ΔF1≥0.0005가 기준이다. Main 허용폭은 0.01pp, stress 최소 평균 개선은 0.05pp다.

### confirmation: root 단위 결과

Primary 전체 gate: PASS. Family=8, one-sided alpha=0.05/8, 20,000 stratified paired-root bootstrap.

| 조건 | Repair F1 | Cheap F1 | Cheap Δ pp | 조정 하한 pp | 음의 변화 roots | Full diagnostic F1 | Gate |
|---|---:|---:|---:|---:|---:|---:|---|
| clean_registration | 0.997685079 | 0.997685079 | 0.000000 | 0.000000 | 0/100 | 0.997685079 | PASS |
| noise_registration | 0.930846742 | 0.930846742 | 0.000000 | 0.000000 | 0/100 | 0.930846742 | PASS |
| clean_injected | 0.997685079 | 0.997685079 | 0.000000 | 0.000000 | 0/100 | 0.997685079 | PASS |
| noise_injected | 0.930846742 | 0.930846742 | 0.000000 | 0.000000 | 0/100 | 0.930846742 | PASS |
| periodic_id | 0.187124378 | 0.430152095 | 24.302772 | 22.461805 | 0/100 | 0.430348870 | PASS |
| periodic_noise_id | 0.202611349 | 0.429801060 | 22.718971 | 21.693034 | 0/100 | 0.430348870 | PASS |
| periodic_ood | 0.199507538 | 0.430348870 | 23.084133 | 21.022356 | 1/100 | 0.428927034 | PASS |
| periodic_noise_ood | 0.201024361 | 0.426916317 | 22.589196 | 21.318929 | 0/100 | 0.430348870 | PASS |

Main은 adjusted lower≥−0.0001, stress는 adjusted lower>0 및 평균 ΔF1≥0.0005가 기준이다. Main 허용폭은 0.01pp, stress 최소 평균 개선은 0.05pp다.

확인 자료의 Main은 100 independent roots × 4 conditions = 400 root-condition views이며, repair 대비 cheap mask가 달라진 view는 0개다. 이 범위의 실제 mask 동일성과 미래 모집단 비열화 보장은 구분한다.

Stress의 최종 cheap F1은 0.426916–0.430349다. 큰 pp 개선은 약 0.19–0.20 수준의 repair 실패에서 약 0.43 수준으로 회복한 결과이며, stress의 절대 성능이 Main 수준에 도달한 것은 아니다.

### 5. 실제 비용과 mask 재현

| 범위 | 구현 | Median ms | P90 ms | 평균 direct-model calls | Replays |
|---|---|---:|---:|---:|---:|
| Main | repair_lazy | 53.718 | 147.018 | 2.5000 | 96 |
| Main | cheap_router_lazy | 53.237 | 155.184 | 2.5000 | 96 |
| Main | full_router_bank | 583.773 | 1197.264 | 35.0000 | 96 |
| ID stress | repair_lazy | 46.187 | 194.609 | 2.1250 | 48 |
| ID stress | cheap_router_lazy | 3.534 | 8.489 | 0.0000 | 48 |
| ID stress | full_router_bank | 547.511 | 1373.771 | 35.0000 | 48 |
| Parameter holdout | repair_lazy | 45.071 | 93.735 | 2.5000 | 48 |
| Parameter holdout | cheap_router_lazy | 3.677 | 16.698 | 0.0000 | 48 |
| Parameter holdout | full_router_bank | 511.454 | 780.491 | 35.0000 | 48 |

실제 lazy/full-bank 실행으로 576개 mask를 저장 mask와 정확히 비교했다. Cheap timing에는 photometric 처리, 19개 feature 생성, gate 및 필요한 predictor 실행을 모두 포함한다. Shared host의 CPU 기술통계이며 production latency나 처리량 보장이 아니다.

Main과 stress 비용을 분리해서 해석해야 한다. Main에서 raw를 선택하지 않더라도 gate feature 계산의 추가 비용은 발생한다. Direct-model 호출 수는 전체 연산량 또는 모든 모델 호출 수와 같지 않다.

### 6. QA와 한계

구현·자료·metric QA: PASS.

| 항목 | 결과 |
|---|---|
| frozen_dependencies_unchanged | PASS |
| frozen_code_unchanged | PASS |
| initial_source_retained | PASS |
| planned_seed_unique | PASS |
| historical_seed_disjoint | PASS |
| all_saved_metrics_recomputed | PASS |
| features_reconstructed_from_observations | PASS |
| model_predictions_exact_replayed | PASS |
| raw_repair_oracle_checked_all32_combinations | PASS |
| reference_injection_invariance | PASS |
| actual_source_roots_match_counter | PASS |
| root_files_match_counter | PASS |
| actual_splits_disjoint | PASS |
| calibration_root_family_intervals_recomputed | PASS |
| confirmation_root_family_intervals_recomputed | PASS |
| cost_includes_mask_replay | PASS |
| cheap_router_direct_calls_at_most5 | PASS |
| no_new_predictor_refits | PASS |
| all_checks_pass | PASS |

재검산: 17360개 F1, 1880개 observed feature 배열, 2320개 learned-policy masks. 각 root/view의 raw/repair oracle은 32개 조합을 전수 비교했다.

- Interval은 고정 모델·source의 조건부 percentile 근사다. Main에서 관측된 변화가 0이면 empirical interval도 0이 될 수 있으며 모집단 zero harm의 증명은 아니다.
- Primary family는 cheap policy의 조건별 endpoint다. Full diagnostic 결과는 별도 진단이며 cheap/full 합동 family의 보장을 주장하지 않는다.
- Stress의 평균 개선과 개별 root의 개선은 다르다. 표의 negative roots를 함께 보고한다.
- Periodic parameter holdout은 새로운 파장 값에 대한 검증이다. 새로운 물리 과정이나 실제 센서 분포에 대한 검증이 아니다.
- Pair loss를 학습하고 root F1로 평가했다. Root oracle과의 잔여 차이는 실행 가능한 추가 개선으로 보장되지 않는다.
- Raw route 추가와 supervised selection의 결합을 평가했다. 이 결과만으로 학습 기반 routing의 필요성, 단순 deterministic raw rule에 대한 우월성 또는 학술적 참신성을 입증하지 않는다.
- 과거 Waymo/ABC 검증 성과와 본 synthetic 실험을 합치거나 동일 데이터 성과로 표현하지 않는다.

### 7. 보존

V08/V09/V10 source, models, 기존 scientific decisions를 변경하지 않았다. 본실험 최초 코드·protocol은 initial_versions에, hash와 provenance는 freeze.json에 보존했다. Outcome-driven method/threshold/gate 재튜닝은 수행하지 않았다. 원래 repair는 검증된 기준선으로 유지한다. 연구 gate 통과는 실제 배포 승인과 구분한다.

## 부록 C. PrePlan

원문 근거: `preplan/RESULTS_KO.md`.


### 1. 최종 판단

새 bounded residual head의 own-q decision objective를 실제 구현하고, 3개 독립 training replica와 7,680개의 새로운 synthetic source root에서 실험했다. 개발 gate는 실패했다. 최종 결정은 NO_ADVANCE_KEEP_BASELINE이며, 사전에 정한 중단 규칙에 따라 factorial과 외부 confirmation 자료는 생성하지 않았다. 기존 v0.10의 실패 판정과 원본 성과는 변경하지 않았다.

### 2. 실제 변경과 비교 조건

기존 forecaster, geometry, 네 action, scale, hard action rule 및 source를 보존했다. 각 fold의 T1에서 학습한 기존 HGB pilot 위에 84-parameter action-block linear head를 연결하고, tanh로 standardized residual correction의 절대 크기를 0.5 이하로 제한했다. 최종 center는 네 component의 산술평균이며, 외부 calibration에서 exact own-q를 계산한다.

Ordinary와 decision head는 같은 관측 feature, T1 scaler, 파라미터 수, correction cap, zero initialization, 최대 150회 L-BFGS-B budget을 사용했다. Ordinary는 T1+T3의 smooth 0.9 pinball residual loss와 ridge를 최소화한다. Decision은 같은 항에 T2의 exact own-q를 통과한 T3 soft progress/unsafe objective를 추가한다. Internal q는 active order statistic의 piecewise gradient를 이용했다. 최종 평가는 exact quantile과 원래 hard action으로 수행했다.

두 arm의 최대 budget은 같지만 실제 수렴 iteration 수는 같지 않다. Decision objective의 unsafe multiplier20과 temperature0.25m는 첫 draw 전에 고정했다. 이 상수들의 최적성이나 해당 값 때문에 실패했다는 인과적 결론은 입증하지 않았다.

기존 full/local HGB, v09 weighting controls, v10 selected_fragile_plus와 세 matched controls, uncorrected pilot ensemble을 같이 평가했다. 총 21개 policy를 보존·평가했다.

### 3. 데이터와 실행량

각 development replica는 train1,024/calibration512/evaluation1,024 independent source roots를 사용했다. 세 replica 합계는 train3,072/calibration1,536/evaluation3,072, 총7,680이다. Root마다 생성된 agent3개는 독립 N에 더하지 않았다. 이전 접근 가능한 76,994개 source seed와 중복이 없었다.

| 실행 | 실제 횟수 |
|---|---:|
| 기존 규격 HGB 학습 |72|
| Held-label poison용 HGB 재학습 |6|
| 신규 residual optimizer 학습 |24|
| Poison용 신규 optimizer 재학습 |6|
| 신규 scaler fit |30|
| 새로운 forecaster/geometry fit |0|

HGB와 residual optimizer를 합하면108회이며, 이 중12회는 poison QA다. Scaler30회는 별도 집계다. GPU0, numerical threads1/process다. 본실험 실행시간은 109.515677초이며, 뒤에 수행한 재검산·기전 진단 시간은 포함하지 않았다.

### 4. 최종 실행 정책의 실제 개발 결과

| Replica | Full baseline progress(m) | Ordinary progress(m) | Decision progress(m) | Decision−baseline(m) | Decision−ordinary(m) | Candidate support 상한(m) |
|---|---:|---:|---:|---:|---:|---:|
|0|21.544921875|21.498046875|21.416015625|-0.128906250|-0.082031250|0.000000000|
|1|21.714843750|21.697265625|21.632812500|-0.082031250|-0.064453125|0.011718750|
|2|21.492187500|21.539062500|21.310546875|-0.181640625|-0.228515625|0.000000000|

Decision의 baseline 대비 replica 평균 변화는 -0.130859375m, ordinary 대비는 -0.125000000m다. 세 replica 모두 두 비교군보다 progress가 낮았다. 이 평균은 기술통계이며 서로 다른 학습 모델을 합친 root-level 신뢰구간이 아니다.

Baseline 대비 action이 달라진 root는12/7/15개였다. 34개 action 변경 모두 progress 감소였으며 증가한 root는0이었다. Candidate unsafe는각 replica0이었고, baseline unsafe1/0/0 대비 첫 replica에서1건을 피했다. Ordinary unsafe0/1/0 대비 두 번째 replica에서1건을 피했다. 이는 관측된 안전·성과 tradeoff이며 모집단 위험 비증가나 안전성 우위를 증명하지 않는다.

Support 상한은 해당 후보가 실제로 action을 바꾼 개발 표본에서의 truth-only 낙관적 값이다. 값0/0.01171875/0은 모두 기존0.05m 실용 기준보다 작다. PrePlan 전체나 다른 정책의 개선 불가능성에 대한 상한은 아니다.

### 5. 왜 진행하지 않았는가

사전 gate의 mean positive, 2/3 positive, 후보 changed-support 조건이 모두 실패했다. 관측된 new unsafe0 조건만 통과했다. 결과를 보고 threshold, penalty, q, 표본수 또는 gate를 조정하지 않았다.

통과했다면 모델·calibration2×2의 진단과 새 train/calibration/guard/test를 갖는3개 confirmation을 실행하도록 코드에 구현했다. 해당 경로는 실행하지 않았으므로 그 경로의 결과·통계 검증을 PASS라고 표시하지 않는다.

### 6. 기전 분석

첫째, optimizer가 전혀 학습하지 못한 실패로 설명할 수 없다. Ordinary12개와 decision12개의 실제 component fit 모두 optimizer success를 반환했다. Decision의12개 component 모두 초기값보다 학습 loss가 낮아졌고, T3의 soft net utility도 증가했다. 그러나 각 component의 제외된 H에서 hard progress는12개 모두 감소했다.

둘째, 최종 ensemble의 external own-q와 hard action에서도 손실이 지속됐다. 이는 현재 soft objective에서 얻은 개선이 제외된 root의 hard decision과 최종 재보정 정책의 개선으로 전달되지 않았다는 관찰이다. Unsafe penalty, temperature, feature 표현력, q의 순위 변화, fold ensemble에 따른 영향을 각각 분리한 실험은 아니므로 특정 한 원인을 확정하지 않는다.

셋째, 최종 q는 다음과 같다.

| Replica | Full baseline q | Ordinary q | Decision q |
|---|---:|---:|---:|
|0|0.355181347|0.374895060|0.423709961|
|1|0.293211833|0.356807609|0.389450384|
|2|0.430552216|0.423523190|0.462758680|

Decision q는 ordinary q보다 모든 replica에서 높았다. 동시에 center 형태 자체도 달라졌다. Center와 q의 교차 조합은 기전 진단이며, 다른 모델의 q를 가져온 배포 정책으로 취급하지 않는다.

| Replica | Center attribution vs ordinary(m) | q attribution vs ordinary(m) | 합계(m) |
|---|---:|---:|---:|
|0|-0.070312500|-0.011718750|-0.082031250|
|1|-0.035156250|-0.029296875|-0.064453125|
|2|-0.193359375|-0.035156250|-0.228515625|

위 attribution은 두 순서 평균에 따른 정확한 분배다. 독립적인 두 인과 효과를 추정한 값이 아니다. Center×q interaction과 absolute interaction도 원시 배열에 별도로 보존했다.

전역 k·scale 이동의 q 상쇄는 인공 수치 검수에서 최대오차4.44e-16으로 확인했다. 실제 학습에서 root별 또는 action별 평균을 강제로 제거하지 않았다. 이 항등식 확인 자체를 성능 개선으로 계산하지 않았다.

### 7. QA와 보존

17개 QA 항목이 모두 PASS다. 저장된3개 replica×21개 policy×1,024 evaluation roots=64,512 policy-root rows의 q, lower, hard action, progress, unsafe, 비교군 차이, support 상한을 재구성했다. Lower 재현오차는0이다.

매 replica에서 한 개 H fold를 순환 선택하여 해당 H의 모든 truth에1000을 더한 뒤 pilot/q와 두 residual component를 재학습했다. Theta와 H prediction 차이는 모두0이었다. 나머지 fold는 역할 집합의 구조적 분리도 검사했다. 모든4개 fold를 실제로 poison 재학습했다고 주장하지 않는다.

두 source root의6개 agent track에 대해 미래와 source label을 바꿔도 forecast·관측 feature·center·scale가 동일함을 확인했다. 전체 데이터에 대해 이 perturbation을 반복한 것은 아니다.

본실험 코드와 protocol은 첫 draw/fit 후 변경0, 접근한 이전 PrePlan 의존성 파일은 byte-identical이다. 인공 gradient QA에서 calibration8개로 exact0.9 quantile을 구하려다 rank 범위를 벗어난 최초 오류는 실제 draw/fit 이전에 발생했다. 인공 QA 크기만20으로 수정했고 실제 protocol 표본수는 유지했다. 최초 코드와 수정 기록을 preflight_initial_source 및 PREFLIGHT_CORRECTIONS.json에 보존했다.

### 8. 후속 판단

현재 candidate는 채택하지 않는다. 이번 실행은 재보정이 남기는 형태를 학습하는 구현을 제공했지만, 그 구현의 성능 우위는 입증하지 못했다. 다음 설계에서 검토할 대상은 soft training utility와 실제 hard-policy 변화의 간격이며, 단순 optimizer iteration 확대나 이번 결과에 맞춘 penalty 재조정으로 성공 판정을 만들지 않는다.

방법론 참신성, 실제 환경 효과, 배포 적합성, 모집단 상대위험 비증가는 NOT VERIFIED다.

### 참고

- 실행 근거: protocol.json, results/protocol_before_any_draw.json, results/dev_0~2/, results/selection_before_any_confirmation.json, results.json, QA.json.
- 선행연구: Christopher Yeh et al., End-to-End Conformal Calibration for Optimization Under Uncertainty, https://arxiv.org/abs/2409.20534. 본 실험은 해당 논문의 이론 보장이나 성과를 자신의 것으로 주장하지 않는다.

## 부록 D. TwinResolve

원문 근거: `twinresolve/RESULTS_KO.md`.


### 1. 결과

최종 상태는 STOP_NO_OBSERVABLE_POLICY_VALUE다. 새 training192 roots와 development128 roots에서 세 probe 구조를 두 price와 세 acquisition-cost 조건에 적용했다. 18개 arm-condition 모두 사전 개발 기준을 통과하지 못했다. 기존 정책을 유지하며 새 stage0 학습, calibration, confirmation은 실행하지 않았다.

실험은 완료되었지만 관측 정보에 기반한 정책의 성능 우위는 확인되지 않았다. 이 결과는 검토한 관측 feature와 정책군에서의 결론이다. 어떠한 관측 기반 정책도 개선할 수 없다는 정리가 아니다.

### 2. 실제 구현과 보존

기존 action, query, continuation, v10 stage1 모델은 고정했다. 새 probe의 target은 동일 root에서 frozen no_query와 on_cost가 얻는 future-mean net objective의 차이다. 음수 이익을 제거하지 않았다.

모델은 checkpoint별·price별·cost별로 분리하여 학습했다.

| Arm | 관측 feature | 모델 |
|---|---:|---|
| ridge_cheap | 기존6개 | StandardScaler + Ridge(alpha10) |
| ridge_expanded | 기존6개 + 추가14개 | 같은 Ridge |
| hgb_expanded | 같은20개 | HGB,60 iterations,5 leaves,early stopping off |

추가 feature는 query 전에 이미 필요한 action prediction과 view0의 통계다. Action gap 분포, action value 분산, 선택 action의 budget 단위와 관측 통계 등을 사용했다. Query 이후 관측값, root ID, latent group, future truth를 입력에 넣지 않았다.

첫 후속 단계는 cheap score로 no_query 또는 on_cost를 고르는 정책의 개발 이익을 확인하는 것이다. 이 단계가 통과했다면 같은 구조로 frozen stage1에 대한 D1 target을 학습하고 독립 calibration에서 조기 중단의 추가 손실을 제한하도록 구현했다.

현재 v10 stage1은 과거의 독립 자료에서 학습한 동결 모델이다. 따라서 새 v11 training root에서 만든 D1은 전부 stage1에 대해 out-of-sample이다. 과거 OOF target을 없애고 같은 training label을 누출한 것이 아니라, stage1 자체를 고정해 target과 실제 후속 정책을 일치시키는 설계다. 이 후속 fit은 개발 gate 실패로 실행하지 않았다.

### 3. 표본과 계산량

| 역할 | Independent roots | Root/context별 future 반복 | 실제 상태 |
|---|---:|---:|---|
| Training |192|8|완료|
| Development |128|16|완료|
| Calibration |계획256|계획32|NOT RUN|
| ID confirmation |계획256|계획32|NOT RUN|
| OOD confirmation |계획256|계획32|NOT RUN|

실제 새 root는320개다. 세 checkpoint, 두 price, 세 cost, 각 root의8개 context와 future 반복을 independent N에 더하지 않았다. 기존512-row calibration source와 simulator는 고정되어 있으며 새로운 실제 차량 관측이 아니다.

새 probe fit54회는 Ridge36회와 HGB18회다. Ridge용 scaler36회는 별도다. Stage0, action, query, continuation, stage1의 새 fit은0이다.

본 실행은 중단 없이515.671356초 진행했다. CPU numerical threads1, GPU0이다. 뒤의 QA·사후 진단 시간은 본 실행 시간에 포함하지 않았다. 공유 host 시간이며 운영 latency 측정이 아니다.

### 4. 사전에 고정한 개발 기준

Training에서 no_query 또는 on_cost 중 하나의 고정 비교 정책을 선택했다. Development에서 각 probe는 다음을 모두 만족해야 했다.

1. 고정 비교 정책 대비 paired root 평균 차이가 음수.
2. 20,000 root-bootstrap의 단측95% 상한이0 미만.
3. 세 고정 checkpoint 중 최소 두 개에서 point 개선.
4. Development의 no_query와 on_cost 두 평균보다 낮은 net objective.
5. Continue와 stop checkpoint-root instance가 각각8개 이상.

세 arm의 개발 선택은 탐색 단계다. 다중 후보 선택 이후의 확정적인 유의성 주장이 아니다. 최종 성능 주장을 위해 독립 calibration/confirmation을 요구하는 설계였으나, 그 단계로 넘어갈 후보가 없었다.

### 5. 실제 개발 결과

다음 표는 가장 단순한 ridge_cheap의 전체 여섯 조건이다. 음수 차이가 이익이며 단위는 정의된 net objective 단위다.

| Price | c | Training에서 고정한 비교군 | Candidate−fixed 평균 | 단측95% upper | 판정 |
|---|---:|---|---:|---:|---|
|0|0|on_cost|−0.000435261|+0.000423972|FAIL|
|0|0.01|on_cost|−0.000843648|+0.000150895|FAIL|
|0|0.05|no_query|−0.000745180|+0.000831293|FAIL|
|5|0|on_cost|−0.000071564|+0.001170432|FAIL|
|5|0.01|on_cost|−0.001049971|+0.000463849|FAIL|
|5|0.05|no_query|+0.000293556|+0.000738175|FAIL|

Expanded Ridge와 expanded HGB를 포함한18개 arm-condition의 upper가 모두0보다 컸다. 일부 point estimate가 낮다는 사실은 보존하되, 표본에서 확인하지 못한 성능 우위를 주장하지 않는다. 모든 세부값과 실제 score·정책 결과는 development_report.json과 development_probe_arrays.npz에 있다.

현재 결과는 단순한 평균 score의 부호가 일부 선택 이익을 보였어도, 사전 기준에서 일관되고 분명한 이익을 확보하지 못했다는 뜻이다. 실패 원인을 feature 정보 부족, 모델 용량 부족 또는 표본 부족 중 하나로 확정하지 않았다.

### 6. Oracle와 future 잡음의 추가 진단

동일 future 평균으로 두 경로를 고르고 평가한 oracle은 고정 정책보다 큰 이익을 보였다. 이 값을 실제로 회복 가능한 이익으로 해석하지 않기 위해, 이미 저장한16개 future 반복을8개씩 나누어 양방향 교차 평가했다. 새 source draw나 model fit은 없으며 이 분석은 결과 이후의 진단이다.

| Price | c | 동일-future oracle−fixed | 교차-future oracle−fixed |
|---|---:|---:|---:|
|0|0|−0.009508|−0.003657|
|0|0.01|−0.010463|−0.004484|
|0|0.05|−0.010185|−0.004616|
|5|0|−0.008783|−0.004603|
|5|0.01|−0.009772|−0.005544|
|5|0.05|−0.007812|−0.003533|

한 half에서 선택한 경로를 다른 half에서 평가하고 반대 방향도 평균했다. 이렇게 동일 평가 결과를 선택에 재사용하는 영향을 줄였을 때, oracle 이익은 이 표본에서 작아졌다. 교차 oracle도 미래 정보를 사용하는 privileged selector이므로 배포 가능한 정책이 아니다.

Original development_report의 split_future_oracle_mean은 한 방향의 절대 objective다. 이를 full-future의 baseline 절대 평균과 직접 비교하지 않았다. 위 표는 같은 평가 자료의 fixed comparator와 paired 비교한 대칭 진단이다. 초기 scientific JSON을 수정하지 않고 POSTHOC_FUTURE_NOISE_DIAGNOSTIC.json에 따로 저장했다.

Root 단위 future 잡음 분산과 root 간 관측된 gain 분산도 별도로 저장했다. 이 작은 진단으로 잡음이 실패의 유일 원인이라고 확정하거나 추가 표본 수를 사후 변경하지 않았다.

### 7. 비용과 후속 정책의 상태

최종 objective는 J+cQ/8이다. J는8개 context objective의 평균이고, c는 합 단위로 정의한 가상 acquisition penalty다. Price5는 electricity-cost objective weight이며 c나 실제 dollar 비용이 아니다. 계산 비용을 임의의 돈 또는 objective로 환산하지 않았다.

조기 중단 정책의 실행 함수는 구현되어 있고, 역사적 root에서 기존 frozen stage1의 views/actions/resource counts와 일치함을 preflight에서 확인했다. 새 stage0 fit, 새로운 threshold calibration, 새로운 confirmation과 새 정책의 compute 절감 성과는 NOT RUN/NOT VERIFIED다. 구현된 조건부 경로가 있다고 해서 그 연구 성과를 완료했다고 표시하지 않는다.

### 8. 독립 수치 검수

별도 검수자가 verify.py를 작성해113개 검사를 통과했다. 기존 Twin 관련1,964개 파일을 global4,006-file manifest와 대조했고, runtime/CSV/CPP도 원본과 해시가 같았다.

320개 raw root의 seed, shape, future 반복 수를 검사했다. Full future mean과 두 half mean 평균의 최대 차이는5.33e-15였다.108개의 cached plan block,17,280개의 checkpoint-root plan record에서 outcome 재계산 오차0 및 budget 준수를 확인했다. 이는 저장된 반복 record 수이며 independent N이나 새 source 수가 아니다.

18개 probe arm-condition의 score, 평균,20,000 bootstrap CI, selection을 재현했다.54개 저장 모델을 대조했고 선택0과 후속 단계 미실행을 확인했다. Feature poison은 각 role/checkpoint/price의 첫·마지막 root24건을 확인한 범위다. 전체320 roots의 poison 재실행으로 표현하지 않는다.

QA 시간4.21초, 새 draw/fit0. QA_PEER.json은 구현·수치 검수이며 독립적인 새 연구 복제나 finite-sample coverage 증명은 아니다.

### 9. 다음 판단

이번 범위에서는 기존 정책을 유지한다. 다음 연구의 우선 질문은 추가 future 반복으로 선택 이익의 noise를 줄이는 것과, 실제 추론 시점의 관측 정보를 늘리는 것 중 어느 쪽이 더 유효한가이다. 현재 결과에 맞춰 threshold 또는 통과 기준을 완화하지 않았다.

방법론 참신성, 현실 일반화, 운영상 비용 절감, 정확한 위험 보장은 NOT VERIFIED다.

### 참고

- 실행 근거: run_initial.py, results/protocol_frozen.json, results/roots, results/plans, results/development_report.json, results/results.json, QA_PEER.json.
- Hay et al., Selecting Computations: Theory and Applications: https://arxiv.org/abs/1207.5879.
- Angelopoulos et al., Learn then Test: https://arxiv.org/abs/2110.01052. 본 실험의 bootstrap이 이 논문의 finite-sample 보장을 자동으로 갖는 것은 아니다.
