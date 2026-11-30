# MAPSCALE v0.3: 방향별 수정 위험과 시간적 대응 근거

## 1. 결론과 채택 상태

새 방법을 구현하고 원본 v0.2와 다른 seed의 합성 sequence 64개에서 검증했다. 시간적 입력 자체의 추가 가치는 관측됐지만, 이번에 제안한 correspondence-margin 모듈이 더 단순한 방향별 수정 규칙을 이긴다는 근거는 나오지 않았다. 따라서 새로운 모듈의 채택 판정은 REJECTED다. 원본 MAPSCALE 코드와 기존 성과는 변경하지 않았다.

이번 결과의 가치는 무엇을 새로 주장할 수 없는지 구분한 데 있다. 현재 프레임만 사용하는 강한 모델을 먼저 세우고, 과거 프레임의 대응을 깨뜨린 대조군과 비교했다. 단순히 temporal 모델이 raw source보다 좋다는 결과를 시간적 정보의 독립적인 기여로 해석하지 않았다. 평가 대상은 생성된 gray/probability 영상이며, 실제 MAPSCALE backbone이나 Waymo video 성과가 아니다.

| 방법 | Sequence macro F1 | FN rate | FP rate | Current 기준 회복 FN | Current 기준 잃은 TP |
|---|---:|---:|---:|---:|---:|
| Raw synthetic probability | 0.436265 | 0.346937 | 0.142775 | 2,277.0 | 49,557.3 |
| Current-only Ridge | 0.984571 | 0.029904 | 0.000004 | 0 | 0 |
| Aligned temporal Ridge | 0.985960 | 0.027176 | 0.000014 | 1,000.0 | 549.0 |
| Broken-correspondence Ridge | 0.983201 | 0.030157 | 0.000281 | 373.0 | 403.7 |
| Joint aligned/broken training, no gate | 0.986538 | 0.026044 | 0.000012 | 982.7 | 371.3 |
| EMA | 0.667443 | 0.246598 | 0.052702 | 2,617.3 | 34,964.7 |
| Proposed directional correspondence gate | 0.985387 | 0.028337 | 0.000004 | 251.7 | 0 |
| Same directional gate without correspondence margin | 0.985388 | 0.028334 | 0.000004 | 252.3 | 0 |

횟수는 각 seed의 전체 test 합계를 평균한 값이라 소수가 나올 수 있다. 모델 seed 3개를 독립 test sequence 192개로 간주하지 않았다. 원본 데이터 생성 조건과 크기도 v0.2와 다르므로 위 숫자를 v0.2 대비 성능 상승으로 표현할 수 없다.

| 비교 | F1 차이 | 95% paired root bootstrap 구간 | 해석 |
|---|---:|---|---|
| Candidate minus current | +0.000815 | [0.000693, 0.000942] | 작은 합성 pilot 개선 |
| Candidate minus no-margin | -0.00000152 | [-0.00000457, 0] | 새 margin의 추가 가치 없음 |
| Candidate minus joint | -0.001151 | [-0.001439, -0.000855] | 더 강한 ungated 비교군에 열세 |
| Temporal minus current | +0.001389 | [0.000982, 0.001796] | 관측 입력 내 temporal 추가 가치 |
| Temporal minus broken | +0.002759 | [0.001948, 0.003550] | 같은 feature 수와 표본 수의 대응 대조군보다 우세 |

Candidate의 current 대비 F1 개선은 약 0.0815 percentage points다. 큰 성능 도약이나 실환경 개선으로 표현하지 않는다. 구간은 탐색적이며 다중 비교 보정은 하지 않았다. 근거: `results/results.json`, `results/root_metrics.json`.

## 2. v0.2에서 보존하고 바꾼 부분

보존한 부분은 수정된 rectangle clipping, 과거/현재 gray만 사용하는 shift 추정, 관측 입력과 annotation의 분리, root별 macro 집계, seed 평균 뒤 root bootstrap, prediction freeze 방식이다. 원본 `temporal_method.py`를 별도 snapshot으로 복사했고 해시 일치를 확인했다.

변경한 부분은 세 가지다. 첫째, current-only predictor가 이전 프레임이나 temporal support mask를 간접 사용하지 않도록 6개 current feature만 준다. 둘째, 분류를 바꾸는 사건을 네 가지로 나눈다. 회복한 FN, 잃은 TP, 추가 FP, 제거한 FP다. 셋째, 합성 source probability와 EMA 사이의 Brier gain 예측을 그만두고 current-only mask를 기준으로 방향별 수정 허용 규칙을 학습/선택한다.

