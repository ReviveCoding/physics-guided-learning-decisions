# PrePlan v0.11 초기 실험과 검수

## 1. 최종 판단

새 bounded residual head의 own-q decision objective를 실제 구현하고, 3개 독립 training replica와 7,680개의 새로운 synthetic source root에서 실험했다. 개발 gate는 실패했다. 최종 결정은 NO_ADVANCE_KEEP_BASELINE이며, 사전에 정한 중단 규칙에 따라 factorial과 외부 confirmation 자료는 생성하지 않았다. 기존 v0.10의 실패 판정과 원본 성과는 변경하지 않았다.

## 2. 실제 변경과 비교 조건

기존 forecaster, geometry, 네 action, scale, hard action rule 및 source를 보존했다. 각 fold의 T1에서 학습한 기존 HGB pilot 위에 84-parameter action-block linear head를 연결하고, tanh로 standardized residual correction의 절대 크기를 0.5 이하로 제한했다. 최종 center는 네 component의 산술평균이며, 외부 calibration에서 exact own-q를 계산한다.

Ordinary와 decision head는 같은 관측 feature, T1 scaler, 파라미터 수, correction cap, zero initialization, 최대 150회 L-BFGS-B budget을 사용했다. Ordinary는 T1+T3의 smooth 0.9 pinball residual loss와 ridge를 최소화한다. Decision은 같은 항에 T2의 exact own-q를 통과한 T3 soft progress/unsafe objective를 추가한다. Internal q는 active order statistic의 piecewise gradient를 이용했다. 최종 평가는 exact quantile과 원래 hard action으로 수행했다.

두 arm의 최대 budget은 같지만 실제 수렴 iteration 수는 같지 않다. Decision objective의 unsafe multiplier20과 temperature0.25m는 첫 draw 전에 고정했다. 이 상수들의 최적성이나 해당 값 때문에 실패했다는 인과적 결론은 입증하지 않았다.

기존 full/local HGB, v09 weighting controls, v10 selected_fragile_plus와 세 matched controls, uncorrected pilot ensemble을 같이 평가했다. 총 21개 policy를 보존·평가했다.

## 3. 데이터와 실행량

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

## 4. 최종 실행 정책의 실제 개발 결과

| Replica | Full baseline progress(m) | Ordinary progress(m) | Decision progress(m) | Decision−baseline(m) | Decision−ordinary(m) | Candidate support 상한(m) |
|---|---:|---:|---:|---:|---:|---:|
|0|21.544921875|21.498046875|21.416015625|-0.128906250|-0.082031250|0.000000000|
|1|21.714843750|21.697265625|21.632812500|-0.082031250|-0.064453125|0.011718750|
|2|21.492187500|21.539062500|21.310546875|-0.181640625|-0.228515625|0.000000000|

Decision의 baseline 대비 replica 평균 변화는 -0.130859375m, ordinary 대비는 -0.125000000m다. 세 replica 모두 두 비교군보다 progress가 낮았다. 이 평균은 기술통계이며 서로 다른 학습 모델을 합친 root-level 신뢰구간이 아니다.

Baseline 대비 action이 달라진 root는12/7/15개였다. 34개 action 변경 모두 progress 감소였으며 증가한 root는0이었다. Candidate unsafe는각 replica0이었고, baseline unsafe1/0/0 대비 첫 replica에서1건을 피했다. Ordinary unsafe0/1/0 대비 두 번째 replica에서1건을 피했다. 이는 관측된 안전·성과 tradeoff이며 모집단 위험 비증가나 안전성 우위를 증명하지 않는다.

Support 상한은 해당 후보가 실제로 action을 바꾼 개발 표본에서의 truth-only 낙관적 값이다. 값0/0.01171875/0은 모두 기존0.05m 실용 기준보다 작다. PrePlan 전체나 다른 정책의 개선 불가능성에 대한 상한은 아니다.

## 5. 왜 진행하지 않았는가

사전 gate의 mean positive, 2/3 positive, 후보 changed-support 조건이 모두 실패했다. 관측된 new unsafe0 조건만 통과했다. 결과를 보고 threshold, penalty, q, 표본수 또는 gate를 조정하지 않았다.

통과했다면 모델·calibration2×2의 진단과 새 train/calibration/guard/test를 갖는3개 confirmation을 실행하도록 코드에 구현했다. 해당 경로는 실행하지 않았으므로 그 경로의 결과·통계 검증을 PASS라고 표시하지 않는다.

## 6. 기전 분석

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

## 7. QA와 보존

17개 QA 항목이 모두 PASS다. 저장된3개 replica×21개 policy×1,024 evaluation roots=64,512 policy-root rows의 q, lower, hard action, progress, unsafe, 비교군 차이, support 상한을 재구성했다. Lower 재현오차는0이다.

매 replica에서 한 개 H fold를 순환 선택하여 해당 H의 모든 truth에1000을 더한 뒤 pilot/q와 두 residual component를 재학습했다. Theta와 H prediction 차이는 모두0이었다. 나머지 fold는 역할 집합의 구조적 분리도 검사했다. 모든4개 fold를 실제로 poison 재학습했다고 주장하지 않는다.

두 source root의6개 agent track에 대해 미래와 source label을 바꿔도 forecast·관측 feature·center·scale가 동일함을 확인했다. 전체 데이터에 대해 이 perturbation을 반복한 것은 아니다.

본실험 코드와 protocol은 첫 draw/fit 후 변경0, 접근한 이전 PrePlan 의존성 파일은 byte-identical이다. 인공 gradient QA에서 calibration8개로 exact0.9 quantile을 구하려다 rank 범위를 벗어난 최초 오류는 실제 draw/fit 이전에 발생했다. 인공 QA 크기만20으로 수정했고 실제 protocol 표본수는 유지했다. 최초 코드와 수정 기록을 preflight_initial_source 및 PREFLIGHT_CORRECTIONS.json에 보존했다.

## 8. 후속 판단

현재 candidate는 채택하지 않는다. 이번 실행은 재보정이 남기는 형태를 학습하는 구현을 제공했지만, 그 구현의 성능 우위는 입증하지 못했다. 다음 설계에서 검토할 대상은 soft training utility와 실제 hard-policy 변화의 간격이며, 단순 optimizer iteration 확대나 이번 결과에 맞춘 penalty 재조정으로 성공 판정을 만들지 않는다.

방법론 참신성, 실제 환경 효과, 배포 적합성, 모집단 상대위험 비증가는 NOT VERIFIED다.

## 참고

- 실행 근거: protocol.json, results/protocol_before_any_draw.json, results/dev_0~2/, results/selection_before_any_confirmation.json, results.json, QA.json.
- 선행연구: Christopher Yeh et al., End-to-End Conformal Calibration for Optimization Under Uncertainty, https://arxiv.org/abs/2409.20534. 본 실험은 해당 논문의 이론 보장이나 성과를 자신의 것으로 주장하지 않는다.
