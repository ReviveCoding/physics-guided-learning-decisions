# MAPSCALE v0.8 초기 실험 결과

## 결정

새 action-coupled region은 같은 50-pixel 예산의 실제 oracle를 개선했으나 사전 학습 gate를 넘지 못했다. Appearance와 registration을 분리한 factorial에서는 coherent oracle 여유가 확인되어 observable selector를 실제 학습했다. 그러나 새 dev에서 단순 fallback보다 성능이 낮아 selector 채택을 중단했다. 이 판정과 실패한 학습 결과를 그대로 보존했다.

총 380개의 새로운 독립 source root, 새 HGB learner 1개를 사용했다. 메인 실행은 CPU 1-thread로 136.58초였다. 실제 영상이나 native MAPSCALE의 성능 결과가 아니며 frozen synthetic source의 초기 연구 결과다.

## A. Region proposal과 action 결합

Train 200개 root의 baseline은 단일 frozen draw2_direct@0.45다. 아래 값은 root별 F1 증가의 평균을 pp로 표시한다. 0.05pp는 F1 값 0.0005를 뜻한다.

| 정책 공간 또는 상한 | 평균 증가 pp | 기술적 95% 구간 pp | 증가 root |
|---|---:|---:|---:|
| 기존 threshold region oracle | 0.02755 | [0.02105, 0.03587] | 81/200 |
| 기존 extended region oracle | 0.03284 | [0.02352, 0.04405] | 81/200 |
| 새 action-coupled coherent oracle | 0.04330 | [0.03438, 0.05353] | 98/200 |
| 최대 50 arbitrary pixels threshold relaxation | 0.04615 | [0.03770, 0.05602] | 110/200 |
| 최대 50 arbitrary pixels extended relaxation | 0.07976 | [0.06221, 0.10074] | 119/200 |

같은 action 종류와 예산에서 새 coherent proposal은 기존 extended oracle보다 0.01046pp 높았다. 하지만 평균 0.04330pp가 사전 0.05pp gate보다 낮아 utility 학습, dev, guard, test를 실행하지 않았다. 구간이 0.05pp를 포함하므로 구조적 개선 가능성이 전혀 없다고 결론 내릴 수는 없다. 이번 사전 평균 기준을 통과하지 못했다는 결론이다.

Global extended relaxation과 실제 coherent menu 사이에는 여전히 큰 격차가 있다. 연결된 region 안에서 하나의 action을 사용해야 하는 제약을 없앤 상한을 실제 정책 성능으로 바꾸어 해석해서는 안 된다. 과거 threshold-only STOP도 유지한다.

## B. Matched factorial과 observable selector

Train 60, dev 40, test 80개 root에서 각 root의 네 조건을 paired로 평가했다. Test의 독립 표본 수는 80이며, 조건별 320 rows 또는 총 1,600 frame pairs를 독립 표본 수로 쓰지 않았다.

| 단계 | 사전 기준 및 실제 결과 | 결정 |
|---|---|---|
| Training headroom | 9-action coherent oracle가 training-selected simple fallback보다 +0.66861pp, 60/60 root 증가 | HGB40 한 번 학습 |
| Fresh dev | Selector가 같은 fallback보다 -0.66831pp, 95% [-0.88606, -0.46400]pp | Selector 채택 STOP |
| Held-out test | 실패한 selector의 진단 비교는 -0.72536pp, 95% [-0.88551, -0.57857]pp | Simple fallback 유지 |

Selector는 정답이나 true shift를 inference feature로 받지 않았다. 각 pair에서 7개 warp, current expert, raw probability의 9개 action 중 하나를 선택했다. 학습 target은 pair-action F1이므로 전체 root F1의 정확한 joint 최적화가 아니라 surrogate임을 명시했다.

### Test 조건별 F1

아래는 F1을 0~100으로 표시한 값이다. Clean 조건은 올바른 clean-observation registration을 사용했고, injected 조건은 모든 400개 pair에 정확히 2px 오류를 추가했다.

| 방법 | Clean registration | Noise registration | Clean injected | Noise injected | 네 조건 평균 |
|---|---:|---:|---:|---:|---:|
| Frozen strong direct | 99.7291 | 89.8873 | 96.8949 | 87.5253 | 93.5091 |
| Current expert | 97.5450 | 92.3850 | 97.5450 | 92.3850 | 94.9650 |
| Raw probability | 41.0430 | 41.0430 | 41.0430 | 41.0430 | 41.0430 |
| 고정 simple fallback | 99.7291 | 92.3850 | 97.5450 | 92.3850 | 95.5110 |
| Photometric warp | 99.7291 | 89.8873 | 99.7291 | 89.8873 | 94.8082 |
| True-shift diagnostic | 99.7291 | 89.8873 | 99.7291 | 89.8873 | 94.8082 |
| 학습 selector, 미채택 | 99.3820 | 91.8895 | 97.0212 | 90.8500 | 94.7857 |
| Pair당 1-warp oracle | 99.7432 | 90.1057 | 99.7432 | 90.1057 | 94.9245 |
| Pair당 9-action oracle | 99.7646 | 92.9319 | 99.7646 | 92.9319 | 96.3483 |
| 50-pixel coherent region oracle | 99.7555 | 89.9599 | 97.6105 | 88.0549 | 93.8452 |
| Pixel-wise warp relaxation | 99.8477 | 91.8572 | 99.8477 | 91.8572 | 95.8524 |

