# Physical-Causal v0.7 실행 결과

## 결론

Projected baseline 주변의 correction cap은 이번 fresh synthetic test에서 response MAE, pooled factual MAE와 MSE를 함께 개선했다. 개발 단계에서 선택한 joint δ=0.20 A가 calibration gate를 통과했고 독립 test에서도 사전에 정한 방향을 유지했다. 그러나 같은 δ의 단순 radial 후보 대비 joint의 response 우위는 입증되지 않았다. P99 absolute error도 HGB보다 약간 커져 tail 전체가 개선되었다고 말할 수 없다.

Native 결과는 no-go다. Objective와 초기화를 통제해도 IIT adapter의 독립 discovery가 factual adapter보다 좋지 않았고, 모든 learned alignment가 identity 기준을 실패했다. 16/24 A는 intervention-only holdout이다. 새 real-world 증거나 인과 구조 식별은 추가되지 않았다. HGB와 native factual adapter가 계속 활성 baseline이다.

근거 파일은 results/results.json, results/calibration_results.json, native/test_results.json과 해당 NPZ다. 아래 반올림 값의 원시 정밀도는 JSON에 있다.

## 1. 실제 실행과 보존

새 roots 7,200개, 기존 접근 가능한 roots 21,856개와 ID 교집합 0개다. Residual 12 fits, command별 HGB 8 fits, alignment 24 fits를 실행했다. Residual은 612개 파라미터와 모델당 1,600 update를 동일하게 사용했다. Native adapter/encoder/head는 기존 세 checkpoint 그대로다. 새 프로토콜 실행 시간은 73.577초이며 preflight 개발 시간이나 별도 QA 시간은 포함하지 않는다.

모델과 정책을 고정하고 hash를 기록한 뒤 두 test split을 생성했다. v0.6 참조 fingerprint는 불변이다. 과거 평가 결과를 새 독립 test로 재사용하지 않았다.

## 2. External 전체 비교

Response는 A/B equal-weight two-world 32−8 contrast MAE다. Factual은 다섯 group, 두 세계, 네 command 전체 평균이다. Guard upper는 원래 새 HGB 대비 20개 factual cell의 최대 approximate simultaneous upper이며 통과 기준은 0.1 A다. 모든 오차는 낮을수록 좋다.

| 후보 | Response MAE A | Factual MAE A | Factual MSE A² | Guard upper A | P99 abs error A |
|---|---:|---:|---:|---:|---:|
| HGB all-labels | 1.946519 | 0.787301 | 2.570946 | 0 | 6.525367 |
| HGB shape-only | 1.943196 | 0.784031 | 2.565227 | 0.015659 | 6.525367 |
| bounded vector | 1.815653 | 0.797749 | 2.680868 | 0.239926 | 7.125358 |
| bounded budget | 1.852531 | 0.803302 | 2.689732 | 0.222861 | 7.179175 |
| shape vector | 1.837880 | 0.769004 | 2.665224 | 0.122512 | 7.245615 |
| shape budget | 1.843193 | 0.767770 | 2.646485 | 0.113866 | 7.084407 |
| radial δ0.05 | 1.930351 | 0.780657 | 2.557116 | 0.021815 | 6.559488 |
| joint δ0.05 | 1.927767 | 0.779629 | 2.556327 | 0.035344 | 6.559488 |
| radial δ0.10 | 1.918496 | 0.777791 | 2.550920 | 0.028967 | 6.538416 |
| joint δ0.10 | 1.916101 | 0.776006 | 2.550036 | 0.046173 | 6.560537 |
| radial δ0.20 | 1.898049 | 0.773820 | 2.543640 | 0.043079 | 6.580851 |
| joint δ0.20 | 1.897991 | 0.771534 | 2.543656 | 0.060178 | 6.571379 |

Uncapped residual들의 response 개선만으로 후보를 채택하면 pooled MSE와 tail 악화를 놓친다. Shape vector와 shape budget은 평균 absolute error가 낮아졌어도 HGB 대비 MSE가 각각 0.094278과 0.075539 A² 높아졌다. 수정 cap이 더 작은 response 개선과 더 나은 factual 위험 사이의 새로운 선택지를 만든 결과다.

### 사전 선택된 joint δ0.20

| 항목 | Calibration | 독립 test |
|---|---|---|
| Response delta vs HGB A, 95% CI | −0.071609 [−0.090693, −0.052169] | −0.048527 [−0.064955, −0.032086] |
| MSE delta vs HGB A², 95% CI | −0.033048 [−0.047749, −0.017755] | −0.027290 [−0.039646, −0.014695] |
| 최대 factual guard upper A | 0.067673 | 0.060178 |
| 사전 research gate 방향 | PASS | 동일 방향 확인 |

