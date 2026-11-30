# PrePlan v0.3: 예측 오차를 의사결정별 여유 거리로 연결하는 방법론

## 1. 이번 결정

현재 구현한 critical-witness contrast 후보는 채택하지 않는다. 새 알고리즘의 차별화 지점을 수식과 실행 가능한 코드로 만들었지만, 새 synthetic test 512개 scene에서 핵심 추가 연산인 contrast closure가 동일한 joint calibration을 사용하는 단순 기준선의 행동을 한 번도 바꾸지 않았다. 결과가 좋게 보이도록 test를 다시 조정하거나 재학습하지 않았다.

이번 작업에서 얻은 실질적인 진전은 세 가지다.

- 기존 residual predictor의 개선이 단순한 agent-type shrinkage를 넘어서는지 직접 검증했다. 두 방법의 차이는 이번 실험에서 입증되지 않았다.
- 예측 위치의 큰 원형 반경을 모든 의사결정에 그대로 적용하는 대신, 실제 결정에 쓰이는 최소 여유 거리의 오차를 직접 학습하고 검증하는 경로를 구현했다.
- 여러 행동의 공통 오차가 상쇄되는 contrast를 이용하자는 아이디어가 언제 완전히 중복되는지 증명하고, 그 함정을 피하는 후보를 별도로 시험했다.

이 결과는 원래 프로젝트 성과의 대체값이 아니다. 새 synthetic pilot의 결과이며, 방법론의 세계 최초성, 논문 수준 신규성, 실차 안전성은 주장하지 않는다.

## 2. 보존한 부분과 변경한 부분

기존 v0.2의 history-only 관측 계약, denoised quadratic kinematics, residual ridge predictor, 원래 synthetic generator를 그대로 복사하여 사용했다. 원래 파일은 수정하지 않았다. 새로운 방법은 `witness_contrast.py`, 실험은 `run_pilot.py`에 분리했다.

새로운 점 예측 비교군은 두 개다. Global shrinkage는 모든 agent에 공통인 velocity/acceleration 계수 두 개를 학습한다. Agent-type shrinkage는 vehicle, pedestrian, cyclist별 두 계수씩 학습한다. 미래가 관측된 training 위치를 대상으로 squared-error를 최소화하고 계수는 사전에 정한 [0, 1.25] 범위로 제한한다. 이들은 신규 알고리즘 주장이 아니라 단순하고 강한 비교군이다.

관측된 1초 history 11개 좌표와 agent type만 추론에 들어간다. 숨은 future maneuver, 실제 future, scene type은 predictor와 정책의 입력이 아니다. 미래 좌표는 명시적인 학습 target 또는 평가 함수에서만 사용한다.

## 3. 연구 질문과 신규성 후보

연구 질문은 다음과 같다.

같은 장애물과 비슷한 미래 시점이 여러 후보 행동의 가장 가까운 충돌 지점을 결정한다면, 각 행동의 절대 예측 오차보다 두 행동 간 여유 거리 차이의 오차가 더 쉽게 예측되는가? 그 정보로 안전 여유 하한을 줄이지 않으면서 더 효율적인 행동을 선택할 수 있는가?

여기서 critical witness는 예측된 장애물 궤적과 후보 ego 궤적 사이에서 가장 작은 여유 거리를 만드는 장애물 ID와 시점이다. 실제 미래를 보고 고른 witness가 아니다. Runner-up gap은 첫 번째와 두 번째로 가까운 장애물의 예측 최소 여유 거리 차이다. 이 값이 작으면 작은 예측 오차로도 가장 가까운 장애물이 바뀔 수 있다.

검증하려는 차별화 지점은 witness 관계를 입력으로 한 pairwise clearance-error 모델과, 한 번의 scene-level calibration으로 묶은 absolute/contrast 제약이다. 그래프의 차이 제약 전파, gradient boosting, split conformal 자체를 새로운 발명으로 취급하지 않는다. 가까운 선행연구와의 차이가 존재한다는 사실만으로 논문 신규성이 입증되는 것도 아니다.

## 4. 알고리즘

### 4.1 행동별 실제 및 예측 여유 거리

