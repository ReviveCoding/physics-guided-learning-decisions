# MAPSCALE-RepairSelect v0.14 실행 결과와 독립 QA

## 1. 결론

사전 고정 primary는 `advantage63_rawref`다. 최종 결과는 `NO_ADVANCE_KEEP_ORIGINAL_REPAIR`다. 개발 gate, 보정 gate, 확인 gate를 모두 통과한 경우에만 교체하는 규칙을 유지했다. 이번 실험에서 기술적으로 나아진 일부 조건과 전체 채택 가능성은 구분한다.

새 학습의 독립 source root 수는 160개이며, 새 전체 source root 수는 500개다. 새 HGB fit은 정확히 3번이다. 확인 source root 160개의 ID8 평균 F1은 primary 0.432546, frozen v13 union 0.432985, frozen v12 full19 0.433911, raw 0.424607다. primary의 차이는 각각 -0.0440 pp, -0.1365 pp, +0.7939 pp다.

QA는 PASS다. 저장된 관측 특징과 frozen/new model로 점수를 재생성하고, 선택한 후보의 exact F1과 조건 평균을 별도로 계산했다. 최대 metric 차이 0, 최대 예측 재생성 차이 0다. QA PASS는 성능 채택 gate PASS와 다르다.

근거: results.json, confirmation_evaluation.json, QA.json.

## 2. 이전 문제에서 무엇을 바꿨는가

| 항목 | v0.14 변경 | 보존한 내용 |
| --- | --- | --- |
| 중복 all-raw | 64개 code 중 마지막 중복 하나를 제거한 63개 code와64개 control을 직접 비교 | 나머지 code 순서, original repair index0, raw index31, canonical repair index32 |
| 절대 F1 회귀의 root 난이도 | raw F1을 뺀 advantage 회귀를 별도 matched model로 추가 | 동일160개 학습root,225개관측특징,HGB hyperparameter |
| 기준 후보로 돌아가는 선택 | original repair와raw reference 정책을 같은 model에서 분리 | 원래 repair 보호gate를 그대로 적용 |
| 과거 비교의 입력 변화 | v13 union canonical mean/model/margin을 그대로 재사용 | byte일치 canonical_reference.json |
| 통계 단위 | root별 weight합1, 독립학습N160을 명시 | view/action 행을 표본 수로 부풀리지 않음 |

63개는 고유 action code 수다. 서로 다른 code가 같은 mask를 낼 수 있으며, original/canonical/raw를 pair마다 자유롭게 섞는 모든243개 조합을 포함하지 않는다. 이번 변화는 완전한 mask 중복 제거도, 새 상위 segmentation model 학습도 아니다.

이번에 직접 입증하는 기여는 후보 메뉴와 weight의 정합성, 과거 비교군의 입력 보존, 동일 margin 실증 비교, 오류와 비용 진단이다. 새로운 알고리즘의 최초 제안이라는 주장과 구분한다.

