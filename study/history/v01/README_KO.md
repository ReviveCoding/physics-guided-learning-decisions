# 기존 프로젝트 발전 패키지 v0.1

기준일: 2026-11-23. 대상: World Mechanics Research Scientist (Physical AI/Interpretability).

## 이번에 완료한 범위

기존 소스와 결과 아카이브를 확인하고 네 프로젝트에 독립적인 평가·검증 코드를 추가했다. 원본 학습 코드, 체크포인트, 기존 성과는 변경하지 않았다. 새 코드는 CPU에서 실행하는 NumPy 기반이다. 모델 학습, 새 데이터 확증 실험, 현장 배포가 완료되었다는 뜻은 아니다.

| 프로젝트 | 이번 구현 | 다음 연구 가설 |
| --- | --- | --- |
| Physical-Causal Interpretability | 기존 R6 예측 재평가, root/노출 이력 검증, matched repair 비교, 인과 검증 조건 점검 | 실패 진단으로 고른 학습 신호가 강한 generic repair보다 유용한가 |
| TwinResolve | 예산 제약 repair 할당, panel 단위 짝비교, 기존 비교값 재계산 | 같은 제어기와 관측 예산에서 더 나은 상태 추정이 서비스 개선으로 이어지는가 |
| MAPSCALE | 움직임 정렬을 반영한 시간축 평가, FN 회복·기존 TP 손실·추가 FP 분리, 입력과 split 검사 | 시간 정보를 이용한 correction이 단순 smoothing과 generic temporal adapter보다 나은가 |
| PrePlan-RiskFM | horizon별 예측·coverage·slice 평가, 시나리오 단위 비교, action selection과 사후 채점 분리, toy dynamics 검사 | 장기 rollout 실패 진단이 예측과 의사결정의 손실을 줄이는가 |

이 표는 구현 범위와 다음 연구 가설을 연결한 개발 목적 요약이다.

## 빠른 실행

Python 3.12와 NumPy가 있는 환경에서 다음을 실행한다.

```bash
python3 run_checks.py
```

네 프로젝트의 소프트웨어 테스트를 실행하고 `verification/software_validation.json`에 실제 결과를 저장한다. 원본 데이터와 모델을 다운로드하거나 학습을 시작하지 않는다. 각 디렉터리의 README에는 원본 소스 또는 저장 결과를 연결하는 별도 명령이 있다.

## 파일 구성

| 위치 | 용도 |
| --- | --- |
| physical_causal/ | 인과 가설 검증과 진단 기반 repair 평가 확장 |
| twinresolve/ | 제한된 업데이트 예산과 charging decision 평가 확장 |
| mapscale/ | 기존 segmentation correction의 시간축 평가 확장 |
| preplan/ | trajectory 및 toy rollout 진단 확장 |
| DEVELOPMENT_PLAN_KO.md | 프로젝트별 가설, 비교군, 작업 순서와 채택 기준 |
| DECISION_CHANGES_KO.md | 초기 제안에서 구체화·수정한 부분과 이유 |
| SOURCE_MANIFEST.json | 사용한 기존 아카이브의 파일 ID, SHA-256 및 자료 경계 |
| SOURCES.md | 원본 보고서와 외부 1차 문헌 |
| verification/ | 이번에 실제 실행한 검증 기록과 최종 QA |

원본 데이터, 가중치, 원본 아카이브는 이 패키지에 재배포하지 않는다. 각 프로젝트의 추가 코드와 실행 계약을 제공한다. 원본 전체 저장소와 병합한 상태나 공개 release 상태가 아니다.

## 결과 해석

`PASS`인 소프트웨어 테스트는 특정 오류를 검출하거나 계산을 올바르게 수행했음을 뜻한다. 인과적 표현 발견, 성능 개선, 강한 baseline 대비 우월성, 실제 영상 또는 차량 배포를 뜻하지 않는다. 현재 새로운 연구 성과는 `NOT VERIFIED`, 새 모델 학습은 `NOT RUN`이다.

Physical-Causal의 기존 rank-1/rank-2 가설 기각은 모든 가능한 내부 표현의 부재를 증명하지 않는다. MAPSCALE의 시간적 안정성도 object permanence를 입증하지 않는다. PrePlan의 toy bicycle 모델은 학습된 world model 또는 Waymax 구현이 아니다. TwinResolve의 저장된 B 미래일은 같은 과거 support에 조건부이므로 새 독립 root로 세지 않는다.

## 기존 성과 보존

Physical-Causal의 Round 5 비교군과 Round 6 실패 조건, TwinResolve의 강한 physics planner 결과, MAPSCALE의 16-image 개발 평가 범위, PrePlan의 원래 P77 성과와 별도 연구 기반의 차이를 유지했다. PHT LSTM RUL과 Probabilistic/ABC Bounding-Box 연구는 이번 작업에서 변경하지 않았다.
