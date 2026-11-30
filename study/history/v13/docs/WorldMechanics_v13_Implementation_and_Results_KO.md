# World Mechanics v0.13: 성능 개선 구현과 검증 결과

작성일: 2026-11-27

## 1. 완료한 작업과 최종 결정

앞서 정한 성능 개선안을 Physical-Causal native/external, MAPSCALE, PrePlan, TwinResolve에 실제로 구현했다. 모델을 학습하고 새 데이터에서 비교했으며, 학습 목표나 수치 최적화에서 확인한 구체적인 문제는 최초 실험을 보존한 별도 후속 실험으로 점검했다. 기존 baseline의 5,458개 파일, 2,232,237,877 bytes는 모두 동일하게 유지됐다.

새 정책이나 모델로 기존 기본값을 대체한 프로젝트는 없다. 일부 성능 지표는 개선됐지만 각 프로젝트의 전체 사전 채택 조건을 통과하지 못했다. 따라서 이번 결과를 “모든 프로젝트의 성능이 향상됐다”라고 표현하지 않는다. 구현과 검수의 PASS, 일부 비교의 성능 개선, 최종 연구 채택은 다른 판정이다.

동일한 결정을 보존하면서 불필요한 checkpoint head 계산을 없애고 실제 실행 자원 수를 정확히 세는 TwinResolve inference adapter는 재사용 가능한 수정으로 남겼다. 새 학습 정책을 채택했다는 뜻은 아니다.

| 연구 축 | 실제 구현 | 핵심 관측 | 최종 처리 |
|---|---|---|---|
| Physical native | 관측 상태별 강도, rank2 방향 회전, 동일 입력·모수 수의 출력 대조군 | 회전 모델은 effect MAE가 크게 낮아졌지만 무변화 조건의 보존 상한이 기준을 넘음 | 기존 native 유지, 긍정적 효과와 실패 조건 모두 보존 |
| Physical external | raw/half/full의 local policy, 정확한 projection, paired-root 목적, 수렴·초기화 진단 | 세 행동 menu가 binary보다 response MAE가 높고 tail 기준도 실패 | 기존 external 유지 |
| MAPSCALE | canonical repair, root-F1 target, 문맥 보완, 기존·새 repair의 64개 선택지 | 최종 menu는 필요한 기존 repair 행동을 복원했지만 OOD 손실과 추가 비용이 남음 | 기존 v11/repair 유지 |
| PrePlan | 최종 ensemble 뒤 residual head, boundary loss, 내부 exact-q/hard-policy 검증 | 같은 구조의 ordinary loss보다 평균 progress +0.008789m, 전체 gate 실패 | 기존 정책 유지 |
| TwinResolve | 손실 가중 분류, 계수 공유, 세 행동 비용 학습, pilot 기반 label 배분 | 세 행동 ridge가 개발 기준을 통과했지만 독립 calibration에서 재현되지 않음 | 기존 정책 유지; 결정 보존 inference 수정만 재사용 |

이 보고서는 이번에 실행한 실험의 결과다. 기존 실제 데이터 연구의 성과, PHT LSTM RUL, Probabilistic/ABC Bounding-Box 연구를 수정하지 않았다. 신규 synthetic 결과를 실제 서비스 운영 성과로 추가하지 않았다.

## 2. 실행 범위와 증거의 단위

| 프로젝트 | 신규 고유 roots | 재사용 처리 | 실제 새 fitting |
|---|---:|---|---|
| Physical-Causal | 38,912 | 수렴 보완에서 training5,504, 마지막 초기화에서 training5,120 재사용. 신규 N에 중복 합산하지 않음 | optimizer11회 |
| MAPSCALE | 760 | 마지막 union 실험은 직전 training80 재사용, 새로운 eval200 생성 | HGB9개 |
| PrePlan | 15,360 | 기존 ensemble3개를 동결해 사용, head 데이터는 새로 생성 | head optimizer18회 |
| TwinResolve | 896 | 원래 predictor/teacher3개 동결, fit/dev/cal roots 새로 생성 | regression24개, classifier23개, optimizer12회 |

총 55,928개의 신규 root 생성 기록이 있지만 서로 다른 실험을 하나의 통계 표본 N으로 합치지 않는다. 한 root의 조건·world·command·frame·action·future 반복과 고정 checkpoint를 독립 표본으로 늘리지 않았다.

