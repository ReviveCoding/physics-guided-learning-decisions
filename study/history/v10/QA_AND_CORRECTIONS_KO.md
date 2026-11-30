# v0.10 독립 QA와 교정 기록

## 판정의 의미

검수 PASS는 구현, 원시 자료, 계산 결과, 동결 규칙과 보고가 일치한다는 판단이다. 각 연구의 성능 채택 여부와 별개다. 확인되지 않은 현실 일반화, 신규 알고리즘의 참신성, production latency 또는 population risk 보장은 PASS로 처리하지 않는다.

기존 v0.8/v0.9 파일의 기준 snapshot은 `verification/FROZEN_BASELINE_SHA256.json`이다. 최종 전체 비교는 PASS다. v0.8의1,452개와 v0.9의571개, 총2,023개 파일이 모두 byte-identical이며 추가·삭제·변경은0개다. 근거는 `verification/FINAL_BASELINE_AUDIT.json`이다. 연구별 source/model freeze와 package manifest를 별도로 보존한다.

## 1. Physical-Causal

별도 read-only 검수는29개 검사에 모두 통과했다. 과학 source·모델을 다시 fit하거나 fresh roots를 만들지 않았다.

| 검사 | 확인한 범위 | 결과 |
|---|---|---|
| 고정 방향과 공통 alpha | 30개 profiles, 각57개 alpha, 기존8개 node 포함 | PASS |
| Discovery forward replay | 저장 hidden/source와 frozen 방향으로 전체 profile 재계산 | PASS |
| Native 원시 결과 | 144개 metric 배열과48개 gate endpoints | PASS |
| Alpha0와 noop | configured의 alpha0 checkpoint에서 정확히 동일 | PASS |
| External 관측 feature | 286,720개 feature 값, scaler의 training-only 적합 | PASS |
| Supervised harm target | positive3/2,560 history labels, truth를 inference에 사용하지 않음 | PASS |
| Fallback | 각 history의 네 command vector 전체 교체 | PASS |
| External intervals | 16개 평균·cell·tail interval 재계산 | PASS |
| 동결과 역할 | code/model hash, selection/calibration/confirmation 순서, source overlap0 | PASS |

독립 재계산 최대 오차는8.881784197001252e−16이다. Factual configured-refined의 최소 gate PASS, 강화된 방향/guarded 비교 FAIL, external NO_GO가 원시 결과와 일치한다.

Factual의 alpha `[0,0.225,0]`은 세 checkpoint 전체에서 nonzero intervention 성공을 뜻하지 않는다. Harm26→26, avoidance7→5라는 external 진단도 보존했다. 평균 gate가 통과했다는 이유로 tail 실패를 삭제하지 않았다.

근거: `physical_causal/QA.json`, `verification/PEER_PHYSICAL.json`.

## 2. MAPSCALE

별도20개 검사에 모두 통과했다. 새 roots 생성과 fit은 없었다.

| 검사 | 확인한 범위 | 결과 |
|---|---|---|
| 데이터 역할 | fresh220 roots,880 condition views, 과거 seed overlap0 | PASS |
| 원시 출력 | 8,800 policy masks와 실제 F1 재계산 | PASS |
| Matching 및 selector | cheap photometric costs와 frozen selector prediction 재계산 | PASS |
| Oracle 적합성 | 후보 소속 및 whole-root count certificate | PASS |
| 사전 학습 gate | coherent switching positive13<20, 신규 fit0, region STOP | PASS |
| Main test interval | test80 roots의 paired descriptive interval 직접 재현 | PASS |
| Challenge | raw-probability baseline을 포함한 비교 유지 | PASS |
| 비용 | 저장720 timings와 matched ratios 재집계, 추가200 mask shortcut replay | PASS |

Metric·photometric cost·selector의 최대 오차는0이다. Exact oracle count certificate의 own QA 잔차는 약4.55e−13이다.

개선된 repair를 비최적화된 original에만 비교하지 않았다. Original lazy13.11ms와 repair lazy29.75ms, repair eager41.13ms, frozen full bank254.21ms를 구분한다. Timing은 공유 host의 기술통계다.

근거: `mapscale/independent_QA.json`, `mapscale/supplemental_QA.json`, `verification/PEER_MAPSCALE.json`.

## 3. PrePlan

Own verifier는15개 evaluation roles,282개 saved prediction 배열,6개 finite group effects를 재계산했다. 별도 peer는22개 검사,24,576 seed checks,96 weight conditions,264개 prediction 배열,15개 own-q/actions,30개 candidate intervals를 확인했다. 두 검수에서 추가 fit과 fresh root 생성은0이며 peer 최대 오차는0이다.