고정 simple fallback은 단일 strong direct보다 네 조건 평균 +2.0019pp였다. 기술적 paired-root 95% 구간은 [1.7045, 2.3436]pp다. 이 결과는 같은 frozen candidate와 같은 source design의 비교이며 ensemble 평균이나 다른 guard 정책의 성과를 섞지 않았다.

### 무엇을 구분할 수 있었나

1. Appearance와 geometry 손상을 분리했다. Strong direct의 factorial appearance 효과는 -9.6057pp, 주입 registration 효과는 -2.5981pp였다. Interaction은 0.4722pp로 두 효과의 크기가 완전히 가산적이지 않았다. 이 값들은 각 root의 네 조건 contrast를 만든 후 평균한 것이다.

2. 올바른 정렬이 appearance 손상을 해결하지 못했다. Noise registration의 wrong pair는 0개였고 true-shift diagnostic도 strong direct와 같은 89.8873이었다. Current expert는 92.3850으로 더 높았다. 따라서 해당 noise 조건에서 남는 문제를 geometry 오류만으로 설명할 수 없다.

3. 실제로 geometry를 손상시킨 clean injected에서는 true-shift correction과 photometric warp가 99.7291로 회복했다. 같은 조건의 손상된 strong direct는 96.8949였다. 이는 이번 통제된 2px registration 오류를 교정하는 진단 결과다.

4. Warp menu만으로는 전체 평균의 simple fallback을 넘지 못했다. Pair당 하나의 warp를 사용하는 oracle 평균은 94.9245이고 simple fallback은 95.5110이다. Current/raw action까지 포함하는 coherent oracle는 96.3483이다. 따라서 training headroom를 보고 학습할 때 action 종류까지 일치시켜야 하며, warp-only upper bound와 9-action policy를 같은 대상으로 해석해서는 안 된다.

5. Oracle 여유가 학습된 정책의 개선을 보장하지 않았다. 실제 HGB40 selector는 dev와 test 모두 simple fallback보다 낮았다. 새로운 실험에서 검토할 방향은 고정 fallback 대비 action별 상대 gain target, pair 내부 action ranking, appearance 실패와 registration 실패를 구분하는 보수적 결정 규칙이다. 이 방향을 이번 test로 다시 선택하거나 재학습하지 않았다.

## QA 및 보존

200개 region root와 720개 factorial condition row의 mask를 독립적으로 다시 계산했다. Dev/test selector의 480개 condition 출력을 저장된 feature와 model에서 다시 재현했다. 1,800개의 geometry injection pair에서 정확한 2px 변화를 확인했다. F1 replay 최대 오차는 9.81e-17 미만이었다.

25-pixel 연결성, 동시에 선택된 region의 비중첩성, 최대 50-pixel 변경 예산, pair별 단일 action, exact oracle certificate, pixel relaxation 범위를 검사했다. 380개의 새 generator seed는 서로 다르고, 읽을 수 있었던 기존 manifest의 4,290개 generator seed와 중복되지 않았다. 이 검사는 기록된 source manifest 범위에 한정한다.

원본 v0.7 source와 frozen model의 hash는 유지됐다. 새 code/protocol도 실행 전 동결 이후 변경하지 않았다. 실패한 selector model, dev 탈락, test 진단 결과와 모든 원시 mask를 보존했다. 이 실험에서 source 또는 학습 코드의 사후 수정은 없었다.

Novelty, 실제 영상 일반화, 물리적 인과 모델, deployment certificate는 NOT VERIFIED 또는 NOT RUN이다. Predictor 단계 시간만으로 전체 multiwarp latency가 개선됐다고 주장하지 않는다. 자세한 관측 시간 범위와 action 선택 빈도는 factorial_results/action_diagnostics.json에 있다.

## 근거 파일

- 수치 원본: results.json 및 각 branch의 results.json
- 개별 root: region_results/training_rows.json, factorial_results/v08_factor_test_rows.json
- 정책 동결: factorial_results/pre_test_freeze.json
- 원시 배열과 모델: region_results/training, factorial_results/v08_factor_train, v08_factor_dev, v08_factor_test, selector_model.pkl
- 독립 검수: independent_QA.json 및 verify.py
- 기존 방법론의 1차 출처와 설계 범위: METHOD_KO.md
