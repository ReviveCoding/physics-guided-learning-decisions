# PrePlan v0.8 초기 실험 결과

## 1. 결론

새 weight를 다음 단계로 올릴 근거는 확인되지 않았다. Direct, combined, calibration arm 모두 사전 지정 advance gate에 실패했다. 다만 calibration 중요도 target의 순위 자체는 독립 nuisance 구성에서 비교적 안정적이었고, D=0인 calibration 좌표도 다른 probe root의 hard action을 바꿀 수 있다는 구조적 차이를 직접 관측했다. Target 안정성과 그 target을 관측 feature로 학습하는 능력은 별개다.

원본 baseline을 유지한다. 이번 guard의 사전 test 선택은 legacy hgb_geometric이었으며 test 결과를 본 뒤 재선택하지 않았다. 아래 모든 수치는 synthetic source, final training sample 1개에 조건부인 초기 결과다.

## 2. 실제 표본과 실행

독립 새 roots는 8,960개다. Main train 1,024, training-only stability 자료 3,328, external calibration 512, guard 2,048, test 2,048로 구성된다. 공통 probe는 256개이며 네 nuisance 반복에서 공유했다. 과거 seeds 29,890개와의 겹침은 없었다. 성공 실행은 CPU numerical thread 1개에서 약 58.54초였다. 모델 fit 호출 33개이며 최종 head는 9개다. QA replay에는 추가 학습이나 source draw가 없었다.

첫 NaN 직렬화 시도는 보존했다. 상수 상관을 null로 표시하는 교정 후 같은 자료를 정확히 재현했으므로 이를 독립 replication으로 세지 않는다. 중복 생성 포함 root 생성 횟수는 13,312개, 중단 및 성공 실행의 fit 호출 합계는 66개다.

## 3. Held-out test 전체 성능

| Policy | 평균 progress m | Unsafe / 2,048 | Joint margin coverage |
|---|---:|---:|---:|
| covariance_remainder | 21.755859 | 2 | 89.648% |
| hgb_geometric | 21.697266 | 2 | 89.404% |
| local_unweighted | 21.735352 | 3 | 90.039% |
| full_unweighted | 21.735352 | 2 | 90.430% |
| full_proximity | 21.738281 | 3 | 90.283% |
| full_direct | 21.720703 | 2 | 90.918% |
| full_calibration | 21.706055 | 2 | 90.771% |
| full_combined | 21.720703 | 3 | 90.430% |
| full_permuted | 21.708984 | 1 | 91.260% |
| full_direct_action_only | 21.726562 | 3 | 90.137% |
| full_direct_within_action | 21.714844 | 3 | 90.820% |
| global_scale_control | 21.735352 | 2 | 90.430% |

Global-scale negative control은 full_unweighted와 action 및 lower bounds가 동일하다. Test에서 빠른 action이 안전하지만 그 다음 느린 action이 unsafe인 root가 37개였다. 느리게 가면 반드시 안전하다는 가정으로 문제를 단순화하지 않았다.

기존 covariance baseline의 평균 progress는 21.755859m로 신규 direct 21.720703m보다 높았다. 이 수치는 기술적 비교이며 test를 통한 추가 policy 선택 기준으로 사용하지 않았다. Truth를 아는 진단용 oracle의 평균 progress는 22.300781m, covariance 대비 gap은 0.544922m이며 더 빠른 안전 행동을 놓친 root는 97개였다. Oracle은 학습·배포 가능한 model이 아니다.

## 4. 사전 지정 8개 paired 비교

차이는 왼쪽 policy minus 오른쪽 policy다. Interval은 20,000 paired root bootstrap, family 8을 반영한다.

| 비교 | 평균 차이 m | Family-adjusted interval m | 변경 roots | New unsafe / avoided unsafe |
|---|---:|---|---:|---|
| full_direct_minus_full_unweighted | -0.014648 | [-0.052734, +0.017578] | 5 | 0 / 0 |
| full_direct_minus_full_proximity | -0.017578 | [-0.064453, +0.023438] | 7 | 0 / 1 |
| full_direct_minus_full_direct_action_only | -0.005859 | [-0.035156, +0.023438] | 3 | 0 / 1 |
| full_direct_minus_full_direct_within_action | +0.005859 | [-0.038086, +0.052734] | 7 | 0 / 1 |
| full_direct_minus_local_unweighted | -0.014648 | [-0.070312, +0.038086] | 14 | 0 / 1 |
| full_combined_minus_full_permuted | +0.011719 | [-0.035156, +0.064453] | 9 | 2 / 0 |
| full_combined_minus_full_direct | +0.000000 | [-0.041016, +0.041016] | 6 | 1 / 0 |
| full_calibration_minus_full_unweighted | -0.029297 | [-0.073242, +0.002930] | 7 | 0 / 0 |

