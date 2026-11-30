# World Mechanics v0.12: 재현 및 검증 안내

## 1. 전달 파일과 폴더

세 개의 신규 ZIP을 같은 작업 root에 풀면 project_methods_v12/ 아래에서 합쳐진다. 기존 v11과 frozen dependency는 같은 작업 root의 상대 경로를 유지한다.

| 신규 archive | 포함 범위 |
|---|---|
| WorldMechanics_v12_PhysicalCausal.zip | physical_causal의 코드·protocol·모델·원시 결과·검수·최초본 |
| WorldMechanics_v12_PrePlan.zip | preplan의 코드·학습 bundle·원시 결과·검수·최초본 |
| WorldMechanics_v12_MAPSCALE_TwinResolve_and_QA.zip | mapscale, twinresolve, 공통 계약·보고서·검수·dependency 목록 |

v12 archive에는 기존 약 2.09 GB baseline을 중복 복제하지 않았다. 다음 기존 자료가 필요하다. v11 Code_Models_Results archive 안에는 frozen/이 포함되지 않으므로 이 파일 하나만으로 dependency 복원이 끝나지 않는다.

| 기존 dependency | Bytes | 추출 위치 |
|---|---:|---|
| WorldMechanics_v08_Experiments_2026-11-24.zip | 179183580 | frozen/ |
| WorldMechanics_v08_Frozen_References_2026-11-24.zip | 409114984 | frozen/ |
| WorldMechanics_v09_Experiments_2026-11-24.zip | 160648046 | frozen/ |
| WorldMechanics_v10_Experiments_2026-11-24.zip | 344455763 | frozen/ |
| WorldMechanics_v11_Code_Models_Results_2026-11-26.zip | 130890701 | 작업 root/ |
| WorldMechanics_v11_MAPSCALE_Confirmation_Data_2026-11-26.zip | 319078301 | 작업 root/ |
| WorldMechanics_v11_MAPSCALE_Training_Data_2026-11-26.zip | 427720256 | 작업 root/ |

v08/v09/v10 archive 네 개를 frozen/ 아래에 풀면 frozen/project_methods_v08, frozen/project_methods_v09, frozen/project_methods_v10 구조가 된다. v11 archive 세 개는 작업 root에 풀어 project_methods_v11/ 아래에서 합친다. 중복 이름이 있을 때 임의 덮어쓰기하지 말고 기록된 hash를 먼저 확인한다.

의존 archive의 기존 SHA256·수령 기록은 project_methods_v11/DEPENDENCY_RECEIPTS.json과 v11 Delivery_Integrity 자료에 있다. 새 baseline 검증기는 verification/FROZEN_BASELINE_BEFORE.json을 사용한다. 이 manifest는 실제 이번 실행에 사용한 4,974개 local files의 hash다.

## 2. 환경

Python 3.12, NumPy 2.3.5, SciPy 1.17.0, scikit-learn 1.8.0, pandas 2.2.3, joblib 1.5.3, threadpoolctl 3.6.0을 사용했다. 실제 버전과 thread 설정은 verification/ENVIRONMENT.json과 모듈별 동결 protocol/runtime 기록에 보존했다. PrePlan의 실행 설정은 preplan/results/protocol_before_any_draw.json에 있고 TwinResolve에는 별도 ENVIRONMENT.json이 있다. CPU 실행이며 GPU 학습은 하지 않았다.

TwinResolve의 binary는 project_methods_v12/twinresolve/runtime/dispatch.so에 있다. C++ source는 기존 dependency frozen/project_methods_v10/twinresolve/recovered_source/original_dispatch.cpp에 있다. 다른 환경에서 재현할 때는 별도 복사본에서 먼저 빌드하고 --mode freeze로 해당 binary의 hash를 기록한다. 전달된 원본 binary와 protocol은 덮어쓰지 않는다. Python model pickle은 위 버전 환경을 기준으로 보존했다.

    g++ -std=c++17 -O3 -fPIC -shared frozen/project_methods_v10/twinresolve/recovered_source/original_dispatch.cpp -o project_methods_v12/twinresolve/runtime/dispatch.so

