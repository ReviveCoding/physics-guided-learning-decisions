# World Mechanics 프로젝트별 2차 개발 및 실험

작성일: 2026-11-23

## 완료한 범위

Physical-Causal Interpretability, TwinResolve, MAPSCALE, PrePlan-RiskFM 각각에 실제 학습 또는 의사결정 방법을 추가하고 비교 실험을 실행했다. 앞선 v0.1의 평가 도구에서 한 단계 진행한 개발본이다. 네 프로젝트는 각각 독립된 방법과 근거를 유지한다.

현재 채택 판단은 다음과 같다. PrePlan의 point forecast는 합성 자료에서 강한 비교모델 대비 작은 개선을 보였으므로 연구 후보로 유지한다. 나머지 세 프로젝트의 새 후보는 강한 비교군 대비 우위가 확인되지 않아 기존 기준선을 유지한다. PrePlan의 reliability와 planning 개선 역시 충분히 입증되지 않았다. 새 이력서 수치나 기존 평가 점수는 추가하지 않았다.

| 프로젝트 | 실제 추가 구현 | 실행한 평가 범위 | 결론 |
| --- | --- | --- | --- |
| Physical-Causal | 원본 Transformer의 NumPy 재생, 내부 attention 진단에 따른 학습 사례 선택, residual correction 학습 | 새 simulator roots 5,376개. 학습 3,840, 평가 1,536. 고정 native checkpoint 3개와 새 learner 21개 | 동일 예산 일반 보정이 더 좋음. 내부 진단 기반 후보는 채택하지 않음 |
| TwinResolve | 행동별 편익·비용 head 72개, joint16 포함 action set, 관측 budget과 action budget을 지키는 선택기 | 기존 train/cal/dev로 새 학습, 이미 노출된 64 OOD panel과 저장된 B future 평균으로 retrospective 비교 | 같은 관측 조건의 단순 joint16 대비 우위 불확실. 기존 기준선 유지 |
| MAPSCALE | 관측 기반 영상 이동 추정, temporal residual gate 학습, 동일 feature의 일반 fusion 비교 | 합성 sequence train 48, selection 16, test 48. 최초 generator 오류를 수정해 동일 설정으로 재실행 | 후보는 EMA와 일반 fusion보다 낮은 F1, raw보다 높은 FN. 기존 기준선 유지 |
| PrePlan | history-only kinematic residual predictor, training OOF risk scale, scene-max calibration, toy decision 비교 | 새 합성 scene train 384, dev 96, cal 128, test 256. 학습 bootstrap 3개 | Point forecast 연구 후보는 유지. Coverage와 decision 개선 주장은 보류 |

Model seed와 반복 frame을 독립 평가 표본 수로 계산하지 않았다. 신뢰구간은 physical root, simulator panel 또는 scene 단위의 descriptive bootstrap이며, 실제 환경에서의 독립 검증을 의미하지 않는다.

## 1. Physical-Causal Interpretability

원본 R6 checkpoint를 임의 pickle 실행 없이 읽는 제한된 tensor reader와 작은 Transformer의 NumPy forward를 구현했다. 보관된 원본 prediction의 아홉 조건에 대해 최대 차이는 0.000020980835 A였으며, 사전 지정한 0.00005 A 범위 안에서 재생했다.

후보는 과거 token의 attention-value 기여를 삭제했을 때 예측이 크게 바뀌는 training root를 우선 선택한다. 이를 일반적인 균등 표본, 무작위 표본, 오류 우선 표본, 관측 기반 우선 표본과 비교했다. 같은 root budget과 같은 correction learner를 사용했으며, 직접 full-history 예측도 강한 비교군에 포함했다. 관측 history, query command, native prediction만 inference에 사용한다.

| 방법 | A/B response MAE, A | Ordinary factual MAE, A |
| --- | ---: | ---: |
| Frozen native Transformer | 3.888703 | 2.006788 |
| 내부 진단 기반 후보 | 2.902443 | 1.593874 |
| 동일 예산 균등 표본 보정 | 1.973283 | 1.072003 |
| 무작위 전체 표본 보정 | 1.933285 | 1.094889 |
| 동일 예산 full-history 직접 예측 | 2.060638 | 1.276228 |

