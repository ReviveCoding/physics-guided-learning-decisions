# 최종 독립 QA

## 완료 결과

| 항목 | 결과 | 실제 확인 범위 |
| --- | --- | --- |
| 소프트웨어 테스트 | PASS | Physical-Causal 26, TwinResolve 11, MAPSCALE 23, PrePlan 21. 총 81개. |
| 원본 보존 | PASS | 복구된 7개 입력 아카이브의 SHA-256이 작업 후에도 동일. |
| Physical-Causal 기존 예측 재평가 | PASS | R6 2,048 challenge roots 및 1,024 ordinary roots를 저장 배열로 재평가. 새 forward/training 실행 아님. |
| Physical-Causal source freeze | PASS | 74개 원본 freeze hash 일치. 전체 과거 생성 데이터를 독립 재현했다는 뜻은 아님. |
| 과거 root 재사용 차단 | PASS | 의도적으로 입력한 기존 final_A가 역사 fingerprint와 충돌하여 거부됨. 빈 root/world와 중복 seed도 거부됨. |
| TwinResolve 기존 비교값 재계산 | PASS | original 및 B의 selective-vs-joint 평균과 95% CI가 원본과 1e-12 범위에서 일치. |
| MAPSCALE 원본 metric 계약 | PASS | 32개 인공 배열 사례에서 원래 pixel 및 TP-identity 계산과 일치. |
| MAPSCALE 파일 연결 검사 | PASS | 4개 인공 frame pair, 2개 lineage root. 실제 영상 성과 아님. |
| PrePlan 기존 기반 연결 | PASS | v0.3 generator/CV/CA에 연결해 12 toy scenes, 36 tracks, 288 horizon metric rows 실행. |
| 초기 검수 및 수정 기록 | PASS | 초기 runner 결과, PC precision 비교 및 독립 검수 이슈와 최종본을 함께 보존. |
| 새 모델 학습 | NOT RUN | inspected runtimes에 PyTorch가 없고 GPU 학습 경로가 확인되지 않음. |
| 새로운 독립 평가 성과 | NOT VERIFIED | 새 confirmatory population과 protocol이 아직 고정·실행되지 않음. |
| Native causal mechanism 발견 | NOT VERIFIED | 부분 intervention audit 구현은 완전한 인과성 승인 절차가 아님. |
| 원래 P77 성과 재현 | NOT VERIFIED | 복구된 v0.3/v4는 original P77 코드라고 확인되지 않음. |
| 실제 영상 모델·Waymax·현장 제어 | NOT VERIFIED | 새 encoder/flow 학습, Waymax 실행 또는 실제 제어 배포를 수행하지 않음. |

## 판정의 의미

새 평가 코드의 기능과 현재 입력에 대한 재계산이 확인되었다. 새 연구 성과가 확인된 것은 아니다. 이 패키지의 다음 사용 단계는 기존 모델의 예측을 연결하고, 개발용 진단과 강한 비교군을 고정한 뒤 새로운 평가 데이터를 이용해 실제 repair 또는 temporal/dynamics 학습을 실행하는 것이다.

`physical_causal/results/r6_exposure_registry.sqlite`는 원본 배열로 재생성 가능한 작업 인덱스이므로 배포 ZIP에서 제외했다. 인덱스 manifest, 생성 코드, 과거 root 거부 증거는 포함했다. 입력 원본 데이터와 체크포인트를 새 패키지에 혼합하지 않았다.

## 초기 검수 기록

`initial_runner_validation.json`은 nested test discovery가 잘못되어 Physical-Causal 테스트를 0개 실행한 첫 통합 검사다. 이를 최종 통과 결과로 해석하면 안 된다. 수정 후 `software_validation.json`에서 81개 테스트가 모두 실제 실행되어 통과했다.

Physical-Causal의 initial_strict_tolerance 보고서는 float32/float64 비교 허용오차의 초기 진단을 남긴 파일이다. 최종 보고서는 원래 replay 허용오차 및 같은 정밀도의 저장 결과 교차검증을 함께 사용한다. 원본 예측과 성과 수치는 바뀌지 않았다.
