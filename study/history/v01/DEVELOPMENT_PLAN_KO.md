# 프로젝트별 발전 계획과 실행 기준

이 문서는 구현 가능한 연구 개발 순서를 고정한다. 실험에서 원하는 결과가 반드시 나올 것이라고 가정하지 않는다. 새 실험의 수치, 모델 성능, 인과성 판정은 실행 후 증거로 채운다.

## 1. 최우선: Physical-Causal Interpretability

### 실제로 풀 문제

기존 결과에서 물리 변수를 읽어내는 probe 성능과 해당 변수가 예측을 실제로 매개한다는 주장은 분리된다. 원래 네트워크보다 targeted adapter가 좋아졌어도 generic adapter나 full-history boosting보다 좋지 않았다. 따라서 다음 연구의 핵심은 복잡한 probe를 추가하는 것 자체가 아니라, 진단이 기존 대조군으로 설명되지 않는 학습 가치를 제공하는지 검증하는 것이다. 근거: 원본 audited report 12~16쪽, R6 코드와 저장 예측.

### PC-A: 인과 검증 절차의 타당성

원래 rank-1/rank-2 절차를 기준선으로 보존한다. 명시적 physical bottleneck을 사용하는 positive control과 random/wrong-factor/pooled 방향 및 untrained/shuffled controls로 검사 절차 자체를 먼저 검증한다. 방향, rank, donor matching 및 intervention 강도는 final root를 보기 전에 선택한다. 제거했던 tensor를 그대로 돌려놓는 것은 구현 sanity check이며 독립 donor rescue를 대신하지 않는다.

동일 모델의 active/inactive 조건, target/wrong control, erasure/rescue를 같은 root에서 평가한다. 차원·norm·개입 크기와 donor 접근 정보를 맞춘다. 편집된 상태의 거리 기반 support는 진단값으로 보고하며 실제 data manifold 위에 있다는 증명으로 쓰지 않는다. 원래 0.10 A erasure/rescue 기준은 같은 프로토콜의 재현에 유지한다. 새로운 평가 범위의 허용 오차는 development에서 정하고 final 전에 고정한다.

### PC-B: 식별 가능성과 정보 취득

허용된 이력에서 구별 가능한 조건, 관측이 같아 구별 불가능한 조건, 추가 센서 또는 pilot action으로 구별 가능한 조건을 나눈다. latent truth는 평가 전용 데이터로 관리한다. history-only, extra-observation, oracle 조건을 같은 정보량의 결과처럼 합치지 않는다. 불가능한 구분을 강제하는 대신 ambiguity 판단, abstention, error-coverage 및 관측당 가치로 평가한다.

### PC-C: 진단 기반 재학습

첫 학습 묶음은 원래 모델, parameter-matched generic adapter, random extra data, output-error-prioritized data, diagnosis-selected counterfactual data, 같은 diagnosis-selected data와 구조 제약을 함께 사용하는 arm으로 구성한다. 데이터 선택 효과와 구조 제약 효과를 분리한다. full-history boosting과 matched-support physics inverse를 강한 참고 비교군으로 유지한다.

Primary endpoint는 development에서 정한 OOD counterfactual-response error다. 같은 정보·추가 라벨·탐색 예산의 강한 대조군을 기준으로 짝비교한다. factual error 비열등성, null/inactive 오작동, seed별 결과와 diagnosis 비용을 함께 확인한다. native causal hypothesis의 성공을 PC-C 실행 조건으로 강제하지 않는다.

### 이번 구현 이후 필요한 연결

새 root 생성기와 실제 historical exposure registry의 범위를 확인한다. 기존 7,168 final roots는 이미 연구 가설에 영향을 주었으므로 재현·회귀 검사용으로 유지한다. SHA가 같지 않다는 것만으로 통계적 독립성이 증명되지는 않는다. 전체 과거 root 계보와 source coverage를 확정한 뒤 train/discovery/selection/calibration/final 분리를 잠근다. 기존 backbone에 repair arm을 연결하고 신뢰할 수 있는 학습 환경에서 실행한다.

