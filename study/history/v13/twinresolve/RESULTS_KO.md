# TwinResolve v0.13: 손실 가중 선택과 세 행동 정책의 실제 결과

## 결론

개선안을 구현하고 새 synthetic roots 896개에서 학습·개발·독립 calibration을 실행했다. 세 행동의 상대 비용을 학습한 ridge 모델은 p=5, c=0.01에서 개발 기준을 통과했다. 그러나 독립 calibration에서 on_cost보다 평균 목적함수가 높았고 세 비교의 보수적 상한도 모두 0보다 컸다. 최종 판정은 KEEP_BASELINE_CAL_GATE_FAIL이다. Confirmation은 실행하지 않았고 기존 정책을 대체하지 않는다.

이 결과는 개발 데이터에서만 보인 신호를 독립 검증에서 걸러낸 것이다. 이전 프로젝트의 실제 ACN 성과와 과거 실험 결과를 지우거나 변경하지 않았다. 여기서 roots는 고정된 실측 보정 simulator에서 생성한 합성 fleet/history 사례이며 새 실제 고객 데이터가 아니다.

## 1. 실제 적용한 변경

| Arm | 실제 방법 | 배치 시 행동 |
|---|---|---|
| d1_ridge | 기존 D1 target과 동일한 signed-benefit Ridge, checkpoint별 | no_query / frozen stage1 |
| weighted_sign | label=1[D1>0], sample weight=abs(D1), logistic C1 | no_query / frozen stage1 |
| pooled_weighted_sign | 공통 계수와 축소된 checkpoint별 계수 차이, 동일 value-weighted loss | no_query / frozen stage1 |
| three_cost_ridge | [0,Lstage1−L0,Lon_cost−L0]의 상대 비용을 학습 | no_query / frozen stage1 / on_cost |
| three_regret | softmax 기대 상대 비용 + L2, 마지막에는 hard argmax | 세 행동 |
| three_regret_adaptive | 같은 모델, 독립 pilot으로 main-future label 횟수를 8/16/24로 배분 | 세 행동 |

입력은 기존의 query 이전 관측 feature 20개다. Latent regime, 미래 결과, 구매 후 view를 gate 입력으로 사용하지 않는다. 세 checkpoint는 고정된 모델 정체성이며 독립 데이터 표본으로 세지 않는다. Pooled design의 실제 열 수는 1+20+3+60=84이고, 세 행동 softmax의 두 free logit head는 총 168개 계수다.

D1=L0−Lstage1=B·(L0−Lon_cost) 항등식을 유지한다. Acquisition cost cQ/8은 L에 이미 포함되므로 다시 빼지 않았다. 세 번째 행동을 추가하면 outer gate가 on_cost를 직접 고를 수 있지만, 관측된 결과의 hindsight 최솟값은 여전히 min(L0,Lon_cost)다. 따라서 세 번째 행동이 새로운 oracle 개선 여지를 만들어 냈다고 해석하지 않는다.

Weighted sign loss는 오류의 빈도뿐 아니라 선택을 틀렸을 때의 비용을 반영한다. 다만 제한된 선형 표현과 정규화, 유한 표본에서 실제 정책이 개선된다는 보장은 없다. 기대 상대 비용은 parameter와 무관한 oracle 상수를 제외하면 기대 regret와 같지만, 이 구현에 대해 새로운 consistency 정리를 입증한 것은 아니다.

## 2. 새 데이터와 학습

| 역할 | 독립 roots | 미래 시뮬레이션 |
|---|---:|---|
| Fit | 384 | pilot8 + main24 실제 생성, 일반 arm은 main16 사용 |
| Development | 256 | main32 |
| Calibration | 256 | main32 |
| Confirmation ID/OOD | 0 | calibration 실패로 미실행 |

History, factual outcome, pilot future, main future는 다른 random stream으로 생성했다. 같은 root의 모든 정책은 같은 exogenous future에 평가되어 action에 따라 RNG가 달라지는 문제를 피했다. 원래 512개 보정 행을 다른 실측 데이터로 재분류하지 않았다.

실제 새 fitting: regression estimator 24개, logistic classifier 23개, 기대 비용 optimizer 호출 12회. Frozen predictor 재학습은 0회다. 주 실험 실행 시간은 248.92초이며 CPU 공유 환경의 실행 기록이다.

Adaptive allocation은 training pilot에서 계산한 paired-benefit 분산만 사용한다. 저·중·고 분산 root에 각각 8/16/24 main futures를 배정한다. 각 군은 128 roots이고 사용한 main-future 총량은 각 arm 6,144개, pilot 포함 9,216개 root-level future scenarios다. 각 scenario에는 8 contexts가 있다. 실제로는 재현 가능한 비교를 위해 모든 root에 main24를 생성했으므로 총 실제 pilot+main 생성량은 12,288 scenarios다. 사용 label 예산은 같지만 실제 생성 시간 절약을 입증하지는 않았다.

## 3. 모든 개발 조건의 결과

