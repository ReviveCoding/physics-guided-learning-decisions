# World Mechanics v0.11: 최종 검수와 최초본·정정 기록

작성일: 2026-11-26, America/New_York 기준.

## 1. 최종 판정의 의미

실행된 실험의 수치 재계산과 원본 보존 검수는 통과했다. Physical-Causal의 두 표시상 문제는 원래 결과 JSON을 보존한 상태에서 정확한 해석을 별도로 기록했다. 검수 통과가 모든 제안 방법의 성능 개선을 뜻하지 않는다.

| 경로 | 실제 도달 단계 | 연구 판정 | 후속 처리 |
|---|---|---|---|
| Physical external root-aware policy | Confirmation | FAIL | 기존 기준선 유지 |
| Physical native factual | Confirmation | PASS, 선택 checkpoint의 평균·command별 연구 기준 | 제한된 연구 결과로 보존 |
| Physical native IIT | Calibration | FAIL | Confirmation 채택 평가를 진행하지 않음 |
| MAPSCALE cheap router | Confirmation | PASS, synthetic postprocessor 연구 기준 | 해당 범위의 개선 결과로 보존 |
| PrePlan decision residual head | Development | FAIL | 후속 factor study와 confirmation 중단 |
| TwinResolve observable value probes | Development | FAIL | 새 stage0 fit, calibration, confirmation 중단 |

Primary 근거는 각 디렉터리의 동결 protocol, 저장 배열, 모델, 결과 JSON이다. 실험 후 설명을 보완하는 문서와 재검산 코드는 모델 선택이나 threshold를 변경하지 않았다.

## 2. 검수 결과와 범위

| 검수 | 결과 | 실제 확인한 내용 | 확인 범위의 제한 |
|---|---|---|---|
| 복구 원본 전역 해시 | PASS | v08/v09/v10 파일 4,006개 SHA256 대조 | 새 방법의 과학적 우위를 검증하는 항목은 아님 |
| Physical 자체 QA | PASS, 33개 | Soft/hard policy, paired-root 비용, tail, native endpoint | 구현에 정의된 연구 기준 |
| Physical 별도 검수 | PASS_WITH_PRESENTATION_CLARIFICATIONS, 144개 | 원시 예측에서 tail·response·MSE, native endpoint를 별도 식으로 재계산; 최대 오차 2.082e-16 | 20-cell 동시 bootstrap inflation은 독립 재계산하지 않음. 해당 20개 point는 대조함 |
| MAPSCALE 자체 QA | PASS, 종합 항목 포함 19개 | F1 17,360개, feature 배열 1,880개, learned mask 2,320개, 32개 raw/repair oracle 조합 | 모델과 source를 고정한 검수 |
| MAPSCALE 별도 검수 | PASS, 38개 | 확인 F1 3,200개, hard route mask 1,600개, 8개 primary interval, Main 400개 mask 동일성, 비용 576 records의 집계 | Feature 모델을 재학습하거나 timing 실행을 반복하지 않음 |
| PrePlan 자체 QA | PASS, 17개 | 64,512 policy-root rows의 lower/action/metric 재현, lower 최대 오차 0 | H-label poison은 replica당 한 fold; 전체 네 fold poison이라고 주장하지 않음 |
| PrePlan 별도 주 결과 검산 | PASS | 저장된 세 replica eval 배열에서 progress, action 변화, unsafe 수 재계산 | 전체 quantile·모델 fitting을 재수행하지 않음 |
| TwinResolve 별도 검수 | PASS, 113개 | 320 roots, 108 cached blocks, 17,280 checkpoint-root plan records, 18개 probe 비교와 root bootstrap 재현 | Cached rows를 독립 표본으로 세지 않음; source simulation을 새로 실행하지 않음 |
| 패키지 무결성 | 전달 무결성 JSON 참조 | 파일 SHA256, 세 ZIP의 partition, ZIP CRC | 업로드 영수증과 함께 최종 산출물로 제공 |

근거 위치:

- `verification/FROZEN_BASELINE_QA.json`
- `verification/FROZEN_BASELINE_FINAL_QA.json`
- `verification/PHYSICAL_PEER_REVIEW.json`
- `verification/MAPSCALE_PEER_REVIEW.json`
- `verification/PREPLAN_PRIMARY_SUMMARY.json`
- `physical_causal/QA.json`
- `mapscale/QA.json`
- `preplan/QA.json`
- `twinresolve/QA_PEER.json`

Twin의 future full mean과 두 half mean의 최대 오차는 5.3291e-15이며 저장된 plan outcome의 재계산 오차는 0이다. Postquery feature poison은 fit/development의 처음·마지막 root, checkpoint, price를 조합한 24개 표본 사례를 검사했다. 이를 전체 320개 root의 exhaustive poison 검사로 확대하지 않는다.

## 3. 최초본과 정정본

### 3.1 Physical IIT status

최초 원문은 `physical_causal/results.json` 및 `native/results.json`에 그대로 보존했다.

```text
NO_DEVELOPMENT_SELECTION
```

정확한 해석:

```text
NO_CONFIRMATION_ADOPTION_AFTER_CALIBRATION_FAIL
```

