# World Mechanics v0.13: 재현과 파일 안내

작성일: 2026-11-27

## 1. 전달물

`WorldMechanics_v13_Experiments_2026-11-27.zip`을 풀면 `project_methods_v13/`가 생긴다. 이 archive는 이번 신규 구현·모델·원시 데이터·protocol·최초본·실험 결과·QA를 담는다. 약2.23GB의 기존 모델 및 baseline 파일은 중복 포함하지 않았다. 아래 dependency archives가 같은 상대 경로에 있어야 전체 model replay와 새 실험 재현이 가능하다.

| 경로 | 내용 |
|---|---|
| docs/WorldMechanics_v13_Implementation_and_Results_KO.md | 전체 결과와 프로젝트별 판단 |
| docs/WorldMechanics_v13_QA_and_Corrections_KO.md | 최초 내용·정정·독립 QA·해석 범위 |
| docs/initial_versions/ | 최초 통합 보고서 |
| physical_causal/ | 초기·수렴 보완·nested 초기화, 모델·root별 데이터·검수 |
| mapscale/ | 최초2×2, context follow-up, union64, model/mask 결과와 default-preserving API |
| preplan/ | 최종 ensemble head,3replica, raw calibration/evaluation, 비교군과 QA |
| twinresolve/ | weighted loss/세 행동/배분 실험, 모델·future arrays·최종 inference API |
| verification/ | 전체 baseline hash, recovery receipts, 환경, global manifest, 별도 교차 검토 |

새 학습 정책의 전체 gate는 모두 미통과다. Archive가 존재한다는 사실과 연구 채택을 구분한다. 기존 모델과 이전 긍정적 결과는 보존했다. 최초본과 후속 결과 모두 들어 있다.

## 2. 기존 dependencies 복원

다음 archive는 이번 복원에서 실제로 사용한 기존 파일이다. 동일 이름의 다른 버전으로 대체하지 않는다. Hash와 byte 수는 verification/RECOVERY_RECEIPTS.json에 있다.

### frozen/ 아래에 추출

- WorldMechanics_v08_Experiments_2026-11-24.zip
- WorldMechanics_v08_Frozen_References_2026-11-24.zip
- WorldMechanics_v09_Experiments_2026-11-24.zip
- WorldMechanics_v10_Experiments_2026-11-24.zip

이 위치 아래에 frozen/project_methods_v08, frozen/project_methods_v09, frozen/project_methods_v10이 있어야 한다. v08 Frozen References 안의 중첩 baseline_reference 경로도 유지한다.

### 작업 root 아래에 추출

- WorldMechanics_v11_Code_Models_Results_2026-11-26.zip
- WorldMechanics_v11_MAPSCALE_Training_Data_2026-11-26.zip
- WorldMechanics_v11_MAPSCALE_Confirmation_Data_2026-11-26.zip
- WorldMechanics_v12_PhysicalCausal.zip
- WorldMechanics_v12_PrePlan.zip
- WorldMechanics_v12_MAPSCALE_TwinResolve_and_QA.zip

추출 뒤 같은 작업 root에 frozen/, project_methods_v11/, project_methods_v12/, project_methods_v13/가 나란히 있어야 한다. 중복 파일을 만났을 때는 byte/hash가 같은 경우만 합친다. 다른 파일을 무조건 덮어쓰지 않는다.

## 3. 실행 환경

실제 환경은 Python3.12.14, NumPy2.3.5, SciPy1.17.0, scikit-learn1.8.0, pandas2.2.3, joblib1.5.3였다. CPU에서 실행했고 torch/GPU는 사용하지 않았다. 상세 기록은 verification/ENVIRONMENT.json에 있다.

BLAS/OpenMP를1thread로 제한했다. Twin source 생성과 plan 생성은3workers를 사용했다. 다른 플랫폼의 native simulator는 기존 original_dispatch.cpp로 별도 build할 수 있지만, 전달 binary와 protocol을 덮어쓰지 말고 별도 복사본의 hash를 기록해야 한다.

## 4. 먼저 저장 파일을 확인

다음 명령은 새 실험이나 재학습을 하지 않는다.

```bash
PYTHONDONTWRITEBYTECODE=1 python3 project_methods_v13/verification/verify_artifacts.py
PYTHONDONTWRITEBYTECODE=1 python3 project_methods_v13/verification/verify_artifacts.py --baseline
```

첫 명령은 v13 manifest에 기록된 모든 파일의 byte/hash를 확인한다. 두 번째는 복원한 기존5,458개 baseline 파일도 확인한다. Archive SHA256과 CRC 검사 결과는 별도 전달 integrity JSON에 있다.

## 5. 프로젝트별 결과 재계산

실험 runner 전체를 실행하기 전에 저장 결과 verifier를 사용한다. 일부 verifier는 QA JSON/report를 다시 쓰므로, 불변 전달 원본을 유지하려면 전체 작업 root의 복사본에서 실행한다.

```bash
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 project_methods_v13/physical_causal/verify.py
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 project_methods_v13/physical_causal/verify_refinement.py
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 project_methods_v13/physical_causal/verify_nested.py
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 project_methods_v13/mapscale/verify_and_report.py
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 project_methods_v13/mapscale/verify_followup.py context_followup
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 project_methods_v13/mapscale/verify_followup.py union_menu
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 project_methods_v13/preplan/verify.py
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 project_methods_v13/twinresolve/audit.py
```

각 verifier의 명령과 역할은 해당 모듈 README에도 있다. Main runner는 완료된 결과의 조용한 덮어쓰기를 차단한다. 새 seed/추가 실험이 필요하면 새 protocol namespace와 별도 output directory를 먼저 정의한다. 기존 confirmation을 새 training 데이터처럼 사용하고 동일한 test 성능이라고 보고하지 않는다.

## 6. 사용 가능한 API

MAPSCALE의 policy.py는 전체 gate 실패 상태에서 original repair를 기본값으로 반환한다. 연구용 union 후보와 기존 v11 경로는 명시적으로 선택할 수 있다. 각 경로의 출력이 저장된 mask와 같은 것을 검증했다.

TwinResolve의 inference.py가 최종 추론 entry다. 예전 run.py는 과학적 실행 snapshot으로 유지한다. 수정 API는 하나의 checkpoint head와 선택한 행동만 실행하고, 실제 outer head와 stage1 g/q 실행량을 따로 기록한다. 정확한 사용법은 twinresolve/README_KO.md에 있다. 새 학습 policy가 calibration을 통과한 것으로 간주하면 안 된다.

Physical과 PrePlan의 새 모델은 연구 후보로 보존했다. 원래 모델이나 이력서에 덮어쓰지 않았다.

## 7. 수치와 해석의 기준

성능 숫자는 해당 프로젝트의 results JSON과 root-level 배열이 기준이다. 통합 문서는 그 값을 요약한다. 보고서에 없는 전체 점수, ATS score, 채용 성공 확률, production 이득을 임의로 생성하지 않았다.

최초값과 정정은 QA 문서 및 프로젝트 ledger에 있다. Whole-series statistical guarantee, real-data transfer와 novelty는 미검증이다. 새 코드의 실행과 일부 지표 개선이 모든 연구 목표의 해결을 뜻하지 않는다.
