# Physical-Causal v0.6 결과

## 1. 결론

정확한 physical shape projection, bounded-forward residual 비교, command별 effect objective와 empirical factual budgets, 실제 native representation adapter의 IIT×identity 2×2를 구현하고 fresh roots에서 실행했다.

구현 검증과 read-only model replay는 PASS다. 그러나 공식 external 및 native calibration gates는 모두 FAIL이다. External active policy는 HGB all-labels를 유지한다. Native IIT도 채택하지 않으며 factual adapter는 이번 연구의 비교 기준으로만 남긴다. Native causal abstraction, real-world deployment 및 방법론의 novelty는 NOT VERIFIED다.

이 결과는 초기 bounded experiment다. Test를 보고 coefficient, rank, seed, margin을 바꾸거나 학습을 다시 하지 않았다. Main model fitting부터 최종 diagnostic 저장까지 약67.06초가 걸렸다. 코드 작성 시간과 외부 최종 QA 시간은 이 수치에 포함하지 않는다.

## 2. Exact shape projection control

HGB all-labels와 HGB shape는 같은 underlying HGB vector를 사용한다. Test clean MSE는2.417616 A²에서2.407285 A²로0.010331 A² 감소했다. Factual MAE는0.760835 A에서0.754664 A로 감소했다.

이 projection의 theoretical contract는 clean truth가 source-law convex set 안에 있을 때 같은 vector의 four-command squared error가 증가하지 않는다는 것이다. Test의 최대 per-history squared-error 증가는6.63e−12 A² 미만으로 수치 오차 수준이었다. Clean truth shape violation은5.69e−14 미만이고 projected HGB의 violation은6.67e−16 미만이다.

Response 개선은−0.002326 A,95% CI [−0.004548,−0.000058]로 작았다. Calibration response 차이는−0.001760 A, CI [−0.004776,+0.001338]였다. 기존 materiality 기준인CI upper<−0.02 A를 만족하지 않으므로 primary response method로 채택하지 않는다. Cheap structural control의 유효성과 전체 채택은 구분한다.

Development HGB의37.0833% histories가 projection으로1e−6 A 초과 바뀌고 MSE가0.010322 A² 감소했다. 사전에 정한5% 및0.001 A² gate를 만족했으므로 shape_budget repair를 추가로 fit했다. Test 결과를 이용한 확장이 아니다.

## 3. External test: 같은 fresh roots의 matched 비교

Root count는1,920이며 각5개 stratum은384 roots다. Primary response는 A/B768 roots의 equal-stratum mean이다. Factual은 전체5 strata, 두 worlds,4 commands의 MAE다.95% CI는3개 fixed-seed prediction ensemble에 조건부인 paired-root interval이다.

| Arm | Response MAE A | Factual MAE A | Factual MSE A² | Response delta vs HGB,95% CI A | 최대20-cell factual upper A |
|---|---:|---:|---:|---|---:|
| hgb_all_labels | 2.029751 | 0.760835 | 2.417616 | +0.000000 [+0.000000, +0.000000] | 0.000000 |
| hgb_shape | 2.027425 | 0.754664 | 2.407285 | -0.002326 [-0.004548, -0.000058] | 0.019238 |
| raw_scalar | 1.918462 | 0.798713 | 2.485061 | -0.111289 [-0.164404, -0.057053] | 0.240465 |
| bounded_scalar | 1.910489 | 0.784840 | 2.494459 | -0.119262 [-0.175546, -0.061367] | 0.235531 |
| bounded_vector | 1.908150 | 0.781832 | 2.499000 | -0.121601 [-0.179839, -0.062593] | 0.206823 |
| bounded_budget | 1.943986 | 0.786374 | 2.509457 | -0.085765 [-0.134066, -0.037463] | 0.216721 |
| shape_budget | 1.935383 | 0.750338 | 2.476066 | -0.094368 [-0.150238, -0.037668] | 0.156314 |

Development에서 shape_budget가 선택됐다. Calibration response delta는−0.101296 A, CI [−0.177299,−0.026838]로 primary response 조건을 만족했다. 그러나 factual simultaneous upper가0.153988 A로0.1 A를 넘었다. 그러므로 test를 생성하기 전에 HGB 유지가 결정됐다.

Shape_budget의 test response delta는−0.094368 A, CI [−0.150238,−0.037668]였고 전체 factual MAE도 HGB보다0.010498 A 낮았다. 그럼에도 calibration 실패를 뒤집지 않는다.

### Worst-cell 보호의 의미

Shape_budget의 calibration20개 point delta는 모두0.1 A 미만이었다. 가장 큰 B/32 A delta는+0.056824 A였다. Common bootstrap inflation 약0.097163 A가 더해져 upper는0.153988 A가 됐다. 이는 이번 표본의 point guard는 만족했지만 simultaneous uncertainty requirement를 만족하지 못했다는 결과다. Margin을 늘리거나 CI를 제거하지 않았다.