고정된 네 행동의 속도는 8, 4, 2, 0 m/s다. 각 행동은 3초의 직선 ego trajectory를 정의한다. 장애물은 3개이고 0.1초 간격의 30개 미래 위치를 평가한다.

행동 a의 실제 여유 거리는 다음과 같다.

\[
m_a(Y)=\min_{j,t\leq3s}\{\|e_a(t)-Y_j(t)\|_2-r_{ego}-r_j\}.
\]

예측 궤적을 넣은 값을 p_a라고 한다. p_a와 m_a는 모두 meter 단위다. 이 프로젝트에서는 ego 반경 1.5 m, vehicle 2.2 m, pedestrian 0.6 m, cyclist 1.0 m의 단순 원형 geometry를 사용한다. 회전, 가속 한계, 상호작용, 동적 차량 모델, 연속 시간 충돌 검사는 포함하지 않는다.

### 4.2 절대 오차와 pairwise 오차의 학습

Node model은 z_a = p_a - m_a를 예측한다. 그 출력 b_a를 이용해 corrected center를 c_a = p_a - b_a로 정의한다.

Pair model은 z_b-z_a를 직접 예측한다. 입력은 각 행동의 predicted witness 정보와 다음 관계 변수다.

- 같은 장애물이 witness인지
- 두 witness 시점의 차이
- ego에서 장애물로 향하는 방향의 내적과 차이
- runner-up gap의 합과 최솟값
- 각 witness의 관측된 kinematics, type 및 predicted geometry

Contrast center는 d_ab = p_b-p_a-b_ab다. 이 값은 별도로 학습되므로 항상 c_b-c_a와 같지는 않다. 순서를 바꾼 contrast center는 부호를 반전한다. 4개 행동에 대해 unordered pair 6개를 학습한다.

Node와 pair의 scale은 method-training scene을 두 fold로 나눈 out-of-fold residual을 이용한다. log(abs(error)+0.02)를 예측한 뒤 exp를 취하고 [0.02, 5] m로 제한한다. Scale은 확률도, 그 자체로 calibration된 신뢰구간도 아니다. 모든 모델과 scale은 독립적인 calibration scene을 보기 전에 고정한다.

### 4.3 하나의 joint calibration score

Scene i의 점수는 다음과 같다.

\[
S_i=\max\left(0,\max_a\frac{c_{ia}-m_{ia}}{s_{ia}},
\max_{a<b}\frac{|d_{iab}-(m_{ib}-m_{ia})|}{s_{iab}}\right).
\]

Calibration scene n개에 대해 k = ceil((n+1)(1-alpha)) 번째 order statistic을 q로 고정한다. 본 실험의 n=256과 alpha=0.05, 0.10, 0.20에서는 k가 n 이하이다.

Node lower bound는 L_a = c_a-q s_a다. Directed contrast lower bound는 D_ab = d_ab-q s_ab이며, reverse edge는 -d_ab-q s_ab다.

이 방법은 각 action에 대해 따로 calibration한 뒤 마음대로 고르는 방식이 아니다. 한 scene에서 모든 node와 pair를 동시에 포함하는 score를 먼저 calibration한다. 다만 이것은 action-conditional coverage를 의미하지 않는다.

### 4.4 유한 경로의 차이 제약 전파

행동 b의 보강된 하한은 다음과 같다.

\[
L_b^{closure}=\max_{P:a_0\rightarrow\cdots\rightarrow b}
\left\{L_{a_0}+\sum_{(u,v)\in P}D_{uv}\right\}.
\]

경로는 node가 반복되지 않는 simple path로 제한하고 길이 0의 직접 하한도 포함한다. 행동이 네 개라서 모든 유한 경로를 직접 열거할 수 있다. 잘못된 예측에서 positive cycle이 생겨도 무한하게 하한을 올리는 연산은 하지 않는다.

정책은 L_a^{closure} >= 0인 행동 중 가장 빠른 속도를 고른다. 아무 행동도 이 조건을 만족하지 않으면 stop을 반환하되 uncertified fallback으로 기록한다. Stop이라는 이름 자체가 안전을 보장하지 않는다.

