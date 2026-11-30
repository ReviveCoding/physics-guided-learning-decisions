# World Mechanics v0.15: 성능 개선 실험과 결과

작성일: 2026-11-27

## 1. 실행 범위와 최종 판정

v0.14 분석에서 정한 다섯 개의 성능 개선 가설을 실제 코드로 구현하고 새 synthetic roots에서 평가했다.

1. Physical-Causal-Intervention / Representation: hidden intervention과 동일 정보·용량의 output routing을 관측 상태별로 비교
2. Physical-Causal-Intervention / Output: 평균 이익 모델과 7 A tail-margin quantile 모델을 분리한 gate
3. MAPSCALE-RepairSelect: raw-relative regret weighting과 conservative lower-bound routing
4. PrePlan-Boundary: boundary-opportunity-enriched training과 과도한 weight의 cap
5. TwinResolve-ValueRoute: base20 예측 위에 geometry-only residual을 얹은 단일 head와 abstention margin

새 후보 중 기존 기본 정책을 대체한 것은 없다. 각 프로젝트의 최종 판정은 다음과 같다.

| 프로젝트 | 가장 중요한 새 관측 | 채택을 막은 결과 | 최종 상태 |
|---|---|---|---|
| Representation | Development에서 hidden routing이 output routing보다 낮은 effect MAE | Calibration의 우위 불확실, fresh confirmation에서 hidden이 오히려 +0.00530 A 높음 | `NO_ADVANCE_KEEP_V14_REPRESENTATION` |
| Output | Candidate가 raw 대비 response와 MSE를 개선하면서 confirmation tail net change 0 | 강한 frozen controls보다 response MAE가 높고 tail-margin model MSE가 큼 | `NO_ADVANCE_KEEP_PREVIOUS_OUTPUT` |
| MAPSCALE | Confirmation에서 raw +0.7134 pp, v13 union +0.2942 pp; 두 하한 모두 양수 | v12 full19 대비 +0.0058 pp에 불과하고 lower99가 −0.1979 pp | `NO_ADVANCE_KEEP_V14_ROUTER` |
| PrePlan | Matched ordinary 대비 세 replica 모두 progress 양수, 평균 +0.03320 m/root | Replica 0에서 new unsafe 1건 | `NO_ADVANCE_KEEP_V14_PREPLAN` |
| TwinResolve | Calibration에서 geometry residual이 base20보다 point −0.00117 loss | Development 방향 반대, 세 상수 정책을 모두 이기지 못함 | `NO_ADVANCE_KEEP_V14_TWIN` |

이번 결과는 synthetic 또는 simulator 기반 고정-model 연구다. 실제 운영, 고객 가치, real-data transfer, 알고리즘 최초성은 검증하지 않았다.

---

## 2. 실행 과정과 데이터 역할

### 2.1 신규 과학적 roots

| 프로젝트·분기 | Training | Development | Calibration | Confirmation/Evaluation | 신규 과학적 roots |
|---|---:|---:|---:|---:|---:|
| Representation | 512 | 256 | 384 | 256 | 1,408 |
| Output | 1,280 | 320 | 640 | 1,280 | 3,520 |
| MAPSCALE | 20 | 10 | 15 | 25 | 70 |
| PrePlan, 3 replicas 합계 | 3,072 fit + 768 inner cal + 6,144 opportunity pool | selected decision은 pool의 부분집합 | 1,536 external cal | 3,072 evaluation | 14,592 |
| TwinResolve | 96 | 48 | 48 | 미진행 | 192 |

총 신규 과학적 root 장부는 19,782개다. 서로 다른 프로젝트와 역할을 하나의 통계적 N으로 합치지 않는다. Physical native에는 별도의 10-root runtime probe가 있으나 과학적 결과 N에 포함하지 않았다.

한 root의 여러 command, world, condition, action, checkpoint 또는 future repeat는 독립 root가 아니다.

### 2.2 신규 fitting

- Representation: hidden effect/null models 2개, output effect/null models 2개
- Output: benefit HGB 1개, q10 tail-margin HGB 1개
- MAPSCALE: mean HGB 1개, q10 HGB 1개
- PrePlan: 최종 과학적 head 6개, replica 0의 사전 reporting 오류로 동일 deterministic fit 2개가 한 번 추가 실행됨
- TwinResolve: 최종 base20, joint36, geometry-residual Ridge 3개. JSON serializer 수정 전 동일 deterministic fit 3개가 한 번 추가 실행됨

