# MAPSCALE v0.4 실행 결과

## 판단

Bounded synthetic pilot을 실제 실행했다. 세 seed 모두 current/quality-joint 50:50 mixing, threshold 0.45를 선택했다. 이 단순 정책은 current-only보다 root F1이 높았지만, 추가 FP risk의 동시 KL 상한이 원래 0.002 제한을 넘었으므로 인증하지 않는다. Certified policy는 current-only identity fallback이다.

Raw temporal feature 보존만으로 전체 성능이 좋아지지 않았고, factorized validity/need gate는 사전에 정한 후보군 안의 best simple comparator를 이기지 못했다. Invalid-condition training support도 부족해 사전 정의한 global-utility fallback을 사용했다. 따라서 이 결과는 완전히 학습된 모든 factorized 방법을 반증하지 않으며, 이번 candidate의 우월성 미확립을 뜻한다. Region-F1 추가 구현은 development prerequisite 실패로 중단했다.

## 데이터와 단위

Train100, selection50, independent guard2,500, test100 roots; model seeds17/43/97. Root당10frames에서 다섯 non-overlapping causal pair를 평가한다. Test는 seed당1,280,000 pixel decisions이지만 독립 평가 단위는100roots다. 세 seed는 같은 데이터 위의 sampling 차이이며 독립 데이터셋 세 개가 아니다. 모든 split은 다섯 synthetic regimes의 비중이 동일하다.

기존 v0.3, 원래 MAPSCALE backbone, 실제 데이터셋 성과와 직접적인 수치 비교를 하지 않는다. Test100roots는 모두 foreground가 있어 F1 분모가100이다. Guard에는 foreground-empty root가1개 있었고, directional risks는 이 root도 포함한2,500roots 전체에서 계산했다.

## 전체 F1 및 방향별 harm

| 방법 | Root macro F1 | Lost-TP fraction | Added-FP fraction |
|---|---:|---:|---:|
| current | 0.980480471 | 0.00000000 | 0.00000000 |
| legacy_temporal | 0.982023195 | 0.00461990 | 0.00002553 |
| raw_temporal | 0.977151322 | 0.02428592 | 0.00015651 |
| legacy_joint | 0.982671597 | 0.00340881 | 0.00002090 |
| raw_joint | 0.977011497 | 0.00686219 | 0.00001050 |
| quality_joint | 0.980520760 | 0.00514122 | 0.00002245 |
| legacy_gate | 0.981518055 | 0.00000000 | 0.00000379 |
| relaxed_only | 0.981518055 | 0.00000000 | 0.00000379 |
| raw_gate | 0.980480471 | 0.00000000 | 0.00000000 |
| ordinary | 0.983205738 | 0.00000000 | 0.00000635 |
| hgb | 0.983114877 | 0.00000000 | 0.00000771 |
| factorized | 0.983173945 | 0.00000000 | 0.00000862 |
| chosen | 0.983623045 | 0.00002155 | 0.00005870 |
| certified | 0.980480471 | 0.00000000 | 0.00000000 |

Raw gate의 development 선택 결과는 모든 seed에서 current-only fallback이었다. Gate support만 완화한 relaxed-only와 legacy gate는 동일한 결과를 보였다. 삭제된 과거 feature를 되살리지 않은 support 완화만으로 추가 이득이 발생하지 않았다.

## 사전에 지정한 비교

CI는 seed별 결과를 root마다 먼저 평균한 뒤 root를 resample한 descriptive percentile bootstrap이다. 다중 비교 보정된 확인 실험이나 모집단 확정 주장으로 해석하지 않는다.

| 비교 | F1 차이 | 차이(pp) | 95% descriptive CI |
|---|---:|---:|---|
| raw_temporal_minus_legacy_temporal | -0.004871873 | -0.487187 | [-0.008602265, -0.001636279] |
| raw_gate_minus_legacy_gate | -0.001037584 | -0.103758 | [-0.001199945, -0.000871588] |
| factorized_minus_best_simple | -0.000449100 | -0.044910 | [-0.000613636, -0.000290509] |
| chosen_minus_current | +0.003142574 | +0.314257 | [+0.002749166, +0.003559720] |

## Regime별 원인 분해

아래 값은 그룹별20roots의 descriptive 평균이다.

| Regime | Legacy temporal | Raw temporal | Current | Selected mixing |
|---|---:|---:|---:|---:|
| nominal | 0.997930 | 0.993381 | 0.995967 | 0.999293 |
| current_corrupt | 0.962025 | 0.970355 | 0.957903 | 0.960509 |
| past_corrupt | 0.993563 | 0.990610 | 0.995400 | 0.998901 |
| both_corrupt | 0.959512 | 0.966409 | 0.957811 | 0.960574 |
| visibility_change | 0.997086 | 0.965001 | 0.995322 | 0.998838 |

Raw temporal은 current corruption에서는 유리했지만 visibility change에서 큰 손실이 있었다. 따라서 큰 photometric residual을 모두 무시하는 정책은 적절하지 않았다. 이 관측은 validity와 correction need를 분리해야 한다는 문제 설정을 유지하지만, 현재 학습된 factorization이 그 문제를 해결했다는 증거는 아니다.

## OOF gate training support

