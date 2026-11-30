# Physical-Causal v0.3: response contrast를 이용한 내부 진단과 커버리지 보존 선택

## 1. 이번 버전의 연구 질문

고정된 물리 모델의 내부 attention 경로에 개입했을 때 출력이 얼마나 변하는지와, 실제 물리 개입에 대한 모델의 반응이 얼마나 틀리는지는 다른 양이다. v0.2에서는 전자를 절댓값으로 평균하여 학습 샘플을 선택했고, 동일 예산의 uniform selection보다 response error가 컸다. v0.3은 내부 개입을 유지하되 진단량을 실제 response 평가식에 정렬하고, 관측 정보만 사용하는 위험 예측기보다 유용한지 먼저 확인한다.

구체적인 가설은 다음과 같다.

“관측 이력과 native prediction으로 구성된 고정 용량의 예측기에서, paired physical response에 정렬된 signed attention-ablation feature가 response error의 예측과 제한된 추가 학습 자료의 선택을 개선하는가?”

이 가설은 `I(Y; Z | X)>0`라는 정보 이론적 주장이 아니다. 고정된 모델에서 내부 진단 `Z=g(X)`이므로 충분한 전체 관측 `X`에 조건부인 새로운 정보가 생기지 않는다. 검증 대상은 유한 데이터, 제한된 model class, 제한된 계산량에서의 유용한 표현이다.

## 2. 새로 정의한 방법

### 2.1 평가 대상과 맞는 signed feature

각 physical root에 두 세계 `w∈{0,1}`와 query commands `u∈{8,16,24,32}`가 있다. 실제 response 평가량은 다음과 같다.

\[
C(a)=(a_{1,32}-a_{0,32})-(a_{1,8}-a_{0,8}).
\]

native predictor를 `f`, prefix attention-value contribution을 지운 predictor를 `f^{-h}`라 두면 경로별 진단은 다음과 같다.

\[
z_h=C(f-f^{-h}).
\]

전체 attention head를 함께 지우는 경로와 세 head를 각각 지우는 경로를 사용한다. query token에서 history tokens 0–6의 value contribution만 0으로 만든다. 별도의 전체 재학습 없이 원래 가중치와 동일한 NumPy forward를 사용한다. 4개의 signed values와 그 절댓값 4개가 내부 feature이다.

학습 목표는 실제 response error `e=|C(f)-C(y)|`이다. 단순한 factual prediction error나 평균 activation change를 대신 사용하지 않는다.

### 2.2 관측 정보 대비 증분 예측 검사

세 위험 예측기를 동일한 HistGradientBoosting 설정으로 학습한다.

| 위험 예측기 | 입력 | 용도 |
|---|---|---|
| Observable-only | 두 세계의 32개 이력 command/meter 값과 native prediction 8개 | 필수 비교군 |
| Internal-added | Observable-only + signed/absolute internal feature 8개 | 새 표현의 유용성 검사 |
| Shuffled internal | Observable-only + design stratum 안에서 무작위로 섞은 internal feature | 추가 차원이나 잡음 효과 검사 |

5-fold cross fitting은 paired root 단위로 분할하며 design stratum 비율을 유지한다. 하나의 root에 속한 두 세계와 네 command는 fold를 넘지 않는다. model seed별 OOF prediction을 저장한다. 이 파일럿에서 사용하는 세 조건은 결과를 보기 전에 고정했다.

1. 모든 native seed에서 internal-added의 OOF MSE가 observable-only보다 작다.
2. seed 평균 상대 MSE 감소가 observable-only 대비 2% 이상이다.
3. seed 평균 상대 MSE 감소가 shuffled internal 대비 2% 이상이다.

이 조건을 충족할 때만 gated candidate가 internal-added score를 사용한다. 그렇지 않으면 uniform-coverage arm과 완전히 동일한 root index를 사용한다. 2%는 이 파일럿의 실용적 screening threshold이며 통계적 유의수준이 아니다. OOF gate 자체를 독립 검증 결과라고 표현하지 않는다.

### 2.3 커버리지 보존 선택

각 design stratum에서 unlabeled pool의 관측 meter 이력만 이용해 4개 KMeans cell을 만든다. hidden physical state, future label, model response error는 clustering에 사용하지 않는다.

cell 크기가 `N_c`, stratum 전체 크기가 `N`, 선택 예산이 `B=96`이면 cell quota는 `B N_c/N`를 largest remainder 방식으로 정수화한다. 각 cell의 quota 중 `floor(0.75 q_c)`개는 모든 arm이 공유하는 무작위 anchor로 선택한다. 나머지만 각 arm의 priority로 순위를 정한다.