Frozen backbone, existing repair, Physical subspaces, PrePlan ensembles, Twin action/query/teacher models는 재학습하지 않았다.

---

# 3. Physical-Causal-Intervention / Representation

## 3.1 방법

Frozen v0.14의 세 행동을 사용했다.

- no-op
- standard intervention
- protected intervention

Hidden family와 output family에 동일한 root-command feature 구조와 동일한 HGB 용량을 제공했다. 각 family에서 별도의 모델이 다음을 예측했다.

- action별 physical effect error
- action별 root maximum null distortion

정책은 예측 null distortion이 development에서 선택한 한도 아래인 행동 중 effect error가 가장 낮은 행동을 선택했다. No-op 대비 예측 이익이 development margin보다 작으면 no-op으로 돌아갔다.

이 구조는 hidden family에만 조건부 정보를 제공하지 않는다. Output family에도 같은 feature와 학습 용량을 제공해 conditional routing 자체의 가치를 통제했다.

## 3.2 Development 선택

| Family | Null limit | Gain margin | Effect MAE | Identity mean | Root-max mean |
|---|---:|---:|---:|---:|---:|
| Hidden | 0.125 | 0.02 | 1.810436 A | 0.007622 A | 0.059291 A |
| Output | 0.125 | 0.05 | 1.845069 A | 0.008477 A | 0.052428 A |

Development point estimate에서는 hidden routing이 0.034633 A 낮았다.

## 3.3 Calibration

| Family | Effect MAE | Absolute CF MAE | Identity mean |
|---|---:|---:|---:|
| Hidden | 1.748643 A | 1.912026 A | 0.008297 A |
| Output | 1.756557 A | 1.928377 A | 0.010287 A |

Hidden minus output effect difference:

- Mean: −0.007914 A
- Paired-root bootstrap upper99: +0.044200 A
- Hidden identity cell-command upper99: 0.055932 A

Hidden의 point effect가 조금 낮았지만 output 대비 material improvement를 입증하지 못했다.

## 3.4 Fresh confirmation

Runtime 제한 때문에 원래 768-root confirmation 대신 새 namespace의 256-root 진단용 confirmation을 사용했다. 이 축소는 결과를 보기 전 실행 가능성 때문에 결정했으며, 통계적 강도를 낮춘다. 이 confirmation으로 정책을 다시 선택하지 않았다.

| Family | Effect MAE | Absolute CF MAE | Identity mean | Root-max mean |
|---|---:|---:|---:|---:|
| Hidden | 1.854796 A | 2.016572 A | 0.010669 A | 0.087372 A |
| Output | 1.849494 A | 2.015828 A | 0.010749 A | 0.086775 A |

Hidden minus output:

- Mean effect difference: +0.005301 A
- Upper99: +0.062534 A
- Identity upper99: 0.092415 A

Development의 hidden 우위가 fresh confirmation에서 유지되지 않았다.

## 3.5 Command별 결과

Hidden effect MAE:

| Command | Effect MAE |
|---:|---:|
| 8 A | 0.001117 A |
| 16 A | 0.759373 A |
| 24 A | 2.575512 A |
| 32 A | 4.083181 A |

Output effect MAE:

| Command | Effect MAE |
|---:|---:|
| 8 A | 0.001117 A |
| 16 A | 0.736665 A |
| 24 A | 2.828169 A |
| 32 A | 3.832026 A |

Hidden routing은 24 A에서 약 0.252657 A 유리했으나 16 A와 32 A에서는 output routing이 유리했다. v0.14에서 발견한 command heterogeneity가 다시 확인됐다. 그러나 현재 router는 전체 평균에서 이를 안정적으로 활용하지 못했다.

## 3.6 결론

조건부 routing만으로 hidden intervention의 추가 가치를 안정적으로 확보하지 못했다. 다음 연구에서는 effect/null을 별도 point model로 예측하는 방식보다 다음을 우선해야 한다.

- command별 paired hidden-output regret를 직접 예측
- action 선택의 uncertainty에 따른 abstention
- command 24 A의 이익을 보호하면서 16/32 A의 output advantage를 보존하는 matched policy

