# MAPSCALE v0.5 results (Korean report)

The following paths refer to the original v0.5 package. The first reports are in `correction/initial_reports`. For corrected diagnostic geometry labels and risk targets, consult `correction/CORRECTION_KO.md` and `correction/CORRECTION_QA.json` in that package. The main policy, test scores and guard values stayed the same. The guard covers mean risk under the fixed index and occlusion design only.

The single-region study (`region_supplement/RESULTS_KO.md`) stopped before further training because its oracle headroom of 0.00019707 fell below the required 0.0005. The [current MAPSCALE results](../../../../docs/RESULTS.md#mapscale) describe the later evaluation separately.

## 결정

관측 feature를 사용하는 nonlinear residual 후보를 실제 구현했고, 별도 synthetic roots에서 강한 current-only 및 direct-posterior 대조군과 비교했다. Development에서 선택한 original-history temporal residual은 새 fixed guard를 통과했다. 이 후보를 bounded synthetic 후속 연구 기준선으로 보존한다.

추가한 past 손상 augmentation은 같은 residual의 original-history 버전보다 낮은 F1을 보여 채택하지 않는다. 원래 MAPSCALE 프로젝트, 실제 영상 성과와 논문 상태는 변경하지 않는다. 신규 알고리즘의 참신성과 여러 training seeds에서의 안정성은 NOT VERIFIED다.

## 실행 범위와 근거

- Frozen protocol: protocol.json, protocol_freeze.json.
- Training seed: 사전 고정한 17 하나.
- Expert fitting: 80 roots.
- Residual proposal: 250 roots 중 189 roots 선택.
- Original sampled units: 74,995. 세 variants를 합치면 224,985 units지만 독립 root 수는 189다.
- Development: 100 새로운 roots.
- Guard: 3,000 새로운 roots, 사전에 정한 수로 한 번 평가.
- Test: 200 새로운 roots, 다섯 regime 각각 40 roots.
- F1이 정의된 test roots: 200/200.
- Main run: 145.67 seconds, CPU 한 process와 한 BLAS/OpenMP thread.
- 수치 근거: results/results.json, root_metrics.json, test_masks.npz, guard_results.json.

## 같은 threshold 기회를 제공한 비교

| Development에서 선택한 policy | Test root macro F1 | 실제 선택 |
|---|---:|---|
| Fixed current | 0.97745005 | q_c ≥ 0.50 |
| Threshold-tuned current | 0.98018698 | q_c ≥ 0.45 |
| Threshold-tuned joint | 0.98023703 | q_j ≥ 0.45 |
| Fixed mixing | 0.98081158 | weight 0.50, threshold 0.45 |
| Current-only HGB residual | 0.98184253 | threshold 0.60 |
| Temporal residual, original | 0.99671733 | threshold 0.60 |
| Temporal residual, augmented | 0.99654832 | threshold 0.45 |
| Temporal direct posterior, augmented | 0.99631685 | threshold 0.45 |

모든 family가 같은 threshold 집합을 탐색했다. Mixing에는 별도 weight 후보 세 개가 있으며 이 추가 선택 자유도를 숨기지 않는다. 모든 HGB 후보는 같은 40 iterations, 최대 7 leaves의 tree budget을 사용했다. Current와 temporal의 입력 정보가 다르므로 이 비교는 feature 수까지 동일한 비교가 아니다.

## 변경 효과 분리

| 사전 정의된 test 비교 | F1 평균 차이 | Root bootstrap 95% interval | 해석 |
|---|---:|---|---|
| Augmented temporal residual − current residual | +0.01470579 | [0.01316811, 0.01629051] | 같은 tree budget에서 temporal 관측의 효용이 나타남 |
| Augmented temporal residual − augmented direct posterior | +0.00023148 | [0.00008972, 0.00038033] | 같은 feature·data·capacity에서 residual parameterization의 작은 이익 |
| Augmented residual − original residual | −0.00016900 | [−0.00028065, −0.00006842] | 추가 augmentation의 net F1 이익 없음 |
| Development-selected best residual − best simple | +0.00040048 | [0.00022682, 0.00057667] | 독립 test에서 선택된 후보 비교 |
| Guard-certified policy − fixed current | +0.01926728 | [0.01752629, 0.02102613] | 이번 합성분포의 선택된 후보 개선 |

Interval은 regime 내 whole-root bootstrap의 descriptive 95% interval이다. 여러 비교에 대한 confirmatory multiplicity correction이나 training-fit uncertainty를 반영하지 않았다. Test 성능을 보고 threshold, sample 수 또는 candidate를 바꾸지 않았다.

Best residual은 original-history 학습이고 best simple은 augmented direct posterior다. 따라서 둘의 차이를 residual parameterization만의 효과로 해석하면 안 된다. Parameterization에 대한 더 정확한 대조는 같은 augmented data를 사용한 두 번째 행이다. Original direct-posterior comparator는 이번 fixed family에 없으므로 original-history residual의 이익을 loss parameterization과 augmentation 유무로 완전히 분리한 결과는 NOT VERIFIED다.

F1 차이 0.00040048은 약 0.04005 percentage points다. 상대 개선율 0.04005%라는 의미가 아니다. Fixed current 대비 큰 개선 전체를 새로운 알고리즘의 효과로 돌리지 않는다. Threshold 조정, nonlinear model capacity와 temporal 입력의 역할을 대조군으로 나누어 보여주었다.

## 독립 위험 guard

Guard 대상은 development에서 이미 선택한 original-history temporal residual, threshold 0.60 하나다. 다른 모든 후보를 동시에 인증한 결과가 아니다. 비교 기준은 기존의 fixed current 0.50이고, 분모는 각 root의 전체 positive 또는 negative pixels다.

| 보호 loss | Guard 평균 | One-sided upper bound | 한도 | 결과 |
|---|---:|---:|---:|---|
| Lost TP / max(P,1) | 0.00018029 | 0.00182599 | 0.01000000 | PASS |
| Added FP / max(N,1) | 0.00016651 | 0.00179029 | 0.00200000 | PASS |

3,000 독립 roots와 두 slots에 전체 delta 0.05를 할당했다. 두 조건을 모두 통과하여 fixed-current fallback 대신 선택한 residual policy를 유지했다. 이 결과는 다섯 합성 regime을 동일하게 섞은 분포의 평균 위험만 보호한다. 모든 root, 개별 regime, 분포 변화와 real video에 대한 보장은 아니다.

v0.4의 seed 세 개 및 guard 수·confidence allocation과 이번 실험은 다르다. v0.4의 실패와 v0.5의 통과 차이를 알고리즘 변경만으로 설명하지 않는다. 이번 v0.5 자체에서 사전 고정한 후보와 위험 계약이 통과했다는 사실로 제한한다.

## Training support와 label 분리

| Training variant | Sampled units | Expert disagreement | Geometry invalid | Observation damaged | Geometry valid이지만 damaged |
|---|---:|---:|---:|---:|---:|
| Original | 74,995 | 2,477 | 9,279 | 4,489 | 2,519 |
| Past probability patch only | 74,995 | 2,462 | 9,279 | 10,468 | 7,644 |
| Past roll 13 | 74,995 | 1,949 | 68,358 | 74,995 | 6,637 |

Original sampled disagreement를 가진 roots는 188개다. 이는 2,477 disagreement pixels를 2,477 독립 연구 사례로 세지 않는다는 뜻이다. 세 variants의 current feature와 target은 동일하게 유지했다. Probability-only 손상은 geometry labels를 그대로 유지하면서 damage를 늘렸으므로 두 개념이 동일하지 않음을 구현으로 분리했다.

선택 확률과 inverse-probability weights는 실제 저장값을 재계산해 일치 여부를 확인했다. 다만 enrichment 자체의 효과를 random-sampling 대조군으로 분리하지 않았으므로, 최종 성능 개선을 root enrichment만의 성과로 주장하지 않는다. 표본설계의 명료성과 훈련 지원의 증가는 확인했지만 최적 sampler나 unbiased trained model을 입증한 것은 아니다.

## Region 단계

Development prerequisite는 통과했다. Best residual − best simple = 0.00053808이고, 전체 finite action-menu의 label-aware oracle까지 남은 F1 headroom = 0.00120293이다. 충분한 edited roots 조건도 통과했다.

Region algorithm은 NOT EVALUATED다. 이번 fixed protocol은 이 결과가 나와도 별도의 frozen region experiment를 요구하도록 정했다. 현재 결과를 region-F1 최적화 성과로 바꾸지 않는다. 후속 연구는 observation-only region proposal, 동일 proposal을 쓰는 simple controls와 whole-root risk를 명시한 뒤 수행해야 한다.

## 최종 QA

| 검증 | 결과 |
|---|---|
| 원래 feature API가 annotation 입력 거부 | PASS |
| Past variants에서 current features 보존 | PASS |
| Geometry와 probability damage 분리 | PASS |
| 모든 family의 동일 threshold grid | PASS |
| Code, protocol, model, selection, guard, predictions freeze chain | PASS |
| 2,400 root-policy records의 saved-mask 재계산 | PASS, 최대 수치 차이 0 |
| Root summary 재계산 | PASS, 차이 0 |
| 3,000-root guard mean과 bound 재계산 | PASS, 차이 0 |
| 실제 inclusion-probability weights 재계산 | PASS, 차이 0 |
| Selected inference fast path와 full predictor 일치 | PASS |
| 여러 training seeds의 안정성 | NOT VERIFIED |
| 실제 영상/native backbone | NOT VERIFIED |
| 신규 알고리즘 참신성 | NOT VERIFIED |

최초 실행의 결과와 code freeze를 그대로 보존했다. 이번 main run에는 학습 또는 test 이후의 코드·방법 수정이 없었다. QA의 PASS는 범위가 제한된 소프트웨어·수치 검증 결과이며 후속 real-data 성능이나 독창성을 보장하지 않는다.
