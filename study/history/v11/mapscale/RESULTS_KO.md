# MAPSCALE v0.11 구현·실험·검수 결과

## 1. 결과와 해석

최종 연구 상태: `RESEARCH_GATE_PASS`.

본 실험은 base probability와 target을 고정한 synthetic segmentation postprocessing 연구다. 기존 photometric repair를 유지하면서 raw probability 경로를 선택할 수 있게 만들고, 관측 정보만 사용하는 cheap selector를 학습했다. 실제 영상·native MAPSCALE·physical dynamics·production 성능·방법론 참신성은 NOT VERIFIED다.

## 2. 고정한 설계

- Baseline predictor, 기존 repair, v09 selector는 고정했다. 새 학습은 cheap selector와 full-bank diagnostic selector 두 개다.
- 두 selector는 동일한 HistGradientBoostingRegressor 설정을 사용한다. Cheap 입력은 image/probability/photometric 관측량 19개, full diagnostic 입력은 74개다.
- Training에는 중복 reference view를 제외한 4개 view × 5 pairs를 사용하며 source root 총 weight는 1이다.
- Pair target은 raw F1 minus repair F1이고, 정책 선택·확인은 root 전체 F1로 수행한다.
- Main 네 조건은 기존 구성이다. ID stress는 파장 2/4, 새 confirmation의 parameter holdout은 파장 3/5다. Root, phase, noise는 모두 새로 생성한다.
- Stress 생성 시 source motion을 사용하되 gate에는 실제 motion, wavelength, group, condition, root ID, truth를 넣지 않는다.
- Cheap gate는 direct-model 실행 전에 경로를 고른다. Full diagnostic은 전체 bank가 필요한 별도 비교군이다.

## 3. 자료와 계산

| 역할 | 실제 independent roots | 조건 수 | 역할 |
|---|---:|---:|---|
| train | 80 | 6 | train |
| development | 40 | 6 | development |
| calibration | 60 | 6 | calibration |
| confirmation | 100 | 8 | 새 독립 확인 |

새 source roots 280개, 새 selector fits 2개. CPU numerical threads 1, GPU 사용 0. 본 실행 elapsed 877.74초이며 별도 QA 시간은 포함하지 않는다.

5개 pair와 condition view는 같은 root의 반복 측정이다. 조건 수나 pair 수를 독립 표본 수에 곱하지 않는다.

## 4. Training과 development

Training coherent raw/repair oracle의 stress 평균 headroom은 22.609045pp이며, 양의 headroom은 80/80 roots였다. 이는 truth 기반 진단이고 실제 정책 성능이 아니다.

- cheap: eligible=True, threshold=0.1. Threshold는 predicted F1 difference 단위이며 사건 확률이 아니다.
- full: eligible=True, threshold=0.01. Threshold는 predicted F1 difference 단위이며 사건 확률이 아니다.

Main development 조건별 평균 ΔF1≥−0.0001은 기존 guard를 유지한 것이다. 새 stress 조건의 최소 이익과 calibration/confirmation family는 첫 fresh draw 이전에 protocol에 고정했다. Confirmation 결과로 threshold를 다시 고르지 않았다.

## calibration: root 단위 결과

Primary 전체 gate: PASS. Family=6, one-sided alpha=0.05/6, 20,000 stratified paired-root bootstrap.

| 조건 | Repair F1 | Cheap F1 | Cheap Δ pp | 조정 하한 pp | 음의 변화 roots | Full diagnostic F1 | Gate |
|---|---:|---:|---:|---:|---:|---:|---|
| clean_registration | 0.997163240 | 0.997163240 | 0.000000 | 0.000000 | 0/60 | 0.997163240 | PASS |
| noise_registration | 0.930467911 | 0.930467911 | 0.000000 | 0.000000 | 0/60 | 0.930467911 | PASS |
| clean_injected | 0.997163240 | 0.997163240 | 0.000000 | 0.000000 | 0/60 | 0.997163240 | PASS |
| noise_injected | 0.930467911 | 0.930467911 | 0.000000 | 0.000000 | 0/60 | 0.930467911 | PASS |
| periodic_id | 0.185028555 | 0.422629793 | 23.760124 | 21.264304 | 2/60 | 0.423000760 | PASS |
| periodic_noise_id | 0.200376939 | 0.422794677 | 22.241774 | 20.860775 | 0/60 | 0.422413716 | PASS |

Main은 adjusted lower≥−0.0001, stress는 adjusted lower>0 및 평균 ΔF1≥0.0005가 기준이다. Main 허용폭은 0.01pp, stress 최소 평균 개선은 0.05pp다.

## confirmation: root 단위 결과

Primary 전체 gate: PASS. Family=8, one-sided alpha=0.05/8, 20,000 stratified paired-root bootstrap.

| 조건 | Repair F1 | Cheap F1 | Cheap Δ pp | 조정 하한 pp | 음의 변화 roots | Full diagnostic F1 | Gate |
|---|---:|---:|---:|---:|---:|---:|---|
| clean_registration | 0.997685079 | 0.997685079 | 0.000000 | 0.000000 | 0/100 | 0.997685079 | PASS |
| noise_registration | 0.930846742 | 0.930846742 | 0.000000 | 0.000000 | 0/100 | 0.930846742 | PASS |
| clean_injected | 0.997685079 | 0.997685079 | 0.000000 | 0.000000 | 0/100 | 0.997685079 | PASS |
| noise_injected | 0.930846742 | 0.930846742 | 0.000000 | 0.000000 | 0/100 | 0.930846742 | PASS |
| periodic_id | 0.187124378 | 0.430152095 | 24.302772 | 22.461805 | 0/100 | 0.430348870 | PASS |
| periodic_noise_id | 0.202611349 | 0.429801060 | 22.718971 | 21.693034 | 0/100 | 0.430348870 | PASS |
| periodic_ood | 0.199507538 | 0.430348870 | 23.084133 | 21.022356 | 1/100 | 0.428927034 | PASS |
| periodic_noise_ood | 0.201024361 | 0.426916317 | 22.589196 | 21.318929 | 0/100 | 0.430348870 | PASS |