현재 결과로 hidden intervention을 output routing보다 우월한 기본값으로 승격하지 않는다.

---

# 4. Physical-Causal-Intervention / Output

## 4.1 방법

두 HGB를 분리했다.

1. Full correction의 raw 대비 평균 이익 예측
2. Correction 후 7 A tail threshold까지 남은 margin의 q10 예측

정책은 다음을 동시에 만족할 때 full correction을 선택했다.

- predicted benefit ≥ development threshold
- predicted q10 margin ≥ development threshold

그 외에는 raw로 abstain했다.

Training의 q10 margin 모델은 binary tail event보다 연속 margin을 이용해 near-tail roots에도 학습 신호를 제공한다.

## 4.2 Training 진단

| 항목 | 결과 |
|---|---:|
| Benefit model MSE | 0.022214 |
| Tail-margin q10 model MSE | 6.898697 A² |
| Harm histories | 3 |
| tail threshold ±1 A 안의 histories | 86 |

Tail-margin 모델의 MSE가 크고 실제 harm label은 매우 희소했다. 연속 margin으로 신호를 늘렸지만 안정적인 risk ranking을 확보했다고 보기 어렵다.

## 4.3 선택 정책

Development가 선택한 기준:

- Gain threshold: 0.01
- Predicted q10 margin threshold: −0.5 A

Correction 사용률은 각 단계에서 약 39%였다.

| Stage | Correction 사용률 |
|---|---:|
| Development | 39.06% |
| Calibration | 39.38% |
| Confirmation | 39.10% |

## 4.4 결과

### Development

| 정책 | Response MAE | Raw 대비 MSE | Tail delta | Harm / avoid |
|---|---:|---:|---:|---:|
| Raw | 1.896906 A | 0 | 0 | 0 / 0 |
| Candidate | 1.845781 A | −0.012304 A² | 0 | 0 / 0 |
| Frozen v11 history | 1.833940 A | −0.010855 A² | 0 | 0 / 0 |

Candidate는 raw를 개선했지만 v11 history보다 response가 높았다.

### Calibration

| 정책 | Response MAE | Raw 대비 MSE | Tail delta | Harm / avoid |
|---|---:|---:|---:|---:|
| Raw | 2.087648 A | 0 | 0 | 0 / 0 |
| Candidate | 2.050040 A | −0.012238 A² | −0.15625 pp | 0 / 1 |
| Frozen v12 | 2.028219 A | −0.006862 A² | 0 | 0 / 0 |

### Confirmation

| 정책 | Response MAE | Raw 대비 MSE | Tail delta | Harm / avoid |
|---|---:|---:|---:|---:|
| Raw | 2.117035 A | 0 | 0 | 0 / 0 |
| Candidate | 2.072263 A | −0.019319 A² | 0 | 1 / 1 |
| Raw-cap | 2.054559 A | −0.016071 A² | +0.078125 pp | 5 / 4 |
| Frozen v11 root | 2.058083 A | −0.014891 A² | −0.078125 pp | 1 / 2 |
| Frozen v11 history | 2.056456 A | −0.031200 A² | +0.078125 pp | 4 / 3 |
| Frozen v12 | 2.046450 A | −0.006593 A² | 0 | 1 / 1 |

Candidate는 raw-cap보다 tail 결과가 좋고 MSE 개선도 더 컸다. 하지만 response MAE는 모든 표의 frozen strong controls보다 높다. 평균 benefit과 tail margin을 분리한 방법은 위험 tradeoff를 일부 개선했지만 기존 최선 정책을 대체하지 못했다.

## 4.5 결론

다음 병목은 action menu가 아니라 tail-margin의 예측 가능성이다. 자연분포의 rare harm 사례가 적고 q10 margin model의 오류가 크다. 다음 실험은 더 큰 HGB보다 다음 진단이 우선이다.

- Calibration curve of predicted q10 margin
- Margin threshold 주변 roots의 별도 error analysis
- Stress-enriched training과 natural-distribution calibration 분리
- Frozen v11 root policy와 candidate의 disagreement roots 분석

---

# 5. MAPSCALE-RepairSelect

## 5.1 방법

