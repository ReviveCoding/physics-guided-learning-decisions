# MAPSCALE v0.7 실행 결과

## 최종 판단

개발과 실행을 완료했다. 21개 학습 모델,4,290개 고유 source roots, 개발100개, main guard3000개, test200개, region-training200개, stress40개 root의 네 paired 조건을 보존했다. 첫 draw의 초기 재실행은 같은 root의 재생이며 추가 독립 evidence로 세지 않았다. 수정 실행의 실제 시간은415.05초이며 CPU1-thread로 수행했다.

이번 결과가 지지하는 변경은 exact original-ID coalescing 및 bin/leaf 통제를 명시적으로 유지하고, 새 세 training draw에서 direct baseline을 우선하는 것이다. Temporal 신호의 유효성도 current-only 통제로 반복 확인됐다. Region은 실제 action headroom gate에 미달해 utility learner를 만들지 않았다. Stress의 숫자 gate는 세 조건에서 통과했지만, appearance/class evidence 손상과 단순 baseline을 추가 확인한 결과 이를 alignment 복구 알고리즘의 개발 승인으로 사용할 수 없다. Learned multiwarp는 수행하지 않았다.

이 판단은 bounded synthetic study 내부의 설계 및 실증 결과다. 이전 v0.6과 다른 cohort에서 얻은 수치를 단순 비교해 새 방법의 개선율로 쓰지 않았다. 실제 영상, native MAPSCALE, 일반 미래 분포, 알고리즘 참신성은 NOT VERIFIED다.

## 1. Exact duplication 교란을 실제로 분리했다

Draw0의 sampled original unit72,659개를217,977행으로 exact triplication했다. 총 weight는 모든 fit에서72,659로 같았다. 그런데 native binning은200,000-row subsampling 경계를 넘었으며26개 feature 중23개의 bin cutpoint가 변했다. 동일한 normalized loss expression만으로 실제 HGB 학습 절차가 같아지지 않았다.

Original ID별 coalescing은72,659행과 원래 x/y/weight를 정확히 복구했다. 같은 feature를 가진 서로 다른 original ID를 합치지 않았다. 같은 frozen-bin baseline 대비 coalesced score는 모든 draw0 training unit 및 이미 사용한 development의1,280,000개 pixel에서 최대 오차0이었다.

Frozen bin+leaf90 identity3의 training 최대 score 차이는 direct1.27×10⁻⁸, residual5.73×10⁻⁹였고 development 최대 차이는1.33×10⁻⁸와5.73×10⁻⁹였다. 부동소수점까지 같은 모델이라고 주장하지 않는다. Test의 locked/tuned F1은 원본 frozen baseline과 같았다. Leaf90 통제는 exact triplication에 한정되며 비동일 augmentation의 unique-unit 보장은 아니다.

### Draw0 control의 test F1

| 조건 | Direct locked | Direct tuned | Residual locked | Residual tuned |
|---|---:|---:|---:|---:|
| Original native | 0.997016966 | 0.997062941 | 0.996185627 | 0.996774955 |
| Original frozen | 0.997016966 | 0.997062941 | 0.996185627 | 0.996774955 |
| Coalesced identity3 | 0.997016966 | 0.997062941 | 0.996185627 | 0.996774955 |
| Identity3 native leaf30 | 0.997034804 | 0.997034804 | 0.996705834 | 0.996723582 |
| Identity3 native leaf90 | 0.997024087 | 0.997024087 | 0.996683491 | 0.996731483 |
| Identity3 frozen leaf30 | 0.997056713 | 0.997061024 | 0.996187709 | 0.996763877 |
| Identity3 frozen leaf90 | 0.997016966 | 0.997062941 | 0.996185627 | 0.996774955 |

Locked residual에서 native identity3의 원본 대비 증가량은0.05202 pp였으나, frozen bins에서 leaf30와leaf90을 비교한 차이는0.00021 pp에 그쳤다. Native와frozen identity3 leaf30 사이 차이는0.05181 pp였다. 이는 이번 draw에서 identity 효과의 상당 부분이 binning 경로에 연결됐다는 통제 증거다. 각 차이의 크기와 부호는 direct/residual 및 threshold에 따라 달라지므로 일반적인 성능 개선율로 해석하지 않는다. Exact duplication 자체는 새 정보를 제공하지 않는다.

Native raw input와 frozen ordinal input은 training의 ordered partition 및 관측된 training/development score가 같았다. Native의 빈 bin ID가 ordinal HGB에서 압축되어 숫자 ID는 달랐다. 이 관측된 동등성이 모든 unseen raw value의 split boundary 동등성을 증명하지는 않는다.