새 synthetic nuisance는 label과 무관하게 선택한 image rectangle의 gray와 probability를 0.5 근처로 바꾸는 sensor patch다. 모든 split에서 절반의 root에 같은 생성 규칙을 적용했다. 이전 v0.2의 test 전용 intensity transform은 끄고, corrected generator의 nominal branch를 사용했다. 이 선택과 seed는 fitting 전 고정했다. 정답 mask, 실제 camera shift, occlusion annotation은 prediction feature에 들어가지 않는다.

## 3. 구현한 알고리즘

### 3.1 Strong baseline과 matched controls

현재 관측을 \(x_t\), 정렬한 이전 관측을 \(w_t\)라고 하자. 현재 관측에는 현재 probability, confidence, gray, probability 제곱, local probability, local gray가 포함된다.

\[
r_t=f_{\mathrm{current}}(x_t),\qquad b_t=\mathbf{1}[r_t\ge0.5].
\]

현재 전용 Ridge는 6개 feature를 쓰며 모든 frame pixel에서 예측한다. Temporal Ridge와 broken-correspondence Ridge는 동일한 15개 feature, 동일한 학습 pixel index, 동일한 Ridge regularization을 사용한다. Broken 모델에서는 이전 observation의 두 plane을 수평 13 pixel roll한 후 같은 정렬 과정을 적용한다. 이것은 시간적 대응을 시험하는 대조군이며, 물리적 반사실 세계를 생성했다고 주장하지 않는다.

Joint 모델 \(h\)는 aligned input, 13-pixel roll input, 29-pixel roll input을 같은 training label과 함께 학습한다. 학습 행은 세 배지만 추가 annotation은 없다. Ridge alpha도 세 배로 두어 평균 손실 기준 regularization 비율을 유지했다. 이 모델은 candidate와 no-margin ablation이 함께 사용한다.

### 3.2 Signed correspondence support

\[
p_i=h(x_t,w_t)_i,\qquad
\bar p_i^{\mathrm{broken}}=\tfrac12\sum_{k\in\{13,29\}}h(x_t,\operatorname{roll}_k(w_t))_i.
\]

실제 구현은 이전 raw observation을 roll한 후 정렬과 support 계산도 다시 수행한다. 위 표기는 그 절차 전체를 간략히 나타낸다.

추가 방향과 제거 방향의 근거를 각각 정의한다.

\[
c_i^+=p_i-\bar p_i^{\mathrm{broken}},\qquad
c_i^-=\bar p_i^{\mathrm{broken}}-p_i.
\]

\(0\to1\) 수정은 current mask가 음성이고, observed correspondence support가 있으며, \(p_i\ge0.5\), \(1-p_i\le e_+\), \(c_i^+\ge\gamma\)인 경우에만 허용한다. \(1\to0\) 수정은 current mask가 양성이고, support가 있으며, \(p_i<0.5\), \(p_i\le e_-\), \(c_i^-\ge\gamma\)인 경우에만 허용한다. 나머지 pixel은 그대로 유지한다.

이때 \(p_i\)는 clipped Ridge score다. 확률 보정이 검증되지 않았으므로 \(1-p_i\)와 \(p_i\)를 실제 오류 확률의 상한이라고 부르지 않는다. \(c\) 역시 model sensitivity이며 실제 수정 유용성이나 인과 효과를 뜻하지 않는다. 이 구분이 다음 단계의 핵심 연구 문제다.

### 3.3 Objective와 위험 관리

Development sequence 24개에서 \(\gamma\in\{0,0.02,0.05\}\), \(e_+,e_-\in\{0.1,0.25,0.4\}\)인 27개 정책을 비교한다. Always-current와 항상 적용하는 EMA 3개도 정책군에 포함했다. Sequence macro F1을 최대화하되 다음 empirical guard를 모두 적용한다.

- Current 대비 FN rate 증가 0.005 이하.
- Current 대비 FP rate 증가 0.002 이하.
- 잃은 TP / 실제 positive 수 0.01 이하.
- 추가 FP / 실제 negative 수 0.002 이하.

