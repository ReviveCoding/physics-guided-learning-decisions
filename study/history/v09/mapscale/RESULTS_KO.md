# MAPSCALE v0.9 결과

## 결론

참조 불변 특징과 pair-centered utility를 결합한 invariant_centered가 dev에서 유일하게 사전 gate를 통과했다. 선택을 freeze한 뒤 생성한 fresh test80 roots에서 원래 simple fallback 대비 +0.156575 F1 pp, 기술적95% 구간 [+0.030219,+0.285432] pp였다. 나머지 세 arm은 fallback보다 낮았다. Region의 exact union oracle는 기존 두 menu를 모두 보존했지만 평균 headroom +0.039585 pp로 사전 +0.05 pp gate에 미달하여 STOP을 유지했다.

선택된 모델의 평균 개선은 네 조건을 각25%로 가중한 고정 혼합에 조건부다. Clean-injected에서 개선되었고 다른 세 조건에서는 fallback보다 낮다. 실제 데이터·배포·모든 조건에서의 우월성 또는 새로운 알고리즘의 독창성은 입증하지 않는다.

## 실행 범위와 보존

- Fresh independent roots380: region training200, factorial training60/dev40/test80.
- Factorial fit4, 각40 trees. Region fit0. 추가 tuning·refit·test 기반 재선택0.
- 본실험 wall time135.76초, CPU1, GPU 없음.
- 원본 v0.8 전체 파일과 코드/프로토콜 해시를 사전·사후 비교하여 동일함을 확인했다.
- 새 generator seeds380개와 기존 manifest seeds4,670개 사이 overlap0.
- Candidate bank9개, raw probability arm, 원래 fallback, 단일 frozen direct를 유지했다.
- v0.8 frozen learner와 v0.9 original_absolute는 구분한다. 후자는 새로운 training roots로 학습한 통제 arm이다.

## 2×2 전 결과

각 셀은 원래 simple fallback 대비 F1 pp다. 네 condition을 root 안에서 동일하게 평균한 후 source root를 평균했다.

| Arm | Train60 | Dev40 | Test80 | Test 기술적95% 구간 |
|---|---:|---:|---:|---:|
| Original features, absolute utility | −0.738434 | −0.774145 | −0.811921 | [−0.928382,−0.698073] |
| Invariant features, absolute utility | −0.509771 | −0.504562 | −0.511194 | [−0.597271,−0.425000] |
| Original features, centered utility | −0.209153 | −0.131945 | −0.352460 | [−0.462643,−0.246204] |
| Invariant features, centered utility | +0.353852 | +0.077118 | +0.156575 | [+0.030219,+0.285432] |
| Frozen v0.8 learner | −0.570915 | −0.553752 | −0.598997 | [−0.715176,−0.484778] |

Dev에서 네 arm 모두40 roots에서 실제 마스크를 바꾸었으나 평균 개선 gate를 넘은 것은 invariant_centered뿐이다. Dev의 해당95% 구간은 [−0.146356,+0.296117] pp로 0을 포함한다. 사전 gate는 평균 개선과 changed-root 수를 사용했으므로 gate 통과를 dev에서의 확증적 효과로 해석하지 않는다. Pre-test freeze 이후 선택을 변경하지 않았다.

Train에서의 invariant_centered 우위 +0.353852 pp가 dev +0.077118, test +0.156575 pp로 줄었다. 동일 분포·한 번의 학습 seed 아래의 bounded pilot이며 여러 training draw에 대한 안정성을 검증한 결과는 아니다.

## 어느 변경이 기여했는가

사전 지정한 test ablation 비교다. 모든 단위는 F1 pp이며 다중비교 보정된 확증적 결론이 아니다.

| 하나의 축만 바꾼 비교 | Test 차이 | 기술적95% 구간 |
|---|---:|---:|
| Invariant − original, absolute target 고정 | +0.300727 | [+0.173007,+0.430966] |
| Invariant − original, centered target 고정 | +0.509035 | [+0.405593,+0.619989] |
| Centered − absolute, original features 고정 | +0.459461 | [+0.320998,+0.603162] |
| Centered − absolute, invariant features 고정 | +0.667770 | [+0.507825,+0.832108] |
| 두 변경의 interaction | +0.208309 | [+0.056524,+0.371008] |

