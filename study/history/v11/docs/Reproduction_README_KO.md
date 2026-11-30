# World Mechanics v0.11: 재현 및 파일 안내

작성일: 2026-11-26, America/New_York 기준.

## 1. 제공 파일

| 파일 | 내용 |
|---|---|
| WorldMechanics_v11_Implementation_and_Results_KO.md | 전체 결과·해석 및 네 프로젝트의 상세 보고서 |
| WorldMechanics_v11_QA_and_Corrections_KO.md | 독립 검수, 최초본 대비 정정, NOT RUN/NOT VERIFIED 범위 |
| WorldMechanics_v11_Reproduction_README_KO.md | 이 안내서 |
| WorldMechanics_v11_Code_Models_Results_2026-11-26.zip | 코드·모델·protocol·원시 결과·최초본·검수·문서. MAPSCALE의 raw 배열만 아래 두 파일에 분리 |
| WorldMechanics_v11_MAPSCALE_Training_Data_2026-11-26.zip | MAPSCALE train/development/calibration 원시 배열 |
| WorldMechanics_v11_MAPSCALE_Confirmation_Data_2026-11-26.zip | MAPSCALE confirmation 원시 배열 |
| WorldMechanics_v11_Delivery_Integrity_2026-11-26.json | 전달 파일 SHA256·byte 수, ZIP CRC 및 partition 확인 |

현재 파일들은 완료된 실험의 기록이다. 결과를 다시 계산하는 검수와 새 source를 생성하여 모델을 재학습하는 실행을 구분한다.

## 2. 폴더 복원

세 ZIP을 같은 빈 작업 폴더에 풀면 `project_methods_v11/` 아래에서 자동으로 합쳐진다. ZIP 간 파일 경로 중복은 허용하지 않으며 전체 파일 목록을 `project_methods_v11/ARTIFACT_MANIFEST.json`에 기록한다.

기존 의존 archive 네 개는 이 작업 폴더의 `frozen/` 아래에 복원한다. 예상 구조는 `frozen/project_methods_v08`, `frozen/project_methods_v09`, `frozen/project_methods_v10`이다. 의존 archive의 exact ID, byte 수, SHA256은 `project_methods_v11/DEPENDENCY_RECEIPTS.json`에 있다. 기존 자산은 중복 저장하지 않았다.

기존 파일 다운로드:

- WorldMechanics_v08_Experiments_2026-11-24.zip
- WorldMechanics_v08_Frozen_References_2026-11-24.zip
- WorldMechanics_v09_Experiments_2026-11-24.zip
- WorldMechanics_v10_Experiments_2026-11-24.zip

4,006개 원본 파일의 SHA256은 `verification/FROZEN_BASELINE_MANIFEST.json`에 있다. 실험 전후 원본 파일 대조 기록도 같은 폴더에 보존한다.

## 3. 실행 환경

| 구성 | 이번 실행 버전 |
|---|---|
| Python | 3.12.14 |
| NumPy | 2.3.5 |
| SciPy | 1.17.0 |
| scikit-learn | 1.8.0 |
| pandas | 2.2.3 |
| joblib | 1.5.3 |
| threadpoolctl | 3.6.0 |

CPU를 사용했으며 각 process의 numerical threads는 1이다. GPU 또는 원격 학습 인스턴스를 사용하지 않았다. Twin의 Linux native `dispatch.so`는 기존 자산과 같은 bytes로 복사해 제공했다. 다른 운영체제에서는 포함된 historical C++ source와 맞는 toolchain으로 별도 빌드가 필요할 수 있으며, 그 환경에서의 binary 재현은 이번 검수 범위가 아니다.

## 4. 저장 결과 재검산

아래 명령은 작업 폴더에서 실행한다. 완료된 전달 파일의 해시를 유지하려면 검수도 별도 작업 복사본에서 실행한다. 일부 verifier는 자신의 QA 파일을 갱신하지만 원래 과학적 모델·원시 배열을 재학습하지 않는다.