v0.13 union의 63개 unique candidate에 대해 raw 대비 root-F1 gain을 학습했다.

- Mean HGB: expected gain
- q10 HGB: conservative gain estimate
- Training weight: |actual gain| + 0.001, root 안에서 합이 1이 되도록 정규화

Development에서 mean 또는 q10 score와 fallback margin을 고정했다. 선택 candidate의 predicted gain이 margin보다 작으면 raw로 돌아갔다.

이 방식은 OOD에서 candidate gain의 부호를 틀렸던 v0.14 문제를 직접 겨냥한다.

## 5.2 실제 실행 범위

Root 생성 시간이 예상보다 길어, 결과를 보기 전에 initial diagnostic 규모를 다음처럼 축소했다.

- Train 20
- Development 10
- Calibration 15
- Confirmation 25

Root당 candidate rows가 많아도 독립 N은 위 root 수다. 이 결과는 저전력 초기 판별 실험이다.

## 5.3 선택

Development 선택:

- Arm: mean
- Fallback margin: 0.02 F1
- Raw/repaired protection checks: PASS

## 5.4 Calibration

ID8 평균 candidate minus controls:

| Comparator | Mean | Lower99 |
|---|---:|---:|
| Raw | +0.6171 pp | −0.0537 pp |
| v13 union | −0.0149 pp | −0.2371 pp |
| v12 full19 | −0.1873 pp | −0.4678 pp |

Calibration에서는 strong controls 대비 우위가 없었다.

## 5.5 Fresh confirmation

| Comparator | Mean difference | Lower99 |
|---|---:|---:|
| Raw | +0.7134 pp | +0.2274 pp |
| v13 union | +0.2942 pp | +0.0120 pp |
| v12 full19 | +0.0058 pp | −0.1979 pp |

Fresh confirmation에서는 raw와 v13 union을 넘었다. 그러나 v12 full19와는 사실상 같은 평균이고 lower bound가 음수다.

Candidate는 pair decisions의 68.75%에서 raw를 선택했다. 주요 조건:

| Condition | Candidate F1 | Raw | v13 union | v12 full19 |
|---|---:|---:|---:|---:|
| Legacy clean | 0.975910 | 0.426304 | 0.997224 | 0.997224 |
| Normal clean high | 0.483721 | 0.426304 | 0.483721 | 0.484708 |
| Periodic ID clean low | 0.426304 | 0.426304 | 0.405190 | 0.426304 |
| Periodic ID noise low | 0.426304 | 0.426304 | 0.426304 | 0.426304 |
| Periodic OOD clean low | 0.426304 | 0.426304 | 0.213415 | 0.135534 |
| Periodic OOD clean high | 0.426304 | 0.426304 | 0.313595 | 0.181775 |

OOD에서 raw fallback을 성공적으로 사용했다. 반면 legacy clean에서는 strong repair controls보다 약 2.13 pp 낮았다. 즉 conservative fallback이 OOD 손실을 줄였지만 정상 조건의 repair 이익을 일부 놓쳤다.

## 5.6 결론

Regret weighting과 raw fallback은 v0.14의 catastrophic OOD sign error를 줄였다. 그러나 v12 full19 대비 추가 가치가 확인되지 않았다. 낮은 root 수 때문에 강한 결론을 내릴 수 없으며, 다음 확대는 다음 조건을 먼저 충족해야 한다.

- v12 full19를 explicit reference action으로 포함
- Legacy clean loss를 별도 regret term으로 반영
- Leave-one-corruption-family-out validation
- Candidate gain calibration을 condition별로 검사

---

# 6. PrePlan-Boundary

## 6.1 방법

v0.14의 natural training에서 positive opportunity roots는 약 2.5–3.7%뿐이었다. v0.15에서는 다음 역할을 분리했다.

- Natural fit roots: 1,024 per replica
- Natural inner calibration: 256
- Opportunity pool: 2,048
- Decision training: pool의 모든 opportunity roots + random negatives, 총 512
- External calibration: 512
- Evaluation: 1,024

Opportunity positive loss normalizer는 원래 약 17–20이었으나 10으로 cap했다. v0.14의 55–83배 수준보다 완화된 enrichment다.

Matched ordinary와 boundary는 동일한 frozen ensemble, feature scaler, SLSQP risk ceiling과 hard-iterate selection을 사용한다.

