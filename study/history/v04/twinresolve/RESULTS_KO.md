# TwinResolve v0.4 실제 결과

## 판단

동일 target의 local/full × total/decomposed 비교, 정책 방문 상태 추가 학습, 같은 양의 무작위 상태 추가 대조군, 두 조회 조합과 budget-support 대조군을 실행했다. 구현과 수치 재현은 통과했지만 핵심 unmet 개선의 불확실성 구간은 모두 0을 포함했다. 기존 연구 기준선을 대체할 근거는 확보하지 못했다.

데이터는 기존 simulator bank다. 학습256, dev32, historical OOD64, ID32 panels를 사용했고 model seeds는17/43/97이다. B는 기존 OOD support에 대한32-fleet 평균이다. 새로운 독립 support cohort로 표현하지 않는다. 원래 calibration CSV를 세 archive에서 찾지 못했으므로 신규 calibrated cohort 생성은 미완료다.

## 1. 고정된 조건의 2×2 및 추가 학습 비교

다음은 price0, threshold0으로 모든 방법을 고정한 historical B 결과다. 단위는 unmet kWh/session이다. 낮을수록 좋다. CI는 세 model seed를 평균한 완전한 panel의 descriptive bootstrap이다.

| 비교, 후보−기준 | 차이 | 95% CI | 해석 |
|---|---:|---|---|
| total_full − total_local | −0.001112 | [−0.005457, +0.002874] | 예산 문맥의 추가 효과 미확인 |
| decomp_full − decomp_local | −0.002839 | [−0.006661, +0.000830] | 분해 모델에서도 문맥 효과 미확인 |
| decomp_full − total_full | +0.000331 | [−0.004572, +0.005152] | 분해 자체의 우위 미확인 |
| decomp_local − total_local | +0.002058 | [−0.001865, +0.006022] | 같은 local 입력에서도 분해 우위 미확인 |
| aggregate_total − total_full | −0.002240 | [−0.006411, +0.002193] | 추가 상태 학습의 unmet 우위 미확인 |
| aggregate_decomp − decomp_full | −0.000987 | [−0.005170, +0.003816] | 분해 모델 추가 상태 효과 미확인 |

aggregate_total의 비용은 total_full보다 +0.001588 USD/session, CI [+0.000463,+0.002668] 높았다. 작은 unmet 점 추정 개선만 보고 전체 효율이 좋아졌다고 표현하면 안 된다.

| 고정 조건 정책 | Unmet kWh/session | USD/session |
|---|---:|---:|
| Fixed-query joint16 | 8.915590 | 1.668069 |
| Uniform query | 8.912569 | 1.672990 |
| total_local | 8.899730 | 1.674976 |
| total_full | 8.898618 | 1.674759 |
| decomp_full | 8.898949 | 1.675273 |
| aggregate_total | 8.896377 | 1.676347 |
| aggregate_decomp | 8.897961 | 1.675102 |

각 family에서 dev grid로 별도 선택한 결과도 results/results.json의 B에 있다. 이 경우 aggregate_total의 unmet은8.898278, decomp_full은8.898872다. 작은 순위 차이는 우위의 증명이 아니며, 더 단순한 강한 비교군과의 paired interval을 함께 봐야 한다.

## 2. 추가 행 수를 맞춘 정책 상태 비교

두 outer fold에서128개 held-out training panels의1,008개 정책 상태를 수집했다. 해당 panel은 rollout action teacher와 query collector 양쪽 학습에서 제외했다. 무작위 대조군은 동일 root, 가격, 구매 개수, human/physical 조회 개수, 행 수를 보존한다.

| 고정 price0/threshold0 비교 | Unmet 차이 | 95% CI |
|---|---:|---|
| On-policy total − matched-random total | −0.002139 | [−0.005973,+0.001561] |
| On-policy decomposed − matched-random decomposed | +0.000302 | [−0.004280,+0.004891] |

Dev-selected 비교에서도 total 차이는−0.000217 [−0.003525,+0.003065], decomposed 차이는−0.000360 [−0.005077,+0.004264]다. 상태 수집 자체가 같은 양의 무작위 augmentation보다 낫다는 증거는 없다.

원래 OOD의 frozen-plan replay도 state_control/original_ood_replay.json에 저장했다. 새 학습이나 후보 선택 없이 저장한 actions에 원래 outcome lattice를 적용했다.

## 3. 두 조회 상호작용

