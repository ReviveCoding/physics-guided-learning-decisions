# WorldMechanics v0.16

WorldMechanics_v016_Results_KO.md에 다섯 분기의 결과와 MAPSCALE 후속 독립 실험을 정리했다. 코드, 모델, root 단위 평가 자료와 과거 결과 문서는 이 study 폴더에 포함된다. 전체 실험을 처음부터 다시 실행할 때에는 이전 모델과 생성기가 들어 있는 원본 ZIP 15개가 추가로 필요하다.

## 저장된 결과 확인

study 폴더에서 실행한다. 첫 번째 명령은 Python 3.11 이상 표준 라이브러리만 필요하다. 두 번째 명령은 NumPy, SciPy, threadpoolctl이 필요하며 기존 실험 모델 없이 저장된 예측과 행동에서 지표를 검산한다. 감사 프로그램은 results/v16_audit.json과 results/diagnostics.json을 같은 값으로 다시 작성한다.

```bash
python code/verify_bundle.py
python code/audit.py
```

저장 결과 검산은 223개 검사를 다시 수행한다. 이 과정은 보존된 v0.15 검수의 PASS와 47개 통과 기록을 읽으며, 그 47개 검사를 다시 실행하지는 않는다. results/full_replay.json의 전체 재생 일치 기록도 원래 실행의 기록이다. 현재 배포본의 저장 결과 검산과 전체 모델 재학습은 별도 실행 범위다.

## 전체 실험 재생

검증한 환경은 Linux x86_64와 Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, scikit-learn 1.8.0, joblib 1.5.3이다. requirements.txt에 당시 패키지 버전이 있다. TwinResolve는 기존 Linux용 dispatch.so를 사용하므로 Windows에서는 Linux 또는 WSL2 x86_64 환경을 사용한다. 가용 프로세스 수는 MAPSCALE에서 WM_MAP_WORKERS, TwinResolve에서 WM_WORKERS로 지정할 수 있다.

1. ARCHIVE_LINKS.md의 원본 ZIP 15개를 한 상위 폴더에 보관한다. v0.14 Core와 PrePlan은 같은 하위 폴더에 둔다. INPUT_SHA256.json에 입력별 해시가 있다.
2. 의존성을 설치하고 원본 아카이브 폴더와 비어 있는 출력 폴더를 전달한다. 실행기는 원본 해시 확인, 복원, v0.15 검수 및 각 분기 학습·평가, v0.16 독립 검산 순서로 작동한다. 새 출력 폴더에 기록하므로 배포본을 보존할 수 있다.

```bash
python -m pip install -r requirements.txt
python code/reproduce.py /path/to/worldmechanics_archives /path/to/new_run
```

## 파일 안내

| 위치 | 용도 |
|---|---|
| PROTOCOL.md, protocol.sha256 | 5개 본 실험의 표본·비교·승격 조건 |
| MAPSCALE_FOLLOWUP_PROTOCOL.md, followup.sha256 | 본 실험 이후에 설계한 별도 검증 |
| code | 각 분기, 복원·재생 및 독립 검수 코드 |
| results/preplan | 3개 반복의 모델, 정책별 행동·마진·진행거리, 시드 목록 |
| results/mapscale, results/map_guard | 조건과 root별 후보 F1, 정책 결정을 내리는 관측 특성, 고정 대조군, 개발·보정·확인 결과 |
| results/native, results/output | 시나리오 원본, 학습 모델, 정책별 예측·정답·구간·위험 |
| results/twin | root·체크포인트·미래·행동별 비용, 실제 특징, 학습 배분 및 정책 선택 |
| results/v16_audit.json, results/diagnostics.json | 독립 검산과 추가 진단 |
| results/baseline_replay/INTEGRATED_QA.json | 원래 실행에서 기록한 v0.15 검수 결과. v0.14 원본 파일과의 일치 검사 포함 |
| history, INPUT_SHA256.json, ARCHIVE_LINKS.md, historical_registry.npz | v0.01~v0.15 결과·설계 문서, 원본 자료 정보, 신규 시드와 비교한 과거 등록부 |
| results/full_replay.json, code/compare_runs.py | 원래 실행에서 원본 복원부터 두 번 실행해 주요 JSON과 모든 평가 배열의 완전 일치를 확인한 기록 및 비교 도구 |
| logs, CONTENTS_SHA256.json | 실행 로그와 파일 무결성 검사값 |

일부 하위 생성기 파일명에 v15 또는 v14가 남아 있다. 새 표본은 v0.16 namespace와 root 또는 시드 목록으로 식별한다. TwinResolve의 미래 손실은 자료 크기를 줄이기 위해 공통 미래에서 실제 사용한 정책·문맥별 점수를 root 단위로 집계해 저장했다. 재생 코드는 각 미래의 계산이 기존 시뮬레이터의 평균 손실 정의와 일치하는지 검사한다.