Test의 최댓값은 B/24 A point delta+0.076988 A, upper0.156314 A였다. 다른 주요 upper는 A/8 A0.126952, B/32 A0.115929, T/8 A0.104331 A다. 전체 평균 factual 개선으로 이 cell 보호 문제를 숨기지 않는다.

### 변경별 분리 해석

다음은 사전에 고정해 실행한 arms의 사후 descriptive paired-root 비교다. 새로운 model selection에는 사용하지 않았다.

| 비교 | Response delta A,95% CI | 전체 factual MAE delta A,95% CI |
|---|---|---|
| bounded_scalar minus raw_scalar | -0.007972 [-0.018707, +0.002937] | -0.013873 [-0.017230, -0.010788] |
| bounded_vector minus bounded_scalar | -0.002340 [-0.009619, +0.005023] | -0.003007 [-0.006434, +0.000544] |
| bounded_budget minus bounded_vector | +0.035836 [+0.003609, +0.067646] | +0.004542 [-0.000700, +0.009624] |
| shape_budget minus bounded_budget | -0.008603 [-0.043737, +0.028030] | -0.036037 [-0.041300, -0.030525] |
| shape_budget minus hgb_shape | -0.092042 [-0.147778, -0.034913] | -0.004326 [-0.014638, +0.005713] |

Bounded forward는 raw scalar control 대비 factual MAE를0.013873 A 줄였다. 이 comparison의 response CI는0을 포함했다. Command vector를 더한 효과는 작고CI가0을 포함했다. Empirical dual budget만 추가한 arm은 vector arm보다 response가0.035836 A 나빴다. 따라서 budget optimization을 넣었다는 사실만으로 constraint가 해결됐다고 결론 내릴 수 없다.

Shape_budget는 같은 budget을 사용하는 bounded_budget보다 factual MAE를0.036037 A 줄였다. 이 비교의 response 차이는 불확실했다. 현재 가장 명확한 새로운 structural evidence는 shape constraint가 factual recovery를 돕는다는 것이며, 모든 proposed component가 독립적으로 성공했다는 결과는 아니다.

## 4. Native representation training: 실제 실행한 범위

각 archived native checkpoint의 head 바로 앞 query representation에416-parameter adapter를 삽입해 학습했다. 모든12개 fitted adapters에서 parameter change가0보다 컸다. Attention/FFN encoder와 native head 원본은 바꾸지 않았다. CPU NumPy analytical backward로 학습했으며 torch에 의존하지 않는다.

모든 arm은 같은2,560 ordinary training roots,256 donor training roots의8/32 A factual labels, 같은 초기화와1260 updates를 사용했다. IIT가 없는 arm도 같은 donor factual targets를 받았다. 추가 intervention compute는 IIT/identity arms에만 필요하므로 compute가 같다고 주장하지 않는다.

Native donor test는256 roots이며 identity86, changed-p170이다. 두 world와 양방향 patch, 두 held-out intervention commands를 root 안에서 평균한다.16/24 A는 intervention training에서 held out이지만 일반 factual queries에는 포함돼 있다.

### Independently discovered alignment의 test 결과

| Native arm | Changed-p effect MAE A | Identity effect MAE A | Effect delta vs factual,95% CI A | 최대 factual upper A |
|---|---:|---:|---|---:|
| factual | 0.750612 | 0.375528 | +0.000000 [+0.000000, +0.000000] | 0.000000 |
| identity | 0.771766 | 0.390907 | +0.021155 [+0.002391, +0.039468] | 0.017571 |
| iit | 0.973625 | 0.469066 | +0.223013 [+0.173685, +0.271452] | 0.149581 |
| iit_identity | 0.791063 | 0.397632 | +0.040452 [+0.013312, +0.067432] | 0.435526 |

Development에서 identity/factual 조건을 모두 만족하는 IIT 후보는 없었다. 사전 규칙에 따라 낮은 development effect의 iit arm을 기술적 selected arm으로 기록했으나 eligible은 빈 목록이다. Calibration에서도 선택 IIT의 effect delta는 factual adapter보다+0.178185 A, CI [+0.126036,+0.230843]로 나빴다. Identity upper는0.644835 A, factual upper는0.166079 A로 실패했다.

Test에서 독립 alignment를 사용한 IIT는 factual adapter보다+0.223013 A 나빴다. IIT+identity는 IIT 단독보다 양호했지만 factual adapter보다+0.040452 A 나빴다. 이 bounded pilot은 native IIT의 추가 이익을 확인하지 못했다.

