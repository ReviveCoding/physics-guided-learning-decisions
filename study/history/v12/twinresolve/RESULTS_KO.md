# TwinResolve v0.12: downstream 목표 정합성 개선과 독립 검수

## 1. 최종 상태

실행 판정: STOP_NO_MATCHED_ADAPTIVE_VALUE. 구현 및 저장 결과 무결성 QA: PASS.

Calibration 상태: NOT RUN, 사전 고정한 development gate 실패에 따른 중단. Confirmation 상태: NOT RUN.

새로운 독립 simulation roots 448개를 사용했습니다. 모델 checkpoint, 가격, 획득 비용, root 안의 8개 context, future 반복을 독립 표본 수에 더하지 않았습니다. 실제 regression fits 123회, classifier fits 16회였으며 frozen action/query/stage1 모델은 재학습하지 않았습니다.

기존 v0.11 결과와 STOP 판정은 보존했습니다. 이번 실행은 새로운 namespace, 새로운 regime draw와 future draw를 사용하는 별도 실험입니다. 실험 source는 기존 empirical simulator이며 실제 운영 배포 또는 새로운 ACN 현장 성과를 의미하지 않습니다.

동일 모델·feature의 D1 대 D0 비교 18개 중 평균 loss가 낮아진 경우는 9개, 높아진 경우는 9개였습니다. 이는 서로 독립적인 18회 반복실험이 아니며 유의성 판정으로 사용하지 않습니다. 목표 정합성 수정은 구현됐지만 일관된 성능 향상은 확인되지 않았습니다.

대표적으로 price=0,cost=0.05의 D1 expanded Ridge는 full stage1 대비 Δloss -0.00281888, one-sided95% upper -0.00134450였지만, always no-query 대비 Δloss -0.00025890, upper +0.00039745였습니다. Teacher만 비교하면 좋아 보이는 결과를 두 상수 정책 대조가 걸러냈습니다. 이것은 사후 설명이며 새 후보 채택은 아닙니다.

## 2. 실제 적용한 변경

- Teacher의 실제 정책 목표 D1 = B·D0를 direct regression target으로 사용했습니다. 동일 feature·model·training roots를 쓰는 D0 head를 대조군으로 유지했습니다.
- Cheap Ridge, expanded Ridge, expanded HGB 각각에 대해 D0와 D1을 비교하고, teacher continuation 확률과 continuation 조건부 payoff를 곱하는 hurdle Ridge를 별도 ablation으로 추가했습니다.
- Hurdle의 continuation 관측이 20개 미만이면 조건부 payoff 평균으로 fallback하고, continuation이 없으면 occupancy/payoff를 0으로 두었습니다. 완전한 한 클래스 occupancy도 상수로 처리합니다.
- 각 root 안의 regime을 ID 또는 OOD menu에서 독립적으로 균등 추출했습니다. 이전의 root-index 순환 배정은 사용하지 않았습니다.
- No-query, full stage1, on_cost를 모두 대조군으로 두었습니다. 비싼 teacher만 이기는 결과를 adaptive selection 성공으로 처리하지 않습니다.
- Query 획득 비용과 inference 계산량을 분리했습니다. C_query = 16 + 14B를 저장된 모든 계획에서 검사하고 실제 end-to-end planner latency도 측정했습니다.
- Global extreme-leaf bounds와 teacher의 affine heads를 사용한 구조적 early-stop 검사를 구현했습니다. Bound가 불충분하면 teacher 전체 실행으로 fallback합니다.
- Protocol, 실행 코드와 dependency hashes를 새로운 root draw 및 새 fit 이전에 고정했습니다. Development 실패 시 calibration/confirmation을 생성하지 않습니다.

## 3. 목표와 평가 계약

L0는 no-query loss, Lon은 on_cost loss, L1은 frozen stage1 loss입니다. B는 frozen stage1의 초기 continue indicator입니다. 현재 구현에서는 L1=(1−B)L0+B·Lon이 정확히 성립하므로 D1=L0−L1=B·D0입니다. 양수 D1이면 teacher 진행이 유리합니다. 모든 학습 gate는 score>0일 때 frozen stage1을 실행하고, 그 외에는 no-query를 실행합니다.

Hurdle은 P(B=1|X)·E[D0|B=1,X]를 추정합니다. E[B|X]·E[D0|X]로 잘못 분해하지 않았습니다. D0 arm도 최종 실행에서는 동일한 stage1/no-query 선택을 하므로 target 차이만 통제하여 비교합니다.

