# 네 프로젝트 v0.4 구현과 검증 결과

2026-11-24

## 1. 완료한 작업과 최종 판단

앞서 제안한 개선 방향을 Physical-Causal, MAPSCALE, TwinResolve, PrePlan의 별도 v0.4 코드로 구현하고 실제 비교 실험을 수행했다. 새로운 모델을 항상 채택하는 방식으로 진행하지 않았다. 각 단계에서 중요한 기존 성능, 단순한 강한 비교군, 입력 정보와 데이터 분리, 위험 기준을 확인하고, 근거가 부족한 확장은 정해진 조건에서 중단했다.

이번 작업에서 가장 분명한 성과는 다음과 같다.

- Physical-Causal은 동일한 작은 모델에서 paired-response 목적함수의 효과를 분리했고, physical intervention의 시점과 상태 조건을 명확히 했다. 내부 표현 해석에서 identity leakage를 드러내는 검증도 구현했다.
- MAPSCALE은 삭제되던 과거 정보를 보존하고, 관측 유효성과 수정 필요성을 별도로 모델링했다. 과거 정보를 그대로 복구하면 어떤 조건에서 오히려 해로운지도 확인했다.
- TwinResolve는 서로 섞여 있던 입력 정보와 학습 target을 분리해 비교했고, 정책 상태 추가 학습과 두 조회의 상호작용을 실행 가능한 형태로 만들었다. 독립 검토에서 발견한 비교 조건의 차이도 보완했다.
- PrePlan은 3초 의사결정과 8초 예측 목표를 분리하고, 방향·시간을 반영한 공분산과 별도 정책 위험 검증을 구현했다. 공분산만으로 만든 coherent graph가 이득을 낼 수 없는 구조적 한계를 수학과 실제 배열로 확인했다.

그러나 네 프로젝트에서 새 복합 알고리즘이 기존 강한 기준선을 안정적으로 대체한다는 결론은 얻지 못했다. 일부 지표는 좋아졌지만 보호해야 할 성능이나 위험 기준을 통과하지 못한 경우가 있다. 소프트웨어 검수의 PASS와 연구 가설의 성공, 정책 채택을 구분했다.

기존 v0.3의152개 파일, v0.2의171개 파일, 원천 archive9개의 SHA256은 모두 그대로다. 이번 결과를 확정된 실세계 성과로 추가하지 않았다. 증거는 verification/baseline_preservation_after.json에 있다.

## 2. 실제 수행 범위

| 프로젝트 | 실제 구현·실험 | 데이터 범위 | 최종 상태 |
|---|---|---|---|
| Physical-Causal | Strong observable/internal 비교, paired MLP, query-time donor와 subspace controls | 새 synthetic roots, 기존 고정 native checkpoints3개 | 전체 채택 보류, acquisition STOP |
| MAPSCALE | Raw past 보존, quality 분리, factorized gate, 단순 혼합·ordinary 비교, 위험 guard | Train100, selection50, guard2,500, test100 synthetic roots | 원래 위험 기준 유지, 인증 정책은 current fallback |
| TwinResolve | 동일 target2×2, cross-fitted 상태 수집, matched random augmentation, pair head, Q2 support control | 기존256 training panels와 historical OOD64/ID32 | Historical exploratory 결과 보존, 기존 기준선 유지 |
| PrePlan | 목적별 모델 선택, PSD covariance,10회 calibration 반복, graph no-gain 검증, LTT guard | 새 synthetic scenes10,624개 | 작은 covariance 후보와 guard 구현 보존, graph STOP |

모든 실행은 CPU와 제한된 BLAS/OpenMP thread로 진행했다. 실세계 영상, 실차 closed-loop 주행, 고객 운영 배포 또는 대규모 foundation model 재학습의 성과로 확대하지 않는다. 정확한 Python와 라이브러리 버전은 verification/runtime_versions.json에 기록했다.

## 3. Physical-Causal

### 3.1. 내부 정보의 추가 가치를 더 엄격히 비교했다

