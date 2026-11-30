# PrePlan v0.6 초기 실행 결과

## 결론

구현과 재현 검수는 통과했다. 새로운 pivotal weighting과 action-constant relative scale의 고유한 utility 우위는 이번 실험에서 확인되지 않았다. 모든 새 제안의 사전 advance gate는 통과하지 못해 기준선을 유지한다. Conditional scale은 내부 증거 gate에서 중단했다.

새로운 독립 source root 5,632개를 사용했고 이전에 저장된 seed와의 중복은 0이었다. 실행 시간은 25.28초였다. 원입력부터 model output, calibration, hard decision, risk guard, paired root CI까지 읽기 전용 replay에서 오차 0으로 재현했다. 정확한 수치 근거는 results/results.json과 replay_stdout.log에 있다.

## 내부 scale 선택과 conditional STOP

640 roots에서 학습한 inner pilot을 192 roots에서 calibration하고 192 dev roots에서 아홉 후보를 비교했다. 선택된 action0_down의 multiplier는 8 m/s에 약 0.594604, 나머지 세 action에 각각 약 1.189207이었다.

Inner identity 대비 평균 progress는 0.0625m 증가했지만, 실제 action 변경은 192 roots 중 1개뿐이었다. 여덟 후보를 고려한 bootstrap 구간은 [0, 0.25]m였고 두 dev 절반의 개선은 각각 0.125m, 0m였다. 새로운 unsafe root는 없었으나 양의 하한, 최소 8개 변경, 두 절반의 양의 개선 조건을 충족하지 못했다.

따라서 conditional scale은 STOP_INNER_EVIDENCE_GATE다. Conditional 모델의 유효성이나 무효성을 시험한 결과가 아니며, 실행할 증거가 부족하다는 사전 gate의 결과다. Test 결과를 보고 conditional branch를 다시 열지 않았다.

## 최종 test 2,048 roots

| 정책 | 평균 progress m | Unsafe 수 | Joint margin coverage | 최종 q |
|---|---:|---:|---:|---:|
| Frozen covariance | 21.864258 | 2 | 91.2598% | 1.516558 |
| Frozen HGB geometric | 21.875977 | 2 | 90.2832% | 2.714462 |
| Local unweighted | 21.911133 | 3 | 91.3574% | 0.431020 |
| Full-root unweighted | 21.840820 | 1 | 92.2363% | 0.521692 |
| Full-root proximity | 21.881836 | 1 | 91.6504% | 0.456931 |
| Full-root pivotal | 21.864258 | 1 | 92.4805% | 0.491688 |
| Relative constant | 21.861328 | 1 | 92.7246% | 0.699610 |

모든 정책에서 uncertified fallback은 0이었다. Unsafe 1회는 0.048828%, 2회는 0.097656%, 3회는 0.146484%에 해당한다. Coverage는 모든 action의 lower가 실제 margin 이내인지 평가하고, unsafe는 선택된 action만 평가하므로 서로 다른 지표다.

기존 HGB/covariance는 과거에 별도 학습한 모델이며 새 head와 동일한 label budget이 아니다. 따라서 이들과의 단순 수치 차이를 새로운 weighting의 효과로 해석하지 않는다.

## 같은 자료와 용량의 paired 비교

아래 구간은 최대 여섯 비교를 고려한 Bonferroni percentile bootstrap 구간이다. 독립 단위는 root이고, 하나의 고정 fit에 조건부다. Training seed 간 불확실성이나 distribution shift를 포함하지 않는다.

| Candidate − comparator | 평균 progress 차이 m | 조정 bootstrap 구간 m | Action 변경 | 증가 / 감소 변경 |
|---|---:|---:|---:|---:|
| Full unweighted − local unweighted | −0.070313 | [−0.138684, −0.005859] | 18 | 3 / 15 |
| Proximity − full unweighted | +0.041016 | [−0.005859, +0.093750] | 12 | 10 / 2 |
| Pivotal − full unweighted | +0.023438 | [−0.011719, +0.070313] | 6 | 5 / 1 |
| Pivotal − proximity | −0.017578 | [−0.064453, +0.026367] | 10 | 3 / 7 |
| Relative constant − full unweighted | +0.020508 | [−0.011719, +0.058594] | 8 | 5 / 3 |

Proximity의 비조정 95% 구간은 [0.005859, 0.082031]m로 양수였지만, 사전에 정한 조정 구간은 0을 포함한다. 이를 통과 결과처럼 제시하지 않는다. Pivotal의 full 대비 변경은 6/2,048 roots, 약 0.293%에 불과하다.

Full-root head가 local head보다 평균 progress가 낮은 결과는 관측되었다. 동시에 local의 unsafe 두 건을 피했다. 따라서 단일 utility 지표만으로 모든 측면에서 열등하다고 결론 내리지 않는다. 입력 증가, 유한 head 용량, optimization과 calibration의 기여는 이번 비교만으로 분리되지 않는다.

## 가중치와 calibration의 관측된 관계

Proximity와 pivotal의 정규화 weight 합은 모두 4,096이다. Proximity raw mean은 1.081905, 정규화 범위는 약 [0.924295, 4.583265]였다. Pivotal raw mean은 1.036422, 정규화 범위는 약 [0.964858, 2.874628]였다. 전체 root-action 중 70.3613%에서 D_a가 0이었다.