모든 모델 비교는 같은 평가 root 안에서 paired 방식으로 수행했다. 서로 다른 후속 실험의 raw 평균이 달라졌다는 이유로 성능 추세를 주장하지 않는다. 각 실험 행의 같은 데이터 대조군과 비교한다.

이전까지의 사실적 문제를 점검하는 데 사용한 데이터와 새 실험의 heldout 역할을 구분했다. 후속 실험에는 새 heldout roots를 사용했지만, 연구 과정 전체가 적응적으로 진행됐으므로 각 실행의 조정된 구간을 전체 실험 계열의 오류율 보장으로 해석하지 않는다.

## 3. Physical-Causal native

### 구현

Frozen rank2 subspace에 대한 강도를 입력 상태별로 조절하는 17개 모수 모델을 만들었다. 두 번째 모델은 동일한 강도에 작은 rank2 plane rotation을 더해 총34개 모수를 사용한다. 두 모델 모두 recipient/donor의 관측 history, command, frozen predictions와 representation 차이를 사용한다. 정답, latent regime, 평가 cell ID는 추론 입력에 들어가지 않는다.

강도 모델과 방향 모델 각각에 동일한 입력과17개/34개 모수의 출력 보간 대조군을 제공했다. 따라서 새로운 입력이나 학습 용량을 제공한 것만으로 내부 개입의 가치를 주장하지 않았다. Random, orthogonal, full-hidden 및 출력 개입의 discovery distortion-matched 비교도 유지했다. 실제 heldout distortion은 별도로 기록했다.

첫 실행의 gradient reduction 문법 오류는 fitting 전 preflight에서 발견해 바로잡았고 최초 source와 오류 로그를 보존했다. 이후200회 제한에서 일부 optimizer가 미수렴해, 같은 objective·feature·constraint·training data를 유지한 수렴 보완을 별도 실행했다. 이를 성능을 확인한 뒤 기준을 완화한 실험으로 처리하지 않았다.

### 수렴 보완 후 실제 결과

아래 값은 새 diagnostic confirmation768 roots, commands16/24의 같은 평가에서 계산했다. 16/24는 이번 fitting에서 제외했지만 과거 adapter 학습에서는 사용됐으므로 완전히 미관측 command였다고 주장하지 않는다.

| 방법 | Effect MAE, A | Absolute CF MAE, A | Mean null identity, A |
|---|---:|---:|---:|
| No-op | 2.927579 | 3.008750 | 0 |
| Frozen weighted alpha=.1 | 2.695931 | 2.758678 | 0.018672 |
| Conditional strength,17모수 | 1.766271 | 1.817281 | 0.010526 |
| Matched output,17모수 | 1.633292 | 1.712868 | 0.026449 |
| Conditional rotation,34모수 | 1.483341 | 1.533638 | 0.028914 |
| Matched output,34모수 | 1.627005 | 1.708446 | 0.026860 |

Rotation은 frozen weighted보다 effect MAE가1.212591 A 낮고, 같은34개 모수의 출력 보간보다0.143664 A 낮았다. 후자의 paired-root bootstrap q=.9975 상한은−0.109109 A다. Strength만 학습한 모델은 같은17개 모수의 출력 보간보다 약했다. 따라서 상태별 강도만으로 충분하다는 가설과 방향 변화의 효과를 구별할 수 있었다.

그러나 전체 채택 기준은 실패했다. Development에서 rotation은34모수 출력 대조군보다0.017003 A 높아 필요한 우위를 충족하지 못했다. Calibration의 worst null-cell/command 상한은0.123170 A였다. Confirmation의 같은 상한도0.110818 A로0.1 A 기준을 넘었다. Confirmation 점추정은0.087614 A이므로 점추정 자체가0.1 A보다 크다고 서술하면 안 된다.

첫200회 실행의 diagnostic confirmation gate는 PASS였고 identity 상한은0.083409 A였다. 이 긍정적 결과를 삭제하지 않았다. 다만 그 실행은 이전 development/calibration이 실패했고 optimizer도 미수렴했으므로 최종 승격 근거가 아니다. 후속 수렴 결과의 강한 평균 효과와 불안정한 보존 성능도 함께 남겼다.

### 해석

작은 조건부 방향 모델로 고정 backbone의 개입 효과를 크게 개선할 수 있다는 증거가 생겼다. 반면 “개입 대상이 아닌 물리적 상태는 충분히 보존된다”는 전체 조건은 충족하지 못했다. 따라서 인과적으로 유일한 표현 발견, 일반적 white-box reliability, 실환경 world model 제어의 완성으로 확대하지 않는다.

