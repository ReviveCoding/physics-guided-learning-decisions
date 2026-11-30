# World Mechanics 관련 기존 프로젝트: 방법론 확장 v0.3

작성일: 2026-11-23

## 완료한 작업과 결론

Physical-Causal, TwinResolve, MAPSCALE, PrePlan의 기존 원본과 v0.2를 보존하면서 각 프로젝트에 구체적인 알고리즘 가설을 추가했다. 가까운 선행연구를 확인했고, 수식과 입력 계약, 비교군, 실패 조건을 정한 뒤 CPU에서 네 개의 bounded pilot을 실제로 실행했다. 단순한 명칭 변경이나 기존 성과의 재포장을 신규성으로 취급하지 않았다.

현재 가장 분명한 연구 신호는 Physical-Causal 내부 특징의 오류 예측 가치와 TwinResolve의 학습형 관측 선택이다. 네 프로젝트 모두에서 새 핵심 모듈이 가장 중요한 단순 비교군을 확실히 이긴다는 결론에는 도달하지 않았다. 따라서 현재 패키지는 설계·구현·초기 검증 자료이며, 기존 검증 성과를 대체하는 채택본은 아니다. 기존 정량 성과는 수정하지 않았다.

## 1. 각 프로젝트에서 무엇을 발전시켰는가

| 프로젝트 | 이전 설계가 놓친 문제 | 구현한 v0.3 방법 | 독창성 후보의 정확한 범위 |
|---|---|---|---|
| Physical-Causal | Attention 변화량이 크다고 response error나 학습 유용성이 큰 것은 아님 | Response 평가식에 정렬한 signed internal-ablation contrast, 관측 대비 증분 예측 검사, coverage quota와 shared anchor | 물리 response contrast에 맞춘 진단을 관측 기반 비교군 및 유용성 gate를 통해 제한된 acquisition으로 연결 |
| TwinResolve | 단일 사례의 진단 크기가 전체 예산 아래 좋은 관측인지 설명하지 못함 | 공통 reference action heads, OOF realized query effect의 adaptation/reallocation 분해, exact discrete opportunity context | 관측이 보정 자체와 allocation을 동시에 바꾸는 setting에서 두 효과를 분리해 관측 전에 예측 |
| MAPSCALE | FP 감소가 FN 증가를 숨길 수 있고 sensitivity가 실제 correction utility와 다름 | Current-only baseline, 네 directional edit 사건, aligned/broken correspondence 비교, 별도 root guard | 시간적 대응 근거가 실제 방향별 수정의 가치를 더 설명하는지 검증하는 정책 |
| PrePlan | 큰 원형 오차 범위가 실제 행동 선택에 필요한 정보를 충분히 전달하지 못함 | Predicted critical-witness pairwise error, node/contrast joint calibration, finite-path bound closure | 공통 witness에 대한 예측 오차 상쇄를 행동 간 contrast로 학습해 선택에 필요한 하한을 보강 |

Loss prediction, active acquisition, knapsack, counterfactual comparison, temporal correction, conformal calibration, difference constraints는 모두 기존 연구와 연결된다. 특정 결합이 최초인지, 학회 논문 수준의 신규성을 갖는지는 NOT VERIFIED다. 각 METHOD 문서의 related-work 표는 알려진 구성 요소와 이번에 시험한 차이를 분리한다. 관련 1차 자료는 `SOURCES.md`와 각 프로젝트 문서에 있다.

## 2. 실제 파일럿에서 나온 결과

### Physical-Causal

고정된 native Transformer checkpoint 세 개를 유지하고, 새 simulator roots에서 risk predictor와 residual repair를 학습했다. Internal-added predictor는 observable-only 대비 평균 OOF risk MSE를 5.80%, 별도 pool MSE를 7.83% 낮췄다. 이 결과는 제한된 모델 용량에서 내부 feature가 오류 진단에 유용할 가능성을 보여준다. 내부 feature는 전체 관측의 결정적 함수이므로 새로운 조건부 정보가 생겼다는 주장은 아니다.