### Configured slot과 독립 발견 결과의 차이

훈련에 지정한 fixed slot의 changed-p effect MAE는 factual2.454224 A, identity3.062605 A, IIT1.285227 A, IIT+identity1.117236 A였다. IIT가 지정한 patch 경로의 effect를 실제로 학습했다는 증거다.

그 경로의 identity error는 factual0.150224 A, identity0.062452 A, IIT0.910280 A, IIT+identity0.333004 A였다. Identity-only objective는 지정된 slot의 nuisance leakage를 줄였으나 changed-p effect를 악화시켰다. IIT는 effect를 개선하면서 identity leakage를 크게 만들었다. Joint objective도0.1 A 기준을 만족하지 못했다.

독립 alignment 결과가 지정한 slot 결과와 다른 점을 보존한다. 특정 trained route의 개선을 모든 native causal representation의 개선으로 일반화하지 않는다. IIT+identity의 독립 patch model-faithfulness MAE는0.541824 A, physical-fidelity MAE는0.745139 A였다. 두 척도는 정의가 다르고 서로 대체하지 않는다.

Factual adapter의 독립 learned alignment는 output-sensitive control보다 effect MAE가0.135815 A 낮았지만 identity upper0.450828 A로 실패했다. 이 또한 physical-p abstraction 채택 근거가 아니다. Partial patch의 on-manifold membership은 NOT VERIFIED다.

## 5. Observability negative control

Fresh blind256 roots에서는 두 world의 observed histories가 정확히 같았다. True32 A effect의 mean absolute magnitude는7.724929 A이고, equal-world point-prediction factual MAE lower bound는3.862465 A다. 모든 observable-only external arm은 두 world에 같은 prediction을 반환했다.

이는 같은 입력에서 구분할 수 없는 latent state가 있음을 다시 확인한다. 이 root를 test selection에 사용하거나 제외하지 않았다. Native global true-p identification의 feasibility가 자동 확보됐다는 주장을 하지 않는다.

## 6. 구현 검수

22개 implementation/replay checks가 모두 PASS다. Scientific calibration gate FAIL과 implementation QA PASS는 서로 다른 결과다.

- Projection finite-difference Jacobian 최대 오차8.74e−11
- Output-space SLSQP 대조 output 최대 차이2.28e−7 A
- Native factual backward 최대 scaled error2.85e−11
- Native IIT backward 최대 scaled error8.10e−11
- Native identity backward 최대 scaled error3.99e−11
- Saved external/native model 및 hidden-cache replay 최대 오차0
- Native donor 최종 query-state mismatch1e−10 미만
- 새 root7,456개의 split 간 ID 중복0, 이전 root ID 중복0
- Float32-normalized16-dimensional observed history와 이전26,133개 distinct histories의 exact overlap0
- Frozen v0.5 및 v0.4 파일 fingerprints 불변
- Model/policy freeze가 fresh external/native test 생성보다 먼저 수행됨

처음 실행한 이 protocol은 property tests와 전체 replay를 통과했다. 실패한 training attempt를 숨기거나 같은 output path에 재실행한 내역은 없다. 모든 실패한 scientific arms, negative controls, guard failures를 그대로 저장했다.

## 7. 산출물과 재현

- results/protocol_frozen.json: 사전 protocol
- results/freeze_before_generation.json: code/protocol freeze
- results/models.joblib: external models, native adapters, configured slots, discovered alignments
- results/development_roots.npz, calibration_roots.npz, test_roots.npz: exact observable inputs, clean truth, root IDs
- results/test_predictions.npz: 모든 fixed arms와 seed별 predictions
- results/results.json: 최종 numerical results
- results/fixed_arm_descriptive_comparisons.json: 사후 fixed-arm comparisons
- results/compute_accounting.json: training/update/extra intervention compute 범위
- results/observed_history_overlap_audit.json: 이전 observed history overlap 검사
- native/native_train_roots.npz, native_discovery_roots.npz, native_calibration_roots.npz, native_test_roots.npz: donor histories, clean truth, IDs, physical matching metadata
- native/test_patch_predictions.npz: seed/arm/control별 absolute patched output과 true effect
- native/test_factual_predictions.npz: matched factual guard predictions
- QA.json: implementation contract 및 read-only replay 결과
- METHOD_KO.md: 수학 계약, objective, donor semantics와 제한

읽기 전용 replay:

```bash
cd project_methods_v06/physical_causal
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python3 -B verify.py
```

결과는 새 calibration/test로 확인한 synthetic bounded pilot이다. 기존v0.5와 다른 roots를 사용했으므로 두 버전의 숫자를 직접 빼서 improvement라고 계산하지 않는다. 현재 검증된 개선은 위 same-root matched comparisons의 범위다.
