# v0.14 최종 QA, 최초본과 정정 내역

작성일: 2026-11-27

## 1. 최종 판단

구현·데이터·산술·보존 QA는 PASS이며, 새 primary의 기존 과학적 채택 기준은 네 프로젝트 모두 미통과다. 코드가 정확히 실행된 사실과 정책을 교체할 실증 근거는 별도의 판단으로 기록한다. 기존 baseline을 유지한다.

| 검수 항목 | 결과 | 직접 근거 |
|---|---|---|
| 기존 v08–v13 파일 보존 | PASS | BASELINE_FINAL_QA.json:6,651 files,2,645,582,741 bytes, 변경·누락·추가0 |
| 새 데이터 전 protocol/source 동결 | PASS | 모듈별 freeze/protocol과 events/manifest |
| 새 source의 역할 구분·과거 seed/ID 중복 검사 | PASS | 각 모듈 QA와 데이터 manifest |
| 고정된 원래 predictor/forecaster 보존 | PASS | 원래 모델 신규 fit0, dependency hash |
| 원래 채택 gate 유지 | PASS | 원래 비교군과 보호 기준, 실패 시 중단/진단 규칙 |
| 결과를 본 뒤 primary 교체 | 없음 | 각 selection 기록 |
| 새 primary의 전체 채택 기준 | FAIL | 네 프로젝트의 결과 및 단계별 gate |
| Physical 산술·local inference·cap·rank2 | PASS | physical_causal/QA.json |
| MAPSCALE 500 roots의 점수와 exact F1 | PASS | mapscale/QA.json |
| PrePlan의 split·gradient·cap·quantile·paired transition | PASS | preplan/QA.json 및 PREFLIGHT_QA.json |
| Twin의 OOF·비용·root bootstrap·실제 branch | PASS | twinresolve/CROSS_REVIEW.json |
| 원래 이력서/실제 데이터 성과 수정 | 없음 | 이번 작업은 연구 확장만 수행 |
| 실제 데이터로의 이전 성능 | NOT VERIFIED | 새로운 real-data 평가를 수행하지 않음 |
| 상용 배포·고객 검증 | NOT VERIFIED | 실제 배포나 고객 실험을 수행하지 않음 |
| 원천 알고리즘의 학술적 novelty | NOT VERIFIED | 선행 연구를 검토했고 우선권을 주장하지 않음 |
| 전체 반복 연구 과정의 통계 보장 | NOT VERIFIED | 단계별 고정 모델 근사 검증 범위만 보고 |

## 2. 독립 검증의 깊이

### Physical-Causal-Intervention

Representation과 Output의 저장 예측에서 MAE, response, MSE, tail, cell 지표를 다시 계산했다. 전체 산술 최대 오차는1.78e-15다. Saved-model 재생, truth/metadata 오염, 다른 local history 재배열, rank2 orthonormality, raw 0.2 A cap, shape 비악화, 제약값과 source/protocol 시간 순서를 확인했다.

별도 NumPy 산술로 native5개 정책과 Output8개 정책의 confirmation 수치를 다시 계산했다. 별도 재계산 최대 오차는4.44e-16이며 source draw와 fit는0이다. 근거는 `verification/ROOT_INDEPENDENT_REVIEW.json`이다.

### MAPSCALE-RepairSelect

모듈 verifier는 새500개 source, 종속 조건행7,640개, score 배열16,200개, 선택 정책 지표27,000건을 재계산했다. Metric과 예측 오차는0이다. Feature225개는 관측 context190, action code15, 관측 output 요약20으로 구성된다. 추론 중 label accessor를 호출하지 않으며 등록되지 않은 target/group 등의 입력은 계약에 따라 거부한다.

다른 프로젝트 검수자는 별도로 선택/F1 23,600건, 실제 mask F1 1,152건, score 재예측72개, aggregate mean588개, root bootstrap 구간64개, 같은 margin contrast1,000개를 확인했다. 재계산 오차는0이고 기존 source·model·result는 수정하지 않았다. 근거는 `verification/MAPSCALE_CROSS_REVIEW.json`이다.

### PrePlan-Boundary

279개의 paired comparison을 재계산했고 저장 모델을192개 roots에서 재생해 오차0을 확인했다. Objective finite-difference 최대 오차는 약2.04e-10, risk-constraint gradient 오차는7.74e-11이다. 세 matched arm의 split, scaler, optimizer budget, cap, risk ceiling과 iterate 선택 규칙을 확인했다. D=0 처리와 unsafe/anchor 항의 불변성도 확인했다.

기존 dependency646개와 frozen source hash가 유지됐다. Outer calibration은 모델 학습과 training inner quantile 계산에서 제외했다. 별도 raw-array 검산에서도 세 replica의 action, progress, unsafe와 주요 paired 비교가 일치했다.

### TwinResolve-ValueRoute

다른 프로젝트 검수자가 raw future에서 score, J+cQ/8의 단일 비용 부과, D1=B D0, oracle 범위, root별 checkpoint 평균 후 bootstrap을 다시 계산했다. Manual Ridge/guard 점수, OOF multiplier 선택, held-root 제외, final-bag scaler와 source hash를 독립 확인했다. 산술 오차는0이다.

Main 실행의96개 timing branch와 별도 검수의90개 development/calibration branch가 저장 view/action/query-row와 일치했다. 실제 추론은 요청한 checkpoint head와 선택한 행동만 실행한다. Query-model 행과 실제 관측 구매, outer head 출력과 stage1 regressor 실행을 따로 기록한다.

OOF 모델 가중치는 저장하지 않았다. OOF 점수, fold ID, bootstrap root index와 코드 구조는 확인했지만 모든 fold 학습을 재실행한 검증이라고 주장하지 않는다. 검수 중 fit는0이다.

