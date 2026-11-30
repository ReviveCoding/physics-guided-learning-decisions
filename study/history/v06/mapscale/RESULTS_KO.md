# MAPSCALE v0.6 실제 결과와 판단

## 1. 결론

동일 데이터의 direct 대조군을 추가하자 residual 형식의 일반적인 우위를 지지하지 않는 결과가 나왔다. 개발군에서 선택된 original_direct, threshold 0.55를 그대로 fresh test에 평가했다. test 성능을 본 뒤 identity3 또는 다른 후보로 바꾸지 않았다.

기존 augmentation의 성능 개선도 확인되지 않았다. 정보보존 reflection은 현재 특징 추출기에서 이미 표현상 거의 동일했고, 실제 sampled features에서는 원본과 완전히 같았다. 따라서 typed3와 lossy3 학습 입력 및 결과가 일치했다. 이는 explicit learned equivariance regularizer를 구현한 결과가 아니다.

확장 region은 오류에 더 접근했지만 이번 고정된 proposal/action menu의 oracle headroom이 기준 미달이었다. utility learner, region dev/guard/test는 실행하지 않았다. Multiwarp는 새 100 training roots에서 ambiguity pair와 잘못된 shift가 모두 0이어서 중단했다. 큰 모델이나 복잡한 utility를 추가할 근거가 확인되지 않은 단계는 사전 gate대로 끝냈다.

## 2. Main 비교

모든 수치는 root macro F1이며 0부터 1 사이의 값이다. 한 model seed, 같은 새 test 200 roots의 기술적 관찰이다. 통계적 우월성 또는 모집단 차이의 확정으로 해석하지 않는다.

| 조건 | Direct, threshold 0.5 | Residual, threshold 0.5 | Direct, dev 선택 | Residual, dev 선택 |
|---|---:|---:|---:|---:|
| original | 0.996896696 | 0.996788605 | 0.997254512 (t=0.55) | 0.996827360 (t=0.4) |
| identity3 | 0.997118824 | 0.996815537 | 0.997273928 (t=0.6) | 0.996819485 (t=0.4) |
| legacy3 | 0.996630654 | 0.996404930 | 0.996630654 (t=0.5) | 0.996404930 (t=0.5) |
| typed3 | 0.997112381 | 0.996788500 | 0.997258445 (t=0.6) | 0.996840219 (t=0.45) |
| lossy3 | 0.997112381 | 0.996788500 | 0.997258445 (t=0.6) | 0.996840219 (t=0.45) |

선택 정책의 F1은 0.997254512다. 같은 새 test에서 동결 v0.5 residual의 0.996924231보다 0.000330281, 즉 0.033028 percentage points 높았다. 고정 current 0.5 기준 0.978770157보다 0.018484355 높았다. 이전 v0.5 test 수치와 비교한 것이 아니라 동일한 새 roots에서 두 동결/선택 정책을 직접 비교한 값이다.

Original direct는 고정 threshold 0.5에서도 original residual보다 0.000108091 높았다. 각각 dev에서 같은 menu로 threshold를 고른 결과의 차이는 0.000427152다. threshold 기회만으로 차이를 설명하지 못하지만, 하나의 학습 seed로 direct의 일반적인 우위를 증명하지는 않는다.

Identity3 direct는 새로운 정보 없이 원본을 복제했는데도 threshold 0.5에서 original direct보다 0.000222129 높았다. 이는 raw-row 조건, histogram 구성 등 구현상 차이를 augmentation의 정보 효과와 혼동하면 안 되는 구체적인 이유다. 그 영향 중 어느 하나를 개별적으로 식별한 실험은 아니다.

Legacy3 direct는 동일 row 수·weight mass의 identity3 direct보다 threshold 0.5에서 -0.000488170 낮았다. Typed3 direct는 identity3 direct와의 차이가 -0.000006443로 작았다. Legacy3와 typed3 사이의 차이를 순수한 consistency learning 효과라고 부를 수 없다. 두 구성은 roll13 포함 여부도 다르다.

