# PrePlan v0.5 실행 결과

## 결론

조건부 상위 꼬리 보정과 학습 내부 교차적합 경계 가중치를 구현하고, 신규 6,208 synthetic root에서 학습·진단·검증을 분리해 실행했다. 새 LTT guard는 가중 정책을 선택했다. 하지만 무가중 분위수 및 강한 HGB 대조군에 대한 가중치의 독립적 진행 거리 우위가 확인되지 않아 최종 채택은 KEEP_BASELINE이다.

## 1. 최종 test 2,048 root

| 정책 | 평균 3초 진행 거리 m | Unsafe root | Joint margin coverage |
|---|---:|---:|---:|
| 기존 covariance | 21.767578 | 1 / 2,048 | 91.5039% |
| 기존 HGB geometric | 21.770508 | 4 / 2,048 | 90.8203% |
| 새 mean correction | 21.750000 | 2 / 2,048 | 91.3086% |
| 새 무가중 quantile | 21.796875 | 2 / 2,048 | 91.4063% |
| 새 경계 가중 quantile | 21.811523 | 1 / 2,048 | 91.7480% |

모든 정책의 uncertified fallback 횟수는 이 test에서 0이었다. 여기의 비율은 관측된 synthetic test 결과이며 실제 주행 성능이 아니다. 3초 이산 시점에서만 평가했다.

## 2. 무엇이 개선되었고 무엇이 아직 불분명한가

| 가중 quantile의 비교군 | 진행 거리 차이 m | Paired 95% CI m | 행동이 바뀐 root |
|---|---:|---|---:|
| 기존 covariance | +0.043945 | [0.011719, 0.082031] | 10 |
| 기존 HGB geometric | +0.041016 | [−0.020508, 0.102539] | 25 |
| 새 mean correction | +0.061523 | [0.020508, 0.108398] | 15 |
| 새 무가중 quantile | +0.014648 | [−0.023438, 0.055664] | 10 |

기존 covariance와 비교한 10개 변경은 4→8m/s 여덟 건, 2→4m/s 한 건, 8→4m/s 한 건이다. 두 정책의 unsafe indicator는 이 test에서 동일했다. 새로 발생하거나 피한 unsafe event는 이 비교에서 모두 0이었다.

그러나 기존 covariance/HGB와 새 head는 동일한 총 label budget 비교가 아니다. 새 head에는 1,024개의 추가 학습 root가 제공되었다. 가중치의 고유한 가치를 판단하는 핵심 비교는 같은 feature, 자료, head 용량을 사용하는 무가중 quantile이다. 이 비교의 CI는 0을 포함하므로 가중치 효과는 NOT VERIFIED다.

또한 경계 가중 방법은 pilot 모델 세 개를 추가 fit했다. 최종 head 크기는 같아도 총 계산비용은 일치하지 않는다.

## 3. 새 위험 guard

독립 guard 2,048 root에서 고정된 다섯 정책을 검정했다. 허용 위험은 1%, 전체 δ는 5%, Bonferroni 기준은 정책당 p≤0.01이다.

| 정책 | Guard unsafe | 동시 one-sided 위험 상한 | LTT |
|---|---:|---:|---|
| 기존 covariance | 1 | 0.323692% | PASS |
| 기존 HGB geometric | 3 | 0.489641% | PASS |
| 새 mean correction | 1 | 0.323692% | PASS |
| 새 무가중 quantile | 3 | 0.489641% | PASS |
| 새 경계 가중 quantile | 3 | 0.489641% | PASS |

가중 정책의 guard 평균 진행 거리는 21.618164m로 가장 높아 guard 선택 정책이 되었다. 이후 test를 생성했고, 재학습이나 q 변경은 하지 않았다. 정책 위험이 기준 이하라는 결론과 다른 정책보다 우수하다는 결론을 구분한다. 이번에는 전자를 만족했지만 후자는 충분히 입증하지 못했다.

## 4. Calibration과 목적함수