Development에서 checkpoint 97, configured subspace, alpha 0.1625를 선택했다. Calibration의 command 24 identity upper가 0.1064365664 A로 허용 0.1 A를 초과했다. 따라서 개발 선택이 없었던 것이 아니라 calibration에서 탈락한 것이다. Generic helper가 eligibility가 false인 원인을 status 문구에 충분히 구분하지 못했다.

공유 confirmation array에는 동일 생성 루틴이 계산한 IIT의 사용하지 않은 frozen prediction이 포함되어 있다. 이 존재를 IIT confirmation 채택 평가가 수행되었다는 뜻으로 해석하지 않는다. 코드, 배열, threshold, 실제 연구 판정은 변경하지 않았다.

정정 기록: `physical_causal/PRESENTATION_CORRECTIONS.json`, `physical_causal/CHANGE_LEDGER.json`, `verification/PHYSICAL_PEER_REVIEW.json`.

### 3.2 Physical response의 유효 표본 수

최초 metadata:

```text
response_interval.n_roots = 6400
```

정확한 구분:

```text
전체 confirmation source cohort: 6400 roots
A/B response statistic 및 bootstrap: 1280 A + 1280 B = 2560 roots
MSE 및 root tail: 6400 roots
각 cell: 1280 roots
```

6,400은 helper에 전달된 전체 cohort 길이다. Response 식은 A/B의 root만 사용한다. 독립 검수는 실제 response 식과 bootstrap을 재현했으며 수치 오류를 발견하지 않았다. 원래 JSON을 덮어쓰지 않고 통합 보고서에 endpoint별 유효 N을 명시했다.

근거: `verification/PHYSICAL_PEER_REVIEW.json`의 `presentation_findings`, `RESPONSE_EFFECTIVE_N`.

### 3.3 PrePlan의 실험 전 인공 QA 표본 수정

최초 인공 gradient 검사:

```python
n = 24
fit = np.arange(8)
cal = np.arange(8, 16)
dev = np.arange(16, 24)
```

수정된 인공 검사:

```python
n = 60
fit = np.arange(20)
cal = np.arange(20, 40)
dev = np.arange(40, 60)
```

정확한 0.9 finite-sample quantile의 rank가 calibration 8개 표본의 범위를 넘는 문제가 있었다. 인공 fit/cal/dev를 각각 8개에서 20개로 늘려 수학 검사만 수정했다. 실제 source draw 0회, model fit 0회인 시점의 수정이며 실제 과학적 protocol의 training/calibration/development 크기는 변경하지 않았다.

최초 코드: `preplan/preflight_initial_source/`.

본실험 동결 코드: `preplan/initial_source/`.

정정 기록: `preplan/PREFLIGHT_CORRECTIONS.json`. 결과를 본 뒤의 source 변경은 `preplan/CHANGE_LEDGER.json`에서 0건이다.

### 3.4 MAPSCALE 최초 보고서와 검수 완료 보고서

최초 보고서 전체는 `mapscale/RESULTS_FIRST_DRAFT_KO.md`에 보존했다. 다음 최초 문구는 검수 전 상태를 정확히 나타낸다.

```text
독립 재검산 전 초안: QA NOT VERIFIED.
```

실제 검수 완료 후의 보고서에는 PASS 항목과 재계산 수를 추가했다. 동시에 다음 두 해석을 명시했다.

1. Main의 mask 동일성은 confirmation 100 roots × 4 conditions, 총 400 root-condition views에서 관찰한 결과다. 미래 모집단의 zero harm 보장이 아니다.
2. Stress의 최종 cheap F1은 0.426916~0.430349다. +22~24pp 개선은 약 0.19~0.20이던 repair 실패를 약 0.43으로 회복한 것이다.

과학적 코드, 모델, threshold, 데이터, primary gate, 실험 결과 수치는 변경하지 않았다. 현재 보고서와 최초 보고서를 함께 제공한다.

정정 기록: `mapscale/CHANGE_LEDGER.json`.

### 3.5 TwinResolve 사후 진단의 추가

최초 scientific result에는 같은 future로 선택·평가한 hindsight oracle과 한 방향의 split-future 진단이 있다. 한 방향 split의 절대 평균은 full-future 절대 baseline과 직접 비교할 수 없으므로, 같은 half에서 baseline과 짝지은 양방향 cross-half 진단을 별도 파일로 추가했다.

각 development root의 16개 future draws를 8/8로 나누고, 첫 half의 선택을 둘째 half에서 평가하는 방향과 그 역방향을 평균했다. 같은 eval half의 고정 정책과 차이를 계산했다. 추가 draw, model fit, threshold 변경은 없다.

기존 결과는 유지했다. 추가 결과는 `twinresolve/results/POSTHOC_FUTURE_NOISE_DIAGNOSTIC.json`이다. 이 진단도 미래 정보를 필요로 하므로 실행 가능한 관측 gate의 성과가 아니다. 모델 선택에 사용하지 않았으며 개발 STOP을 변경하지 않았다.

### 3.6 재현 안내서의 source 목록 검수

