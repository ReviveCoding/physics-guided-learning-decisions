# MAPSCALE v0.13: 성능 개선 구현 및 검증

최종 판정: NO_ADVANCE_KEEP_V11_AND_REPAIR.

## 실제 적용한 변경

원본 repair의 입력 사본에 공통 observed-window 평균 이동을 적용했습니다. 기준 평균은 새 training 80 roots에서 계산한 0.31275148625013893이며 이후 고정했습니다. 12자리 반올림은 수치 표현을 안정화하기 위한 연산입니다. Probability maps, label masks, repair weights, v11/v12 모델을 변경하지 않았습니다. 이 실험은 이미 관측된 전체 window를 한꺼번에 처리하며 온라인 미래 비사용 추적 성과를 주장하지 않습니다.

Original/canonical repair와 pair/root 목표를 교차한 네 모델을 학습했습니다. Root 모델은 5개 pair의 raw/repair 선택 32개에 대해 실제 결합 mask의 root F1 차이를 학습합니다. Pair F1을 더하여 root F1이라고 취급하지 않았습니다. Root당 총 training weight는 네 모델 모두 1입니다. 동일 learner hyperparameters를 사용했지만 root 모델의 관측 feature와 action encoding, 행 수는 달라지므로 목표함수 하나만의 인과 효과라는 해석은 제한됩니다.

Root 정책은 maximal predicted gain이 development에서 선택한 margin보다 작으면 실제 frozen v11 정책을 실행합니다. Canonical branch에서는 이 reference가 32개 canonical/raw 조합 밖의 추가 선택지이므로 no-reference ablation도 함께 저장했습니다. Reference가 있다고 population nonharm가 보장되지는 않습니다.

## 실행 규모 및 보호 기준

- 새 독립 roots: train 80, development 40, calibration 60, confirmation 100, 총 280.
- 모델 학습 4회. 반복 view, 5개 pair, 32개 action을 독립표본으로 세지 않았습니다.
- 기존 legacy/normal 보존, periodic ID 및 OOD 개선 기준을 유지했습니다. 추가로 각 condition의 frozen v11 대비 noninferiority와 ID8 mixture의 raw 대비 개선을 요구했습니다.
- 조정 구간은 source-stratified paired-root bootstrap 20,000회, calibration family 26, confirmation family 34의 근사 percentile 구간입니다. Exact coverage 보장이 아닙니다.
- 모든 모델과 threshold는 confirmation 생성 전에 고정했습니다. Gate 실패 시에도 수행하는 diagnostic confirmation schedule을 사전에 지정했습니다.

## Development 선택

| 후보 | Threshold 또는 margin | Development eligible |
| --- | ---: | --- |
| old_pair | 0 | True |
| canonical_pair | 0.05 | False |
| old_root | 0.02 | False |
| canonical_root | 0.02 | False |

Calibration gate: False. Confirmation gate: False.

## Confirmation condition별 root F1

