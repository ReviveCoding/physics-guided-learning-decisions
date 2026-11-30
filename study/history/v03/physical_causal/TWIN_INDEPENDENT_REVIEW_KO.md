# TwinResolve v0.3 독립 코드 검토

검토 대상: `../twinresolve/budget_query.py`

검토 범위: 코드와 데이터 접근 경계. 실험 결과를 이용해 설계를 조정하지 않았으며 Twin 파일은 변경하지 않았다.

## 확인한 사항

| 항목 | 결과 | 근거 |
|---|---|---|
| Common-reference target | PASS | 모든 view/action의 target은 동일한 base-view joint16의 unmet/cost에서 해당 outcome을 뺀 값이다. view마다 joint16을 0으로 재설정하는 이전 비교 불일치를 방지한다. |
| Utility 부호 | PASS | 두 output 모두 감소량이므로 `gain_unmet + price * gain_cost`가 unmet + price × cost를 줄이는 방향과 일치한다. |
| Query-gain decomposition | PASS | before − adapted와 adapted − after의 합은 before − after와 정확히 같다. old/new action 모두 동일 B=8 allocation 안에 있다. |
| Opportunity curve | PASS | `V_others(B)-V_others(B-c)`를 c=0,1,2에 계산한다. 연속 미분이나 단일 shadow price로 잘못 근사하지 않는다. |
| Action teacher cross fitting | PASS | 전체 support panel을 fold로 분할한다. held-out panel의 labels는 해당 teacher의 fit에 들어가지 않는다. |
| Evaluation observation access | PASS, 코드 범위 | `plan`은 ObservationStore.base와 purchase로만 실제 view를 가져온다. query value feature는 현재 접근 가능한 history와 action prediction으로 만들어진다. |
| Local comparator columns | PASS | LOCAL_COLUMNS는 opportunity 3개와 global selected action 5개를 제외한다. 자신의 base history, action gain, query mode, price, remaining budget은 유지한다. |
| Outcome-aware oracle | PASS, 서술 범위 | 실제 미래 outcome lattice를 사용하므로 실행 가능한 정책이 아닌 optimistic diagnostic bound로 명시되어 있다. |
| 실제 계산 비용 최적화 | NOT VERIFIED | B/Q는 여전히 추상 자원 단위이며 실제 wall-clock/전력/annotation cost를 측정하지 않았다. |
| 일반적인 신규성 | NOT VERIFIED | 이 코드 검토는 전면적인 문헌 독창성 검증이 아니다. |

## 반드시 유지할 해석 제한

1. Query model의 학습 문맥은 stage별 무작위 purchased mask이다. 학습된 정책이 실제로 방문하는 adaptive state 분포와 같다고 가정할 수 없다. 이는 관측 leakage가 아니라 off-policy context generalization 문제이다.
2. Decomposed 65-tree head 두 개와 direct-total 130-tree head 한 개는 총 tree 수만 맞춘 비교다. hypothesis class, regularization, fitting dynamics가 완전히 동일하지 않다.
3. 각 family는 development data에서 price와 threshold를 별도로 선택한다. 전체 policy comparison으로는 적절하지만, 결과 차이를 decomposition 단일 요소의 인과 효과로 해석하려면 같은 price/threshold에서의 사전 고정 비교가 추가로 필요하다.
4. Dev cost guard는 evaluation outcome의 monetary guarantee가 아니다. OOD 결과에서 별도로 cost delta를 보고해야 한다.
5. 모든 original/A/B evaluation roots는 이전에 노출된 historical supports이다. 새로운 연구 방법을 코드로 구현한 사실과 독립적인 새 simulator cohort의 confirmation을 구분해야 한다.
6. Query 비용은 observation count에 제한으로 반영되지만, 실제 query latency나 monetary charge가 loss에 포함된 것은 아니다.

초기 검토에서 critical leakage 또는 decomposition algebra 오류는 발견하지 않았다. Custom model object의 `__main__` pickle 경로 문제가 별도 검사에서 확인되어, 기존 fitted artifact를 보존한 상태에서 portable sklearn-head export와 replay를 추가하기로 했다. 해당 export의 최종 결과는 별도 검산 기록을 따른다.