목적함수는 기존 simulator의 평균 기본 손실 + p×추가 손실 + cQ/8이다. 낮을수록 좋다. p와 c는 실험 가중치이며 실제 달러 수익 또는 운영 지연이 아니다. 각 값은 256 roots와 그 안의 3 fixed checkpoints를 평균했다.

| Condition | no_query | stage1 | on_cost | D1 ridge | weighted sign | pooled sign | 3-action ridge | 3-action expected cost | adaptive futures |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p0_c0.0 | 8.233672091 | 8.228137336 | 8.227813312 | 8.228792524 | 8.229053464 | 8.228579014 | 8.228092786 | 8.227843301 | 8.227813312 |
| p0_c0.01 | 8.233672091 | 8.229718532 | 8.229815266 | 8.230083139 | 8.230532854 | 8.229984283 | 8.229268072 | 8.229433332 | 8.229480991 |
| p0_c0.05 | 8.233672091 | 8.235020359 | 8.237823078 | 8.233705959 | 8.234114261 | 8.233736745 | 8.233782934 | 8.234247396 | 8.233959279 |
| p5_c0.0 | 16.830455222 | 16.828881526 | 16.828467957 | 16.829707115 | 16.829184180 | 16.829192297 | 16.828558629 | 16.828740941 | 16.829032122 |
| p5_c0.01 | 16.830455222 | 16.830177680 | 16.830372254 | 16.830059554 | 16.829991550 | 16.829639082 | 16.828869622 | 16.829354867 | 16.829582380 |
| p5_c0.05 | 16.830455222 | 16.831254595 | 16.837989442 | 16.830517693 | 16.830479894 | 16.830460329 | 16.830621320 | 16.830455222 | 16.830455222 |

기존의 no_query, stage1, on_cost 세 비교 모두에 대해 음의 평균 차이와 one-sided 95% bootstrap upper<0, 각 비교 2/3 checkpoint 개선, stop/nonstop 각각 최소 8개 기록, query-model row 절감이 개발 통과 기준이다. 36개 arm×condition 중 p5_c0.01의 three_cost_ridge만 통과했다. 이는 개발 선택 결과이며 전체 family에 대한 확인적 유의성 주장으로 사용하지 않는다.

## 4. 선택된 후보의 독립 calibration

| 단계와 비교 | Candidate − comparator | One-sided upper |
|---|---:|---:|
| development, no_query | -0.001585599 | -0.000598940 |
| development, teacher | -0.001308058 | -0.000401303 |
| development, on_cost | -0.001502632 | -0.000400988 |
| calibration, no_query | -0.001233174 | 0.000175369 |
| calibration, teacher | -0.000356817 | 0.001054019 |
| calibration, on_cost | 0.000252288 | 0.002254014 |

Calibration은 모델과 선택 조건을 고정한 후 새로 생성한 256 roots에서 수행했다. 상한의 alpha는 0.05/18이며 6조건×3비교의 기존 family를 보수적으로 유지했다. 20,000 paired-root bootstrap draws를 사용했다. Checkpoint를 root 안에서 평균하고 contexts/futures를 독립 N으로 세지 않았다. 이 bootstrap은 고정 모델 조건부 근사이며 학습 seed uncertainty를 포함하지 않는다.

Calibration에서 no_query와 stage1보다 평균 손실은 낮지만 on_cost보다 0.000252288 높았다. 평균상의 부분 개선만으로 채택하지 않았다. 실패 후 더 유리한 threshold, 다른 후보, 같은 calibration에 대한 refit, 추가 test 반복을 수행하지 않았다.

## 5. 비용 가중과 adaptive allocation의 해석

Weighted sign만으로는 D1 ridge를 일관되게 능가하지 못했다. Pooled sign은 일부 조건에서 독립 sign보다 나았지만 독립 검증을 통과한 정책은 아니다. 세 행동 expected-cost 모델은 p0/c0에서 거의 항상 on_cost, p5/c0.05에서 항상 no_query를 고르는 경향을 보였다. 이는 현재 feature에서 학습된 최적 행동이 상수에 가까워질 수 있다는 결과이며, 높은 분류 정확도나 complexity 자체가 정책 가치를 뜻하지 않음을 보여 준다.

Adaptive allocation은 모든 조건을 개선하지 않았다. Uniform arm과 같은 평균 label budget으로 실제 학습·개발 비교를 수행했지만, 이번 pilot 분산 기준이 의사결정 경계의 가치와 맞아 떨어졌다는 근거는 부족하다. 이 arm도 대체 정책으로 채택하지 않는다.

## 6. 실행 성능과 정확한 정책 보존

### 불필요한 checkpoint 계산 제거

초기 runtime은 checkpoint 하나의 결정을 위해 세 head를 모두 계산한 뒤 하나를 사용했다. 별도 adapter에서는 요청된 checkpoint head만 계산한다. Pooled transform도 하나의 행만 만든다. 주 실험의 데이터, 학습 모델, threshold와 loss 결과는 바꾸지 않았다.

