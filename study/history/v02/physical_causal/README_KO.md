# Physical-Causal Interpretability v0.2

## 결정

실제 동결 Transformer의 내부 attention 기여를 제거했을 때 출력이 얼마나 변하는지 계산하고, 이 진단값으로 보정 학습용 데이터를 선택하는 방법을 구현해 실험했다. 원본 체크포인트를 NumPy로 재생했으며, 새로운 시뮬레이터 root로 21개 보정 및 비교 모델을 학습했다.

이번 후보인 internal_diagnostic은 채택하지 않는다. 동일한 1,000-root 학습 예산의 uniform_stratified 보정이 더 우수했다. 원본 native 모델보다 좋아졌다는 사실만으로 새 진단 방법을 승인하지 않았다. 기존 프로젝트, 원본 모델, 이력서 수치는 그대로 유지한다.

## 실제 실행한 범위

| 항목 | 실행 내용 |
| --- | --- |
| 데이터 생성 | 원본 R6 data6.py와 동일한 물리 동역학, 새 protocol namespace와 train/evaluation root IDs |
| 학습 root | A/B/ordinary/S/T 각각 768개, 합계 3,840개 |
| 평가 root | A/B/ordinary 각각 512개, 합계 1,536개 |
| 비교 단위 | 한 root의 두 물리 world 및 네 query commands를 함께 처리 |
| native 모델 | 기존 학습 seed 17, 43, 97의 동결 체크포인트 |
| 새 학습 | 7 arms × 3 fixed native seeds = 21개 histogram gradient boosting 모델 |
| 동일 예산 비교 | 각 arm 1,000 roots, 8,000 world-command 학습 행, 동일 residual learner 설정 |
| 추가 강한 비교 | full_history_all만 3,840 roots, 30,720행을 사용. 동일 예산 비교로 취급하지 않음 |
| new evaluation | 새로 생성된 시뮬레이터 root에서 최초 1회 평가 후 결과에 따른 tuning 없음 |
| 실제 운영/현장 | 실행하지 않음 |

새 root의 물리 경로와 관측 fingerprint를 제공된 R6 노출 registry와 비교했을 때 역사적 충돌과 train/evaluation 간 충돌은 모두 0이었다. 제공되지 않은 R1~R5 전체 원자료까지 확인된 것은 아니므로 전역 과거 노출 완전성은 NOT VERIFIED다. 기존 R6 결과가 이번 가설에 영향을 주었으며, 동일 시뮬레이터를 사용한 탐색적 실험이다.

## 방법

1. 원본 checkpoint의 전체 입력을 재생해 native current prediction을 얻는다.
2. 마지막 query token에 전달되는 history tokens 0~6의 attention-value contribution을 0으로 만들고 동일한 나머지 network를 실행한다.
3. 원래 출력과 삭제 후 출력의 절대 차이를 두 world와 query 8/16/24/32 A에 걸쳐 평균한다.
4. 각 simulator 설계 stratum 안에서 이 진단값이 높은 200 roots를 선택한다.
5. 선택된 1,000 roots의 실제 학습 target residual을 예측하도록 gradient boosting 보정기를 학습한다. 추론 입력은 과거 명령 8개, 과거 측정 8개, query command, native prediction이다.

A/B/ordinary/S/T는 offline simulator의 알려진 실험 설계 정보로 표본 배분에만 사용한다. 배포 시 관측 가능한 hidden regime라고 주장하지 않으며, 추론 feature에는 들어가지 않는다. 실제 hidden S/T/P, capacity, 미래 target, 평가 결과는 보정기 입력이나 배포 gate에 들어가지 않는다.

내부 attention 삭제는 정상적인 물리 관측을 보장하는 intervention이 아니다. 이 진단으로 학습 데이터를 고르는 효과를 시험했으며, 인과 추상화, 내부 causal mediation, 물리 상태 식별 가능성을 입증한 실험으로 표현하지 않는다.

### 비교군

- uniform_stratified: 같은 stratum별 200 roots를 seed별 무작위 추출한 일반 보정기.
- random_global: 전체 pool에서 1,000 roots를 무작위 추출한 보정기.
- error_prioritized: 학습 root에서 확인 가능한 native error가 높은 roots를 선택. 평가 label은 사용하지 않음.
- observable_priority: 과거 측정값의 범위가 큰 roots를 선택한 관측 기반 비교군.
- full_history_matched: uniform_stratified와 정확히 같은 roots, 17개 원시 관측 feature로 직접 current를 예측.
- full_history_all: 전체 학습 pool로 학습한 강한 직접 예측 비교군. 더 큰 데이터 예산임을 별도 표시.

모든 새 학습기의 출력은 알려진 query command만으로 0~query A에 제한했다. 원본 native 출력은 보존했다. 따라서 native와 비교한 절대 개선에는 이 출력 범위 처리 효과도 포함될 수 있다. 주 비교는 동일한 범위 처리를 적용한 internal_diagnostic과 uniform_stratified다.

## 결과

factual은 32 A query에서 두 world의 평균 절대오차다. response는 world 간 변화량을 32 A와 8 A 사이에서 다시 차분한 효과의 절대오차다. 아래 A/B 값은 두 stratum을 동등하게 평균했고, 각 root에서는 세 fixed model seeds를 먼저 평균했다. 단위는 A다.

