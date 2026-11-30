# v0.9 최종 QA와 교정 이력

## 1. 검수 결론

네 프로젝트의 구현, 저장 자료와 계산의 정합성 검수를 완료했다. 본실험 검수 외에 별도 검사에서 source 및 raw artifacts를 재검토했다. 이는 이번 작업 내의 독립적인 계산·논리 검토이며 외부 학술 peer review가 아니다.

| 프로젝트 | 구현 및 계산 | 독립 추가 검수 범위 | 과학적 결론 |
|---|---|---|---|
| Physical-Causal | PASS, 31항목 | 23개 확인 항목, profile trace·저장 예측·bootstrap upper·gate 재계산 | Factual pilot advantage PASS, IIT NO_GO |
| MAPSCALE | PASS | 전체 replay에 더해 8개 factorial roots의 1,440 targets·128 prediction tables, region roots 5개의 2,251 choices, 전체 dev/test 평균 대조 | 고정 혼합의 평균 개선, 조건별 손실. Region gate FAIL |
| PrePlan | PASS | 동점 가중치의 독립 재구성, control multisets, 12개 paired 비교, transport MSE, freeze 순서 | Utility advance FAIL, training-only transport PASS |
| TwinResolve | PASS | 39개 확인 항목, labels·7,296 scores·2,640 routes·추가120 poisoning·full15 cost frontier | Historical exploratory, 기존 기준선 KEEP |

QA PASS는 연구 효과나 실제 deployment 성공을 의미하지 않는다. FAIL인 scientific gate를 성공한 구현 검수로 대체하지 않았다.

## 2. 공통 보존·통계·범위 검수

| 검수 대상 | 결과 | 실제 근거와 한계 |
|---|---|---|
| v0.8 전체 내용 보존 | PASS | 사전 manifest의 1,452개 파일, 669,511,882 bytes hash 동일. 추가·삭제·변경 없음 |
| 새 protocol과 source 동결 | PASS | 각 branch의 freeze 및 source hash. 외부 사전등록은 아님 |
| Test 이후 방법 선택 보존 | PASS | Development 또는 guard의 선택 snapshot과 최종 선택 일치 |
| Root 단위 표본 계산 | PASS | Cells·conditions·checkpoint 수로 독립 표본 수를 늘리지 않음 |
| 실제 fit·실패·추가 계산 기록 | PASS | 모델 fit과 gradient, constant rule, 추가 replay를 구분 |
| Raw metric 및 단위 | PASS | A, m, F1 pp, %, risk-difference pp, session/panel 단위 구분 |
| 독립 fresh 자료 주장 | PASS 범위 한정 | Physical/MAP/PrePlan은 각 manifest에서 이전 seeds 제외. Twin은 새 roots 0으로 명시 |
| Joint 95% coverage 전역 주장 | NOT VERIFIED | 프로젝트별 family와 conditional bootstrap 범위를 넘어 합산하지 않음 |
| 새로운 final training draw의 불확실성 | NOT VERIFIED | 현재의 고정 모델/학습 자료 조건을 넘어서는 통계 보장 없음 |
| Real-world·production 성능 | NOT VERIFIED | 현재 bounded synthetic 또는 historical bank 범위 |
| 알고리즘 학술적 참신성 | NOT VERIFIED | 새 구현을 논문상 새로운 원리로 단정하지 않음 |

Baseline hash 검수는 `verification/FINAL_BASELINE_QA.json`에 있다. 각 파일의 bytes와 SHA-256 및 원래 수정 시각은 최종 `DELIVERY_MANIFEST.json`에 포함한다. Hash는 내용 보존의 검사이며 단독으로 실행 시점이나 외부 사전등록을 증명하지 않는다.

## 3. 실제 발견·교정한 항목

### 3.1 Twin 최초 실행의 feature contract

첫 단계에는 16개 query candidates가 있으나 기존 두 번째 단계용 helper는 14개 remaining candidates를 받는다. 첫 실행은 이 shape 계약에서 중단됐다. 신규 label, fit, development 및 test 평가가 시작되기 전이었다.

첫 단계의 16개 예측에 동일한 여섯 summary 정의를 적용하는 함수를 명시적으로 추가했다. 기존 v0.8 helper와 기존 continuation 정책은 수정하지 않았다. 수정 후 input 계약 검사를 거쳐 code와 protocol을 다시 동결하고 본실험을 실행했다.

- 최초 실패 시 신규 fit: 0.
- 최초 실패 시 신규 roots: 0.
- 최초 source, verifier, protocol, log: `twinresolve/attempts/attempt_01_initial_feature_contract/`.
- 교정 기록: `twinresolve/CORRECTION_LEDGER.json`.

### 3.2 Physical 최종 metadata의 단계 상태