## 3. 성능의 실제 tradeoff

| Regime | Original direct, t=0.55 | Original residual, t=0.4 | 동결 v0.5 residual, t=0.6 |
|---|---:|---:|---:|
| nominal | 0.999752788 | 0.999591735 | 0.999685598 |
| current_corrupt | 0.996866292 | 0.996843211 | 0.996919537 |
| past_corrupt | 0.999661441 | 0.999492544 | 0.999447222 |
| both_corrupt | 0.990469007 | 0.989480225 | 0.989272743 |
| visibility_change | 0.999523033 | 0.998729086 | 0.999296053 |

선택된 original direct의 current-fixed 대비 transition 합은 recovered FN 9434, lost TP 7, added FP 309, removed FP 9다. 원본 residual의 dev-tuned 결과는 recovered FN 9,428, lost TP 0, added FP 485, removed FP 0이었다. Direct의 장점은 모든 positive를 더 잘 복구했다는 의미가 아니라 FP와 TP의 전체 tradeoff가 root F1에 유리했다는 뜻이다.

동결 v0.5 residual보다 current_corrupt regime에서는 소폭 낮았다. 평균만 보고 모든 조건에서 개선됐다고 표현하지 않는다. Macro F1는 root별 prevalence와 분모에 의존하므로 전체 pixel error의 단순 합과 같은 metric이 아니다.

## 4. Weight, row 및 변환 증거

192개 독립 training roots에서 원본 단위 75,779개를 얻었다. 3-view 조건은 각각 227,337 rows다. 모든 fit의 weight mass는 75,779이며 복제 후 mean=1 재정규화를 하지 않았다. 이 숫자를 227,337개의 독립 표본이라고 부르지 않는다.

960 pairs의 별도 transformation 검증에서 반사 estimator 부호 오류, target 역좌표 오류, probability-only damage에 의한 geometry 관측값 변화 및 source mutation은 모두 0이었다. 전체 root reflection 특징의 최대 수치 차이는 4.656612873077393e-10이었고 sampled features 차이는 정확히 0이었다. 반사로 신규 정보를 공급하지 못하는 현재 표현에서는 typed3를 lossy3보다 좋은 새 방법으로 주장할 근거가 없다.

현재 정보보존/정보소실 구분은 올바른 supervision과 semantics를 검증했다. 정보소실 입력에 clean prediction 일치를 요구하는 잘못된 목적을 도입하지 않았다. 별도의 학습 가능한 equivariance penalty는 구현하지 않았으며 이를 위한 성능도 보고하지 않는다.

## 5. 확장 region gate

| Training-only 항목 | Fixed patch | Edge-aware |
|---|---:|---:|
| 독립 roots | 200 | 200 |
| 총 proposal support / root | 100 pixels | 100 pixels |
| 최대 active support | 50 pixels | 50 pixels |
| 실제 최고 edit 수 | 9 pixels | 11 pixels |
| root별 최대 edit 수의 평균 | 2.525 pixels | 3.020 pixels |
| 오류 support coverage | 324 / 1,680 = 19.286% | 377 / 1,680 = 22.440% |
| Full-root oracle mean gain | 0.000310882 | 0.000331933 |
| Positive-gain roots | 109 | 111 |
| Joint-vs-additive oracle mean gap | 0 | 0 |
| Gate | STOP | STOP |

평균 gain 기준 0.0005를 두 방법 모두 통과하지 못했다. 실제 오류에 접근하는 support를 늘려도 threshold action이 바꿀 수 있는 pixel은 적었다. 영역 크기만 확대하면 충분하다는 가설은 이 결과로 지지되지 않았다. 한편 이것은 전체 region 연구의 불가능성이나 아직 fit하지 않은 utility learner의 실패가 아니다. 해당 frozen seed/proposal/action menu의 추가 이익이 작다는 구체적인 중단 근거다.