자세한 결과: `physical_causal/RESULTS_KO.md`, `solver_refinement/native/results.json`.

## 4. Physical-Causal external

### 구현과 projection 확인

Raw, 절반 보정 proposal, 전체 보정 proposal을 각각 선택하는 local policy를 구현했다. 보정 proposal은 기존 shape constraint와 raw로부터의0.2 A cap의 교집합으로 정확히 projection했다. Raw는 독립적인 행동이며, 교집합이 비어 있으면 기존 raw fallback을 유지했다. Raw와 feasible 출력을 임의로 섞고 전체가 shape-feasible하다고 주장하지 않았다.

Training에서 half/full projection이 같은 경우는4.913928%였다. 사전에 정한90% collapse 조건에 해당하지 않았으므로 projected learned-residual 방향 학습은 활성화하지 않았다. 해당 분기의 성능과 derivative QA는 NOT VERIFIED다. 선택지가 이미 대부분 다른데 추가 학습기를 붙이는 실험을 강행하지 않았다.

### 수렴 보완 후 실제 비교

Response의 실제 A/B 평가 roots는2,560개다. MSE와 tail은 전체6,400 roots다. 기존 helper의 `n_roots=6400` 메타데이터는 pool 크기이며 response의 유효 표본 수로 사용하지 않았다.

| 방법 | Response MAE, A | Raw 대비 MSE, A² | Tail 차이, pp | Harm / Avoid |
|---|---:|---:|---:|---:|
| Raw HGB | 2.032438 | 0 | 0 | 0 / 0 |
| Frozen v11 root | 1.980452 | −0.013462 | −0.078125 | 4 / 9 |
| Frozen v12 | 1.974877 | −0.003142 | +0.093750 | 10 / 4 |
| New binary | 1.975595 | −0.006438 | 0 | 9 / 9 |
| New raw/half/full menu | 2.005778 | −0.006013 | +0.031250 | 5 / 3 |

Menu는 binary보다 response MAE가0.030183 A 높았다. Paired95% 구간은[+0.024571,+0.035804] A다. Menu의 tail upper0.567594 pp도 기존0.5 pp 기준을 초과했다. 행동 수를 늘렸다고 실제 정책이 좋아지지는 않았다.

### 초기화 문제의 추가 점검

수렴한 menu의 training objective가 nested binary보다 나빴다. 이를 action-space의 실패와 곧바로 동일시하지 않고, binary에서 시작하는 마지막 warm-start 실험을 고정했다. 같은 training objective는−0.053181에서−0.067806으로 좋아졌고74회에 수렴했다.

그러나 새로운 development에서는 tail 보존과 필요한 response 개선을 동시에 만족하는 threshold가 없었다. 결국 exact raw fallback을 선택했다. 마지막 confirmation response2.024455 A는 같은 데이터의 raw와 완전히 같다. 이 결과를 새로운 예측 개선으로 세지 않는다.

자세한 결과: `physical_causal/RESULTS_KO.md`, `nested_start/external/results.json`.

## 5. MAPSCALE

### 처음 적용한2×2 구조

기존/관측-window 평균 보정 repair와 pair/root-F1 objective를 조합했다. Raw 확률과 정답은 그대로 유지했다. Root 모델은5개 pair에 대해32개의 raw/repair 구성을 실제로 조립한 뒤 얻는 root F1을 target으로 사용했다. 같은 root가 action32개 때문에32배의 독립 정보로 계산되지 않도록 학습 weight를 정규화했다.

첫 실험과 후속 실험에서 다음 두 문제를 training 데이터만으로 분리했다.

1. Canonical 입력이 같은데 frozen v11 대비 상대 gain은 brightness-sensitive 기준선 때문에 달랐다. 이 공통 offset은32개 후보 내부의 실제 순위를 바꾸지 않지만, zero-gain fallback과 비교할 때 영향을 준다. 후속 실험에 원래 관측 context와 기준선 행동 정보를 추가했다.
2. Canonical/raw32개와 v11만 있는 action menu는, training oracle조차 normal-clean-high에서 기존 repair보다7.8701 pp 낮았다. 부족한 행동을 feature 변경으로 복구할 수 없으므로 기존 repair도 선택지에 남겨야 했다.