Train-only prerequisite에서 oracle nongreedy 추가 이득은0.025521 kWh/panel, positive-complementarity panel 비율은28.125%였다. 사전 기준0.01과20%를 모두 넘어 pair head를 실제 학습했다. 이 수치는 학습 결과를 아는 oracle의 headroom이며 운영 성과가 아니다.

원래 Q4 query model을 Q2에서 실행한 greedy와의 고정 조건 비교에서 pair의 unmet 차이는+0.000405 [−0.004126,+0.004636]였다. 독립 검토에서 이 greedy의 초기 Q2 상태가 학습 support와 다르다는 문제가 확인됐다.

이를 구분하기 위해 같은 첫128개 training roots에서 Q2/Q1 상태를 학습한 total head를 추가했다. Pair 정책의 단일 조회 대안과 greedy 정책이 이 Q2 head를 공유하도록 했다. 결과는 다음과 같다.

| Q2 support를 맞춘 정책 | Unmet kWh/session | USD/session |
|---|---:|---:|
| Greedy two queries | 8.905068 | 1.675461 |
| Pair with single-query alternative | 8.907099 | 1.674346 |

Pair−greedy unmet 차이는+0.002031, CI [−0.002815,+0.006523]다. 비용 차이는−0.001115 USD/session, CI [−0.002105,−0.000014]다. 비용 점 추정은 낮지만 unmet 우위를 보이지 않았으므로 성능 지배 관계로 해석하지 않는다. 두 정책은 같은 조회 상한을 갖지만 pair 정책에는 추가 head와112개 조합 target이 있으므로 순수한 lookahead만의 효과를 분리한 비교도 아니다.

## 4. 동결 시점과 초기 문서 교정

주요 프로토콜은 fitting 전에 동결했다. Matched-state 대조군은 main results 파일이 생기기 전에 동결했다. Q2 support 대조군은 독립적인 설계 검토에서 제안됐고 자체 fitting 전에 동결했지만, 기계 기록상 당시 main results 파일은 이미 생성되어 있었다. 이 차이를 숨기지 않는다. Q2 결과는 설계 검토에 따른 exploratory supplement다.

Q2 코드의 최초 docstring은 main output 생성 전이라고 잘못 적었다. 실행 기록의 boolean이 이를 드러내어, 모델 학습 전에 문서만 수정했다. 최초 코드와 protocol은 two_query_control/initial_design_metadata에 보존했고 변경 내역을 protocol amendment에 기록했다. 비교 방법, grid, data, target은 변경하지 않았다.

독립 검토는 두 조회 family가 joint16으로 fallback할 때 일반 entry point에서4-query budget을 사용할 가능성도 확인했다. 이번 실제 선택에서는 모든 seed가 자체 pair/greedy를 선택해 해당 fallback이 발생하지 않았다. Frozen run은 그대로 보존하고, 이후 호출에는 요청 family의 cap을 유지하는 policy_api.py를 제공했다. 두 fallback contract tests가 이를 검증한다.

## 5. QA와 자료

- 주요 run:5,760개의 panel plans에서 접근 log와 예산을 검사했고 결과 수치를 독립 재계산했다. 최대 재생 오차0.
- 두 supplement:1,152개의 panel plans를 재검수했다. 최대 재생 오차0.
- 두 조회 family의 실제 조회 수는2이하, action budget은8이하였다.
- 세 seed마다 저장 모델에서 정책을 재현하고 구매하지 않은 view를 교란해도 결과가 같음을 확인했다.
- 일곱 개 property/fallback tests를 실행했다.
- 별도 검토에서 decomposition identity50개 사례의 최대 오차0, original OOF fold assignments와 outer/inner partition을 확인했다.
- 신규 support cohort, 실세계 운영, 방법론의 선행성은 NOT VERIFIED다.

주요 run은약535초였다. Supplement와 별도 QA 시간은 포함하지 않은 값이다. 결과를 보고 기존 기준선이나 원본 성과를 변경하지 않았다.

## 다음 연구에 남긴 문제

현재 자료에서는 매우 작은 query benefit과 single-future training target의 변동을 분리하기 어렵다. 다음 실험은 원래 calibrated simulator를 재현한 뒤 새로운 support/future cohorts에서 paired expected utility의 안정성을 먼저 확인해야 한다. 그 전에 더 많은 query heads나 상호작용 차수를 추가할 근거는 없다. 상태 수집과 pair target의 구현은 유지하되, 양의 성능 주장과 연구 기준선 교체는 보류한다.
