# Physical-Causal v0.11 구현·실험·검수

## 1. 결과와 채택 판정

External root-aware gate는 실제 구현과 새 확인 실험까지 완료했지만 최종 tail 기준을 통과하지 못했다. 최종 판정은 NO_GO_CONFIRMATION이며 기존 기준선을 유지한다.

Native는 실제 하나의 checkpoint를 선택한 후 그 checkpoint의 command별 identity와 대조 subspace 대비 효과를 검증했다. Factual checkpoint97, frozen weighted subspace, alpha0.1은 calibration과 confirmation의 연구 기준을 모두 통과했다. IIT checkpoint97, configured subspace, alpha0.1625는 calibration24A identity 상한에서 실패하여 confirmation 채택 평가를 진행하지 않았다.

이 결과는 새로운 subspace·encoder·adapter 학습의 성과가 아니다. 기존 동결 모델에서의 선택·검증 연구이며, v0.10 결과와 실패 판정은 보존했다.

## 2. 실제 변경

### External

기존16개 history-local 관측 feature와 HGB/joint0.20 predictor를 고정했다. 동일한 새 training5120roots로 두 gate를 학습했다.

- History comparator: StandardScaler와 class-balanced LogisticRegression,17개 선형 파라미터.
- Root-aware policy: 동일 scaler와17개 선형 sigmoid 파라미터. 두 world 각각 HGB/joint를 선택하는 네 조합의 실제 root 비용을 계산하고, 그 확률적 기대 response를 제약하에서 최적화했다.

Root-aware 학습 제약은 paired-root7A tail event 차이<=0, MSE차이<=0, 각20cell MAE차이<=0.1A다. SLSQP 한 번,141 iterations로 수렴했다. Analytic gradient의 finite-difference 최대 오차는1.6821e-11이다. Soft expected tail차이는5.4224e-12로 수치 허용 내에 있었고, response차이는−0.078933A였다. 이 수치는 training soft policy의 값이며 실제 hard policy 성과와 구분한다.

새 training에 자연분포에서 얻은 harmful history는18/10240이었다. 특별한 event oversampling은 없고 두 gate의 training 자료가 같으므로 목적함수 변경과 sampling변경을 섞지 않았다. 학습된 score는 실제 harm 발생 확률이나 보장으로 해석하지 않는다.

Development에서 train-score quantile 후보 중 hard threshold를 선택했고, 새 calibration에서 고정 정책의 point guard를 확인했다. Root gate는 두 단계를 통과한 후에만6400 새 confirmation roots를 생성했다. 확인 결과로 threshold를 다시 고르지 않았다.

### Native

세 기존 checkpoint17/43/97 및 factual/IIT representation의 frozen weighted/profiled/configured 방향을 비교했다. Discovery384roots에서 기존57-alpha grid로 각 command의 mean identity<=0.08A를 만족하는 strength를 골랐다. Development192roots에서 하나의 checkpoint/direction/alpha를 선택했다.

대조군은 no-op, frozen random subspace, 해당 후보와 직교하는 고정 rank-two subspace다. Random/orthogonal control은 후보와 같은 alpha를 사용한다. 실제 달성한 identity가 같은 대조군은 아니다. 직교 방향을 의미론적인 nuisance causal variable로 부르지 않는다.

선택 후 calibration384roots와 confirmation768roots에서16/24A command를 평가했다.16/24A는 이번 선택에서 제외되었지만 과거 adapter학습에 포함된 값이다.

## 3. 새 자료와 실행 범위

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

## 4. External 확인 결과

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

## 5. Native 확인 결과

각 단계의 여섯 endpoint와 두 representation에 대해1−0.05/12=0.9958333 one-sided bootstrap upper를 사용했다. 선택은 development에서 고정했다. Bootstrap은 fixed simulator/model조건의 근사 추론이다.

### Factual checkpoint97, weighted U, alpha0.1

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

### IIT checkpoint97, configured U, alpha0.1625

Calibration mean identity는0.045645A이고,24A mean identity는0.082712A였다. 하지만24A identity 상한0.106437A가0.1A를 넘었다. 따라서 calibration FAIL이며 확인 단계의 채택 대상에서 제외했다.

현재 results.json의 해당 confirmation status는 helper의 일반 문구 NO_DEVELOPMENT_SELECTION이다. 실제 이유는 development 탈락이 아니라 calibration 실패다. 원래 값을 보존하고 PRESENTATION_CORRECTIONS.json에 NO_CONFIRMATION_ADOPTION_AFTER_CALIBRATION_FAIL로 정확히 설명했다. 수치·판정·배열·동결 코드는 변경하지 않았다. 공유 confirmation 배열에는 이 branch의 사용되지 않은 동결 예측이 있지만, 추가 선택이나 확인 통과 주장에 사용하지 않았다.

## 6. 해석과 다음 조건

1. Root 단위 목적함수 정렬은 실제로 gate의 선택을 바꾸고 일부 위험을 줄였다. 하지만 최종0.5pp tail tolerance는 충족하지 못했으므로 external baseline은 유지한다.
2. 현재 자료에서 response 손실과 tail 감소가 함께 관찰된다. 다른 threshold를 confirmation에서 다시 선택하거나 실패를 표본 부족만으로 설명하지 않는다.
3. Native factual의 단일 checkpoint 결과는 실제 사용 단위에서 효과·identity·대조 subspace를 확인한 제한적 연구 증거다. 학습된 새 causal representation, 모든 checkpoint 일반화, matched-identity superiority, real-world transfer를 증명하지 않는다.
4. IIT calibration 실패를 유지한다. 기존 v10의 direction optimizer 확대 prerequisite도 소급 변경하지 않는다. 이번에 새 native optimizer는 실행하지 않았다.
5. 후속 연구에는 각 변경에 맞는 새 사전 고정 설계와 독립 자료가 필요하다. 이번 결과를 확정된 신규 알고리즘 성과로 자동 전환하지 않는다.

## 7. QA

verify.py의33개 검사가 통과했다. 동결 코드와 source hashes, fresh-root disjointness, training-only scaler, analytic gradient, soft objective, hard policy replay, source-independent binomial tail 계산, native calibration/confirmation의 모든 endpoint를 확인했다.

Development1280roots의 truth/group/id를 바꾸고 원래 observed history만 유지했을 때 external feature와 predictor 출력이 정확히 동일했다. 이는 해당 정보가 inference에 들어가지 않음을 검증한다. 전반적인 연구적 재현·외부 독립 실험 또는 finite-sample coverage 증명과는 구분한다.

Run code, 초기 code copy, protocol, raw arrays, fitted gate model, solver trace, events, 전체 결과와 correction ledger를 보존했다. 확인 후 source/threshold/gate 수정0, 과학적 실행 재시도0이다.