Direct와 full_unweighted의 차이는 -0.014648m이다. 2,048개 중 2,043개 root의 progress가 같고, 3개는 -12m, 1개는 -6m, 1개는 +12m였다. 상태별 direct 배분은 action-only 평균 대비 -0.005859m였고 같은 행동 안에서 weight를 섞은 control 대비 +0.005859m였다. 두 결과 모두 0.05m practical threshold와 양의 interval lower bound를 충족하지 않는다. 작은 점추정만으로 state-specific 배분의 유효성을 주장할 수 없다.

Combined는 direct와 평균 progress가 같으면서 new unsafe 1개가 생겼고, global permutation 대비 new unsafe가 2개 생겼다. Calibration arm은 nominal 95% interval에서 감소 방향이었지만 family-adjusted interval은 0을 포함한다. 이 점을 유의한 개선이나 확정적 열등성으로 바꾸어 해석하지 않는다.

## 5. 행동 배분과 intensity 보존

Direct action mean weights는 [1.345053, 0.952046, 0.859965, 0.842936]이었다. Action-only와 within-action permutation도 이 네 평균을 정확히 보존했다. Within-action은 action별 weight multiset과 전체 분산 0.083333을 보존한다. Action-only 분산은 0.041509로 줄어들며 이러한 intensity 차이를 숨기지 않았다. 각 fold의 직접 비교와 전체 mass 4,096을 replay로 확인했다.

현재 결과는 direct의 미세한 상태별 weight 순위가 행동별 평균 배분 또는 같은 행동 내 무작위 배분을 넘어 실용적 utility를 만든다는 증거를 제공하지 않는다. 한 training realization의 조건부 결과이므로 모든 학습 표본에서 효과가 없다는 보편 명제도 아니다.

## 6. Importance target과 g

| 독립 nuisance replicate | q | g MSE | Action mean MSE | Context mean MSE | g 평균 action-conditional rho |
|---|---:|---:|---:|---:|---:|
| 0 | 0.584272 | 0.00528981 | 0.00527012 | 0.00527256 | +0.096572 |
| 1 | 0.629954 | 0.00084762 | 0.00083707 | 0.00084696 | -0.023521 |
| 2 | 0.915847 | 0.00034756 | 0.00033050 | 0.00033141 | -0.080269 |
| 3 | 0.416667 | 0.00179191 | 0.00201119 | 0.00202279 | +0.409302 |

동일 probe에 계산한 target 사이 global Spearman 6개는 0.663905부터 0.800197, 중앙값 0.749489였다. Action별 target correlation도 0.516733부터 0.863394였다. 따라서 이번 설정에서 target 순위 안정성 gate는 통과했다. q가 0.416667부터 0.915847로 달라져도 전체 target의 순위는 유지되는 측면이 있었다.

그러나 g의 action-conditional 평균 correlation은 두 반복에서만 양수였다. 평균 MSE는 g 0.00206922, action mean 0.00211222, context mean 0.00211843으로 g가 낮았지만, 개별 MSE 개선은 네 반복 중 한 번에 집중됐다. MSE 하나만 보고 학습 가능성이 반복 확인됐다고 결론 내리면 안 된다. 세 gate 중 target rank와 평균 MSE는 PASS, 3/4 positive action-conditional rank는 FAIL이다.

Main train의 별도 OOF 진단에서도 g MSE 0.00142649, action mean 0.00138495였고 개선 fold는 0/4였다. 이 gate 역시 FAIL이다. 종합 판단은 target이 무조건 불안정하다는 것이 아니라, 현재 관측 feature와 고정 g에서 반복되는 action-conditional 중요도 학습 신호가 부족하다는 것이다. Architecture 확대를 실행하지 않았다. Action mean의 action 내부 상관은 상수이므로 NOT DEFINED로 기록했다.

## 7. Exact q 및 hard action의 유한 반응

| Replicate | Perturbations | q 변경 | Probe progress 변경 | D=0 좌표의 q 변경 | D=0 좌표의 progress 변경 | 최대 probe 평균 progress 변화 m |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 4096 | 901 | 0 | 847 | 0 | 0.000000 |
| 1 | 4096 | 969 | 0 | 852 | 0 | 0.000000 |
| 2 | 4096 | 885 | 867 | 784 | 780 | 0.046875 |
| 3 | 4096 | 923 | 906 | 823 | 823 | 0.046875 |

16,384회 중 3,678회 q가 바뀌었고, 그중 D=0인 calibration 좌표에서 q를 바꾼 경우가 3,306회였다. Probe 평균 progress가 달라진 1,773회 중 1,603회는 D=0 좌표 perturbation이었다. 이 1,773회는 독립 실험 표본 수가 아니라 같은 training-only 구성에서 여러 좌표를 변화시킨 횟수다.