개별 root의 loss는 future-mean outcome의 첫 metric + price×둘째 metric + acquisition_cost×Q/8입니다. Acquisition cost는 모델 추론 시간의 가격이 아닙니다.

Development 조건: no-query, full stage1, on_cost 각각보다 평균 loss와 one-sided 95% paired-root bootstrap upper가 모두 낮고, 각 비교에서 3개 고정 checkpoint 중 적어도 2개가 개선되며, continue/stop이 각각 최소 8 checkpoint-root records 존재하고 query-row saving이 양수여야 합니다. 이는 후보 선택용 exploratory gate입니다.

Calibration은 선택된 arm과 threshold 0을 고정하고 α=0.05/18을 사용합니다. Confirmation은 원래의 네 comparator와 추가 stage1 조건을 그대로 적용합니다. 기존 위험 한계를 완화하지 않았습니다. Bootstrap은 근사 방법이며 empirical zero만으로 정확한 무해성을 인증하지 않습니다.

## 4. Development 전체 결과

아래 차이는 candidate minus comparator입니다. 음수가 유리합니다. U95는 checkpoint 평균을 root 안에서 먼저 계산한 뒤 얻은 one-sided bootstrap upper입니다. 후보 선택 이전 42개 비교를 보정한 confirmatory 유의성으로 해석하지 않습니다.

