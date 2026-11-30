# World Mechanics 관련 프로젝트 발전 v0.4

2026-11-24

네 프로젝트의 개선 방향을 구현하고 bounded 비교 실험과 독립 QA를 수행한 전체 패키지다. 기존 v0.3와 v0.2, 원천 자료는 변경하지 않았다.

## 읽는 순서

1. DEVELOPMENT_REVIEW_KO.md: 네 프로젝트의 결과와 채택 판단을 한 문서에서 확인한다.
2. 각 프로젝트의 RESULTS_KO.md: 실제 수치, 비교군, 데이터 범위, 실패 결과를 확인한다.
3. 각 프로젝트의 METHOD_KO.md와 README_KO.md: 설계와 실행 방법을 확인한다.
4. QA.json, frozen protocol, results 배열과 모델: 수치와 주장 근거를 재생한다.
5. SOURCES_AND_CLAIM_BOUNDARIES_KO.md: 선행연구와 참신성의 범위를 확인한다.

## 폴더

| 폴더 | 내용 |
|---|---|
| physical_causal/ | 내부 진단 대조군, paired objective, query-time alignment와 controls |
| mapscale/ | Raw past와 quality 분리, ordinary/factorized 비교, 위험 guard, threshold supplement |
| twinresolve/ | Clean2×2, cross-fitted 상태 수집, matched augmentation, 두 조회 실험과 보완 |
| preplan/ | 목적별 point 선택, PSD covariance, calibration 반복과 policy guard |
| verification/ | 원본 보존, 통합 QA, 독립 검토, 실행 환경 |

## 상태를 읽는 기준

구현 완료, 소프트웨어 QA 통과, 경험적 지표 개선, 사전 연구 gate 통과, 정책 채택은 다른 상태다. 이번 패키지에서는 이를 합쳐 하나의 성공 점수로 표시하지 않는다.

- Physical-Causal: paired response는 동일 MLP 대비 좋아졌지만 보호 성능과 강한 HGB 비교를 통과하지 못했다.
- MAPSCALE: 같은 threshold를 맞춘 신규 test에서 mixing의 독립적 우위는 확인되지 않았고, main formal guard도 실패했다.
- TwinResolve: 보완된 통제 비교를 실행했지만 핵심 unmet 우위는 확인되지 않았다. 신규 calibrated support cohort는 확보하지 못했다.
- PrePlan: 작은 covariance와 guard는 실행됐지만 성능 우위는 미확립이다. Coherent graph는 구조적으로 불필요한 확장임을 확인해 중단했다.

원래 기준선은 유지한다. 이 결과를 실세계 성과나 확립된 새 알고리즘의 성과로 해석하지 않는다.

## 보존한 초기 자료

각 프로젝트의 initial, initial_attempt, initial_design_metadata 및 최초 결과 문서는 교정 전 상태를 확인하기 위한 자료다. 기술적 오류와 시점 설명을 수정한 과정도 함께 보존했다. 원래 수치와 교정 후 수치를 덮어써 섞지 않았다.

## 재현

CPU/Python 환경이다. 정확한 실행 환경은 verification/runtime_versions.json, 패키지 설치 버전은 requirements.txt에 있다. 각 프로젝트의 README에 저장 결과 재생 명령이 있다. 완성본을 그대로 보존하고, 재학습은 별도 복사본에서 수행한다.

파일 무결성 검사는 패키지 루트에서 다음과 같이 실행한다.

```bash
python verify_package.py
```

이 검사는 배포 파일의 hash를 확인한다. 과학적 가설의 통과 여부는 별도 프로젝트 결과와 QA를 읽어야 한다.
