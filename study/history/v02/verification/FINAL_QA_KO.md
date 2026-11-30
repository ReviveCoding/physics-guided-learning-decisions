# 최종 독립 검수

## 완료 상태

네 프로젝트의 실제 방법 구현, 학습·선택·비교 실행, raw result 보존, 독립 코드 검토와 최종 통합 소프트웨어 검수를 완료했다. 소프트웨어 PASS와 연구 후보 채택은 별도 판단이다.

| 항목 | 결과 | 근거와 범위 |
| --- | --- | --- |
| Physical-Causal software tests | PASS, 18개 | Native replay와 inference/selection 계약 검수 |
| TwinResolve software tests | PASS, 7개 | Exact budget allocator, acquired-view-only decision, source metrics와 seed/root 분리 |
| MAPSCALE software tests | PASS, 20개 | Boundary correction 포함. 수정된 generator로 실행 |
| PrePlan software tests | PASS, 15개 | History-only input, mask/endpoint, root 단위 calibration·평가 |
| 전체 software tests | PASS, 60개 | `software_tests.json` 및 개별 실행 log |
| Native checkpoint 재생 | PASS, 9조건 | 최대 차이 2.0980835e-5 A, tolerance 5e-5 A |
| Physical-Causal fitted model 재생 | PASS, 21개 | Prediction 최대 차이 0 |
| TwinResolve 기존 policy 및 새 평균 재계산 | PASS, 39개 | 최대 차이 1.776e-15 |
| MAPSCALE generator geometry | PASS, 1,344 frames | 별도 rectangle/image intersection 재계산 |
| MAPSCALE raw confusion table | PASS, 720개 | 저장된 binary prediction에서 재계산 |
| PrePlan raw scene metric 합산 | PASS, 18,432 rows | 최대 summary 차이 3.553e-15 |
| PrePlan frozen coefficient replay | PASS | Float32 saved prediction과 최대 차이 7.627e-6 m, tolerance 2e-5 m |
| 원래 source archive 보존 | PASS, 7개 | Byte hash 일치 |
| v0.1 보존 | PASS, 62개 | 기존 manifest 전체 hash 일치 |

## 연구 결과 검수

| 주장 | 판단 |
| --- | --- |
| Physical-Causal 내부 진단 후보가 동일 예산 일반 보정보다 좋음 | FAIL |
| TwinResolve 새 정책이 동일 관측 joint16보다 좋음 | NOT VERIFIED, descriptive interval이 0을 포함 |
| MAPSCALE temporal gate가 단순 EMA 또는 generic fusion보다 좋음 | FAIL |
| PrePlan point forecast가 강한 quadratic control보다 좋음 | PASS, 이번 합성 exploratory cohort의 정확히 정의한 ADE 비교에 한정 |
| PrePlan candidate의 empirical scene coverage가 90% 달성 | FAIL, 보고한 8초 candidate envelope 모두 미달 |
| PrePlan toy planning 개선 | NOT VERIFIED, progress 차이 interval이 0을 포함 |
| Native causal mechanism 확인 | NOT VERIFIED |
| 실제 데이터 일반화, 실제 deployment, safety 또는 publication 성과 | NOT VERIFIED |
| 새 독립 confirmation | NOT VERIFIED. 프로젝트별 fresh simulator split과 independent real-world confirmation을 구분 |

여기서 research PASS는 통계적 또는 실용적 보편성을 인증하는 점수가 아니다. 사전에 고정한 조건의 관측 결과만 가리킨다. Coverage의 radius, subgroup, missingness와 실패 결과를 함께 보존했다.

## 최초 기록과 수정본

| 프로젝트 | 최초 기록 | 수정 및 최종 기록 | 의미 |
| --- | --- | --- | --- |
| Physical-Causal | `physical_causal/run_v02/results_initial.json` | `physical_causal/run_v02/results.json`, `finalize_report.py` | 숫자/학습을 바꾸지 않고 `NOT AUTHORIZED` 표현을 과학적 비교군에 따른 `REJECTED`로 명확화. Secondary ordinary guard도 별도 명시 |
| TwinResolve | `twinresolve/results/initial_software_audit.txt` | `audit_correction.json`, 최종 test log | Floating-point dictionary exact equality가 약 1e-17 rounding 차이로 실패. 동일 통계를 absolute tolerance 1e-14로 비교. 학습 전 수정 |
| MAPSCALE | `mapscale/initial_buggy_run/` 전체 snapshot | `mapscale/results/`, `BUG_CORRECTION_COMPARISON.json`, `INDEPENDENT_CORRECTION_REVIEW.json` | 음수 slice endpoint의 실제 generator 오류를 고치고 같은 method/grid/seeds로 재실행. 초기 수치는 의도한 generator의 유효 성과가 아님 |
| PrePlan | 최초 frozen experiment와 raw results | 변경 없이 보존 | 실패 실험 또는 post-test model 수정 없음. Undercoverage와 decision 한계를 그대로 보고 |

MAPSCALE의 correction은 데이터 생성 중 RNG 소비량까지 바꾸므로 단일 pixel 수정의 인과 효과로 해석할 수 없다. 같은 seed의 bug-correction rerun이며 신규 independent test가 아니다. 초기 snapshot의 hash도 보존했다.

## 독립 검토

TwinResolve의 observability, 비용 부호, 예산과 root bootstrap을 별도 코드 검사로 검토했다. 현재 결과를 바꾸는 오류는 찾지 못했다. 향후 일반-purpose API에는 원래 CSV의 `(group,case)` 완전성 및 metric 축 길이 assertions를 보강할 수 있다. 현재 원본의 shape와 saved panel 재생은 확인됐다.

PrePlan의 frozen ordering, history-only inference, OOF 및 scene calibration, endpoint/coverage 분리와 root interval을 별도 코드 검사로 검토했다. 결과를 바꾸는 오류는 없었다.

별도 geometry 검사에서 MAPSCALE의 실제 generator boundary 오류를 발견했고, 수정 후 1,344개 frame을 다시 확인했다. 최초 및 최종 독립 review는 PrePlan 폴더에도 남아 있다.

Root 검수는 Physical-Causal method와 replay 코드를 검토하고, 각 branch의 raw-result audit, 최종 test suite, 원래 source와 v0.1 hash 보존을 확인했다. 외부 peer review를 수행했다고 주장하지 않는다.

## 최종 채택 판단

기존 검증된 기준선을 유지한다. PrePlan의 새 point predictor는 다음 연구를 위한 후보로 보존한다. 나머지 새 후보도 코드와 실패 근거를 보존하지만 실제 성과 개선으로 채택하지 않는다. 이번 결과만으로 기존 연구 수치나 프로젝트 간 성과 귀속을 바꾸지 않는다.