Test response 상대 감소는 약 2.49%, factual MAE 감소는 약 2.00%, MSE 감소는 약 1.06%다. 이는 고정된 synthetic 분포와 고정된 세 seed ensemble에 조건부다. P95는 3.572301에서 3.508177 A로 낮아졌지만 P99는 6.525367에서 6.571379 A로 높아졌다. 평균 MSE 감소를 모든 tail quantile 개선으로 해석하지 않는다.

### Joint의 추가 가치

δ0.20에서 joint−radial response delta는 −0.000057 A이며 descriptive 95% CI는 [−0.005166, 0.005206]이다. Factual MAE delta는 −0.002286 A [−0.003287, −0.001293], MSE delta는 +0.000015 A² [−0.003335, 0.003446]이다. 따라서 joint가 q에 더 가까운 정확한 constrained projection이라는 수학적 성질은 확인됐지만 단순 radial 대비 유의미한 response 향상의 근거는 없다. 다음 confirmation에서는 저비용 radial을 반드시 유지해야 한다. Test를 보고 radial로 사후 정책을 바꾸지는 않았다.

## 3. Shape×dual 2×2에서 분리된 효과

15개 사전 고정 대조 family의 Bonferroni percentile CI를 사용한다. 대표 결과는 다음과 같다.

| 대조 | Metric | Delta | Family-adjusted CI |
|---|---|---:|---|
| shape vector − bounded vector | factual MAE A | −0.028745 | [−0.035147, −0.021876] |
| shape budget − bounded budget | factual MAE A | −0.035531 | [−0.043194, −0.027796] |
| shape budget − bounded budget | factual MSE A² | −0.043248 | [−0.073918, −0.012708] |
| bounded budget − bounded vector | response A | +0.036878 | [−0.001153, 0.074982] |
| shape budget − shape vector | response A | +0.005312 | [−0.018469, 0.029509] |
| shape×budget interaction | response A | −0.031566 | [−0.064824, −0.000476] |

Shape의 가장 일관된 이익은 factual MAE다. Dual을 추가한 독립적인 response 이익은 없다. Interaction 음수는 shape가 budget의 불리한 response 변화량을 줄였다는 차이의 차이다. 이것이 combined arm의 HGB 대비 Pareto 우위나 dual 자체의 성공을 뜻하지 않는다. Interaction CI 경계가 0에 가깝고 bootstrap extreme-tail 추정이므로 강한 일반적 결론은 피한다.

모든 epoch의 dual trajectory를 보존했다. 최대 multiplier는 bounded budget에서 1.270266, shape budget에서 0.823259였고 설정 cap 5.0에 닿은 적이 없다. Dual clip cap을 높여 해결하자는 진단은 이 실행에서 뒷받침되지 않는다. Training 최대 제약 위반은 마지막 epoch에 대략 −0.0060에서 +0.0012 A였지만 test guard는 여전히 실패했다. Empirical training budget과 새로운 root의 guard는 다른 보장이다.

## 4. Native objective×initialization

아래는 새 test donor roots의 16/24 A 결과다. 세 고정 checkpoint별 loss를 평균했고 response ensemble metric과 다르다. Absolute CF는 simulator source truth 대비 patched prediction 오차다.

| Frozen adapter | Discovery objective | 초기화 | Effect MAE A | Identity MAE A | Absolute CF MAE A |
|---|---|---|---:|---:|---:|
| factual | absolute | random | 0.673999 | 0.399912 | 0.646483 |
| factual | absolute | configured | 0.654860 | 0.382576 | 0.646337 |
| factual | effect | random | 0.648360 | 0.365799 | 0.663062 |
| factual | effect | configured | 0.670582 | 0.359343 | 0.700831 |
| iit_identity | absolute | random | 0.725489 | 0.430610 | 0.678738 |
| iit_identity | absolute | configured | 0.740646 | 0.451516 | 0.679518 |
| iit_identity | effect | random | 0.779153 | 0.447803 | 0.717974 |
| iit_identity | effect | configured | 0.809204 | 0.433643 | 0.732587 |

개발에서 양 adapter 모두 identity≤0.1 A의 eligible 후보가 없었다. 코드가 기록한 effect/random 선택은 descriptive best이며 채택 가능한 후보 선택이 아니다. Calibration native gate는 FAIL이다. Test에서 identity뿐 아니라 iit_identity의 factual guard upper도 0.390738 A로 실패했다.

같은 objective/init에서 iit_identity−factual effect delta 네 개는 +0.051490, +0.085786, +0.130793, +0.138622 A이며 각각 family-adjusted CI 하한이 양수다. 이 frozen checkpoint와 정해진 discovery procedure에서는 IIT의 우월성이 보이지 않는다.

IIT에서 absolute−effect 차이는 random 초기화 −0.053664 A [−0.082403, −0.025917], configured 초기화 −0.068558 A [−0.096886, −0.042176]이다. 따라서 effect objective로 바꾸기만 하면 목표 정렬이 해결된다는 가설은 지지되지 않았다. Factual에서는 두 objective/init 차이의 family-adjusted CI가 모두 0을 포함했다.