## 6.2 Opportunity 확보

| Replica | Pool opportunity roots | Decision subset에 포함 | Capped normalizer |
|---:|---:|---:|---:|
| 0 | 61 / 2,048 | 61 | 10 |
| 1 | 59 / 2,048 | 59 | 10 |
| 2 | 56 / 2,048 | 56 | 10 |

Opportunity density는 여전히 약 2.7–3.0%다. Enrichment는 이 사례를 모두 학습 subset에 포함했다.

## 6.3 결과

| Replica | Ordinary progress | Boundary progress | Difference | Changed actions | New unsafe | Headroom |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 21.351563 | 21.375000 | +0.023438 m | 11 | 1 | 0.064453 m |
| 1 | 21.791016 | 21.820313 | +0.029297 m | 12 | 0 | 0.082031 m |
| 2 | 21.568359 | 21.615234 | +0.046875 m | 15 | 0 | 0.123047 m |

세 replica 모두 matched ordinary보다 progress가 증가했다. 평균은 +0.033203 m/root다. v0.14처럼 replica별 부호가 뒤집히지 않았고 changed-support headroom도 모두 0.05 m 이상이다.

그러나 Replica 0에서 ordinary가 안전했던 root 1개가 candidate에서 unsafe가 됐다. 사전 zero-new-unsafe 기준을 위반하므로 승격하지 않는다.

Full baseline 대비 결과는 혼합됐다.

- Replica 0: +0.005859 m
- Replica 1: −0.023438 m
- Replica 2: +0.046875 m

따라서 matched ordinary loss 대비 improvement와 전체 baseline replacement는 별도 문제다.

## 6.4 결론

Boundary opportunity enrichment는 현재 v0.15에서 가장 긍정적으로 바뀐 실패 축이다. 희소 opportunity를 단순 55–83배 증폭하는 대신 실제 training subset에 포함하고 cap을 두자 세 replica 모두 progress 신호가 양수가 됐다.

남은 핵심은 new unsafe 1건이다. 다음 실험은 weight를 더 키우는 것이 아니라 해당 unsafe transition을 만드는 root의 다음 특성을 분석해야 한다.

- ordinary와 boundary lower margin
- own-q 이동
- 선택 action change
- cap saturation
- opportunity pool에서 유사 사례의 존재

해당 evaluation root를 보고 fallback을 tuning하면 독립 검증이 아니다. 다음 버전에서는 training-only negative boundary cases를 보강하고 새 roots로 평가해야 한다.

---

# 7. TwinResolve-ValueRoute

## 7.1 방법

기존 20-feature Ridge의 예측을 먼저 적합한 뒤, 추가 16개 geometry feature가 설명하는 residual cost만 별도 Ridge로 학습했다.

비교군:

- Base20 Ridge
- Joint36 Ridge
- Base20 + geometry residual

Training actual mean에서 가장 좋은 상수 정책은 no-query였다. Geometry residual은 predicted advantage가 training-selected margin보다 큰 경우에만 adaptive action을 사용하고, 그 외에는 no-query로 abstain했다. 선택된 margin은 0이었다.

## 7.2 Runtime-bounded initial study

원래 larger count의 exact planner 생성이 multiprocessing 환경에서 완료되지 않아 결과를 보기 전에 다음 규모로 축소했다.

- Fit 96 roots
- Development 48
- Calibration 48

Sequential exact replay로 모든 plans를 생성했다. 작은 N이므로 결과는 초기 판별 실험이다.

## 7.3 Development

| Arm | Mean net loss |
|---|---:|
| Base20 | 16.684488 |
| Joint36 | 16.685281 |
| Geometry residual | 16.684868 |

Geometry residual minus Base20:

- Mean: +0.000381, Base20가 point상 유리
- 95% interval: [−0.000799, +0.001653]

Geometry residual minus Joint36:

- Mean: −0.000413
- 95% upper: −0.0000087

Development에서는 geometry residual이 joint36보다 좋았지만 base20보다 나빴다.

세 상수 정책 대비로는 no-query보다 point −0.000397이었으나 teacher와 on-cost보다 높았다.

## 7.4 Calibration

| Arm | Mean net loss |
|---|---:|
| Base20 | 16.820652 |
| Joint36 | 16.819641 |
| Geometry residual | 16.819481 |