최초 안내서의 PrePlan 최소 복사 목록은 `run.py`, `method.py`, `protocol.json`이었다. 전달 전 실제 runner를 대조한 결과 `verify.py`도 동결 해시 계산에 필요하므로 목록에 추가했다. 실행 source나 결과를 변경한 것은 아니다. 최초 안내서 전체는 `docs/initial_versions/Reproduction_README_KO.md`에 보존했다.

## 4. 표본·단위·다중 비교 검수

전체 source root 25,368개는 서로 다른 프로젝트와 자료 역할의 장부 합계다. 하나의 통계적 N으로 pooling하지 않는다.

| 프로젝트 | 사용할 독립 단위 | 독립 N에 추가하지 않는 것 |
|---|---|---|
| Physical | Source root | 두 paired worlds, checkpoint, command, representation |
| MAPSCALE | Source root | 5개 frame pair, appearance, reference perturbation, 8개 condition views |
| PrePlan | Source root, replica별 별도 평가 | 같은 root의 3 agent tracks, 4 actions, 4 ensemble components |
| TwinResolve | Source root | 3 checkpoints, future draws, 8 vehicles, cache 복사, plan records |

Physical external tail의 확인 상한 0.594820pp는 허용 0.5pp를 넘었다. 이를 상대 개선율 %로 바꾸지 않았다. MAPSCALE F1 차이는 0~1 척도의 차이에 100을 곱한 pp이다. PrePlan progress는 m이며, Twin의 price 5는 objective weight다. 달러 또는 query cost 5로 해석하지 않는다.

MAPSCALE의 root bootstrap과 Physical native family endpoint는 고정 source/model 조건의 근사 추론이다. Twin의 probe 기준은 탐색적 개발 선택 기준이며 confirmation 결과가 아니다. 표본의 실제 mask 동일성, 관측 unsafe 0건, 평균 identity 통과만으로 모집단 위험 제약을 보장하지 않는다.

## 5. 실행되지 않았거나 검증되지 않은 사항

| 항목 | 상태 | 이유 |
|---|---|---|
| Physical IIT confirmation adoption | NOT RUN | Calibration 탈락 |
| PrePlan 후속 factor/confirmation | NOT RUN | 세 development replicas 모두 progress 기준 실패 |
| Twin 새 stage0 fitting/calibration/confirmation | NOT RUN | 18개 probe-arm/condition 모두 개발 상한 기준 실패 |
| MAP learned router가 단순 deterministic rule보다 우월한지 | NOT VERIFIED | 해당 matched ablation 미실행 |
| Physical representation/subspace 신규 학습 | NOT RUN | 기존 frozen checkpoint·direction 사용 |
| Native command 16/24의 전체 학습 이력상 미관측 여부 | 미관측 주장 불가 | 현재 선택 단계에서는 제외되지만 과거 adapter training에는 포함 |
| Native orthogonal control의 semantic nuisance 여부 | NOT VERIFIED | Rank-2 orthogonal 구조 대조이며 의미론적 nuisance의 검증은 아님 |
| Native 개별 root identity 제약 | 통과 주장 불가 | Factual mean 0.038780 A, CVaR90 0.148271 A; 27/256 root mean이 0.1 A 초과 |
| Real video/sensor transfer, 배포 성능 | NOT VERIFIED | 현재 synthetic/frozen-model 실험 범위 |
| 학술적 최초성, causal uniqueness | NOT VERIFIED | 구현·효과 실험만으로 입증되지 않음 |

Physical factual에서는 83/256 identity roots가 world-command 중 하나 이상에서 0.1 A를 넘었다. 평균·command별 연구 gate와 개별 root의 모든 개입 제약 충족은 구분한다.

## 6. 원본 보존 및 변경 승인

기존 v08/v09/v10 source, 모델, 결과 파일은 수정하지 않았다. 본실험 전에 고정한 source와 protocol, 각 최초 코드, 실패 결과, 사용하지 않은 예측, 검수 기록을 보존했다. 결과를 확인한 뒤 실패한 경로를 성공시키기 위한 반복 실행은 하지 않았다.

PHT LSTM RUL, Probabilistic/ABC Bounding-Box, 산업 경력 성과를 변경하거나 이번 synthetic 결과와 혼합하지 않았다.

최초본과 현재 보고서의 선택 가능성을 보존하기 위해 원래 문서를 삭제하지 않았다. 정정 문서는 원래 숫자를 재작성하는 대신 원문 위치와 수정 이유를 연결한다.

## 7. 근거 문헌

아래 문헌은 설계 배경이다. 이론적 보장은 각 논문의 가정에 따라 해석해야 하며 본 실험이 자동으로 그 보장을 충족한다고 주장하지 않는다.

- [Learn then Test](https://arxiv.org/abs/2110.01052)
- [End-to-End Conformal Calibration for Optimization Under Uncertainty](https://arxiv.org/abs/2409.20534)
- [Mastering Multiple-Expert Routing](https://proceedings.mlr.press/v267/mao25c.html)
- [Selecting Computations: Theory and Applications](https://arxiv.org/abs/1207.5879)
- [On the Identifiability of Causal Abstractions](https://proceedings.mlr.press/v258/li25g.html)