Configured slot 그대로의 effect MAE는 factual 2.397646, IIT 1.059608 A다. IIT가 훈련 slot에서는 개선됐다는 관측과, 독립 discovery에서 더 좋은 결과가 나오지 않는 관측은 동시에 성립한다. Configured 초기화 후 다시 학습해도 IIT 우위가 회복되지 않아 단순 random-start 실패만으로 설명하기 어렵다. 다만 제한된 100 update, rank-2, frozen adapter라는 범위 밖에서 존재하는 모든 alignment의 부재를 증명한 것은 아니다.

좋은 patch score만으로 인과 구조를 발견했다고 결론내리지 않는다. Absolute/effect, identity, ordinary factual, output-sensitive control을 함께 통과하지 못한 현재 상태는 학습된 모델 내부의 신뢰할 수 있는 인과 추상화라는 주장에 부족하다.

## 5. 계약, solver, 오류 보존

모든 저장된 cap 예측이 C와 projected baseline의 δ box를 numerical tolerance 안에서 만족했다. Test의 joint solver 11,520 points 중 4개는 active-set recovery가 필요했고 radial fallback은 0개였다. Calibration의 joint δ0.20에서 추가 1개가 active-set recovery를 사용했다. 단순 radial이 최적 projection과 동일하다고 숨기지 않았다.

전체 replay QA에서 cap 초과 최대는 1.42e−15 A, 기존 violation 함수의 정규화된 shape 위반 최대는 9.93e−11이었다. 이 함수는 raw 선형 부등식 residual을 8로 나눈다. 독립 교차 검토에서 raw residual 최대는 7.94e−10 A였다. 외부 20개 root의 모든 저장 prediction replay 오차 0, native test 전체 hidden/patch replay 오차 0이었다. Core metric 재계산 최대 차이는 1.11e−16이다. 이 검사는 구현과 수치 재현을 검증하며 scientific superiority를 인증하지 않는다.

별도 agent의 read-only 교차 검토는 joint 22,848개 출력의 feasibility, δ/4δ 계약과 radial 대비 거리를 확인했다. 독립 LP support 계산 768개에서 최적성 gap 최대는 1.42e−13이었다. 결과는 ../verification/cross_review_physical_by_decision.json에 있으며 판정은 PASS_WITH_SCOPE_LIMITS, blocker 0이다.

최초 preflight는 두 문제 때문에 실패했다. 선언된 radial fallback을 stress test가 무조건 오류로 처리했고, SLSQP가 실패 status를 반환한 값을 비교 정답으로 사용했다. 원래 코드·protocol·실패 log는 initial_attempt_01에 보존했다. Fresh data는 아직 생성되지 않았다. 수정은 active-set KKT enumeration을 reference와 recovery로 추가하고 SLSQP 실패 status를 보존하는 것이었다. δ, seed, 학습 budget, 선택 기준을 결과에 맞춰 조정하지 않았다.

추가 metadata 설명은 METADATA_ERRATA.json에 있다. bootstrap.reps의 5,000 표시는 새 함수의 횟수이며 상속 guard는 3,000이다. 원래 frozen protocol과 실행 결과를 사후 덮어쓰지 않았다.

## 6. 실제 gap와 후속 판단

| Gap / 방향 | 현재 상태 | 다음 판단 |
|---|---|---|
| missing shape×dual control | 실행 완료 | v0.7 evidence로 유지 |
| bounded correction의 평균 위험 관리 | 초기 synthetic evidence 확보 | 사전 고정 fresh replication 및 tail 기준 필요 |
| joint의 radial 대비 추가 가치 | response 이익 미입증 | radial을 필수 대조로 유지 |
| empirical dual cap 문제 | cap saturation 아님 | cap만 확대하는 변경 중단 |
| native objective mismatch 단일 원인 | 지지 안 됨 | adapter/representation와 identity 설계로 진단 초점 이동 |
| 독립 causal alignment | identity/factual gate 실패 | no-go 유지 |
| blind state 비식별성 | 새 subset에서 확인 | 실제 state transition을 넣은 probing prototype만 다음 단계로 허용 |
| set coverage / deployment | 미실행, NOT VERIFIED | 증명이나 성과 기재 금지 |
| 방법론 최초 신규성 | NOT VERIFIED | 기존 QP/IIT/DAS/system-ID와 차이를 추가 입증 |

코드와 initial result는 완료했다. 다음 학습이나 알고리즘 변경은 이 test 결과를 새 development evidence로 명시한 별도 사전 고정 실험이어야 한다. 이번 test를 재사용해 새 후보를 고른 뒤 독립 검증이라고 부르지 않는다.