## 5. 성립하는 명제와 성립하지 않는 주장

### 명제 1: 조건부 제약 전파의 타당성

한 scene에서 모든 a에 대해 m_a >= L_a이고 모든 directed edge에 대해 m_b-m_a >= D_ab가 동시에 성립한다고 하자. 임의의 경로를 따라 차이를 더하면

\[
m_b=m_{a_0}+\sum(m_v-m_u)\geq L_{a_0}+\sum D_{uv}.
\]

따라서 모든 유한 경로의 최댓값도 m_b 이하이며, L_b <= L_b^{closure} <= m_b다. 이 명제는 모델 정확도를 가정하지 않는다. 전제인 node/edge 제약이 실제로 성립하는 event에서만 유효하다. 이는 차이 제약의 기본 성질을 이 설계에 적용한 증명이며 독립적인 신규 이론 주장도 아니다.

### 명제 2: split-conformal marginal event

Point model, error model, scale, action family, score 함수가 calibration 이전에 고정되어 있고 calibration scene과 새 scene이 동일한 joint distribution에서 exchangeable하다면, 표준 rank 논리로 P(S_new <= q) >= 1-alpha가 성립한다. 이 event에서는 명제 1의 모든 전제가 성립한다.

이 명제는 calibration data를 고정한 후에도 모든 실제 test 집합에서 coverage가 정확히 1-alpha가 된다는 뜻이 아니다. 특정 action으로 조건화한 coverage, OOD coverage, 개별 scene의 안전 확률, 반복 제어의 장기 안전, 실제 도로 주행 안전을 보장하지 않는다. 여기서는 소규모 synthetic generator에서 분리된 scene 수준의 경험적 결과만 검증했다. 기본 split-conformal 근거는 [Angelopoulos and Bates](https://arxiv.org/abs/2107.07511)에 따른다.

### 명제 3: 처음 생각한 설계가 중복되는 조건

만약 d_ab = c_b-c_a이고 모든 edge에서 s_b <= s_a+s_ab라면 모든 경로 하한은 c_b-q s_b 이하가 된다. 직접 하한을 포함하므로 closure는 정확히 원래 node 하한과 같다. 같은 오차 벡터의 standard deviation을 coherent scale로 쓰는 경우에는 Minkowski inequality에 의해 이런 triangle 조건이 자연스럽게 성립한다.

따라서 node center의 차이와 표준편차만 재조합한 초기 설계는 연구 기여가 되기 어렵다. 이 결함을 발견한 뒤 witness-conditioned pair learner로 수정했다. 초기안과 수정 이유는 `INITIAL_DESIGN_AND_CORRECTIONS.md`에 보존했다.

## 6. 가장 가까운 선행연구와 실제 차이

| 선행연구 | 이미 알려진 내용 | 이 후보에서 검증할 차이 | 아직 주장할 수 없는 것 |
| --- | --- | --- | --- |
| [Xu, Jiang, Xie, ICML 2024](https://proceedings.mlr.press/v235/xu24m.html) | Multivariate time series의 ellipsoidal conformal region | 위치 ellipse 대신 finite-action minimum-clearance의 absolute/contrast 오차를 모델링 | Ellipsoid나 covariance shape 자체의 신규성 |
| [Zhou, Lindemann, Sesia, ICML 2024](https://proceedings.mlr.press/v235/zhou24l.html) | Heterogeneous trajectory 전체를 동시에 포함하는 forecasting band | Trajectory coverage와 의사결정에 필요한 margin event를 분리하여 측정 | 전체 궤적 band를 처음 만들었다는 주장 |
| [Shin, Ra, Yang, 2026 paper와 공식 구현](https://github.com/CORE-SNU/FCP-MPC) | Distance field residual을 functional PCA와 conformal procedure로 다루어 MPC의 하한으로 사용 | 전체 공간 field가 아닌 고정된 소수 행동의 critical-witness contrast를 직접 학습 | Geometry를 calibration에 연결한 최초 방법이라는 주장 |
| [Zhu et al., ICML 2026](https://proceedings.mlr.press/v306/zhu26z.html) | Action-conditional conformal decision guarantee | 하나의 joint scene score와 finite difference-constraint closure를 적용하는 제한된 prototype | 이 프로젝트가 action-conditional guarantee를 달성했다는 주장 |

검색으로 이 exact combination을 확인하지 못한 것은 최초성의 증거가 아니다. 이 후보의 가치가 확인되려면 witness feature와 contrast 제약이 단순 absolute learner, geometric constraints, 강한 ellipse baseline보다 추가적인 성능을 제공해야 한다. 이번 결과는 그 기준을 충족하지 못했다.

## 7. 동결한 실험

| Split | Scene 수 | 역할 |
| --- | ---: | --- |
| Point train | 384 | 원래 residual 및 단순 shrinkage fitting |
| Development | 128 | 8s ADE로 point predictor 한 개 선택 |
| Method train | 384 | Node/pair error model, OOF scale, ellipse shape |
| Calibration | 256 | 미리 고정된 세 alpha의 quantile |
| Test | 512 | 마지막 한 번의 평가 |

모든 scene은 원래 generator의 독립 seed block에서 첫 여섯 scene type 중 하나를 균등하게 선택했다. 한 scene의 agent 3개는 함께 유지했다. 기존 v0.2의 cyclic scene 순서 그대로를 calibration/test에 복제하지 않았다. Generator의 physics와 future perturbation 식은 수정하지 않았다.

기본 source seed, 선택한 block index, history hash는 `data_manifest.json`에 남겼다. 1,664개 root seed가 split 전체에서 서로 다르며 test history와 보존된 v0.2 test history 사이에 float32 기준 exact overlap이 없다. 모든 과거 프로젝트 데이터 전체와의 중복 여부는 NOT VERIFIED다.

Point predictor는 development에서 v0.2 residual alpha100으로 선택되었다. 선택한 모델, method models, ellipse covariance, quantiles, 코드 hash를 `frozen_before_test.json`에 저장한 뒤 test를 생성했다. 단일 deterministic fit이며 서로 다른 model seed를 독립 scene처럼 계산하지 않았다. Bootstrap 단위는 512개 scene이다. 간격은 탐색적 paired bootstrap 2,000회이며 여러 비교 전체에 대한 multiplicity 보정은 하지 않았다.

## 8. 결과

### 8.1 점 예측

| 모델 | 8s ADE, m | 8s FDE, m | 3s ADE, m |
| --- | ---: | ---: | ---: |
| Quadratic history | 2.12658 | 6.49035 | 0.32214 |
| Global shrinkage | 2.11348 | 6.45337 | 0.32027 |
| Agent-type shrinkage | 2.08306 | 6.36140 | 0.31530 |
| 기존 v0.2 residual | 2.08555 | 6.38930 | 0.31336 |

Residual minus agent-type shrinkage의 8s ADE 차이는 +0.00249 m, 95% bootstrap interval [-0.01121, +0.01568] m다. 단순 agent-type shrinkage를 넘어서는 이익은 입증되지 않았다. Residual은 quadratic history보다 -0.04103 m 개선되었지만, 이 결과를 높은 연구 독창성의 증거로 쓰면 안 된다.

### 8.2 의사결정: nominal alpha 0.10

| 방법 | 평균 3s 진행, m | False greenlight proxy | 모든 행동의 margin 하한 coverage |
| --- | ---: | ---: | ---: |
| Absolute-only calibration | 21.48047 | 2/512 | 94.73% |
| Absolute + known geometric closure | 21.51563 | 2/512 | 94.73% |
| Joint calibration, closure 없음 | 21.21094 | 0/512 | 98.63% |
| Witness contrast closure 후보 | 21.21094 | 0/512 | 98.63% |
| Witness feature 없는 contrast closure | 21.18750 | 0/512 | 97.85% |
| Constant circle | 21.04688 | 0/512 | 99.61% |
| Time-covariance ellipse | 21.22266 | 0/512 | 99.61% |
| Point forecast only | 22.40625 | 8/512 | 32.23% |

False greenlight는 stop 이외 행동을 선택했고 실제 toy clearance가 음수인 경우다. 이 열의 0은 위험이 0임을 입증하지 않는다. 고정된 하나의 policy와 iid synthetic test scene을 가정할 때 0/512에 대한 단측 exact binomial 95% 상한은 약 0.5834%다. 이는 여러 policy를 동시에 보장하는 상한이나 실차 안전 보장이 아니다. 두 방법 모두 관측 사건이 없을 때 paired bootstrap 차이 구간이 [0, 0]으로 나오는 것도 population risk 차이가 0이라는 증거가 아니다. 이 pilot에서는 모든 선택에 nonnegative predicted lower bound가 존재하여 uncertified fallback은 없었다. 일반적인 상황에서는 stop이 fallback일 수 있고 그 실제 clearance도 별도로 평가해야 한다.

후보 minus ellipse의 진행 차이는 -0.01172 m, 95% interval [-0.16406, +0.12891] m다. 후보가 더 낫다고 판단할 근거가 없다. 후보 minus absolute-only는 -0.26953 m, interval [-0.43359, -0.12891] m다. False greenlight는 2개 줄었지만 이 차이의 interval은 0을 포함한다. 서로 다른 경험적 위험 수준을 동일한 위험 수준인 것처럼 비교하지 않는다.

후보의 full node+edge score event coverage는 95.70%이고, 그 event가 함의하는 margin lower-bound coverage는 98.63%다. 이 두 event는 다르다. 본문의 표는 후자다.

### 8.3 신규 모듈의 순수 추가 가치

Joint calibration의 q는 absolute-only보다 1.485배 커졌다. 따라서 pairwise 제약을 넣는 것 자체가 더 큰 보수성을 요구했다.

Closure는 전체 행동 하한의 6.93%를 엄격하게 올렸고 평균 개선은 0.01734 m였다. 그러나 동일한 joint calibration에서 closure를 끈 경우와 비교하면 512개 scene의 선택 행동이 모두 같았다. 진행, false greenlight, margin coverage도 동일했다.

직접 학습한 contrast의 MAE는 0.28773 m, node center 차이로 만든 coherent contrast는 0.28857 m였다. 이 작은 차이를 의미 있는 알고리즘 개선으로 승인하지 않는다. Witness feature를 제거한 후보와의 진행 차이 +0.02344 m도 interval [-0.04688, +0.11719] m로 불확실했다.

### 8.4 Coverage와 영역 크기

| 조건, alpha 0.10 | Circle coverage | Ellipse coverage | Circle 평균 시점 면적, m² | Ellipse 평균 시점 면적, m² |
| --- | ---: | ---: | ---: | ---: |
| 3s, 512 complete scenes | 84.38% | 85.35% | 8.89165 | 2.17960 |
| 8s, 413 complete scenes | 82.57% | 85.71% | 505.43413 | 123.99345 |

이번 특정 calibration/test draw에서는 두 trajectory tube 모두 nominal 90%보다 coverage가 낮았다. 면적 감소를 동일한 실제 coverage에서 달성한 개선이라고 표현하지 않는다. 평균 시점 면적은 전체 trajectory-space volume도 아니며, 마지막 시점의 ellipse 면적은 circle보다 클 수 있다. 3s ellipse의 마지막 시점 면적은 9.66506 m²다.

보통의 marginal conformal 성질은 특정 calibration 표본에 조건화한 population coverage를 90%로 고정하지 않는다. 그렇더라도 이번 관측된 undercoverage는 후속 독립 실험과 split variability 검사가 필요한 결과이며 PASS로 포장하지 않는다. 세 alpha의 전체 결과는 `results.json`에 그대로 보존했다. 결과를 본 뒤 alpha를 골라 채택하지 않았다.

Decision-bound coverage와 trajectory coverage도 서로 다르다. 궤적 오차가 tube를 벗어나더라도 그 오차가 ego와 충돌하지 않는 방향이면 action clearance 하한은 맞을 수 있다. 따라서 높은 decision coverage가 낮은 trajectory coverage를 수정하거나 대체하지 않는다.

## 9. 다음 연구 가설: 아직 구현하거나 검증하지 않은 부분

이번 결과 이후에 구체화할 후보는 train-only witness-stability graph다. 모든 6개 pair를 무조건 joint score에 넣는 대신, 입력 history와 predicted geometry로 안정적인 공통 witness를 공유하는 edge만 선택한다. Edge mask는 calibration 전에 training data만으로 고정한 함수여야 하며 calibration과 test에 동일하게 적용한다. 추가 제약으로 인한 q 증가를 줄일 수 있는지가 연구 질문이다.

의미 있는 ablation은 다음 순서를 유지한다.

1. Absolute-only plus deterministic geometric closure.
2. 동일한 sparse graph를 사용하되 pair center는 node difference로 고정.
3. 동일한 graph와 calibration에서 직접 학습한 witness contrast를 추가.
4. Witness 정보를 scene 안에서 뒤섞은 negative control.

Edge selection threshold, loss, model budget을 새로운 evaluation roots 전에 고정해야 한다. 이번 노출된 512 scene에서 원하는 결과가 나올 때까지 threshold를 고르는 방식은 허용하지 않는다.

이 후속 설계를 위한 `sparse_witness_component.py`는 별도 component로 구현했다. Status는 IMPLEMENTED_COMPONENT_UNTRAINED_UNEVALUATED_METHOD다. Predicted witness가 같고 시간 차이와 runner-up gap 조건을 만족하는 edge만 선택하며, mask는 label을 받지 않는다. Active edge만 joint score에 넣고 inactive edge에는 3초 ego 경로 간 최대 거리에서 유도한 결정론적 geometric bound를 사용한다. Defaults 0.3초와 0.5 m는 이번 pilot 후에 제안한 prospective 값이며 기존 protocol의 사전등록 값이 아니다. 후속 연구에서는 mask 규칙을 training data에서만 선택하고, 독립 calibration 및 새 test 전에는 고정해야 한다. 현재 component의 행동 성능, coverage 및 이익은 측정하지 않았다. 네 개의 추가 검사는 empty graph의 geometric baseline 환원, inactive 오차의 score 배제, joint event에서의 geometry/bound 보존, 비관계 feature 변화에 대한 mask 불변성만 검증한다. 기존 실행 코드와 결과에는 이 component를 적용하지 않았다. 실제 trajectory dataset, 여러 sensor/model forecast, 실행 가능한 ego dynamics에서도 검증하기 전에는 배포나 real-world 안전성 근거가 되지 않는다.

## 10. 파일과 재현

- `protocol.json`: 실행 전 고정한 범위와 비교군.
- `INITIAL_DESIGN_AND_CORRECTIONS.md`: 초기 중복 설계와 수정 이유.
- `witness_contrast.py`: 점 예측 비교군, witness features, error model, calibration score, closure.
- `run_pilot.py`: training, development 선택, freeze, test의 순서를 고정한 실행 코드.
- `test_witness_contrast.py`: 실행된 방법의 제약 전파, no-gain 조건, API 경계 등 10개 테스트. 후속 sparse component의 4개 검사는 별도 파일이다.
- `audit_results.py`: 저장된 예측과 모델의 재계산. 새로운 학습을 하지 않음.
- `results/fitted_models.joblib`: 실제 fitted models. 이 프로젝트에서 생성한 신뢰할 수 있는 파일로만 로드해야 함.
- `results/test_predictions_and_decisions.npz`: 미래, 관측 history, 실제 점 예측, 행동별 하한과 선택 결과.
- `verification/numeric_replay_audit.json`: 점 예측 및 method replay 오차 0, 144개 summary 수치의 재계산 오차 0.

`python3 -m unittest discover -s project_methods_v03/preplan -p 'test_*.py' -v`로 property tests를 실행할 수 있다. `python3 project_methods_v03/preplan/audit_results.py`는 보존된 모델과 결과를 검증한다. `run_pilot.py`는 기존 results.json이 있으면 덮어쓰지 않는다. 전체 재현은 별도 디렉터리에 복사한 뒤 그 복사본의 빈 results 디렉터리를 사용해야 한다. 동일 seed 재현은 독립적인 추가 검증이 아니다.