두 실패 실행은 보존했다. 마지막 실험은 기존 repair/raw32개와 canonical repair/raw32개를 합친64개 menu를 사용했다. Absolute root F1을 학습하고 관측 context와 expert identity를 넣었다. 기존 repair와 v11 reference도 유지했다. 64개는 열거한 항목 수이며 all-raw 두 항목이 중복되어 action code는 최대63개다. 모든 pair에서 세 expert를 자유롭게 섞는243개 조합을 시험한 것은 아니다. 중복 항목의 학습 weight도 그대로 기록했다. 기존 훈련80 roots는 재사용하고 development40/calibration60/confirmation100은 새로 생성했다.

### 마지막 union menu 결과

아래 ID8 평균은 마지막 diagnostic confirmation의 같은100 independent roots에서 계산했다.

| 방법 | ID8 mean F1 |
|---|---:|
| Always raw | 0.421632884 |
| Original repair | 0.221390861 |
| Frozen v11 | 0.275375664 |
| Frozen v12 full19 | 0.429715134 |
| New union64 | 0.427439779 |

Union64는 raw보다0.580689 pp 높았고, 빠져 있던 기존 repair 행동을 복원해 normal-clean-high 보존 조건을 만족했다. 이는 이번 구조 수정의 실질적 성과다. 반면 같은 평가의 frozen v12 full19보다0.227536 pp 낮았다.

전체 gate는 실패했다. OOD clean-high는 v11보다10.2427 pp 낮았고 adjusted lower는−12.9988 pp였다. ID clean-high에서도0.18766 pp 손실이 남았다. Normal-noise-high의 평균은 양수지만 lower는−0.58886 pp였다. Development/calibration도 이미 실패했으므로 이후 확인 데이터는 진단용이며, 유리한 일부 수치만으로 승격하지 않았다.

실제 median runtime은 union87.47ms, original repair40.96ms, v1121.94ms였다. 이 timing은4개 roots에 한정되며 upstream probability-map 생성 비용은 제외했다. 두 repair를 계산하고 여러 구성을 평가하는 비용을 포함한 수치이며 속도 향상은 없다. 일부 action score가 싸다는 이유로 전체 시스템이 싸다고 보고하지 않는다.

첫 실험의 old-repair pair learner도 ID8에서 좋아 보였으나 OOD clean-high가 v11보다24.2733 pp 낮아 채택하지 않았다. 더 단순한 후보의 긍정적인 결과도 보존하되 OOD 실패를 함께 기록했다.

추가 진단에서 OOD clean-high의 no-reference argmax F1은0.350563이고 margin/fallback 적용 후는0.319206이었다. Raw/v11의0.421633과 비교하면 전체10.242729 pp 손실 중7.107032 pp는 후보 순위에서,3.135697 pp는 선택된 margin/fallback에서 더해진 산술 차이다. 이는 사후 기술 분석이며 인과 기여도 분해가 아니다. Fallback을 제거한 정책도 기준선보다 낮아, 이를 새 정책으로 채택하지 않았다.

세 MAPSCALE 실험의 source/model reconstruction QA는 PASS다. 새 고유 roots760, HGB fits9이며 재사용 training80을 신규 N으로 다시 세지 않았다. 세 실험에서 다른 roots를 사용했으므로 각 ID 평균의 차이를 직접적인 실험 간 개선량으로 계산하지 않는다.

자세한 결과: `mapscale/RESULTS_KO.md`, `context_followup/RESULTS_KO.md`, `union_menu/RESULTS_KO.md`.

## 6. PrePlan

### 실제 구조 변경

기존3개 ensemble을 동결한 뒤 최종 평균 center에80개 모수 residual head를 붙였다. 같은 최종 표현·feature·fresh data·cap0.5를 사용하는 ordinary loss와 boundary loss를 비교했다. Safe한 더 빠른 action의 거절과 unsafe action의 수용을 구분하고 training 내부의 exact q와 hard selector로 checkpoint를 선택했다.

모델을 고정한 뒤 외부 calibration1,024 roots를 생성하고 q를 고정한 뒤 evaluation2,048 roots를 생성했다. 각 replica의 training2,048은 fit1,024, inner calibration512, inner decision512로 나뉜다. 세 replica 합계15,360 roots다.