그러나 A/B response MAE는 uniform-coverage 1.977374 A, internal-coverage 1.952741 A였다. 차이 -0.024634 A의 root bootstrap 구간은 [-0.055829, +0.009190]으로 0을 포함했다. Shuffled arm 대비 차이도 -0.001586 A, 구간 [-0.027920, +0.025516]으로 불확실했다. 최종 acquisition/repair 개선은 NOT_SUPPORTED다.

Pilot 800, pool 1,920, evaluation 960 roots를 사용했다. 모든 arm의 실제 학습 label 사용량은 1,280 roots다. Internal arm은 추가 forward 비용이 있어 동일 label budget이 동일 compute budget을 뜻하지 않는다. 원래 네이티브 가중치는 고정했고 외부 residual learner를 학습했으므로 native mechanism repair를 달성했다고 표현하지 않는다.

근거: `physical_causal/results/results.json`, `risk_diagnostics.json`, `README_KO.md`, `METHOD_KO.md`.

### TwinResolve

새 query learner를 과거에 노출된 paired simulator bank에 적용했다. 원래 calibration CSV가 없으므로 새 simulator cohort를 생성하지 않았다. B는 같은 64개 support panel에서 과거에 만든 32-fleet mean이며 새로운 독립 검증이 아니다.

Decomposed query의 unmet demand는 8.898871840 kWh/session, fixed-query joint16은 8.915590140이었다. 차이는 -0.0167183, 기술적 paired interval은 [-0.0272413, -0.0064009]다. 같은 action learner의 uniform query 대비도 개선 신호가 있었다. Electricity cost는 +USD0.0073548/session 증가했다.

새 방법의 핵심인 decomposition과 budget context의 기여는 훨씬 작았다. Learned local query 대비 차이는 -0.0013141, direct-total query 대비 -0.0005904 kWh/session이며 두 구간 모두 0을 포함했다. 따라서 학습형 관측 선택은 후속 연구 가치가 있지만 새 분해 모듈의 추가 성능 기여는 미확인이다. 원본·v0.2 기준선을 교체하지 않는다.

Outcome-aware oracle은 미래를 알고 B/Q만 제한하며 전력 비용 guard를 적용하지 않는 완화된 상한이다. Oracle headroom을 현실적인 비용 내 학습 가능한 기회라고 해석하지 않았다.

근거: `twinresolve/results/results.json`, `posthoc_ablation_comparisons.json`, `README_KO.md`, `METHOD_KO.md`.

### MAPSCALE

새 합성 sequence 64개에서 current-only F1은 0.984571, aligned temporal은 0.985960, broken-correspondence는 0.983201이었다. 이 제한된 관측 환경에서는 시간적 대응 정보의 추가 가치가 있었다.

새 correspondence gate는 F1 0.985387로 current-only보다 +0.000815 높았다. 그러나 correspondence 조건을 뺀 같은 directional gate는 0.985388, ungated joint model은 0.986538이었다. 새 핵심 모듈이 단순 비교군을 이긴다는 근거가 없어 REJECTED로 판정했다.

Guard 24 roots로는 목표로 한 작은 added-harm rate를 통계적으로 확인할 수 없었다. Formal fallback은 always-current이며 correction policy에 위험 보장을 부여하지 않았다. Test의 576개 frame pair 모두에서 단순 shift가 정확히 추정되었으므로 motion correspondence failure에 대한 robustness를 실증한 결과도 아니다. 실제 backbone, 실제 video, 긴 occlusion 뒤 object permanence는 검증하지 않았다.

근거: `mapscale/results/results.json`, `guard_results.json`, `verification.json`, `METHOD_KO.md`.

### PrePlan

새 synthetic test 512 scenes에서 witness contrast와 joint calibration, closure를 평가했다. 대표적으로 미리 정한 alpha 0.10에서 closure는 일부 하한을 올렸지만 같은 joint calibration의 no-closure와 비교해 선택 행동을 한 개도 바꾸지 못했다. Joint quantile은 absolute-only의 1.485배로 커졌다.

