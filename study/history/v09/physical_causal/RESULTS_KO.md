# Physical-Causal v0.9 초기 결과

고정 protocol의 한 번 실행한 synthetic native pilot이다. 수치는 저장 test 예측에서 계산했으며 새 방법의 우월성 판정과 최소 feasibility 판정을 구분한다.

| Representation | Policy | Effect MAE, A | Identity MAE, A | Absolute CF MAE, A |
|---|---|---:|---:|---:|
| factual | noop | 2.945721 | 0.000000 | 3.071948 |
| factual | warm_weighted_scaled | 2.738333 | 0.031548 | 2.849601 |
| factual | weighted_full | 0.801073 | 0.311288 | 0.839598 |
| factual | weighted_scaled | 2.735380 | 0.033997 | 2.848478 |
| factual | profiled_full | 1.386621 | 0.605423 | 1.208631 |
| factual | profiled_feasible | 2.603970 | 0.057529 | 2.696893 |
| factual | configured_full | 2.520914 | 0.137067 | 2.594740 |
| factual | configured_scaled | 2.948994 | 0.040587 | 3.059533 |
| factual | random_scaled | 3.027872 | 0.077322 | 3.150114 |
| iit_identity | noop | 2.945721 | 0.000000 | 3.045779 |
| iit_identity | warm_weighted_scaled | 2.621386 | 0.051799 | 2.693407 |
| iit_identity | weighted_full | 0.761006 | 0.399896 | 0.718654 |
| iit_identity | weighted_scaled | 2.611558 | 0.052091 | 2.682690 |
| iit_identity | profiled_full | 1.568273 | 0.730078 | 1.409840 |
| iit_identity | profiled_feasible | 2.496378 | 0.080927 | 2.564497 |
| iit_identity | configured_full | 1.136331 | 0.286986 | 1.163219 |
| iit_identity | configured_scaled | 2.558861 | 0.058712 | 2.633318 |
| iit_identity | random_scaled | 2.786589 | 0.067428 | 2.868661 |

## 사전 선택과 최종 판정

- factual: development 선택=profiled_feasible; 선택 정책=PASS_MINIMUM_RESEARCH_GATE; 신규 profiled 방법=PASS_PILOT_METHOD_ADVANTAGE.
- iit_identity: development 선택=profiled_feasible; 선택 정책=NO_GO; 신규 profiled 방법=NO_CONFIRMED_NEW_METHOD_ADVANTAGE.

## 신규 방법의 paired 비교

| Representation | Comparator | Profiled minus comparator, A | 95% CI | 98.75% upper |
|---|---|---:|---|---:|
| factual | weighted_scaled | -0.131410 | [-0.141429, -0.121495] | -0.120100 |
| factual | configured_scaled | -0.345024 | [-0.366394, -0.323271] | -0.320382 |
| factual | warm_weighted_scaled | -0.134363 | [-0.144199, -0.124600] | -0.123209 |
| factual | random_scaled | -0.423902 | [-0.448989, -0.398463] | -0.394677 |
| iit_identity | weighted_scaled | -0.115180 | [-0.122788, -0.107473] | -0.106452 |
| iit_identity | configured_scaled | -0.062483 | [-0.068313, -0.056794] | -0.056020 |
| iit_identity | warm_weighted_scaled | -0.125007 | [-0.133311, -0.116582] | -0.115483 |
| iit_identity | random_scaled | -0.290211 | [-0.308885, -0.271251] | -0.268606 |

위 CI는 고정 checkpoint와 generator 조건의 paired-root bootstrap이다. Effect 차이가 음수여도 사전 margin, identity 및 calibration/test 동시 요건을 충족해야 신규 방법의 성공으로 기록한다.

## 실제 실행과 구현 QA

- Gradient evaluations: 960; 후보 trials: 648; accepted updates: 44; rejected updates: 196.
- 실험 elapsed: 31.73초; 1 CPU thread; 신규 backbone/adapter/head/external fits=0.
- 구현 QA: PASS. QA PASS는 scientific gate PASS와 다르다.
- 전체 failed trial은 results/models.joblib의 native.fits[seed][representation].profiled.trace에 보존했다.
- per-command, identity-root quantile/exceedance, physical floor는 native/test_results.json에 사전 정의대로 기록했다.
- 외부 predictor는 실험하지 않았다. 별도 EXTERNAL_VALIDATION_CONTRACT_KO.md는 다음 실험의 설계다.
- 참신성, causal identification, 현실 전이, production safety는 NOT VERIFIED다.

근거: results.json, native/selection_before_calibration.json, native/decision_before_test.json, results/protocol_frozen.json, COMPUTE_ACCOUNTING.json, QA.json.

## 판정 해석의 필수 보완

Factual의 calibration identity mean/98.75% upper는0.081329/0.095407 A, test에서는0.057529/0.066204 A였다. 두 단계에서0.1 A 기준을 충족했고 두 비교군 대비 effect gate도 통과했다.

IIT+identity의 calibration identity mean/upper는0.114645/0.136519 A로 실패했다. Test에서는0.080927/0.093820 A로 낮아졌지만 이미 실패한 calibration gate를 뒤집지 않는다. 최종NO_GO가 맞으며 test 성능만으로 채택하지 않는다.

추가 저장 trace 진단에서 여섯 조합 모두 profiled와 weighted의 최종 alpha가 같았다. Factual은[0.1,0.1,0.1], IIT는[0.1,0.2,0.1]이다. Profiled는 discovery identity budget을0.079083–0.079729 A까지 사용한 반면 weighted의 다섯 조합은0.040607–0.052690 A, 나머지 하나는0.077830 A였다. Full-strength identity sensitivity는 줄지 않았으며 여섯 조합 모두 더 커졌다.

따라서 factual의PASS는 동일하게 고정된 alpha grid와 허용mean budget 아래 effect를 개선했다는 제한된 의미다. 더불변적인causal direction을 발견했다는 뜻은 아니다. 성긴alpha grid의미사용budget을방향수정으로채웠을가능성을분리하려면다음실험에서continuous/bisection strength-only가필요하다. 이번실험에는그대조군을사후추가하거나test를재선택하지않았다.

두branch는동일warm start와동일gradient evaluation 수를사용했지만profiled는후보grid forward를추가평가해FLOP-matched가아니다. v0.8과v0.9는test roots가다르므로서로다른version의절대MAE 차이를개선율로기재하지않는다.

처음생성한보고서는RESULTS_FIRST_DRAFT_KO.md에보존했다. 이보완은판정의범위와제약을명확히하며수치·선택·protocol·모델을바꾸지않는다. 자세한해석은ANALYSIS_KO.md,이력은CORRECTION_LEDGER.json에있다.

## 보존된 단계 status 필드의 해석

`native/selection_before_calibration.json`의 `PENDING_CALIBRATION`은 해당 시점의 올바른 단계 상태다. `native/decision_before_test.json`은 같은 text status를 상속했지만, 그 파일의 `calibration_minimum_gate_pass`와 `profiled_calibration_advantage_pass`가 실제 calibration 판정이다. 사전 test snapshot을 보존하기 위해 이 text 필드를 수정하지 않았다. 최종 판단은 `results.json → native.final_decisions`의 `selected_final_decision`, `profiled_final_decision` 및 보정된 `status`를 사용한다. IIT의 calibration 실패와 최종 NO_GO는 모두 그대로다.
