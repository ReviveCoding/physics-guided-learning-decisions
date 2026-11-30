# TwinResolve v0.10 실제 실행과 독립 재검수

## 1. 최종 판단

원본 calibration CSV 접근 문제를 해결했고 새 448 independent simulation roots에서 실제 학습과 확인을 완료했다. 새 cascade_future의 사전 정의 research gate는12개 조건 중0개를 통과했다. 기존 배포 baseline은 KEEP이다. 관측 횟수와 query-model 계산량의 감소를 의사결정 성과 우월성 또는 현실 비용 절감과 구분한다.

기존 v0.9의 historical exploratory 결과와 NO ADVANCE 판단을 덮어쓰지 않았다. 이번 결과는 새 source roots와 별도로 고정한 v0.10 protocol에 대한 판단이다. 결과가 유리한 policy를 confirmation에서 다시 선택하지 않았다.

## 2. 해결한 원본 접근 문제

512-row simulation_calibration.csv를 두 archive 내부 위치에서 복구했다. 두 CSV의 SHA-256은 원래 bank_time.json의 source SHA와 일치했고, 복구한 Python simulator의 SHA는 기존 동결 Python source의 SHA와 일치했다. Original C++로 기존 train root0을 재현했으며 feature·outcome 최대 오차0, metadata exact equality를 확인했다.

새 independent root 생성이 막혀 있던 문제는 해소됐다. 원본 empirical calibration 자료는 고정되어 있으므로 새 실제 차량 관측, 현실에서의 causal effect 또는 source population의 대표성을 확보한 것은 아니다. 근거: SOURCE_RECOVERY_KO.md, SOURCE_REPLAY_QA.json, SOURCE_RECOVERY_V10.json.

## 3. 데이터와 학습 범위

| 역할 | Independent roots | Context별 future fleet repeats | 사용 |
|---|---:|---:|---|
| Fit |128|8|새 G/Q 및 stage0 heads |
| Development |64|8|고정23 arms 중 조건별 선택 |
| ID confirmation |128|32|새 독립 ID 확인 |
| OOD confirmation |128|32|REF 조합의 새 독립 확인 |

Namespace는2026112510이며 role/index를 포함한 SeedSequence를 사용했다. 동일 root의 모든 view/action 비교에는 같은 original fleet 및 future fleets를 사용한다. OOD는 새 gate fitting에서 제외한 REF 조합이며 전체 연구 역사에서 처음 정의한 물리 조건이라는 의미는 아니다.

기존 action/query/continuation models 및 v0.9 first gates는 동결했다. 새 Ridge model fits는108개, 대응 scaler fits는54개다. Ridge108에는 stage1 OOF fits48과 최종 models60이 포함된다. Frozen action/query/continuation refit0이다. 기존15 policies에 새8 arms를 추가했으며 과거 비교군을 삭제하지 않았다.

원 실행은 마지막 OOD 비교 구간에서 실행 세션이 없어져 중단됐고, 완료된 자료를 그대로 사용해 같은 frozen runner를 재개했다. 재개 구간 elapsed는34.18초다. 원 구간의 종료 시간이 없어 정확한 전체 elapsed는NOT VERIFIED다. 기존1,637개 결과 파일의 bytes를 보존했으며 재개에서 새 source draw와 model fit은0이다. 최초 로그, 중단 전 snapshot과 재개 로그는EXECUTION_INTERRUPTION.json 및 EXECUTION_COMPLETION.json과 함께 보존했다. Numerical threads1, local CPU, GPU 및 원격 계산0이다. 공유 host의 elapsed time이며 production benchmark가 아니다. 독립 peer의 재계산은 별도 비용이며 model fitting과 새 source 생성이 없다.

## 4. 실제 적용한 알고리즘 변경

먼저 no-query와 기존 frozen on-cost continuation을 관측 정보만으로 확정했다. 그 두 계획의 signed gain G와 query count Q를 학습 target으로 저장했다. Original single-fleet return과 future mean return은 별도 heads로 학습했다. 음수 gain을 버리지 않았다.

Matched Ridge는 G만으로 첫 query 진입을 결정한다. Net-stage1은 E[G]−cE[Q]를 사용하며 최초16 query predictions의 동일한6개 summary를 입력으로 쓴다. c0에서는 matched Ridge와 net-stage1의 view/action plans가 정확히 같아야 한다.

