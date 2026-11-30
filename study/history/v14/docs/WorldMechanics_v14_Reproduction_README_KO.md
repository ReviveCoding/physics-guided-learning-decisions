# 네 연구 확장 v0.14: 재현과 파일 안내

작성일: 2026-11-27

## 1. 전달물 구성

두 실험 archive를 같은 작업 폴더에 풀면 하나의 `project_methods_v14/`가 완성된다. 두 archive는 서로 다른 파일을 담으며, 기존 v08–v13의 약 2.65 GB dependencies는 중복 포함하지 않는다.

| Archive | 포함 내용 |
|---|---|
| WorldMechanics_v14_Core_Experiments_2026-11-27.zip | Physical-Causal-Intervention, MAPSCALE-RepairSelect, TwinResolve-ValueRoute의 코드·모델·원시 배열·protocol·실험·QA, 통합 문서와 전체 manifest |
| WorldMechanics_v14_PrePlan_Experiments_2026-11-27.zip | PrePlan-Boundary의 코드·모델·원시 배열·protocol·실험·QA와 최초본 |

전체 원시 데이터, 실패한 비교군, 처음 작성한 소스, 사전 동결 protocol, 선택 기록을 보존했다. 채택 실패 뒤 확인 데이터를 분석한 모듈은 사전에 정한 진단 목적을 명시했다. 정책의 채택 여부는 파일 존재와 별개이며, 각 보고서의 기존 기준에 대한 판정을 따른다.

## 2. 프로젝트 이름과 경로

| 고정 이름 | 경로 | v0.14 변경 |
|---|---|---|
| Physical-Causal-Intervention | physical_causal/ | Representation의 root별 null 보호, Output의 local action-cost 선택 |
| MAPSCALE-RepairSelect | mapscale/ | 중복 raw 후보 제거, raw-relative advantage와 fallback 기준 비교 |
| PrePlan-Boundary | preplan/ | 동일한 학습 절차의 비교군, 희소 opportunity 정규화 |
| TwinResolve-ValueRoute | twinresolve/ | 조회 전 자원 배분 특징, root 단위 bagging과 OOF guard 선택 |

기존 native/external 디렉터리명은 연구 계보와 파일 호환성을 위해 보존했다. 보고서의 Representation은 native, Output은 external에 대응한다. 버전은 프로젝트 이름과 분리한다.

## 3. 기존 dependencies 복원

아래 파일은 이전 작업에서 실제 사용한 동일 버전이다. 같은 이름의 다른 archive나 모델로 바꾸면 결과 재생이 보장되지 않는다. v14의 실제 의존 파일 해시는 각 protocol과 `verification/BASELINE_BEFORE.json`에 있다.

### frozen/ 아래에 추출

- WorldMechanics_v08_Experiments_2026-11-24.zip
- WorldMechanics_v08_Frozen_References_2026-11-24.zip
- WorldMechanics_v09_Experiments_2026-11-24.zip
- WorldMechanics_v10_Experiments_2026-11-24.zip

`frozen/project_methods_v08`, `frozen/project_methods_v09`, `frozen/project_methods_v10`이 생겨야 한다. 중첩된 `baseline_reference/` 경로도 그대로 둔다.

### 작업 폴더 아래에 추출

- WorldMechanics_v11_Code_Models_Results_2026-11-26.zip
- WorldMechanics_v11_MAPSCALE_Training_Data_2026-11-26.zip
- WorldMechanics_v11_MAPSCALE_Confirmation_Data_2026-11-26.zip
- WorldMechanics_v12_PhysicalCausal.zip
- WorldMechanics_v12_PrePlan.zip
- WorldMechanics_v12_MAPSCALE_TwinResolve_and_QA.zip
- WorldMechanics_v13_Experiments_2026-11-27.zip

