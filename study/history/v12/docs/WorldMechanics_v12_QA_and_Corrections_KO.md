# World Mechanics v0.12: 최종 QA와 최초본·수정본 기록

## 1. 최종 판정

구현 및 evidence integrity QA는 네 프로젝트 모두 PASS다. 새 연구 후보의 채택은 모두 보류한다. 구현 오류 없이 계산되었다는 판정과 성과 기준을 충족했다는 판정을 혼동하지 않는다.

| 모듈 | 구현 QA | 실제 재검증 | 채택 상태 |
|---|---|---|---|
| Physical-Causal | PASS | 16개 checks, raw cap·fallback·원시 metric·poison·frozen hash | Native/external 모두 NO_ADVANCE |
| MAPSCALE | PASS | 4,320 condition rows, packed masks·saved feature predictions·gate | NO_ADVANCE_KEEP_V11_AND_REPAIR |
| PrePlan | PASS | 18개 final checks와 별도 training/policy audit | NO_ADVANCE_KEEP_BASELINE |
| TwinResolve | PASS | 목표·query 항등식 8,064건, timed replay 1,440건, branch 36건 | STOP_NO_MATCHED_ADAPTIVE_VALUE |

근거 파일은 각 모듈 FINAL_QA.json 또는 results/INDEPENDENT_QA.json과 verification/INTEGRATED_FINAL_QA.json이다. 최종 검수는 새 후보 재선택을 하지 않았다.

## 2. 최초 오류와 최소 수정

### MAP12-C01: 사전 fixture의 길이

최초본: standalone preflight fixture의 observation 수를 6으로 고정했다. 실제 pair_indices가 이 범위를 벗어나 photo_costs에서 IndexError가 발생했다.

수정본: 길이를 1+max(max(pair) for pair in pair_indices)로 계산했다. 실제 source draw나 model fit 전에 수정했다. 과학적 source, 실험 샘플, 기준, candidate를 변경하지 않았다.

최초본 위치: mapscale/preflight_initial_source/. 수정 기록: mapscale/PREFLIGHT_CORRECTIONS.json. 최종 결과: PREFLIGHT_QA.json PASS.

### MAP12-C02: mixture 추정 대상의 고정

최초본: confirmation mixture가 OOD cells까지 포함할 수 있는 범위였다.

수정본: calibration과 confirmation에서 동일한 8개 ID crossed cells만 mixture에 사용했다. OOD는 별도 4개 조건으로 평가한다. 첫 scientific draw 이전 static review에서 발견하고 protocol과 실행 소스를 고정했다. 이후 결과를 보고 범위를 다시 변경하지 않았다.

최초본 위치: mapscale/preflight_initial_source/. 수정 기록: PREFLIGHT_CORRECTIONS.json. Confirmation family=17, calibration family=13을 검수했다.

### PHY12-Q01: 독립 검수의 JSON 직렬화

최초본: NumPy boolean scalar가 JSON으로 직접 직렬화되지 않아 감사 결과 저장에서 오류가 발생했다. 산술과 inference invariance 계산은 이미 수행된 상태였다.

수정본: NumPy scalar를 Python scalar로 변환하는 JSON default handler를 적용했다. 실험 runner, 학습, prediction, 성과 수치는 변경하지 않았다.

최초본 위치: physical_causal/initial_source/verify_and_report.py 및 verification_initial.log. 수정 기록: physical_causal/CORRECTIONS.json.

### PHY12-Q02: finite-check의 실제 범위

최초본: all_outputs_finite라는 검수 label이 마지막 external prediction array만 검사했다.

수정본: 모든 새 native와 external raw/prediction array를 누적 검사하도록 범위를 일치시켰다. 수치 결과 변경과 추가 학습은 0회다.

근거: physical_causal/CORRECTIONS.json, FINAL_QA.json. 초기 verifier를 보존했다.

### PHY12-M01: response의 유효 표본 수

최초 metadata: legacy bootstrap helper의 n_roots=6400은 입력 array 길이였다.

명확화: response 관련 두 통계의 실제 resampling 대상은 A/B 2560 roots다. 입력 pool 6400과 유효 표본 2560을 별도로 기록했다. 평균과 interval은 처음부터 A/B에 대해 계산되었으므로 수치를 변경하지 않았다.

근거: physical_causal/METADATA_SCOPE_CLARIFICATION.json. 초기 JSON을 유지하고 의미 보완을 별도로 제공했다.

### PRE12-M01: 중단 상태 문자열의 의미

초기 status: STOP_NO_HARD_POLICY_IMPROVEMENT.