## 3. 처음 작성한 내용과 최종 수정의 비교

수정 전 파일과 오류 기록을 삭제하지 않았다. 아래 수정은 실험 성과를 바꾸는 재학습·재선택이 아니며, 실행 전에 발견한 구현 초안 오류 또는 검수·설명의 정확성 보완이다.

| 항목 | 최초 내용/동작 | 최종 내용/동작 | 성과·정책 영향 | 보존 위치 |
|---|---|---|---|---|
| Physical Output 제목 | hard decision을 직접 학습 | action별 비용으로 hard decision을 구성 | 숫자/모델/protocol 변경0 | RESULTS_KO_initial.md, REPORT_WORDING_CORRECTION.json |
| Physical response 표본 metadata | 공통 helper의 n_roots=6400 | 총 source N6400과 response 유효 N2560 구분 | Point/CI/threshold 불변 | METADATA_SCOPE_CLARIFICATION.json, 원본 results |
| MAPSCALE 실행 전 초안 | mean_gate 반환형을 잘못 풀던 호출 | 실제 반환형에 맞춰 수정 후 protocol 동결 | 동결 후 source/model/result 불변 | initial_drafts/run_initial_draft.py, CORRECTIONS.json |
| MAPSCALE QA 기대치 | 추가 hidden key를 무시할 것으로 가정 | 실제 관측 입력 계약의 정확한 거부를 검증 | Main source/model/result 변경0 | initial_drafts/qa의 첫 verifier와 오류 로그 |
| MAPSCALE OOD 설명 | 처음 보는 periodic OOD | v13에서 본 regime, v14 fitting/tuning/calibration에서 제외한 fresh roots | 평가값 불변 | initial_drafts/documentation, CORRECTION_LEDGER.json |
| MAPSCALE dedup 해석 | 중복/weight 효과 중심 설명 | 행 수와 min_samples_leaf 영향도 포함한 학습 절차 차이 | Main source/model/result 변경0 | 수정 전 README/RESULTS와 ledger |
| PrePlan training eligibility | 최초 결과 보고서의 eligibility 설명이 제한적 | R1 ordinary zero fallback, training eligibility가 positive gain을 보장하지 않음 명시 | 수치/정책 변경0 | INITIAL_RESULTS_KO.md, REPORT_REVISION_LOG.json |
| PrePlan q 진단 | 결과와 일반 상쇄 원리 중심 설명 | R1 action 차이0, R2 fixed-q의 새 unsafe1을 분리해 해석 | 수치/정책 변경0 | 같은 최초본과 revision log |
| Twin 주요 실험 소스 | run.py/method.py 동결본 | 동결본과 동일 | 실험 후 변경0 | run_initial.py, method_initial.py, protocol hash |

통합 보고서의 최초 사본은 `docs/initial_versions/`에 보존한다. 프로젝트별 첫 설계, 첫 source, 첫 결과 보고서와 정정 로그는 각 모듈 디렉터리에 있다. 최종 권장 설명은 각 `RESULTS_KO.md`와 통합 결과 보고서다.

## 4. 과장하기 쉬운 해석을 별도로 차단한 항목

Physical에서 null 평균 제약은 개별 사례의 최대 손상 보장이 아니다. Oracle은 paired truth를 사용하는 진단이다. A/B response 표본 수를 전체 safety 표본과 혼동하지 않는다.

MAPSCALE에서63개 code는 항상63개 다른 mask가 아니다. 같은 margin 비교와 개발에서 선택된 서로 다른 margin 비교를 구분한다. HGB 회귀를 pairwise/listwise ranking loss라고 부르지 않는다. Raw reference가 있다는 이유로 OOD fallback의 안전성을 보장하지 않는다.

PrePlan에서 standardized 상수 이동의 q 상쇄는 일반 action별 변화에 대한 정리가 아니다. Observed new-unsafe0은 population risk 비증가를 증명하지 않는다. SLSQP success는 전역 최적성이나 positive training gain을 뜻하지 않는다.

Twin에서36-feature 비교는 정보와 capacity를 함께 바꾼다. 고정 alpha여도 correlated feature가 추가되면 유효 regularization 구조도 달라진다. Multiplier0이 선택되어 primary와 bagged policy가 같다. 8개 bag의 편차는 calibrated standard error가 아니다. `feasible_swap_margin`은 단일 context 교체이며 전역 교환 비용이 아니다.

Twin의 alpha.05 lower/upper 쌍은 중앙90% 구간이다. 95% one-sided upper라고 보고하며 two-sided95% CI로 바꾸어 표기하지 않는다. 32-future ex-post oracle은 noisy label에서 최솟값을 고르므로 실제 latent expected-loss oracle보다 낙관적일 수 있다.

모든 추가 진단과 작은 CPU timing은 사전 주요 채택 기준을 대신하지 않는다. 네 모듈의 전체 root 수를 합쳐 하나의 유의성 검정을 만들지 않았다.

## 5. 파일 무결성과 재현

`verification/GLOBAL_QA.json`은 모듈 검수와 독립 교차검수, baseline 보존을 통합한다. `verification/SHA256_MANIFEST.json`은 전달 v14의 byte 수와 hash를 담으며 manifest 자신의 hash는 제외한다. 별도 `WorldMechanics_v14_Delivery_Integrity.json`은 두 archive의 SHA256, 크기, CRC와 합쳐진 member 목록을 확인한 결과다.

원래6,651개 baseline 파일은 변경·누락·추가0으로 확인했다. 새 코드는 기존 폴더에 덮어쓰지 않았고, 완료된 실험 runner는 조용한 덮어쓰기를 차단한다. 재현 명령과 의존 archive의 목록은 `WorldMechanics_v14_Reproduction_README_KO.md`에 있다.
