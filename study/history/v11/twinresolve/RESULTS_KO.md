# TwinResolve v0.11 관측 가능한 선택 가치 실험

## 1. 결과

최종 상태는 STOP_NO_OBSERVABLE_POLICY_VALUE다. 새 training192 roots와 development128 roots에서 세 probe 구조를 두 price와 세 acquisition-cost 조건에 적용했다. 18개 arm-condition 모두 사전 개발 기준을 통과하지 못했다. 기존 정책을 유지하며 새 stage0 학습, calibration, confirmation은 실행하지 않았다.

실험은 완료되었지만 관측 정보에 기반한 정책의 성능 우위는 확인되지 않았다. 이 결과는 검토한 관측 feature와 정책군에서의 결론이다. 어떠한 관측 기반 정책도 개선할 수 없다는 정리가 아니다.

## 2. 실제 구현과 보존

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

## 3. 표본과 계산량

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

## 4. 사전에 고정한 개발 기준

Training에서 no_query 또는 on_cost 중 하나의 고정 비교 정책을 선택했다. Development에서 각 probe는 다음을 모두 만족해야 했다.

1. 고정 비교 정책 대비 paired root 평균 차이가 음수.
2. 20,000 root-bootstrap의 단측95% 상한이0 미만.
3. 세 고정 checkpoint 중 최소 두 개에서 point 개선.
4. Development의 no_query와 on_cost 두 평균보다 낮은 net objective.
5. Continue와 stop checkpoint-root instance가 각각8개 이상.

세 arm의 개발 선택은 탐색 단계다. 다중 후보 선택 이후의 확정적인 유의성 주장이 아니다. 최종 성능 주장을 위해 독립 calibration/confirmation을 요구하는 설계였으나, 그 단계로 넘어갈 후보가 없었다.

## 5. 실제 개발 결과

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

## 6. Oracle와 future 잡음의 추가 진단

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

## 7. 비용과 후속 정책의 상태

최종 objective는 J+cQ/8이다. J는8개 context objective의 평균이고, c는 합 단위로 정의한 가상 acquisition penalty다. Price5는 electricity-cost objective weight이며 c나 실제 dollar 비용이 아니다. 계산 비용을 임의의 돈 또는 objective로 환산하지 않았다.

조기 중단 정책의 실행 함수는 구현되어 있고, 역사적 root에서 기존 frozen stage1의 views/actions/resource counts와 일치함을 preflight에서 확인했다. 새 stage0 fit, 새로운 threshold calibration, 새로운 confirmation과 새 정책의 compute 절감 성과는 NOT RUN/NOT VERIFIED다. 구현된 조건부 경로가 있다고 해서 그 연구 성과를 완료했다고 표시하지 않는다.

## 8. 독립 수치 검수

별도 검수자가 verify.py를 작성해113개 검사를 통과했다. 기존 Twin 관련1,964개 파일을 global4,006-file manifest와 대조했고, runtime/CSV/CPP도 원본과 해시가 같았다.

320개 raw root의 seed, shape, future 반복 수를 검사했다. Full future mean과 두 half mean 평균의 최대 차이는5.33e-15였다.108개의 cached plan block,17,280개의 checkpoint-root plan record에서 outcome 재계산 오차0 및 budget 준수를 확인했다. 이는 저장된 반복 record 수이며 independent N이나 새 source 수가 아니다.

18개 probe arm-condition의 score, 평균,20,000 bootstrap CI, selection을 재현했다.54개 저장 모델을 대조했고 선택0과 후속 단계 미실행을 확인했다. Feature poison은 각 role/checkpoint/price의 첫·마지막 root24건을 확인한 범위다. 전체320 roots의 poison 재실행으로 표현하지 않는다.

QA 시간4.21초, 새 draw/fit0. QA_PEER.json은 구현·수치 검수이며 독립적인 새 연구 복제나 finite-sample coverage 증명은 아니다.

## 9. 다음 판단

이번 범위에서는 기존 정책을 유지한다. 다음 연구의 우선 질문은 추가 future 반복으로 선택 이익의 noise를 줄이는 것과, 실제 추론 시점의 관측 정보를 늘리는 것 중 어느 쪽이 더 유효한가이다. 현재 결과에 맞춰 threshold 또는 통과 기준을 완화하지 않았다.

방법론 참신성, 현실 일반화, 운영상 비용 절감, 정확한 위험 보장은 NOT VERIFIED다.

## 참고

- 실행 근거: run_initial.py, results/protocol_frozen.json, results/roots, results/plans, results/development_report.json, results/results.json, QA_PEER.json.
- Hay et al., Selecting Computations: Theory and Applications: https://arxiv.org/abs/1207.5879.
- Angelopoulos et al., Learn then Test: https://arxiv.org/abs/2110.01052. 본 실험의 bootstrap이 이 논문의 finite-sample 보장을 자동으로 갖는 것은 아니다.