모든 개발 arm×condition×checkpoint×root의 27,648개 선택이 원래 vectorized 결과와 정확히 같았다. End-to-end timing에서는 4개의 사전 지정 개발 roots, 3 checkpoints, 6 conditions, 2회 교대 순서를 사용했다. 아래 값은 input/action inference, gate, 선택된 expert 실행을 포함한 공유 CPU 기술 통계다.

| Method | 최적화 adapter median, ms | Mean query-model rows |
|---|---:|---:|
| no_query | 4.458 | 0.000000 |
| teacher | 18.108 | 24.750000 |
| on_cost | 21.549 | 29.416667 |
| d1_ridge | 11.371 | 16.166667 |
| weighted_sign | 15.454 | 16.805556 |
| pooled_weighted_sign | 15.718 | 17.277778 |
| three_cost_ridge | 18.080 | 19.055556 |
| three_regret | 16.308 | 17.166667 |
| three_regret_adaptive | 16.227 | 16.527778 |

원래 실행과 adapter 실행 사이에 공유 CPU 부하가 달랐으므로 두 시점의 latency 차이를 순수한 최적화 효과로 단정하지 않는다. 불필요한 head 계산 제거와 정확한 선택 보존은 검증했다. query-model rows, head 출력 수, 실제 acquisition 수 Q, wall-clock time은 별도의 지표로 유지했다.

### Reachable-leaf bound를 통한 teacher 조기 종료

Pilot HGB의 관측 feature 일부로 도달 가능한 leaf 범위를 구하고, 13개 tree씩 계산하며 stage1 값의 보수적 상한을 갱신했다. 음의 상한을 보장할 때만 stop하고 나머지는 원래 teacher를 실행했다. 새로운 learned policy나 임의의 training-range bound를 안전성 증명으로 사용하지 않았다.

실제 비교 144개에서 정책 불일치는 0이었다. 그러나 계산을 생략한 early-stop은 0개이고 평균 tree-row 절감도 0.0였다. Median runtime은 teacher 18.158ms, bound 방식 55.946ms였다. 검사 overhead 때문에 느려져 이 방법은 채택하지 않았다.

## 7. 수정 이력과 정확성

| 최초 표현 또는 구현 | 확인된 사실 및 처리 |
|---|---|
| protocol: two83D free logit heads | 실제 design은 84열, free logits 총168계수. 최초 protocol을 보존하고 숫자를 정정했다. 학습 값은 원래부터84열이었다. |
| one_choice가 모든 checkpoint head를 계산 | 지정한 head 하나만 계산하는 adapter를 추가하고27,648개 결정 동등성을 확인했다. |
| teacher의 auxiliary new_regression_rows를 항상+2 | pilot<=0으로 stage1 evaluation을 short-circuit한 경우 실제 호출보다 크게 셀 수 있다. acquisition cost와 query-model rows, 저장 loss, 실제 timing에는 영향이 없다. 별도 inference adapter에서는 실제 호출만 센다. |

초기 run.py, run_initial.py, protocol_frozen.json과 모든 최초 결과를 유지했다. 후속 실행용 API는 inference.py이며, 그 정확성 결과는 독립 audit.py와 CROSS_REVIEW 자료에 기록한다. 정밀 자원 수는 수정 API의 정의를 사용한다.

## 8. 채택과 보류

계산 중복 제거와 관측 정보만 사용하는 정확한 inference implementation은 재사용 가능하다. 새 adaptive policy의 일반적 성능 우위, OOD 검증, production 성능, 실측 고객 효과와 알고리즘 참신성은 NOT VERIFIED다. Calibration gate가 실패했으므로 독립 confirmation과 기존 15개 legacy 전체 비교를 실행했다고 주장하지 않는다.

## 9. 근거와 재현

- run.py, results/protocol_frozen.json: 최초 학습·데이터·판정 코드와 사전 계약.
- results/*_bank.npz, *_plans.npz, *_evaluation_arrays.npz: root 관측, 실제 미래 배열, 실행계획과 정책 결과.
- results/fitted_heads.joblib, fit_audit.json, allocation_audit.json: 모델, 실제 optimizer 상태와 label-budget 기록.
- compute_only.py 및 results/compute_only_results.json: 조기 종료의 실패를 포함한 실제 성능 측정.
- inference.py, runtime_optimized.py, audit.py: 최종 inference API, 동등성·배치 검증.
- [Mastering Multiple-Expert Routing](https://proceedings.mlr.press/v267/mao25c.html): expert 선택에서 비용과 정확도를 함께 다루는 선행 연구. 이 구현이 해당 정리를 상속한다는 주장은 하지 않는다.
- [Decision-Focused Learning: Through the Lens of Learning to Rank](https://proceedings.mlr.press/v162/mandi22a.html): 결정 품질에 맞는 학습 목표의 관련 연구. 본 실험의 성공 또는 독창성 증거로 대체하지 않는다.
