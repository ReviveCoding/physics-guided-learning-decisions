# 초기 제안과 구체화한 실행안

처음 제안에서 보완한 부분과 변경 근거를 기록한다. 기존의 유효한 방향과 성과는 유지했다.

| 처음 제안의 요지 | 이번 실행안 | 변경 이유 |
| --- | --- | --- |
| Native causal validation을 최우선으로 진행하고 diagnosis-guided repair로 연결 | 검증 절차와 repair 실험을 별도 조건으로 병행. 첫 substantial training은 기존 실패 진단을 활용한 repair 비교 | Native discovery의 성공은 불확실하며, 이미 있는 negative diagnosis가 repair의 유효한 출발점이다. |
| MAPSCALE/PrePlan을 영상·motion 확장으로 발전 | MAPSCALE은 기존 correction의 temporal 평가, PrePlan은 trajectory/dynamics/decision 평가로 각각 유지 | 실제 통합되지 않은 두 프로젝트를 하나의 video world-model 성과로 표현하지 않는다. 기존 코드를 더 많이 재사용할 수 있다. |
| 소형 pretrained video/world-model 후보를 추가 검토 | 기존 frame encoder와 작은 temporal module을 먼저 검토. S3D는 선택적 비교 후보로만 기록 | 새 backbone 도입보다 기존 모델의 오류와 temporal value를 분리 검증하는 것이 우선이며, 장비·checkpoint·입력 비용은 실제 확인이 필요하다. |
| 제공된 보고서 중심으로 다음 연구를 설계 | 접근 가능한 원본 ZIP을 복구해 source interface를 읽고 실제 evaluator를 구현 | 소스에 맞는 구현과 기존 결과 재계산을 통해 계획을 검증 가능한 개발 산출물로 바꾸었다. |

## 구현 중 재현성 보완

TwinResolve의 첫 evaluator는 panel ID를 문자열로 정렬했다. 평균과 짝비교는 같지만 고정 난수 bootstrap에서 원본과 패널 순서가 달라 신뢰구간이 소폭 달라졌다. 최종본은 숫자 ID에 원래 numeric order를 적용하고 기존 평균 및 95% 구간의 일치를 1e-12 허용오차로 검사한다. 이는 새 성능 향상이 아니라 동일 결과의 정확한 재계산을 위한 수정이다.

새 알고리즘이나 학습 성과를 검증 없이 주장하는 문장을 채택하지 않았다. 추가한 코드의 테스트 결과와 새로운 연구 성과의 확인 상태를 별도로 제공한다.

독립 코드 검토에서 TwinResolve의 재사용 계약 두 곳을 보완했다. 첫 구현은 정책 역할의 기본값이 operational이어서 과거 hindsight 정책명이 잘못 들어와도 자동으로 차단하지 못했고, 빈 값 또는 NaN group ID를 허용했다. 최종본은 역할 명시를 필수로 만들고 알려진 oracle/outside-budget 정책명을 차단하며, 누락된 panel/seed ID를 거부한다. 기존 v1 대 joint-v1 재계산은 두 문제의 영향을 받지 않았으며, 수정 후 동일 결과를 확인했다.

Physical-Causal의 최초 replay 비교는 float32 forward summary와 float64 saved target 사이에 1e-10 A를 적용하여 5.80e-7 A 차이를 표시했다. 최종본은 원래 코드의 replay 허용오차 1e-5 A를 적용하고, 같은 정밀도의 저장 결과는 별도로 8.88e-16 A 차이까지 일치함을 확인했다. 초기 보고서와 최종 보고서를 모두 보존했다.

통합 test runner의 첫 실행은 Physical-Causal의 nested tests 디렉터리를 찾지 못해 0개를 실행했고 이를 FAIL로 기록했다. runner의 discovery 경로를 실제 디렉터리 구조에 맞추어 수정했다. `verification/initial_runner_validation.json`과 최종 `verification/software_validation.json`을 함께 보존하여 미실행을 PASS로 바꾸어 숨기지 않았다.

Physical-Causal의 독립 코드 검수에서는 빈 root 집합 또는 물리 world가 없는 집합을 중복 없음으로 통과시키는 문제와 중복 seed가 intervention 평균의 가중치를 바꾸는 문제를 재현했다. 최종본은 빈 population/world/history/state, 불일치 축, 빈 candidate 경로 목록, 비어 있거나 중복된 model seed 목록을 거부한다. 이 조건을 확인하는 7개 회귀 검사를 추가했다. 기존 R6 입력은 이 문제에 해당하지 않아 저장된 성과 수치는 바뀌지 않았다.
