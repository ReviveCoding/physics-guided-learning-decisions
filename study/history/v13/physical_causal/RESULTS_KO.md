# Physical-Causal v13: 구현, 수렴 보완 및 검증 결과

## 1. 최종 판단

Native의 조건부 strength 및 rank2 방향 회전, 동일 입력·모수 수의 출력 보간 대조군을 구현하고 학습했다. External에는 raw, 절반 보정, 전체 보정을 선택하는 local softmax policy와 동일 학습자료 binary 대조군을 구현했다. 기존 v08-v12 코드·모델·결과는 변경하지 않았다.

Native의 새 조건부 방향 모델은 후속 검증에서 effect MAE를 기존 weighted 대비 2.695931 A에서 1.483341 A로 낮췄다. 같은 34개 모수를 갖는 출력 보간의 1.627005 A보다도 낮았다. 그러나 개발 단계의 필수 대조군 우위와 calibration/confirmation의 identity 상한이 모두 충족되지 않아 기존 모델을 대체하지 않았다. 이 성능 수치는 새로운 연구 후보의 조건부 성과이며, 전체 채택 기준 통과나 고유한 인과적 표현의 증명이 아니다.

External은 수렴 보완 뒤에도 menu가 binary보다 약했고, 최종 binary warm-start 후속 실험은 개발 단계에서 적합한 threshold가 없어 exact raw fallback으로 종료했다. 세 행동으로 늘리는 것만으로 검증된 성능 개선이 생기지 않았다. 기존 결과와 no-go 판단을 유지한다.

## 2. 실제 변경

| 항목 | 구현 | 비교 및 보호 |
|---|---|---|
| Native 조건부 강도 | 관측 가능한 recipient/donor history, command, frozen prediction 및 hidden 차이로 alpha=.5 sigmoid(x theta)를 학습 | 17개 모수와 동일 입력의 출력 보간 대조군 |
| Native 조건부 방향 | beta=.2 tanh(x theta), U(x)=U0 cos(beta)+Vorth sin(beta) | 기존 U0와 고정 직교 V를 사용, rank2를 정확히 유지; 34개 모수 출력 대조군 |
| Native 학습 | effect Huber, absolute donor-prediction loss, null identity loss, L2; 각 null-cell/fit-command 평균 identity<=.08 A | attention, FFN, factual adapter 및 head 동결;8/32만 현재 학습/선택 |
| External 행동 공간 | raw, Proj_F(raw+.5(target-raw)), Proj_F(target) | F는 기존 shape 집합과 raw 기준 infinity .2 A 상자의 교집합. 불가능한 교집합은 raw 그대로 |
| External 학습 | 두 world의 4개 또는9개 행동 조합에 대한 paired-root expected loss와 기존 tail/MSE/20cell 제약 | inference는 각 history의16개 관측 특징만 사용 |
| External 수렴 보완 | 최초200회 제한에 걸린 fit을 동일 목적함수로 최대1000회 추가 최적화 | 새 dev/cal/confirmation, 기준 완화 없음 |
| External 초기화 보완 | binary 계수를 full-action 열에 복사하고 half-action logit을 낮춰 한 번 더 학습 | 학습 목적값과 학습 제약으로만 새 초기화 결과 선택; 새 heldout roots |

Native의 donor는 의도적으로 주어진 intervention 입력이다. External gate는 반대 world의 history, 실제 latent state, group, truth를 입력으로 받지 않는다.

Half와 full projection이 같았던 비율은 이동 가능한 feasible training histories9,585개 중471개,4.913928%였다. 사전 조건인90% collapse에 해당하지 않아 learned projected residual branch는 실행하지 않았다. 해당 분기의 코드는 포함했지만 성능·gradient 검증은 NOT VERIFIED다. 이번 실행에서 검증된 성과로 표현하지 않는다.

## 3. Native의 수렴 완료 후 새 confirmation 결과