| Policy | Replica0 progress | Replica1 | Replica2 | Mean, m/root | Unsafe counts |
|---|---:|---:|---:|---:|---|
| Full unweighted | 21.641602 | 21.659180 | 21.515625 | 21.605469 | 2 / 1 / 4 |
| Frozen v12 ordinary | 21.650391 | 21.653320 | 21.544922 | 21.616211 | 2 / 1 / 4 |
| Fresh-data component ordinary | 21.615234 | 21.659180 | 21.568359 | 21.614258 | 1 / 1 / 4 |
| Final ordinary head | 21.621094 | 21.662109 | 21.574219 | 21.619141 | 1 / 1 / 4 |
| Final boundary head | 21.635742 | 21.647461 | 21.600586 | 21.627930 | 1 / 1 / 4 |

Final boundary는 같은 구조의 final ordinary보다 평균0.008789m 좋아졌고, 이 비교의 paired new unsafe는0/0/0이었다. 다만 full baseline과 frozen ordinary 대비 양의 progress는1/3 replica뿐이다. 두 기존 utility 비교군 대비 replica2에서 new unsafe가 각각1개 발생했다. Replica1의 changed-support truth-safe headroom도0.020508m로 요구치0.05m보다 작았다.

따라서 전체 development gate가 실패했고 confirmation은 실행하지 않았다. 세 optimizer가 수렴했다고 hard-policy의 최종 기준까지 성공한 것으로 표시하지 않았다. Replica1은 zero head를 선택했으므로 모든 replica에 비영점 boundary 수정을 채택했다고도 주장하지 않는다.

Fresh-data component 비교군은 총320개 모수이고 final head는80개 모수다. Frozen recipe는 학습 데이터도 다르다. 이들 모든 차이를 순수한 head 위치 효과라고 단정하지 않았다. 가장 직접적인 비교는 동일80개 모수와 같은 데이터의 final ordinary 대 final boundary다.

자세한 결과: `preplan/RESULTS_KO.md`, `preplan/FINAL_QA.json`.

## 7. TwinResolve

### 실제 학습 변경

D1 signed benefit 회귀에 대한 대조로 잘못 고른 비용 abs(D1)을 weight로 사용하는 분류기를 만들었다. 고정 checkpoint 간 공통 계수와 축소된 계수 차이를 추가했고, no_query/stage1/on_cost 세 행동의 상대 비용을 학습했다. 또 training-only pilot8 futures의 분산으로 root별 main labels8/16/24를 배분하는 ablation을 실행했다.

Main과 pilot은 공유 regime/history에 조건부인 별도 random streams다. 각 arm은 같은 평균 main16의 label budget을 사용하지만, 실제로는 모든 root에 main24를 생성해 두었으므로 시뮬레이션 시간 절약을 주장하지 않는다.

### 개발 단계의 개선과 독립 검증 실패

Fit384, development256, calibration256 roots를 새로 생성했다. 여섯 후보와 여섯 조건의 개발 비교에서 p5/c0.01의 three-action ridge만 모든 기준을 통과했다.

| 평가 | 비교군 | Candidate − comparator | One-sided upper |
|---|---|---:|---:|
| Development | no_query | −0.001585599 | −0.000598940 |
| Development | stage1 | −0.001308058 | −0.000401303 |
| Development | on_cost | −0.001502632 | −0.000400988 |
| Calibration | no_query | −0.001233174 | +0.000175369 |
| Calibration | stage1 | −0.000356817 | +0.001054019 |
| Calibration | on_cost | +0.000252288 | +0.002254014 |

목적함수는 기존 simulator의 기본 손실과 p가중 비용, acquisition penalty cQ/8의 합계다. 낮을수록 좋다. Calibration에서는 family alpha0.05/18을 사용했고 세 비교의 상한이 모두0보다 컸다. On_cost보다 평균값도 높아졌다. Confirmation은 실행하지 않았다.

Weighted sign과 기대 비용 모델은 일부 조건에서 상수 정책에 가까워졌다. 복잡해진 모델이 이용 가능한 관측 정보에서 항상 추가적인 가치를 찾은 것은 아니다. Adaptive future 배분도 일관된 정책 개선을 만들지 못했다.

### 실제 실행 코드 개선

요청하지 않은 두 checkpoint head를 불필요하게 계산하던 부분을 제거했다. 최종 inference.py는 요청한 head 하나만 평가하고 선택한 행동 하나만 실행한다. Constant fallback은 learned-head 실행0회로 세며, pilot<=0으로 short-circuit한 teacher는 stage1 g/q를 실행하지 않고 counter도0으로 남긴다.

