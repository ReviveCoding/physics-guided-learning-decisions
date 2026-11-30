# Physical-Causal v0.5 결과

## 채택 판단

실제 active policy는 HGB all-labels를 유지한다. Main 후보와 projection 보완 후보 모두 calibration의 factual 보호 gate를 통과하지 못했다. Projection 보완은 clipping 후 response 보존 계약을 고쳤지만 전체 성능 우위는 입증하지 못했다. Test의 response 개선만으로 calibration 결정을 뒤집지 않았다.

초기 구현과 결과는 `results/`에 보존했다. 이를 읽은 뒤 설계한 계약 보완은 `projection_supplement/`에서 별도의 새 calibration/test로 평가했다. 두 실행의 test 평균을 같은 데이터 전후 비교처럼 해석하지 않는다.

## 1. 최초 고정 실험

Development에서 free/null recovery 두 후보 모두 20-cell factual 조건을 통과하지 못했다. 사전 규칙대로 response MAE가 낮은 null recovery를 연구 후보로 기록했다. 이 선택은 deployment 승인과 다르다.

Calibration에서 null recovery의 HGB all-labels 대비 response MAE 차이는 −0.106734 A, paired-root 95% CI는 [−0.184198, −0.029900]이었다. 그러나 20개 factual cell의 simultaneous approximate upper 최대값은 +0.270243 A로 허용치 +0.1 A를 초과했다. 따라서 test 생성 전에 active policy를 HGB all-labels로 고정했다.

Final test는 새로운 1,920 roots이며 아래 값은 세 고정 seed의 예측을 평균한 ensemble 기준이다.

| Method | A/B response MAE, A | 전체 factual MAE, A | HGB all-labels 대비 response 차이, A |
|---|---:|---:|---:|
| HGB frozen, limited-label diagnostic | 2.070835 | 0.787348 | +0.037491 |
| HGB all-labels | 2.033343 | 0.745039 | 0 |
| Pointwise matched | 2.070245 | 0.778396 | +0.036902 |
| Paired stage1, fewer updates | 1.943516 | 0.795333 | −0.089827 |
| Paired free recovery | 2.028555 | 0.778660 | −0.004789 |
| Paired null recovery | 1.943327 | 0.793227 | −0.090016 |

Null recovery의 response 차이 95% CI는 [−0.153402, −0.025666]이다. Factual 보호 upper는 +0.234792 A로 test에서도 기준을 충족하지 못했다. Ordinary 8 A factual MAE는 HGB의 0.036097 A에서 null recovery의 0.185302 A로 높아졌다. Ordinary 32 A만 확인하면 이런 저명령 영역의 악화를 놓친다.

Free recovery는 factual MAE를 낮췄지만 paired-stage1 response 성과 대부분을 잃었다. Null recovery는 그 response를 보존하는 방향으로 작동했지만 factual 회복은 충분하지 않았다. 공통 backbone과 학습 budget이 동일한 조건에서 확인한 tradeoff다.

## 2. 최초 구현의 clipping 문제

| 계약 | 측정값 | 해석 |
|---|---:|---|
| Orthonormal basis 오차 | 2.22e−16 | 수치 오차 범위 |
| Null recovery 전후 preclip endpoint contrast 최대 차이 | 7.11e−15 A | 의도한 null-space 보존 작동 |
| Response branch weights | 완전 동일 | shared encoder를 통한 우회 변경 없음 |
| Elementwise clipping 후 endpoint contrast 최대 변화 | 0.554856 A | preclip 보장이 출력 범위 처리 후 유지되지 않음 |

최초 코드가 clipping 후 보존까지 보장한다고 주장하지는 않았다. 그러나 실제 출력 계약을 강화할 필요가 있어 shared-endpoint feasible projection을 보완했다. 최초 수치와 파일은 덮어쓰지 않았다.

## 3. Projection 계약 보완

보완은 동일한 학습 weights를 쓰며 추가 fitting이나 threshold tuning을 하지 않는다. 두 endpoints에 동일한 shift를 적용하되 두 physical range가 동시에 허용하는 구간으로 shift를 제한한다. 새 namespace에서 calibration 1,280 roots와 test 1,920 roots를 생성했다.

보완 calibration의 response 차이는 −0.026337 A, 95% CI [−0.105340, +0.054564]로 response gate도 통과하지 못했다. Factual guard upper 최대값은 +0.285550 A였다. Active policy는 다시 HGB로 고정했다.

