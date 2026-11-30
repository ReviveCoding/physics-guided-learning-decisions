# TwinResolve v0.6 초기 실행 결과

## 결론

고정 후속 정책의 실제 선택 경로를 학습하는 target과 12개 관측 기반 acquisition summaries를 구현했다. 세 seed, 13개 사전 고정 정책을 같은 A/B/C 역할 분할로 실행했다. Target 정합성은 검증됐지만, matched immediate 또는 predicted-continuation보다 우수하다는 근거는 확인하지 못했다. 기준선은 유지한다.

모든 결과는 이미 노출된 64개 historical support panel의 탐색 비교다. 새로운 독립 cohort가 아니며, 아래 CI는 여러 대비에 대해 조정하지 않은 descriptive paired bootstrap이다. 세 seed를 root별로 평균한 뒤 64개 panel을 bootstrap했다.

## 구현한 변경

- Action A 128 roots, terminal/pilot B 64 roots, first-head C 64 roots를 분리했다. C target 생성과 최종 정책이 같은 A/B 모델을 사용한다.
- Stop과 실제 음수 continuation을 구분했다. 조회한 G2가 음수이면 보존하고, stop에만 0을 부여한다.
- Exact-two는 강제 terminal 선택에 맞는 별도 rollout target으로 first head를 학습했다.
- Context는 기존 40개 feature와 B에서 학습한 one-step predictor로 계산한 12개 요약이다. 미구매 observation은 입력하지 않는다.
- 모든 first head는 HGB130이며, context arm의 추가 predictor와 실제 계산량을 별도로 기록했다.

## Price 0 primary 결과

| 정책 | Unmet kWh/session | Electricity USD/session | 조회/panel | Query model rows/panel |
|---|---:|---:|---:|---:|
| no_query | 8.935274 | 1.670288 | 0.0000 | 0.0000 |
| base_immediate | 8.926940 | 1.671157 | 1.9635 | 29.7812 |
| base_predicted | 8.929757 | 1.671226 | 1.9948 | 30.0000 |
| base_rollout | 8.930988 | 1.670590 | 1.8958 | 29.2708 |
| base_permuted | 8.927334 | 1.671223 | 1.9271 | 29.4896 |
| context_immediate | 8.928734 | 1.671053 | 1.9740 | 45.8542 |
| context_predicted | 8.929280 | 1.670890 | 1.9948 | 46.0000 |
| context_rollout | 8.925856 | 1.671598 | 1.9010 | 45.3438 |
| context_shuffled | 8.931263 | 1.670448 | 1.8073 | 44.6875 |
| base_immediate_exact | 8.926350 | 1.671386 | 2.0000 | 30.0000 |
| base_rollout_exact | 8.929048 | 1.671026 | 2.0000 | 30.0000 |
| context_immediate_exact | 8.928456 | 1.671245 | 2.0000 | 46.0000 |
| context_rollout_exact | 8.927130 | 1.671404 | 2.0000 | 46.0000 |

낮은 unmet가 좋다. No-query도 같은 A-only action backbone을 사용한다. v0.5의 256-root backbone과 다르므로 cross-version 수치 차이를 새 target의 효과로 해석하지 않는다.

## 사전 고정 paired 비교

| Candidate − comparator | Unmet 차이 kWh/session | 95% descriptive CI |
|---|---:|---|
| base_rollout__vs__base_immediate | +0.004048 | [-0.000621, +0.008499] |
| base_rollout__vs__base_predicted | +0.001230 | [-0.002953, +0.005470] |
| context_rollout__vs__context_immediate | -0.002878 | [-0.006840, +0.001014] |
| context_rollout__vs__context_predicted | -0.003424 | [-0.007358, +0.000628] |
| context_rollout__vs__base_rollout | -0.005132 | [-0.009440, -0.001048] |
| context_immediate__vs__base_immediate | +0.001794 | [-0.001790, +0.005303] |
| base_rollout__vs__base_permuted | +0.003654 | [-0.000103, +0.007528] |
| context_rollout__vs__context_shuffled | -0.005407 | [-0.009858, -0.001004] |
| base_rollout_exact__vs__base_immediate_exact | +0.002698 | [-0.001424, +0.006972] |
| context_rollout_exact__vs__context_immediate_exact | -0.001325 | [-0.005199, +0.002530] |

