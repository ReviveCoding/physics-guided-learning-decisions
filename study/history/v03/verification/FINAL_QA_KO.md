# v0.3 최종 독립 QA

## 검증 범위

이 검수는 네 프로젝트의 실행 코드, 기록된 결과, 문서의 주장 범위와 원본 보존을 확인한다. 학술적인 novelty certification, peer review, real-world validation이나 채용 평가 점수가 아니다.

| 항목 | 판정 | 근거 및 범위 |
|---|---|---|
| 요청한 네 프로젝트의 구체적 방법 설계 | PASS | 각각 수식, 입력 계약, 비교군, 실패 조건 및 관련 연구 포함 |
| 실제 구현 및 bounded pilot | PASS | PC/MAP/PrePlan 새 synthetic roots, Twin historical replay로 구분 |
| Software property/interface tests | PASS | PC11 + MAP11 + PrePlan14 + Twin9 =45; 일부는 명시된 untrained 후속 component 검사 |
| 저장 모델과 수치 재현 | PASS | 각 프로젝트 numeric audit; Twin2,304 plans/3,840 metric rows, PC/MAP/PrePlan prediction replay |
| 원본 보존 | PASS | 원래7 ZIP의 byte hash 동일, v0.2 비캐시171개 파일 변경0 |
| 새 데이터의 전역 독립성 | NOT VERIFIED | PC 제공 registry 범위 확인; 과거 미제공 자료 전체 제외는 불가; Twin 동일 historical supports |
| Inference 입력 경계 | PASS, 검토 범위 내 | 미래 label은 training/scoring에서만 사용; 별도 설명한 oracle은 실행 정책이 아님 |
| 평가 표본 단위 | PASS | Root/scene/panel 단위; seed·pixel·fleet mean을 독립 support 표본으로 늘리지 않음 |
| 새 핵심 구성 요소의 추가 성능 가치 | NOT VERIFIED 또는 미채택 | PC acquisition, Twin decomposition, MAP margin, PrePlan closure의 강한 비교군 우위 미확인 |
| Global novelty 또는 최초성 | NOT VERIFIED | 관련 primary literature 확인, 구성 요소와 차별화 가설 분리; 포괄적 문헌 인증 아님 |
| 통계적/안전 보장 범위 | PASS, 제한 공개 | 조건과 대상 event 구분, MAP guard 미통과, PrePlan empirical undercoverage 및 zero-event 한계 공개 |
| 실제 video/센서·고객 deployment | NOT VERIFIED | 합성/archived simulator 범위를 넘는 주장 없음 |
| 초기안 및 교정 보존 | PASS | PC audit, MAP static draft, PrePlan redundant initial design, Twin reporting clarification 보존 |

## 독립 검토에서 반영한 사항

PC의 shuffled feature는 전체 pilot에서 먼저 permutation되므로 feature-only transductive negative control이다. Label leakage로 판단하지 않았지만 다음 protocol에서는 fold-local control이 더 적합하다. Frozen 실험을 다시 돌려 유리한 결과를 만들지 않았다.

Twin의 공통 reference는 v0.2 same-view joint16과 views/actions/B metrics가 정확히 일치한다. Decomposition 식과 sign, 관측 구매 경계에 blocking issue가 발견되지 않았다. Random-mask training과 on-policy states 차이, 같은 tree 수와 같은 function class의 차이, 추상 resource cost를 한계로 기록했다. Oracle은 electricity-cost guard 없는 완화된 상한임을 최종 문서에 보완했다. 초기 문서는 따로 남겼다.

MAP은 current-only feature에 이전 관측이나 temporal support mask가 들어가지 않는지 확인했다. Risk delta=.05는 한 seed의 두 손실에 대한 설정이며 세 seed 모두의 simultaneous guarantee가 아니다. 모든 annotation이 valid인 현재 generator 밖으로 옮기려면 directional transition 계산에도 validity mask가 필요하다. 두 내용 모두 최종 문서에 추가했다.

PrePlan의 pair sign, joint scene score, finite-path closure는 joint event가 참일 때 하한을 보존한다. Ellipse projection은 실제 거리의 정확한 값이 아니라 유효한 하한이다. Nominal alpha0.10은 미리 정한 세 지점 중 대표 보고 지점이며 test 이후 최적 alpha로 선택한 것이 아니다. 0/512 event와 bootstrap[0,0]을 위험0의 근거로 해석하지 않았다.

## 수정에 대한 처리

최종 검토에서 과학적 수치를 바꾸는 수정은 수행하지 않았다. 발견된 구현 전 설계 문제, audit serialization/roundoff 문제와 reporting 명료화는 각각의 초기안과 교정 기록에 보존했다. Untrained MAP/PrePlan 후속 component는 실행한 파일럿 코드와 별도 파일에 있으며 실제 성능 표에 포함하지 않았다.

이 결과에 따른 결정은 기존 검증 기준선 유지다. v0.3의 구현과 진단 자료는 후속 연구에 사용할 수 있지만, 새 핵심 방법의 효과가 입증됐다는 주장에는 사용하지 않는다.