```bash
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v11/physical_causal/verify.py
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v11/mapscale/verify.py
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v11/preplan/verify.py
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v11/twinresolve/verify.py
```

추가 사후 진단은 `preplan/diagnose.py`, `twinresolve/diagnose_future.py`에 있다. 이들은 저장 배열을 읽으며 정책 재선택에 사용되지 않았다.

별도 검수 코드는 `verification/PHYSICAL_PEER_REVIEW_RECOMPUTE.py`, `verification/mapscale_peer_summarizer.py`, `verification/preplan_primary_summary.py`에 있다. 검수 파일의 일부 provenance에는 실행 당시 절대 경로가 남아 있다. 다른 위치에서 이를 실행하려면 원본을 보존한 작업 복사본에서 경로만 명시적으로 조정하고 그 변경을 기록한다.

## 5. 동일 실험 재실행

이미 완료된 결과가 있는 위치의 runner는 재실행을 거부한다. 전달된 모델·결과를 삭제하지 않는다. 동일 실험 재현이 필요하면 별도 빈 작업 폴더와 같은 `frozen/` 구조를 준비하고 다음 source만 복사한다.

| 프로젝트 | 빈 실행 디렉터리에 필요한 v11 source |
|---|---|
| Physical | `run.py` |
| MAPSCALE | `run.py`, `protocol.json` |
| PrePlan | `run.py`, `method.py`, `verify.py`, `protocol.json` |
| TwinResolve | `run.py`; native runtime은 frozen에서 복사됨 |

동일 namespace의 재실행은 같은 root ID를 이용한 재현이다. 새로운 독립 confirmation 표본으로 계산하지 않는다. 원래 code와 protocol을 그대로 사용하며, 수정된 방법의 연구는 새 버전·namespace·사전 고정 계획이 필요하다.

```bash
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v11/physical_causal/run.py --freeze-only
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v11/physical_causal/run.py
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v11/mapscale/run.py freeze
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v11/mapscale/run.py run
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v11/preplan/run.py
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v11/twinresolve/run.py --mode freeze
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python project_methods_v11/twinresolve/run.py --mode run
```

명령은 독립 프로젝트별 순서다. 모든 runner를 한꺼번에 실행할 필요는 없다. 이번 실행의 model fitting 시간은 통합 보고서에 기록했으며, hardware나 host 부하가 다른 재현에서 동일 walltime을 보장하지 않는다.

## 6. 원시 자료 위치

- Physical: `external/`, `native/`의 source manifest, predictions, 모델, 결과.
- MAPSCALE: `raw/train`, `raw/development`, `raw/calibration`, `raw/confirmation`의 root/view 배열.
- PrePlan: `results/inputs`, `results/prepared`, `results/dev_0`, `results/dev_1`, `results/dev_2`의 입력·학습·calibration·evaluation 및 poison QA.
- TwinResolve: `results/roots`, `results/plans`, `results/models` 및 feature/probe 배열.

각 보고서는 데이터의 synthetic/empirical-source 구분, frozen prediction 범위, 독립 root 수, 비교군, 실제 실패 이유를 명시한다. 일부 큰 intermediate가 원시 배열에 직접 저장되지 않은 경우 기록된 코드·입력에서 재계산할 수 있는 범위를 보고서에 구분했다. MAP timing mask는 개별 배열로 별도 저장하지 않았으며, 실행 당시 저장 policy mask와 exact equality를 assertion으로 확인하고 완료 기록을 남겼다.

## 7. 판정 유지

패키지 재현 목적은 동일 값과 판정을 확인하는 것이다. 실패한 calibration/development를 새로운 threshold로 다시 통과시킨 결과로 바꾸지 않는다. 실행되지 않은 경로를 PASS로 표시하지 않고, 새 연구 결과를 기존 검증된 실제 운영 성과와 혼합하지 않는다.