Context rollout은 base rollout 및 context-shuffled보다 낮은 unmet를 보였고 두 비조정 구간은 0 아래였다. 그러나 같은 context를 쓰는 immediate와 predicted-continuation 대비 구간은 0을 포함했다. 더 나쁜 base rollout만 비교해 rollout 방식의 전반적 우위를 주장할 수 없다.

추가 설명용 사후 비교에서 context rollout − base immediate는 -0.001084 kWh/session, CI [-0.005510, +0.003651]였다. 이는 사전 primary gate가 아니며 채택 판단에 사용하지 않았다.

정확히 두 번 조회해도 rollout의 matched immediate 대비 우위를 확인하지 못했다. Context rollout은 auxiliary model 때문에 query rows가 base의 약 29.27에서 45.34로 증가했다. 이 값은 실제 latency나 금전적 query 비용과 같지 않다.

## Training continuation 진단

| Seed | 예측 continuation 평균 | 선택 경로의 signed 실제 평균 | 보존한 음수 G2 | Stop 비율 |
|---|---:|---:|---:|---:|
| 17 | 0.234735 | 0.019778 | 797 / 2048 | 0.000488 |
| 43 | 0.226538 | 0.032752 | 833 / 2048 | 0.010254 |
| 97 | 0.203860 | 0.055596 | 668 / 2048 | 0.006836 |

위 평균은 C training labels에 대한 price 0/5 혼합 panel benefit 단위다. Price 5는 전력 비용과 unmet의 tradeoff이므로 전체 표를 순수 kWh 차이라고 해석하지 않는다. Predicted continuation은 실제 선택 경로의 평균보다 컸지만, 그 차이만으로 population selection bias의 크기나 원인을 확정하지 않는다. Calibration, 모델 오차, 선택 효과를 분리한 추가 실험은 아니다.

총 2,298개의 음수 continuation label을 보존했다. 관측 정책이 실제로 선택한 경로를 평가한 것이며, realized maximum으로 대체하지 않았다.

## 검수와 최초 오류 수정

최초 verifier는 in-memory joblib object hash를 직렬화 이후에도 같은 값이라고 가정해 실패했다. 모델 파일 손상이나 target 변경으로 확인된 오류는 아니다. 메모리 객체 hash는 직렬화 후의 배열 표현에 민감하므로 영속 identity 검증에 부적절했다. 최초 stdout/stderr를 initial_attempts에 보존했다.

수정된 verify.py는 평가 전에 기록한 모델 파일 SHA, frozen scientific code 및 source SHA, 저장 모델로 재계산한 training path와 실제 policy decision을 검사한다. 학습 run.py와 numerical results는 변경하지 않았다. 최초 run.py 안의 verify branch는 이 초기 비이식적 검사를 그대로 보존한 기록이며, 사용 가능한 권위 있는 replay entry point는 verify.py다.

읽기 전용 replay는 4,992개 plan의 metric을 재계산했고 최대 오차는 0였다. 저장 모델로 C의 384개 선택 경로를 재계산한 label 최대 오차는 2.49e-14, terminal prediction 오차는 0였다. 미구매 view perturbation 156개도 같은 plan을 유지했다.

전체 saved target의 argmax/stop 규칙, 음수 보존, G1+G2 합, role exclusion, query/action budget, exact-two 조건, candidate 순서에 대한 context 일관성도 통과했다. C path의 수치 재계산은 seed당 고정 4 roots를 대상으로 했으며, 모든 C root를 재실행한 것으로 표현하지 않는다.

## 상태

| 항목 | 결과 |
|---|---|
| Target와 최종 후속 정책 정합성 | PASS |
| 구매 관측 제한과 예산 | PASS |
| Signed realized-path target | PASS |
| 저장 model과 결과 replay | PASS |
| 최초 object-hash verifier | FAIL, 수정된 verifier로 대체 |
| Matched immediate/predicted 대비 우위 | NOT VERIFIED |
| 새 독립 support cohort | NOT VERIFIED |
| 전역 novelty와 optimality | NOT VERIFIED |
| 기존 기준선 교체 | NOT APPROVED |

전체 학습·평가 시간은 이 환경에서 302.21초였다. Hardware 성능 benchmark로 해석하지 않는다.