후보의 평균 3초 진행 거리는 21.21094 m, time-covariance ellipse는 21.22266 m였고 차이 구간은 0을 포함했다. 두 정책의 false greenlight는 0/512였지만 이는 위험 0의 증거가 아니다. 고정 정책과 iid synthetic scenes를 가정한 단측 exact binomial 95% 상한은 약 0.5834%다.

강한 단순 point predictor도 추가했다. Agent-type 두 scalar shrinkage의 8초 ADE는 2.08306 m, 기존 v0.2 residual은 2.08555 m였다. Residual의 명확한 우위가 사라졌으므로 기존 개선을 복잡한 새 알고리즘의 필수 효과라고 해석하지 않았다.

Trajectory tube는 alpha 0.10에서 3초 circle/ellipse coverage 84.38%/85.35%, 8초 complete-scene coverage 82.57%/85.71%로 nominal 90%보다 낮았다. Decision lower-bound coverage와 trajectory coverage는 다른 event다. 높은 전자를 이용해 후자의 부족을 감추지 않았다. 후보의 채택 판정은 IMPLEMENTED_EVALUATED_REJECTED다.

근거: `preplan/results/results.json`, `verification/numeric_replay_audit.json`, `METHOD_AND_RESULTS_KO.md`.

## 3. 실행한 방법과 후속 component를 구분

| 항목 | 설계 | 구현 | 학습·파일럿 | 현재 채택 |
|---|---|---|---|---|
| PC response-aligned diagnostic/acquisition | 완료 | 완료 | 완료 | 진단 신호만 지지; acquisition 개선 미확인 |
| Twin budget-coupled decomposed query | 완료 | 완료 | Historical replay 완료 | Query 학습 신호만 지지; 새 분해 효과 미확인 |
| MAP directional correspondence gate | 완료 | 완료 | 새 synthetic pilot 완료 | 새 margin 모듈 미채택 |
| PrePlan witness contrast closure | 완료 | 완료 | 새 synthetic pilot 완료 | 추가 의사결정 효과 미확인 |
| MAP realized utility-contrast target | 완료 | Target component 완료 | 미실행 | NOT VERIFIED |
| PrePlan sparse witness-edge calibration component | 완료 | Component 완료 | 미실행 | NOT VERIFIED |

마지막 두 항목은 실패 원인을 바탕으로 구체화한 후속 방법이다. 기존 test 결과를 보고 재학습하거나 다시 평가하지 않았다. 작은 algebraic/interface tests만 수행했으므로 성능이나 coverage 개선을 주장하지 않는다. 후속 실험에는 새 protocol과 evaluation roots가 필요하다.

## 4. 원래 JD의 gap과 연결되는 범위

이 표는 World Mechanics JD의 기술 책임과의 정성적 연결이다.

| JD에 연결되는 책임 | 이번 자료가 실제로 더 보여주는 역량 | 아직 입증하지 못한 부분 |
|---|---|---|
| 내부 표현을 찾아 시험·검증 | PC의 native-path ablation, response-aligned failure diagnostics, negative control | 학습된 물리 causal abstraction, 자연스러운 factor intervention, mechanism faithfulness |
| White-box failure diagnostics | PC의 내부 feature와 observation baseline 비교, 실패 원인 분리 | 큰 물리 foundation model에서의 재현 |
| Interpretability-informed training loop | 진단을 selection과 외부 residual training에 연결한 실행 코드 | native training 개선이나 internal mechanism repair의 확인된 효과 |
| Video/sensor/time-series 연구 | 각 원본과 연결된 작은 synthetic 또는 archived simulator 실험 | 실제 multimodal data의 동일 효과, production behavior |
| 고객 제약과 상업적 가치 | Twin 예산/비용 tradeoff, PrePlan decision-margin proxy, MAP correction harm audit | 실측 latency·관측 비용, 실제 고객 검증, 실차 안전성 |
| 실험 엄밀성과 빠른 반복 | 강한 단순 비교군, frozen protocol, failed ablation 보존, 재현 코드 | 논문 채택, 공개 peer review, 대규모 성과 |

