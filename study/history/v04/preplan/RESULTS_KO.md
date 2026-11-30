# PrePlan v0.4 실제 결과

## 1. 실행 범위와 판단

한 번의 사전 고정된 bounded run을 수행했다. 전체 runtime은 41.81초, 새 synthetic scene은 10,624개였다. Point model 네 개는 v0.3 frozen state를 사용했다. 새로운 point fit 또는 평가 후 tuning은 없다.

채택 판단은 다음과 같다.

- 3초 decision 목적과 8초 forecast 평가를 분리한 구조를 유지한다.
- 작은 covariance 기반 margin calibration은 실행 가능한 비교 후보지만, 강한 우위는 입증하지 못했다.
- Coherent covariance graph 확장은 중단한다.
- Policy guard는 작동하는 별도 engineering contract로 보존한다. 기존 q1보다 느슨한 정책은 이번 guard를 통과하지 못했다.
- 실험 성공, 소프트웨어 PASS, risk guard 통과를 알고리즘의 참신성 또는 실제 도로 안전으로 해석하지 않는다.

## 2. 목적별 point model

새 development 256 scenes에서 raw 3초 margin MAE는 quadratic 0.199886m, global shrinkage 0.198160m, agent shrinkage 0.191614m, residual 0.194970m였다. 이 고정 기준으로 agent shrinkage를 선택했다.

768-scene final test:

| Frozen model | 3초 ADE, m | 8초 ADE, m | 3초 raw margin MAE, m |
|---|---:|---:|---:|
| Quadratic history | 0.313203 | 2.065010 | 0.210374 |
| Global shrinkage | 0.309768 | 2.042703 | 0.206938 |
| Agent shrinkage | 0.306351 | 2.021062 | 0.196345 |
| Residual alpha100 | 0.304828 | 2.028544 | 0.195379 |

Final test에서는 residual의 3초 raw margin MAE가 조금 더 작았다. 이를 보고 point model을 바꾸지 않았다. 기존 8초 forecast 선택인 residual은 별도로 보존했고, 반복 coverage도 해당 frozen model과 기존 ellipse shape에서 수행했다.

## 3. Independent calibration/test 10회 반복

각 반복은 calibration 256 scenes, test 512 scenes이다. 8초 coverage는 세 agent 모두 complete인 scene만 사용한다. 아래 값은 α=.10, 명목 coverage 90%이다.

| Horizon | Method | 평균 coverage | 반복 간 SD | 최악 | 최고 |
|---|---|---:|---:|---:|---:|
| 3초 | Circle | 90.39% | 1.64 pp | 88.09% | 93.55% |
| 3초 | Ellipse | 89.84% | 1.84 pp | 86.72% | 92.19% |
| 8초 | Circle | 89.64% | 3.32 pp | 83.05% | 93.73% |
| 8초 | Ellipse | 90.99% | 2.63 pp | 88.10% | 95.13% |

이 반복은 기존 한 split의 낮은 coverage를 시스템 전체의 지속적인 실패로 일반화할 근거를 약화시킨다. 동시에 8초 circle의 최악 draw는 83.05%로 상당히 낮다. Conditional-on-calibration 변동을 숨기거나 평균만으로 특정 calibration instance의 신뢰도를 보장하지 않는다. α=.05/.10/.20 전체 120개 결과와 draw별 q는 `results/stability_results.json` 및 score NPZ에 보존되어 있다. 가장 좋은 draw를 선택하지 않았다.

## 4. 실제 action 결과

Final calibration 384 scenes, final test 768 scenes, α=.10이다. Unsafe는 fallback을 포함한 실제 선택 action의 discrete 3초 margin이 음수인 사건이다.

| Method | Mean progress, m | Unsafe count | All-margin coverage |
|---|---:|---:|---:|
| Constant margin | 21.617188 | 2/768 | 90.10% |
| HGB absolute | 21.609375 | 2/768 | 91.02% |
| HGB plus geometry | 21.609375 | 2/768 | 91.02% |
| Isotropic covariance | 21.656250 | 2/768 | 92.71% |
| Directional covariance | 21.671875 | 2/768 | 92.71% |
| Directional covariance plus OOF remainder | 21.671875 | 2/768 | 92.71% |

Covariance remainder minus HGB geometry의 paired progress 차이는 +0.0625m, 95% bootstrap interval [0, 0.140625]m이다. Constant margin 대비는 +0.0546875m, interval [−0.0234375, +0.15625]m이다. Isotropic 대비는 +0.015625m, interval [0, 0.046875]m이다. 확정적인 우위로 보고하지 않는다.

OOF remainder variance는 action별 [0, 0.001666423, 0, 0]m²였다. 이 항은 directional model과 실제 action 결과를 바꾸지 않았다. 현재 관측만으로 추가 remainder component가 필요하다고 결론 내릴 수 없다.

