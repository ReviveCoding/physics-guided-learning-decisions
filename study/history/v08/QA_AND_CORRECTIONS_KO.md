# v0.8 독립 QA 및 변경 이력

작성일: 2026-11-24

## 1. 검수 원칙

실험 실행의 정확성과 연구 성능의 성공을 구별했다. 저장된 결과가 계산과 일치해도 가설이나 채택 기준에 실패할 수 있다. 확인하지 않은 실제 환경 성과와 참신성을 PASS로 처리하지 않았다. 기존 코드·결과는 유지하고 필요한 수정만 했다.

| 검수 대상 | 결과 | 근거 |
|---|---|---|
| v0.7 frozen baseline 보존 | PASS | 853개 SHA-256 일치, 누락·변경·추가 0 |
| Physical 원자료, 제약, 모델, 통계 계약 | PASS | 28개 targeted checks와 독립 CP/patch 재계산 |
| MAPSCALE 원자료, action oracle, 예산, prediction | PASS | Region 200개, condition 720개, selector 출력 480개 재현 |
| PrePlan 원자료, 분리, poison, guard, perturbation | PASS | 16,384개 finite response와 모든 외부 예측·의사결정 재현 |
| TwinResolve 관측 경계와 경로 이득 | PASS | 7,680 score replays, 60 poison checks, 별도 192개 경로 대조 |
| 다중비교와 독립 표본 단위의 명시 | PASS | Project별 family, root 안 seed/condition 평균, historical 범위 구분 |
| 실패 시도 보존 | PARTIAL, 명시 | PrePlan 최초 코드·원자료·로그 보존, 최초 in-memory 모델은 미저장 |
| 실제 video/vehicle/customer deployment | NOT VERIFIED | 이번 범위에 없음 |
| 알고리즘 참신성/우선권 | NOT VERIFIED | 구현과 literature 연결만으로 증명하지 않음 |

위 PARTIAL은 원래 없던 모델 파일을 보존했다고 잘못 주장하지 않기 위한 표시다. 재현 run의 모델과 모든 최종 결과는 저장되어 있다.

## 2. 연구 성능 판정은 별도

| 가설/분기 | 판정 |
|---|---|
| Physical external mean gate | PASS |
| Physical external tail noninferiority | FAIL, combined NO-GO |
| Native selected weighted-scaled calibration/test | PASS, 제한된 합성 연구 기준 |
| 새 feasible training의 strength-only 대비 추가 이익 | 입증 실패 |
| MAPSCALE region 사전 headroom gate | FAIL, 학습 이후 단계 미실행 |
| MAPSCALE learned selector dev improvement | FAIL, 미채택 |
| PrePlan target rank stability | PASS |
| PrePlan main importance signal 및 action-conditional 반복 학습 | FAIL |
| PrePlan absolute-risk guard | 11개 정책 PASS, 같은 합성 population 조건부 |
| PrePlan 세 가중 방식 advancement | 모두 FAIL |
| TwinResolve family-16 utility improvement | 미입증, historical exploratory |

성능 실패를 구현 오류로 지우거나, 구현 QA PASS를 성능 성공으로 바꾸지 않았다.

## 3. 실제 수정 이력

### C01. PrePlan 상수 순위 상관의 NaN

최초 시도는 crossfit 8, final head 9, poisoning 8, stability 8의 총 33 fits를 수행한 뒤 strict JSON 저장에서 중단됐다. 상수 배열의 floating-point 표준편차가 정확히 0으로 판정되지 않아 Spearman NaN이 반환된 것이 원인이다.

수정은 상수 판정을 range==0으로 하고 non-finite correlation을 null로 기록하는 부분에 한정했다. 모델, 목적함수, threshold, seed, 표본 예산, 가설 수, 유효한 correlation은 바꾸지 않았다. 최초 `run.py`와 protocol은 최종 것과 byte-identical이다.

수정 전에 4,352개 training-only roots와 diagnostic 결과에 접근했다. External calibration, guard, test는 아직 생성하지 않았다. 수정 source의 재동결이 모든 자료를 보기 전이었다고 주장하지 않는다. 동일 namespace 재현에서 공유된 원자료와 10개 NPZ의 모든 배열이 정확히 일치했다.