단순 observable 특징만 사용하는 비교는 explicit output contrasts가 이미 제공하는 정보를 내부 특징의 효과처럼 보이게 할 수 있다. 이번에는52개 strong observable 특징을 제공한 뒤8개 internal intervention 특징을 추가했다. Fold 안에서 섞은 internal control도 포함했다.

새 test에서 primary diagnostic MSE는 strong observable5.824721 A², internal 추가5.767691 A²였다. 상대 감소는0.9791%지만95% CI는[−1.3789%,3.2320%]다. 강한 observable를 넘는 추가 정보 가치가 확인됐다고 할 수 없다. Calibration에서도 개선 조건을 통과하지 못했다.

### 3.2. Paired-response 목적함수는 특정 목표를 개선했다

같은481-parameter MLP에서 initialization, epochs, labeled roots를 맞추고 loss만 변경했다. 선택 계수는 development에서0.25였다.

| 지표 | Pointwise MLP | Paired MLP | 차이와 해석 |
|---|---:|---:|---|
| A/B response MAE | 2.151803 A | 1.905825 A | −0.245978 A,95% CI[−0.313129,−0.173225] |
| Ordinary factual MAE | 0.999926 A | 1.056413 A | +0.056486 A,95% CI[0.005853,0.108434] |

Response의11.4312% 감소는 같은 pointwise MLP 대비다. Ordinary factual 오차의 CI 상한이 사전 margin0.1 A를 넘어 전체 채택 조건은 실패했다. 성능이 좋아 보이도록 margin을 넓히지 않았다.

같은 training labels의 기존 HGB는 response MAE1.913968 A였다. Paired MLP와의 차이−0.008143 A의 CI는[−0.118572,+0.110012]로, HGB보다 좋다는 근거도 없다. 이 비교는 사후 문맥 분석이며 원래 gate를 바꾸지 않는다.

### 3.3. 물리 개입과 내부 patch를 구분했다

Query 시점의 s8,t,c를 맞추면서 p를 바꾸는 유효 donor histories를 만들었다. 최종 상태 일치 오차는8.88×10⁻¹⁶ 이하였다. 이를 이용해 rank1/2 alignment와 random, output-sensitive, full-source, identity control을 평가했다.

학습한 rank2 patch는 random보다 좋았지만, 학습하지 않은 commands에서 output-sensitive control보다 effect MAE가0.040968 A 높았다. Identity-p에서는 바뀌지 않아야 할 효과에0.940038 A 오차가 생겼다. 물리적으로 유효한 donor를 만들었다는 사실은 부분 교환된 activation이 on-manifold라는 증거가 아니다.

