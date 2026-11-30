# World Mechanics 프로젝트 발전 패키지 v0.6

네 프로젝트의 실행 코드, 고정 protocol, 학습 모델, 원입력, 초기 결과, 최초 오류와 교정 이력, 독립 검수를 포함한다. 원본 v0.5와 v0.4는 baseline_reference 아래에 보존했다.

## 읽는 순서

1. DEVELOPMENT_REVIEW_KO.md: 구현한 발전, 결과, 판단, 후속 우선순위.
2. QA_AND_CORRECTIONS_KO.md: 검수와 최초 오류 처리.
3. 각 프로젝트의 METHOD_KO.md와 RESULTS_KO.md: 세부 방법 및 전체 수치.
4. SOURCES_AND_CLAIM_BOUNDARIES_KO.md: 관련 논문과 주장 범위.

## 실행 환경

실제 사용 환경은 Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, scikit-learn 1.8.0, joblib 1.5.3, threadpoolctl 3.6.0이다. requirements.txt에 버전을 고정했다. CPU에서 BLAS/OpenMP를 한 thread로 제한했다. GPU나 torch를 사용한 결과는 아니다.

## 읽기 전용 파일 무결성 검수

압축을 푼 project_methods_v06 디렉터리에서 실행한다.

```bash
python3 -B verify_package.py
```

이 명령은 모델을 재학습하지 않고 MANIFEST_SHA256.json과 원본 보존 hash를 확인한다. 모델 수치 재현과 과학적 채택을 자동으로 새롭게 증명하는 명령은 아니다.

## 원래 실행 환경의 프로젝트별 수치 재현

다음 환경변수를 설정하고 프로젝트별 명령을 실행한다.

```bash
export OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
```

| 프로젝트 | 실행 위치 | 읽기 전용 명령 |
|---|---|---|
| Physical-Causal | physical_causal | python3 -B verify.py |
| MAPSCALE | mapscale | python3 -B verify.py |
| MAPSCALE 변환 의미 검증 | mapscale | python3 -B semantic_validation.py |
| PrePlan | preplan | python3 -B replay.py |
| TwinResolve | 패키지 root | python3 -B twinresolve/verify.py |

위 명령은 기존 실험 환경에서 수행한 읽기 전용 재현 명령이다. 일부 frozen reference 기록은 당시 절대경로를 포함하고 Physical의 freeze-order 검사는 파일 수정 시각을 사용한다. 다른 경로에서 압축을 해제하면 개별 verifier의 경로·시간 검사는 조정이 필요할 수 있다. 다른 컴퓨터에서의 전체 수치 재현은 NOT VERIFIED다. 패키지 root의 verify_package.py는 경로에 독립적인 파일 hash 검사이며 다운로드 후 사용할 수 있다. 최초 freeze 기록을 편의상 덮어쓰지 않는다.

TwinResolve run.py의 최초 verify branch는 직렬화 전후 object hash를 비교하던 초기 실패 기록을 보존하고 있다. 권위 있는 수정 verifier는 별도 twinresolve/verify.py다. MAPSCALE의 전체 재실행에는 run_all_corrected.py가 직렬화 교정을 적용한다. 기존 완료 결과를 덮어쓰지 않는다.

## 디렉터리

| 경로 | 내용 |
|---|---|
| physical_causal | Exact source-law projection, matched repairs, internal adapter IIT 실험 |
| mapscale | Direct/residual 및 augmentation 대조, region/multiwarp gate |
| preplan | Full-root heads, pivotal weights, relative scale, calibration/guard |
| twinresolve | Fixed-policy realized continuation, observable context, budgeted plans |
| verification | 구현과 별도로 수행한 코드·수치 검수 |
| baseline_reference | 변경하지 않은 v0.5와 그 안의 이전 기준선 |

기존 모델을 배포하지 않았다. 과학적 채택 실패와 implementation QA 통과를 별도로 기록했다. Native adapter 학습은 실제 수행했지만 전체 foundation model 학습은 아니며, 미실행 conditional branches는 결과 문서에 명시했다.