768개 독립 root에8개 dependent crossed cells, 두 world,16/24 A command를 평가했다.16/24는 이번 strength/direction 학습 및 선택에서는 제외했으나 과거 adapter 학습에서는 사용된 값이다. 전역적으로 처음 본 command로 주장하지 않는다.

| 방법 | Effect MAE A | Absolute counterfactual MAE A | 평균 null identity A |
|---|---:|---:|---:|
| No-op | 2.927579 | 3.008750 | 0.000000 |
| 기존 weighted alpha0.1 | 2.695931 | 2.758678 | 0.018672 |
| 조건부 strength17개 | 1.766271 | 1.817281 | 0.010526 |
| 출력 보간17개 | 1.633292 | 1.712868 | 0.026449 |
| 조건부 rank2 rotation34개 | 1.483341 | 1.533638 | 0.028914 |
| 출력 보간34개 | 1.627005 | 1.708446 | 0.026860 |
| discovery identity 일치 출력 보간 | 1.625326 | 1.706785 | 0.026896 |

조건부 rotation의 기존 weighted 대비 MAE 감소는1.212591 A,44.978545%다. 동일34개 모수 출력 보간 대비 감소는0.143664 A,8.829985%다. 두 비율 모두 같은 새 confirmation roots의 평균 MAE에서 계산했으며 서로 다른 실행의 평균을 뺀 결과가 아니다.

Paired-root20,000회 bootstrap의 rotation-minus-output-rich 평균은-0.143664 A,보수적 q=.9975 상한은-0.109109 A였다. Discovery에서 평균 identity를 맞춘 conditional-output 대조군 대비 평균은-0.141985 A,상한-0.107501 A였다. 실제 confirmation identity는 두 방법에서 정확히 같지 않으므로, test distortion까지 동일하게 맞춘 비교라고 표현하지 않는다.

### 채택하지 않은 이유

| 단계 | 관측된 문제 | 결정 |
|---|---|---|
| Development192 roots,8/32 | rotation-minus-output-rich +0.017003 A,최소 .02 A 우위를 충족하지 못함 | FAIL |
| Calibration384 roots,16/24 | 최대 null-cell/command 평균의 bootstrap 상한 .123170 A >.1 A | FAIL |
| Confirmation768 roots,16/24 | 같은 identity 상한 .110818 A >.1 A | FAIL |

Calibration/confirmation의 최대 null-cell/command 점추정 자체는 각각.087591 A와.087614 A로 .1 A보다 작았다. 실패는 불확실성을 반영한 상한 기준이다. 전체 null 평균.028914 A만 제시하면 이 중요한 제약을 가린다.

초기200회 실행의 rotation confirmation은 gate를 통과했지만 이전 dev/cal이 실패했고 optimizer도 iteration limit에 도달했다. 그 결과를 보존했으며 성공으로 승격하지 않았다. 후속실험은 수렴 문제를 해결한 뒤 별도 roots에서 수행했다.

## 4. External: 수렴 완료 후 새 confirmation

전체6,400개 독립 root, 각5개 source group당1,280개다. Response는 A/B 두 group,실제2,560개 root에 의해 평가되며, MSE·tail은6,400개를 사용한다.

| 방법 | Response MAE A | Raw 대비 MSE 차이 A² | Raw 대비 tail 차이 pp | harm/avoid root |
|---|---:|---:|---:|---:|
| Raw HGB | 2.032438 | 0.000000 | +0.000000 | 0/0 |
| 기존 v11 root policy | 1.980452 | -0.013462 | -0.078125 | 4/9 |
| 기존 v12 policy | 1.974877 | -0.003142 | +0.093750 | 10/4 |
| 동일 학습자료 binary | 1.975595 | -0.006438 | +0.000000 | 9/9 |
| raw/half/full menu | 2.005778 | -0.006013 | +0.031250 | 5/3 |