## 3. 이미 생성된 결과의 검증

다음 명령은 작업 root에서 실행한다. 실험 runner를 다시 돌리지 않는다. 먼저 전달 파일의 hash만 확인하려면 다음 read-only 검증기를 사용한다. --baseline을 추가하면 기존 4,974개 의존 파일도 검사한다.

    python project_methods_v12/verification/verify_artifacts.py
    python project_methods_v12/verification/verify_artifacts.py --baseline

MAPSCALE의 수정 verifier는 원래 workspace prefix만 정규화하고 상대 경로와 SHA256을 그대로 검사한다. 최초 verifier와 PORTABILITY_QA.json도 보존했다. 실제 별도 임시 경로의 dependency bytes 23개와 hash·상대 경로·prefix 오류 대조군을 확인했으며 전체 환경의 별도 재학습을 수행한 것은 아니다.

모듈의 저장 결과 검증 명령은 다음과 같다.

    PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v12/physical_causal/verify_and_report.py
    PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v12/mapscale/verify_and_report.py
    PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v12/preplan/verify.py
    PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v12/preplan/audit_final.py
    PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v12/twinresolve/audit.py

검증기는 저장된 모델과 배열을 재계산하며 일부 QA·report 파일을 다시 쓴다. 전달 원본을 보존하려면 복사본에서 실행한다. 검증 결과를 새 독립 실험이나 새 모델 fit으로 계산하지 않는다.

## 4. 원래 실험의 재현

기존 completed output을 삭제하거나 덮어쓰지 않는다. 별도 빈 작업 폴더를 만들고 dependency tree와 해당 .py source 및 입력 protocol.json만 복사한다. 기존 실행이 생성한 freeze, protocol_frozen, events, results는 새 active output 폴더로 가져오지 않는다. 원래 고정 protocol은 별도의 reference 위치에 보존한다. 각 module README와 고정 protocol의 원래 실행 순서를 따른다.

| 모듈 | 원래 실행 순서 |
|---|---|
| Physical-Causal | run.py, verify_and_report.py |
| MAPSCALE | run.py preflight, run.py freeze, run.py run, verify_and_report.py |
| PrePlan | run.py, verify.py, audit_final.py, report.py |
| TwinResolve | run.py --mode freeze, run.py --mode run, audit.py, report.py |

같은 seed와 namespace의 재생성은 재현이다. 새로운 독립 실험을 원하면 별도 protocol·namespace·root 역할·candidate를 먼저 고정해야 한다. 이미 관측한 confirmation에서 새 후보를 고르고 같은 자료로 검증했다고 주장하지 않는다.

## 5. 데이터 저장 범위

Physical-Causal과 PrePlan은 실행에 사용한 새 raw·prepared data와 예측·선택 배열을 포함한다. MAPSCALE은 root별 feature, target, packed labels, repair/raw/oracle masks를 저장했다. 전체 pixel inputs는 seed·source·transformation으로 재생성할 수 있으며 full-bank를 중복 저장하지 않았다. Timing은 8 roots의 실제 lazy pipeline과 1,008개 mask equality를 기록했다.

TwinResolve는 fresh banks, paired plans, fitted heads, score arrays, actual planner timing records를 포함한다. Checkpoint·조건·future 반복은 root 안의 종속 측정이다. Query acquisition price와 actual compute rows를 구분한다.

## 6. 판정과 제한

네 모듈의 구현 QA는 PASS다. 새 candidate의 모든 채택 gate 통과는 확인되지 않았다. Physical native/external과 MAP은 diagnostic 또는 정식 confirmation 결과를 포함하며, PrePlan과 TwinResolve는 development gate 실패로 conditional confirmation을 실행하지 않았다. NOT RUN을 PASS로 해석하지 않는다.

관련 literature와 상세 근거는 통합 보고서와 각 모듈 RESULTS_KO.md에 있다. 새 방법의 참신성, 실제 운영 성능과 source 밖 일반화는 NOT VERIFIED다.