새 모델은 제곱오차 HGB 회귀이며 pairwise 또는 listwise ranking loss가 아니다. 후보의 좋은 순위를 학습해 최종 의사결정 품질을 높인다는 배경은 Mandi et al., ICML2022, [Decision-Focused Learning: Through the Lens of Learning to Rank](https://proceedings.mlr.press/v162/mandi22a.html)를 참고했다. raw-relative target, 중복 가중치 조정, reference 선택은 알려진 원리를 이 pipeline에 적용한 설계다. 알고리즘의 학술적 신규성은 NOT VERIFIED다.

## 3. 사전 고정과 실제 실행

| 역할 | 독립새root | 용도 |
| --- | --- | --- |
| train | 160 | 세모델 학습 |
| development | 80 | 5개 사전 margin 중 정책별 선택 |
| calibration | 100 | 첫 보호gate |
| confirmation | 160 | 별도확인 및OOD 진단 |

| 모델 | 종속학습행 | 관측특징 | 독립학습root | root별weight합 | fit초 |
| --- | --- | --- | --- | --- | --- |
| absolute64 | 122880 | 225 | 160 | 1 | 27.95 |
| absolute63 | 120960 | 225 | 160 | 1 | 16.58 |
| advantage63 | 120960 | 225 | 160 | 1 | 17.09 |

freeze 시각은 2026-11-27T09:39:13Z이며 그 뒤 main code와 protocol hash는 유지되었다. 새 seed500개는 서로 겹치지 않고 이전 manifest와도 겹치지 않는다. 실제 실행은 806.9초였다. 실행 호스트 부하의 영향을 받는 벽시계 시간이다.

main protocol 동결 뒤, 개발 선택 결과가 생기기 전에 동일 margin 진단을 별도로 기록했다. 사전 목록0,0.005,0.01,0.02,0.05 전부를 공개한다. 새로운 fit, primary변경, gate변경 또는 유리한 margin선택이 아니다. DIAGNOSTIC_ADDENDUM.json에 코드hash와 시각을 남겼다.

## 4. 개발 선택과 채택 gate

| 정책 | 선택margin | 개발gate | 해석 |
| --- | --- | --- | --- |
| absolute64_oldref | 0.02 | FAIL | 사전고정 matched진단 |
| absolute63_oldref | 0.05 | FAIL | 사전고정 matched진단 |
| absolute63_rawref | 0.005 | FAIL | 사전고정 matched진단 |
| advantage63_oldref | 0.02 | FAIL | 사전고정 matched진단 |
| advantage63_rawref | 0.01 | FAIL | 사전primary |

| 단계 | 독립root | family | 기존보호gate | 강한control 평균점검 | 단계채택 |
| --- | --- | --- | --- | --- | --- |
| calibration | 100 | 28 | FAIL | FAIL | FAIL |
| confirmation | 160 | 36 | FAIL | FAIL | FAIL |

margin은 예상 F1 점수차다. 예를 들어 0.01은 실패 확률 1% 또는 안전 확률 99%를 뜻하지 않는다.

보호 규칙은 legacy/normal조건에서 original repair 대비 adjusted lower가−0.01pp 이상, periodic조건에서 평균차가+0.05pp 이상이며 adjusted lower가0보다 커야 한다. 모든 조건에서v11 대비 adjusted lower가−0.01pp 이상이어야 하고 ID8 mixture의 raw/v11 대비 adjusted lower는0보다 커야 한다. v12full19/v13union 대비 ID8 점차가 음수여도 채택하지 않는 별도 사전 점검을 유지했다.

### calibration 실패 항목

legacy_clean_vs_original_repair, legacy_clean_vs_v11, legacy_noise_vs_original_repair, legacy_noise_vs_v11, legacy_clean_injected_vs_original_repair, legacy_clean_injected_vs_v11, legacy_noise_injected_vs_original_repair, legacy_noise_injected_vs_v11, normal_clean_high_vs_original_repair, id8_vs_v12_full19_point_nonnegative

### confirmation 실패 항목

legacy_clean_vs_original_repair, legacy_clean_vs_v11, legacy_noise_vs_original_repair, legacy_noise_vs_v11, legacy_clean_injected_vs_original_repair, legacy_clean_injected_vs_v11, legacy_noise_injected_vs_original_repair, legacy_noise_injected_vs_v11, normal_clean_high_vs_original_repair, periodic_ood_clean_high_vs_v11, id8_vs_v12_full19_point_nonnegative, id8_vs_v13_union_point_nonnegative

## 5. 확인 결과: 원래 좋은 조건과 OOD를 함께 확인

| 조건 | original repair | raw | v12full19 | v13union | v14primary | vsrepair pp | vsraw pp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| legacy_clean | 0.997827 | 0.424607 | 0.992693 | 0.997827 | 0.997651 | -0.0176 | +57.3044 |
| legacy_noise | 0.928256 | 0.424607 | 0.928256 | 0.928256 | 0.927453 | -0.0804 | +50.2846 |
| legacy_clean_injected | 0.997827 | 0.424607 | 0.992693 | 0.997827 | 0.997651 | -0.0176 | +57.3044 |
| legacy_noise_injected | 0.928256 | 0.424607 | 0.928256 | 0.928256 | 0.927453 | -0.0804 | +50.2846 |
| normal_clean_low | 0.105058 | 0.424607 | 0.424607 | 0.423582 | 0.424607 | +31.9549 | +0.0000 |
| normal_clean_high | 0.491679 | 0.424607 | 0.492184 | 0.494786 | 0.487785 | -0.3894 | +6.3178 |
| normal_noise_low | 0.233808 | 0.424607 | 0.424607 | 0.420227 | 0.424607 | +19.0799 | +0.0000 |
| normal_noise_high | 0.401911 | 0.424607 | 0.431464 | 0.433167 | 0.427112 | +2.5201 | +0.2505 |
| periodic_id_clean_low | 0.171299 | 0.424607 | 0.424607 | 0.419266 | 0.422435 | +25.1136 | -0.2172 |
| periodic_id_clean_high | 0.176105 | 0.424607 | 0.424607 | 0.423470 | 0.424607 | +24.8501 | +0.0000 |
| periodic_id_noise_low | 0.003410 | 0.424607 | 0.424607 | 0.424691 | 0.424607 | +42.1197 | +0.0000 |
| periodic_id_noise_high | 0.205166 | 0.424607 | 0.424607 | 0.424691 | 0.424607 | +21.9441 | +0.0000 |
| periodic_ood_clean_low | 0.116934 | 0.424607 | 0.119507 | 0.178131 | 0.268147 | +15.1213 | -15.6460 |
| periodic_ood_clean_high | 0.181172 | 0.424607 | 0.181333 | 0.317526 | 0.337049 | +15.5877 | -8.7558 |
| periodic_ood_noise_low | 0.004283 | 0.424607 | 0.424607 | 0.424607 | 0.424607 | +42.0324 | +0.0000 |
| periodic_ood_noise_high | 0.197796 | 0.424607 | 0.424607 | 0.424607 | 0.424607 | +22.6811 | +0.0000 |

확인 source root160개는 이전과 겹치지 않는 새seed다. periodic OOD는 이번v0.14의 학습·개발·보정에서 제외했지만, 같은regime 자체는 이전v0.13에서 이미 분석했다. 새로운root에 대한 확인과 역사적으로 새로운OOD regime 검증은 구분한다.

periodic OOD clean high에서 frozenv13 대비 primary 차이는+1.9523pp지만 raw 대비는-8.7558pp다. clean low의 v13대비차이는+9.0015pp지만 raw 대비 차이는-15.6460pp다. 개선폭이 큰 일부 OOD조건에서도 최선의 관측 가능한 control을 따라잡지 못했다. normal_clean_high는 original repair대비-0.3894pp여서 보호실패도 남았다.

legacy_clean_injected와legacy_noise_injected는 같은 root의 정확한 중복 control이다. 독립 표본으로 세지 않았다. ID8은 normal4개와periodicID4개의 동일 root 내 평균을 낸 뒤 source root160개를 평균한 값이다. OOD4개는 mixture에 섞지 않고 별도 확인한다.

| ID8 정책 | 평균F1 | vsraw pp | vsfrozenv13 pp |
| --- | --- | --- | --- |
| old_repair | 0.223554 | -20.1052 | -20.9431 |
| v11 | 0.276470 | -14.8137 | -15.6515 |
| raw | 0.424607 | +0.0000 | -0.8378 |
| v12_full19 | 0.433911 | +0.9304 | +0.0926 |
| v13_union | 0.432985 | +0.8378 | +0.0000 |
| absolute64_oldref | 0.432058 | +0.7452 | -0.0927 |
| absolute63_oldref | 0.431711 | +0.7104 | -0.1274 |
| absolute63_rawref | 0.432233 | +0.7626 | -0.0752 |
| advantage63_oldref | 0.433123 | +0.8516 | +0.0138 |
| advantage63_rawref | 0.432546 | +0.7939 | -0.0440 |
| oracle_unique63 | 0.445892 | +2.1285 | +1.2906 |

Oracle은 정답으로 메뉴 안에서 최적 후보를 고른 진단용 상한이다. 배포 selector의 결과로 취급하지 않는다.

### Primary의 ID8 차이와 불확실성

| 비교대상 | 평균차 pp | family보정 lower pp | 기술용95%구간 pp | 독립root |
| --- | --- | --- | --- | --- |
| v11 | +15.6076 | +14.3238 | [+14.8111, +16.3681] | 160 |
| raw | +0.7939 | +0.5945 | [+0.6602, +0.9346] | 160 |
| v12_full19 | -0.1365 | -0.2854 | [-0.2319, -0.0408] | 160 |
| v13_union | -0.0440 | -0.1939 | [-0.1426, +0.0564] | 160 |

20,000회 source-stratified paired-root bootstrap의 고정 모델 근사치다. 보정family28, 확인family36은 사전 정한 primary 비교만 포함한다. 기술용95%구간은 multiplicity 보정하지 않았다. 학습 seed 불확실성, 모든 반복 연구의 전체 오류율 또는 임의 OOD에 대한 안전 보장을 제공하지 않는다.

## 6. 같은 model과 같은 margin에서 분리한 효과

아래는 확인 ID8의 paired 평균차다. 모든 margin을 제시하며 추가 유의성 또는 채택 판단에 사용하지 않는다. 모델학습의 seed는 한 번이므로 다른학습seed에 재현되는 인과적 일반명제는 아니다.

| 공통margin | 63−64 oldref pp | rawref−oldref absolute pp | rawref−oldref advantage pp | advantage−absolute rawref pp | advantage−absolute oldref pp |
| --- | --- | --- | --- | --- | --- |
| 0 | +0.1258 | +0.0055 | +0.0000 | +0.0711 | +0.0766 |
| 0.005 | +0.0467 | +0.0905 | -0.0287 | +0.0346 | +0.1538 |
| 0.01 | +0.0225 | +0.0703 | -0.0589 | +0.0218 | +0.1511 |
| 0.02 | -0.0261 | -0.4314 | -0.1969 | +0.3670 | +0.1325 |
| 0.05 | +0.0322 | -0.7104 | -0.6422 | +0.0000 | -0.0682 |

공통 margin0.01에서 ID8의 중복제거 차이는+0.0225pp, raw reference를 고정한 target중심화 차이는+0.0218pp다. 반면 같은 advantage모델을 raw reference로 바꾸면 ID8은-0.0589pp, normal_clean_high는-0.9535pp 변했다. raw를 기준으로 삼는 것만으로 original repair의 강한조건을 보호할 수 없다는 직접적인 관측이다.

같은 margin0.01과 raw reference에서 advantage target은 periodic_ood_clean_low를 절대F1 target 대비-4.5662pp의 차이를 보였다. 그러므로 target중심화가 모든조건의 순위를 개선한다는 가설은 지지하지 못한다. ID8의 작은이득을 OOD 전체 안정성으로 일반화하지 않는다.

64개에서63개로줄이는 대비는 dedup 학습절차의 효과다. 중복 weight외에 실제 행수와 min_samples_leaf 같은 행개수 조건의 영향도 포함하므로 순수 가중치만의 효과로 단정하지 않는다.

선택 margin이 다른 최종 정책끼리 비교하면 reference/target뿐 아니라 margin선택 효과도 섞인다. 위 동일 margin표를 통해 그 혼동을 줄인다. frozenv13과 새absolute64의 차이도 학습 root 수80→160, 새학습표본, 선택margin의 영향을 함께 포함하므로 학습root 증가 하나의 효과라고 해석하지 않는다.

## 7. 점수 오류와 fallback 진단

| 조건 | 정책 | raw선택비율 | repair선택비율 | reference비율 | oracle gap pp | 선택gain bias pp | 선택gain RMSE pp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| normal_clean_high | absolute63_oldref | 0.025 | 0.963 | 0.963 | +1.8253 | -0.0743 | 0.7472 |
| normal_clean_high | absolute63_rawref | 0.237 | 0.237 | 0.237 | +2.2015 | -5.4283 | 8.8107 |
| normal_clean_high | advantage63_oldref | 0.050 | 0.900 | 0.900 | +1.7013 | -0.0660 | 1.3559 |
| normal_clean_high | advantage63_rawref | 0.231 | 0.188 | 0.231 | +2.5333 | -4.7661 | 8.1178 |
| normal_noise_high | absolute63_oldref | 0.388 | 0.400 | 0.400 | +2.4814 | +2.2287 | 4.4139 |
| normal_noise_high | absolute63_rawref | 0.875 | 0.000 | 0.875 | +3.1564 | -0.0890 | 1.1262 |
| normal_noise_high | advantage63_oldref | 0.487 | 0.188 | 0.188 | +2.5499 | +1.3139 | 4.4059 |
| normal_noise_high | advantage63_rawref | 0.931 | 0.000 | 0.931 | +3.0839 | -0.1377 | 0.9843 |
| periodic_id_clean_high | absolute63_oldref | 0.600 | 0.000 | 0.000 | +1.5253 | -6.0211 | 7.7107 |
| periodic_id_clean_high | absolute63_rawref | 0.931 | 0.000 | 0.931 | +1.1270 | +0.1533 | 0.7796 |
| periodic_id_clean_high | advantage63_oldref | 0.956 | 0.000 | 0.000 | +1.1053 | -4.4419 | 7.0443 |
| periodic_id_clean_high | advantage63_rawref | 1.000 | 0.000 | 1.000 | +1.0304 | +0.0000 | 0.0000 |
| periodic_ood_clean_low | absolute63_oldref | 0.000 | 0.731 | 0.731 | +22.7424 | -7.1044 | 14.1775 |
| periodic_ood_clean_low | absolute63_rawref | 0.000 | 0.025 | 0.000 | +11.9927 | +17.0353 | 18.6281 |
| periodic_ood_clean_low | advantage63_oldref | 0.000 | 0.400 | 0.400 | +19.3862 | -10.3004 | 15.5926 |
| periodic_ood_clean_low | advantage63_rawref | 0.000 | 0.037 | 0.000 | +16.5590 | +23.6633 | 25.4528 |
| periodic_ood_clean_high | absolute63_oldref | 0.000 | 0.850 | 0.850 | +22.1644 | -2.2409 | 5.9858 |
| periodic_ood_clean_high | absolute63_rawref | 0.000 | 0.025 | 0.000 | +10.6608 | +13.2683 | 15.9402 |
| periodic_ood_clean_high | advantage63_oldref | 0.000 | 0.037 | 0.037 | +10.5067 | -10.6381 | 12.3134 |
| periodic_ood_clean_high | advantage63_rawref | 0.006 | 0.000 | 0.006 | +9.6664 | +12.3067 | 13.6288 |
| periodic_ood_noise_high | absolute63_oldref | 0.919 | 0.000 | 0.000 | +0.4301 | -6.9679 | 8.5268 |
| periodic_ood_noise_high | absolute63_rawref | 0.988 | 0.000 | 0.988 | +0.4053 | +0.0429 | 0.4024 |
| periodic_ood_noise_high | advantage63_oldref | 1.000 | 0.000 | 0.000 | +0.3720 | -5.1242 | 7.0646 |
| periodic_ood_noise_high | advantage63_rawref | 1.000 | 0.000 | 1.000 | +0.3720 | +0.0000 | 0.0000 |

남은핵심실패는 raw reference가 없어서 생긴 것이 아니다. OOD clean low에서 raw로돌아간 비율은0.000%, clean high에서는0.625%뿐이다. clean low의 선택된 예상gain은+8.0173pp인데 실제gain은-15.6460pp였다. primary는 raw보다 나쁜후보에 충분한이득이 있다고잘못예측하여 fallback조건을 통과시켰다. reference교체와 점수의순위/신뢰도 문제를 별도로 해결해야 한다.

bias는 선택된 행동에 대해 예측한 reference 대비 gain에서 실제 gain을 뺀 값이다. 양수는 이 gain을 과대평가한 것이다. 이 수치는 label을 사용한 사후 진단이며 calibration 학습이 아니다. OOD 진단을 보고 모델을 다시 fit하거나 margin을 바꾸지 않았다.

| 조건 | 고유 출력 mask min | max | 평균 |
| --- | --- | --- | --- |
| legacy_clean | 32 | 63 | 44.37 |
| normal_clean_low | 60 | 63 | 62.92 |
| normal_clean_high | 63 | 63 | 63.00 |
| periodic_id_clean_low | 32 | 63 | 61.99 |
| periodic_id_clean_high | 63 | 63 | 63.00 |
| periodic_ood_clean_low | 32 | 63 | 58.05 |
| periodic_ood_clean_high | 63 | 63 | 63.00 |
| legacy_noise | 32 | 63 | 61.44 |
| normal_noise_low | 60 | 63 | 62.91 |
| normal_noise_high | 63 | 63 | 63.00 |
| periodic_id_noise_low | 32 | 62 | 44.30 |
| periodic_id_noise_high | 63 | 63 | 63.00 |
| periodic_ood_noise_low | 32 | 60 | 45.95 |
| periodic_ood_noise_high | 63 | 63 | 63.00 |
| legacy_clean_injected | 32 | 63 | 44.37 |
| legacy_noise_injected | 32 | 63 | 61.44 |

이 표의 수치는 63개 code가 실제로 만든 서로 다른 mask 수다. code overlap과 mask overlap은 matched_diagnostics.json에 따로 기록했다. 같은 mask에 다른 code가 붙는 경우가 있으므로 code불일치를 출력불일치로 오해하지 않는다.

## 8. 전체 repair부터 출력까지의 비용

| 정책 | 중앙시간 ms | 평균direct model호출 | 측정행 |
| --- | --- | --- | --- |
| raw | 0.024 | 0.000 | 32 |
| old_repair | 43.691 | 4.875 | 32 |
| v11 | 21.500 | 2.500 | 32 |
| v12_full19 | 2.139 | 1.250 | 32 |
| v13_union | 91.512 | 9.750 | 32 |
| absolute63_rawref | 89.928 | 9.750 | 32 |
| advantage63_rawref | 91.888 | 9.750 | 32 |

확인root4개 ×조건4개 ×반복2회 ×정책7개, 총224개 출력이 저장된 선택 결과와 정확히 일치했다. 새 selector 비용에는 original/canonical 두 repair, 관측특징, 후보점수 및 mask조립을 포함한다. upstream 확률지도를 만드는 비용은 제외한다. 반복측정행을 독립 source root로 세지 않았다. 공유CPU에서 순서를 교대해 측정한 기술적 시간이며 생산환경 지연을 보장하지 않는다.

## 9. Evidence integrity와 QA

| QA항목 | 결과 |
| --- | --- |
| frozen_code_unchanged | PASS |
| historical_dependencies_unchanged | PASS |
| planned_manifest_unchanged | PASS |
| distinct_planned_seeds | PASS |
| historical_seed_disjoint | PASS |
| counts_500_roots_3_fits | PASS |
| canonical_frozen_v13_reference_exact | PASS |
| models_unchanged_after_calibration | PASS |
| hidden_metadata_rejected_by_inference_contract | PASS |
| metadata_poison_does_not_change_cheap_observed_features | PASS |
| inference_does_not_call_label_accessor | PASS |
| feature_signature_observed_only | PASS |
| 225_feature_contract | PASS |
| training160_not_dependent_rows | PASS |
| training_rows_122880_120960 | PASS |
| metrics_exact_recomputed | PASS |
| score_replay_exact | PASS |
| all500_sources_audited | PASS |
| postrepair_timing_exact224 | PASS |
| baseline_kept_on_any_fail | PASS |
| under600MB | PASS |

검증한 source roots 500개, 조건행 7640개, model점수 배열 재생성 16200회, 선택정책 exact metric 27000회다. 학습 target과 평가에는 정답을 사용한다. 추론의225개 특징은 original/canonical 관측 문맥 190개, action one-hot 15개, 관측출력 통계 20개로 구성된다. label accessor를 오류로 바꾼 상태에서도 추론되었으며, group/condition/wavelength/true shift/target metadata를 넣으면 full pipeline은 등록되지 않은 입력키로 거부했다. cheap 관측특징은 해당metadata를 참조하지 않아 변하지 않았다.

처음 코드 초안에서 inherited mean_gate가 bool 하나를 반환한다는 API를 잘못 사용한 부분을 freeze와데이터생성 전에 수정했다. 원문은 initial_drafts/run_initial_draft.py에, 이유는 initial_drafts/CORRECTIONS.json에 보존했다. 이후 main run.py와protocol에는 변경이 없다. 최초QA는 숨은metadata를 무시할 것으로 기대했지만 기존pipeline은 등록되지 않은입력키를 올바르게 거부했다. QA기대치를 이 계약에 맞게 수정했으며 처음검증코드와 오류로그도 initial_drafts/qa에 보존했다. 실험설계·모델·성능결과는 바꾸지 않았다.

## 10. 다음 연구 판단

이번 결과는 원래 repair와raw를 모두 보존하면서 선택 타깃과 reference의 역할을 분리한 실증이다. 특정 OOD의 큰 손실이 줄더라도 original repair가 강한 normal clean high를 잃으면 원래 보호 목적을 충족하지 못한다. 그 경우 단순 raw fallback을 안전한 selector로 부를 수 없다.

다음 개선은 이번 확인셋을 다시 평가셋으로 재사용하지 않는 별도 프로토콜에서 다룬다. 우선 관측 특징과 후보순위오차의 관계를 분석하여, raw 또는 repair 중 한쪽을 고정하는 방식에서 더 나아가 관측 가능한 근거로 reference 자체를 선택하고 reference대비 실제 손실을 보수적으로 제어할 수 있는지를 연구할 가치가 있다. 새로운 routing층을 만들면 그 층의 오류와 비용도 별도로 검증해야 한다. 기존 HGB의 타깃중심화가 순위를 안정적으로 개선하지 않으면 pairwise/listwise 목적 또는 전체 후보 regret를 직접 줄이는 목적을 비교할 수 있다. 이 방향들은 아직 구현성과로 계상하지 않는다.

실제 Waymo/ABC 원본 pipeline, real-video 전이, multimodal physical model, production, 학술신규성은 모두 NOT VERIFIED다. 따라서 이 실험을 이미 검증된 실제world-model 해석 또는 새연구성과로 합쳐 기록하지 않는다.
