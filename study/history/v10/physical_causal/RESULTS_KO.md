# Physical-Causal v0.10 실행 결과와 독립 재검증

## 최종 판정

강화된 strength-only 비교에서 기존 profiled 방향의 추가 우위가 재현되지 않았다. 사전 조건에 따라 추가 optimizer ablation과 더 복잡한 방향 학습은 중단했다. Factual에서 development가 선택한 configured-refined 정책만 새 calibration/test 최소 연구 gate를 통과했다. IIT는 development eligible 후보가 없었다. External observable risk gate는 평균 gate를 통과했지만 기존 tail gate를 통과하지 못해 NO_GO다.

기존 v0.9 factual PASS_PILOT_METHOD_ADVANTAGE, IIT NO_GO 및 v0.8 external NO_GO_COMBINED_GATE는 수정하지 않았다. 이 결과는 새 자료와 강화된 비교군에 대한 별도 v0.10 판정이다.

## 1. 실제 수행 범위

- Native 새 roots: 1,728. Discovery384, development192, calibration384, test768.
- External 새 roots: 8,960. Risk train1,280, threshold calibration1,280, confirmation6,400.
- Native 방향/encoder/adapter/head fit0, gradient evaluation0. 기존5방향 × checkpoint3 × representation2에 동일57alpha를 평가했다.
- External 기존 HGB2개와 residual3개는 동결했다. 관측 가능한16개 feature로 risk logistic model1개를 학습했다.
- 실제 본실험 실행시간 42.57초. 수치연산 thread1, GPU·remote compute 사용0.
- Code/protocol을 fresh root 생성 전에 동결했고, alpha 정책은 development 전, native 선택은 calibration 전, calibration 판정은 test 전에 저장했다. External threshold도 confirmation root 생성 전에 저장했다.

## 2. Native 새 test 결과

아래 모든 행은 같은 새 test roots에서 비교한다. Oldgrid는 같은 새 discovery 자료에서 기존 largest-feasible 규칙으로 고른 alpha이며, 원래 v0.9 결과를 다시 계산해 덮어쓴 값이 아니다.

| Representation | Policy | Raw effect MAE A | Identity MAE A | Identity CVaR90 A | Identity>0.1 root 수 /256 |
|---|---|---:|---:|---:|---:|
| factual | noop | 2.978841 | 0.000000 | 0.000000 | 0 |
| factual | weighted_oldgrid | 2.768258 | 0.036314 | 0.117059 | 14 |
| factual | weighted_refined | 2.586219 | 0.064412 | 0.205660 | 54 |
| factual | profiled_oldgrid | 2.631979 | 0.062162 | 0.187934 | 51 |
| factual | profiled_refined | 2.604064 | 0.066632 | 0.200979 | 61 |
| factual | profiled_tail | 2.647201 | 0.059486 | 0.179572 | 48 |
| factual | configured_oldgrid | 2.919539 | 0.054518 | 0.150837 | 44 |
| factual | configured_refined | 2.842987 | 0.025759 | 0.083723 | 4 |
| iit_identity | noop | 2.978841 | 0.000000 | 0.000000 | 0 |
| iit_identity | weighted_oldgrid | 2.639801 | 0.055804 | 0.167543 | 40 |
| iit_identity | weighted_refined | 2.514245 | 0.077903 | 0.238061 | 75 |
| iit_identity | profiled_oldgrid | 2.598567 | 0.068202 | 0.212734 | 63 |
| iit_identity | profiled_refined | 2.531532 | 0.084622 | 0.270719 | 83 |
| iit_identity | profiled_tail | 2.553418 | 0.080685 | 0.257921 | 74 |
| iit_identity | configured_oldgrid | 2.589441 | 0.063684 | 0.166967 | 53 |
| iit_identity | configured_refined | 2.427906 | 0.089657 | 0.237823 | 108 |

### 2.1 강화 비교군이 보여 준 것

Factual에서 profiled-refined minus weighted-refined effect는 +0.017845 A, IIT에서는 +0.017287 A다. 두 경우 모두 profiled의 error가 더 크다. Direction-advantage family-adjusted upper도 각각 +0.022290 A, +0.019181 A로 요구한 −0.02 A 미만을 충족하지 못했다. 따라서 동일한 기존8점 alpha 규칙에서 보였던 우위를 방향 자체의 우위로 확대할 수 없다.

Weighted refined는 기존 동일 방향 oldgrid보다 낮은 effect error를 얻지만 identity도 더 많이 사용한다. Factual identity0.036314→0.064412 A, IIT0.055804→0.077903 A다. 허용 상한이 같다는 것과 실제 달성 identity가 같다는 것을 구분해야 한다.

### 2.2 Tail 후보의 결과

Factual profiled-tail의 test identity mean0.059486 A와 CVaR90 0.179572 A는 weighted-refined의0.064412/0.205660 A보다 작다. 하지만 effect error는2.647201 A로 weighted-refined2.586219 A보다 크다. 초과율의 paired upper도+0.019531로0 이하 조건을 확인하지 못했다. Discovery의 tail 제약만으로 test의 모든 tail 지표 비악화가 보장되지는 않았다.

