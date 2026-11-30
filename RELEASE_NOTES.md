# WorldMechanics v0.16.0

Research checkpoint dated 30 November 2026, covering experiments recorded on 29 November 2026.

## Release scope

This checkpoint brings together five experimental branches across four projects: Physical-Causal Interpretability, MAPSCALE, PrePlan-RiskFM, and TwinResolve. It includes the study protocols, branch code, fitted models, root-level evaluation arrays, result summaries, earlier research records, dependency hashes, and recorded verification receipts.

No primary candidate met every condition for replacing its baseline: 0 of 5 branches were promoted. The separate MAPSCALE follow-up also failed its full replacement criteria. Existing baselines are retained.

## Results

| Branch | Finding | Decision |
|---|---|---|
| PrePlan | The learned rule captured 11 of 270 safe opportunities and introduced 2 newly unsafe changes across three frozen replicas. | Retain the ordinary baseline; gains did not satisfy every replica's safety and headroom requirements. |
| MAPSCALE | Sparse selection gained 0.998 F1 percentage points over raw and 0.219 points over full19 on ID8, but lost 24.666 and 30.692 points on two clean periodic OOD views. | Retain the baseline; average ID gains did not satisfy OOD protection. |
| Physical native | Effect MAE improved by 0.044058 A, but the 99% effect upper bound was -0.016911 A and the null upper bound was 0.126239 A. | Retain the baseline; required bounds were below -0.02 A and at most 0.10 A, respectively. |
| Physical output | Response MAE improved by 0.043312 A versus raw, with 284 rather than 287 tail events in confirmation. | Retain the baseline; calibration failed and response MAE was 0.021366 A worse than v0.12. |
| TwinResolve | The primary adaptive base20 policy cost 0.001110 more than on_cost on confirmation; every new allocation and feature configuration had a positive cost difference. | Retain the constant control; neither statistical nor practical improvement was established. |
| MAPSCALE follow-up | A frozen historical raw fallback matched raw in all four OOD views. | No replacement; legacy preservation and the full19 lower-bound criterion still failed. |

See [RESULTS.md](docs/RESULTS.md) for denominators, intervals, units, controls, and source files. The v0.16 additions are simulator experiments with fixed inherited checkpoints; earlier field-data findings remain a separate evidence lineage.

## Reproducibility

The saved evaluation data can be checked without reconstructing the inherited models. The study contains a 223-check audit receipt, a 47-check baseline replay receipt, and a recorded full-replay comparison with 11 result JSON files and 2,631 arrays in 327 files matching exactly.

Those records describe the study runs. They are distinct from any validation performed by the current release CI. Full regeneration uses 15 additional original dependency archives, their recorded hashes, the pinned Python packages, and Linux x86_64. TwinResolve depends on an inherited Linux shared library. This checkpoint is not a self-contained training distribution.

Follow [REPRODUCIBILITY.md](docs/REPRODUCIBILITY.md) to verify the packaged files, recompute saved-data metrics, or regenerate the experiment when the original dependency archives are available.

The release verification command is `python tools/verify_evidence.py --study-dir study --report build/verification.json`, using `requirements-ci.txt`. It checks the current packaged evidence and reruns the saved-data audit on a temporary copy. Its complete scope is documented in [CI.md](docs/CI.md); it does not perform full model training.
