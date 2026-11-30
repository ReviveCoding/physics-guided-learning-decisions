# MAPSCALE v0.12 구현 및 검증 결과

최종 판정: `NO_ADVANCE_KEEP_V11_AND_REPAIR`.

## 적용한 변경

기존 source, probability maps, labels, repair, v11 router를 유지했습니다. 각 normal/periodic 및 clean/noisy grayscale에서 전체 sequence 평균을 빼고 최대 절댓값을 0.25로 정규화했습니다. 같은 contrast field에 0.30 또는 0.55를 더한 low/high 쌍을 만들었습니다. Clipping은 사용하지 않았습니다.

두 새 HGB는 같은 자료와 설정으로 학습했습니다. Full19는 기존 19개 feature를 유지하고, primary invariant18은 평균 밝기 한 열만 제외합니다. 두 모델의 학습 목표는 기존 pair F1 차이로 유지했습니다. Root F1의 비가산성과 exact oracle의 구분도 유지했습니다.

비교군은 frozen repair, raw probability, frozen v11 cheap router, 고정된 밝기 규칙(gray_mean >0.4), matched full19입니다. 임계값 후보는 실행 전에 고정했고 development만으로 선택했습니다.

## 실행 규모와 평가 범위

- 새 독립 source roots: train80, development40, calibration60, confirmation100, 합계280.
- 새 모델 fit: 2회. Root당 총 training weight는1이며 12 views×5 pairs는 독립표본60개로 계산하지 않습니다.
- Calibration과 confirmation의 mixture는 동일한8개 ID crossed cells입니다. Confirmation의 wavelength3/5는 별도4개 조건으로 검사했습니다.
- Bootstrap은 source-stratified paired-root20,000회, family13/17의 근사 percentile interval입니다. Exact finite-sample 보장은 아닙니다.
- Diagnostic confirmation은 개발·보정 실패 여부와 관계없이 수행하도록 처음부터 지정했습니다. 채택에는 세 단계의 gate가 모두 필요합니다.

## 선택과 gate

| 항목 | 결과 |
| --- | --- |
| Primary threshold | 0.2 |
| Development eligible | True |
| Calibration gate | True |
| Confirmation gate | False |
| 최종 상태 | NO_ADVANCE_KEEP_V11_AND_REPAIR |

## Confirmation의 condition별 root F1

| 조건 | Repair | Raw | Frozen v11 | 밝기 규칙 | Full19 | Invariant18 |
| --- | --- | --- | --- | --- | --- | --- |
| legacy_clean | 0.997302 | 0.441279 | 0.997302 | 0.997302 | 0.987285 | 0.992835 |
| legacy_noise | 0.930611 | 0.441279 | 0.930611 | 0.930611 | 0.930611 | 0.930611 |
| legacy_clean_injected | 0.997302 | 0.441279 | 0.997302 | 0.997302 | 0.987285 | 0.992835 |
| legacy_noise_injected | 0.930611 | 0.441279 | 0.930611 | 0.930611 | 0.930611 | 0.930611 |
| normal_clean_low | 0.104695 | 0.441279 | 0.104695 | 0.104695 | 0.441279 | 0.108911 |
| normal_clean_high | 0.515402 | 0.441279 | 0.441279 | 0.441279 | 0.510767 | 0.514830 |
| normal_noise_low | 0.235032 | 0.441279 | 0.235032 | 0.235032 | 0.441279 | 0.235032 |
| normal_noise_high | 0.419858 | 0.441279 | 0.441279 | 0.441279 | 0.446606 | 0.419858 |
| periodic_id_clean_low | 0.180349 | 0.441279 | 0.180349 | 0.180349 | 0.441279 | 0.434824 |
| periodic_id_clean_high | 0.184504 | 0.441279 | 0.441279 | 0.441279 | 0.441279 | 0.416325 |
| periodic_id_noise_low | 0.003285 | 0.441279 | 0.003285 | 0.003285 | 0.441279 | 0.436406 |
| periodic_id_noise_high | 0.210198 | 0.441279 | 0.441279 | 0.441279 | 0.441279 | 0.434726 |
| periodic_ood_clean_low | 0.121039 | 0.441279 | 0.121039 | 0.121039 | 0.121039 | 0.121039 |
| periodic_ood_clean_high | 0.187432 | 0.441279 | 0.441279 | 0.441279 | 0.187432 | 0.187432 |
| periodic_ood_noise_low | 0.004739 | 0.441279 | 0.004739 | 0.004739 | 0.441279 | 0.441279 |
| periodic_ood_noise_high | 0.206518 | 0.441279 | 0.441279 | 0.441279 | 0.441279 | 0.441279 |

F1은0–1 비율입니다. Condition view는 같은100개 roots에서 반복 측정했습니다. Legacy injection 두 조건은 supplied registration을 사용하지 않는 repair와 gate에 대해 정확히 같은 출력의 dependent aliases입니다.

## 밝기 변화 검사

| 정책 | Low/high routing이 다른 pair 수 |
| --- | --- |
| v11 | 3000 |
| full19 | 610 |
| invariant18 | 0 |
| brightness_rule | 3000 |

전체 비교 pair decisions는 3000개이며 독립표본 수가 아닙니다. Confirmation의18-feature 최대 변화는 2.22e-16입니다. 모든 단계 전체를 재검수한 최대 변화는 2.22e-16입니다.

이 검사는 공통 additive brightness shift에 대한 관측 feature 및 routing의 안정성을 다룹니다. Contrast 정규화, source 고유 texture, pairwise target의 한계까지 제거했다는 주장은 하지 않습니다. 원래와 다른 contrast를 갖는 crossed benchmark이므로 과거 점수와 직접 차감하지 않았습니다.