| Condition | Original repair | Canonical repair | Raw | Frozen v11 | Old pair | Canonical pair | Old root | Canonical root | Canonical root no reference |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| legacy_clean | 0.997579112 | 0.997070842 | 0.428916584 | 0.997579112 | 0.997579112 | 0.997070842 | 0.997579112 | 0.997579112 | 0.997070842 |
| legacy_noise | 0.930232233 | 0.924786513 | 0.428916584 | 0.930232233 | 0.930232233 | 0.924786513 | 0.930232233 | 0.930232233 | 0.924786513 |
| legacy_clean_injected | 0.997579112 | 0.997070842 | 0.428916584 | 0.997579112 | 0.997579112 | 0.997070842 | 0.997579112 | 0.997579112 | 0.997070842 |
| legacy_noise_injected | 0.930232233 | 0.924786513 | 0.428916584 | 0.930232233 | 0.930232233 | 0.924786513 | 0.930232233 | 0.930232233 | 0.924786513 |
| normal_clean_low | 0.101789757 | 0.195664052 | 0.428916584 | 0.101789757 | 0.428916584 | 0.429073876 | 0.414079462 | 0.428916584 | 0.428916584 |
| normal_clean_high | 0.504724869 | 0.195664052 | 0.428916584 | 0.428916584 | 0.508758781 | 0.429073876 | 0.496365031 | 0.428916584 | 0.428916584 |
| normal_noise_low | 0.229714667 | 0.296795585 | 0.428916584 | 0.229714667 | 0.428916584 | 0.428565058 | 0.425435146 | 0.428916584 | 0.428916584 |
| normal_noise_high | 0.411753902 | 0.296795585 | 0.428916584 | 0.428916584 | 0.442894330 | 0.428565058 | 0.429814644 | 0.428916584 | 0.428916584 |
| periodic_id_clean_low | 0.194825404 | 0.251167498 | 0.428916584 | 0.194825404 | 0.428916584 | 0.422436911 | 0.414602128 | 0.423939173 | 0.427422234 |
| periodic_id_clean_high | 0.177537399 | 0.251167498 | 0.428916584 | 0.428916584 | 0.428916584 | 0.422436911 | 0.428916584 | 0.428916584 | 0.427422234 |
| periodic_id_noise_low | 0.004098400 | 0.006868257 | 0.428916584 | 0.004098400 | 0.428916584 | 0.428916584 | 0.398432173 | 0.420733369 | 0.420733369 |
| periodic_id_noise_high | 0.206580766 | 0.006868257 | 0.428916584 | 0.428584373 | 0.428916584 | 0.428916584 | 0.428584373 | 0.420733369 | 0.420733369 |
| periodic_ood_clean_low | 0.121057175 | 0.161415166 | 0.428916584 | 0.121057175 | 0.121057175 | 0.161415166 | 0.417289745 | 0.422604145 | 0.428045355 |
| periodic_ood_clean_high | 0.186183754 | 0.161415166 | 0.428916584 | 0.428916584 | 0.186183754 | 0.161415166 | 0.428916584 | 0.428916584 | 0.428045355 |
| periodic_ood_noise_low | 0.004052408 | 0.007153128 | 0.428916584 | 0.004052408 | 0.428916584 | 0.428916584 | 0.395686828 | 0.422075759 | 0.422075759 |
| periodic_ood_noise_high | 0.204144959 | 0.007153128 | 0.428916584 | 0.428586108 | 0.428916584 | 0.428916584 | 0.428586108 | 0.422075759 | 0.422075759 |

F1은 0–1 비율입니다. 동일 100개 confirmation roots에서 조건을 반복했습니다. Injected legacy 두 조건은 원래 pipeline에서 사용하지 않는 supplied registration 변화의 dependent aliases입니다.

## ID8 mixture 비교

| Policy | Mean F1 | Delta vs v11, pp | Delta vs raw, pp |
| --- | ---: | ---: | ---: |
| old_repair | 0.228878146 | -5.184215 | -20.003844 |
| canonical_repair | 0.187623848 | -9.309645 | -24.129274 |
| raw | 0.428916584 | +14.819629 | +0.000000 |
| v11 | 0.280720294 | +0.000000 | -14.819629 |
| old_pair | 0.440644077 | +15.992378 | +1.172749 |
| canonical_pair | 0.427248107 | +14.652781 | -0.166848 |
| old_root | 0.429528693 | +14.880840 | +0.061211 |
| canonical_root | 0.426248604 | +14.552831 | -0.266798 |
| canonical_root_no_reference | 0.426497193 | +14.577690 | -0.241939 |
| v12_full19 | 0.438818371 | +15.809808 | +0.990179 |
| v12_invariant18 | 0.365792944 | +8.507265 | -6.312364 |

## Primary gate 상세