Cheap-stage0는 view0와 no-query에도 필요한8개 action-view predictions에서6개 feature를 계산한다. 중단하면 최초16 query predictions를 실행하지 않는다. Cascade는 cheap stage0를 통과한 경우에만 net-stage1을 실행한다. Stage0의 cascade target은4-fold OOF stage1 decisions에서 만들었다. OOF stage1의 training roots96과 최종 stage1의128을 구별한다. 이 차이는 기존 surrogate target과 실제 refit policy의 잔여 차이다.

진입 후에는 첫 query의 pilot argmax와 기존 frozen second-query continuation을 유지했다. Query budget2와 action resource budget8을 바꾸지 않았다. Stage0의 compute-saving과 stage1의 cost-aware stopping은 별도 arms로 비교했다.

## 5. 비용과 표본 단위

Panel은8개의 decision contexts로 구성된다. 각 context의 simulator는8 vehicles의 mean unmet와 mean electricity cost를 반환한다. J는8개 context objective의 평균이고 G는 그 8개 context objective 합의 차이다. c는 합산 objective 단위의 가상 query penalty이므로 평가식은 J+cQ/8이다. c는 측정된 dollar acquisition cost가 아니다. Price5는 electricity cost에 곱하는 objective weight다.

이 설명은 frozen protocol의 짧은8sessions 표현을 정확화한 것이며 계산식, outcome estimator, cost grid, threshold 또는 모델을 바꾸지 않았다. COST_NORMALIZATION_CLARIFICATION.json 및 최초 설계 문서를 보존했다.

세 고정 model checkpoint는 같은 root 안에서 먼저 평균한다. Confirmation strata별 independent N은128이며384가 아니다. Future repeats32회도 독립 history count에 곱하지 않는다. Fixed calibration source와 fitted models에 조건부인 근사 추론이다.

## 6. 고정된 primary의 전체 확인 결과

차이는 cascade_future minus comparator이며 음수가 좋다. U48은 4 comparators ×2 prices ×3 costs ×2 strata의48개 단측 upper를 사전에 정한 family 수준으로 보정한 값이다. 마지막 point 차이는 전체 legacy15 중 가장 낮은 mean과의 차이다.

| Stratum | Condition | Δ vs no-query | U48 vs no-query | Max U48 among4 | Δ vs best legacy15 | Gate |
|---|---|---|---|---|---|---|
| ID | p0_c0.0 | -0.0064556 | -0.0016976 | +0.0034155 | +0.0027647 | FAIL |
| ID | p0_c0.01 | -0.0043787 | +0.0001540 | +0.0035111 | +0.0023515 | FAIL |
| ID | p0_c0.05 | -0.0005374 | +0.0028614 | +0.0028614 | -0.0005374 | FAIL |
| ID | p5_c0.0 | -0.0013864 | +0.0017121 | +0.0044272 | +0.0011130 | FAIL |
| ID | p5_c0.01 | -0.0002293 | +0.0021671 | +0.0035104 | +0.0001054 | FAIL |
| ID | p5_c0.05 | +0.0001979 | +0.0011062 | +0.0011062 | +0.0001979 | FAIL |
| OOD | p0_c0.0 | -0.0028304 | +0.0008676 | +0.0036148 | +0.0018125 | FAIL |
| OOD | p0_c0.01 | -0.0016134 | +0.0018757 | +0.0028492 | +0.0005415 | FAIL |
| OOD | p0_c0.05 | +0.0014192 | +0.0039906 | +0.0039906 | +0.0014192 | FAIL |
| OOD | p5_c0.0 | -0.0016112 | +0.0012651 | +0.0035618 | +0.0009748 | FAIL |
| OOD | p5_c0.01 | +0.0006314 | +0.0031103 | +0.0043397 | +0.0016201 | FAIL |
| OOD | p5_c0.05 | +0.0001931 | +0.0013342 | +0.0013342 | +0.0001931 | FAIL |

Research gate는4개 U48가 모두0 미만이고 legacy15 point mean보다 나쁘지 않으며 resource/observation 검사가 유효해야 통과한다. Legacy15 모두에 대한 통계적 우위를 증명하는 family라고 설명하지 않는다.48개의 comparator별 전체 수치는 results/confirmation_id_contrasts.json 및 confirmation_ood_contrasts.json에 있다.