| 조건 | Arm | Mean net | Δ no-query | U95 no-query | Δ full stage1 | U95 full stage1 | Δ on_cost | Continue / stop | Eligible |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| p0_c0.0 | d0_ridge_cheap | 8.233367465 | -0.005481996 | -0.003343641 | -0.000161981 | +0.000425038 | +0.000203602 | 512 / 64 | False |
| p0_c0.0 | d1_ridge_cheap | 8.233309362 | -0.005540099 | -0.003412160 | -0.000220084 | +0.000339959 | +0.000145500 | 523 / 53 | False |
| p0_c0.0 | d0_ridge_expanded | 8.233667611 | -0.005181850 | -0.003108578 | +0.000138164 | +0.000925388 | +0.000503748 | 478 / 98 | False |
| p0_c0.0 | d1_ridge_expanded | 8.233675561 | -0.005173900 | -0.003091845 | +0.000146115 | +0.000937287 | +0.000511699 | 485 / 91 | False |
| p0_c0.0 | d0_hgb_expanded | 8.235414564 | -0.003434897 | -0.001427564 | +0.001885118 | +0.003050408 | +0.002250701 | 402 / 174 | False |
| p0_c0.0 | d1_hgb_expanded | 8.235696281 | -0.003153180 | -0.001181142 | +0.002166834 | +0.003367906 | +0.002532418 | 394 / 182 | False |
| p0_c0.0 | hurdle_ridge_cheap | 8.233319725 | -0.005529735 | -0.003399554 | -0.000209721 | +0.000350080 | +0.000155863 | 521 / 55 | False |
| p0_c0.01 | d0_ridge_cheap | 8.235673904 | -0.003175556 | -0.001099037 | +0.000094299 | +0.000809139 | +0.000489642 | 478 / 98 | False |
| p0_c0.01 | d1_ridge_cheap | 8.235762305 | -0.003087156 | -0.001054618 | +0.000182699 | +0.000942491 | +0.000578043 | 486 / 90 | False |
| p0_c0.01 | d0_ridge_expanded | 8.235603209 | -0.003246252 | -0.001237307 | +0.000023604 | +0.000988640 | +0.000418947 | 424 / 152 | False |
| p0_c0.01 | d1_ridge_expanded | 8.235447343 | -0.003402118 | -0.001470848 | -0.000132262 | +0.000820411 | +0.000263081 | 423 / 153 | False |
| p0_c0.01 | d0_hgb_expanded | 8.237360138 | -0.001489322 | +0.000301395 | +0.001780533 | +0.003061542 | +0.002175876 | 359 / 217 | False |
| p0_c0.01 | d1_hgb_expanded | 8.236576479 | -0.002272982 | -0.000433527 | +0.000996873 | +0.002137305 | +0.001392217 | 362 / 214 | False |
| p0_c0.01 | hurdle_ridge_cheap | 8.235693406 | -0.003156055 | -0.001113781 | +0.000113801 | +0.000880777 | +0.000509144 | 481 / 95 | False |
| p0_c0.05 | d0_ridge_cheap | 8.238878932 | +0.000029472 | +0.000390015 | -0.002530511 | -0.000902797 | -0.004386927 | 54 / 522 | False |
| p0_c0.05 | d1_ridge_cheap | 8.238851940 | +0.000002480 | +0.000321377 | -0.002557503 | -0.000957912 | -0.004413919 | 152 / 424 | False |
| p0_c0.05 | d0_ridge_expanded | 8.238679184 | -0.000170277 | +0.000507735 | -0.002730259 | -0.001247752 | -0.004586675 | 136 / 440 | False |
| p0_c0.05 | d1_ridge_expanded | 8.238590563 | -0.000258898 | +0.000397450 | -0.002818880 | -0.001344499 | -0.004675296 | 212 / 364 | False |
| p0_c0.05 | d0_hgb_expanded | 8.239993063 | +0.001143602 | +0.002285205 | -0.001416380 | -0.000186015 | -0.003272796 | 195 / 381 | False |
| p0_c0.05 | d1_hgb_expanded | 8.239681866 | +0.000832405 | +0.001818107 | -0.001727577 | -0.000418378 | -0.003583993 | 251 / 325 | False |
| p0_c0.05 | hurdle_ridge_cheap | 8.238843608 | -0.000005853 | +0.000295038 | -0.002565835 | -0.000951320 | -0.004422252 | 232 / 344 | False |
| p5_c0.0 | d0_ridge_cheap | 16.846203454 | -0.001593558 | -0.000392104 | +0.000505476 | +0.001547924 | +0.000202883 | 357 / 219 | False |
| p5_c0.0 | d1_ridge_cheap | 16.846524081 | -0.001272930 | -0.000030163 | +0.000826103 | +0.001880685 | +0.000523511 | 368 / 208 | False |
| p5_c0.0 | d0_ridge_expanded | 16.845807613 | -0.001989398 | -0.000835814 | +0.000109635 | +0.001189502 | -0.000192957 | 324 / 252 | False |
| p5_c0.0 | d1_ridge_expanded | 16.845595127 | -0.002201884 | -0.001013626 | -0.000102851 | +0.000939074 | -0.000405443 | 346 / 230 | False |
| p5_c0.0 | d0_hgb_expanded | 16.846268915 | -0.001528096 | -0.000337572 | +0.000570938 | +0.001681699 | +0.000268345 | 315 / 261 | False |
| p5_c0.0 | d1_hgb_expanded | 16.846795245 | -0.001001766 | +0.000200903 | +0.001097268 | +0.002202404 | +0.000794675 | 326 / 250 | False |
| p5_c0.0 | hurdle_ridge_cheap | 16.846466480 | -0.001330531 | -0.000106349 | +0.000768503 | +0.001818285 | +0.000465910 | 369 / 207 | False |
| p5_c0.01 | d0_ridge_cheap | 16.847910963 | +0.000113951 | +0.001044142 | +0.000649480 | +0.001738360 | -0.000055753 | 288 / 288 | False |
| p5_c0.01 | d1_ridge_cheap | 16.847345209 | -0.000451802 | +0.000601414 | +0.000083726 | +0.001033800 | -0.000621507 | 340 / 236 | False |
| p5_c0.01 | d0_ridge_expanded | 16.847663638 | -0.000133373 | +0.000777154 | +0.000402156 | +0.001500376 | -0.000303078 | 257 / 319 | False |
| p5_c0.01 | d1_ridge_expanded | 16.846852045 | -0.000944967 | +0.000117533 | -0.000409438 | +0.000610596 | -0.001114672 | 321 / 255 | False |
| p5_c0.01 | d0_hgb_expanded | 16.847197551 | -0.000599460 | +0.000352213 | -0.000063931 | +0.001074871 | -0.000769165 | 272 / 304 | False |
| p5_c0.01 | d1_hgb_expanded | 16.847329138 | -0.000467874 | +0.000591093 | +0.000067655 | +0.001134723 | -0.000637579 | 320 / 256 | False |
| p5_c0.01 | hurdle_ridge_cheap | 16.847388281 | -0.000408730 | +0.000631238 | +0.000126799 | +0.001100257 | -0.000578435 | 333 / 243 | False |
| p5_c0.05 | d0_ridge_cheap | 16.847841134 | +0.000044123 | +0.000120266 | -0.001027346 | -0.000319135 | -0.007990165 | 36 / 540 | False |
| p5_c0.05 | d1_ridge_cheap | 16.848169808 | +0.000372796 | +0.000834814 | -0.000698672 | -0.000135852 | -0.007661492 | 126 / 450 | False |
| p5_c0.05 | d0_ridge_expanded | 16.847927401 | +0.000130390 | +0.000411365 | -0.000941079 | -0.000280170 | -0.007903899 | 69 / 507 | False |
| p5_c0.05 | d1_ridge_expanded | 16.848231469 | +0.000434458 | +0.000913592 | -0.000637011 | -0.000097312 | -0.007599830 | 141 / 435 | False |
| p5_c0.05 | d0_hgb_expanded | 16.847787713 | -0.000009298 | +0.000377338 | -0.001080767 | -0.000478670 | -0.008043586 | 126 / 450 | False |
| p5_c0.05 | d1_hgb_expanded | 16.848041610 | +0.000244599 | +0.000753436 | -0.000826870 | -0.000320660 | -0.007789689 | 168 / 408 | False |
| p5_c0.05 | hurdle_ridge_cheap | 16.848089830 | +0.000292819 | +0.000641312 | -0.000778650 | -0.000142170 | -0.007741469 | 53 / 523 | False |