Edge-aware의 oracle gain은 patch보다 0.000021051 높았으나 두 방식 모두 같은 기준 미달이었다. Joint oracle와 additive true-utility 선택의 실제 full-root 결과가 200 roots 모두 같았으므로 복잡한 joint learner를 추가할 근거도 관찰되지 않았다. 이것이 F1가 수학적으로 additive라는 의미는 아니다.

이전 v0.5 singleton region의 평균과 이번 값은 roots와 action 범위가 달라 단순한 paired 개선율로 비교하지 않는다. 이번 patch와 edge 비교만 같은 roots, seeds, area, menu와 action budget을 공유한다.

## 6. Multiwarp gate

새 100 roots, 500 pairs에서 관측 기준 ambiguity roots 0, wrong-shift pairs 0이었다. baseline error 767개 중 wrong-shift pair 위의 error도 0이었다. 관측 ambiguity에 한정한 낙관적 oracle F1 gain은 0이었다. 선택된 shift를 forced feature 함수로 재생한 score의 최대 오차도 0이었다.

현재 generator에서는 alignment ambiguity가 실제 병목이라는 증거가 없으므로 learned multiwarp를 만들지 않았다. 반복 texture, 더 큰 motion 또는 실제 occlusion 데이터에 대한 일반적인 불필요성을 주장하지 않는다. 추론 시 true geometry를 사용하지 않았다.

## 7. One-shot guard

- lost_TP_fraction: mean 0.000046661973, upper 0.001435193275, limit 0.01; PASS.
- added_FP_fraction: mean 0.000152045572, upper 0.001752044351, limit 0.002; PASS.

이는 main에서 미리 고정한 한 정책의 3,000개 고정 index/occlusion 조건과 balanced regimes에 대한 평균 기대위험 bound다. 새 test 200 roots 및 미래 임의 분포에 대한 certificate는 아니다. Root는 독립이나 동일분포라고 가정하지 않는다. Region branch는 gate에서 중단했으므로 별도 region guard는 존재하지 않는다.

## 8. 실제 교정과 QA

첫 region 실행의 tuple/NumPy JSON 직렬화 오류를 실제 log와 partial arrays와 함께 initial_region_attempt에 보존했다. 교정은 별도 wrapper에서 serialization만 변경했다. 초기 보고서는 존재하지 않았으므로 만들어 넣지 않았다. 정책·threshold·seed·gate는 바뀌지 않았다.

QA에서 main artifact 16개의 hash가 교정 전후 동일했다. 초기 region partial training arrays와 교정 실행의 배열도 모두 정확히 동일했다. 6,600개 main root-policy metric 행을 저장된 masks/labels에서 재계산한 최대 오차는 0이었다. 모델에서 재생한 165개 test masks도 동일했다. Region 400개 root-proposal 행의 full-root joint mask와 oracle gain을 재계산했고, support와 action budget, no-op 기준도 일치했다.

QA 결과는 PASS_WITH_DECLARED_SCOPE_LIMITS다. 이는 내부 구현·재현 검증이며 외부 독립 연구 재현이나 novelty 인증이 아니다. QA_initial.json을 보존하고, QA.json에 wrapper hash 및 별도 semantics 검증 결과를 연결했다.

## 9. 채택할 내용과 보류할 내용

채택할 개선은 same-data original direct 대조군, identity-duplicate control, 고정 총 weight mass, threshold-locked 비교, 실제 joint mask gate 및 transformation semantics 검증이다. 이 변경들은 과도한 residual/augmentation 주장을 줄이고 판단의 근거를 명확하게 했다.

개발군이 선택한 original_direct 0.55는 이번 한 번의 bounded synthetic 실행에서 평가한 후보로 보존한다. 원래 v0.5 모델·결과는 유지한다. Test에서 더 높았던 identity3 direct로 사후 교체하지 않는다. Augmentation, learned region utility, learned multiwarp 또는 방법론 참신성을 성공했다고 보고하지 않는다.