세 seed 모두 \(\gamma=0\), \(e_+=0.4\), \(e_-=0.1\)을 선택했다. Gamma가 0이어도 부호 조건은 남아 있다. 같은 방향별 오류 기준을 쓰되 부호와 margin 검사를 제거한 ablation이 실제로 더 단순하며 결과도 조금 더 좋았다.

선택한 정책은 별도의 guard root 24개에서 검사했다. 두 bounded root loss에 대한 Hoeffding와 union bound를 쓰면

\[
U_j=\bar L_j+\sqrt{\frac{\log(2/\delta)}{2n}},\qquad \delta=0.05.
\]

Observed loss가 0이어도 \(n=24\)에서는 여유 항이 약 0.2772다. 0.01 및 0.002의 목표를 충족하지 못한다. 따라서 correction policy에 통계적 위험 보장을 부여하지 않는다. 형식적 fallback은 analytically zero edit인 always-current다. 이 bound도 독립 bounded sequence와 동일한 목표 분포를 전제로 하며, 합성 generator의 finite stratified root 배열이나 domain shift에 대한 추가 정당화가 필요하다. Pixel 수를 calibration 표본 수로 계산하지 않는다.

이 표본 수에서 certification이 불가능하다는 점은 결과를 보기 전 bound만으로 알 수 있다. 같은 Hoeffding bound로 0.002를 통과하려면 observed loss가 0인 이상적인 경우에도 적어도 461,110개의 독립 root가 필요하다. 따라서 이 guard는 작은 pilot에서 보장을 얻는 실용적인 절차로 제안하지 않는다. 또한 \(\delta=0.05\)의 union bound는 한 seed의 고정 모델에서 두 loss만 동시에 다룬다. 세 seed 전체에 대한 simultaneous 95% 보장은 아니다.

## 4. 검증 가능한 성질과 범위

현재 mask의 counts를 \(TP,FP,FN\), 네 수정 사건을 각각 \(R,L,A,D_r\)라고 하자. \(R\)은 회복한 FN, \(L\)은 잃은 TP, \(A\)는 추가 FP, \(D_r\)는 제거한 FP다. \(Z=2TP+FP+FN\)이라 두면

\[
\Delta TP=R-L,\qquad
\Delta N_{\mathrm{pred+}}=R+A-L-D_r.
\]

두 F1 분모가 양수인 경우 다음 식은 실제 F1 개선의 필요충분조건이다.

\[
Z(R-L)-TP(R+A-L-D_r)>0.
\]

이는 F1 정의에서 직접 얻는 counts 항등식이다. 새로운 최적화 정리나 Bayes optimality 주장이 아니다. 구현의 `f1_gain_numerator`를 500개 무작위 mask 쌍에서 실제 F1 차이와 비교했다. 이 관계는 FP 감소만 보여주면서 TP 손실을 숨길 수 없도록 평가 설계를 정한다. Test annotation을 이용해 정책을 선택하는 데 쓰지 않았다.

변경하지 않는 mask를 항상 후보에 넣었으므로 development empirical objective는 해당 guard 아래 current-only보다 낮은 후보를 선택할 필요가 없다. 이 성질이 test 일반화 보장을 의미하지 않는다. 또한 joint ungated 모델은 성능 비교군에 있지만 candidate policy family의 always action은 아니므로 전체 비교군에 대한 최적 선택을 보장하지 않는다.

## 5. 참신성 감사

Temporal uncertainty를 이용한 오류 판별 [R1], distortion-aware correction [R2], propagation과 correction의 분리 [R3]는 이미 알려져 있다. F-measure를 직접 고려하는 plug-in decision [R4], 분리된 calibration에서 risk를 검사하는 방법 [R5], monotone risk control [R6]도 선행연구가 있다. 따라서 temporal gate, confidence filter, F1 최적화, risk guard 각각을 새로운 알고리즘이라고 주장하지 않는다.