Geometry residual minus Base20:

- Mean: −0.001171
- Family-level upper: +0.001602

Geometry residual minus Joint36:

- Mean: −0.000160
- Family-level upper: +0.000969

Calibration에서는 point estimate가 두 학습 control보다 좋아졌지만 불확실성 범위가 0을 포함한다. 또한 no-query와 teacher보다 point loss가 높고, on-cost보다 낮았지만 upper가 양수다.

## 7.5 결론

Geometry residual의 방향은 development와 calibration에서 일관되지 않았고, 강한 상수 정책을 동시에 넘지 못했다. v0.14의 geometry feature 신호를 residualization만으로 확립하지 못했다.

현재 작은 N과 simulator label noise를 고려하면 다음 단계는 더 복잡한 head가 아니라:

- 동일 설계의 더 큰 root 수
- geometry residual의 contribution stability
- checkpoint별 signal
- no-query/on-cost gap이 작은 boundary roots의 label variance

를 먼저 확인하는 것이다.

---

# 8. 통합 분석

## 8.1 성능상 가장 유망한 결과

1. PrePlan opportunity enrichment: 세 replica 모두 matched ordinary 대비 양수
2. MAPSCALE conservative regret router: fresh confirmation에서 raw와 v13 union 대비 양의 lower bound
3. Output tail-margin gate: raw-cap보다 confirmation tail events를 줄이면서 MSE 개선 유지

그러나 세 결과 모두 전체 승격 조건을 통과하지 않았다.

## 8.2 복잡성 증가보다 데이터와 목표의 정합성이 중요했다

- Representation: 조건부 router를 추가했지만 hidden-output 차이가 유지되지 않음
- Output: 두 모델로 역할을 분리했지만 strong control을 넘지 못함
- MAPSCALE: regret weighting은 OOD를 개선했으나 strong full19와 동등
- PrePlan: opportunity 사례 자체를 포함하자 가장 일관된 개선 신호 발생
- Twin: residualization의 방향이 작은 split 사이에서 변함

가장 긍정적인 변화는 모델 용량 확대가 아니라 scarce decision cases를 training에 실제로 포함한 PrePlan에서 나타났다.

## 8.3 다음 우선순위

| 순위 | 다음 검증 | 이유 |
|---:|---|---|
| 1 | PrePlan new-unsafe root를 겨냥한 training-only negative boundary enrichment | progress 신호가 3/3 replica에서 이미 양수 |
| 2 | MAPSCALE larger-root regret router + full19 reference | OOD fallback은 성공, strong control과 거의 동률 |
| 3 | Output margin calibration과 disagreement analysis | tail tradeoff 개선 신호는 있으나 response 열세 |
| 4 | Representation direct hidden-output regret router | separate effect/null point models의 ranking 불안정 |
| 5 | Twin larger-root exact repeat | 현재 N=48로 signal 방향 불안정 |

---

# 9. 검증과 제한

Integrated QA는 47/47 checks PASS다.

검증 범위:

- 모든 v0.15 Python source syntax
- v0.14 delivery archives와 현재 v0.14 dependency bytes 비교
- Physical native confirmation metric 재계산
- Physical external confirmation metric 재계산
- MAPSCALE confirmation condition F1 재구성
- PrePlan evaluation progress와 paired new unsafe 재계산
- Twin development/calibration mean loss 재계산

검증 결과는 구현 무결성에 관한 것이다. 다음은 여전히 NOT VERIFIED다.

- real-world transfer
- production latency improvement
- full adaptive-program error control
- population risk guarantee
- algorithmic novelty
- foundation world model scale generalization

## 관련 문헌

- Mandi et al., Decision-Focused Learning: Through the Lens of Learning to Rank, ICML 2022. Candidate ranking과 decision quality를 연결하는 배경.
- Nguyen et al., Minimizing Collateral Damage in Activation Steering, 2026 preprint. Intervention effect와 비대상 변화 tradeoff의 배경.
- Wang et al., LEC: Linear Expectation Constraints for Selection-Conditioned Risk Control, ICML 2026. 선택 이후 risk control의 관련 배경.

이 문헌의 이론과 결과를 본 실험의 보장으로 자동 이전하지 않았다.