## 5. 같은 모델에서 D1 목표 변경의 효과

다음은 direct D1 policy와 같은 feature/model의 D0 policy 사이 평균 loss 차이입니다. 새로운 검정이나 gate가 아닌 기존 고정 후보의 기술적 비교입니다.

| 조건 | Cheap Ridge: D1−D0 | Expanded Ridge: D1−D0 | Expanded HGB: D1−D0 |
|---|---:|---:|---:|
| p0_c0.0 | -0.000058103 | +0.000007951 | +0.000281717 |
| p0_c0.01 | +0.000088400 | -0.000155866 | -0.000783660 |
| p0_c0.05 | -0.000026992 | -0.000088621 | -0.000311197 |
| p5_c0.0 | +0.000320627 | -0.000212486 | +0.000526330 |
| p5_c0.01 | -0.000565754 | -0.000811593 | +0.000131587 |
| p5_c0.05 | +0.000328674 | +0.000304069 | +0.000253897 |

목표 정합성을 교정한 것과 학습된 선택이 상수 정책을 이기는 것은 별도 조건입니다. D1−D0가 유리해도 no-query와 full stage1을 모두 이기지 못하면 채택하지 않습니다.

## 6. Hurdle의 표본 수와 fallback

| 조건 | Fit continuation: checkpoints 17/43/97 | Development continuation: 17/43/97 | Conditional-payoff fallback |
|---|---|---|---|
| p0_c0.0 | [203, 256, 253] | [149, 192, 191] | [False, False, False] |
| p0_c0.01 | [154, 254, 252] | [114, 192, 189] | [False, False, False] |
| p0_c0.05 | [1, 184, 199] | [1, 150, 150] | [True, False, False] |
| p5_c0.0 | [150, 204, 248] | [115, 146, 187] | [False, False, False] |
| p5_c0.01 | [76, 166, 238] | [62, 118, 182] | [False, False, False] |
| p5_c0.05 | [0, 11, 92] | [0, 12, 79] | [True, True, False] |

Checkpoint별 자료가 희소하다는 사실을 pooling으로 숨기지 않았습니다. 세 checkpoint가 동일 root에서 평가되므로 checkpoint rows를 독립 N으로 취급하지 않습니다.

## 7. 실제 planner 시간과 계산량

4 prespecified development roots,3 fixed checkpoints,6 conditions,2 alternating-order repeats,all input and gate costs; shared-host descriptive CPU measurements, no runtime confidence claim.