| 관련 연구 | 이미 알려진 기여 | 이번에 시험한 차이 | 현재 판정 |
|---|---|---|---|
| Maag et al. temporal uncertainty [R1] | 과거의 uncertainty/shape로 instance 품질과 오류 평가 | Semantic pixel 수정의 두 방향과 current-only 기준의 네 사건 분해 | 문제 구성의 차이는 있으나 novelty 확정 아님 |
| DAVSS [R2] | 왜곡된 propagated feature를 선택적으로 보정 | 같은 predictor에서 관측 대응과 깨진 대응을 비교하는 부호 검사 | 추가 효용 미검증 |
| Reliable Propagation-Correction [R3] | 신뢰할 수 있는 cue를 이용한 보정과 전파의 분리 | 강한 current-only output을 고정 기준으로 삼는 제한적 edit policy | 자체만으로 새로운 원리 아님 |
| F-measure plug-in optimization [R4] | 확률 모델과 F-measure decision 분리 | 네 방향별 사건을 명시해 FP 개선과 TP 손실을 함께 검사 | 항등식은 새 정리 아님 |
| Learn then Test [R5] | 별도 calibration에서 선택 정책 위험 제어 | Root-level paired added-harm audit | 이미 알려진 통계 원리 적용 |
| CRC [R6] | Bounded monotone loss에 대한 risk control | 다방향 correction은 그대로 monotone하지 않음 | CRC guarantee를 주장하지 않음 |

추가로 검색된 CARTN [R7]은 branch-masked prediction, temporal inconsistency, selective representation repair를 결합하는 매우 가까운 선행 후보다. 검색 가능한 publisher record와 저자 홈페이지는 확인했으나 publisher 본문 직접 열기는 403이었다. Issue metadata는 March 2027이고 저자 홈페이지는 September 2026 acceptance를 적고 있다. 실제 online-first 날짜는 NOT VERIFIED다. 이 자료 때문에도 counterfactual audit와 repair의 결합 자체를 새로운 발상이라고 주장할 수 없다. 주된 비교는 본문/초록이 직접 확인된 [R1]~[R6]에 근거했다.

새로운 contribution 후보는 correspondence-sensitive score 자체가 아니라, 그 score가 실제 방향별 correction utility를 추가로 예측하는지 증명하는 것이다. 이번 pilot은 그 추가 가치를 입증하지 못했다. 알고리즘 이름을 붙이거나 복잡도를 높여 참신성이 확보되었다고 판정하지 않는다.

## 6. 다음 방법론: sensitivity 대신 실제 utility contrast

이 절은 설계 제안이며 새로운 성능 실험을 수행한 결과가 아니다. `utility_contrast_component.py`는 다음 학습 target의 정확한 정의만 구현했다. 두 unit test에서 action이 같을 때 contrast가 0이고 weighted loss 차이와 일치하는지 확인했다. 학습기와 실환경 검증은 아직 없다.

Root 단위로 out-of-fold 학습한 current/aligned/broken expert를 고정한다. 같은 labeled training pixel에서 aligned action과 broken action을 실제로 비교한다. 네 directional event vector를

\[
E(a,y)=(\text{recovered FN},\text{lost TP},\text{added FP},\text{removed FP})
\]

로 두면 supervised utility contrast는

\[
T=E(a_{\mathrm{aligned}},y)-E(a_{\mathrm{broken}},y)
\]

다. 이 target은 posterior 변화가 크더라도 실제 두 action이 같으면 정확히 0이다. 다음 모델은 \(T\)의 조건부 평균과 각 방향의 absolute event risk를 각각 예측한다. 학습에는 label이 필요하지만 inference에는 현재/과거 관측과 고정 expert의 score만 사용한다. 최종 edit selection은 predicted gain과 lost-TP/added-FP budget을 함께 사용하며, 별도 sequence calibration에서 검증한다.

이 target 정의와 posterior sensitivity의 구분은 연구의 실질적인 초점이 될 수 있다. 다만 cost-sensitive learning과 policy-value estimation은 알려진 영역이므로 이 구성 역시 선행연구 대비 독창성과 실증 개선을 별도로 검증해야 한다. 현재 결과를 본 뒤 threshold나 generator를 바꾸어 재실험하지 않았다. 후속 실험을 한다면 protocol을 새로 고정하고 기존 test 64개는 개발 데이터로만 취급해야 한다.

## 7. 다음 채택 기준

먼저 same-expert no-margin 정책을 강한 baseline으로 남긴다. Utility contrast 모델은 root OOF gain prediction에서 단순 current/temporal observation 모델을 이겨야 하며, shuffled-within-regime target 대조군보다도 좋아야 한다. 그다음 같은 annotation, 학습 행, model capacity, inference 비용을 따로 기록한 조건에서 paired direction-risk/F1 frontier를 비교한다. 간단한 ungated joint model이 위험 예산 안에서 더 좋으면 복잡한 policy는 채택하지 않는다.