| 검사 | 결과와 범위 |
|---|---|
| H/T1/T2/T3 역할 분리 | PASS |
| 실제 held-label poisoning | PASS, 각 replica의 한 H fold만 실제 pilot/g 재학습; 모든4 folds를 poison fit했다고 주장하지 않음 |
| Weight 평균·범위·controls | PASS |
| 실제 reweight→refit→own calibration→hard action | PASS |
| Center/q 기여의 합계 항등식 | PASS |
| 개발 선택과 외부 확인 분리 | PASS |
| 기존6개 comparator·0.05m practical margin | PASS |
| Original12-family와 expanded22-family 구분 | PASS |
| 신규 unsafe0과 population nonincrease 구분 | PASS |
| 후보의 최종 성능 채택 | NO ADVANCE, 세 확인 반복 모두 기준 미달 |

실행 비용168회 HGB fit은 일반 학습·진단156회와 runner 내부 poison 검수12회를 합한 수다. 검수12회를 다시 더하지 않는다. 개발90회는 replica당 기존 crossfit8, 최종 head20, poison2의 세 반복이다. 확인78회는 각각8+16+2의 세 반복이다.

새 학습 및 calibration 자료는 반복별로 독립이지만 기반 forecaster, node, geometry, source generator는 공유한다. 전체 시스템 학습 불확실성을 포괄한다고 주장하지 않는다.

근거: `preplan/QA.json`, `verification/PEER_PREPLAN.json`, `preplan/results.json`.

## 4. TwinResolve

실행 전 peer는21개 검사와3개 무결성 보강을 확인했다. Compiled binary, 기존6개 model hash, cached root provenance 검사는 최종 freeze 전에 적용했다. Final preflight는 PASS다.

실행 후 peer 최종 상태는 PASS다. 448 roots, historical416 roots와의 feature-hash overlap0,132,480개 seed-root-policy 결정,48개 bootstrap contrasts를 독립 검수했다. 저장된 native simulator는 ID/OOD 각2개 대표 roots의 original/future32 means를 재계산했고 최대 오차0이었다. 전체 metric 및 contrast 재계산 오차도0, training gain target 재계산 최대 오차는2.3647750424515834e−14다. Native 전체 trajectory를448개 모두 재생한 것으로 주장하지 않는다. 근거는 `verification/PEER_TWIN.json`이다.

검수 대상은 role/seed/root 독립성, 원본 calibration/source hash, 저장 future fleet 재생, signed G/Q labels,23개 policy의 raw objective, cQ/8, query/action budget, hidden-view poisoning, c0 matched/net equality, development freeze,48개 primary paired contrasts다. Three fixed checkpoint는 각 root 내부에서 평균하며 independent root count를 세 배로 계산하지 않는다. 32 future draws도 독립 history 표본을 늘리는 용도로 사용하지 않는다.

### 실행 세션 종료와 동일 checkpoint 재개

첫 실행은 마지막 OOD 비교 구간에서 session handle이 더 이상 존재하지 않아 끝까지 진행되지 않았다. 정확한 종료 원인은 NOT VERIFIED이며 저장 로그에 과학적 예외가 나타난 것은 아니다. 모든448 roots와 최종 Ridge60개, 전체108회 fit의 metadata 및 OOF gate 배열, OOD338/414개 policy blocks가 이미 저장되어 있었다.

원 로그와 재개 전1,637개 결과 파일의 byte hash·mtime을 보존한 다음 동일 frozen runner를 재개했다. 남은 비교를 완료한 뒤 기존1,637개 파일의 내용이 모두 같음을 확인했다. 새 source draw0, 추가 model fit0, threshold·method·protocol 변경0이다. 재개 구간은34.182617초이며 이를 전체 실험 시간으로 표시하지 않는다. 원 구간의 정확한 종료 시간이 없어 전체 elapsed는 NOT VERIFIED다.

근거: twinresolve/EXECUTION_INTERRUPTION.json, EXECUTION_COMPLETION.json, attempts/segment_01_interrupted/RUN_LOG.txt, RUN_SEGMENT_02_LOG.txt.

### 비용 정규화 설명 교정

실행 중 독립 source 검수에서 protocol의 짧은 표현인 panel8sessions가 실제 simulator 구조를 충분히 설명하지 못함을 확인했다. Panel에는8 decision contexts가 있고 각 context에는8 vehicles가 있다. Native simulator는 context 내부 gap/n 및 cost/n을 반환한다. J는 그8개 context objective의 평균이고 G는 그 합의 차이다.

