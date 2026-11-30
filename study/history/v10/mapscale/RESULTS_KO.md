# MAPSCALE v0.10 실행 결과 및 독립 검수

## 이번에 실제로 변경한 것

Photometric reference를 관측 프레임에서 다시 선택한 뒤 기존 fallback 규칙을 그대로 적용하는 강한 대조군을 정식 실행했다. 기존 v0.9 invariant + centered 모델, 9개 후보 bank, raw probability와 current expert 대조군을 보존했다.
전 단계 사후 재구성값은 이번 성과값에 재사용하지 않았다. 모든 결과는 사전에 동결한 새 seed namespace의 독립 roots로 계산했다.
추가 비용 경로에서는 먼저 7개 grayscale matching cost만 계산하고 선택된 warp의 모델만 평가했다. 기존 fallback이 current expert를 선택하는 경우 direct-model 계산을 생략하는 출력 동등 early exit도 분리 검증했다.

## 실행 범위

- 새 독립 roots: 220개. Train60, dev40, test80, 별도 ambiguity challenge40.
- 신규 fit: 0개. 최종 pre-test 선택: photometric_repair_fallback.
- Source regime5개와 root당 pair5개, main 조건4개. Pair 및 조건을 독립 표본 수로 세지 않았다.
- Region STOP 유지. Region 신규 학습, headroom 탐색, test는 수행하지 않았다.
- CPU1, GPU 사용 없음. 실제 영상 또는 physical dynamics 성과는 검증하지 않았다.

## 학습 전 prerequisite

- Repaired baseline 대비 9-action oracle: +0.237784 pp [+0.153602, +0.334683].
- Frozen selector와 repaired baseline 간 whole-root coherent switch oracle: +0.114052 pp [+0.053860, +0.183487].
- 두 headroom 모두 평균0.05 pp 이상 및 positive roots20개 이상 조건: False.
- Oracle은 정답을 사용하는 진단 상한이며 실행 정책 성과가 아니다.

## Main test 결과

| 정책 | 평균 F1 | Original fallback 대비 | Repaired fallback 대비 |
|---|---:|---|---|
| original_fallback | 0.959851097 | +0.000000 pp [+0.000000, +0.000000] | -0.464794 pp [-0.522580, -0.401119] |
| photometric_warp_only | 0.953530627 | -0.632047 pp [-0.943903, -0.374127] | -1.096841 pp [-1.381925, -0.862268] |
| photometric_repair_fallback | 0.964499042 | +0.464794 pp [+0.401119, +0.522580] | +0.000000 pp [+0.000000, +0.000000] |
| confidence_repair_fallback | 0.964499042 | +0.464794 pp [+0.401119, +0.522580] | +0.000000 pp [+0.000000, +0.000000] |
| v09_invariant_centered | 0.961249404 | +0.139831 pp [-0.005546, +0.282935] | -0.324964 pp [-0.450077, -0.203994] |
| raw_probability | 0.433809237 | -52.604186 pp [-54.321276, -51.017568] | -53.068980 pp [-54.792442, -51.469480] |
| current_expert | 0.955203153 | -0.464794 pp [-0.522580, -0.401119] | -0.929589 pp [-1.045161, -0.802237] |
| nine_action_oracle | 0.966643460 | +0.679236 pp [+0.573095, +0.780993] | +0.214442 pp [+0.152731, +0.277131] |
| pair_switch_oracle | 0.965628581 | +0.577748 pp [+0.481519, +0.675626] | +0.112954 pp [+0.054719, +0.178338] |
| coherent_switch_oracle | 0.965628581 | +0.577748 pp [+0.481519, +0.675626] | +0.112954 pp [+0.054719, +0.178338] |

구간은 고정된 source mixture와 fitted model에 조건부인 descriptive paired-root interval이다. 다중비교 보정된 우월성 검정 또는 배포 위험 보장은 아니다.

## 조건별 상세

| 조건 | Photo correct / pairs | 선택 정책 minus repair | Frozen v09 minus repair |
|---|---:|---|---|
| clean_registration | 400/400 | +0.000000 pp [+0.000000, +0.000000] | -0.320617 pp [-0.509928, -0.159504] |
| noise_registration | 400/400 | +0.000000 pp [+0.000000, +0.000000] | -0.329311 pp [-0.520198, -0.149235] |
| clean_injected | 400/400 | +0.000000 pp [+0.000000, +0.000000] | -0.320617 pp [-0.509928, -0.159504] |
| noise_injected | 400/400 | +0.000000 pp [+0.000000, +0.000000] | -0.329311 pp [-0.520198, -0.149235] |