Menu-minus-binary response MAE 차이는+0.030183 A였고,paired bootstrap95% 구간은[+0.024571,+0.035804] A였다. 이 실험에서는 menu가 binary보다 열등했다. Raw 대비 response와 MSE는 개선됐지만,tail difference의 보수적 상한은0.567594 pp로 기존0.5 pp 기준을 넘었다. Calibration에서도tail harm5개,avoid0개로 기존 empirical tail nonincrease 기준을 통과하지 못했다.

### 마지막 초기화 진단

수렴한 menu의 학습 목적값-0.053181이 binary 기반 초기값보다 나빴기 때문에 학습 자료만으로 원인을 점검했다. Full-action 계수를 binary에서 시작한 추가74회 최적화는-0.067806으로 목적값을 낮췄다. 같은 목적함수·경계·tail/MSE 제약을 사용했고 이 값으로 새 fit을 선택한 뒤 새로운 dev/cal/confirmation을 생성했다.

Binary는 유한한 bounded softmax logit에서 three-action model에 정확히 포함되는 것은 아니다. Half logit을-12로 억제한 것은 근사적인 초기화다. 또한 비절편 계수 평균 제곱 정규화는 모수 수에 영향을 받으므로 서로 다른 두 policy의 정규화된 목적값을 성능 지표처럼 직접 해석하지 않는다. 새 menu와 이전 menu는 동일 목적함수로 비교했다.

마지막 새 development1,280 roots에서는 가장 좋은 비퇴화 menu threshold도 response와 tail을 동시에 충족하지 못했다. 예를 들어 response delta-0.025484 A인 threshold는 harm1/avoid0이었다. Tail harm이 사라지는 더 보수적인 threshold는 필요한 response 감소 .02 A를 달성하지 못했다. 선택 규칙은 raw fallback을 선택했고, 이후 새 confirmation6,400 roots에서 response MAE2.024455 A로 raw와 완전히 같았다. 이것은 성능 개선 결과가 아니다.

마지막 진단의 dev/cal/confirm은 앞선 연구와 독립적인 새 roots다. 후속 진단을 이전 결과와 합쳐 전체 적응적 실험 계열에 대한95% 오류 보장으로 주장하지 않는다.

## 5. 데이터, 계산 및 QA

| 범위 | 새로운 독립 root | 재사용한 training root |
|---|---:|---:|
| 최초 v13 native+external |17,088|0|
| 수렴 보완 native+external |11,584|5,504|
| Nested warm-start external |10,240|5,120|
| 실제 고유 신규 합계 |38,912|중복 합산하지 않음|

총 optimizer 호출은 최초6회,수렴 보완4회,추가 초기화1회다. 성공한 native2개와 binary control의 단순 재사용은 새 fit에 포함하지 않았다. Native2개 continuation과 external2개 continuation은 실제 추가 최적화다. 실험 runner 완료 시간은 최초75.56초,수렴 보완78.81초,nested21.45초이며 원자료 복원·개발·독립 검수 시간은 포함하지 않는다. 배포 end-to-end latency 비교는 수행하지 않았다.

세 실행의 저장 metric 재계산과 모델 replay를 완료했다. 최초/수렴 보완/마지막 실행의 최대 재계산 오차는 각각8.88e-16,8.88e-16,2.22e-16이었다. 총102개 method-role replay 기록, native 각 단계12개,external 각 단계20개 sampled root 수준의 재생으로 저장값을 확인했다. Replay record 수는 독립 실험 표본 수가 아니다.

| QA | 결과 |
|---|---|
| 이전 v08-v12 root 및 새 역할 간 full ID/seed key 중복 | PASS, 재사용 training은 명시적 예외 |
| Native/softmax analytic gradient finite differences | PASS |
| 저장된 effect/absolute error/MSE/tail/harm/avoid 독립 재계산 | PASS |
| 저장 모델의 입력부터 예측까지 replay | PASS |
| Truth/latent metadata/group를 바꿔도 inference 특징·예측 불변 | PASS |
| 실제 사용한 새 external policy의 raw .2 A cap 및 shape nonincrease | PASS |
| Failed development/calibration 이후 후보 승격 방지 | PASS |
| Raw fallback가 항상 shape-feasible하다는 보장 | 해당 주장 없음, feasible 교집합 부재 시 raw 유지 |
| 실세계·새 대규모 foundation model·production·새로운 방법의 독창성 | NOT VERIFIED |
| 실행하지 않은 conditional residual 분기 | NOT VERIFIED |

