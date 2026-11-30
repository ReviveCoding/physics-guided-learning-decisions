# 이번 개발로 강화된 근거와 남은 gap

이 문서는 이번에 실제 구현·실행한 범위만 구분한다. 완료된 연구 성과와 앞으로 실행할 작업을 섞지 않는다. 검증된 원래 성과는 유지한다.

| JD 관련 역량 | 이번에 추가된 실제 증거 | 아직 충족했다고 주장할 수 없는 부분 |
| --- | --- | --- |
| 내부 표현·계산에 접근하는 white-box 진단 | Physical-Causal의 원본 Transformer 재생, attention value 기여 삭제 진단, 진단에 따른 표본 선택과 동일 예산 비교 | 해당 진단이 의미 있는 물리적 잠재 상태를 식별하거나 native causal mechanism을 설명했다는 주장 |
| 진단 결과를 모델 개선 실험으로 연결 | 내부 진단, 오류 우선, 무작위, 균등 표본 선택으로 실제 correction model 21개 학습 | 내부 진단 방식의 우월성. 이번에는 균등 표본 기반 보정이 더 좋았음 |
| 의사결정·비용 제약을 고려하는 시스템 | TwinResolve의 행동별 편익·비용 학습, 관측 budget과 action budget을 지키는 실제 선택기 | 새 독립 cohort에서의 정책 우위, 실제 고객 배포 또는 계산 시간 감소 |
| 영상의 시간축 정보를 다루는 구현 | MAPSCALE의 관측 기반 이동 추정, 정합·가림 검수, temporal gate 학습, 강한 비교모델 및 root 단위 평가 | 실제 영상 backbone 학습, Waymo 성능 개선, object permanence, foundation-model 규모 |
| 물리 시계열 모델과 신뢰성 평가 | PrePlan의 history-only residual predictor, scenario 단위 calibration, ADE/FDE·coverage·radius·decision 비교 | 실제 WOMD/P77 성과, 실제 도로 안전성, nominal 90% coverage 충족, 유의미한 의사결정 개선 |
| 실험 실행과 근거 관리 | 학습/선택/평가 분리, 예측·설정 고정, root 단위 집계, 저장 결과 재검증, 실패 후보 보존 | 외부 재현, peer review, 새로운 논문 채택 또는 상용 운용 |

## 다음 개발에서 유지할 것

Physical-Causal은 정확하게 재생되는 native 모델 접근 코드, 새 root 생성, 동일 예산 대조군, 일반 residual 보정 기준선을 유지한다. 다음 후보는 attention 삭제 민감도를 그대로 신뢰하기보다 train root 안에서 실패 예측력을 검증하고, 입력만 쓰는 진단과 비교해야 한다. 물리적 요인 정렬과 개입의 지지 영역이 확인되기 전에는 이를 causal representation discovery라고 부르지 않는다.

TwinResolve는 joint16을 포함한 행동 집합과 관측 가능한 feature만 사용하는 API를 유지한다. 현재 예측 오차 기반 회귀의 한계를 확인했으므로 다음 후보는 실제 decision loss와 연결되는 학습, 관측 선택기의 독립적 기여, 새로운 support root와 future fleet을 함께 검증해야 한다. 이번 development에서 cost penalty와 margin이 모두 0으로 선택된 사실도 보존한다.

MAPSCALE은 temporal input 계약과 TP/FN/FP의 개별 추적을 유지한다. 다음 실험에는 current-frame-only learned control과 temporal-feature ablation을 먼저 고정하고, FN 감소와 중요한 TP 보존을 직접 검수한다. 실제 연속 영상과 annotation이 확보되기 전까지 합성 결과를 실제 MAPSCALE 성과로 전환하지 않는다. 최초 생성기 오류와 정정 재실행은 별도 기록으로 유지한다.

PrePlan은 단순하지만 강한 quadratic-history 기준선과 새 point predictor를 함께 유지한다. 다음 핵심 질문은 실제 미관측 motion sequence에서도 작은 오차 개선이 유지되는지, 그리고 coverage와 radius를 함께 개선하는지다. 현재 point forecast 개선이 planning proxy 개선으로 이어졌다는 근거는 없다. 8초 평가에서 부분 관측 ADE와 완전한 scene coverage의 분모도 구분한다.

## 이력서 반영 판단

이번 코드는 연구 실행 경험으로 설명할 수 있으나, 새 숫자를 기존 연구의 검증된 성과와 합쳐 쓰지 않는다. 특히 원래 PHT LSTM RUL, Probabilistic/ABC Bounding-Box, 공식 경력과 기존 프로젝트의 비교군·데이터셋·논문 상태에는 변경이 없다.

후속 보고에서 사용할 수 있는 정확한 서술은 프로젝트별로 실제 구현한 방법, 실행한 synthetic 또는 retrospective 평가, 강한 비교군에 대한 결과, 남은 한계를 모두 함께 설명하는 형태다. 이번 결과만으로 모든 JD gap이 해소되었다고 결론 내리지 않는다.