## 별도 ambiguity challenge

기존 observation_stress의 original/noise/periodic/periodic_noise를 새40 roots에 적용했다. segmentation target과 probability 관측은 보존했다. Periodic 센서 구성에만 source motion을 사용했으며 inference에는 truth가 전달되지 않는다. 이 challenge는 main 결과와 섞지 않았고 선택 또는 추가 학습에 사용하지 않았다.

| 조건 | Photo correct / pairs | Frozen v09 minus repair | Confidence repair minus repair |
|---|---:|---|---|
| original | 200/200 | -0.280787 pp [-0.528963, -0.077676] | +0.000000 pp [+0.000000, +0.000000] |
| noise | 200/200 | -0.606893 pp [-0.988492, -0.276075] | +0.000000 pp [+0.000000, +0.000000] |
| periodic | 200/200 | +5.895726 pp [+3.681166, +8.062221] | +5.895726 pp [+3.681166, +8.062221] |
| periodic_noise | 74/200 | +0.000000 pp [+0.000000, +0.000000] | +0.000000 pp [+0.000000, +0.000000] |

## 전체 관측 경로 비용

| 구현 | median ms | p90 ms | 평균 direct calls | original eager 대비 |
|---|---:|---:|---:|---:|
| original_fallback_eager | 41.0543 | 47.6725 | 5.00 | 1.0000x |
| original_fallback_lazy | 13.1083 | 40.7306 | 1.25 | 0.3193x |
| repair_fallback_eager | 41.1261 | 49.5278 | 5.00 | 1.0017x |
| repair_fallback_lazy | 29.7509 | 43.5995 | 2.50 | 0.7247x |
| confidence_repair_lazy | 33.7857 | 44.3460 | 2.50 | 0.8230x |
| v09_fullbank | 254.2148 | 358.0620 | 35.00 | 6.1922x |

Test roots0..9 × 조건4 × 반복3을 회전 순서로 replay했다. 데이터 생성, 파일 I/O와 외부 제공 reference 취득은 제외하고 관측 feature 준비, matching, 필요한 모델과 selector는 포함했다. 같은 host의 다른 CPU1 작업과 경합 가능성이 있으므로 isolated throughput으로 해석하지 않는다.
저장된 정책 mask와 완전히 일치한 비용 replay: 720개.

## 보존한 항목과 해석 제한

- 기존 invariant anchor는 7개 warp quality의 평균을 유지했다. 이 control에 shortlist pruning을 적용한 것처럼 주장하지 않는다.
- 이번 cheap path는 별도의 단순 repair 정책이며 full-bank selector의 feature를 바꾼 방법이 아니다.
- Baseline residual을 다시 center하여 기존 centered target과 같은 방법을 새로운 알고리즘으로 제시하지 않았다.
- Model gate를 fit한 경우 정답 pair gain은 training label에만 사용했다. 기존 chooser는 과거 disjoint roots에서 학습한 동결 모델이므로 새 train roots의 chooser prediction은 out-of-sample이다.
- 개발자료의 평균 gain 및 조건별 제한은 selection 기준이며 독립 finite-sample safety calibration을 대신하지 않는다.
- 새 real-video 자료, 배포 mixture 추정, novelty 판단 및 배포 인증은 아직 수행하지 않았다.

## 독립 검수

- 전체 검수 PASS: True.
- Replay roots 220, condition views 880, policy masks 8800.
- Metric 최대 오차 0.0, cheap photo cost 최대 오차 0.0, selector prediction 최대 오차 0.0.
- Seed 중복0, 기존 source 코드 및 모델 hash 동일, pre-test freeze 보존, region STOP 유지.

## 파일 안내

protocol.json과 freeze.json은 결과 생성 전 규약과 hash를 담는다. train/dev/test/challenge_rows.json과 raw 하위 NPZ는 모든 정책 mask, 관측 입력, 후보 bank, target, model features를 담는다. results.json은 전체 통계, cost_records.json은 개별 시간 replay, independent_QA.json은 별도 재계산 결과다.
CORRECTION_LEDGER.json에는 수정 또는 실패 이력이 있으며, 빈 목록이면 동결 후 수정이 없었다.