이 비교는 새 training sample에서 동일한 40-tree 예산·root weighting·9-action bank를 사용했다. 두 변경 각각 통제 arm 대비 개선되었지만 하나만 바꾼 arm은 fallback을 넘지 못했다. 조합의 유용성에 대한 초기 실증이지 다른 모델 계열에도 같은 효과가 난다는 보장은 아니다.

Pair centering은 pair별 모든 target에서 동일한 평균을 빼므로 실제 action 순위를 바꾸지 않는다. 이번 성능 차이를 whole-root F1와 pair F1의 불일치를 제거한 성과라고 설명하면 안 된다. Candidate-local relative choice를 학습하는 조건을 바꾼 것이다.

## 조건별 이득과 한계

| 조건 | Selected − fallback, F1 pp |
|---|---:|
| Clean registration | −0.227858 |
| Noise registration | −0.385052 |
| Clean injected geometry | +1.624264 |
| Noise injected geometry | −0.385052 |

평균 이득은 clean-injected 조건의 개선이 다른 세 조건의 손실보다 컸기 때문이다. 이 네 조건의 빈도가 실제 환경과 다르면 평균 이득도 달라진다. 이 결과로 fallback을 전면 교체할 근거는 부족하다. 조건을 보고 새 gating rule을 정하면 같은 test를 그 rule의 fresh confirmation으로 사용할 수 없다.

Invariant arm은 clean400 pairs와 noise400 pairs에서 geometry 주입 전후 action 변경0, prediction 최대 차이0이었다. 이는 구현한 reference invariance가 정확히 성립했다는 근거다. 실제 motion·occlusion·sensor shift에 대한 일반적인 invariance를 입증하지 않는다.

## Oracle gap과 선택 분포

Test root-average F1는 fallback0.9599981, selected0.9615638, exact9-action oracle0.9667226, true pair-F1 oracle0.9667086이었다. Selected의 exact oracle regret은 0.515882 pp, 기술적95% 구간 [0.405450,0.641360] pp다. Fallback에서 oracle까지의 headroom0.672458 pp 중 일부만 회수했다.

Test1,600 pair-condition에서 selected의 action count는 warp−3부터+3 순서로 [12,208,206,6,206,264,4], current694, raw0이었다. Raw 후보를 임의 삭제하지 않았고 다른 네 diagnostic learners도 raw를 선택하지 않았다. Raw의 존재가 학습을 어떻게 바꾸는지는 이번 실험의 별도 ablation 대상이 아니었다.

## Region exact union

Fresh training-only200 roots에 대한 exact whole-root oracle gain이다.

| Menu | 평균 F1 pp | 기술적95% 구간 | Positive roots |
|---|---:|---:|---:|
| Old reachable-edge extended | +0.021525 | [+0.015610,+0.028652] | 67 |
| Coupled extended | +0.038042 | [+0.027871,+0.049196] | 83 |
| Exact union | +0.039585 | [+0.029450,+0.050709] | 89 |
| Global extended relaxation | +0.076085 | [+0.059635,+0.093856] | 102 |

Union은 모든 root에서 두 기존 menu를 포함한다. Coupled 대비 +0.001543 pp, 각 root의 더 좋은 별도 menu 대비 +0.000304 pp였다. 실제 old/new 조합에서 추가 이득이 생긴 root는2개다. 사전 gate의 기준은 평균 +0.05 pp이며 평균이 기준에 미달했으므로 upper interval이 gate를 넘는다는 이유로 학습을 진행하지 않았다. Region utility fit·dev·guard·test는0회다.

이번에 exact union을 열거했으며 이전 분석의 best-separate lower bound를 union oracle로 바꾸어 부르지 않았다. 새 proposal의 추가 생성·열거 비용과 실제 실행50-pixel 예산은 서로 다른 제약이다.

## Empty-GT correction 및 compatibility

Fresh train10,800/dev7,200/test14,400개, 총32,400 pair-action targets가 전부 finite였으며 정확한 마스크 재계산 오차는0이다. Fresh180 roots의900 pairs에는 GT가 빈 pair가 없었다. 따라서 이번 arm 사이 차이나 frozen v0.8와의 성능 차이는 빈 GT 예외값 규칙으로 발생하지 않았다.