새 512 root의 calibration q는 covariance 1.667760, HGB 2.881900, mean correction 1.841124, 무가중 quantile 0.568430, 가중 quantile 0.583024였다. q의 크기는 center와 함께 바뀌므로 서로 다른 모델의 성능 점수로 비교하지 않는다.

선택에 사용하지 않은 development에서 평균 0.9 pinball loss는 기존 covariance 0.095213m, mean correction 0.105713m, 무가중 quantile 0.051149m, 가중 quantile 0.050652m였다. 학습 목적의 개선은 확인되지만 최종 정책의 추가 이익은 별도로 검증해야 한다.

전역 표준화 center 이동이 재calibration에서 상쇄되는 음성 대조 검사는 통과했다. 따라서 단순히 더 보수적으로 이동하거나 q가 작아진 것을 성능 향상으로 보고하지 않았다.

## 5. 조건부 미래 진단

원본 생성기를 exact replay한 64 root에서 root당 32개 미래를 생성했다. p, v, latent acceleration, 관측 history를 고정한 조건에서 8, 4, 2, 0m/s 행동의 평균 root 내부 margin 분산은 각각 0.170851, 0.135712, 0.088266, 0.035502m²였다.

전체 256 root-action 조합 중 8개에서 반복 미래에 따라 safe/unsafe가 달라졌다. 하지만 이번 작은 64-root 진단에서 실제 각 정책이 선택한 행동은 모든 반복 미래에서 safe였다. 이 표본으로 선택 정책의 미래 불확실성 영향이 없다고 결론 낼 수 없다.

이 진단은 P(Y|Z,H)에 관한 것이며 관측 H만 주어진 전체 조건부 예측 분포를 추정하지 않는다. guard나 test의 독립 표본 수를 늘리는 데 사용하지 않았다.

## 6. QA와 해석 한계

실행 코드 및 모델 hash 동결, root 분리, 관측 전용 feature, held-root label poisoning, exact generator replay, calibration order statistic, LTT, 저장된 모델의 최종 inference, 행동·진행·위험 수치 재생을 검사했다. 상세 결과는 QA.json에 있다.

기존 covariance와 가중 정책의 unsafe bootstrap CI가 [0,0]인 것은 표본 indicator가 같기 때문이다. 모집단 위험 동일성이나 무증가를 입증하지 않는다. QA.json은 별도의 보수적 exact 위험차 상한을 제공하며 population risk nonincrease를 NOT VERIFIED로 기록한다. 이 추가 해석 검토는 고정된 실험, q, 결과를 변경하지 않았다.

## 7. 보존한 초기 시도와 수정

| 시점 | 초기 상태 | 수정 | 실험에 미친 영향 |
|---|---|---|---|
| 데이터 생성 전 contract import | 미래 진단 코드의 닫는 대괄호 누락으로 SyntaxError | 괄호 한 개 교정 | 학습·guard·test 전이므로 결과 영향 없음 |
| 실험 종료 후 수치 replay | run.py 이름 충돌로 기존 버전의 모듈을 import | audit 안에서 bootstrap을 독립 재계산 | 실험 코드·모델·prediction·결과 변경 없음 |

각 초기 소스와 오류를 initial_attempt에 보존했다. 첫 실험 결과는 덮어쓰지 않았다.

## 8. 후속 채택 판단

KEEP_BASELINE. 가중치 고유 이익을 확립하려면 같은 총 학습자료에서 무가중 분위수와 새 독립 fit/cohort를 비교해야 한다. 이번 test를 재사용해 weight strength, width, beta를 최적화하지 않았다. 현재 파일은 발전된 연구 구현과 제한된 긍정·부정 근거이며, 기존 검증된 연구 성과를 대체하지 않는다.

근거 파일: results/results.json, results/test_arrays.npz, results/guard_arrays.npz, results/guard_selection_before_test.json, results/action_changes_vs_covariance.json, results/future_diagnostic.json, QA.json.
