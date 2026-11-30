# PrePlan v0.7 실제 실행 결과

## 판정

개발과 독립 재현을 완료했다. 새 방법의 성능 채택 gate는 모두 실패했다. 선택한 blend는 eta 0으로 local baseline과 정확히 같으며, calibration-importance g는 held fold 네 개 모두에서 단순 action-mean predictor보다 나빴다. 기존 baseline을 유지하고 추가 architecture 확장은 중단한다.

이 판정은 학습 코드가 실패했다는 뜻이 아니다. 새 후보를 실제로 구현하고, 가중치 강도와 데이터 누출 문제를 통제하여 평가한 결과 성능 향상을 입증하지 못했다는 뜻이다. 결과가 좋지 않다는 이유로 seed나 데이터 draw를 바꾸지 않았다.

## 1. 실행과 데이터

- 새 root: 5,632개. Train 1,024, calibration 512, guard 2,048, test 2,048.
- 차단한 과거 seed: 24,258개. 새 role 간 seed 중복과 과거 seed overlap은 0.
- 최종 학습: 한 번. CPU 1 thread, GPU 없음. 주 실행 31.51초.
- models, raw trajectories, 모든 prediction/weight/decision 배열과 source manifest를 보존했다.
- 첫 draw 이전 code/protocol freeze, 외부 calibration 이전 모델 freeze, guard/test 이전 q freeze, test 이전 guard 선택을 확인했다.

근거: `results/data_manifest.json`, `results/protocol_before_any_draw.json`, `results/results.json`, `REPLAY.json`.

## 2. Local-preserving blend

| eta | 내부 dev 진행 거리 m | unsafe root | local 대비 새 unsafe | 선택 |
|---|---:|---:|---:|---|
| 0 | 21.843750 | 1/192 | 0 | 선택 |
| 0.25 | 21.781250 | 0/192 | 0 | 미선택 |
| 0.5 | 21.843750 | 1/192 | 0 | 동률에서 작은 eta 선택 |
| 1 | 21.718750 | 0/192 | 0 | 미선택 |

각 eta에 별도 exact inner calibration을 적용했다. 정해 둔 utility 우선 선택 규칙에 따라 eta 0을 골랐다. eta 0.25와 1의 dev unsafe가 더 적었다는 사실은 보존하며, dev unsafe 관측치만으로 population safety 우월성을 주장하지 않는다. local에 비해 더 위험한 root가 생기지 않는 조건과 진행 거리 기준을 이용한 사전 선택이었다.

최종 test에서도 selected_blend와 local의 center, q, lower와 모든 action이 정확히 같다. 이 endpoint identity는 새로운 성능 향상이 아니다. 일반적인 통계적 risk-difference upper가 적용된 결과표와 별도로, 두 policy가 동일하다는 대수적 사실은 확인했다.

근거: `results/inner_selection.json`, `results/inner_selection_arrays.npz`, `REPLAY.json`.

## 3. Calibration-importance signal

| Held fold | g MSE | action-mean baseline MSE | 개선 |
|---|---:|---:|---|
| 0 | 0.001006535 | 0.000837705 | 없음 |
| 1 | 0.000506982 | 0.000491736 | 없음 |
| 2 | 0.000986194 | 0.000973125 | 없음 |
| 3 | 0.000373297 | 0.000370735 | 없음 |
| 전체 | 0.000718252 | 0.000668325 | 없음 |

전체 개선량은 −0.000049927이고 개선 fold는 0/4다. 사전 gate는 전체 MSE 개선과 최소 3/4 fold 개선을 요구하므로 실패했다. 이는 현재 C target, feature, g capacity와 256-root T3 학습 범위의 결과다. calibration에 관한 정보가 원리적으로 X에 없다는 결론까지 뒷받침하지 않는다.

사전 선언한 calibration-only/combined head는 실제로 평가하여 단순 후보의 결과를 남겼다. 실패한 신호를 근거 없이 더 큰 network나 추가 hyperparameter search로 덮지 않았다. 이번 데이터에서 추가 architecture를 실행하지 않았다.

근거: `results/importance_signal.json`, `results/training_fold_audit.json`.

## 4. Weight 통제와 own-outcome 제외