최초 모델은 오류가 checkpoint보다 먼저 발생해 파일로 저장되지 않았다. 당시 코드, protocol, 로그, raw inputs와 numeric arrays는 `preplan/attempts/attempt_01_nan_rank`에 보존했다. 성공 run 33 fits를 더해 실제 호출은 66회다. Root 생성 이벤트는 13,312회, unique roots는 8,960개, 독립 final training sample은 1개다.

Preflight의 정확한 1.0 equality가 0.9999999999999998 때문에 실패한 검사도 별도 기록했다. 이 검사는 tolerance 1e−14로 수정했으며 모델 코드 변경이 아니다.

근거: `preplan/CORRECTION_LEDGER.json`.

### C02. TwinResolve verification의 JSON 표현 차이

실험은 정상 종료했으나 첫 검수에서 live observation access의 tuple과 저장 JSON의 list를 직접 비교해 실패했다. Plan, action, 숫자는 같았다. 검수 코드에 JSON 정규화만 추가했다. 실행 코드, protocol, 모델, 결과 수치는 바꾸지 않았다.

처음의 `verify.py`, stdout/stderr는 `twinresolve/initial_verification_attempt`에 보존했다. 수정 후 7,680개 score replay의 최대 차이는 0, 60개 unbought-view poison 검사는 동일 plan을 반환했다. 16개 contrast와 54개 CV metric 행도 재계산했다.

근거: `twinresolve/CORRECTION_LEDGER.json`, `twinresolve/QA.json`.

### C03. 최종 원고의 해석 범위 보완

독립 검토에서 통계 계산을 바꿀 오류는 없었으나 다음 다섯 가지 표현을 명확히 했다.

1. PrePlan within-action permutation은 action별 multiset을 보존하지만 root별 총 weight와 action 간 joint pattern까지 보존하지 않는다. 순수 state 정보만 제거했다고 확대 해석하지 않는다.
2. TwinResolve on-policy/exhaustive scaler는 각각 적합된다. Raw-feature regularization geometry까지 같지 않으므로 전체 보정 절차의 비교로 읽는다.
3. PrePlan truth-known oracle의 +0.5449m gap 비교군은 기존 covariance_remainder다. 이 comparator를 명시했다.
4. TwinResolve price 5 목적값의 kWh-equivalent/session 단위와 electricity-cost 환산 계수를 명시했다.
5. Physical 표의 IIT가 실제 고정 iit_identity adapter이며 별도의 과거 pure-IIT arm과 다름을 정의했다.

해당 다섯 부분만 통합 보고서에 보완했다. TwinResolve의 개별 결과 보고서에도 두 번째 범위를 한 문단 추가했다. 실험이나 숫자는 수정하지 않았다. 통합 최초 초안은 `REPORT_FIRST_DRAFT_KO.md`, 검토 당시 해시와 일치하는 중간 원고는 `REPORT_REVIEWED_DRAFT_KO.md`, Twin 최초 결과 문서는 `twinresolve/RESULTS_INITIAL_KO.md`에 보존했다. 변경 전후를 비교할 수 있다.

## 4. 사전 설계 단계 변경

Physical external tail 표본 수를 fresh draw 이전에 1,024/group에서 1,280/group으로 정했다. 1,024에서는 paired discordance가 전혀 없어도 Bonferroni CP upper가 사전 허용 +0.5pp를 약간 넘는 설계였기 때문이다. 최종 protocol은 1,280/group, 총 6,400을 첫 데이터 생성 전에 고정했다. 결과를 보고 표본을 추가하지 않았다.

근거: `physical_causal/CORRECTION_LEDGER.json`, `physical_causal/results/protocol_frozen.json`.

## 5. v0.7 원문은 보존하고 metadata만 정정

### HGB fit 수

v0.7 `physical_causal/COMPUTE_ACCOUNTING.json`의 `hgb_command_model_fits=8` 및 두 개별 문서의 command별 8 fits 설명은 잘못됐다. 실제로는 command가 feature에 들어가는 shared-command HGB 두 개다. 저장 모델과 코드 호출로 확인했다. v0.8의 외부 HGB 새 fitting은 0이다.