첫 두 반복은 q가 바뀌어도 probe hard action의 progress가 바뀌지 않았다. 나머지 두 반복에서 최대 평균 변화는 0.046875m로, probe 256개 중 한 root의 12m 변화와 같은 크기다. C와 최대 절대 finite progress의 correlation은 첫 두 반복에서 반응이 상수이므로 정의되지 않았고, 나머지 두 반복에서 0.303367과 0.517913이었다. Direct proxy와 q-fixed direct response의 correlation은 0.175623부터 0.219618이었다.

따라서 local permission-flip D와 calibration을 거쳐 전체 q가 변하는 경로는 서로 다르다. Q 변화가 곧바로 utility 변화로 이어지지도 않는다. 이 결과는 finite-coordinate diagnostic의 유용성을 보여주지만 training weight influence나 새로운 학습 알고리즘의 성공을 보여주지는 않는다. 추가 response-weight arm을 이 결과에 맞춰 만든 뒤 같은 test에서 재평가하지 않았다.

## 8. Coverage, absolute risk, relative risk의 구분

11개 고정 policy 모두 1% absolute-risk guard를 통과했다. Direct의 guard unsafe는 0/2,048이고 family 11 one-sided upper bound는 0.263014%였다. Guard가 선택한 hgb_geometric은 unsafe 3/2,048, upper bound 0.541106%로 1%보다 낮았다. 0건 관측은 위험 0% 보장이 아니며, 독립 test에서 direct는 unsafe 2/2,048이었다.

Direct와 full_unweighted의 test new harm과 avoided harm은 모두 0건이지만 relative risk difference의 보수적 upper bound는 +0.281260pp다. 따라서 population relative risk nonincrease는 NOT VERIFIED다. 90% joint conformal coverage 목표, 1% absolute risk guard, 상대 noninferiority는 다른 주장이다. 한 test realization에서 joint empirical coverage가 90%를 약간 밑돌거나 웃도는 것만으로 분포적 보장을 자동 기각하거나 강화하지 않는다.

## 9. 최종 gate 및 QA

| 항목 | 결과 | 해석 |
|---|---|---|
| Full direct advancement | FAIL | 다섯 utility comparator gate 실패 |
| Full combined advancement | FAIL | OOF, action-conditional rank, utility 및 일부 new-harm 조건 실패 |
| Full calibration advancement | FAIL | OOF, rank 및 utility gate 실패 |
| Exact replay 및 artifact integrity | PASS | 추가 fit 없이 모든 외부 예측, q, 결정을 재현 |
| 16,384 finite q 및 hard response 재계산 | PASS | 독립 vectorized replay와 exact equality |
| Training uncertainty | NOT VERIFIED | 최종 training sample은 1개 |
| Real-world effect, novelty | NOT VERIFIED | synthetic bounded experiment |

QA의 PASS는 계산 및 증거 보존 상태이며 연구 성공 점수가 아니다. 원본 source hashes, 과거 manifest hashes, four-way exclusion, H Y-poisoning, model capacity, action-control multiset, seed isolation, candidate 동결 순서, quantile, family 11 risk guard, family 8 bootstrap을 확인했다. 자세한 항목은 `QA.json`과 `verification.log`에 있다.

## 10. 이후 개선을 위한 제한된 해석

현재 baseline을 보존하고 feature 및 target의 action-conditional 식별 가능성을 우선 검토할 근거가 생겼다. 큰 g나 복잡한 representation으로 확장할 승인 근거는 확보되지 않았다. 후속 연구를 한다면 q sensitivity와 hard-action threshold를 함께 반영하는 training-only finite-response target을 독립 자료로 확인해야 하며, 그때도 본 test를 tuning에 재사용하지 않아야 한다. 이 방향은 향후 연구 제안이며 이번 결과에는 새 성과로 포함하지 않았다.

## 11. 근거 파일

- `results/results.json`: 전체 숫자와 사전 gate 결과.
- `results/stability_and_finite_results.json`: target, rank, finite response 진단.
- `results/models.joblib`: 완료된 fitted models.
- `results/training_arrays.npz`, `results/calibration_arrays.npz`, `results/guard_arrays.npz`, `results/test_arrays.npz`: 원시 계산 배열.
- `results/inputs`: 생성한 모든 root의 원시 tracks.
- `protocol.json`, 네 단계 freeze JSON: 결정 시점과 사전 선언.
- `CORRECTION_LEDGER.json`, `attempts/attempt_01_nan_rank`: 최초 실패 및 교정.
- `METHOD_KO.md`: 방법, 기존 구조 보존, 외부 선행 연구와 한계.