따라서 평균 weight mass는 통제했지만 강조의 크기와 분산은 다르다. Pivotal versus proximity 비교에는 결정 관련성 필터와 약해진 weight 강도가 함께 포함된다. 이번 결과는 pivotality 자체의 효과를 확증하지 않는다.

Full unweighted 대비 proximity의 mean center는 0.003830m 낮아졌으나 q 감소로 mean calibration penalty가 0.016471m 작아져 mean lower는 0.012642m 높아졌다. Pivotal의 mean center는 0.007316m 낮아지고 penalty는 0.007631m 작아져 mean lower 변화는 +0.000315m에 그쳤다.

이 분해는 저장된 center, scale, q의 대수적 관측이다. 평균 lower 변화가 특정 action 변경의 원인이나 더 나은 conditional quantile 추정을 증명하는 것은 아니다. 실제 test pinball loss는 full unweighted 0.049474m, proximity 0.050233m, pivotal 0.049967m로 두 가중치 head 모두 unweighted보다 작지 않았다. Mean loss와 calibration의 root-max order statistic은 서로 다른 함수다.

## 상대 scale이 바꾼 것

Relative constant는 full unweighted의 center를 그대로 쓴다. q는 0.521692에서 0.699610으로 증가했지만, 8 m/s의 scale 축소 때문에 해당 action의 lower는 모든 test root에서 높아졌다. Action별 mean lower 변화는 속도 8, 4, 2, 0 m/s 순서로 +0.048606, −0.095577, −0.056349, −0.021059m였다.

이는 action별 bound 배분이 실제로 달라졌다는 증거다. q가 커졌다는 이유만으로 전체 정책이 더 보수적이라고 말할 수 없다. 다섯 root에서 progress가 증가하고 세 root에서 감소하여 순증가가 0.020508m였으나 조정 구간은 0을 포함한다. 새로운 unsafe나 avoided unsafe는 모두 0이다.

Global scale을 2배로 한 negative control에서는 q가 정확히 절반인 0.260846이 되었고 lower와 선택 action은 원래 full unweighted와 동일했다. 전역 scalar scale 자체로 utility가 개선된다는 주장은 성립하지 않는다.

## 독립 risk guard와 risk 차이의 한계

Guard에는 7개 실제 고정 정책을 평가했고, 사전 예약된 M=8과 0.05/8 threshold를 유지했다. 전부 risk tolerance 1% 검정을 통과했다. Covariance, local, full, proximity, pivotal, relative constant는 각 1/2,048 unsafe였고 동시 one-sided risk upper는 0.349884%였다. HGB는 2/2,048이며 upper는 0.438530%였다. Guard가 선택한 정책은 covariance_remainder다.

이 통과는 같은 synthetic root 분포에서의 절대 risk 검정이다. 새로운 방법의 utility 우위나 비교 정책 대비 risk 감소를 증명하지 않는다.

Full, proximity, pivotal, relative constant는 test의 unsafe indicator가 동일했다. 그러므로 경험적 unsafe 차이 bootstrap은 [0,0]이지만, 별도 exact harm/avoid 감사에서 risk 차이 upper는 +0.00267252, 즉 +0.267252 percentage points다. Population risk nonincrease는 NOT VERIFIED다. Full versus local도 unsafe 두 건을 피했지만 risk 차이 upper는 +0.262652 percentage points라 동일한 한계를 갖는다.

새 test에는 8 m/s가 실제로 안전하고 4 m/s는 unsafe인 root가 21개 있었다. 더 느린 속도를 고르면 항상 더 안전하다는 가정을 적용하지 않았다. 일부 예시는 results/results.json의 nonmonotone_risk_examples에 저장했다.

## 최종 gate와 QA

Full-root 구조, pivotal weighting, relative constant 모두 사전 advance gate를 통과하지 못했다. 결론은 NO_ADVANCE_KEEP_BASELINE이다. 조건부 scale의 다음 실험을 test 결과로 정당화하지 않는다.

| 항목 | 결과 |
|---|---|
| 새 protocol과 code의 draw 전 동결 | PASS |
| 기존 source/model code hash 보존 | PASS |
| Train/cal/guard/test와 이전 seed 분리 | PASS |
| 미래와 scene_type을 사용하지 않는 inference | PASS |
| Raw held-root weight의 own-outcome 제외 | PASS |
| Full-root 입력·capacity와 weight mass 통제 | PASS |
| 정확한 root-max calibration | PASS |
| 독립 고정-policy guard 및 예약 multiplicity | PASS |
| Global scale와 standardized shift cancellation | PASS |
| 원입력부터 최종 수치까지 읽기 전용 replay | PASS |
| Conditional scale 실행 | NOT RUN: 사전 gate 미충족 |
| 새 방법의 고유 utility 우위 | NOT VERIFIED |
| Population risk nonincrease | NOT VERIFIED |
| 학습 seed 안정성·실제 시스템 효과·참신성 | NOT VERIFIED |

실패한 초기 실행은 없고 correction ledger의 변경 건수는 0이다. 초기 frozen 실행과 결과를 수정하지 않았다. 가설이 지지되지 않은 부분을 보고서 문구만으로 개선 성과로 바꾸지 않았다.