95% descriptive interval과 U48를 함께 저장했다. 20,000 paired bootstrap draws의 conditional percentile approximation이며 정확한 finite-sample risk certificate가 아니다. Root 수와 극단 quantile의 Monte Carlo 오차 때문에0 포함을 동등성이나 효과 부재의 증명으로 바꾸지 않는다.

## 7. Development 선택과 primary의 구분

아래 정책은 confirmation roots를 만들기 전에 development에서 고정했다. 표의 delta는 confirmation no-query 대비 기술적 차이이며, 해당 정책이 별도의 family 검정을 통과했다는 뜻은 아니다.

| Condition | Frozen development choice | ID Δ vs no-query | OOD Δ vs no-query |
|---|---|---|---|
| p0_c0.0 | on_sign | -0.0057891 | -0.0032717 |
| p0_c0.01 | on_sign | -0.0041810 | -0.0016376 |
| p0_c0.05 | no_query | +0.0000000 | +0.0000000 |
| p5_c0.0 | ex_cost | -0.0022628 | -0.0021390 |
| p5_c0.01 | ex_cost | -0.0000493 | +0.0001006 |
| p5_c0.05 | net_stage1_future | +0.0006676 | +0.0011481 |

Formal primary는 선택 결과와 관계없이 cascade_future였다. Confirmation의 point-best arm은 진단으로 저장했으며 위 선택을 덮어쓰지 않았다. c별 고정된 legacy15의 전체 point cost frontier도 저장했다. 새로운 cost-adaptive policies는 평가한 세 c에서만 해석하며 모든 연속 비용에 걸친 최적성을 주장하지 않는다.

## 8. Target 일치의 효과

같은 Ridge 구조, fitting roots와 cost0에서 original-label head와 future-label head를 비교했다. 아래는future objective의 point mean이며 새로운 formal contrast family를 사후 추가한 것이 아니다.

| Stratum | Price | Original-target Ridge | Future-target Ridge | Future minus original | Original Q | Future Q |
|---|---|---|---|---|---|---|
| ID | 0 | 8.21439625 | 8.21145442 | -0.00294183 | 1.0651 | 1.4740 |
| ID | 5 | 16.84395988 | 16.84278959 | -0.00117029 | 1.2005 | 1.2109 |
| OOD | 0 | 9.02304832 | 9.02198852 | -0.00105980 | 1.0755 | 1.4948 |
| OOD | 5 | 17.35517417 | 17.35501820 | -0.00015597 | 1.1823 | 1.1927 |

Target mismatch를 제거하는 설계의 구현은 확인됐다. 이 table에서 future-target이 낮은 조건이 있더라도 모든 조건의 일반화 우위나 별도 검정의 통과로 확대하지 않는다. Fit/development8와 confirmation32 draws는같은 conditional expectation의 서로 다른 Monte Carlo 정밀도다.

## 9. 관측 횟수와 계산 비용

Base는 frozen on_cost다. Model rows는query predictor에 입력된 행 수이며 추가 G/Q regression rows와 action-view rows는별도 저장했다. Wall median은각 checkpoint/root의 실제 호출 시간 기술통계다.

| Stratum | Condition | Base Q | Cascade Q | Base query rows | Net-stage1 rows | Cascade rows | Cascade median ms |
|---|---|---|---|---|---|---|---|
| ID | p0_c0.0 | 1.5833 | 1.2552 | 30.000 | 28.797 | 24.438 | 17.510 |
| ID | p0_c0.01 | 1.5833 | 1.1250 | 30.000 | 27.667 | 22.188 | 16.790 |
| ID | p0_c0.05 | 1.5833 | 0.6016 | 30.000 | 23.000 | 13.161 | 7.773 |
| ID | p5_c0.0 | 1.5521 | 0.9062 | 29.927 | 26.901 | 20.120 | 15.487 |
| ID | p5_c0.01 | 1.5521 | 0.5990 | 29.927 | 24.604 | 15.234 | 8.194 |
| ID | p5_c0.05 | 1.5521 | 0.0781 | 29.927 | 17.932 | 7.286 | 4.121 |
| OOD | p0_c0.0 | 1.5599 | 1.2891 | 29.964 | 29.234 | 25.234 | 18.959 |
| OOD | p0_c0.01 | 1.5599 | 1.1380 | 29.964 | 28.104 | 22.922 | 18.536 |
| OOD | p0_c0.05 | 1.5599 | 0.5859 | 29.964 | 23.036 | 13.531 | 7.625 |
| OOD | p5_c0.0 | 1.5365 | 0.8411 | 29.964 | 26.792 | 18.297 | 16.815 |
| OOD | p5_c0.01 | 1.5365 | 0.5312 | 29.964 | 25.042 | 13.255 | 7.352 |
| OOD | p5_c0.05 | 1.5365 | 0.0599 | 29.964 | 18.297 | 7.083 | 3.687 |