\[
S=S_0\cup\operatorname*{argmax}_{T}\sum_{i\in T}\widehat e_i,
\quad |(S_0\cup T)\cap c|=q_c.
\]

각 cell 안의 top-k가 이 modular objective의 정확한 해이다. 여기서 `e`는 error proxy이고 학습 후 실제 error reduction의 직접 추정량은 아니다. 어려운 샘플이 반드시 학습에 유용하지 않다는 한계는 최종 repair 결과로 별도 검증한다.

### 2.4 동일한 repair learner로 최종 효용 측정

선택 이후의 residual repair 모델, hyperparameters, native checkpoints, feature contract, clipping을 v0.2와 동일하게 유지한다. repair inference는 한 세계의 관측 이력, query command, native prediction만 받는다. paired-world 자료는 acquisition과 평가에만 필요하다.

모든 arm은 800개의 공통 pilot labels와 480개의 selected pool labels를 사용한다. 추가로 선택된 root가 가진 2 worlds × 4 commands의 outcome을 학습한다. 총 1,280 labeled roots는 모든 arm에서 동일하다.

새 acquisition 방법만 바꾸므로 성능 차이를 별도의 repair architecture 변경으로 설명할 여지를 줄였다. native attention weight 자체를 수정하지 않으므로 이 결과는 native mechanism repair가 아니다.

## 3. 정확하게 말할 수 있는 성질

### 3.1 공통 모드 제거

ablation-induced output change가 `δ(w,u)=a(w)+b(u)`이면 `C(δ)=0`이다. 따라서 세계에 공통인 query effect나 command와 무관한 world offset은 진단 점수에서 제거된다. 예를 들어 모든 8개 출력이 100 A 변해도 response contrast는 0일 수 있다.

이는 선형 contrast의 직접적인 성질이며, 새로운 인과 식별 정리가 아니다. response-relevant change가 제거되지 않는다는 보장도 없고, 지운 activation이 실제 물리 변수를 나타낸다는 결론도 나오지 않는다.

### 3.2 cell marginal 보존

largest remainder quota는 각 cell에서 `|q_c/B - N_c/N|<1/B`를 만족한다. `m`개 cell에서 선택 집합과 pool의 cell marginal 간 total variation은 `m/(2B)`보다 작거나 같다. 이는 coarse coverage에 관한 유한 집합의 계산적 성질이다. cell 안의 분포, hidden state의 coverage, 학습 후 test loss에는 동일한 보장이 없다.

### 3.3 제한된 변경량

선택 arm은 uniform reference와 cell별 `floor(0.75 q_c)`개의 anchor를 공유한다. 따라서 전체 교체 가능한 비율은 `1 - Σ floor(0.75q_c)/B`이며, `0.25 + m/B` 이하이다. 이것은 dataset overlap bound이고 학습 모델의 성능 보장이 아니다.

## 4. 선행연구와 차별화 후보

| 선행연구 | 이미 알려진 내용 | 이번 구현에서 다른 부분 | 주장할 수 없는 것 |
|---|---|---|---|
| Yoo & Kweon, CVPR 2019, Learning Loss for Active Learning [1] | 학습된 loss predictor로 unlabeled data 선택 | signed physical-response contrast를 진단 feature와 위험 목표에 함께 사용하고, full-observable comparator와 shuffled control로 먼저 검사 | loss prediction을 새로 발명했다는 주장 |
| Ash et al., ICLR 2020, BADGE [2] | gradient representation에서 uncertainty와 diversity 결합 | gradient pseudo-label selection 대신 paired response-aligned attention deletion; 고정 observable cell quota와 shared random anchor | uncertainty + diversity 자체의 신규성 |
| Geiger et al., ICML 2022, IIT [3] | high-level causal model과 neural representation을 정렬하여 counterfactual interchange training | 구조를 학습시키기 전에 진단량이 실제 error 예측에 도움이 되는지 검증 | causal abstraction, IIT 구현 또는 zero-loss 인과 보장 |
| Tang et al., AISTATS 2026, R-IDeA [4] | model misspecification에서 representativeness, informativeness, error amplification을 함께 고려 | 특정 native attention 진단을 사용하며 coarse coverage를 명시적 quota로 강제하고 유용성 실패 시 fallback | 대표성 보존 active learning 전체의 최초 제안 |