## 실행 결과 추가 검토

검토 자료: TwinResolve의 results/results.json, results/posthoc_ablation_comparisons.json, selection_frozen.json 및 저장된 plans_and_metrics.npz. 결과 파일은 변경하지 않았다.

### 비교군 연속성

v0.3 joint16의 OOD views/actions와 B의 전체 metric 배열은 세 seed 모두 v0.2 all_joint16과 정확히 일치했다. Metric 최대 차이는 0이었다. 따라서 이번 primary reference는 기존 동일 query-policy joint16과 일관된다. 다만 v0.3 fixed_discrepancy는 새 action learner에 고정 query rule을 붙인 ablation이며, 원본 v1 전체 정책과 같은 이름으로 해석해서는 안 된다.

### 결과 해석

| Historical B 비교 | Unmet delta, kWh/session | 95% interval | 해석 |
|---|---:|---|---|
| Decomposed minus joint16 | −0.0167183 | [−0.0272413, −0.0064009] | 이 노출된 historical bank에서 유망한 전체 정책 결과 |
| Decomposed minus uniform query | −0.0136967 | [−0.0201186, −0.0075215] | 같은 action learner에서 학습된 query 방식의 후속 연구 가치 |
| Decomposed minus local query | −0.0013141 | [−0.0055505, +0.0032419] | budget coupling의 별도 성능 기여 미확인 |
| Decomposed minus direct total | −0.0005904 | [−0.0052078, +0.0038792] | decomposition의 별도 성능 기여 미확인 |

Decomposed의 B electricity cost는 joint16 대비 +0.0073548 USD/session, 95% interval [0.0046072, 0.0101080]이다. Unmet 감소와 비용 증가를 함께 설명해야 한다. Decomposed는 평균 3.421875 queries, local은 3.515625, total은 3.109375 queries를 사용했다. 모든 실제 선택 price는 0이었지만 threshold와 query 수는 다르므로 단일 알고리즘 요소의 완전히 고정된 비교라고 표현하지 않는다.

원래 OOD outcome의 unmet delta는 −0.0384691이고 interval은 [−0.0699008, −0.0045092]이다. ID outcome에서는 −0.0137669, interval [−0.0526159, +0.0290025]로 일관된 일반화 개선은 미확인이다. 모든 표의 interval은 노출된 historical supports와 고정 seed에 조건부인 설명용 값이다. 다수의 family와 metric 중 유리한 결과만 선택해 독립 확인으로 제시해서는 안 된다.

### Oracle와 noise 수치의 정확한 범위

Fixed-view oracle unmet은 8.8564983 kWh/session으로 joint16에서 최대 0.0590919의 차이를 보인다. All-view oracle은 8.8026223으로 추가 차이가 0.0538759이다. 이 oracle들은 실제 B outcome을 알고 선택하며 B/Q 제약만 적용한다. Development의 +0.02 USD cost guard는 적용하지 않는다. 따라서 이 수치는 비용 제약까지 만족하는 실행 가능·학습 가능 VOI가 아니라, 더 완화된 outcome-aware optimization의 낙관적 headroom이다.

A/B action-contrast RMSE 0.126877과 view별 best-action agreement 58.8542%는 동일 support roots에 대한 두 개의 archived 32-fleet 평균 사이 차이를 요약한다. 이를 single-fleet variance, 근본적 불확실성의 추정치 또는 새로운 independent support cohort의 검증으로 해석할 수 없다. 소규모 action 차이를 식별하기가 어렵다는 후속 진단 근거로만 사용한다.

최종 판단은 원래 실험 분석의 결론과 일치한다. 학습된 query acquisition은 후속 검증할 가치가 있지만, 이 방법의 차별화 요소인 budget decomposition/opportunity context가 simpler alternatives보다 낫다는 근거는 아직 없다. 기존 기준선과 검증된 연구 성과는 유지한다.
