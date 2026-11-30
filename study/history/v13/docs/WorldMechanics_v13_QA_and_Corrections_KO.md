# World Mechanics v0.13: 최종 QA와 최초본·수정본 비교

작성일: 2026-11-27

## 1. 최종 판정

실행 구현, 데이터 역할, 저장 결과 재계산과 baseline 보존을 검증했다. 새 모델들의 전체 연구 채택 기준은 미통과다. 기본 모델/정책은 기존 값을 유지한다.

| 검수 대상 | 결과 | 근거 |
|---|---|---|
| 기존5,458개 파일 보존 | PASS | verification/BASELINE_FINAL_QA.json, 변경·누락·추가0 |
| Physical 최초·수렴·초기화 source와 metric QA | PASS | physical_causal/QA.json, solver_refinement/QA.json, nested_start/QA.json |
| Native rank2 보존 | PASS | FINAL_QA.json, orthonormality 최대오차4.44e-16 |
| 실행한 external cap/shape 계약 | PASS | 각 physical verifier |
| 비활성 projected-residual 분기 성능/gradient | NOT VERIFIED | 사전90% collapse 조건 미충족으로 실행하지 않음 |
| MAPSCALE 세 실험의 mask/model 재계산 | PASS | 세 FINAL_QA.json, 재계산 오차0 |
| MAPSCALE 독립 교차 검토 | PASS, 설명 정정 포함 | verification/MAPSCALE_CROSS_REVIEW.json |
| PrePlan 원시 paired 비교/model replay | PASS | preplan/FINAL_QA.json,162개 비교 및192개 model replay |
| Twin target·cost·allocation·bootstrap·gate | PASS | twinresolve/CROSS_REVIEW.json |
| Twin 수정 inference의 선택·자원 수 | PASS | INFERENCE_RESOURCE_REPLAY.json,648개 replay와3개 short-circuit branch |
| 새 정책의 전체 성능 채택 | FAIL | 각 프로젝트의 사전 conjunction gate 미충족 |
| Real-data transfer/production 효과/새 알고리즘 독창성 | NOT VERIFIED | 이번 실행으로 입증하지 않음 |

## 2. 최초 내용과 필요한 정정

동결 protocol과 최초 결과 파일은 덮어쓰지 않았다. 아래 수정은 파일에 남아 있으며, 원래 결과와 최종 해석을 구분할 수 있다.

| 위치 | 최초 내용 또는 구현 | 정정 내용 | 수치·선택 영향 |
|---|---|---|---|
| Physical native gradient preflight | Ellipsis 축을 직접 제거하려던 einsum reduction이 ValueError 발생 | Sample 축을 flatten한 뒤 정확히 축소 | Fitting 전 구현 오류. 최초 source/log 보존, 결과를 보고 변경한 것이 아님 |
| Physical 일부 optimizer | 최대200회에서 success=False | 같은 목적·제약·training을 유지한 별도 수렴 보완, 새 heldout 사용 | 최초와 후속 결과 모두 보존. 기준 완화 없음 |
| Physical external menu 시작점 | 수렴한 menu의 training objective가 nested binary보다 나쁨 | Binary에서 시작한 별도 warm-start 진단 | Training objective 개선, 새 development gate는 실패. 새 정책 채택 없음 |
| Physical response bootstrap 설명 | Helper의 n_roots6400을 전체 metric의 N으로 읽을 수 있음 | Response 유효 A/B roots2560; MSE/tail pool6400 | 계산 변경 없음. 표본 수 설명 정정 |
| MAP context protocol selection 문장 | “Primary remains canonical_root regardless of another arm winning.” | 실제 동결 primary field와 실행은 처음부터 canonical_context. 해당 문장의 오기를 기록 | 결과를 본 뒤 primary를 바꾼 것이 아님. protocol 원본 유지 |
| MAP frozen canonical control 명칭 | Frozen canonical pipeline 전체가 동일하다고 읽을 수 있는 명칭 | Frozen weights를 후속 실험의 canonical reference mean과 함께 사용한 control임을 명시 | 원래 pipeline 전체와 동일하다는 주장 제거. 값·gate 변경 없음 |
| PrePlan 보고서 poison 검증 시점 | “평가 중 future/scene label과 truth를 바꾸어도 inference output은 변하지 않았다” | 최초 데이터 준비 단계에서 future/scene label 변경에도 관측 feature가 같았고, 각 evaluation에서 truth 변경에도 inference output이 같았음 | 검증 시점 표현만 정정, 결과 변경 없음 |
| Twin 동결 protocol 모수 설명 | “two83D free logit heads” | 1+20+3+60=84 columns, free logit2개 총168 coefficients,166 penalized | 실제 구현은 원래84열. 문장 정정만 수행 |
| Twin one_choice | 요청하지 않은 checkpoint 두 개도 계산 후 하나만 사용 | 요청 head 한 개와 transform 한 행만 계산 | 27,648개 routing choice 동일. 학습·loss·threshold 불변 |
| Twin auxiliary new_regression_rows | Pilot<=0 short-circuit에서도 stage1 출력을2개 계상; constant fallback도 learned output으로 읽힐 수 있음 | Canonical inference.py에서 실제 outer scalar outputs와 실행된 stage1 g/q만 계상; constant fallback0 | Query-model rows, 실제 구매 수, acquisition penalty와 net loss는 원래도 동일 |
| 통합 README 최초본 | MAP follow-up의 verifier를 각 하위 폴더의 verify_and_report.py로 기재 | 실제 공용 mapscale/verify_followup.py에 context_followup 또는 union_menu 인자를 전달 | 실제 존재하는 파일과 CLI를 확인해 전달 전 수정. 실행 결과 변경 없음 |
| 통합 보고서 최초본 | 최종 MAP 후보 중복과 사후 OOD 세부 분해가 없었음 | 64항목 중 all-raw 중복, timing 범위, OOD ranking/fallback 사후 진단을 추가 | 기존 올바른 설명·수치는 그대로 유지. 최초 통합 보고서도 보존 |