모든 방법의 unsafe indicator가 같은 두 scene에서 발생하여 paired risk difference bootstrap은 [0,0]이다. 이는 표본 내 일치의 결과이며 population risk 동일성의 증거가 아니다. 이번 final test에서 uncertified fallback은 발생하지 않았지만 코드와 unit test는 unsafe fallback을 loss에 포함한다.

## 5. Graph 중단 근거

같은 covariance에서 coherent contrast와 node scale을 만들고 joint calibration을 적용했다.

- Node-only q: 1.604589.
- Node-plus-pair q: 2.260743.
- q 비율: 1.408923.
- 같은 joint q에서 closure의 최대 bound gain: 0m.
- Closure에 따른 action 변경: 0/768.
- 최소 action covariance eigenvalue: 약 0.0004.
- Pair를 포함한 joint q의 direct-node policy progress: 21.445313m.
- Node-only covariance policy progress: 21.671875m.

추가 pair calibration은 이 사례에서 progress를 0.2265625m 낮추었다. Unsafe는 2건에서 1건으로 줄었지만 소수 사건이므로 위험 개선을 확정할 수 없다. Closure가 무이득이라는 수학적 성질을 실제 배열도 확인한다. 새로운 direct-contrast center나 안전 anchor가 없는 상황에서 graph 또는 train-only boundary selector를 확대하지 않았다.

## 6. Witness와 시간 전환 진단

3,072개 action instance에서 agent witness 변경은 1.01%, critical time 변경은 7.55%였다. 동일 agent에서 시간이 0.3초를 넘게 이동한 비율은 2.60%였다.

| Actual switch group | Action 수 | Corrected center의 margin MAE, m |
|---|---:|---:|
| Agent와 시간 모두 유지 | 2,828 | 0.180144 |
| 같은 agent, 다른 시간 | 213 | 0.352999 |
| Agent 변경 | 31 | 0.529909 |

동일 predicted agent, 가까운 시간, 방향 cosine≥.9인 2,160개 pair에서 실제 contrast squared-error의 independent-node squared-error 대비 비율은 0.0721이었다. 방향 조건을 충족하지 않는 212개 pair에서는 0.5703이었다. 공유 오차 상쇄와 방향 정보의 관련성을 보여주는 descriptive 진단이지만, 같은 scene의 여러 pair는 독립 표본이 아니다. Test subgroup으로 selector를 학습하거나 threshold를 재선택하지 않았다. 또한 이 pair 현상을 이용해 coherent graph가 직접 node bound를 이길 수 있다는 결론은 성립하지 않는다.

## 7. 독립 guard/LTT

Guard 1,024 scenes, 사전 고정 risk tolerance 1%, familywise δ=.05, M=4, 검정 threshold .0125이다.

| Policy | Unsafe | Binomial p | Guard mean progress, m | 인증 |
|---|---:|---:|---:|---|
| Covariance q0 | 10 | 0.552892 | 22.458984 | 실패 |
| Covariance q0.5 | 5 | 0.057655 | 22.142578 | 실패 |
| Covariance q1 | 2 | 0.002197 | 21.820313 | 통과 |
| HGB geometry q1 | 1 | 0.000385 | 21.820313 | 통과 |

통과한 두 정책의 progress가 동률이어서 고정된 순서로 covariance q1을 선택했다. Bonferroni one-sided risk upper bound는 covariance q1 약 0.7908%, HGB geometry q1 약 0.6215%이다. LTT는 둘을 모두 허용하며 이 수치만으로 covariance 우위를 주장할 수 없다.

Guard에서 선택한 covariance q1의 별도 final test는 progress 21.671875m, unsafe 2/768이었다. Guard를 보고 q 또는 정책을 다시 fit하지 않았다. q0/q0.5의 높은 progress는 이 run에서 정해진 위험 계약을 통과하지 못했으므로 채택하지 않았다.

## 8. QA와 남은 범위

별도 numeric replay가 모든 main quantile과 decision, 120개 stability 결과, PSD 및 coherent closure, guard p-value와 선택, freeze 순서, v0.3 hash 보존, 10,624 source seed의 disjointness를 확인했다. 다섯 개 contract test도 통과했다. 원 결과는 보존되어 있다.

미검증 범위는 real data, closed-loop replanning, continuous-time collision, feasible ego dynamics, 추가 모델 학습 seed에 대한 재현, 독립 외부 연구자의 재현, 그리고 알고리즘의 신규성이다. 다음 연구는 이 작은 구조의 반복 재현과 실제 데이터에서의 margin calibration을 우선해야 한다. 현재 evidence만으로 graph complexity를 추가하지 않는다.
