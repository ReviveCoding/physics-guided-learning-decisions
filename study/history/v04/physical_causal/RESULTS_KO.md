# Physical-Causal v0.4 결과

## 결론

Paired-response loss는 같은 작은 MLP의 response 예측을 개선했다. 그러나 ordinary factual guard를 통과하지 못했고 같은 labels의 HGB와 우월성도 확인되지 않았다. Explicit output contrasts를 제공한 뒤 내부 특징의 추가 진단 가치는 불확실했다. Query-time physical donor는 수치적으로 올바르게 생성됐지만 학습한 subspace는 output-sensitive control보다 나쁘고 identity intervention에 누출을 보였다. 기존 v0.3를 대체하는 전체 채택은 승인하지 않는다.

## 1. Diagnostic test

Primary A/B에서 absolute native response error를 예측하는 MSE다.

| 입력 | MSE A² |
|---|---:|
| Raw observable |6.020291|
| Strong observable |5.824721|
| Strong observable+internal |5.767691|
| Strong observable+fold-local shuffled internal |5.853258|

Internal의 strong observable 대비 상대 감소는0.9791%,95% CI [−1.3789%,3.2320%]다. Shuffled 대비 상대 감소는1.4619%, CI [−1.0823%,3.8377%]다. 두 CI 하한 모두 사전2% 기준을 넘지 못했다. Seed43에서는 strong observable MSE5.619341보다 internal MSE5.749790이 높았다.

Calibration에서도 internal은 strong observable보다 평균0.5819% 나빴고 gate를 통과하지 못했다. 따라서 final test를 보고 acquisition STOP을 재개하지 않았다.

사후 강한 observable 대 raw observable의 MSE 감소 점 추정은3.2485%지만 CI [−2.2510%,8.5833%]다. 이 한 test만으로 explicit contrast의 개선이 확정됐다고 말하지 않는다. 내부 특징을 쓰는 방식이 출력 표현의 이점을 넘어서는지는 여전히 미확인이다.

## 2. Matched repair objective

Development에서 계수0.25가 선택되었다. 계수1은 ordinary factual point guard를 통과하지 못했다. 모든 후보의 model size, initialization, epochs, labeled roots는 동일했다.

| 동일481parameter MLP | A/B response MAE A | Ordinary factual MAE A |
|---|---:|---:|
| Pointwise, lambda0 |2.151803|0.999926|
| 선택한 paired objective, lambda0.25 |1.905825|1.056413|

Primary response 차이는−0.245978 A,95% CI [−0.313129,−0.173225]다. 상대 감소는11.4312%이며 이는 같은 pointwise MLP 대비다. 세 고정 native checkpoint에서의 차이는 각각−0.276936,−0.235338,−0.225660 A였다.

Ordinary factual 차이는+0.056486 A, CI [0.005853,0.108434]다. 허용 margin+0.1 A보다 CI 상한이 크므로 전체 gate는 FAIL이다. Ordinary error 증가의 점 추정과 CI가 모두0보다 크다는 실제 tradeoff도 함께 보고한다. Margin을 결과에 맞춰 늘리지 않았다.

Calibration response도 개선됐지만 ordinary factual 차이+0.109773 A, CI [0.036966,0.177996]가 guard를 통과하지 못했다.

### 기존 HGB와의 사후 문맥 비교

동일 새 training labels와 test에서 residual HGB의 A/B response MAE는1.913968 A다. 선택 MLP1.905825 A와의 차이는−0.008143 A, CI [−0.118572,+0.110012]다. Ordinary factual 차이는−0.020267 A, CI [−0.112462,+0.067325]다.

따라서11.43%를 기존 HGB 또는 전체 기존 프로젝트 대비 개선으로 표시하면 안 된다. 이 결과는 matched architecture 안에서 loss 선택이 중요함을 보여 주며, 현재 강한 repair 대체의 우월성은 입증하지 못했다. 위 HGB 비교는 저장 예측을 이용한 사후 기술분석이고 공식 gate를 바꾸지 않았다.

## 3. Physical alignment

Query-time s8,t,c를 맞춘 유효 donor를 생성했고 test 최종상태 오차는8.88e-16 이하였다. Development에서 rank2가 선택되었다. Native weights를 수정하지 않았다.

다음은 학습에 쓰지 않은 commands16/24에서 changed-p intervention의 signed output effect에 대한 MAE다.

| 개입 | Effect MAE A |
|---|---:|
| Learned rank2 subspace |1.487178|
| Norm-matched random |2.860854|
| Output-sensitive subspace |1.446210|
| Full source activation |1.445201|
| Unpatched |3.017510|

Learned 대 random 차이는−1.373676 A, CI [−1.636490,−1.114305]다. 그러나 output-sensitive 대조군보다+0.040968 A 나쁘며 CI [0.020043,0.060268]다. Full-source보다도+0.041977 A 나쁘다. Random patch보다 좋다는 결과만으로 physical p representation 발견을 주장할 수 없다.

Identity-p pair는 같은 p와 동일 current state를 유지하면서 history를 바꾸었다. Learned intervention의 effect MAE는0.940038 A로, unpatched의 수치적0에 비해 큼을 확인했다. 차이 CI [0.636066,1.318485]는+0.1 A identity guard를 크게 넘는다.

실제 donor histories는 물리적으로 유효하지만 부분 교환된 activation의 on-manifold membership은 NOT VERIFIED다. 현재 alignment 결과는 채택하지 않는다.

## 4. STOP한 확장

Diagnostic와 repair의 calibration gates가 모두 false였다. Current-repair-error selector 및 utility selector를 추가 학습하거나 테스트하지 않았다. Utility fit 수0, 추가 adaptive acquisition label 수0다. Final test 결과를 확인한 후 gate나 selected lambda/rank를 바꾸지 않았다.

## 5. 검수

13개 property 검사와18개 저장결과 검사가 모두 통과했다. MLP analytical gradient와 finite difference의 최대 상대오차는3.72e-11, alignment gradient는5.67e-11이다. Saved model predictions와 저장된 numeric outputs의 최대 차이는0이었다. Native weights와 v0.3 파일 fingerprint는 바뀌지 않았다. 새 split 간 root 중복과 기존 v0.3 roots와의 중복은0이다.

Initial audit에서 NumPy boolean의 stdout JSON serialization 오류가 발생했다. QA 파일은 이미 정상 저장되었고 검사 자체는 통과했다. 출력 부분을 수정했으며 수정 전 audit 파일, QA와 설명을 `initial/01_property_audit_json_print`에 보존했다. 본 실험은 수정 후 시작했고 성능 결과를 재선택하지 않았다.

## 6. 남은 제한

이 결과는 합성 physical challenge population, 세 고정 native checkpoints, 한 MLP initialization, 제한된 candidate grid에서 나왔다. CI는 root uncertainty만 다루며 native-training seed, acquisition seed 및 real-world uncertainty를 포함하지 않는다. 최종 test를 새 hyperparameter 선택에 사용하지 않는다.

현재 발전시킨 부분은 공정한 강한 대조군, 직접적인 response objective, 물리 개입 시점의 명확화, identity leakage를 검출하는 검증 체계다. Native interpretable training loop, 학습 데이터 utility, 실제 산업 deployment 또는 새로운 방법론의 선행성은 아직 입증하지 않았다.
