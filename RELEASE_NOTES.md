# Physics-Guided Learning and Decision Systems v0.16.3

Physical Modeling, Counterfactual Prediction, and Risk-Aware Decision-Making

Project identity and distribution release.

## What this release changes

1. Adopts the official project title and subtitle in the current repository, documentation, technical report and resume brief.
2. Updates current report filenames, file links and required-format verification while retaining their scientific content and source references.
3. Aligns the recovery manifest, current-source bundle, Git origin and `continue/v0.16.3` branch with `ReviveCoding/physics-guided-learning-decisions`. The canonical backup root is `E:\Physics-Guided-Learning-Decisions`.
4. Preserves the frozen scientific study, original archive identities and immutable v0.16.0 base payload.

## Research and provenance scope

This release changes the project identity and its distribution references. It introduces no new experiments, fitted models or performance claims. The study's v0.16.0 identities and the original source-archive hashes remain unchanged. The report titles and current filenames use the new name; historical source identifiers retain their original names where needed for provenance.

The current recovery manifest records the exact title, subtitle and source commit. Its separately hashed bundle is named `physics-guided-learning-decisions-v0.16.3.bundle` beneath the manifest-selected `overlays/` path. The preserved base payload keeps its original filename and checksum. See [PORTABILITY.md](docs/PORTABILITY.md) for recovery and [PROVENANCE.md](docs/PROVENANCE.md) for the historical identity boundary.

## Read and verify

Use the [technical report](docs/reports/Physics_Guided_Learning_and_Decision_Systems_Comprehensive_Technical_Report_EN.pdf), [resume brief](docs/reports/Physics_Guided_Learning_and_Decision_Systems_Resume_Brief_EN.pdf), [CI guide](docs/CI.md) and [offline continuation guide](docs/PORTABILITY.md). Verification still separates scientific saved-data checks, publication integrity, recovery-tool tests and actual restoration receipts.

## Earlier releases

The entries below describe releases published under the former project name WorldMechanics. Their release names and version-specific behavior are retained as historical records; current file links lead to the renamed publication files.

# WorldMechanics v0.16.2

Offline continuation and recovery release.

## What this release adds

1. A single `restore_latest.sh NEW_WORKSPACE` entry point for the separately supplied backup. It combines the preserved v0.16.0 payload with a manifest-pinned current-source Git bundle.
2. A current working repository on `continue/v0.16.2`, a launcher that locates the included Python runtime relative to its workspace, and separate restoration, evidence and publication receipts.
3. Explicit offline verification and full-regeneration commands, Linux system-library requirements, and a unique temporary directory for optional direct audits.
4. Focused recovery-safety checks and shell syntax checks alongside the existing evidence and publication verification workflow.

## Preserved research and reports

The study protocols, branch implementations, fitted models, saved arrays and historical original-archive identities retain their v0.16.0 content. The v0.16.1 technical report, resume brief and supporting publication files are retained. This release changes recovery tooling and its guidance; it does not add experimental results.

The existing base payload and its recorded verification remain pinned to v0.16.0. The current source bundle is distributed as a separate overlay under `overlays/`, with its exact commit and file identity in `LATEST_CHECKPOINT.json` and `LATEST_SHA256SUMS.txt`. See [PORTABILITY.md](docs/PORTABILITY.md) for the entry point, output paths and interpretation of the receipts.

## Read and verify

Repository CI runs the saved-data evidence check, publication packaging check, shell syntax checks and focused recovery-safety tests. An actual portable restore creates its own current-code receipts; CI safety tests do not substitute for that execution or for a separate physical-computer test. The [CI guide](docs/CI.md) gives the commands and scope, and [REPRODUCIBILITY.md](docs/REPRODUCIBILITY.md#offline-verification-in-a-recovered-workspace) shows how to use the included interpreter without a package index.

## Previous release

# WorldMechanics v0.16.1

Documentation and reproducibility release dated 30 November 2026.

## What this release adds

1. An English comprehensive technical report connecting the four original projects with their versioned methods, experiments, results and implementation evidence.
2. An English resume brief containing two representative statements, 18 additional contribution options, per-statement Keywords and 54 applied skills in nine categories.
3. Publication-ready PDF, Word and Markdown editions, scientific figures, supporting evidence references and a complete report-file SHA-256 manifest.
4. Recovery guidance aligned with the verified portable package, including its original archives, pinned Linux runtime and offline dependency wheels.
5. Automated checks for the report files and their local links alongside the existing saved-data research audit.

## Research checkpoint

The experimental code, protocols, fitted estimators and recorded arrays retain their v0.16.0 identities. The five primary branch decisions and separate MAPSCALE follow-up remain documented in [RESULTS.md](docs/RESULTS.md). This patch adds documentation and distribution tooling to that checkpoint.

## Read and verify

Start with the [comprehensive technical report](docs/reports/Physics_Guided_Learning_and_Decision_Systems_Comprehensive_Technical_Report_EN.pdf), [resume brief](docs/reports/Physics_Guided_Learning_and_Decision_Systems_Resume_Brief_EN.pdf), [reproducibility guide](docs/REPRODUCIBILITY.md) or [portable recovery guide](docs/PORTABILITY.md).

```bash
python -m pip install -r requirements-ci.txt
python tools/verify_evidence.py --study-dir study --report build/verification.json
python tools/verify_publication.py --repo-dir . --report build/publication.json
```

GitHub Actions executes both verification commands on the checked-out commit. The evidence verifier validates 506 study files and reruns the 223-check saved-data audit. The publication verifier checks report-file integrity, required document formats and local document links. Release assets include the source snapshot, reports, verification receipts and SHA-256 checksums.

The original research archives and portable runtime are distributed separately from the repository. See the recovery guide for their filenames, integrity checks and execution requirements.

## Previous release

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
