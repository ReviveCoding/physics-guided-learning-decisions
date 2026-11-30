# TwinResolve v0.5 실행 결과

## 결론

조건부 두 단계 정책의 구현과 observation boundary, nested root exclusion, resource budget은 검증했다. 그러나 동일 용량의 한 단계 정책보다 unmet demand를 줄인다는 근거는 확인하지 못했다. 기존 기준선은 유지한다. 모든 결과는 이미 노출된 historical support cohort의 탐색 비교다.

## 고정 primary 비교: price 0

Unmet와 전력 비용은 session 평균이고 조회 수는 8-case panel 평균이다. 낮은 unmet가 좋다.

| 정책 | Unmet kWh/session | 전력 비용 USD/session | 실제 조회/panel | query model rows/panel |
|---|---:|---:|---:|---:|
| 조회 없음 | 8.918319 | 1.672558 | 0.000000 | 0.000000 |
| pooled greedy | 8.912757 | 1.672961 | 1.968750 | 30.000000 |
| 용량을 맞춘 depth1 | 8.910324 | 1.673443 | 1.937500 | 29.781250 |
| 조건부 두 단계 | 8.911761 | 1.673170 | 1.968750 | 30.000000 |
| continuation permutation | 8.913795 | 1.672813 | 1.968750 | 30.000000 |
| static pair | 8.910906 | 1.673242 | 1.723958 | 128.000000 |
| depth1, 정확히 두 조회 | 8.910192 | 1.673485 | 2.000000 | 30.000000 |
| 조건부, 정확히 두 조회 | 8.911502 | 1.673244 | 2.000000 | 30.000000 |

## 후보 빼기 비교군

| 비교 | Unmet 차이 | Paired 95% CI |
|---|---:|---|
| 조건부 − 용량을 맞춘 depth1 | +0.001438 kWh/session | [-0.001612, +0.004561] |
| 조건부 exact-two − depth1 exact-two | +0.001310 kWh/session | [-0.001738, +0.004426] |
| 조건부 − static pair | +0.000856 kWh/session | [-0.003866, +0.005725] |
| 조건부 − continuation permutation | -0.002033 kWh/session | [-0.005475, +0.001412] |

조건부 정책의 전력 비용 차이는 depth1 대비 -0.000273 USD/session이고 CI는 [-0.001124, +0.000548]이다. 이 차이도 확정적인 비용 우위로 해석할 수 없다.

Price 5 보조 비교에서도 조건부 − depth1 unmet 차이는 -0.000906 kWh/session, CI [-0.005196, +0.003374]로 0을 포함한다. 유리한 가격만 골라 최종 결과로 바꾸지 않았다.

## 이번에 해결한 비교 문제

v0.4의 한계였던 사전 고정 pair와 adaptive two-step의 차이를 실제 코드로 분리했다. Q=2와 Q=1 상태를 학습에 포함했고, main comparator의 모델 용량을 맞췄다. 정확히 두 조회를 강제해도 우위가 나타나지 않았으므로, 현재 결과를 단순히 조회 수 차이 때문에 가려진 이득으로 해석할 근거는 없다.

Static pair는 평균 조회가 더 적지만 query model이 평가하는 candidate row는 훨씬 많다. 계산 row는 latency 또는 실제 비용 측정과 같지 않다. 학습 시간과 query cost의 동등성도 주장하지 않는다.

## 검증

3,072개 저장 panel plan의 metric을 독립적으로 재생한 최대 오차는 0이다. 저장 모델의 정책 replay, 구매하지 않은 모든 view에 큰 임의값을 넣는 perturbation, query/action budget, exact-two count를 통과했다. 세 seed의 outer/inner teacher root exclusion과 continuation target이 predicted maximum인지도 검사했다.

run.py는 freeze 이후 수정하지 않았다. 평가 후 유리한 threshold나 정책을 선택하지 않았다. 전체 run은 해당 환경에서 약 285.9초였으며, 이는 다른 시스템과의 성능 벤치마크가 아니다.

## 연구 상태

| 항목 | 상태 |
|---|---|
| 조건부 두 단계 구현 | PASS |
| 관측 제한 및 데이터 분리 | PASS |
| 동일 용량·정확한 조회 수 통제 | PASS |
| 강한 비교군 대비 이득 | NOT VERIFIED |
| 독립 신규 support cohort | NOT VERIFIED |
| 모델의 전역 최적성·참신성 | NOT VERIFIED |
| 기준선 교체 | NOT APPROVED |

근거: results/protocol_frozen.json, teacher_exclusion_17/43/97.json, training_targets_17/43/97.npz, before_evaluation.json, plans_and_metrics.npz, query_access_log.json, results.json 및 QA.json.
