# World Mechanics 프로젝트 발전 v0.5

네 프로젝트의 구조 개선, 고정 비교 실험, 수치 재생과 독립 검토를 수행한 패키지다. 기존 v0.4의 전체 자료는 baseline_reference에 포함했다.

## 읽는 순서

1. DEVELOPMENT_REVIEW_KO.md: 실제로 무엇을 구현했고 무엇을 채택·유지·중단했는지 확인한다.
2. QA_AND_CORRECTIONS_KO.md: 최초 결과와 교정, 위험 보장의 범위, 독립 검수 내용을 확인한다.
3. 프로젝트별 METHOD_KO.md와 RESULTS_KO.md: 설계, 수치, 비교군, 데이터 범위를 확인한다.
4. verification/: 구현 담당과 별도의 검토, 수치 재생, 원본 보존 기록이다.
5. SOURCES_AND_CLAIM_BOUNDARIES_KO.md: 선행연구와 이번 결과의 주장 범위다.

## 상태

| 프로젝트 | 구현 | 연구 판단 |
|---|---|---|
| Physical-Causal | 반응/공통 모드 분리와 bounded shared shift | Factual 보호 실패로 HGB 유지 |
| MAPSCALE | Root 표본 설계, 같은 threshold 기회, nonlinear controls | Original-history residual은 제한된 synthetic 후속 후보. Diagnostic correction과 고정 guard 조건 범위 적용 |
| MAPSCALE region | 실제 한 영역과 세 action의 menu | Training headroom 부족으로 learner/guard/test 중단 |
| TwinResolve | Root-excluded conditional two-step query | Matched/exact-two 비교 우위 미확인 |
| PrePlan | Conditional-tail correction와 fresh calibration/LTT | Weighting의 고유 우위 미확인 |

소프트웨어 PASS, 위험 계약 통과, 성능 우위와 참신성을 한 개의 성공 점수로 합치지 않았다.

## 무결성 확인

패키지 루트에서 실행한다. 이 검사는 파일을 수정하지 않는다.

```bash
python3 -B verify_package.py
```

## 저장 결과 재생

검수 스크립트 중 일부는 QA 기록을 다시 저장하므로 배포본을 복사한 위치에서 실행한다. 한 process의 BLAS/OpenMP thread는 1로 설정한다. 필요한 패키지 버전은 requirements.txt와 verification/runtime_versions.json에 있다.

| 대상 | 패키지 루트에서의 명령 |
|---|---|
| Physical main | python3 -B physical_causal/run_v05.py --replay |
| Physical projection | python3 -B physical_causal/feasible_recovery.py --replay |
| MAP main | python3 -B mapscale/verify.py |
| MAP 최종 교정 참조 복구 | python3 -B mapscale/correction/add_authoritative_links.py |
| MAP region | python3 -B mapscale/region_supplement/verify.py |
| TwinResolve | python3 -B twinresolve/run.py --mode replay |
| PrePlan | python3 -B preplan/replay.py |

기존 결과를 재생하는 것은 독립적인 신규 확인 실험이 아니다. 새 연구 실험에는 새로운 namespace와 사전 동결이 필요하다. 재학습 방법과 불변 입력은 각 프로젝트 README에 있다.

## 중요한 교정 자료

MAPSCALE main의 numeric artifacts는 그대로이며, authoritative geometry/risk 해석은 mapscale/correction/CORRECTION_KO.md와 CORRECTION_QA.json을 따른다. 최초 보고서는 correction/initial_reports에 있다. Documentation link amendment는 correction/DOCUMENTATION_LINK_AMENDMENT.json에 별도로 남겼다.

Physical-Causal의 최초 clipping 문제와 보완은 별도 결과 폴더에 있다. PrePlan의 초기 문법·audit import 오류, TwinResolve의 observation boundary 최초 문구도 보존했다.