IIT의 profiled-tail은 test identity mean0.080685 A, CVaR90 0.257921 A로 weighted-refined0.077903/0.238061 A보다 크다. Calibration 절대 identity upper0.112848 A도0.1 A를 넘었다.

### 2.3 새 최소 gate를 통과한 정책의 범위

Factual configured-refined는 development에서 eligible한 유일 후보였다. 새 test effect2.842987 A, identity0.025759 A이며 calibration/test의 최소 gate를 모두 통과했다. Test identity upper0.029485 A, noop 대비 effect-difference upper−0.122110 A다.

이 정책의 checkpoint별 alpha는17:0,43:0.225,97:0이다. 세 checkpoint 모두에서 유효한 nonzero causal patch를 찾았다는 뜻이 아니다. 결과는 각 root에서 세 고정 checkpoint의 절대 error를 평균한 값이며 ensemble prediction error나 training-seed 모집단 보장이 아니다.

IIT는 development에서 어느 사전 지정 후보도 identity<=0.1 A 조건을 만족하지 못했다. Test 숫자가 좋아 보이는 후보가 있어도 test를 보고 재선택하지 않았다.

## 3. External risk gate

Risk training에는 harmful history/world label이 3개 /2,560개뿐이었다. Truth는 training label에만 사용했고 inference feature에는 사용하지 않았다. 이 희소성은 일반화 실패를 설명할 수 있는 진단이며 원인으로 확정한 것은 아니다.
Threshold calibration이 고른 threshold는 0.950097202. Confirmation fallback 비율은 1.3594%다. Whole four-command vector를 original HGB로 되돌렸다.

| Policy | A/B response MAE A | Response delta upper A | MSE delta upper A² | Tail delta point | Tail delta upper | Combined gate |
|---|---:|---:|---:|---:|---:|---|
| hgb | 2.034386 | 기준 | 기준 | 0 | 기준 | 기준 |
| projected_hgb | 2.032340 | -0.001132 | -0.005900 | 0.000000 | 0.004131 | FAIL |
| radial_0.20 | 1.982572 | -0.044133 | -0.014488 | 0.002812 | 0.010508 | FAIL |
| joint_0.20 | 1.978409 | -0.047029 | -0.010556 | 0.002969 | 0.010737 | FAIL |
| risk_gated | 1.979139 | -0.046312 | -0.011216 | 0.003281 | 0.010810 | FAIL |

Risk-gated policy의 response upper−0.046312 A, MSE upper−0.011216 A²,20cell MAE max upper0.051851 A는 각각 기존 평균 gate를 통과했다. 그러나 tail difference upper0.010810은 기존 허용0.005를 초과했다.

Joint0.20의 harm26/avoid7이 gated에서 harm26/avoid5로 변했다. 해로운 threshold crossing은 줄이지 못하고 원래 피하던 crossing2개를 잃었다. 그 결과 tail point difference도0.002969에서0.003281로 증가했다. 평균 개선을 유지했다는 이유로 채택하지 않았다.

Original HGB의 shape violation histories4,029개 대비 risk-gated는16개다. Pointwise violation 비악화는 통과했지만, fallback 때문에 shape violation이0은 아니다. Projected HGB를 original HGB로 바꾸어 부르거나 original HGB 자체의 안전성을 주장하지 않았다.

## 4. 중단과 다음 연구 조건

1. Native profiled direction의 새 효과 우위와 guarded 우위가 모두 실패했다. 따라서 preregistered prerequisite에 따라 새로운 gradient-position/acceptance optimizer를 추가하지 않았다.
2. Native에서는 더 복잡한 방향보다 command별 generalization과 실제 deployment checkpoint 단위의 guard 설계가 먼저다. 새 설계는 별도 future protocol과 새 confirmation 자료가 필요하다.
3. External에서는 risk model이 harmful events를 실제로 찾아내는지, fallback이 avoidance를 잃게 하는지를 분리해야 한다. 현재 confirmation으로 threshold를 다시 고르지 않았다.
4. Causal specificity, 유일한 causal subspace 식별, 현실 데이터 일반화, 알고리즘 참신성은 NOT VERIFIED다. 이번실험의 실패를 새로운 연구 성과로 전환하지 않는다.

## 5. QA와 보존

Read-only verifier 전체검사: PASS. Native 저장 root metric 재계산 최대오차 0.0.
- 과거 모든 accessible physical root ID 및 앞64bit seed key와 새10,688roots의 중복0, split간 중복0.
- 기존8alpha 포함,57개 공통 후보 수, discovery argmin과 tail 제약 선택을 모두 재검산.
- Calibration/test native gate, external fallback prediction, conservative tail interval 재현.
- Frozen code/source hash와 선택·calibration·test 순서 확인.
- Post-freeze 방법·threshold·데이터·gate 변경0. 본실험 실패 재시도0.
- Preflight의 잘못된 과거파일 경로 조회1회는 CHANGE_LEDGER.json과 PREOUTCOME_FIRST_ATTEMPT_ERROR.txt에 보존. Fresh data 생성이나 학습 이전이며 과학적 결과에 영향 없음.

이 보고서는 결과 설명만 작성하며 frozen code, 원시 데이터, 선택 정책, gate를 수정하지 않는다.