참신성 후보는 “response metric과 동일한 contrast를 internal intervention에 적용하고, 관측 대비 증분 가치가 확인된 경우에만 coverage-constrained acquisition에 연결한다”는 구체적 결합이다. 전면적인 문헌 독창성은 NOT VERIFIED이다. 구성 요소의 결합만으로 출판 수준의 신규성이 성립한다고 판정하지 않는다. 이후 가치가 입증되면 multi-parameter intervention, native adapter training, real sensor shifts로 범위를 넓힐 수 있다.

## 5. 반증 가능성과 중단 기준

1. 내부 feature는 deterministic transform이다. 충분히 강한 observable-only learner가 같은 함수를 학습하면 추가 이득이 사라질 수 있다.
2. attention zeroing은 off-manifold intervention이다. 큰 signed change가 실제 물리 메커니즘의 결함을 뜻하지 않는다.
3. risk prediction 개선이 acquisition utility 개선을 보장하지 않는다. 대체 불가능한 noise나 모호한 상태를 우선 선택하면 repair가 악화될 수 있다.
4. 이미 포화된 observable history로 두 hidden state가 구별되지 않으면 feature engineering으로 원천적 식별 불가능성을 해결할 수 없다.
5. coarse cell quota가 충분한 continuous coverage를 보장하지 않는다. cell 안에서 높은 위험 root만 고르면 편향이 남는다.
6. simulator의 A/B acceptance는 물리 response와 관측 패턴으로 정의된 특수 population이다. 이를 일반 센서 운영 분포라고 표현하지 않는다.

최종 성능 gate는 A/B paired-root bootstrap에서 gated candidate minus uniform-coverage의 response MAE 차이 95% 상한이 −0.02 A 미만이고, ordinary factual MAE 악화가 0.1 A 이하일 때만 통과한다. 통과해도 이 simulator pilot 안에서의 지지이며 real-world validation은 아니다.

## 6. 실험 조건과 반드시 유지하는 구분

새 protocol namespace에서 pilot 800 roots, pool 1,920 roots, evaluation 960 roots를 생성한다. A/B뿐 아니라 ordinary/S/T를 모두 평가한다. original native checkpoints 17/43/97은 고정한다. 추가 학습은 CPU residual learners와 risk predictors이며 GPU training을 수행했다는 주장을 하지 않는다.

새 evaluation roots는 모든 selection 및 repair models를 저장하고 해시를 기록한 뒤 생성한다. pool outcomes는 simulator 파일에 존재하지만 acquisition 함수의 입력으로 전달하지 않는다. full-pool risk 성능을 계산하는 작업은 selection/model freeze 이후의 진단이며, 그 값으로 gate를 수정하지 않는다.

동일 label budget은 동일 compute cost를 뜻하지 않는다. internal acquisition은 2,720 roots × 8 examples × 3 native seeds × 4 ablation forwards를 추가로 필요로 한다. uniform acquisition은 이런 forward가 필요하지 않다. 여기서 generator가 전체 pool의 outcome을 이미 계산하므로 실제 annotation·simulation 비용 절감 실험도 아니다.

## References

[1] Yoo, D. & Kweon, I. S. Learning Loss for Active Learning. CVPR 2019. https://openaccess.thecvf.com/content_CVPR_2019/html/Yoo_Learning_Loss_for_Active_Learning_CVPR_2019_paper.html

[2] Ash, J. T. et al. Deep Batch Active Learning by Diverse, Uncertain Gradient Lower Bounds. ICLR 2020. https://arxiv.org/abs/1906.03671

[3] Geiger, A. et al. Inducing Causal Structure for Interpretable Neural Networks. ICML 2022. https://proceedings.mlr.press/v162/geiger22a.html

[4] Tang, R., Sloman, S. J. & Kaski, S. Representative, Informative, and De-Amplifying: Requirements for Robust Bayesian Active Learning under Model Misspecification. AISTATS 2026. https://proceedings.mlr.press/v300/tang26d.html

Search access: 2026-11-23. Primary metadata/abstracts and the v0.2 executed code were used. This table is a scoped related-work comparison, not an exhaustive novelty certification.

## 독립 검토에서 추가한 통제군 한계

Shuffled internal feature는 전체 pilot stratum 안에서 먼저 섞은 뒤 OOF fold를 적용했다. 따라서 해당 control은 held-out fold의 label을 사용하지 않지만, feature 값은 training fold와 validation fold 사이에 이동할 수 있는 feature-only transductive control이다. Observable/internal OOF 모델의 label 분리와 acquisition label 경계는 유지된다. 다음 독립 protocol에서는 fold별 train/validation 안에서 각각 shuffle하여 더 엄격한 control을 만드는 것이 적절하다. 현재 동결 protocol과 결과는 변경하거나 다시 실행하지 않았다.
