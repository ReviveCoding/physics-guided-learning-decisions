# Physical-Causal v0.3 결과

## 채택 판단

Response-aligned internal diagnostic를 구현했고, 동일 용량의 observable-only 위험 예측기보다 실제 response error를 더 잘 예측했다. 하지만 이 진단으로 선택한 추가 학습 자료가 최종 repair 성능을 개선한다는 근거는 충분하지 않았다. 진단 모듈은 후속 연구 후보로 유지하며 uniform repair baseline은 대체하지 않는다. 수식, 선행연구, 성립 조건과 반례는 METHOD_KO.md를 참고한다.

## 구현

평균 절대 ablation 크기를 signed response contrast로 변경했다. Root 단위 5-fold OOF와 shuffled negative control로 증분 예측 가치를 먼저 검사한다. Unlabeled meter histories의 cluster별 비례 quota와 75% uniform anchor를 유지하고 나머지만 위험 점수로 선택한다. OOF gate를 통과하지 못하면 동일 uniform-coverage 선택으로 복귀한다.

원래 simulator와 native checkpoints 17/43/97은 고정했다. 새 namespace에서 pilot 800, pool 1,920, evaluation 960 paired roots를 생성했다. 모든 arm은 공통 pilot 800 + selected pool 480 = 1,280 labeled roots를 사용한다. 평가 strata는 A/B/ordinary/S/T이다. Selection과 repair model을 저장한 뒤 evaluation roots를 생성했다. CPU NumPy/scikit-learn 실행 시간은 이 환경에서 13.60초였다.

## 진단 예측

MSE 단위는 A²이다.

| Seed | Observable OOF MSE | Internal OOF MSE | Shuffled OOF MSE |
|---|---:|---:|---:|
| 17 | 6.3658 | 6.1644 | 6.5333 |
| 43 | 6.4178 | 5.9126 | 6.5498 |
| 97 | 6.6411 | 6.2191 | 6.8106 |

OOF MSE는 observable-only 대비 seed 평균 상대 5.80% 감소하여 screening gate를 통과했다. Selection 동결 후 전체 pool에서의 감소는 평균 7.83%였다. Internal minus observable MSE 차이는 −0.5737 A², 설명용 root/stratum bootstrap 95% interval은 [−0.7638, −0.3756] A²였다. Pool 분석은 후속 기술적 분석이며 그 결과로 선택 규칙을 바꾸지 않았다.

## 최종 repair 결과

A/B 값은 두 stratum에 같은 가중치를 주고 세 고정 seed를 평균한 값이다. Factual metric은 32 A query이다.

| Arm | A/B response MAE, A | A/B factual MAE, A | Ordinary factual MAE, A |
|---|---:|---:|---:|
| Native | 3.8804 | 3.3111 | 2.2378 |
| Uniform stratified | 1.9690 | 1.7141 | 1.0622 |
| Uniform coverage, 주 비교군 | 1.9774 | 1.7118 | 1.0650 |
| Observable risk + coverage | 1.9695 | 1.7050 | 1.0632 |
| Internal risk + coverage | 1.9527 | 1.6691 | 1.0547 |
| Shuffled internal + coverage | 1.9543 | 1.6892 | 1.0493 |
| Magnitude score + coverage | 1.9943 | 1.7031 | 1.0582 |

Gated candidate는 internal arm과 같다. Uniform coverage 대비 response MAE 차이는 −0.0246 A, 95% interval [−0.0558, +0.0092] A로 사전 채택 기준을 충족하지 못했다. 추가 설명용 비교에서 internal minus shuffled는 −0.0016 A, 95% interval [−0.0279, +0.0255] A이다. 최종 학습 이득을 내부 진단의 효과라고 주장할 수 없다. Factual MAE의 −0.0427 A 감소는 주 response metric을 대체하지 않는다.

Internal의 S/T response MAE는 각각 2.3409/2.0979 A이고 uniform coverage는 2.3545/2.0953 A이다. 모든 물리 변화에서 우수하다는 근거도 없다.

## 남은 연구 문제

이번 결과는 내부 feature가 제한된 위험 예측기에서 유용한 representation일 수 있다는 증거다. 고정 모델의 내부 feature는 원관측의 결정적 함수이며 새로운 조건부 정보가 아니다. Risk가 큰 샘플과 학습 후 개선이 큰 샘플을 구분하는 것이 다음 연구 문제다.

Native causal abstraction, mediation, native weight의 mechanism repair, 실제 sensor deployment, foundation-model scale은 입증하지 않았다. 알려진 loss prediction/active learning/diversity 자체의 신규성을 주장하지 않는다. 구체적인 조합의 전면적인 문헌 독창성은 NOT VERIFIED이다.

모든 arm의 label 수는 같지만 계산량은 다르다. 주요 acquisition에 기본 native forward 65,280개와 추가 ablation forward 261,120개가 필요했다. Parity/audit replay는 별도이다. Uniform acquisition에는 이런 계산이 필요하지 않는다. Simulator가 전체 pool outcome을 생성하므로 실제 annotation 또는 simulation 비용 절감 실험이 아니다.

Bootstrap은 paired root 단위로 하고 seed를 먼저 평균한다. Interval은 해당 고정 seed에 조건부이다.

## QA와 초기본 보존

| 항목 | 결과 |
|---|---|
| Signed contrast / cancellation / quota / gate 등 11 tests | PASS |
| Fitted model을 별도 프로세스에서 replay | PASS, 최대 오차 0 |
| Source simulator truth 재구성 | PASS, exact |
| 동일 label budget / cell quota | PASS |
| Frozen code / protocol / model / selection hash | PASS |
| 제공된 R6 registry와 v0.2 physical/history fingerprints | PASS, collision 0 |
| 전체 미제공 역사까지의 freshness | NOT VERIFIED |
| 최종 response 개선 / 전면적 신규성 | NOT VERIFIED |

초기 audit에는 NumPy boolean stdout serialization 오류와, native float32 contrast를 독립 float64 방식으로 재구성할 때의 5.8×10⁻⁹ A roundoff를 지나치게 엄격하게 검사한 문제가 있었다. Initial code/results는 initial_audit/에 보존했다. Audit 출력과 dtype별 tolerance만 수정했으며 실험 코드, 학습 모델, prediction 및 결과 수치는 변경하지 않았다. Float64 repair summary 오차는 4.44×10⁻¹⁶ A이다. AUDIT_CORRECTION.json에 구분했다.

## 재현

physical_causal 폴더에서 실행한다.

    python3 -m unittest discover -s . -p test_response_selection.py -v
    python3 audit_results.py --source source_snapshot/Physical_Causal_R6_Experiments_and_Results
    python3 response_selection.py --source source_snapshot/Physical_Causal_R6_Experiments_and_Results --out replication

Replication은 동일 namespace의 재현이며 독립 검증이 아니다. Registry를 지정하지 않은 audit 재실행은 과거 fingerprint 검사만 NOT VERIFIED로 남긴다. 최초 검사는 전달된 results/audit.json과 audit.log에 보존했다. 원본과 v0.2는 수정하지 않았다.


독립 코드 검토에서 blocking leakage는 발견되지 않았다. 다만 shuffled control은 전체 pilot에서 먼저 feature를 섞으므로 feature-only transductive control이라는 한계가 있다. Label leakage는 아니며 현재 결과를 수정하지 않았다. 다음 protocol에서 fold 안에서 따로 섞는 방식이 권장된다.