Main은 adjusted lower≥−0.0001, stress는 adjusted lower>0 및 평균 ΔF1≥0.0005가 기준이다. Main 허용폭은 0.01pp, stress 최소 평균 개선은 0.05pp다.

확인 자료의 Main은 100 independent roots × 4 conditions = 400 root-condition views이며, repair 대비 cheap mask가 달라진 view는 0개다. 이 범위의 실제 mask 동일성과 미래 모집단 비열화 보장은 구분한다.

Stress의 최종 cheap F1은 0.426916–0.430349다. 큰 pp 개선은 약 0.19–0.20 수준의 repair 실패에서 약 0.43 수준으로 회복한 결과이며, stress의 절대 성능이 Main 수준에 도달한 것은 아니다.

## 5. 실제 비용과 mask 재현

| 범위 | 구현 | Median ms | P90 ms | 평균 direct-model calls | Replays |
|---|---|---:|---:|---:|---:|
| Main | repair_lazy | 53.718 | 147.018 | 2.5000 | 96 |
| Main | cheap_router_lazy | 53.237 | 155.184 | 2.5000 | 96 |
| Main | full_router_bank | 583.773 | 1197.264 | 35.0000 | 96 |
| ID stress | repair_lazy | 46.187 | 194.609 | 2.1250 | 48 |
| ID stress | cheap_router_lazy | 3.534 | 8.489 | 0.0000 | 48 |
| ID stress | full_router_bank | 547.511 | 1373.771 | 35.0000 | 48 |
| Parameter holdout | repair_lazy | 45.071 | 93.735 | 2.5000 | 48 |
| Parameter holdout | cheap_router_lazy | 3.677 | 16.698 | 0.0000 | 48 |
| Parameter holdout | full_router_bank | 511.454 | 780.491 | 35.0000 | 48 |

실제 lazy/full-bank 실행으로 576개 mask를 저장 mask와 정확히 비교했다. Cheap timing에는 photometric 처리, 19개 feature 생성, gate 및 필요한 predictor 실행을 모두 포함한다. Shared host의 CPU 기술통계이며 production latency나 처리량 보장이 아니다.

Main과 stress 비용을 분리해서 해석해야 한다. Main에서 raw를 선택하지 않더라도 gate feature 계산의 추가 비용은 발생한다. Direct-model 호출 수는 전체 연산량 또는 모든 모델 호출 수와 같지 않다.

## 6. QA와 한계

구현·자료·metric QA: PASS.

| 항목 | 결과 |
|---|---|
| frozen_dependencies_unchanged | PASS |
| frozen_code_unchanged | PASS |
| initial_source_retained | PASS |
| planned_seed_unique | PASS |
| historical_seed_disjoint | PASS |
| all_saved_metrics_recomputed | PASS |
| features_reconstructed_from_observations | PASS |
| model_predictions_exact_replayed | PASS |
| raw_repair_oracle_checked_all32_combinations | PASS |
| reference_injection_invariance | PASS |
| actual_source_roots_match_counter | PASS |
| root_files_match_counter | PASS |
| actual_splits_disjoint | PASS |
| calibration_root_family_intervals_recomputed | PASS |
| confirmation_root_family_intervals_recomputed | PASS |
| cost_includes_mask_replay | PASS |
| cheap_router_direct_calls_at_most5 | PASS |
| no_new_predictor_refits | PASS |
| all_checks_pass | PASS |

재검산: 17360개 F1, 1880개 observed feature 배열, 2320개 learned-policy masks. 각 root/view의 raw/repair oracle은 32개 조합을 전수 비교했다.

- Interval은 고정 모델·source의 조건부 percentile 근사다. Main에서 관측된 변화가 0이면 empirical interval도 0이 될 수 있으며 모집단 zero harm의 증명은 아니다.
- Primary family는 cheap policy의 조건별 endpoint다. Full diagnostic 결과는 별도 진단이며 cheap/full 합동 family의 보장을 주장하지 않는다.
- Stress의 평균 개선과 개별 root의 개선은 다르다. 표의 negative roots를 함께 보고한다.
- Periodic parameter holdout은 새로운 파장 값에 대한 검증이다. 새로운 물리 과정이나 실제 센서 분포에 대한 검증이 아니다.
- Pair loss를 학습하고 root F1로 평가했다. Root oracle과의 잔여 차이는 실행 가능한 추가 개선으로 보장되지 않는다.
- Raw route 추가와 supervised selection의 결합을 평가했다. 이 결과만으로 학습 기반 routing의 필요성, 단순 deterministic raw rule에 대한 우월성 또는 학술적 참신성을 입증하지 않는다.
- 과거 Waymo/ABC 검증 성과와 본 synthetic 실험을 합치거나 동일 데이터 성과로 표현하지 않는다.

## 7. 보존

V08/V09/V10 source, models, 기존 scientific decisions를 변경하지 않았다. 본실험 최초 코드·protocol은 initial_versions에, hash와 provenance는 freeze.json에 보존했다. Outcome-driven method/threshold/gate 재튜닝은 수행하지 않았다. 원래 repair는 검증된 기준선으로 유지한다. 연구 gate 통과는 실제 배포 승인과 구분한다.
