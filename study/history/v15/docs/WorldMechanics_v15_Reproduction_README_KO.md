# World Mechanics v0.15 재현 안내

## 포함 범위

`project_methods_v15/`에는 v0.15 source, fitted heads, role별 arrays, results JSON, 통합 report와 QA가 포함된다.

기존 frozen models와 generators는 v0.08–v0.14 dependency tree에서 참조한다. 새 package 하나만으로 과거 약 2.6 GB dependency를 대체하지 않는다.

## 요구 경로

작업 root에 다음 디렉터리가 필요하다.

- `frozen/project_methods_v08`
- `frozen/project_methods_v09`
- `frozen/project_methods_v10`
- `project_methods_v11`
- `project_methods_v12`
- `project_methods_v13`
- `project_methods_v14`
- `project_methods_v15`

## 저장 결과 검증

```bash
python project_methods_v15/verification/verify.py
```

Expected: `47 / 47 PASS`.

검증은 저장 결과를 다시 읽고 계산하며 새 독립 과학 실험이 아니다.

## 실험 source

- Physical: `project_methods_v15/physical_causal/run.py`
- MAPSCALE: `project_methods_v15/mapscale/run.py`
- PrePlan: `project_methods_v15/preplan/run.py`
- TwinResolve: `project_methods_v15/twinresolve/run.py`

기존 completed outputs를 덮어쓰지 않는다. 새 재현은 별도 copy와 namespace에서 수행한다. 동일 seed/namespace의 반복은 재현이며 새 independent experiment가 아니다.

## 환경

기존 v0.14 environment를 사용했다. CPU-only, numerical thread 1을 기본으로 했다. Twin exact planner는 container에서 fork pool이 완료되지 않아 sequential replay를 사용했다.

## 제한

- Native confirmation은 runtime-bounded 256-root diagnostic이다.
- MAPSCALE와 Twin은 작은 initial diagnostic 표본이다.
- PrePlan은 development 수준이며 confirmation으로 승격하지 않았다.
- 실제 장비, 고객 데이터, production latency와 algorithmic novelty는 검증하지 않았다.