## 2. TwinResolve

### 실제로 풀 문제

current forecast의 개선이 unmet energy 감소로 이어지는지, 이미 강한 physics planner보다 유용한지를 같은 조건에서 검증한다. 원본 보고서의 six-hour physics plan은 integrated controller보다 좋은 일부 결과를 보였으므로 이 비교군을 유지한다. 과거 서로 다른 cohort의 숫자를 직접 짝비교하지 않는다.

### 확장 구성

관측 정책과 controller를 고정하고 forecast/head만 바꾸는 비교를 먼저 한다. 기존 모델, generic improved head, diagnosis-guided head를 비교한다. 이후 같은 head를 사용한 selector 차이를 별도 비교한다. 이번의 budget allocator는 이미 획득한 관측에서 예측한 action별 손실을 받아 허용된 update block 안에서 repair를 선택한다. 측정하지 않은 sensor 값이나 future realized loss를 입력으로 쓰지 않는다.

### 완료 조건

새 paired station-scenario에서 서비스 목표 개선을 확인하고 cost, 제약 위반, harmed-session 비율, solver 실패와 latency를 함께 기록한다. 원래 v2 제안의 0.10 kWh/session 및 0.02 USD/session 기준은 출처를 보존했다. 실제 operational 허용치는 장비·실험 명세로 고정해야 하며, 현재의 통계 screen은 배포 승인이 아니다. no-repair, matched-joint, strongest development-selected simple selector 및 strong physics planner를 같은 정보 조건에 연결한다.

실측 current forecasting, 관측 로그 replay, 반사실 simulation, 실제 제어 실험을 각각 구분한다. 현장 성과를 주장하려면 실행 명령과 적용 시점, vehicle response 및 운영 결과가 연결된 별도의 관측이 필요하다.

## 3. MAPSCALE

### 실제로 풀 문제

기존 mask inflation과 residual correction을 유지하면서 과거 프레임의 정보를 사용할 때 FN 회복과 시간적 일관성이 개선되는지 검증한다. 빠르게 움직이는 장면의 동일 pixel 위치를 비교하면 자연스러운 움직임을 flicker로 잘못 셀 수 있으므로 정렬과 correspondence-valid mask가 필요하다.

### 확장 구성

첫 비교군은 기존 MAPSCALE, flow-warped smoothing, generic temporal adapter, failure-conditioned temporal adapter다. 같은 과거 프레임 수, trainable capacity, threshold selection, update 및 탐색 예산을 맞춘다. 원래 frozen prediction을 먼저 고정하고 target은 평가 단계에서만 읽는다. 기존 lost-TP와 new-TP accounting을 유지한다.

이번 구현은 이미 계산된 warp와 validity를 받아 시간축 불일치, FN 회복, 기존 TP 손실, 추가 FP를 별도로 계산한다. optical flow 추정기, GRU 학습, pretrained video encoder는 아직 연결하지 않았다. 움직임 대응이 불명확한 pixel을 zero로 채워 정상 pixel처럼 세지 않는다. 정렬 없이 안정적으로 보이는 빈 mask도 성능 개선으로 채택하지 않는다.

### 다음 데이터와 완료 조건

현재 16-image development set의 범위는 바꾸지 않는다. Waymo video annotation이 실제 존재하는 context/timestamp를 확인해 temporal manifest를 만든다. 같은 drive/context와 인접 프레임의 노출 이력을 감사하고 새로운 final split을 확보한다. official PVPS가 있다는 사실만으로 현재 데이터가 정답 instance tracking을 갖췄다고 가정하지 않는다.

같은 operating point에서 lane-marker FN 개선과 FP/IoU 비열등성, source-only alignment coverage, latency를 평가한다. temporal stability만 좋아지는 결과는 충분하지 않다. 별도 controlled-video 실험에서 position/velocity 및 occlusion 조건을 검사할 수 있으나 lane-marker correction으로 object permanence를 입증했다고 쓰지 않는다.