증거: main_results/duplication_audit.json, fit_controls.json, training_draw_0.npz, models.pkl, posthoc_development_representation_replay.json, results.json.

## 2. Direct와 temporal의 이익이 새 draw에서 반복됐다

세 draw의 sampled unit 수는72,659 /65,959 /71,019, 실제 선택된 training roots는183 /166 /178이었다. 제안 root는 각250개였다. 동일 tree budget 및 optimizer seed를 유지하고 training-root 난수 draw만 독립적으로 바꾸었다.

세 모델 ensemble의 test F1은 direct locked/tuned0.997150650, temporal residual locked0.996716448/tuned0.996796442, current-only residual locked0.981707140/tuned0.982366452였다. Tuned threshold는 각각0.5/0.55/0.4였다.

| 주요 비교 | 평균 F1 차이 | Family4 조정 paired-root 구간 | 우세/동률/열세 roots |
|---|---:|---:|---:|
| Direct−residual, locked | 0.04342 pp | [0.03041, 0.05644] pp | 120/55/25 |
| Direct−residual, tuned | 0.03542 pp | [0.02361, 0.04796] pp | 113/60/27 |
| Temporal residual−current-only, locked | 1.50093 pp | [1.14943, 1.87907] pp | 142/22/36 |
| Temporal residual−current-only, tuned | 1.44300 pp | [1.10215, 1.79731] pp | 142/20/38 |

구간은 고정된 세 fitted draws에 조건부인 근사 bootstrap 기술 통계다. Pixel 또는 tree를 독립 표본으로 세지 않았다. Fixed index 조건의 이질성과 training draw 세 개라는 제한 때문에 일반 training-population 우월성이나 자연 영상 분포의 성능 보장으로 사용하지 않는다.

| Training draw | Direct−residual locked | Direct−residual tuned |
|---|---:|---:|
| 0 | 0.08313 pp | 0.02880 pp |
| 1 | 0.00983 pp | 0.00602 pp |
| 2 | 0.04317 pp | 0.04162 pp |

세 draw 모두 direct의 방향이 양수였다. 각 모델의 함수 집합은 다르다. Residual에는 frozen qc offset이 포함되므로 같은 tree budget을 같은 함수 복잡성의 증명으로 쓰지 않았다.

Tuned ensemble의 confusion totals를 비교하면 direct는 TP254,362/FP322/FN1,007, residual은 TP254,242/FP391/FN1,127이었다. 이번 cohort에서 direct는120개 TP를 더 회복하면서69개 FP를 줄였다. 이 분해는 전체 counts이며 위 표의 root-macro F1 차이와 동일한 aggregation은 아니다.

## 3. Main 선택과 guard

Development100개에서 선택한 정책은 draw2_direct, threshold0.45였다. Main guard3000개를 통과했다.

| 손실 | 관측 평균 | KL upper | 제한 |
|---|---:|---:|---:|
| Lost-TP fraction | 0.000019967 | 0.001332608 | 0.01 |
| Added-FP fraction | 0.000170890 | 0.001801713 | 0.002 |

Fresh test200개의 selected F1은0.997161415였다. Fixed current0.5의0.977789746 대비1.93717 pp 높았다. TP254,434/FP385/FN935이며 current 기준 FN9,831개를 회복하고 TP6개를 잃었고 FP376개를 추가하고 FP4개를 제거했다.

Guard가 제한하는 것은 해당3000개 index/occlusion 설계의 평균 expected bounded loss다. 다른 test index, 실제 영상 또는 임의의 미래 분포까지 인증하지 않는다. Guard에서 foreground가 없는 root의 F1/FN rate는 원래 scorer대로 undefined로 보존했다. Guard의 두 directional risk는 모든 root에서 정의되며 n=3000을 사용한다.

증거: main_results/development_selection.json, pre_guard_freeze.json, guard.json, pre_test_freeze.json, test_masks.npz, test_metrics.json.

## 4. Region은 proposal을 개선해도 action headroom이 부족했다

Region baseline은 strongest development-selected direct인 draw2_direct@0.45였다. 이번 실행에서는 main 선택과 우연히 일치했으며, 코드가 이를 항상 동일하게 강제하지는 않는다.

모든 family의 같은50-edit global oracle는 평균0.24156 pp였다. 네 개25-pixel region 중 최대두 개만 활성화하며, candidate support와 action menu의 상한을 따로 계산했다. 아래 gain은 모두 pp이다.