| Endpoint | Mean gain, pp | Adjusted lower, pp | Pass |
| --- | ---: | ---: | --- |
| legacy_clean_vs_original_repair | +0.000000 | +0.000000 | True |
| legacy_clean_vs_v11 | +0.000000 | +0.000000 | True |
| legacy_noise_vs_original_repair | +0.000000 | +0.000000 | True |
| legacy_noise_vs_v11 | +0.000000 | +0.000000 | True |
| legacy_clean_injected_vs_original_repair | +0.000000 | +0.000000 | True |
| legacy_clean_injected_vs_v11 | +0.000000 | +0.000000 | True |
| legacy_noise_injected_vs_original_repair | +0.000000 | +0.000000 | True |
| legacy_noise_injected_vs_v11 | +0.000000 | +0.000000 | True |
| normal_clean_low_vs_original_repair | +32.712683 | +30.160023 | True |
| normal_clean_low_vs_v11 | +32.712683 | +30.061059 | True |
| normal_clean_high_vs_original_repair | -7.580829 | -9.866055 | False |
| normal_clean_high_vs_v11 | +0.000000 | +0.000000 | True |
| normal_noise_low_vs_original_repair | +19.920192 | +17.439359 | True |
| normal_noise_low_vs_v11 | +19.920192 | +17.362791 | True |
| normal_noise_high_vs_original_repair | +1.716268 | +0.125590 | True |
| normal_noise_high_vs_v11 | +0.000000 | +0.000000 | True |
| periodic_id_clean_low_vs_original_repair | +22.911377 | +18.896807 | True |
| periodic_id_clean_low_vs_v11 | +22.911377 | +18.992097 | True |
| periodic_id_clean_high_vs_original_repair | +25.137918 | +23.831590 | True |
| periodic_id_clean_high_vs_v11 | +0.000000 | +0.000000 | True |
| periodic_id_noise_low_vs_original_repair | +41.663497 | +39.488437 | True |
| periodic_id_noise_low_vs_v11 | +41.663497 | +39.477236 | True |
| periodic_id_noise_high_vs_original_repair | +21.415260 | +20.236322 | True |
| periodic_id_noise_high_vs_v11 | -0.785100 | -1.327174 | False |
| periodic_ood_clean_low_vs_original_repair | +30.154697 | +26.434862 | True |
| periodic_ood_clean_low_vs_v11 | +30.154697 | +26.504156 | True |
| periodic_ood_clean_high_vs_original_repair | +24.273283 | +22.966248 | True |
| periodic_ood_clean_high_vs_v11 | +0.000000 | +0.000000 | True |
| periodic_ood_noise_low_vs_original_repair | +41.802335 | +39.552593 | True |
| periodic_ood_noise_low_vs_v11 | +41.802335 | +39.581917 | True |
| periodic_ood_noise_high_vs_original_repair | +21.793080 | +20.673314 | True |
| periodic_ood_noise_high_vs_v11 | -0.651035 | -1.203041 | False |
| id8_mixture_vs_v11 | +14.552831 | +13.302272 | True |
| id8_mixture_vs_raw | -0.266798 | -0.453026 | False |

## 밝기 및 비용

{
  "canonical_mask_disagreements": 0,
  "canonical_feature_max_error": 1.429412144204889e-14,
  "primary_policy_mask_disagreements": 4,
  "paired_roots_views": 600,
  "canonical_fallback_views": 0,
  "outside_unit_range_views": 496
}

| Policy | Median ms | Mean direct model calls | Timed rows |
| --- | ---: | ---: | ---: |
| old_repair | 43.600010 | 4.812500 | 32 |
| v11 | 21.625785 | 2.500000 | 32 |
| canonical_root | 56.131417 | 6.062500 | 32 |

Timing은 4 roots, 4 conditions, 2 repeats의 shared-host CPU 설명 통계입니다. Canonical root는 32개 조합을 점수화하려고 canonical repair를 먼저 실행하며 reference branch가 선택되면 original repair도 추가로 실행할 수 있습니다. Upstream probability inference 비용은 포함하지 않습니다.

## 독립 QA 및 보존

최종 QA: PASS. 4320개 condition rows, 276480개 config F1을 packed mask에서 재계산하고 12800개 정책을 frozen models로 재검증했습니다. 최대 metric error 0.0, config error 0.0, selected policy error 0.0.

v11의 기존 특정 조건 PASS와 v12의 실패 결과를 삭제하거나 대체하지 않았습니다. New scientific success는 이 v13의 새 roots와 사전 gate에만 한정합니다. Real-data transfer, production reliability, 연구 참신성은 NOT VERIFIED입니다.

## 재현

작업 root에서 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v13/mapscale/verify_and_report.py를 실행하면 저장 결과를 다시 검수합니다. run.py의 preflight, freeze, run은 별도의 빈 v13 경로에서만 실행합니다. 기존 freeze나 raw를 덮어쓰는 재실행은 허용하지 않습니다.

실험 경과 시간: 314.509 s. 신규 코드와 dependency hashes 모두 unchanged: True / True. 첫 실행 중 원본 내용이나 판정을 변경한 correction은 없습니다.