따라서 mechanism discovery를 주장하지 않는다. 이런 구분은 [DAS](https://proceedings.mlr.press/v236/geiger24a.html)와 [subspace patching의 interpretability illusion 연구](https://proceedings.iclr.cc/paper_files/paper/2024/hash/70b8505ac79e3e131756f793cd80eb8d-Abstract-Conference.html)가 다루는 핵심 문제와 연결된다.

### 3.4. 유지할 부분과 중단한 부분

Strong observable controls, paired loss 구현, 개입 시점 정의, identity 검증은 유지할 가치가 있다. Current-error/utility acquisition은 calibration의 선행 조건이 실패해 추가 fitting0회로 중단했다. 이를 완성된 utility acquisition 성과처럼 표현하지 않는다.

다음 독립 연구는 ordinary factual 성능을 보호하는 제약형 paired objective 또는 손실 가중 전략을 새 development/calibration에서 검증하는 범위가 적절하다. 현재 test를 반복적인 tuning 자료로 재사용하지 않는다.

상세 증거: physical_causal/RESULTS_KO.md, results/results.json, QA.json.

## 4. MAPSCALE

### 4.1. 정보 손실 문제를 실제 구현으로 수정했다

기존 photometric gate 밖에서 과거 특징을 현재 특징으로 덮어쓰면 gate만 완화해도 원래 정보를 복구할 수 없다. Raw warped past를 별도로 유지하고 in-bounds, photometric error, current quality, past quality를 분리했다. 같은 용량의15-feature 비교와 추가 quality 특징 비교를 구분했다.

이번 새 synthetic regimes에서는 raw temporal 자체가 legacy temporal보다 전체 root F1이0.004872 낮았다. Current corruption과 both-corrupt 조건에서는 raw temporal이 나았지만, visibility-change에서0.997086→0.965001로 크게 나빠졌다. 정보 보존은 이후 판단을 가능하게 하는 구조이며, 모든 과거 정보를 무조건 믿어도 된다는 뜻은 아니다.

### 4.2. 복합 gate의 성공을 전제하지 않았다

세 seed 모두 사전 후보군에서 current/quality-joint50:50 mixing, threshold0.45를 선택했다. Main test에서 selected policy의 root F1은0.983623, current0.5 기준선은0.980480이었다. 차이는+0.314257pp, descriptive95% CI[+0.274917,+0.355972]pp였다.

Factorized candidate는 선택된 단순 정책보다 F1이0.000449 낮았다. 다만 sampled pixels100,000개 중 실제 OOF action disagreement는110~123개, invalid condition은3~9개뿐이었다. Invalid branch는 최소50개 조건을 충족하지 못해 사전 정의된 global-utility fallback을 사용했다. 완전히 학습된 모든 factorized 방법을 반증한 결과로 확대하지 않는다.

Main 비교에서는 mixing에 threshold grid가 주어졌고 pure current는0.5에 고정되어 있었다. 따라서 위 이득 전체를 temporal fusion의 효과로 분리할 수 없다. 이 누락된 조건을 별도 동결 설계와 새로운100개 test roots의 threshold-control supplement로 확인했다. 기존 selection에서 current-only도 모든 seed에서0.45를 선택했다.

새 test의 F1은 current0.5에서0.977677, current0.45에서0.979903, mixing에서0.980071이었다. Mixing과 같은 threshold의 current 사이 차이는+0.01688pp, descriptive95% CI[−0.04995,+0.06088]pp로0을 포함했다. 따라서 main gain의 상당 부분은 threshold 조정과 양립하며, temporal fusion의 독립적 우위는 미확립이다. 이 supplement의 F1은 foreground 조건을 충족한99개 roots, 위험 지표는100개 전체 roots에서 계산했다. 결과와 범위는 mapscale/ADDENDUM_THRESHOLD_CONTROL_KO.md에 있다. Main 결과와 formal guard는 변경하지 않았다.

### 4.3. 위험 상한은 통과하지 못했다

Lost-TP limit0.01, added-FP limit0.002, family delta0.05를 유지했다. 세 seed와 두 위험의 여섯 검정에 delta/6을 배정하고2,500개의 독립 root 단위로 검증했다.

Added-FP의 관측 평균은약0.000053~0.000064였지만, KL 상한은0.002163~0.002203으로0.002를 넘었다. 이는 실제 위험이 반드시 기준보다 높다는 증명이 아니라, 해당 상한을 보장할 근거가 부족하다는 뜻이다. 따라서 certified policy는 원래 current-only0.5 기준선으로 돌아갔다. 인증된 정책의 F1이 개선됐다고 보고하지 않는다.

Foreground가 없는 guard root1개에서 F1/FN rate가 None인 점을 평균 집계가 처리하지 못했다. 최초 실행은 test 생성 전에 멈췄다. 교정은 정의되지 않은 metric의 유효 분모를 표시하는 데 한정했고, 같은 모델과 선택을 재사용했다. 위험 검증은 그 root를 포함한 전체2,500개를 유지했다. 초기 코드·로그·모델은 initial_attempt/에 보존되어 있다.

### 4.4. 다음 복잡도는 추가하지 않았다

Region-F1 extension은 development prerequisites가 실패해 NOT_EVALUATED다. F1을 직접 최적화하는 발상 자체는 [기존 F-measure 연구](https://www.jmlr.org/papers/v15/waegeman14a.html)와 연결되며, 새 이름만 붙여 신규 알고리즘으로 간주하지 않는다.

다음 연구의 우선순위는 invalid-correspondence와 실제 correction event의 training support를 확보하는 것이다. 이때 학습에서 event를 더 자주 표집하는 것과 실제 목표 분포의 guard/test를 유지하는 것을 구분해야 한다. 이번 결과에 맞춰 guard 크기나 허용 위험을 사후 조정하지 않았다.

상세 증거: mapscale/RESULTS_KO.md, results/guard_results.json, results/training_evidence.json, QA.json, verification/mapscale_independent_review.json.

## 5. TwinResolve

### 5.1. 입력과 target의 혼동을 제거했다

Local/full 입력과 total/decomposed target을2×2로 비교했다. Local과 full 모두 같은 전체 panel benefit을 학습한다. Decomposed는 adaptation benefit과 budget-feasible reallocation benefit을 나누어 학습하며 두 항은 전체 benefit으로 정확히 합쳐진다.

고정 price0/threshold0의 historical B에서 결과는 다음과 같다. 단위는 unmet kWh/session이고 음수 차이가 유리하다.

| 후보−기준 | 차이 | 95% descriptive CI |
|---|---:|---|
| total_full−total_local | −0.001112 | [−0.005457,+0.002874] |
| decomp_full−total_full | +0.000331 | [−0.004572,+0.005152] |
| aggregate_total−total_full | −0.002240 | [−0.006411,+0.002193] |

예산 문맥, target 분해, 상태 추가 학습 각각의 우위는 확인되지 않았다. Aggregate total의 비용은+0.001588 USD/session 높아졌으므로 unmet의 작은 점 추정만으로 전체 개선이라고 할 수 없다.

### 5.2. 정책 방문 상태와 같은 양의 무작위 상태를 비교했다

두 outer fold와 각 fold 안의 두 inner fold를 사용해 held-out root가 action teacher와 query collector 양쪽 fitting에서 제외되도록 했다.128개 panel에서1,008개 상태를 수집했고, 같은 root·stage·가격·view 구성·행 수를 가진 무작위 대조군을 추가했다.

고정 조건에서 on-policy total−matched-random total은−0.002139 kWh/session, CI[−0.005973,+0.001561]이었다. 같은 양의 무작위 augmentation을 넘는 이득은 확인되지 않았다. 상태 분포를 학습에 반영하는 접근은 [DAgger 선행연구](https://proceedings.mlr.press/v15/ross11a.html)와 연결되지만, 이번 단 한 번의 수집에 원 논문의 수렴 보장을 적용하지 않는다.

### 5.3. 두 조회의 상호작용을 실행했고 비교 조건도 보완했다

첫128개 training panels에서 두 조회 조합의 oracle 추가 이득이0.025521 kWh/panel, positive complementarity 비율이28.125%로 선행 조건을 통과했다.112개 유효 쌍의 paired outcome target을 학습했다. 이 단계의 oracle 이득은 미래를 아는 학습 진단이다.

독립 검토에서 최초 greedy comparator가4-query 상태로 학습된 채 초기 Q2를 받는 차이를 발견했다. 같은128개 roots의 Q2/Q1 상태로 학습한 head를 추가하고, pair 정책의 단일 조회 대안도 이 head를 공유하도록 했다. 그 결과 pair−greedy unmet은+0.002031 [−0.002815,+0.006523]로 우월성이 확인되지 않았다.

두 방법의 query cap은2로 같지만 pair에는 추가 head와 조합 labels가 있어 순수한 lookahead 효과만 분리한 실험은 아니다. Nongreedy acquisition 자체도 [기존 ACO 연구](https://proceedings.mlr.press/v235/valancius24a.html)가 있다.

Q2 supplement 동결 때 main output 파일은 이미 생성되어 있었다. 자체 fitting 전에 정한 설계 검토 보완이며 원래 main preregistration과 구분한다. 최초 docstring의 시점 오류를 수정하고 원본과 amendment를 남겼다.

### 5.4. 독립 확인에 필요한 자료는 아직 없다

원래 simulation_calibration.csv를 세 archive에서 복구하지 못했다. 다른 calibration.npz로 임의 대체하지 않았다. B는 기존 support에 대한32개 미래 fleet의 평균이며 새로운 support 집단이 아니다. 이 때문에 모든 결과를 historical exploratory로 제한하고 기존 기준선을 유지한다.

상세 증거: twinresolve/RESULTS_KO.md, results/results.json, state_control/, two_query_control/, QA.json, SUPPLEMENT_QA.json.

## 6. PrePlan

### 6.1. 의사결정 목적과 예측 목적을 분리했다

기존 네 point models를 고정한 상태로 새 development의3초 margin MAE로 agent shrinkage를 선택했다. 기존8초 forecast 선택인 residual 모델은 별도 보존했다. Final test에서 residual의3초 margin MAE가 조금 더 작았지만 test를 보고 선택을 바꾸지 않았다.

기존 frozen forecaster를 사용하는 독립 calibration/test10회 반복에서 nominal90% coverage의 평균은3초 circle90.39%, ellipse89.84%,8초 circle89.64%, ellipse90.99%였다.8초 circle의 최악 draw는83.05%였다. 평균이 약90%라는 이유로 특정 calibration instance의 undercoverage를 숨기지 않는다.

### 6.2. Direction-time covariance를 직접 사용했다

공유하는 agent의 오차라도 충돌 방향과 critical time이 다르면 효과가 달라진다. PSD를 유지하는 속도·가속도 residual covariance와 시간 잔차를 구현하고, 실제 min-margin residual에 대한 calibration을 적용했다.

768-scene test에서 covariance remainder의 평균 progress는21.671875m, HGB+geometry는21.609375m였다. 차이+0.0625m의 paired95% interval은[0,0.140625]m이다. 두 방법 모두 같은 두 scene에서 unsafe가 발생했다. Interval이나 퇴화한 risk bootstrap을 population 우월성의 증거로 해석하지 않는다.

OOF remainder를 추가해도 directional covariance와 action 결과가 같았다. 현재 증거에서는 해당 추가 성분의 독립적인 효용도 확인하지 못했다.

### 6.3. Coherent graph의 무이득을 확인했다

같은 PSD covariance에서 node와 contrast scale을 일관되게 계산하면 표준편차의 삼각부등식 때문에 한 node의 lower bound를 다른 node와 contrast를 거쳐 개선할 수 없다. Centers도 coherent하면 같은 q의 graph closure는 원래 node bound를 넘지 못한다.

실제 test에서도 closure gain은0m, action 변경은0/768이었다. Pair까지 joint calibration하면 q는1.604589→2.260743으로1.408923배 커졌다. 독립적인 contrast center나 검증된 anchor 없이 graph를 더 확장하는 작업은 중단했다. 이는 단순히 효과가 작았다는 경험적 결과보다 강한 설계상 제한이다.

### 6.4. 별도 정책 guard는 실제로 작동했다

Risk tolerance1%, familywise delta0.05, 정책4개를 고정하고 독립 guard1,024 scenes에서 선택한 실제 action의 unsafe 사건을 검정했다. Fallback도 loss에 포함하도록 구현했다.

| 정책 | Guard unsafe | p-value | 판정 |
|---|---:|---:|---|
| Covariance q0 | 10/1,024 | 0.552892 | 실패 |
| Covariance q0.5 | 5/1,024 | 0.057655 | 실패 |
| Covariance q1 | 2/1,024 | 0.002197 | 통과 |
| HGB+geometry q1 | 1/1,024 | 0.000385 | 통과 |

통과한 두 정책의 guard progress가 동률이라 고정된 순서로 covariance q1을 골랐다. 성능 우승으로 표현하지 않는다. 이 선택 방법은 [Learn then Test](https://arxiv.org/html/2110.01052v5)의 finite-family 위험 검정 원리와 연결된다. 조건이 성립하는 synthetic 모집단에서 선택 정책의 위험을 다루며, 모든 행동의 margin이나 실제 도로 안전을 보장하는 주장은 아니다.

상세 증거: preplan/RESULTS_KO.md, results/stability_results.json, results/guard_selection_before_test.json, QA.json.

## 7. 검증 수준과 참신성

| 항목 | 이번 작업에서의 상태 |
|---|---|
| 실제 구현과 실행 | 완료 |
| 저장된 예측·행동에서 수치 재생 | 각 프로젝트에서 완료 |
| 원본 보존 | 해시 비교 PASS |
| 기존 강한 기준선 대비 일관된 새 알고리즘 우위 | NOT ESTABLISHED |
| 새로운 실세계 성과 | NOT VERIFIED |
| 새로운 foundation model 학습 또는 native interpretable training loop | NOT VERIFIED |
| 세계 최초 알고리즘이라는 주장 | NOT VERIFIED |

참신성을 위해 연구 가설과 비교 구조를 발전시켰다. 그러나 기존 기법에 새 이름을 붙이거나 모듈을 늘리는 일을 연구 기여의 증명으로 사용하지 않는다. 이번 코드의 구체적인 target, 제약, 평가 방법은 다음 독립 연구의 기반으로 보존한다. 성공을 입증하지 못한 부분은 그대로 남긴다.

## 8. 초기 상태, 오류와 수정 보존

| 프로젝트 | 초기 문제 | 교정과 보존 |
|---|---|---|
| Physical-Causal | QA stdout의 NumPy boolean JSON serialization | 출력만 교정, 수정 전 코드와 QA 보존, 본 실험은 교정 후 실행 |
| MAPSCALE | Foreground-empty root의 undefined metric 평균 | 같은 모델·정책에서 집계만 교정, 최초 코드·로그·모델·선택 보존 |
| PrePlan | Unit fixture32 scenes가 한 agent type의 최소 표본을 충족하지 못함 | 모델 검사는 유지하고 fixture128 scenes로 수정, 최초 fixture·오류 보존 |
| TwinResolve | Q2 supplement 최초 docstring의 동결 시점 표현 | 실제 machine flag에 맞춰 문서만 교정, 최초 코드·protocol과 amendment 보존 |
| TwinResolve | 미래 fallback 호출 시 요청한 Q2 cap을 잃을 수 있는 일반 인터페이스 | 이번 결과에는 발생하지 않음 확인, 별도 budget-preserving API와 tests 추가 |

최초 결과와 교정 결과를 덮어써 섞지 않았다. 오류를 고치면서 모델을 재선택하거나 test를 유리하게 바꾸지 않았다. 보완 대조군은 원래 연구와 구분된 자체 protocol과 scope를 가진다.

## 9. 패키지에서 확인할 내용

- 각 프로젝트 README_KO.md: 실행과 파일 안내.
- 각 프로젝트 METHOD_KO.md: 목표, 알고리즘, 비교군, 통계적 계약.
- 각 프로젝트 RESULTS_KO.md: 성과와 실패 결과, 실제 데이터 범위.
- QA.json 및 별도 audit 결과: 소프트웨어와 수치 검증.
- Frozen protocol, fitted models, predictions, outcome arrays와 access logs: 실제 증거.
- Initial/initial_attempt/initial_design_metadata: 최초 오류 또는 시점 설명과 교정 전 자료.
- SOURCES_AND_CLAIM_BOUNDARIES_KO.md: 1차 문헌과 주장 범위.
- verification/: 원본 보존, 독립 검토, 실행 환경.

다음 버전에서는 지금 확인한 병목을 우선한다. Physical-Causal은 factual 성능을 보호하는 response 학습, MAPSCALE은 실제 disagreement/invalid 사건의 충분한 학습 근거와 threshold를 맞춘 비교, TwinResolve는 신규 support와 반복 future의 utility 안정성, PrePlan은 실제 데이터에서 작은 covariance 모델과 policy calibration의 재현성이 핵심이다. 현재 결과를 근거로 검증되지 않은 복잡도를 추가하거나 기존 성과를 교체하지 않는다.