별도 사후 compatibility audit에서 기존 v0.8 finite target32,328개의 수정 전후 차이는0이었다. 기존 dev의72개 NaN은 명시한 규칙으로 모두 유한값이 된다. 기존 whole-root metric은 모두 동일했고, 기존 original feature table720개는 그대로 유지되며 frozen learner 출력480개도 정확히 재현되었다. 이 audit는 기존 데이터의 구현 정합성 검사이며 새 scientific evidence로 계산하지 않는다.

## 계산 비용

본실험의 test 전체에서는 candidate-bank 생성+invariant 변환+selector 합의 median이 약234.33ms/5-pair root였다. 이 부분 합은 초기 관측 준비와 original action feature 구성 전체를 포함하는 end-to-end latency가 아니므로 별도 관측 pipeline replay를 수행했다.

추가 비용 audit는 이미 평가한 v0.9 test roots0–4를 고정하고 네 조건에서 한 번씩 실행했다. 새로운 root ID0, fit0, policy 재선택0이다. 입력은 관측 grayscale/probability와 이미 제공된 registration이다. 초기 관측 feature 준비, 후보 생성, action features, selector까지 포함했으며 I/O·데이터 구성·upstream registration 공급은 제외했다. Timed function에 정답이나 oracle를 전달하지 않았다.

| 관측 경로 | Median, 5-pair root |
|---|---:|
| 원래 fallback 전체 경로 | 43.56ms |
| Selected 전체 관측 경로 | 261.94ms |
| 관측 준비+candidate bank 구성분 | 246.15ms |
| Action features 구성분 | 12.79ms |
| Selector 계산분 | 0.471ms |

Median의 합은 전체 median과 같을 필요가 없다. 같은 입력에서 selected 경로는 fallback의 약6배였다. 작은 CPU1 단일-pass replay이며 별도 격리 하드웨어의 throughput benchmark가 아니다. 두 policy×20관측의40개 output masks가 저장된 결과와 정확히 일치했다. 전체 비용을 무시하고 selector-only 시간을 시스템 latency로 제시하면 안 된다.

## 최종 QA

| 검증 항목 | 결과 |
|---|---|
| v0.8 전체 파일 byte preservation | PASS |
| Code/protocol freeze 전후 일치 | PASS |
| 새 seed380 vs 기존4,670 overlap | 0, PASS |
| Raw target32,400 finite 및 mask 재계산 | PASS, 최대 오차0 |
| Whole-root metric replay | PASS, 최대 오차0 |
| Selector output3,600 replay | PASS |
| Invariant prediction geometry consistency | PASS, 최대 차이0 |
| Exact region union200 roots 재열거 | PASS |
| 최대2개 disjoint25-pixel regions, 최대50pixels | PASS |
| Dev 선택 후 test freeze 유지 | PASS |
| v0.8 finite-target 및 feature compatibility | PASS |
| 비용 audit mask40개 재현 | PASS |
| 신규 방법론 독창성 | NOT VERIFIED |
| 실제 비디오 및 causal physical dynamics | NOT VERIFIED |
| Deployment risk certificate | NOT RUN |

실패한 runtime attempt는 없었으며 code/protocol을 outcome을 본 뒤 수정하지 않았다. Compatibility 및 비용 audit는 본실험 후 구현·비용 검증이며 별도 파일에 범위와 추가 root/fit0을 명시했다. 다음 연구는 현재 test를 재활용한 채택 판단 없이, 실제 후보 계산 예산과 condition별 손실을 함께 고려하는 고정 설계를 새로 검증해야 한다.

## 근거 위치

- protocol.json, freeze.json, root_manifest.json: 사전 고정과 새 root provenance.
- factorial_results/pre_test_freeze.json: test 이전의 선택·모델 해시·dev 전체 결과.
- factorial_results/results.json 및 split별 rows/NPZ: 전 arm의 train/dev/test, masks, features, targets, oracle regret, 비용.
- region_results/results.json 및 training: exact union 열거와 같은 실행 예산 검증.
- independent_QA.json, compatibility_QA.json, cost_audit_results.json: 독립 artifact replay, 과거 기준선 정합성, 전체 관측 경로 비용.
- METHOD_KO.md: 방법, 범위, 통계 해석과 원본 기술 자료.