| 모델 | A/B factual MAE | A/B response MAE | ordinary factual MAE |
| --- | ---: | ---: | ---: |
| native | 3.259804 | 3.888703 | 2.006788 |
| internal_diagnostic | 2.455112 | 2.902443 | 1.593874 |
| uniform_stratified | 1.594995 | 1.973283 | 1.072003 |
| random_global | 1.601774 | 1.933285 | 1.094889 |
| error_prioritized | 2.954626 | 2.999097 | 1.666062 |
| observable_priority | 2.748122 | 3.118492 | 1.952023 |
| full_history_matched | 1.615685 | 2.060638 | 1.276228 |
| full_history_all | 1.543859 | 1.967035 | 1.105091 |

주 비교에서 후보의 response MAE는 uniform_stratified보다 0.929161 A 높았다. 후보의 오차 증가에 대한 paired physical-root bootstrap 95% 구간은 0.790042~1.069858 A다. 원본 코드의 primary materiality gate는 FAIL이다. 이 구간은 선택된 세 모델 seed에 조건부인 탐색적 구간이며, 여러 model seeds를 독립 데이터로 세지 않았다.

ordinary factual 성능은 native보다 개선되었다. 사전에 명시한 +0.1 A 악화 한계에 대한 보조 구간도 통과했지만, 이 보조 결과가 주 비교 실패를 뒤집지는 않는다. 정확한 값은 run_v02/results.json의 ordinary_secondary_guard에 있다.

학습 pool에서 진단값과 native error의 Spearman 상관은 seed별 -0.598, -0.265, -0.457이었다. 이 학습 데이터에서는 삭제에 민감한 사례가 더 큰 예측 오차를 보인다는 가정이 맞지 않았다. 높은 내부 민감도만으로 실패 위험을 정의하는 방식을 계속 사용하지 않는 것이 현재 증거와 맞는다. 이 상관은 학습 데이터에서의 설명용 관찰이며 별도 외부 검증 성과가 아니다.

## 완성된 추가 기능

- native_numpy.py: 지원된 FloatStorage와 state_dict만 읽는 제한된 tensor reader 및 정확한 GELU를 사용하는 NumPy Transformer forward.
- method_experiment.py: 최초 실험에서 동결한 학습, 표본 선택, 비교 실험, 물리 root 단위 평가 코드. 변경하지 않음.
- run_experiment.py: 제공된 작은 source snapshot으로 독립 실행하는 portable entrypoint.
- export_fitted_models.py: 이미 동결한 training roots로 21개 모델을 재생성하고 저장한 prediction과 일치하는지 검사. 독립 실험 횟수로 세지 않음.
- fitted_models/: 실제 학습한 21개 보정/비교 모델. 모든 재생 prediction 차이 0으로 확인.
- source_snapshot/: 원본 구조를 보존한 simulator source, native checkpoints, 9개 native parity reference, 원본 세 dataset의 필요한 subset. 파일별 SHA256 보존.
- run_v02/: 원래 root arrays, model predictions, protocol/code freeze, 표본 선택 hash, 노출 audit, 결과.

## 재현

필요한 Python dependencies: numpy, scipy, scikit-learn, joblib, threadpoolctl. 정확한 이번 환경 버전은 environment.json에 기록했다.

프로젝트 디렉터리를 현재 경로로 두고 실행한다.

```bash
python3 -m unittest discover -s . -p 'test_method.py' -v
python3 run_experiment.py --out reproduced_run
python3 export_fitted_models.py --source source_snapshot/Physical_Causal_R6_Experiments_and_Results --run run_v02 --out reproduced_fitted_models
```

재현 실행은 같은 protocol namespace로 동일 root를 재생성한다. 새로운 독립 검증 횟수로 더하지 않는다. --registry를 생략하면 전체 historical registry 대조는 NOT VERIFIED로 기록된다. 원래 실행의 registry 대조 결과는 run_v02/exposure_audit.json에 그대로 보존했다. 외부 R6 registry를 가지고 있다면 run_experiment.py의 --registry로 전달할 수 있다. 기존 출력 디렉터리에 results.json이 있으면 덮어쓰기를 거부한다.

## QA와 수정 기록

18개 의미 있는 소프트웨어 검사가 통과했다. 9개 archived native 출력 재생은 5e-5 A 허용 오차 안에 있었고 최대 차이는 약 2.1e-5 A였다. 원본 source/checkpoint hash를 확인했다. 이는 checkpoint 재생 검증이며 새 방법의 성능 인증은 아니다.

최초 결과 보고의 candidate_adoption 값 'NOT AUTHORIZED'는 과학적 채택 판단을 명확히 나타내지 않았다. 최종 보고에서는 'REJECTED: inferior to the equal-budget uniform repair comparator; retain generic baseline'으로 바꾸고 보조 ordinary guard를 명시했다. 숫자, 모델, primary 비교 결과는 변경하지 않았다.

최초 보고는 run_v02/results_initial.json, 최종 보고는 run_v02/results.json에 함께 보존했다. finalize_report.py가 보고상 수정만 수행한 기록이다. 최초 학습 코드와 그 SHA256은 그대로다.

## 다음 실험의 구체적 방향

현재 우수한 uniform_stratified 보정을 유지한다. 다음 가설은 중요도 자체가 아니라 교차 검증으로 예측한 실제 실패 위험을 사용하고, uniform coverage를 보존하는 혼합 표본 선택이다. 예를 들어 uniform 75%와 진단 기반 25%를 고정한 설계를 새로운 root namespace에서 검사할 수 있다. 이는 아직 실행하지 않은 다음 실험 제안이며, 이번 평가 roots로 조합 비율을 선택하지 않았다.

실험이 보강한 것은 실제 internal instrumentation, 진단 기반 학습 선택 구현, 공정한 비교 및 실패 가설을 기각하는 연구 실행 능력이다. 검증된 native causal mechanism과 현장 배포 성과의 gap은 남아 있다.