후보의 A/B response MAE는 동일 예산 균등 보정보다 0.929161 A 높다. Candidate minus control의 95% descriptive interval은 [0.790042, 1.069858] A다. Native 대비 개선만으로 내부 진단 후보의 가치를 인정하지 않았다.

Known simulator design strata는 offline 표본 균형을 맞출 때만 사용하며 배포 시 관측 가능한 상태라고 주장하지 않는다. Attention 삭제는 distribution 밖 진단일 수 있고, 이 실험은 의미 있는 causal abstraction이나 mediation을 입증하지 않는다. 제공된 R6 fingerprint 범위에서 새 root의 충돌은 없었지만, 모든 과거 연구 자료를 포함하는 전역 freshness는 NOT VERIFIED다.

근거: `physical_causal/run_v02/results.json`, `native_replay.json`, `exposure_audit.json`, `FINAL_QA.json`. 최종 저장 learner 21개의 prediction 재생 차이는 0이었다.

## 2. TwinResolve

H32, P32, H32+P32, no-repair를 H16+P16과 직접 비교하는 행동별 학습 head를 만들었다. 각 행동의 unmet-demand 감소와 dollar-cost 증가를 예측하고, multiple-choice knapsack으로 panel의 action budget을 배분한다. 추가 관측은 base history에서만 선택하고, 행동은 실제 선택한 view의 feature만 사용한다.

관측 규칙은 새 후보와 새 비교군 사이에서 같다. 원래 v1 정책과의 비교는 서로 다른 관측 선택을 포함한 whole-policy 비교다. Calibrated margin은 휴리스틱이며 conformal guarantee가 아니다. 기존 action block 수는 원래 accounting을 유지한 것이고 실측 계산 시간이나 불가피한 연산량을 뜻하지 않는다.

Development에서는 cost penalty와 margin weight가 모두 0인 후보가 선택됐다. 따라서 해당 penalty가 성능을 개선했다는 주장은 하지 않는다.

| Historical B 평가 | Unmet kWh/session | Cost USD/session |
| --- | ---: | ---: |
| 동일 관측 all-joint16 | 8.915590140 | 1.668069417 |
| 새 선택기 | 8.919072539 | 1.674470798 |
| 원래 v1 정책 | 8.910360086 | 1.676987112 |

새 선택기는 동일 관측 joint16보다 unmet demand가 0.003482399 kWh/session 높다. Candidate minus reference의 interval은 [-0.004143797, 0.011409317]이며 우위가 확인되지 않았다. Cost는 USD 0.006401381/session 높았다. B의 32 future fleet 평균은 이미 존재하던 동일 support root의 결과이며 새로운 독립 support 사례가 아니다.

근거: `twinresolve/results/results.json`, `development_selection.json`, `plans_predictions_panel_metrics.npz`. 원래 policy 재생과 새 평균표 39개 비교의 최대 오차는 1.78e-15였다.

## 3. MAPSCALE

이번에 실제로 접근한 기존 두 archive에는 연속 image, probability, flow asset이 없었다. 따라서 moving-camera lane pattern과 가림, segmentation-error corruption을 명시적으로 생성한 합성 sequence에서 temporal method를 학습했다. 이 probability는 원래 neural backbone의 출력이 아니다.

후보는 temporal correction의 Brier-loss 편익을 학습해, 관측 기반 correspondence 조건이 맞을 때만 correction을 적용한다. Raw, previous warp, EMA, 동일 feature의 generic ridge fusion과 비교했다. Generic fusion의 높은 점수는 단순 합성 grayscale 신호에도 의존하므로 temporal value를 분리해 입증하지 않는다. Current-frame-only learned control은 다음 고정 실험에 필요하다.

최초 generator에 화면 밖 rectangle의 음수 slice endpoint 오류가 있었다. Train 12/48, selection 5/16, test 12/48 roots가 영향을 받았다. 최초 코드와 결과를 보존하고 두 endpoint를 clamp하는 수정만 적용했다. Model, feature, grid, seed, 선택 기준은 유지했다. Rectangle의 크기가 random-number 소비량을 바꾸므로 이후 frame도 일부 달라진다. 이는 동일 seed의 구현 오류 수정 재실행이며 새로운 독립 실험이나 특정 pixel만 바꾼 ablation이 아니다.

