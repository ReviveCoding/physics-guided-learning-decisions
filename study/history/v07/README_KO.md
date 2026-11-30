# World Mechanics 프로젝트 v0.7

네 프로젝트의 코드, 초기 실험, 원시 결과, 독립 검토와 실패 기록을 보존한 패키지다. 원래 v0.6은 `baseline_reference/`에 변경 없이 포함했다.

## 문서

| 파일 | 내용 |
|---|---|
| DEVELOPMENT_REVIEW_KO.md | 네 프로젝트의 방법, 실제 성과, 부정적 결과, 후속 진입 조건 |
| QA_AND_CORRECTIONS_KO.md | 최초 실패, 수정 범위, 검증 결과와 한계 |
| SOURCES_AND_CLAIM_BOUNDARIES_KO.md | 1차 문헌, JD 연결, novelty와 일반화 범위 |
| INTEGRATED_QA.json | 최종 통합 상태와 evidence locator |
| FROZEN_V06_SHA256.json | 보존한 원본 601개 파일의 hash |
| MANIFEST_SHA256.json | 최종 패키지 전체의 파일 hash |
| 각 프로젝트의 METHOD_KO.md / RESULTS_KO.md | 세부 알고리즘, 식, data role, metric와 결정 |
| verification/initial_root_documents | 검토 전 최초 통합 보고서와 수정 전 검증 코드 |

## 실제 완료와 보류

Physical-Causal의 correction cap과 MAPSCALE의 통제된 direct 모델 비교에서 제한된 합성 성능 근거를 확보했다. Native alignment는 no-go이고 PrePlan의 모든 새 advancement gate도 실패했다. TwinResolve의 결과는 historical 진단이며 baseline 교체의 근거로 사용하지 않는다.

MAPSCALE region은 training headroom gate에서 중단했으므로 utility fitting과 region development/guard/test를 실행하지 않았다. Multiwarp learner는 실행하지 않았으며, 사후 stress 진단에서 appearance 교란을 확인했다. Physical probing과 set coverage는 설계만 있고 실행 성과는 없다. 완성된 코드와 실험을 미실행 연구로부터 구분한다.

## 디렉터리

`physical_causal`, `mapscale`, `preplan`, `twinresolve`에는 각 실험 코드, protocol, 데이터와 모델, 결과, QA가 있다. `verification`에는 서로 다른 검토자의 교차 검토와 root의 별도 산술 재생이 있다. `baseline_reference`는 과거 버전의 source chain까지 포함한다. 서로 다른 버전의 같은 이름 파일은 의도적으로 구분해서 보존했다.

## 재현 환경과 파일 무결성

실행 환경은 Python 3.12, NumPy 2.3.5, SciPy 1.17.0, scikit-learn 1.8.0, joblib 1.5.3, threadpoolctl 3.6.0이다. 정확한 pin은 requirements.txt에 있다. HGB private BinMapper와 저장 모델의 재생에는 버전이 중요하다. GPU는 사용하지 않았고 각 worker의 수치 계산 thread는 1이었다.

압축을 푼 뒤 패키지 최상위에서 먼저 실행한다.

```bash
python -B verify_package.py
```

이 명령은 SHA-256과 원본 보존을 검사한다. 과학적 가설을 새로 검정하거나 모델을 학습하지 않는다.

기존 입력과 저장 결과를 다시 계산하는 명령은 다음과 같다. 각각 최상위 디렉터리에서 실행할 수 있다. 아래 명령은 출력만 표시하고 원시 모델과 실험 결과를 덮어쓰지 않는다.

```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python -B physical_causal/verify.py
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python -B preplan/replay.py
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python -B twinresolve/verify.py
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python -B verification/root_map_review.py
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python -B verification/root_posthoc_map_review.py
```

MAPSCALE의 추가 saved-model/source replay는 `mapscale/verify.py`에 있다. 해당 script는 학습 모델과 원시 결과를 바꾸지 않지만 QA와 진단 보고서를 다시 저장한다. 최종 manifest를 보존하려면 별도 작업 복사본에서 실행한다. 동일 seed의 source 재생은 새 독립 데이터로 세지 않는다.

## 새 실험

각 run script는 기존 결과 덮어쓰기를 거부한다. 재학습은 별도 작업 복사본과 빈 output을 사용한다. 새로운 scientific comparison은 데이터 생성 전에 목적, primary comparator, 위험/개선 기준, seed/namespace, split과 모델을 동결해야 한다. 현재 test를 보고 조건을 고르면 현재 test는 development evidence가 되며 새 confirmation이 필요하다.

## 최초 시도와 수정본

Physical의 preflight 실패, MAPSCALE의 bin assertion 실패, MAPSCALE의 undefined metric replay 실패, root verifier의 반복 압축 해제 중단과 통합 보고서의 표현 수정은 삭제하지 않았다. 위치와 수정 이유는 QA_AND_CORRECTIONS_KO.md에 있다. 실패한 최초 시도의 모델이 저장되지 않은 부분도 명시했다. 모든 성과를 성공한 실행 하나의 숫자로 재포장하지 않았다.