최초 통합 보고서는 docs/initial_versions/WorldMechanics_v13_Initial_Integrated_Report_KO.md에 있다. 프로젝트별 최초 source와 보고서도 각 initial_source 또는 initial_versions에 남겨 두었다.

## 3. 숫자의 해석을 확인한 항목

### Native

최초 rotation의 diagnostic confirmation PASS를 삭제하지 않았다. 다만 이전 dev/cal이 실패하고 optimizer도 미수렴한 결과를 최종 성공으로 승격하지 않았다. 수렴 보완 후 confirmation worst-null 점추정0.087614 A와 상한0.110818 A를 구분했다. 점추정이0.1을 초과했다고 잘못 쓰지 않았다.

새 command16/24는 이번 fitting에서 제외됐지만 역사적 adapter에서 사용됐다. 이를 전체 연구 생애에 걸친 unseen command라고 부르지 않았다. 내부 방향은 rank2를 유지하지만 유일한 인과 변수라는 증거는 아니다.

### External

Tail 차이를 비율과 pp로 구분했다. 예를 들어0.0003125는0.03125 pp다. 평균 response는 A, squared error는 A²다. Tail upper0.567594 pp는0.5 pp 기준을 초과한다.

불가능한 교집합의 raw fallback은 shape-feasible가 아닐 수 있다. 검증된 계약은 기존 raw 대비 cap과 shape nonincrease이며, 모든 출력이 shape constraint를 만족한다는 주장으로 바꾸지 않았다.

### MAPSCALE

Root의 반복 조건과 dependent alias를 별도 독립 N으로 세지 않았다. Union의64개 열거 항목은63개 이하의 서로 다른 action code이며 실제 mask 중복은 더 있을 수 있다.3^5=243 전체 mixed-expert 구성을 실행한 것이 아니다.

Oracle는 정답을 사용하는 hindsight upper envelope다. Original repair가 oracle menu에 포함되면 oracle가 그보다 나쁘지 않을 수 있지만, 학습 policy까지 보존된다는 보장은 아니다. OOD 손실의 ranking/fallback 구분도 단순 산술 비교이며 인과 기여도나 새로 채택한 정책으로 표현하지 않았다.

### PrePlan

평균 gain과 replica별 방향을 모두 확인했다. 총 unsafe count가 같아도 같은 root에서 new unsafe와 avoided unsafe가 동시에 생길 수 있으므로 paired 수를 따로 기록했다. Replica1의 boundary 선택값은 zero head다.

Optimizer success는 수치 종료 조건이며 global optimum, exact conditional coverage, population risk nonincrease를 뜻하지 않는다. Final ordinary 대 boundary는 같은80개 모수이지만 component 비교군은320개이므로 모든 차이를 순수 placement 효과로 해석하지 않았다.

### TwinResolve

Acquisition penalty는 cQ/8로 한 번만 더했다. Query-model rows, learned scalar outputs, predict calls, 실제 구매 수 Q와 wall-clock time을 구분했다. 세 checkpoint를 root 안에서 평균했으며3배의 표본 수로 계산하지 않았다.

Pilot와 main random streams는 공유 latent regime/history에 조건부로 분리된다. Unconditional independence를 주장하지 않았다. Equal used label budget은 확인했지만 실제로 모든 training root에24 main futures를 생성했으므로 simulation speedup을 주장하지 않았다.

## 4. 독립 재계산의 범위

MAP 별도 검토는 실제 source, manifest와 저장 mask를 다시 읽어2,304개 configuration F1 및 선택 결과를 재계산했다. All-raw duplicate36개와 training 재사용 hash, fresh seed 분리를 확인했다. 본래 각 trial의 전체 verifier도 별도로 실행했다.

Twin 별도 검토는 raw simulation에서 outcome과 cQ/8을 다시 구성하고, 저장 choices28,416개와 bootstrap contrasts111개를 재계산했다. Expected-cost objective의 finite-difference gradient 최대 오차는5.64e-12였다. Canonical inference의 full branch/action/resource648개와 고의적 short-circuit3개도 대조했다.

이 재계산은 구현 검증이며 새 과학적 표본을 추가한 것이 아니다. 독립 evaluator를 사용했다고 모델의 외적 타당성이나 신규 실환경 성능이 자동으로 입증되지는 않는다.

## 5. 단계와 통계적 주장

Physical과 MAP은 사전에 진단용으로 정한 후속 평가를 앞 단계 실패 이후에도 실행했다. 이를 채택 가능한 confirmation으로 바꾸지 않았다. PrePlan은 development에서 멈췄고, Twin은 calibration에서 멈췄다. 두 프로젝트가 독립 confirmation까지 실패했다고 서술하지 않았다.

Per-study multiplicity 보정과 root bootstrap은 명시된 고정 primary와 비교 집합에 한정된다. 이번에 수행한 적응적 follow-up 전체, 모든 후보, 모든 training seed를 포괄하는95% 보장은 NOT VERIFIED다. 해당 한계를 이유로 숫자를 임의의 새로운 점수로 변환하지 않았다.

## 6. 최종 파일 검증

전체 baseline hash 검증, active source syntax 검사, 최종 v13 manifest와 ZIP member bytes/CRC 검증 결과는 verification/ 아래와 전달 integrity JSON에 저장한다. 이 검사와 과학적 채택 판정은 별개다. 원본과 수정본을 동시에 보존했으며 실제 데이터, 수치, 비교군이나 기준을 유리하게 바꿔 성공으로 처리하지 않았다.