원래 metadata와 문서를 수정하지 않았다. 이 정정은 원래 성능 수치를 바꾸는 것이 아니며, 실제 compute의 해석을 바로잡는다. 통합 v0.7 전체 문서에 같은 잘못된 표현이 있었다고 확대하지 않는다.

### ICLR 논문 제목

v0.7 Physical METHOD의 링크에 붙은 `The Illusion of Causal Structure in Neural Networks`는 해당 링크의 실제 논문 제목이 아니다. 실제 제목은 `Is This the Subspace You Are Looking for? An Interpretability Illusion for Subspace Activation Patching`이다. [ICLR 공식 원문](https://proceedings.iclr.cc/paper_files/paper/2024/hash/70b8505ac79e3e131756f793cd80eb8d-Abstract-Conference.html)으로 확인했다. 원래 파일은 보존하고 새 보고서는 정확한 제목을 사용했다.

## 6. metadata 해석상의 범위

- Physical external response bootstrap의 저장 `n_roots=6400`은 입력 배열 길이다. 실제 response resampling에 참여한 A/B roots는 합계 2,560개다. Factual/tail은 6,400개다. 통합 보고서는 올바른 분모를 쓴다.
- Physical `calibration_and_test_decisions.status`는 calibration 시점의 상태다. 최종 결과는 `final_decision`과 `fresh_test_pass`에서 확인한다.
- MAPSCALE protocol에는 보존된 v0.7 generator/configuration 항목과 v0.8 전용 항목이 함께 있다. 실제 새 실행은 380 fresh roots와 HGB40 한 번이다. 세 개의 strong model을 새로 학습한 것이 아니다.
- PrePlan `relative_risk_upper`는 risk ratio가 아니라 paired risk-difference upper다.
- Twin의 `ood`라는 저장 배열 이름은 과거 개발 노출을 없애지 않는다. Historical 결과이며 새로운 확인 cohort가 아니다.

## 7. 교차 검토

별도 검산에서 Physical CP tail을 원시 prediction에서 계산해 joint upper 0.009599054376311224를 재현했다. 12개의 실제 24×2 rank-2 alignment, 초기값 일치, 100 updates, feasible arm의 600개 update 모두 training identity≤0.08을 확인했다. Raw physical floor도 직접 재계산했다.

PrePlan의 별도 검수에서는 H/T1/T2/T3 분리, H outcome poisoning, weight 보존 범위, calibration/guard/risk-difference 구분, finite-coordinate 실험의 해석 범위를 코드로 검토했다.

TwinResolve의 별도 검수에서는 D32 × 2 prices × 3 seeds의 192개 stop/continue 경로를 실행했다. Calibration의 terminal prediction과 deployed prediction 차이는 0, signed G2와 실제 plan payoff 차이의 최대값은 3.38e−14다. Objective 20개와 contrast mean 16개도 독립 재계산했다.

Root는 MAPSCALE의 action-specific 연결 영역, exact finite-menu F1 oracle certificate, truth-free 관측 feature, selection freeze와 root별 통계를 검토했다. Learner의 pair-F1 surrogate와 whole-root oracle 목적이 다르다는 제한을 유지했다.

상세 증거는 `verification/`의 JSON과 각 프로젝트 QA에 있다. 실행 성공이나 이 독립 검토가 synthetic-to-real transfer, 고객 가치 또는 참신성을 보장하지 않는다.

## 8. 최종 보존·전달 범위

최종 원자료, 저장된 모델, 생성기와 실험 코드, protocol과 단계별 freeze, 실행 로그, 가능한 최초 실패 자료, 최초 원고와 수정 원고를 제공한다. Manifest는 package 안의 파일 해시를 기록하며 별도 delivery integrity 문서는 archive 해시를 기록한다.

PrePlan 최초 미저장 모델과 TwinResolve 원본 calibration 미복구는 명시적인 한계다. 그 외 접근 가능한 이전 기준선을 변경하지 않았다.