| 방법 | Median ms | Mean ms | Mean query-model rows | Timed runs |
|---|---:|---:|---:|---:|
| full_stage1 | 145.9745 | 163.2054 | 25.5278 | 144 |
| always_no_query | 30.9167 | 44.7556 | 0.0000 | 144 |
| d0_ridge_cheap | 112.6428 | 135.4015 | 15.9444 | 144 |
| d1_ridge_cheap | 113.5347 | 161.7374 | 17.4722 | 144 |
| d0_ridge_expanded | 110.4698 | 168.9999 | 16.1944 | 144 |
| d1_ridge_expanded | 110.2779 | 139.2634 | 16.8333 | 144 |
| d0_hgb_expanded | 67.4738 | 109.9710 | 14.1389 | 144 |
| d1_hgb_expanded | 64.9907 | 118.8508 | 13.0556 | 144 |
| hurdle_ridge_cheap | 121.4892 | 142.3024 | 17.8889 | 144 |
| structural_bound | 136.2379 | 166.2932 | 25.5278 | 144 |

이 시간에는 초기 action prediction, observable features, learned gate, 실제 teacher fallback이 포함됩니다. Query-row 절약률을 latency 절약률로 대체하지 않았습니다. Shared host의 작은 고정 timing cohort이므로 production throughput이나 안정적인 배율 보장은 아닙니다.

Structural-bound branch는 실제로 early stop을 인증하지 못했으므로 full stage1과 같은 계산 경로를 실행합니다. 이 두 행의 median 차이는 계산 절약 성과가 아닙니다. 또한 학습 gate의 일부 시간이 짧아도 위험·성과 gate를 통과하지 못했으므로 배포 채택 근거로 사용하지 않습니다.

## 8. 구조적 early-stop bound

구조적으로 중단할 수 있다고 판정한 고정 checkpoint/price/cost 조건: 0 / 18.

각 HGB tree의 가능한 leaf contribution을 모두 포함하는 pilot prediction bounds를 구성하고, max·top-gap·mean·standard deviation·positive fraction의 interval을 teacher ridge heads에 전달했습니다. Standard deviation에는 bounded variable의 Popoviciu bound를 적용했습니다. Net upper가 엄격히 음수이거나 pilot upper가 엄격히 음수인 경우에만 teacher 중단과 일치하는 branch를 허용합니다. 1e−9 수치 margin을 포함하지만 검증된 interval-arithmetic 라이브러리의 formal certificate를 주장하지 않습니다.

Global bounds가 넓어 결정하지 못하면 원래 teacher를 실행합니다. 학습 classifier의 observed accuracy 또는 zero bootstrap interval을 구조적 증명으로 대체하지 않았습니다.

## 9. Independent QA

| 항목 | 결과 |
|---|---|
| frozen_code_hash | PASS |
| dependencies_unchanged | PASS |
| initial_source_preserved | PASS |
| root_ids_unique | PASS |
| entropy_unique | PASS |
| root_count_matches_result | PASS |
| policy_target_and_threshold_integrity | PASS |
| conditional_roles_not_drawn_on_failure | PASS |
| no_frozen_model_refits | PASS |
| D1=B·D0 및 C=16+14B 저장 record 검사 | 8064 records |
| Deterministic runtime branch 검사 | 36 comparisons |
| 실제 timed output와 저장 plan 일치 | 1440 comparisons |
| Novelty | NOT VERIFIED |
| 실제 운영 효과 | NOT VERIFIED |
| 유한 표본의 정확한 population risk 인증 | NOT VERIFIED |

## 10. 보존과 재현

기존 frozen source tree와 project_methods_v11은 수정하지 않았습니다. 실행 코드 초안은 run_initial.py로 보존했으며, 변경 내역은 CHANGE_LEDGER.json에 기록합니다. 전체 source 보존 검사는 상위 통합 QA에서 추가 수행합니다.

주요 근거: results/protocol_frozen.json, results/results.json, results/development_report.json, results/development_evaluation_arrays.npz, results/fit_audit.json, results/structural_bounds.json, results/end_to_end_timing_rows.json, results/INDEPENDENT_QA.json. Root seed와 x, original/future outcomes, split-half future means, regime metadata는 각 role의 bank.npz에 보존되어 있습니다. 미래 day 전체는 고정 source와 seed recipe로 재생성할 수 있습니다.

통계적 설계의 관련 문헌: [Learn then Test](https://arxiv.org/abs/2110.01052), [Distribution-Free, Risk-Controlling Prediction Sets](https://arxiv.org/abs/2101.02703). 현재 구현의 percentile bootstrap은 이 문헌의 정확한 유한 표본 인증으로 대체되어 있지 않습니다.

실제 실행 시간: 1534.80 seconds. 결과 파일 작성 시점의 신규 artifact 크기: 10.44 MB.
