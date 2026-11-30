# TwinResolve v0.3: 예산을 고려한 관측 가치의 분해

## 연구 질문과 보존한 기준선

이 버전은 하나의 사례에서 진단 신호가 크다는 이유로 관측을 구매하던 v0.2 선택기를 발전시킨다. 질문은 “이 관측으로 모델을 다시 보정했을 때의 효과와, 제한된 전체 예산을 재배분했을 때의 효과를 구분하면 더 유용한 관측을 선택할 수 있는가?”이다.

원래 simulator, 다섯 action의 정의, panel당 8개 사례, action budget 8, query budget 4를 유지한다. 원본 simulator의 calibration CSV가 없으므로 새 fleet이나 support root를 생성하지 않았다. 원래 train/dev/OOD/ID와 A/B future-mean arrays는 모두 역사적으로 노출된 자료다. 이번 결과는 retrospective exploratory replay이며 독립적인 성능 확인이 아니다.

## 1. 제안한 알고리즘

### 1.1 관측에 따라 바뀌지 않는 공통 원점

사례 i, 관측 view v, 보정 action a의 실제 손실을 L(i,v,a)라 하자. 손실은 unmet demand와 electricity cost의 두 성분을 갖는다. 모든 head의 target을 다음과 같이 정의한다.

\[
g(i,v,a)=L(i,0,\mathrm{joint16})-L(i,v,a).
\]

v0.2의 view별 joint16 원점은 관측 view가 고정된 action 비교에 충분했다. 관측 자체의 변화까지 비교하려면 서로 다른 view에 동일한 원점을 적용해야 한다. 새 모델은 base-view joint16만 정확히 0으로 고정하고 다른 view의 joint16 효과도 학습한다.

Inference에는 base history 또는 실제로 구매한 view의 18개 관측 feature만 들어간다. hidden regime와 future outcome은 입력이 아니다. CommonReferenceActionModel은 mean-regression learner이며 SPO+를 구현한 것은 아니다.

### 1.2 예산의 이산 기회비용

현재 구매한 관측 상태에서 예측 utility를 u(i,a)라 둔다. electricity price tradeoff λ를 적용하면 unmet reduction + λ × dollar-cost reduction이다. 사례 i를 제외한 나머지 사례가 예산 b로 얻을 수 있는 최댓값을 다음과 같이 계산한다.

\[
V_{-i}(b)=\max_{\sum_{j\ne i}c(a_j)\le b}\sum_{j\ne i}u(j,a_j).
\]

사례 i가 c개의 단위를 사용할 때 포기하는 값은

\[
\pi_i(c)=V_{-i}(B)-V_{-i}(B-c).
\]

이 문제에서는 c∈{0,1,2}이므로 세 값으로 local action의 전체 예산 맥락을 표현할 수 있다. 다음 등식은 정확하다.

\[
V(B)=V_{-i}(B)+\max_a\{u(i,a)-\pi_i(c(a))\}.
\]

증명은 i의 action을 고정한 뒤 나머지 budget B−c(a)를 최적으로 사용하는 경우를 모두 비교하면 된다. 이 등식은 separable multiple-choice knapsack의 알려진 동적계획 원리에서 직접 나온다. 새 최적화 정리나 실제 outcome에 대한 보장으로 주장하지 않는다. 예측 utility가 틀리면 예측 문제의 정확한 최적화도 실제 좋은 결정을 보장하지 않는다.

### 1.3 관측 가치의 두 성분

현재 관측 상태를 S, 새로운 관측 후 상태를 S′라 하고, 두 상태에서 같은 budget으로 계산한 teacher action plan을 a와 a′라 하자. 같은 future realization에서 다음 두 값을 만든다.