작은 temporal module을 우선한다. 독립 video baseline이 필요한 경우 공식 S3D pretrained checkpoint를 검토할 수 있지만, 이는 action-recognition 모델이며 physical foundation model 경험을 자동으로 입증하지 않는다. Kubric/MOVi의 metadata만으로 모든 물리 변수가 영상에서 식별 가능하다고 가정하지 않는다. paired counterfactual world에는 별도 통제된 재시뮬레이션이 필요하다.

## 4. PrePlan-RiskFM

### 원본 계보

복구된 v0.3는 독립적인 research foundation이고 v4는 synthetic/WOMD-style benchmark다. 두 아카이브를 원래 P77 neural/GPU 코드의 복구로 간주하지 않는다. 기존 22.17% minADE와 19.77% minFDE 결과를 이번 코드 테스트로 재현·강화했다고 주장하지 않는다.

### 실제로 풀 문제

평균 예측 오차가 줄어도 긴 horizon, 보행자·자전거 slice, coverage 또는 downstream decision은 악화될 수 있다. 기존 모델의 예측을 같은 horizon/mask/K 조건으로 export하고 어떤 실패가 발생하는지 먼저 진단한다. 이 진단으로 학습 데이터 또는 selective correction을 바꾼 효과를 같은 예산의 generic correction과 비교한다.

### 확장 구성과 완료 조건

로그에서의 open-loop forecasting, 다른 agent를 고정한 replay, 명시된 반응 정책이 있는 simulation을 분리한다. 이번 bicycle rollout은 검증용 물리식이며 Waymax 실행이나 학습된 dynamics가 아니다. 실제 Waymax 연결 시 action 단위와 normalization을 별도로 변환·검증해야 한다. simulator truth와 같은 물리식을 쓰는 기준은 sanity control 또는 oracle이며 무조건 이겨야 하는 학습 비교군은 아니다.

Forecast는 동일 K의 기존 minADE/minFDE와 custom point ADE/FDE를 구분하고, 1/3/5/8초 horizon, miss와 coverage, road-user slice를 보고한다. Rollout은 action-response error, 제약 위반, route progress와 risk-coverage를 함께 평가한다. 정지로 proxy collision만 줄어든 결과를 실용적 향상으로 채택하지 않는다. 내부 표현을 검사할 경우 input에 이미 주어진 state를 읽는 것과 action response를 매개하는 계산을 구분한다.

## 5. 공통 실행 순서

1. 원본 증거와 소스 해시를 고정한다. 이번 패키지에서 확인한 파일과 아직 확인하지 못한 데이터·checkpoint를 구분한다.
2. 각 프로젝트의 기존 예측/결과를 새 evaluator에 연결해 단위, 비교군, mask, root lineage 및 동일 입력 조건을 검증한다.
3. development에서 주요 실패와 practical margin을 정한다. Layer, rank, threshold, donor 또는 selector의 탐색 이력도 기록한다.
4. 강한 generic control과 diagnosis-guided arm을 같은 조건에서 학습한다. 발견된 causal direction이 없어도 실패 진단으로 repair를 실험할 수 있다.
5. final protocol, source hashes, sample size, seeds, primary metric, hierarchy와 비용 ledger를 고정하고 새 독립 평가를 한 번 수행한다.
6. 정해 둔 조건을 만족한 결과만 새로운 연구 성과로 기록한다. 통과하지 않으면 기존 모델을 유지하고 negative result 및 검증 도구의 기여를 기록한다.

## 6. 이번 작업으로 닫히지 않은 gap

평가 코드가 있다는 사실은 새로운 모델의 개선, native mechanism의 존재, 대규모 foundation-model 학습 또는 실차/현장 배포 증거가 아니다. 이번 패키지가 직접 추가한 것은 기존 소스에 연결할 수 있는 평가·검증 구현과 다음 실험의 계약이다. 연구 결과의 gap은 새로운 비교 실험이 완료되어야 평가할 수 있다.