따라서 이번 개발은 연구·평가 실행 근거를 강화했지만 JD의 모든 핵심 gap을 해결했다고 판단하지 않는다. “새 알고리즘으로 성능 향상”을 확정적으로 주장할 단계는 아니다.

## 5. 다음 실행의 우선순위

PC는 가장 먼저 내부 진단의 증분 예측 가치를 더 강한 observable learner, fold-local shuffled control, matched inference cost 아래 확인할 가치가 있다. Acquisition의 다음 목표는 error magnitude가 아니라 실제 learning utility여야 하며, diagnostic score가 높다는 이유만으로 더 어려운 자료를 고르는 오류를 반복하지 않아야 한다.

Twin은 learned local query를 주요 기준선으로 남긴다. 누락된 source calibration을 복구하고 새 support/future와 실제 비용으로 검증할 때까지 decomposition의 작은 우위를 확대 해석하지 않는다. Random-mask training을 실제 policy-state 분포와 맞추는 변경은 train data에서만 고정해야 한다.

MAP은 signed posterior sensitivity와 실제 edit utility를 구분하는 것이 다음 질문이다. 별도 target component는 aligned action과 broken action이 같으면 contrast가 정확히 0이 되도록 정의했다. 실제 label이 있는 training data에서 그 target을 학습하고 no-margin/ungated comparator를 이겨야 의미가 있다.

PrePlan은 모든 pair를 무조건 calibration에 넣는 비용이 컸다. 후속 sparse component는 predicted witness의 안정성으로 edge를 골라 calibration 부담을 줄이는 가설을 구체화한다. Threshold는 training 자료로 정해 고정하고, 같은 sparse graph에서 coherent node-difference와 learned contrast를 비교해야 한다.

## 6. QA, 초기안과 최종안

45개 property/interface tests가 통과했다. PC, MAP, PrePlan은 저장된 fitted models 또는 coefficients에서 prediction을 다시 계산했고 기록된 재생 오차는 0이다. Twin은 portable model export의 prediction 표본과 대표 policy를 재생하고, 전체 2,304개 panel plan 및 3,840개 metric row를 검사했다. 수치 재계산 오차는 0이다. 이는 실험 내용의 재현성 검사이며 모델이 좋은 연구 결과를 달성했다는 판정과는 별개다.

보존 상태는 `verification/original_preservation.json`에 있다. v0.2의 171개 비캐시 파일과 원래 7개 ZIP의 해시가 모두 동일했다. 검증된 기존 프로젝트 성과는 변경하지 않았다.

초기안과 수정 내역도 함께 제공한다. PC의 audit 출력/roundoff 수정, MAP의 실행 전 static-review draft, PrePlan의 중복 closure 초기 설계와 수정 이유, Twin oracle headroom의 비용 제약 설명 보완을 별도 보존했다. 검증 과정의 수정이 성공한 새 실험처럼 보이지 않도록 실행 수치와 분리했다.

## 7. 파일 안내와 재현

각 프로젝트 폴더의 METHOD 또는 METHOD_AND_RESULTS 문서를 읽으면 수식, 선행연구 비교, 실험 조건, 반례 및 판정을 확인할 수 있다. `results/`에는 실제 모델·예측·선택·평가가 있고, 원본에서 필요한 최소 코드 snapshot과 해시를 함께 넣었다. 대형 원본 archive 전체를 중복 포함하지 않았다.

Python 환경은 `requirements.txt`, `RUNTIME.json`에 기록했다. `python3 run_qa.py`는 학습을 다시 하지 않고 property/interface tests를 실행한다. 전체 pilot의 재현 경로는 각 프로젝트 문서에 따로 설명했다. 동일 seed 재현은 독립적인 새 과학적 검증이 아니다.

모든 실행은 CPU 환경에서 수행했다. GPU training은 수행하지 않았다.