\[
D_{\mathrm{adapt}}=L(S,a)-L(S',a),
\]

\[
D_{\mathrm{reallocate}}=L(S',a)-L(S',a').
\]

따라서

\[
D_{\mathrm{query}}=D_{\mathrm{adapt}}+D_{\mathrm{reallocate}}
=L(S,a)-L(S',a').
\]

첫 항은 action을 유지한 채 추가 관측으로 offset head가 달라지는 효과다. 둘째 항은 그 관측에서 전체 panel의 보정 예산을 다시 배분하는 효과다. 둘 다 양수일 필요가 없다. 이 simulator에서는 관측으로 실제 adaptation target이 바뀌므로 전체 차이를 순수한 정보 가치라고 부르지 않는다.

단순히 예측 최댓값의 증가량을 target으로 삼지 않고, cross-fitted teacher가 선택한 두 feasible plan의 실제 paired loss 차이를 target으로 삼는다. 이는 training simulator가 모든 view/action potential outcomes를 제공할 때 가능한 방식이다. 실제 observational logs에 그대로 적용할 수 있다는 주장은 하지 않는다.

### 1.4 학습과 관측 구매

1. 전체 training panel을 3개 fold로 나눈다. held-out panel은 그 panel의 action teacher 학습에서 제외한다.
2. training panel마다 이미 구매한 관측 수 0, 1, 2, 3에 해당하는 random mask를 하나씩 만든다. 모든 가능한 다음 single-case query에 대해 두 loss 차이를 계산한다.
3. 현재 base history, 자신의 action-benefit predictions, 이산 기회비용, 현재 할당 action, 남은 query budget, query type, λ로 두 성분을 예측한다.
4. inference에서는 아직 구매하지 않은 관측의 실제 값을 읽지 않고 후보 query의 가치를 예측한다. 최고 예측값이 고정 threshold보다 크면 그 관측 하나만 구매한다.
5. 구매한 실제 view로 해당 사례의 action predictions를 갱신한다. 최대 네 번 반복한 뒤 exact knapsack으로 action을 확정한다.

Random training masks와 learned policy가 방문하는 state 분포는 다를 수 있다. 이 설계는 full policy iteration이나 globally optimal multi-query planning이 아니다. 관측 간 complementarity 때문에 greedy query가 실패할 수 있다.

## 2. 참신성 후보와 알려진 구성 요소

이번 연구 후보는 “물리 모델의 보정 자체를 바꾸는 관측”에 대해 adaptation benefit과 feasible panel-wide reallocation benefit을 별도로 학습하고, 정확한 이산 기회비용을 관측 전 context로 제공하는 방식이다.

| 선행연구 | 이미 알려진 내용 | 이번 방법에서 시험할 차이 |
|---|---|---|
| Smart Predict, then Optimize [1] | 예측 손실 대신 downstream decision loss를 고려 | 이 구현은 SPO+ 학습이 아니라 grouped teacher가 만든 realized query-effect target을 학습 |
| Active Feature Acquisition with Generative Surrogate Models [2] | 추가 feature를 구매하는 sequential decision, generative surrogate | 미관측 feature 전체의 생성 모델 없이 paired simulator intervention table에서 two-part query target을 학습 |
| Acquisition Conditioned Oracle [3] | 일반 decision-making을 포함한 nongreedy feature acquisition | 여기서는 budget-coupled repair에 특화된 greedy learner이며 nongreedy 성능 보장을 주장하지 않음 |
| Active Learning for Contextual Linear Optimization [4] | decision boundary/margin을 이용한 training label acquisition | 이번 query는 test-time support observation이며, 보정 target 자체도 달라지는 setting |
| Decision-Focused Sequential Experimental Design [5] | downstream decision 방향의 uncertainty로 experiment 선택 | uncertainty score 대신 cross-fitted realized adaptation/reallocation target과 exact discrete opportunity context를 사용 |
| Active Feature Acquisition for Personalised Treatment Assignment [6] | action effect의 구조를 고려하는 specialized feature acquisition | 의료 CATE가 아닌 paired physical simulator이며 confounding, overlap 해결을 주장하지 않음 |

기회비용, cross fitting, paired differences, value of information은 기존 아이디어다. 위 구성의 특정 결합이 학술적으로 최초인지는 NOT VERIFIED이다. 결과가 좋더라도 full-paper 선행연구 대조와 stronger acquisition baseline 없이는 출판 수준의 novelty를 확정할 수 없다.

## 3. 비교 실험과 판정

| 비교군 | 분리하려는 효과 |
|---|---|
| Same-view joint16 | 복잡한 선택기가 단순한 균등 보정보다 유용한지 |
| Same action learner + fixed discrepancy | 기존 관측 선택을 유지할 때 대비 query learner의 가치 |
| No query | 관측 자체의 필요성 |
| Uniform query | 학습된 query ranking의 필요성 |
| Local query | 다른 사례의 budget competition을 생략한 관측 가치 |
| Budget total | 동일 context에서 decomposition 없이 total realized effect만 학습 |
| Adaptation only | reallocation target을 빼도 같은 결과인지 |
| Budget decomposed | 새 후보 |

Decomposed는 metric별 65-iteration head 두 개, total/local은 130-iteration head 하나를 사용한다. 총 tree 수를 맞췄지만 동일한 hypothesis class나 regularization은 아니다. 따라서 decomposition과 capacity의 효과를 완전히 분리했다고 주장하지 않는다.

λ∈{0,5}, query threshold∈{0,0.02}를 미리 고정했다. threshold 단위는 panel 전체 kWh-equivalent이다. λ는 user가 확인한 경제적 선호가 아니라 탐색용 tradeoff다. 각 family에서 development mean unmet demand가 가장 낮고 fixed-query joint16보다 electricity cost가 USD0.02/session 이상 증가하지 않는 설정을 고른다. 어느 설정도 만족하지 않으면 joint16으로 돌아간다. 각 seed의 선택은 평가 array를 읽기 전에 저장한다.

원래 A/B futures는 각 32개 future fleet의 평균이지만 support panel은 같은 64개다. 세 seed와 32개 future 평균을 독립 support 표본으로 세지 않는다. Confidence interval은 seed 평균 후 whole-panel bootstrap의 기술적 요약이다. 과거에 노출된 cohort이므로 confirmatory inference로 해석하지 않는다.

Headroom은 outcome-aware oracle이 fixed views 또는 모든 views에서 얻는 최저 loss로 계산한다. 이 oracle은 B/Q 예산만 적용하며 electricity-cost guard를 적용하지 않는다. 따라서 비용 제약도 완화한 낙관적 상한이고, histories에서 그 효과를 예측할 수 있다는 뜻이 아니다. A/B action-contrast 차이는 두 평균 간 안정성 진단일 뿐 개별 future의 noise variance 추정이 아니다.

## 4. 실패 조건과 다음 연구의 조건

Query targets가 작은 효과와 큰 future noise를 섞으면 learner가 ranking을 복원하지 못할 수 있다. Calibration uncertainty를 넣지 않은 positive threshold는 실제 query benefit의 lower confidence bound가 아니다. Random-mask training과 on-policy state의 차이도 남는다. 유사한 평균 효과를 가진 action이 많으면 복잡한 acquisition은 실제 비용만 추가할 수 있다.

현재 action units는 원래 연구의 추상적인 optimization-block accounting이다. query units 또한 관측 횟수이며 latency나 dollar acquisition cost가 아니다. 원래 scalar adaptation에는 closed form이 있으므로 “8 units가 실제 계산 자원의 필수 제한”이라는 해석은 잘못이다.

다음 독립 확인은 누락된 원래 calibration source를 복구한 후 새 support roots와 independent future fleets에서 수행해야 한다. 새 현실적 observation/compute cost를 측정하고, train-only policy-state collection을 고정하며, 기존 B 결과로 모델을 다시 조정하지 않는다. 현재 버전은 이런 확인을 대신하지 않는다.

## References

[1] Elmachtoub & Grigas. Smart Predict, then Optimize. https://arxiv.org/abs/1710.08005

[2] Li & Oliva. Active Feature Acquisition with Generative Surrogate Models. ICML 2021. https://proceedings.mlr.press/v139/li21p.html

[3] Valancius et al. Acquisition Conditioned Oracle for Nongreedy Active Feature Acquisition. ICML 2024. https://proceedings.mlr.press/v235/valancius24a.html

[4] Liu et al. Active Learning for Contextual Linear Optimization: A Margin-Based Approach. arXiv:2305.06584v3, revised 2026-11-18. https://arxiv.org/abs/2305.06584

[5] Wan et al. Decision-Focused Sequential Experimental Design: A Directional Uncertainty-Guided Approach. 2026 preprint. https://arxiv.org/abs/2602.05340

[6] Piskorz et al. Active Feature Acquisition for Personalised Treatment Assignment. AISTATS 2025. https://proceedings.mlr.press/v258/piskorz25a.html

Accessed 2026-11-23. Metadata and abstracts were read from primary sources. This is a scoped related-work assessment rather than an exhaustive priority search.
