# Physical-Causal v0.12 개선 적용 및 검증 결과

## 결과와 범위

Native: `NO_ADVANCE_CROSSED_NATIVE_CONTROLS`. External: `NO_ADVANCE_RAW_CENTERED_ROOT`. 기존 v0.11 native PASS와 external NO_GO는 보존했다.

Frozen synthetic predictor에서 새 독립 root를 사용한 전향적 연구다. 실제 운영, 인과 메커니즘의 유일성, 새 알고리즘의 참신성은 NOT VERIFIED다. Calibration이 실패해도 사전 지정된 diagnostic confirmation을 한 번 수행하며, 이 결과로 앞 단계 실패를 취소하지 않는다.

## Native: 교차 조건과 보간 대조군

p 변화, command-history 변화, observation-noise 독립성을 2×2×2로 교차했다. 같은 latent root에서 모든 p/history 조합의 초기 상태가 실현 가능한 경우에만 전체 root를 채택했다. 각 root의 여덟 조건은 독립 표본이 아니다.

Discovery/development/calibration/confirmation은 384/192/384/768 independent roots다. 총 1728 roots와 13824 condition views이며 checkpoint97 factual 하나만 사용했다. Encoder, adapter, direction 신규 학습은 0회다.

Discovery commands8/32에서 기존 weighted α=.1의 identity mean과 .08A 중 작은 값을 target으로 정하고 모든 방법의 α를 해당 identity에 맞췄다. α 선택에 effect 성과를 사용하지 않았다. 16/24는 현재 strength matching에서만 제외됐고 역사적 adapter 학습에서는 사용됐다.

| 방법 | 고정 α | Confirmation effect MAE, A | Absolute CF MAE, A | Identity mean, A |
|---|---:|---:|---:|---:|
| noop | 0.000000000 | 2.975200307 | 3.057037800 | 0.000000000 |
| old_weighted_alpha_0p1 | 0.100000000 | 2.741013147 | 2.801904526 | 0.018703505 |
| weighted | 0.100000000 | 2.741013147 | 2.801904526 | 0.018703505 |
| random | 0.124066933 | 3.060283615 | 3.139948175 | 0.034451488 |
| orthogonal | 0.296951377 | 2.823172080 | 2.889046493 | 0.024724017 |
| hidden_interpolation | 0.061316150 | 2.829797207 | 2.899666089 | 0.021020273 |
| output_interpolation | 0.071223107 | 2.764414002 | 2.843312627 | 0.015226467 |

독립 calibration/confirmation에서 실제 identity가 다시 정확히 같다는 보장은 없다. 위 actual distortion 차이를 함께 해석해야 하며, discovery matching을 confirmation의 동일 왜곡 증명으로 표현하지 않았다.

| 단계 | Preregistered gate |
|---|---|
| development | PASS |
| calibration | FAIL |
| confirmation | FAIL |

Confirmation의 최대 null-cell/command identity upper는 0.065467023 A다. 아래 upper는 20,000회 paired-root bootstrap의 1−.05/12 분위수다. 근사적 fixed-model conditional 구간이며 모든 effect contrast upper가 −.02A 미만이어야 한다.

| Weighted minus comparator | Mean, A | Adjusted upper, A |
|---|---:|---:|
| noop | -0.234187160 | -0.217307128 |
| random | -0.319270467 | -0.298528645 |
| orthogonal | -0.082158933 | -0.074079873 |
| hidden_interpolation | -0.088784059 | -0.082153904 |
| output_interpolation | -0.023400855 | -0.015322172 |
| cell_0_vs_noop | -0.233988097 | -0.216686215 |
| cell_1_vs_noop | -0.233829543 | -0.216565484 |
| cell_2_vs_noop | -0.234432277 | -0.217325695 |
| cell_3_vs_noop | -0.234498723 | -0.217393727 |

## External: raw comparator와 일치하는 cap

새 candidate는 C∩B∞(raw HGB,.20)의 Euclidean projection이다. 4D active-set KKT enumeration으로 feasible optimum을 확인하고, 미확인 행은 독립 linear program으로 교집합 infeasibility와 numerical failure를 구분했다. 교집합이 없거나 numerical certificate가 없으면 raw HGB를 정확히 반환했다. 이 fallback 때문에 모든 output이 shape-feasible이라는 주장은 하지 않는다. Shape violation은 raw baseline보다 증가하지 않는다.