| Proposal family | Support oracle | Threshold oracle | Extended expert oracle | Support 안 오류 | Threshold/extended로 접근 가능한 오류 |
|---|---:|---:|---:|---:|---:|
| patch | 0.03880 | 0.02043 | 0.02649 | 177/1305 | 92/114 |
| edge | 0.04106 | 0.02146 | 0.02656 | 191/1305 | 97/119 |
| reachable_patch | 0.04722 | 0.02351 | 0.03002 | 216/1305 | 105/139 |
| reachable_edge | 0.05070 | 0.02433 | 0.03002 | 241/1305 | 110/153 |

Reachable-edge는 plain edge 대비 support 안의 오류를191→241개로 늘렸다. 그러나 전체1,305개 오류 중18.47%만 후보 support 안에 들어왔다. Support oracle0.05070 pp가 있어도 실제 threshold menu로는0.02433 pp, 기존 expert replacement까지 열어도0.03002 pp였다. Global→support와 support→action의 손실을 구분해야 한다.

최고 extended oracle는 reachable-patch의0.030023 pp였고 reachable-edge는0.030021 pp로 사실상 비슷했다. 둘 모두 사전 최소 action gain0.05 pp에 미달했다. Extended−threshold 추가 이익도 요구한0.01 pp에 미달했다. 따라서 utility fit, region development/guard/test를 수행하지 않았다. 기준을 낮춰 뒤늦게 branch를 열지 않았다.

네 family 및 두 menu의 whole-root joint oracle와 true local-additive utility로 고른 action의 F1 차이는 모두0이었다. F1이 수학적으로 가산적이라는 뜻은 아니다. 이 support와 menu에서 joint interaction learner를 추가해 해결할 선택 오류가 관찰되지 않았다는 뜻이다. Joint/F1 learner를 늘릴 근거가 없었다.

증거: region_results/headroom_gates.json, oracle_rows.json, 각 family training.npz, training_roots.npz, results.json.

## 5. Stress는 alignment-only 해석의 한계를 드러냈다

40개 physical source root에 네 grayscale 조건을 짝지었다. Target 및 probability observation은 그대로이며 phase/noise도 factor별 공유한다. 아래160 condition rows는 독립 root160개가 아니다.

| 조건 | Strong direct F1 | Ambiguous roots | Wrong shifts | Optimistic oracle gain | 사전 숫자 gate |
|---|---:|---:|---:|---:|---|
| original | 0.998131 | 0/40 | 0/200 | 0.00000 pp | STOP |
| noise | 0.904185 | 39/40 | 0/200 | 1.19327 pp | PASS |
| periodic | 0.203991 | 40/40 | 8/200 | 3.42391 pp | PASS |
| periodic_noise | 0.189861 | 40/40 | 145/200 | 5.52367 pp | PASS |

Original에서는 ambiguous/wrong shift가 모두0이었고 oracle gain도0이었다. Stress의 세 조건은 숫자 gate를 통과했다. 그러나 noise의 wrong shift가0인데도 oracle gain1.19327 pp가 나왔고, periodic의 F1은0.203991로 붕괴했다. 이를 alignment 오류 복구의 증거로 해석하면 잘못된 결론이 된다.

### 같은 자료에 대한 사후 원인 범위 확인

새 root나 fit 없이 기존40×4조건에서 raw probability0.5, frozen current qc0.5, frozen joint qj0.5를 재생했다. Source 및 사전 gate와 frozen result는 변경하지 않았다. 이 baseline들은 사후 진단이며 새로운 정책 선택에 사용하지 않았다.

| 조건 | Raw probability F1 | Current qc F1 | Joint qj F1 | Multiwarp optimistic oracle F1 | Oracle가 고친 오류 중 wrong-shift pair |
|---|---:|---:|---:|---:|---:|
| original | 0.435620 | 0.979617 | 0.980259 | 0.998131 | 0/0 |
| noise | 0.435620 | 0.930078 | 0.901731 | 0.916117 | 0/1096 |
| periodic | 0.435620 | 0.283261 | 0.229181 | 0.238230 | 461/16321 |
| periodic_noise | 0.435620 | 0.215453 | 0.198962 | 0.245098 | 12558/17535 |

Raw probability mask는 네 조건에서 정확히 같았다. Current-only expert의 F1이 original0.979617에서 periodic0.283261로 하락했다는 것은, grayscale 변화가 alignment를 사용하지 않는 predictor의 class evidence도 훼손했음을 직접 보여준다. 여기서 raw probability0.435620은 강한 baseline이나 권장 fallback으로 간주할 수 없다. 단지 입력 불변성을 확인하는 진단이다.