다섯 weighted arm 모두 mass 4096, mean 1, variance 0.08333325386, range [0.50048828125, 1.49951171875], row concentration ESS 3780.923354다. 각 H 내부에서도 정확히 같은 multiset을 확인했다. 독립 training root 수는 여전히 1,024다.

H 전체의 truth를 +1000으로 바꾸고 pilot와 g를 재적합한 네 poisoning 검사에서 해당 H의 pilot, g prediction, raw scores와 rank-matched weights 최대 차이는 모두 0이었다. feature future/scene-type poisoning도 차이가 0이었다. 전체 cross-fold rank나 normalization은 사용하지 않았다.

이 결과는 tested computation path의 own-outcome 누출과 weight-strength confound를 통제했다는 증거다. g의 예측력이 좋거나 weighting이 효과적이라는 증거는 아니다.

근거: `results/training_contract_checks.json`, `results/training_arrays.npz`, `REPLAY.json`.

## 5. Final test와 independent guard

| Policy | Test 진행 거리 m | Test unsafe | Guard unsafe | Guard risk upper |
|---|---:|---:|---:|---:|
| covariance_remainder | 21.641602 | 0/2048 | 5/2048 | 0.6894% |
| hgb_geometric | 21.544922 | 2/2048 | 2/2048 | 0.4520% |
| local_unweighted | 21.606445 | 1/2048 | 4/2048 | 0.6137% |
| full_unweighted | 21.571289 | 1/2048 | 6/2048 | 0.7628% |
| full_proximity | 21.600586 | 1/2048 | 5/2048 | 0.6894% |
| full_direct | 21.612305 | 1/2048 | 5/2048 | 0.6894% |
| full_calibration | 21.597656 | 1/2048 | 5/2048 | 0.6894% |
| full_combined | 21.603516 | 1/2048 | 4/2048 | 0.6137% |
| full_permuted | 21.600586 | 1/2048 | 5/2048 | 0.6894% |
| selected_blend | 21.606445 | 1/2048 | 4/2048 | 0.6137% |

Guard risk upper는 family10, 총 delta5%의 one-sided Clopper–Pearson upper다. 모든 candidate가 동일 synthetic source에 대한 절대 1% risk gate를 통과했다. guard utility가 가장 높은 후보는 full_direct였다. 이는 다른 방법보다 효용이 크거나 위험이 작다는 판정이 아니다.

Legacy covariance/remainder는 이 test에서 가장 높은 진행 거리와 unsafe0을 보였다. 다른 학습 예산을 가진 고정 legacy reference와의 이 관측을 새 head의 우월성으로 바꾸지 않는다. 이 legacy 비교에 사후 superiority p-value를 만들지 않았다.

한 번의 test에서 unsafe0도 population risk0을 뜻하지 않는다. test에서 8m/s action은 안전하지만 4m/s action은 unsafe인 root가 34개였다. 느려질수록 실제 위험이 감소한다는 가정은 적용하지 않았다.

근거: `results/results.json`의 test_stats와 guard, `results/test_arrays.npz`.

## 6. 사전 선언한 paired 비교

아래 interval은 12개 primary 비교에 맞춘 paired root bootstrap interval이다. 4,000회 bootstrap이고 한 번 fit한 모델에 조건부인 근사 interval이다.

| 비교 | 평균 진행 거리 차이 m | Family-adjusted interval m | Action 변경 root |
|---|---:|---|---:|
| full_unweighted − local_unweighted | -0.035156 | [-0.131836, +0.049805] | 22 |
| selected_blend − local_unweighted | +0.000000 | [+0.000000, +0.000000] | 0 |
| selected_blend − full_unweighted | +0.035156 | [-0.049805, +0.131836] | 22 |
| full_proximity − full_unweighted | +0.029297 | [-0.011719, +0.078131] | 7 |
| full_direct − full_unweighted | +0.041016 | [-0.011719, +0.099609] | 11 |
| full_direct − full_proximity | +0.011719 | [-0.046875, +0.075201] | 10 |
| full_calibration − full_unweighted | +0.026367 | [-0.011719, +0.070312] | 7 |
| full_combined − full_unweighted | +0.032227 | [-0.008789, +0.084961] | 7 |
| full_combined − full_direct | -0.008789 | [-0.055664, +0.041016] | 6 |
| full_combined − full_calibration | +0.005859 | [-0.035156, +0.052734] | 4 |
| full_combined − full_proximity | +0.002930 | [-0.035156, +0.043945] | 4 |
| full_combined − full_permuted | +0.002930 | [-0.051764, +0.063483] | 10 |