27,648개 routing choice와648개 full branch/action/resource replay가 동일했다. 계산 중복 제거는 검증했지만, 다른 공유 CPU 부하에서 측정한 두 시점의 wall-clock 차이를 순수한 speedup으로 주장하지 않는다.

별도 reachable-leaf bound 조기 종료 방식도 구현했다.144개 정책 비교에서 불일치는0이었지만 실제 tree-row 절감은0이었다. Median runtime은 기존 teacher18.158ms, bound 방식55.946ms였다. 검사의 overhead가 커서 이 방식은 제외했다.

자세한 결과: `twinresolve/RESULTS_KO.md`, `twinresolve/CROSS_REVIEW_KO.md`, `twinresolve/inference.py`.

## 8. 최종 QA와 보존

| 검증 | 결과 |
|---|---|
| 기존 파일5,458개와2,232,237,877bytes 보존 | PASS, 변경·누락·추가0 |
| Physical 최초·수렴·초기화 실행의 원시 metric/model replay | PASS |
| Native rank2 orthonormality | 최대 오차4.44e-16 |
| MAPSCALE packed mask에서 root F1 및 모델 출력 재구성 | 세 실행 PASS |
| PrePlan162개 paired comparison,192개 저장 model replay | PASS, center 오차0 |
| Twin raw outcome/cost, D1항등식,111개 bootstrap contrast | PASS |
| Twin 저장 hard choice28,416개 독립 재계산 | PASS |
| 새 정책의 전체 채택 gate | 모두 미통과, baseline 유지 |
| 실제 배포·고객 데이터에서의 새 성능 | NOT VERIFIED |
| 알고리즘 참신성·이론적 보장 | NOT VERIFIED |

최초 source, 동결 protocol, 최초 수치와 후속 수정 결과를 함께 전달한다. 발견한 문구·counter 오류는 QA 및 수정 이력 문서에 원문과 정정문으로 기록했다. 과학적 원본 protocol을 조용히 바꾸어 결과에 맞추지 않았다.

이번 결과에서 가장 강한 새 성능 신호는 native 조건부 회전의 효과 오차 감소다. 가장 명확한 구조 진단은 MAPSCALE의 빠진 행동과 불완전한 target context다. PrePlan의 개선은 같은 구조의 loss 비교에서 작게 나타났고, TwinResolve의 개발 이득은 독립 calibration에서 충분히 재현되지 않았다. 이 차이가 다음 연구에서 무엇을 보존하고 무엇을 더 검증해야 하는지 보여 준다.

## 9. 참고 문헌과 증거 연결

외부 문헌은 설계의 배경이며 이번 성능 수치의 근거는 저장된 raw arrays, 실행 source와 QA 결과다. 관련 논문이 존재한다는 사실을 본 구현의 새 성과나 독창성으로 바꾸지 않았다.

- Narasimhan, Kar, Jain. [Optimizing Non-decomposable Performance Measures](https://proceedings.mlr.press/v37/narasimhana15.html), ICML2015. Root F1처럼 분해되지 않는 최종 metric을 학습 목표와 맞추는 배경.
- Mandi et al. [Decision-Focused Learning: Through the Lens of Learning to Rank](https://proceedings.mlr.press/v162/mandi22a.html), ICML2022. 후보의 결정 품질을 학습하는 배경.
- Yeh et al. [End-to-End Conformal Calibration for Optimization Under Uncertainty](https://arxiv.org/abs/2409.20534), TMLR. Calibration과 downstream 의사결정을 연결하는 배경. 이 구현이 그 보장을 자동으로 상속하지 않는다.
- Mao, Mohri, Zhong. [Mastering Multiple-Expert Routing](https://proceedings.mlr.press/v267/mao25c.html), ICML2025. 비용과 성능을 함께 고려하는 expert routing의 관련 연구.
- Nguyen et al. [Minimizing Collateral Damage in Activation Steering](https://arxiv.org/abs/2605.01167), 2026 preprint. 개입 효과와 비대상 변화의 제약을 함께 다루는 배경. 이 논문의 결과는 본 physical 실험의 성공을 입증하지 않는다.

각 프로젝트의 원본은 유지된다. v13 패키지는 새로운 구현·모델·원시 결과·검수·최초본을 담으며, 과거 모델을 재사용하는 재현에는 별도 README에 적은 기존 dependency archives가 필요하다.