c는 이 합 objective 단위의 가상 query penalty이며 J+cQ/8가 맞다. 실제 달러로 측정한 query 비용이나 physical fleet 전체의 총손실이라고 표현하지 않는다. 이 교정은 numerical contract, outcome estimator, cost grid, 선택 기준을 바꾸지 않았다. Frozen code/protocol은 보존하고 `COST_NORMALIZATION_CLARIFICATION.json`에 별도 기록했다. 통합 설계 문서의 최초본도 남겼다.

## 5. 발견한 구현 및 보고 문제

| 항목 | 최초 문제 | 적용한 교정 | 결과 접근 전후 |
|---|---|---|---|
| Physical preflight | 실제 과거 파일명과 다른 경로를 조회 | 실제 파일명으로 접근 | fresh draw/fit 이전 |
| MAPSCALE preflight | nested legacy import와 generic module 이름 충돌 | 고유 importlib module 이름 사용 | freeze 및 fresh draw/fit 이전 |
| PrePlan preflight | bool mask에 np.ptp를 사용할 때 발생할 수 있는 오류 | all-equal 상수 검사 | fresh draw/fit 이전 |
| Twin G-only gate | 사용하지 않는 Q prediction을 실행하면서 row count는1로 기록 | G prediction 후 즉시 반환 | freeze 및 fresh draw/fit 이전 |
| Twin 시간 요약 | median label에 mean 계산 사용 | 실제 np.median 계산 | freeze 및 fresh draw/fit 이전 |
| Twin 무결성 | runtime/model/cache 검증 범위 보완 필요 | binary6models 및 cached provenance 검사 | freeze 및 fresh draw/fit 이전 |
| MAPSCALE 최초 보고 | raw baseline 및 matched latency 맥락 불충분 | 설명만 보완, 원시 결과·정책·code 보존 | 실행 완료 후 |
| Twin 단위 설명 |8 contexts와 context 내부8 vehicles의 평균화가 생략됨 | 정규화 구조와 hypothetical c의 단위 명시 | 확인 실행 중, 계산 변경0 |
| 전달 README | 한 v0.10 archive로 표현 | Experiments와 MAPSCALE_RawData 두 archive 필요 명시 | 패키지 구성 확정 시 |
| MAPSCALE 통합 설계 설명 | coherent oracle을 root당 하나의 정책 선택으로 읽을 수 있는 표현 | pair별2개 후보 선택과 다섯 pair의 합산 F1 최적화로 명시 | 결과 보고 독립 검수 시, 계산 변경0 |
| Physical 통합 해석 | 비교의 불공정성과 원인 혼합을 해소했다는 넓은 표현 | 실제 공통57-alpha 비교 범위로 한정 | 결과 보고 독립 검수 시 |

최초 기록의 실제 범위는 `INITIAL_VERSIONS_KO.md`와 별도 Initial_Versions ZIP에서 확인한다. 기록되지 않은 과거 source 전체를 새로 만들어 원본이라고 하지 않았다.

## 6. 검증하지 못한 주장

| 주장 | 판정 |
|---|---|
| 고정 simulator·source를 넘어선 현실 효과 | NOT VERIFIED |
| 새로운 일반 알고리즘 또는 최초 방법이라는 novelty | NOT VERIFIED |
| Bootstrap family 전체의 정확한 finite-sample 보장 | NOT VERIFIED |
| 공유 host elapsed time의 production 재현성 | NOT VERIFIED |
| Physical causal subspace의 유일한 인과적 의미 | NOT VERIFIED |
| MAPSCALE의 실제 video motion 일반화 | NOT VERIFIED |
| PrePlan population relative-risk nonincrease | NOT VERIFIED |
| Twin의 실제 금전 비용 절감 | NOT VERIFIED |

근사 bootstrap interval, 관측된 신규 harm0, oracle upper bound, source seed overlap0은 서로 다른 증거다. 하나를 다른 보장의 대용으로 사용하지 않았다.


## 7. 최종 보고 검수

verification/REPORT_CONTENT_REVIEW.json의 최종 상태는 PASS다. 최초3개 프로젝트 수치와 Twin의 primary12행, target4행, 비용12행, development6행을 두 보고서에서 독립적으로 파싱해 원시 JSON과 대조했다. 모든 표시값이 일치했다. Oracle의 pair별 선택 단위, Physical 비교 범위, Twin의60개 보존 모델과48개 OOF models 미보존, CSV와 Python의 별도 hash 일치 설명을 교정했고 요청 사항은 모두 CLOSED다. 원시 결과와 과학 코드 변경은0이다.

전체 전달 파일의 bytes와 archive 내용 검증은 별도 Delivery_Integrity JSON에 기록한다. 보고서 최초본과 실제 교정은 REPORTING_CORRECTIONS.json 및 Initial_Versions ZIP에서 함께 확인할 수 있다.