최종적으로 `frozen/`, `project_methods_v11/`, `project_methods_v12/`, `project_methods_v13/`, `project_methods_v14/`가 같은 상위 폴더에 있어야 한다. v13 archive의 SHA256은 `c40d2e93cf9ce4046a2c82ed5c25c4285518321f11c09b9f922fb9828cce7d9e`, byte 수는 323,120,359다. 서로 다른 내용의 파일을 무조건 덮어쓰지 않는다.

## 4. 실행 환경

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, scikit-learn 1.8.0, joblib 1.5.3, threadpoolctl 3.6.0, pandas 2.2.3에서 실행했다. CPU 및 BLAS 1 thread를 사용했다. Torch와 GPU는 사용하지 않았다. Twin source/plan 생성은 두 worker를 사용했다. 각 모듈의 세부 설정은 protocol에 있다.

Twin native simulator의 `runtime/dispatch.so`는 기존 v12 binary와 동일한 복사본이다. 다른 플랫폼에서 C++ 원본을 빌드해야 한다면 전달 binary와 protocol을 덮어쓰지 말고 별도 복사본에서 실행하고 새 환경·hash를 기록한다.

## 5. 읽기 전용 무결성 확인

두 v14 archive를 모두 푼 뒤 다음 명령으로 저장된 파일을 검사한다.

```bash
PYTHONDONTWRITEBYTECODE=1 python3 project_methods_v14/verification/verify_artifacts.py
PYTHONDONTWRITEBYTECODE=1 python3 project_methods_v14/verification/verify_artifacts.py --baseline
```

첫 명령은 v14 전체 manifest의 byte 수와 SHA256 및 추가 파일 유무를 확인한다. 두 번째는 복원한 기존 6,651개 파일도 확인한다. v14 archive 자체의 SHA256, 크기, member 수와 CRC 검사는 별도 전달 `WorldMechanics_v14_Delivery_Integrity.json`에 있다. 이 명령들은 파일을 수정하거나 모델을 학습하지 않는다.

## 6. 저장 결과의 산술과 모델 재생

아래 verifier는 새 source draw나 모델 학습을 수행하지 않는다. 일부는 QA 파일을 다시 기록하므로 불변 전달본을 유지하려면 전체 폴더 복사본에서 실행한다.

```bash
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 project_methods_v14/physical_causal/verify.py
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 project_methods_v14/mapscale/verify.py
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 project_methods_v14/preplan/verify.py
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 project_methods_v14/twinresolve/audit.py
PYTHONDONTWRITEBYTECODE=1 python3 project_methods_v14/verification/root_independent_review.py
```

완료된 runner를 선택적으로 다시 실행해 유리한 결과만 남기지 않는다. 새 방법을 실험하려면 새 버전·namespace·역할별 source count·선택 기준을 먼저 고정한다. 이미 본 calibration/confirmation을 새 독립 검증으로 다시 부르지 않는다.

## 7. 결과를 해석할 때의 단위

Physical Representation은 root 내부 command/cell/world의 반복을 독립 표본에 더하지 않는다. Output confirmation의 response 유효 표본은 A/B 2,560 roots이고 tail/MSE는 전체 6,400 roots다.

MAPSCALE의 한 source root에서 얻는 조건·후보 행은 서로 종속이다. 63은 중복 all-raw action code 하나를 제거한 메뉴 크기이며 모든 혼합 후보나 실제 서로 다른 mask 수를 뜻하지 않는다.

PrePlan의 action/component/고정 ensemble 수와 Twin의 context/future/고정 checkpoint 수를 독립 N으로 세지 않는다. Twin OOF 점수와 각 bootstrap 학습 root index는 보존했지만 개별 OOF 학습 가중치는 저장하지 않았다. 해당 fold 학습을 정확히 재현하려면 소스와 저장 training data로 재학습해야 한다. 전달 QA는 이를 실행하지 않았다.

새 결과는 synthetic source와 고정된 원래 모델에 대한 조건부 실험이다. 새 실제 데이터 성과, 상용 배포, 전체 반복 연구의 통계 보장 또는 학술적 신규성으로 확장해서 주장하지 않는다. 원래 이력서와 실제 데이터 성과는 수정하지 않았다.