## 추가 검토와 중요한 해석

Gate 중단 원인은 평균 headroom 부재가 아니다. 9-action headroom positive roots는 33/60, frozen selector를 이용한 coherent switching headroom positive roots는 13/60이다. 후자가 사전 최소20 roots를 충족하지 않아 추가 fit을 하지 않았다. 평균이 양수인 사실을 근거로 기준을 완화하지 않았다.

Confidence gap0.10과 dev 조건별 평균 gain 하한−0.01 pp는 이번 실험에서 새로 사전 선언한 설계 선택이다. 기존 배포 인증 기준을 인용한 값이 아니다. Confidence 정책은 처음부터 diagnostic arm으로 고정했고 challenge 결과를 본 뒤 최종 정책으로 바꾸지 않았다.

Training target은 pair F1 차이이고, headroom gate와 최종 평가는 실제 whole-root F1을 사용한다. 두 목적이 같은 최적화를 뜻하지 않는다. 현재 chooser는 과거 disjoint roots에서 이미 학습한 모델이므로 새 training roots의 chooser 선택에는 same-data fitting이 없다. 이번에는 prerequisite가 실패했으므로 새 gate fitting 자체가 없었다.

Periodicity challenge의 confidence 향상만 단독으로 제시하면 결과를 과대해석하게 된다. 변화 없이 보존한 raw-probability baseline이 다음처럼 frozen experts와 selector보다 좋았다.

| 조건 | Repaired F1 | Current / confidence F1 | Raw-probability F1 | 9-action oracle F1 |
|---|---:|---:|---:|---:|
| periodic | 0.202231 | 0.261188 | 0.421489 | 0.427247 |
| periodic_noise | 0.206385 | 0.206385 | 0.421489 | 0.421489 |

Periodic 조건에서 photo shift 자체는200/200 정답인데 F1이 낮다. 따라서 이 조건의 실패를 registration 오류만으로 설명할 수 없다. 그레이스케일 appearance 변화에 대한 기존 experts의 취약성과 raw 후보를 선택하지 못하는 selector의 분포 밖 동작이 함께 드러났다. Periodic+noise에서는 photo 정답률74/200이고 9-action oracle F1이 raw baseline과 같았다. 이는 raw action 보존의 중요성을 확인하는 진단이며, 실제 영상에서의 강인성 또는 새로운 배포 정책의 검증은 아니다.

비용 비교에서는 optimized original도 함께 보아야 한다. Original lazy median은 13.1083 ms, repair lazy median은 29.7509 ms다. Repair가 모든 원본 구현보다 빠른 것은 아니다. Clean injected 조건에서 더 나은 warp를 실제 평가하는 추가 비용이 있다. Eager끼리 비교하면 repair에 필요한 grayscale matching 추가 비용을 분리할 수 있다.

| 구현 | Root별 평균 시간을 취한 뒤 median ms | Clean registration median ms | Clean injected median ms | Noise registration median ms |
|---|---:|---:|---:|---:|
| original_fallback_eager | 43.1762 | 41.5357 | 40.7766 | 41.0543 |
| original_fallback_lazy | 20.2401 | 40.3515 | 12.6477 | 12.8283 |
| repair_fallback_eager | 42.9342 | 41.0696 | 40.9176 | 41.2862 |
| repair_fallback_lazy | 27.6523 | 40.5691 | 40.6044 | 13.0105 |
| confidence_repair_lazy | 27.7679 | 40.6251 | 40.5337 | 13.3842 |
| v09_fullbank | 286.4968 | 265.2567 | 252.9429 | 255.1229 |

cost_matched_summary.json에 동일 root/condition/repeat의 paired ratio와 조건별 시간도 저장했다. 반복 측정과 조건이 추가 독립 roots가 되지는 않는다. 두 latency 모드가 섞인 전체 median만으로 모든 조건에서 같은 속도 이득을 주장하지 않는다.

추가 artifact 검수에서 880개 condition views의 oracle mask가 실제 허용 후보에 속함을 확인했다. 추가 source root, fit 또는 정책 선택 변경은0이다.

첫 자동 집계 보고서는 RESULTS_KO_initial.md에 보존했고, 이 문서는 raw baseline, gate positive-root 수, paired timing과 새 threshold의 의미를 추가로 명확히 한 최종 보고서다. Frozen code와 사전 규약, 모든 성능 결과는 변경하지 않았다.