| 방법 | 최초 F1, 오류 포함 | 수정 F1 |
| --- | ---: | ---: |
| Raw | 0.401242 | 0.400354 |
| EMA | 0.611289 | 0.610443 |
| Generic ridge fusion | 0.948943 | 0.951600 |
| 새 residual gate | 0.564465 | 0.565601 |

수정 후 candidate minus EMA는 -0.044842 F1, interval [-0.050293, -0.039031]이다. Candidate FN rate 0.441160은 raw 0.374634보다 높다. Raw 대비 F1이 높아졌어도 lane-recovery 개선으로 표현하지 않는다. 채택하지 않는 결론은 같다.

최초 수치는 의도한 generator의 유효 성과로 사용하지 않는다. 최초 자료는 `mapscale/initial_buggy_run/`, 수정본은 `mapscale/results/`, 전후 비교는 `BUG_CORRECTION_COMPARISON.json`에 있다. 독립 검수에서 1,344개 frame의 가림 면적과 720개 저장 confusion table을 확인했다.

## 4. PrePlan-RiskFM

관측한 1초 trajectory에 quadratic model을 맞추고, history로부터 추정한 velocity와 acceleration의 correction을 ridge로 학습했다. 이 단순한 single-mode 모델은 history에 보이지 않는 미래 maneuver를 복원하는 모델이 아니다. 원래 CV/CA, full-history quadratic, 기존 v0.3 ridge와 함께 비교했다.

Development가 선택한 가장 강한 control은 quadratic-history였다. 같은 관측 및 mask에서 8초까지의 valid-timestamp ADE는 2.141592 m에서 2.066033 m로 0.075559 m, 3.53% 감소했다. Candidate minus control의 descriptive interval은 [-0.109766, -0.043435] m다. 이는 새 합성 scene 256개에 대한 결과이며 실제 WOMD/P77 성과가 아니다.

| 항목 | 새 constant envelope | 새 adaptive envelope |
| --- | ---: | ---: |
| 8초 scene-simultaneous coverage | 85.87% | 87.30% |
| 8초 mean radius | 13.29021 m | 13.34790 m |
| 목표 coverage | 90% | 90% |

8초 simultaneous coverage는 모든 agent의 future가 완전한 210 scenes에 한정한다. 나머지 46개를 성공으로 계산하지 않는다. ADE는 valid timestamp를 사용하며, FDE는 요청한 exact endpoint가 유효할 때만 계산한다. Coverage는 한 scene의 모든 agent와 모든 시점을 함께 포함하는 조건이며 agent별 coverage 또는 collision safety와 다르다.

Adaptive envelope의 toy progress 차이는 quadratic baseline 대비 +0.015625 m, interval [-0.210938, 0.250000] m다. 확실한 decision 개선은 없다. 후보의 point forecast branch는 유지하지만 calibration과 safety 관련 성과로 확대하지 않는다.

근거: `preplan/results/results.json`, `frozen_before_test.json`, `audit.json`, raw scene/track/planning rows. Raw metric scene rows 18,432개와 aggregate가 일치했다.

## 재현과 파일 구성

실행 환경은 Python 3.12.14와 CPU다. 사용한 package version은 `requirements.txt`, 실제 환경은 `RUNTIME.json`에 있다. Torch/GPU training은 수행하지 않았다.

전체 소프트웨어 검수:

```bash
python run_qa.py
```

각 프로젝트의 재현 명령과 정확한 제한은 해당 README에 있다. PC, TwinResolve, PrePlan에는 필요한 원본 source subset을 포함했다. MAPSCALE 합성 실험은 외부 download가 필요 없다. 재현 실행은 새로운 output directory를 사용하며 같은 seed의 재실행을 새 독립 근거로 계산하지 않는다.

`GAP_STATUS_KO.md`는 JD와 연결되는 추가 증거와 남은 작업을 정리한다. `SOURCES.md`는 supplied evidence와 primary methodology reference를 구분한다. `verification/FINAL_QA_KO.md`는 최종 검수와 최초/수정본의 위치를 설명한다.

원래 source archive 7개와 v0.1 manifest의 파일 62개는 hash가 그대로 유지됐다. 이번 artifact는 별도 개발본이며 원래 연구 성과를 대체하지 않는다.