| Seed | Sampled pixels | OOF action disagreement | Invalid condition | Valid condition | Conditional fallback |
|---|---:|---:|---:|---:|---|
| 17 | 100,000 | 116 | 7 | 109 | True |
| 43 | 100,000 | 110 | 3 | 107 | True |
| 97 | 100,000 | 123 | 9 | 114 | True |

Invalid condition은 사전에 정한 최소50 samples에 미달했다. 해당 conditional utility head는 global utility ridge로 대체되었다. Ordinary ridge와 factorized 모델의 coefficient 수는 각각96개지만, factorized의 두 조건 모두 충분한 독립 증거로 학습된 것은 아니다. 다음 연구가 필요하다면 먼저 train-only OOF event support를 확보해야 하며, 이번 test 결과로 sampling이나 threshold를 재조정하지 않았다.

## Independent guard

원래 lost-TP risk limit0.01, added-FP risk limit0.002를 유지했다. 모델과 정책은 guard 전에 고정했다. Family delta0.05를3seeds×2risks의6slots에 배분했다. 각 slot delta=0.008333333333333333이다.

| Seed | Lost-TP mean | Lost-TP upper | Added-FP mean | Added-FP upper | Certificate |
|---|---:|---:|---:|---:|---|
| 17 | 0.000024776 | 0.002047095 | 0.000063853 | 0.002202653 | FAIL |
| 43 | 0.000033152 | 0.002083316 | 0.000053213 | 0.002163134 | FAIL |
| 97 | 0.000029532 | 0.002067924 | 0.000054606 | 0.002168404 | FAIL |

관측 added-FP 평균이 매우 작아도 상한이 기준을 넘으므로 통과로 표시하지 않는다. Guard 수를 사후 늘리거나 risk limit을 완화하지 않았다. 다른 정책을 같은 guard로 다시 골라 인증하지도 않았다. Full/add-only branches의 관측 결과는 각각 저장되어 있으나 이번 formal guard의 대상은 이미 선택된 mixing policy였다. Add-only의 lost TP=0은 action 구조의 성질이고 added FP 인증은 별도 문제다.

## 후속 stage

Region-F1 status: NOT_EVALUATED. Development에서 모든 seed의 raw-restoration prerequisite와 factorized-over-simple prerequisite가 실패했다. 더 복잡한 spatial/topology/interaction 방법을 기존 test에 맞추어 추가하지 않았다. 기존 utility-target component를 이미 검증된 신규 알고리즘으로 표현하지 않는다.

## 최초 실행 실패와 교정본

최초 run은 guard generation을 마친 뒤 foreground-empty root의 None F1/FN rate를 generic mean에 넣어 TypeError가 발생했다. Test는 아직 생성되지 않았었다. 최초 코드, protocol, 로그, 모델과 selection은 initial_attempt/에 그대로 보존했다.

교정은 undefined metric별 유효 root 분모를 표시하고 해당 metric 평균에서만 None을 제외하도록 제한했다. Directional harm은 계속 전체 guard roots를 사용한다. AST 확인상 generation/features/training/prediction/policy 함수는 최초 코드와 동일하다. 같은 fitted models와 selected policies를 hash로 검증하여 재사용했고 같은 guard seeds를 재생했다. 재학습이나 threshold 변경은 없었다. 비교 지표와 정책의 과학적 결정은 변경하지 않았다.

## 검수

Saved test masks에서7,200개의 root×method×seed records를 독립적으로 재계산했다. Confusion counts, R/L/A/E, root metrics와 aggregate summaries가 일치했다. Guard 상한은 별도 scipy root solver로 다시 계산했다. 정확한 최종 status와 수치 허용오차는 QA.json을 참조한다. 초기 실패 archive와 v0.3 원본 보존도 hash로 확인한다.

소프트웨어 QA PASS는 연구 가설 또는 risk certificate PASS를 의미하지 않는다. Real video, native backbone, foundation model, object permanence, physical mechanism, 확립된 알고리즘 novelty는 검증하지 않았다.

## 재현 자료

protocol.json, protocol_freeze.json, reporting_correction_freeze.json, results/selection.json, results/training_evidence.json, results/guard_metrics.json, results/guard_results.json, results/test_masks.npz, results/test_labels_and_supports.npz, results/root_metrics.json, results/results.json.

기본 이론과 관련 선행 연구는 SOURCES.md에 기록했다. 외부 논문의 성능을 본 실험 성능으로 사용하지 않았다.

## 최종 비교군 범위 점검

Mixing은 threshold0.45/0.5/0.55를 탐색했지만, pure current와 direct joint는 threshold0.5만 포함했다. 따라서 chosen-current 차이는 선택된 전체 정책의 차이이며 temporal fusion 자체의 효과로 분리할 수 없다. 같은 threshold grid를 받은 pure-current/pure-joint control이 없으므로 그 비교는 NOT_VERIFIED다. 현재 후보군 안의 best simple이라는 표현만 사용한다.

이 누락을 발견한 뒤 frozen 정책이나 test를 수정하지 않았고, 같은 test를 사용해 새 threshold를 선택하지 않았다. 후속 별도 protocol에서는 pure-current/pure-joint에 동일한 grid를 부여한 비교가 먼저 필요하다. 이 제한을 추가하기 전 보고서는 RESULTS_INITIAL_KO.md에 보존했다.