| 새 supplemental test method | A/B response MAE, A | 전체 factual MAE, A |
|---|---:|---:|
| HGB all-labels | 1.872675 | 0.748579 |
| Pointwise matched | 1.893283 | 0.765561 |
| Paired stage1 | 1.788162 | 0.786747 |
| Paired free recovery | 1.861979 | 0.766579 |
| Original null recovery, ordinary clipping | 1.788336 | 0.784625 |
| Null recovery, feasible endpoint projection | 1.788162 | 0.788552 |

Projection 후보의 HGB 대비 test response 차이는 −0.084513 A, 95% CI [−0.145884, −0.021736]이다. 그러나 calibration gate 실패는 유지된다. Test factual guard upper도 +0.247125 A로 실패했다.

Projection과 ordinary-clipped null recovery의 response 차이는 −0.000174 A, 95% CI [−0.001551, +0.001145]로 성능 우위가 확인되지 않았다. 전체 factual MAE는 오히려 projection에서 높았다. 따라서 projection의 실제 개선은 invariant output contract이며 empirical accuracy improvement로 보고하지 않는다.

Projection 후 stage1 대비 endpoint contrast 최대 오차는 1.07e−14 A였다. −100, −8, 0, 8, 100 A의 공통 shift stress cases에서도 출력 범위와 contrast 보존을 모두 통과했다. Stage1과 projection의 response 차이 약 −3e−16 A는 floating-point 오차이며 의미 있는 개선이 아니다.

## 4. Observability 진단

Blind 256 roots에서는 두 worlds의 observed history가 정확히 동일했다. 모든 history-only 모델의 두 world prediction도 동일했다.

32 A의 equal-world factual MAE lower bound는 평균 3.887733 A였다. HGB all-labels의 실제 MAE는 12.644305 A로 lower bound보다 훨씬 크다. 따라서 factual error 전체를 정보 부족 때문이라고 말할 수 없다.

동일 history에서 model response difference는 0이므로 실제 두 worlds의 endpoint response 차이 평균 7.775465 A를 식별하지 못했다. 이 조건의 physical effect를 구별하려면 기존 history에 없는 관측 또는 정당화된 추가 정보를 제공해야 한다. 내부 patching의 성능을 높이는 것만으로 동일 입력의 정보 부족이 해결된다고 주장하지 않는다.

## 5. 검수 결과

| 항목 | 결과 |
|---|---|
| Fresh root namespace와 split ID 분리 | PASS |
| Test 생성 전 protocol/model/policy freeze | PASS |
| HGB all-labels와 residual arm의 unique supervised root 수 일치 | PASS |
| Matched residual architecture와 전체 epochs | PASS |
| Response branch 전체 동결 | PASS |
| Null-space preclip 계약 | PASS |
| 최초 elementwise clipping 후 invariance | FAIL, 보장되지 않음 |
| 보완 feasible projection의 postclip invariance | PASS |
| Blind lower-bound 수치 검증 | PASS |
| 모델 재생과 저장 prediction 일치 | PASS, 두 실행 모두 최대 차이 0 |
| Main 연구 후보 calibration gate | FAIL |
| Projection 보완 calibration gate | FAIL |
| Finite-sample risk certificate | NOT VERIFIED |
| Native interpretability 개선 | NOT VERIFIED |
| 새 알고리즘의 독창성 | NOT VERIFIED |

## 6. 다음 단계의 범위

이번 구현은 작은 구조적 질문 두 가지를 해결했다. Response branch를 동결하면 recovery가 paired response를 지울 수 없고, bounded common shift를 쓰면 그 계약을 실제 출력 범위 적용 후에도 유지할 수 있다. 반면 정확한 response 보존 자체가 factual 품질을 보호하지 않는다는 점도 확인했다.

후속 실험이 필요하다면 8 A에서 발생한 factual degradation과 32 A response 변경 사이의 비용을 직접 제약하는 학습부터 검토해야 한다. Native IIT, 더 큰 rank 탐색 또는 active acquisition은 이번 결과를 성공으로 전제하여 열지 않았다. 현 패키지는 기존 native model과 v0.4 연구 성과를 변경하지 않는다.

근거 파일은 `results/results.json`, `results/policy_frozen_before_test.json`, `projection_supplement/results.json`, 각 root/prediction NPZ와 `METHOD_KO.md`의 선행연구 링크다.