최종 단계는 실제 원본 backbone probability와 optical flow 오류가 있는 video다. 현재 실험은 작은 integer translation, 짧은 두 프레임 history와 합성 nuisance만 다룬다. 긴 occlusion 뒤 object identity 유지, 물리적 latent state, foundation model 내부 회로 해석, customer deployment를 증명하지 않는다. JD에서는 evaluation design과 negative control 구현 역량을 보여주는 자료로만 연결할 수 있다.

추가 numeric audit에서 test의 576개 frame pair 모두 정수 shift를 정확히 찾았고, 평균 observed support는 93.55%였다. 따라서 correspondence 실패에 대한 robustness를 실증한 결과가 아니다. 생성기의 gray는 lane mask와 강하게 연결되어 있어 current-only F1 자체가 98.46%다. Brier 진단에서는 broken model의 평균 손실 0.01210이 temporal 0.01225보다 조금 낮은데, mask F1은 temporal이 높았다. 확률 손실과 thresholded mask utility가 동일하지 않다는 점도 유지된다. 이 Brier 분석은 post-hoc이며 정책 선택에 쓰지 않았다.

## 8. 재현과 QA

`python3 -m unittest -v test_directional_method.py test_utility_contrast_component.py`로 11개 검사를 실행한다. `python3 directional_method.py --output reproduction`으로 별도의 동일 seed 재현을 할 수 있다. 동일 seed 재현은 새로운 독립 실험이 아니다. `python3 verify_results.py`는 저장된 fitted coefficient로 모든 test mask를 재구성하고 counts를 별도로 집계한다.

`verification.json`이 numeric audit 결과이며, `results/models_and_selection.json`에는 fitted coefficient와 development selection 전체가 있다. `protocol_freeze.json`, `results/pre_test_freeze.json`, `results/prediction_freeze.json`은 각 단계의 내용 해시를 보존한다. 이는 한 프로세스 안에서의 분리이며 외부 블라인드 실험이나 신뢰할 수 있는 timestamp 인증은 아니다. 최초 static-review draft와 교정 사유는 `initial_draft/`에 그대로 남겼다. 이후 test 결과를 본 뒤 실행 알고리즘을 수정하지 않았다.

현재 generator의 모든 semantic annotation pixel은 valid다. Directional transition 집계는 이 계약을 전제로 하며 별도 validity mask를 적용하지 않는다. 실제 video에서 ignore/unlabeled pixel이 존재하면 confusion counts와 동일한 validity mask를 transition에도 적용한 adapter가 필요하다. 현재 숫자에는 영향이 없고, 실제 자료 지원은 NOT VERIFIED다.

필요 패키지: Python 3.12, NumPy, SciPy, scikit-learn, threadpoolctl. 실행은 CPU 단일 thread 제한으로 수행했다. 약 18초는 이 작은 synthetic 전체 pilot의 wall time이며 native backbone inference latency나 production 처리량이 아니다.

## References

[R1] Maag et al. Improving Video Instance Segmentation by Light-weight Temporal Uncertainty Estimates. https://arxiv.org/abs/2012.07504

[R2] Zhuang et al. Video Semantic Segmentation with Distortion-Aware Feature Correction. Official project: https://jfzhuang.github.io/DAVSS.github.io/ ; official source: https://github.com/jfzhuang/DAVSS

[R3] Xu et al. Reliable Propagation-Correction Modulation for Video Object Segmentation. https://www.microsoft.com/en-us/research/publication/reliable-propagation-correction-modulation-for-video-object-segmentation/

[R4] Dembczynski et al. Optimizing the F-Measure in Multi-Label Classification: Plug-in Rule Approach versus Structured Loss Minimization. ICML 2013. https://proceedings.mlr.press/v28/dembczynski13.html

[R5] Angelopoulos et al. Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control. https://arxiv.org/abs/2110.01052

[R6] Angelopoulos et al. Conformal Risk Control. https://research.google/pubs/conformal-risk-control/ ; https://arxiv.org/abs/2208.02814

[R7] Meng and Lin. CARTN: Counterfactual audit and repair for trust-aware multi-signal streaming LiDAR segmentation. Publisher search record: https://www.sciencedirect.com/science/article/pii/S1566253526006858 ; author homepage: https://sites.google.com/site/jiognhaolin/home . Publisher issue: March 2027; author-reported acceptance: September 2026; online-first date NOT VERIFIED. Do not cite as a confirmed 2026 issue publication.