동일한 16 history-local feature 정의로 raw-cap candidate의 차이를 다시 계산했다. 하나의 17-parameter root policy를 새 학습 자료에서 최적화하고 development threshold를 고정했다. Frozen v11 root/history 정책은 옛 feature를 그대로 사용한 대조군과 출력만 새 cap으로 바꾼 대조군으로 함께 평가했다.

Train/dev/cal/confirm independent roots는 5120/1280/2560/6400, 총 15360개다. Confirmation cap certificates=11972, infeasible raw fallbacks=828, numerical fallbacks=0, histories=12800다. Raw HGB 대비 최대 이동은 0.200000000000 A다.

| 방법 | A/B response MAE, A | MSE delta, A² | Tail difference, pp | Harm / avoid roots |
|---|---:|---:|---:|---:|
| hgb | 1.991317941 | 0.000000000 | 0.000000 | 0 / 0 |
| projected_hgb | 1.988771111 | -0.006568458 | 0.000000 | 0 / 0 |
| old_joint | 1.924525610 | -0.022685937 | 0.015625 | 12 / 11 |
| raw_cap | 1.925800926 | -0.012801773 | 0.015625 | 12 / 11 |
| frozen_v11_root | 1.939956142 | -0.012101807 | -0.078125 | 3 / 8 |
| frozen_v11_root_repaired | 1.942191841 | -0.005904066 | -0.078125 | 3 / 8 |
| frozen_v11_history | 1.930030744 | -0.027496571 | -0.031250 | 6 / 8 |
| frozen_v11_history_repaired | 1.931323162 | -0.017641397 | -0.031250 | 6 / 8 |
| matched_root | 1.927457420 | -0.003719280 | 0.046875 | 4 / 1 |

Primary response-delta upper=-0.056129933 A; MSE-delta upper=-0.000371416 A²; maximum cell upper=0.022528727 A; tail-difference upper=0.536751 pp. Original limits는 −.02A,0A²,.1A,.5pp다.

Response bootstrap의 effective sample은 A/B 2,560 roots이며 전체 입력 pool은 6,400 roots다. Legacy helper의 n_roots=6400은 입력 길이이며, 실제 resampling은 A/B만 사용한다. METADATA_SCOPE_CLARIFICATION.json에 이 차이를 명시했고 계산된 평균·구간은 바꾸지 않았다.

## 최종 QA와 보존

Final QA: PASS. 독립 배열 재계산, source/protocol hash, root disjointness, crossed-history 조건, raw-cap/fallback, metadata/truth poison invariance, other-world independence를 검사했다.

총 학습/최적화: external root optimizer 1회와 initialization classifier 1회. 별도의 projection contract preflight SLSQP 8회는 성과 학습에 포함하지 않는다. Native alpha matching은 신규 모델 학습이 아니며 각 방법의 root solve와 grid profile을 보존했다.

Run source와 raw results를 고치지 않았다. Frozen previous versions, comparison data, prior gates는 보존했다. 출력 scope metadata의 해석 보완은 별도 파일에 기록했으며 원본 수치를 재작성하지 않았다.

## 재현

원본 frozen/ 및 project_methods_v11/ dependency tree를 동일 상대 경로로 놓고 새 복사본에서 `PYTHONDONTWRITEBYTECODE=1 python project_methods_v12/physical_causal/run.py`, 이어 `python project_methods_v12/physical_causal/verify_and_report.py`를 실행한다. 실행한 디렉터리에서는 silent rerun을 금지한다. protocol_frozen.json의 source hashes와 initial_source/run.py를 보존했다.

## 참고 문헌

- Geiger et al., Causal Abstraction: A Theoretical Foundation for Mechanistic Interpretability, JMLR26(83),2025. https://jmlr.org/papers/v26/23-0058.html
- Bates et al., Distribution-Free,Risk-Controlling Prediction Sets. https://arxiv.org/abs/2101.02703