Stage0 중단 시 query-model rows0과 observation purchase0을 실제로 검수했다. 계산 경로가 줄었다는 구조적 증거와 objective 개선 증거를 구분한다. No-query도 전체 비교군에 포함되어 있으므로 많은 비용을 절감한 candidate라도 no-query보다 좋은지를 계속 확인한다.

Cost-independent legacy와 matched Ridge는c0에서 얻은 실제 plan·timing을 다른 c에 재사용했다. 이를새로운 latency 반복 관측으로 세지 않았다. New adaptive arm은 각 c에서 실제 실행했다. 공통 hardware의 isolated 반복 timing이 아니므로 production speedup ratio로 외삽하지 않는다.

## 10. 독립 재검수

Peer audit 최종 상태는PASS다. Source/model/binary freeze,448 fresh roots, historical bank overlap, saved fleet replay, budgets, observed-only gate, c0 equality, cost-independent reuse, raw objectives 및48개 contrasts를 검수했다. 상세 수와 최대 오차는상위 verification/PEER_TWIN.json에 있다.

검수기는 model을 fit하거나 새 root를 생성하지 않는다. OOF fold regressors48개는 별도 보존되지 않았고 검수에서 재학습하지 않았다. 전체108회 fit은 frozen code, 저장된 metadata, root folds와 최종60개 regressors로 확인했다. 저장된 future_days/theta를 original native simulator로 replay한 결과는새 실험이 아니라 기존 outcome 재계산이다. 고정 코드, 모델, threshold와 선택이 그대로인지 확인했다.

## 11. 다음 연구의 실제 조건

이번 버전에서 해결한 것은 원본 접근, fresh simulator confirmation, matched target 비교와 stage0의 실제 계산 생략이다. 어떤 조건에서 query를 구매해야 의사결정 손실과 가상 비용을 함께 줄이는지에 대한 보편적인 정책 우위는별도 문제로 남는다.

새 연구를 진행한다면 먼저 no-query와 전체 legacy frontier를 이기는 관측 support가 충분한지 fitting/development 자료에서 확인해야 한다. 그 다음 조건부 gain 및 query-count 예측의 오차를 분리하고, stage0의 OOF continuation과 최종 continuation 차이를 줄이는 설계를 검토할 수 있다. 이번 confirmation 자료로 c, Ridge alpha, feature, threshold를 다시 고르지 않았다.

## 12. 최초본과 관련 문헌

최초 source 3개를 source_v1_before_review에 보존했다. G-only Q 호출, mean/median, frozen binary/model/cache 검사와 legacy frontier 설명은첫 새 draw/fit 전에 교정했다. 확인 실행 중 발견한 context/vehicle 단위의 설명은별도 ledger에 보존했다. 과학적 code나 estimator를 바꾸지 않았다.

정보 획득의 비용·가치와 risk-control 검정은 기존 연구 주제다. 이번 implementation의 참신성은 NOT VERIFIED다. EDDI나 Learn then Test의 방법 또는 보장을 그대로 구현했다고 주장하지 않는다.

- [EDDI: Efficient Dynamic Discovery of High-Value Information with Partial VAE](https://proceedings.mlr.press/v97/ma19c.html)
- [Learn then Test](https://arxiv.org/abs/2110.01052)

주요 추적 위치는results/protocol_frozen.json, training_SEED.npz, cascade_oof_SEED.npz, heads_SEED.joblib, selection_before_confirmation.json, root banks, blocks, plans 및results.json이다.