Noise에서 oracle가 고친1,096개 오류는 모두 올바르게 정렬된 pair에 있었다. Periodic에서 고친16,321개 중 wrong-shift pair에 있던 것은461개,2.82%였다. Periodic+noise는17,535개 중12,558개,71.62%였다. 마지막 조건에도 correct-shift pair의 correction4,977개가 남는다. Wrong-shift pair에서 발생했다는 사실만으로 개별 pixel 개선이 참된 motion 복구 때문에 생겼다고 단정할 수 없다.

Noise의 optimistic oracle F1=0.916117은 이미 있는 current qc의0.930078보다 낮다. Periodic에서도 oracle0.238230이 current qc0.283261보다 낮다. Oracle 수치는 실제 배포 가능한 policy도 아니므로, 이런 조건에서 headroom 자체를 복잡한 multiwarp 개발의 충분한 근거로 삼을 수 없다.

다음 alignment 연구는 class evidence의 변화와 motion ambiguity를 분리한 source 설계, current-only 및 단순 alignment fallback 통제, train/dev/test 역할 분리를 새로 동결해야 한다. 현재 실행은 gate와 해석 검증까지 완료했으며 learned multiwarp는 NOT RUN이다.

증거: stress_results/results.json, masks.npz, root_metrics.json, posthoc_stress_baselines.json/.npz, posthoc_stress.py.

## 6. QA와 보존 상태

| 항목 | 결과 |
|---|---|
| Original source 및 frozen 실행 code hash | PASS |
| Initial attempt 대비 protocol 및 draw0 데이터 동일 | PASS |
| 4,290개 root ID 및 기록된 prior seed overlap | PASS,0 overlap |
| Coalesced training/development score 일치 | PASS, 최대 오차0 |
| Development12,100/guard3,000/test10,400개 root-policy mask의 confusion metric | PASS, 최대 오차0 |
| 같은 budget의116,800개 region action-root delta 재계산 | PASS, 최대 오차0 |
| Stress mask 및 원래 estimated-shift forced score 재생 | PASS, 최대 오차0 |
| 사후 stress800개 policy-mask metric과 frozen mask 대조 | PASS |
| All unseen raw value의 native/frozen equivalence | NOT VERIFIED |
| Region utility 및 learned multiwarp | NOT RUN, gate/범위에 따른 상태 |
| 실제 영상, 일반 미래 위험, training-population 우월성, 참신성 | NOT VERIFIED |

최초 scientific run은 bin 숫자 ID 검사에서 중단됐다. initial_attempt에 코드, protocol, training arrays, 로그를 보존했다. 수정은 ordered training partition 검사와 model checkpoint만 바꾸었다. 최초9개 in-memory fit은 crash 전에 save되지 않아 소실됐으며, 보존된 동일 자료와 설정으로 다시 학습했다. 초기 efficacy 결과를 골라 사용하지 않았다.

독립 verification의 첫 실행은 foreground가 없는 guard root의 None metric 처리에서 중단됐다. 원본 scorer의 undefined 규칙에 맞춰 검증기만 고쳤고 initial_verification_attempt에 이전 파일 및 오류를 남겼다. 모델, frozen code, saved result는 변경하지 않았다. 두 수정은 CORRECTION_LEDGER.json에 분리했다.

## 7. 유지할 것과 중단할 것

Original-ID coalescing, train-only bin 통제, exact-duplicate leaf 환산, 세 paired training draws, threshold locked/tuned 분리, 현재/시간 정보 분리, one-shot guard, 같은 budget의 oracle 분해는 유지한다. 새 evidence가 없는 augmentation 효과 또는 joint utility 효과를 주장하지 않는다.

현재의 region utility branch는 중단한다. Global error headroom은 남지만 support와 action reachability가 충분하지 않다. Joint learner부터 더 복잡하게 만드는 것은 관찰된 병목과 맞지 않는다.

Stress의 숫자 gate만으로 multiwarp 학습을 승인하지 않는다. Appearance evidence 손상과 단순 baseline 대비 한계를 먼저 통제해야 한다. 이번 factorial은 이 해석 위험을 실제로 확인한 추가 연구 자료다.

기존 source와 모델 이력, 실패한 초기 실행, current-only/temporal의 검증된 성질은 보존했다. 새 연구 성과로 기록하려면 synthetic fixed-design, fresh test200, conditional guard, 실제 실행된 범위 및 NOT RUN branch를 정확히 구분해야 한다.