명확화: 수치상 progress 개선이 전혀 없다는 뜻이 아니다. 일부 progress는 증가했지만 paired risk·support 조건을 포함한 채택 가능한 개선을 입증하지 못했다는 뜻이다. 원래 문자열을 보존하고 보고서와 CHANGE_LEDGER에 해석을 명시했다.

근거: preplan/CHANGE_LEDGER.json 및 QA_and_Corrections_KO.md. 실험 소스·threshold·결과의 사후 수정은 0회다.

### MAP12-Q03: 다른 작업 폴더에서의 dependency 검증

최초본: verifier가 freeze의 절대 경로 dictionary와 현재 경로 dictionary를 그대로 비교했다. 파일이 같아도 workspace prefix가 달라지면 FAIL이었다.

수정본: 기록된 workspace prefix만 정규화하고 정확한 상대 경로 집합과 SHA256을 비교한다. 별도의 임시 workspace에 연결한 실제 23개 dependency bytes를 읽고, hash 변경·상대 경로 변경·prefix 이탈을 모두 거부하는지 확인했다. Scientific runtime, protocol, model, raw 결과는 변경하지 않았다. 최초 verifier·QA·결과 문서는 mapscale/initial_versions/ 폴더의 before_portability 접두 파일에 보존했다.

근거: mapscale/DEPENDENCY_PATH_SCHEMA.json, PORTABILITY_QA.json, CORRECTION_LEDGER.json. 전체 saved-array audit도 수정 verifier로 다시 확인했다.

### 통합 문서의 전달 전 검토

최초 문서의 PrePlan training audit 경로를 실제 results/dev_0, dev_1, dev_2 경로로 고쳤고 final checks 개수를 17에서 18로 정정했다. Twin C++ source 위치, 모듈별 환경 근거 위치, fresh reproduction에 복사할 파일 범위를 정확하게 보완했다. 수치 성과와 채택 판정은 바뀌지 않았다.

최초 통합 보고서·QA·README는 docs/initial_before_delivery_review/에 보존했다. 문서 수정 내역은 verification/DOCUMENT_REVIEW_CORRECTIONS.json에 있다.

### TwinResolve

동결 이후 실행 코드 수정, 과학적 오류 교정, candidate 변경은 0회다. run.py와 run_initial.py의 SHA256은 동일하다. CHANGE_LEDGER.json은 빈 목록으로 유지한다.

## 3. 결과를 보고 바꾸지 않은 항목

- Native의 weighted α=0.1과 identity matching을 유지했다. Output interpolation 비교가 실패해도 comparator나 margin을 완화하지 않았다.
- External tail 한도 0.5 pp를 유지했다. 관측 upper 0.536751 pp를 반올림해 통과 처리하지 않았다.
- MAPSCALE primary invariant18을 유지했다. Full19의 성과가 좋아 보여도 primary로 바꾸지 않았다. Clean 손상과 OOD 무개선을 그대로 남겼다.
- PrePlan의 새 unsafe 0 및 changed-support headroom 조건을 유지했다. Soft constraint 통과를 hard safety 통과로 바꾸지 않았다.
- TwinResolve의 always no-query 비교군을 유지했다. Teacher 대비 개선만으로 채택하지 않았다. Structural bound의 certified exit가 0인 사실도 보존했다.

## 4. 기존 자료 보존

verification/FROZEN_BASELINE_BEFORE.json과 FROZEN_BASELINE_FINAL_QA.json을 대조했다. 4,974개 파일, 2,086,085,561 bytes의 hash와 크기가 모두 일치했다. Missing=0, mismatched=0, added=0이다. 기존 실험의 결과·metric·dataset·비교군·논문 상태는 수정하지 않았다.

## 5. 재현 자료와 검증의 범위

새 코드·모델·raw arrays·frozen protocol·최초본·수정 기록을 세 개의 v12 archive에 나눠 제공한다. 기존 dependency는 기존 일곱 archive의 정확한 ID와 복원 위치로 연결한다. 새 package 하나만으로 standalone 실행된다는 주장은 하지 않는다.

기존 dependency metadata의 존재와 byte 수를 확인했다. 기존 archive를 이번에 다시 내려받아 전부 새로 추출하지는 않았다. Local baseline은 전체 hash로 검증했다. 세 전달 archive의 CRC와 파일 partition 결과는 Delivery_Integrity JSON에 따로 기록한다.

이 검수는 문헌상 참신성, 실제 운영 효과, population risk 보장, GPU/production latency, nonconvex global optimum을 PASS 처리하지 않는다. 해당 항목은 NOT VERIFIED다.