full_direct−full의 보통 95% interval은 [0.002930, 0.079102]이지만, 사전 사용하기로 한 family-adjusted interval은 0을 포함한다. 평균 +0.041016m도 materiality 기준 +0.05m에 못 미친다. unadjusted interval만 골라 성공으로 보고하지 않는다.

combined−permuted 평균은 +0.002930m이고 adjusted interval은 [−0.051764, +0.063483]이다. weight intensity가 같은 negative control보다 의미 있는 allocation 이익이 확인되지 않았다. combined−direct 평균은 오히려 −0.008789m다.

모든 primary 비교에서 새 unsafe와 회피 unsafe의 관측 수는 각각 0이었다. 일반 paired 위험 차이의 동시 upper는 0.00301000482, 즉 +0.3010 percentage points다. 관측 risk 차이0을 population risk nonincrease로 확정하지 않는다. selected_blend와 local의 경우에는 구조적으로 같은 policy라는 별도 identity가 적용된다.

근거: `results/results.json`의 paired_comparisons, `results/test_arrays.npz`.

## 7. Indirect calibration 경로의 관측

최종 calibration의 full_proximity q는 root105의 action index2, 즉 2m/s action에 의해 정해졌다. 그 action의 permission-flip 직접 진행 민감도는 0이고 실제 선택은 index1, 즉 4m/s였다. full_permuted도 root239의 2m/s action이 q를 정했으며 직접 민감도는 0이었다.

이런 root에서 해당 action의 residual은 실제 order statistic을 구성하며 q를 통해 다른 root/action의 lower bound에 들어간다. 따라서 D=0인 action이 calibration 계산과 무관하다는 설명은 맞지 않는다. 그러나 이 사례가 이번 weighted 성능 차이의 주된 원인임을 입증하는 perturbation 실험은 하지 않았다. 최종 policy의 D를 training crossfit pilot D와 혼동하지 않는다.

full_unweighted의 active-score action count는 [79,240,53,140]이었다. 네 action 모두 root-max 구성에 참여한다. q 주변 17개 rank window에서 직접 D=0인 active action은 8개였다. 단일 binding root와 이 count는 descriptive diagnostic이다.

근거: `results/calibration_binding_diagnostics.json`, `results/calibration_arrays.npz`.

## 8. 최종 결정과 다음 단계의 경계

- full_unweighted: local 대비 improvement gate 실패.
- selected_blend: eta0 exact local, 신규 개선 없음.
- full_direct: full/proximity 대비 adjusted 및 materiality gate 실패.
- full_calibration: g signal과 성능 gate 실패.
- full_combined: g signal 및 모든 지정 comparator에 대한 성능 gate 실패.

결정은 모두 NO_ADVANCE_KEEP_BASELINE이다. 새 모델과 통제 실험 구현은 완료했지만 실질 성능 향상, 신규 알고리즘의 우월성, 실세계 안전 개선은 NOT VERIFIED다.

g를 다시 검토한다면 먼저 별도 사전 계획으로 target stability와 training information을 진단해야 한다. 현재 test를 새 hyperparameter 선택 자료로 재활용하지 않는다. 선행연구의 exact calibration-aware objective를 검토하는 것과 이번 실패한 proxy를 성공한 방법으로 재명명하는 것은 구분해야 한다.

## 9. 독립 재현

읽기 전용 replay에서 raw trajectories, frozen forecaster, local/full feature, crossfit pilot q, g target/prediction, rank-matched weights, finite eta selection, 최종 exact q, guard와 paired interval을 재계산했다. 최대 prediction replay error는 0.0이었다. 새 draw, 재학습과 파일 수정은 없었다.

재현 PASS는 계산과 기록의 일치다. 실패한 performance gate를 PASS로 바꾸지 않는다.