중요한 추가 결과: 고정 repair 자체는 밝기에 따라 출력이 변했습니다. Labels와 raw probability는 같아도 repair의 오류가 바뀌므로 routing의 최적 target도 달라질 수 있습니다. 따라서 brightness feature의 제거가 항상 유리하다는 가정은 성립하지 않습니다. Invariant18의 정확한 routing 불변성과 전체 segmentation output의 불변성은 다른 주장입니다. Full19의 성과를 함께 보고하되 사후에 primary로 교체하지 않았습니다.

## Primary 비교의 불확실성

| 조건/비교 | Mean gain, pp | Adjusted lower, pp | Gate |
| --- | --- | --- | --- |
| legacy_clean | -0.446640 | -1.786561 | False |
| legacy_noise | 0.000000 | 0.000000 | True |
| legacy_clean_injected | -0.446640 | -2.233202 | False |
| legacy_noise_injected | 0.000000 | 0.000000 | True |
| normal_clean_low | 0.421580 | 0.000000 | True |
| normal_clean_high | -0.057179 | -0.197404 | False |
| normal_noise_low | 0.000000 | 0.000000 | True |
| normal_noise_high | 0.000000 | 0.000000 | True |
| periodic_id_clean_low | 25.447562 | 21.504098 | True |
| periodic_id_clean_high | 23.182118 | 21.291317 | True |
| periodic_id_noise_low | 43.312168 | 40.891254 | True |
| periodic_id_noise_high | 22.452763 | 20.939424 | True |
| periodic_ood_clean_low | 0.000000 | 0.000000 | False |
| periodic_ood_clean_high | 0.000000 | 0.000000 | False |
| periodic_ood_noise_low | 43.653999 | 41.310798 | True |
| periodic_ood_noise_high | 23.476141 | 22.331510 | True |
| crossed_mixture_vs_v11 | 8.905431 | 7.803789 | True |

교차조건 mixture의 비교군은 frozen v11이며 나머지 조건별 비교군은 repair입니다. Baseline과 평가 범위를 섞지 않았습니다. Legacy periodic views는 추가로 저장했지만 primary preservation gate에는 넣지 않았으므로 모든 과거 stress endpoint를 대체할 승인은 아닙니다.

## 계산 비용

| 정책 | Median, ms | Mean direct model calls |
| --- | --- | --- |
| repair | 249.8333 | 4.2500 |
| v11 | 154.1024 | 2.3036 |
| invariant18 | 170.2024 | 2.5357 |

1008개 실행에서 실제 lazy pipeline의 mask가 저장된 계산과 정확히 일치했습니다. 값은8개 confirmation roots,3회 교대 순서 반복의 shared-host CPU 설명 통계입니다. 이미 제공된 probability map을 생성하는 비용은 포함하지 않았습니다. Frozen v11과 새 모델의 정확도가 다른 조건에서 속도만 비교해 우월성을 주장하지 않습니다.

## QA, 초기 오류와 보존

최종 독립 QA: PASS. 4320개 condition rows를 원시 packed masks와 저장 feature로 재계산했습니다. 최대 metric 차이는 0입니다.

첫 standalone fixture가 실제 pair index 범위보다 짧아 IndexError가 발생했습니다. 실제 source draw나 fit 전에 fixture 길이를 pair_indices에서 계산하도록 수정했습니다. 같은 사전 검토에서 confirmation mixture가 ID8조건에 유지되도록 범위를 명시했습니다. 초기 코드와 protocol은 preflight_initial_source에, 수정 전후 설명은 PREFLIGHT_CORRECTIONS.json에 보존했습니다.

Frozen runtime code와 protocol은 첫 scientific draw 전에 고정한 뒤 변경하지 않았습니다. Direct v10 method/protocol은 global baseline manifest에 포함되어 있었으며 supplemental dependency receipt에도 명시했습니다. 기존 v11 PASS와 원본 파일은 변경하지 않았습니다.

전달 검수에서 absolute workspace prefix가 다르면 같은 dependency도 실패하는 verifier 문제를 수정했습니다. 기존 freeze와 runtime은 유지하고 verifier에서 prefix만 정규화합니다. 상대 경로 집합과 SHA256은 정확히 비교하며, 실제 별도 경로와 hash·경로 불일치 negative controls를 PORTABILITY_QA.json에 검증했습니다. 최초 verifier와 결과 문서를 initial_versions/ 폴더의 before_portability 접두 파일에 보존했습니다.

## 산출물과 재현

run.py, protocol.json, freeze.json, planned_root_manifest.json, 두 model.pkl, compact raw NPZ, 모든 단계의 결과 JSON, cost_records.json, FINAL_QA.json, initial source를 포함했습니다. Full pixel arrays는 seed·source·transformation으로 재생성하며, 불필요한 full-bank 복제는 하지 않았습니다.

새 source study를 실행할 때는 별도의 workspace와 namespace를 사용해야 합니다. 같은 namespace의 deterministic regeneration은 재현이며 새 독립 실험으로 세지 않습니다.

## 참고 문헌

Geirhos et al., Shortcut Learning in Deep Neural Networks: https://arxiv.org/abs/2004.07780 . 이번 밝기 교차 설계는 benchmark 단서와 intended task를 구분하기 위한 검사이며, 논문의 새로운 보장을 구현했다고 주장하지 않습니다.

알고리즘 참신성: NOT VERIFIED. Real-world transfer: NOT VERIFIED. Deployment certification: NOT VERIFIED.