최종 decision object에 development 단계의 `PENDING_CALIBRATION` text가 상속돼 있었다. Calibration gate booleans와 최종 선택·판정 필드는 이미 올바르게 계산돼 있었다. 최종 result의 표시용 status만 factual `PASS_MINIMUM_RESEARCH_GATE`, IIT `NO_GO`로 정리했다.

수치, 모델, 예측, protocol, 사전 선택, experiment source는 바꾸지 않았다. Calibration 전 및 test 전 snapshot도 그대로 보존했다. `native/decision_before_test.json`의 상속된 text status는 수정하지 않았으며, 그 snapshot에서는 `calibration_minimum_gate_pass`와 `profiled_calibration_advantage_pass`를 실제 판단 필드로 읽어야 한다. 최종 판단은 최종 result의 `native.final_decisions`를 따른다.

- 교정 전 result: `physical_causal/results/initial_results_before_metadata_correction.json`.
- 최초 보고서: `physical_causal/RESULTS_FIRST_DRAFT_KO.md`.
- 최종 보고서: `physical_causal/RESULTS_KO.md`.
- 영향 범위와 전후 hash: `physical_causal/CORRECTION_LEDGER.json`.

보고서에는 IIT의 calibration 실패, 같은 alpha에서 더 많이 사용한 identity budget, 동일 achieved-identity 또는 불변 causal direction이 확인되지 않았다는 설명을 보완했다. 이는 성과의 해석 범위를 바로잡는 수정이다.

### 3.3 통합 보고서의 원문 참고문헌과 표시

외부 원문 확인에서 Makelov et al.의 ICLR 2024 논문 제목을 정확한 제목으로 교정했다. 또한 근거 파일의 wildcard 표기를 일반 설명으로 바꿔 불필요한 별표가 본문에 남지 않게 했다. 연구 수치나 판단은 바꾸지 않았다.

- 최초 통합 보고서: `DEVELOPMENT_REPORT_FIRST_DRAFT_KO.md`.
- 최종 통합 보고서: `DEVELOPMENT_REPORT_KO.md`.
- 통합 교정 이력: `verification/INTEGRATED_CORRECTION_LEDGER.json`.

최초본은 검토 이력을 위한 보존본이다. 근거와 해석이 보완된 최종본과 구분해 제공한다.

## 4. 결과를 바꾸지 않은 추가 검토

### MAP compatibility 및 실제 관측 경로 비용

과거 finite target 32,328개가 그대로이고 기존 feature tables 720개와 frozen learner outputs 480개가 재현되는지 확인했다. 명시적인 empty-GT 규칙을 적용하면 과거 72개 NaN이 finite가 되는 것도 별도로 확인했다. 과거 파일을 덮어쓰거나 이 검사를 새로운 science sample로 합산하지 않았다.

비용 측정은 기존 test roots 0∼4의 네 조건에서 수행했다. 새 roots·fit·policy 선택은 0이다. 전체 관측 경로를 fallback과 비교하고, 두 policy의 40개 output masks를 저장 결과와 대조했다. Upstream registration, I/O, 데이터 생성 비용은 제외한 범위를 명시했다.

### Twin full15-policy 비교군 복원

새 run의 8개 policy만으로 계산한 비용 frontier가 강한 기존 대조군을 빠뜨리지 않도록 별도 audit에서 전체 v0.8 정책 10개와 새 gate 5개를 함께 비교했다. Legacy exhaustive ridge를 포함한 결과 새 gate는 어느 price에서도 point frontier에 없다.

이 검토는 저장된 결과에 대한 사후 기술통계다. 새로운 fitting·root·selection·확증 검정은 0이다. 기존 8-policy 결과 파일은 덮어쓰지 않고 `COST_COMPARATOR_AUDIT.json`에 전체 비교 결과를 별도로 보존했다.

## 5. 완료 조건과 남은 NOT VERIFIED

승인된 방향의 구현, 제한된 초기 실험, 전 arm 비교, raw/model 보존, 실패·교정 이력, 독립 계산 검수와 통합 분석을 완료했다. 추가 실험으로 결과를 좋게 만들기 위해 기존 test에 다시 맞추지 않았다.

다음은 이번 산출물에서 확인한 것으로 표시하지 않는다.

- Physical의 matched achieved-identity 우위, causal identification, external risk gate 효과.
- MAP의 실제 비디오 일반화, 모든 조건의 우위, 실측 production throughput.
- PrePlan의 policy utility advance, population relative-risk nonincrease, final-weight retraining influence.
- Twin의 fresh confirmation, 실측 acquisition cost 절감, 강한 기존 정책 대비 일반적 우위.
- 모든 프로젝트의 학술적 독창성, 실제 고객·production 성과, 새로운 검증된 연구 성과.

최종 archive는 code, protocol, models, raw arrays, results, reports, baseline hash snapshot, independent review와 최초본을 포함한다. 원본 v0.8 두 archive는 별도 의존성으로 유지하며 재검수 절차는 `README_KO.md`에 있다.
