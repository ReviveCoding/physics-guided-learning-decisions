# World Mechanics v0.15: QA, 오류 및 수정 기록

작성일: 2026-11-27

## 1. 최종 QA

| 항목 | 결과 |
|---|---|
| Integrated checks | 47 / 47 PASS |
| v0.14 archive members와 local dependency bytes | 1,068 files PASS, missing 0, mismatch 0 |
| Physical native confirmation metric replay | PASS |
| Physical external confirmation metric replay | PASS |
| MAPSCALE confirmation condition-F1 replay | PASS, maximum error 0 |
| PrePlan progress/new-unsafe replay | PASS |
| Twin loss/contrast replay | PASS |
| 새 후보 전체 채택 | 모두 FAIL, 기존 baseline 유지 |

권위 있는 machine-readable 검수 결과는 `verification/INTEGRATED_QA.json`이다.

## 2. 구현 과정에서 발견한 오류와 최소 수정

초기 scratch 시도의 전체 source snapshot은 별도 파일로 남기지 못했다. 아래에는 오류의 위치, 정확한 수정, 과학적 결과에 미친 영향을 기록했다. 최종 source와 실행 결과는 모두 패키지에 포함한다.

### PHY15-C01: native advanced-index axis 이동

- 최초 증상: changed/null cell indexing 후 예상한 cell axis가 앞으로 이동해 shape mismatch 발생
- 수정: advanced indexing 대신 `np.take(..., axis=1)` 사용
- 영향: model fitting과 scientific metric 생성 전 오류. 결과 선택 영향 없음

### PHY15-C02: native candidate action axis

- 최초 증상: candidate stack의 action axis가 `-2`로 생성되어 root-command action selection과 불일치
- 수정: action-last stack으로 변경
- 영향: fitting 완료 전 shape validation에서 발견. 최종 결과에 최초 오산 값 없음

### PHY15-C03: confirmation runtime 범위

- 최초 계획: 768 confirmation roots
- 실제: native 전체 실행이 session command 제한을 넘어, 새 namespace의 256-root diagnostic confirmation으로 재실행
- 영향: 결과를 본 뒤 기준을 완화한 것이 아니라 runtime-bounded scope reduction. 통계적 강도 감소. 보고서에 명시하고 승격하지 않음
- 별도 10-root runtime probe는 과학적 N에서 제외

### MAP15-C01: inherited timer state

- 최초 증상: inherited `collect`가 `r.START`를 요구했으나 v0.15 setup에서 정의되지 않음
- 수정: collection 시작 전에 `r.START=time.perf_counter()` 설정
- 영향: source root 결과 생성 전 infrastructure 오류

### MAP15-C02: development protection scope

- 최초 증상: development에 존재하지 않는 OOD condition을 protection check에서 참조
- 수정: development는 periodic-ID 조건을 사용하고 OOD protection은 confirmation에서만 평가
- 영향: development selection 완료 전 발견. 사후 outcome-driven candidate 교체 없음

### MAP15-C03: diagnostic root count 축소

- 최초 larger collection이 runtime 제한을 초과
- 결과를 보기 전에 train/dev/cal/confirm을 20/10/15/25 roots로 고정
- 영향: low-power initial diagnostic. 강한 일반화 주장 금지

### PRE15-C01: saved row key

- 최초 증상: decision row의 실제 key `actions` 대신 `action` 사용
- 수정: 저장/replay 코드에서 `actions` 사용
- 영향: replica 0 fitting 후 report 작성 전 오류. 같은 namespace의 deterministic source와 동일 protocol로 다시 fit. 최초 과학적 결과는 기록되지 않음
- 실제 계산 장부에는 replica 0의 두 head가 한 번 추가 fitting됨

### TWIN15-C01: multiprocessing plan generation

- 최초 방식: inherited fork pool
- 증상: container execution에서 plan generation이 완료되지 않음
- 수정: 동일 `one_plan`을 sequential exact replay로 실행
- 영향: 계산 순서만 변경. policy/result 정의 변경 없음

### TWIN15-C02: root count 축소

- 최초 계획: fit/dev/cal 256/128/128
- runtime 결과를 보기 전에 96/48/48로 축소
- 영향: initial diagnostic scope. 낮은 power를 보고서에 명시

### TWIN15-C03: JSON serializer

- 최초 증상: inherited module에 존재하지 않는 `clean` helper 참조
- 수정: local NumPy-safe serializer 추가
- 영향: 모델 fitting 후 report 저장 전 오류. 동일 deterministic fitting이 한 번 추가 실행됨. 최종 모델 정의와 source data 불변

## 3. 변경하지 않은 사항

- v0.14와 과거 프로젝트 파일은 수정하지 않았다.
- 기존 baseline, threshold와 이전 PASS/FAIL 판정을 바꾸지 않았다.
- calibration 또는 confirmation 결과를 보고 새 candidate를 선택하지 않았다.
- PrePlan new unsafe를 평균 progress와 상쇄해 PASS 처리하지 않았다.
- MAPSCALE의 v12 full19 대비 실패를 raw/v13 개선으로 덮지 않았다.
- Twin의 작은 표본에서 point improvement를 population 우위로 표현하지 않았다.

## 4. 통계적 범위

- Bootstrap은 fixed-model paired-root approximation이다.
- 전체 적응적 v0.04–v0.15 연구 계열의 오류율을 보장하지 않는다.
- MAPSCALE와 Twin의 v0.15 표본은 작은 초기 판별 실험이다.
- PrePlan의 세 frozen replicas는 population training-seed 표본으로 충분하지 않다.
- 사건 0개는 population risk 0을 뜻하지 않는다.