새모델의 out-of-sample 감소는 반복 seed 학습의 불확실성까지 포함하지 않는다. Native는 고정 checkpoint97이며 외부 branch도 frozen HGB/shape predictors를 사용한다. Eight cells와 world/command 복제를 별도 독립 표본으로 세지 않았다.

## 6. 최초본과 수정 기록

1. 초기 run.py는 NumPy ellipsis-reduction 식에서 문법적 차원의 실행 오류가 있었다. 실제 model fit이나 dev draw 이전 gradient check에서 중단됐다. Sample축을 flatten하여 동일 미분식을 계산하도록 최소 수정했다. 처음 생성한 discovery roots를 그대로 재사용했다. 초기 source,protocol,실패 로그를 보존했다.
2. 최초 verifier의 괄호 오류를 실행 전에 수정하고 최초본을 보존했다. 수치 결과는 바뀌지 않았다.
3. 기존 bootstrap helper의 n_roots=6,400은 전체 입력 pool이다. Response에 실제 resample되는 A/B subset은2,560이다. 저장된 원본 결과를 보존하고 본 보고서와 EVIDENCE_SUMMARY에서 유효 표본 수를 정확히 구분했다.
4. Optimizer200회 제한과 nested 초기화는 별도 후속 protocol 및 새 heldout 자료로 검증했다. 처음 결과를 덮어쓰거나 가장 좋은 confirmation만 선택하지 않았다.

## 7. 재현

기존 v08-v12 dependency tree를 같은 workspace root에 복원한 뒤 실행한다. 완성된 결과가 있는 디렉터리에서는 runner의 재실행 보호장치가 작동한다. 독립 재학습은 전체 신규 output directory와 새로운 study namespace를 명시하여 수행해야 한다. 현재 전달 결과의 검수 명령은 다음과 같다.

```bash
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v13/physical_causal/verify.py
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v13/physical_causal/verify_refinement.py
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v13/physical_causal/verify_nested.py
```

주요 근거: native/results.json,solver_refinement/native/results.json,각 fit.json 및 predictions.npz,solver_refinement/external/results.json,nested_start/external/development_candidates.json,nested_start/external/results.json,각 QA.json. Protocol,초기 source,실행 로그와 모든 모델·raw root 파일을 함께 보존했다.

## 8. 해석 및 다음 기술 과제

Native에서는 조건부 강도와 방향이 고정 alpha보다 유용하다는 실증 신호가 생겼다. 동일 모수 수 출력 보간보다 낮은 effect error도 관측됐다. 다음 문제는 평균 identity를 더 낮추는 것만이 아니라,query별 null-cell의 불확실성 상한을 제어하면서 개발 command와 평가 command에서 일관된 대조군 우위를 유지하는 것이다. 현재는 새 후보의 코드와 연구 가치를 보존하되 기존 승인 baseline을 대체하지 않는다.

External에서는 action-space 표현력 자체와 feasible projection의 퇴화가 주된 원인이라는 가설이 지지되지 않았다. Half action은 실제로 상당히 달랐지만 희귀 tail harm과 response 개선을 동시에 만족하는 local policy가 독립 개발 표본에서 안정적으로 선택되지 않았다. 향후에는 rare-event 학습 신호와 finite-sample policy selection의 안정성을 먼저 다뤄야 한다. 현재 결과만으로 추가 행동이나 더 복잡한 predictor가 성능을 보장한다고 주장할 수 없다.
