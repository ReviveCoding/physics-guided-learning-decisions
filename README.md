# Physics-Guided Learning and Decision Systems

Physical Modeling, Counterfactual Prediction, and Risk-Aware Decision-Making

[Technical report](docs/reports/Physics_Guided_Learning_and_Decision_Systems_Comprehensive_Technical_Report_EN.pdf) · [Resume brief](docs/reports/Physics_Guided_Learning_and_Decision_Systems_Resume_Brief_EN.pdf) · [Results](docs/RESULTS.md) · [Reproducibility](docs/REPRODUCIBILITY.md) · [Recovery guide](docs/PORTABILITY.md) · [Releases](https://github.com/ReviveCoding/physics-guided-learning-decisions/releases) · [CI runs](https://github.com/ReviveCoding/physics-guided-learning-decisions/actions/workflows/ci.yml)

Physics-Guided Learning and Decision Systems investigates how physical structure, causal interventions, and uncertainty estimates can improve predictions and decisions. It connects four research projects through explicit failure analysis, strong fixed controls, separate development and confirmation data, and executable checks of recorded evidence.

In the MAPSCALE follow-up, sparse selection raised ID8 F1 by 0.998 percentage points over the raw input and 0.219 points over full19. On two periodic out-of-distribution conditions, F1 fell 24.666 and 30.692 points below the raw baseline. [Comparison table](docs/RESULTS.md)

The v0.16.0 research checkpoint contains five primary experimental branches and a separate MAPSCALE follow-up. None of the five primary candidates met every criterion for replacing its baseline. The release preserves the improvements, failed criteria, fitted models, evaluation arrays, protocols, and reproducibility records needed to inspect that conclusion. The follow-up also did not qualify for replacement. See [results](docs/RESULTS.md) and the [release notes](RELEASE_NOTES.md).

## Fitted study models

The seven fitted bundles cover MAPSCALE, TwinResolve, two physical intervention experiments and three PrePlan replicas.

[study-models.zip](https://github.com/ReviveCoding/physics-guided-learning-decisions/releases/download/weights-study-v0.16/study-models.zip) · [Inference and evaluation](WEIGHTS.md) · [Release notes and checksums](https://github.com/ReviveCoding/physics-guided-learning-decisions/releases/tag/weights-study-v0.16)

## Research scope

| Project | Question | v0.16 implementation |
|---|---|---|
| Physical-Causal Interpretability | When does an intervention in a learned representation improve a physical counterfactual? | A native intervention branch compares hidden-state and output routing, with a learned guard for 32 A interventions. |
| Physical-Causal Interpretability | When should a physical correction be applied to a prediction? | An output branch predicts correction benefit, margin, added harm, and avoided harm using natural and enriched training sets. |
| MAPSCALE | Can observable mask evidence select a useful repair without damaging reliable predictions? | Pairwise and sparse candidate selectors compare raw masks, repair, and established selectors across normal, legacy, and periodic conditions. |
| PrePlan-RiskFM | Can a planner use a safe opportunity to take the next faster action? | A lower-tail margin model evaluates one-step action changes in three frozen replicas. |
| TwinResolve | When is additional information worth its acquisition cost? | Cost-difference models compare querying policies under equal allocated simulation budgets and shared future draws. |

The project history includes research using field and public datasets. The additional v0.16 experiments use synthetic generators and fixed inherited checkpoints. Their results support claims about those experimental settings. They do not establish performance on a new field deployment. The evaluation unit is an independent generator root; multiple conditions, interventions, checkpoints, or futures attached to a root are not independent samples. The governing criteria are in the [primary protocol](study/PROTOCOL.md) and [follow-up protocol](study/MAPSCALE_FOLLOWUP_PROTOCOL.md).

## Current findings

| Branch | Confirmation result | Reason the candidate was not promoted |
|---|---|---|
| PrePlan | 11 safe opportunities captured from 270 available opportunities; 2 newly unsafe changes across 3 replicas | Safety and progress requirements did not hold in every replica. |
| MAPSCALE | Sparse selector improved ID8 F1 by 0.998 percentage points versus raw and 0.219 points versus full19 | Two clean periodic OOD conditions lost 24.666 and 30.692 points versus raw. |
| Physical native | Learned guard reduced effect MAE from 1.770021 A to 1.725963 A | The 99% effect upper bound and simultaneous null-distortion upper bound both missed their criteria. |
| Physical output | Natural transition policy reduced response MAE from 2.049102 A to 2.005790 A; recorded tail events fell from 287 to 284 | Calibration failed a required risk condition, and confirmation response MAE remained worse than the stronger v0.12 control. |
| TwinResolve | Adaptive base20 policy had confirmation cost difference +0.001110 versus the preselected on_cost control | It failed the comparison and practical improvement criteria; all six new configurations had positive cost differences versus on_cost. |

Lower error and cost are better. MAPSCALE differences above are percentage points, not relative percentage changes. The MAPSCALE follow-up recovered raw performance in all four OOD views but still failed the legacy and full19 requirements. Complete denominators, controls, intervals, and evidence paths appear in [RESULTS.md](docs/RESULTS.md).

## Reports

| Document | Formats | Purpose |
|---|---|---|
| Comprehensive technical report | [PDF](docs/reports/Physics_Guided_Learning_and_Decision_Systems_Comprehensive_Technical_Report_EN.pdf), [Word](docs/reports/Physics_Guided_Learning_and_Decision_Systems_Comprehensive_Technical_Report_EN.docx), [Markdown](docs/reports/Physics_Guided_Learning_and_Decision_Systems_Comprehensive_Technical_Report_EN.md) | Problem definition, methods, implementation, experimental results, evidence scope and reproducibility. |
| Resume brief | [PDF](docs/reports/Physics_Guided_Learning_and_Decision_Systems_Resume_Brief_EN.pdf), [Word](docs/reports/Physics_Guided_Learning_and_Decision_Systems_Resume_Brief_EN.docx), [Markdown](docs/reports/Physics_Guided_Learning_and_Decision_Systems_Resume_Brief_EN.md) | Representative contribution statements, alternative resume bullets, Keywords and applied technical skills. |

### Version history for offline recovery

Release v0.16.3 adopts the current project title and subtitle across the repository, reports and recovery package. It retains the offline continuation workflow introduced in [v0.16.2](https://github.com/ReviveCoding/physics-guided-learning-decisions/releases/tag/v0.16.2) and the report content introduced in [v0.16.1](https://github.com/ReviveCoding/physics-guided-learning-decisions/releases/tag/v0.16.1). The scientific code, fitted models and recorded results retain their [v0.16.0](https://github.com/ReviveCoding/physics-guided-learning-decisions/releases/tag/v0.16.0) identities. Earlier releases used the name WorldMechanics; original archive names and hashes remain unchanged as [provenance](docs/PROVENANCE.md).

## Continue offline on another computer

Copy the complete `Physics-Guided-Learning-Decisions/portable` backup folder to the destination drive. Inside a prepared Linux x86_64 or WSL2 environment with glibc 2.29 or later, Bash 4 or later, Git, GNU core utilities and GNU tar with extended-attribute support, choose a new workspace on a native Linux filesystem:

```bash
bash /mnt/e/Physics-Guided-Learning-Decisions/portable/restore_latest.sh \
  "$HOME/physics-guided-learning-decisions-work"
```

Adjust the backup path to its actual mount. The recovery entry point uses `LATEST_CHECKPOINT.json` and `LATEST_SHA256SUMS.txt` to identify the current source overlay, restores the preserved base payload, and creates `repository/` on branch `continue/v0.16.3`. The included interpreter is available through the workspace's `run-python.sh`. Successful completion is recorded in `receipts/LATEST_RESTORE_VERIFICATION.json`; the current evidence and publication checks have separate receipts. Follow the [recovery guide](docs/PORTABILITY.md) for prerequisites, exact output paths and the distinction between current-code recovery and historical verification.

## Inspect the recorded evidence

The commands below use Bash on Linux or WSL2, from the repository root. An offline recovered workspace can use its included interpreter directly, as shown in [REPRODUCIBILITY.md](docs/REPRODUCIBILITY.md#offline-verification-in-a-recovered-workspace). The following setup uses an existing Python installation and a package index.

Verify the study files with Python 3.11 or later:

```bash
python3 study/code/verify_bundle.py
```

To run the release verification with Python 3.12, install the lightweight verification dependencies. The verifier checks manifest coverage, reads the structured evidence, and reruns the 223-check audit on a temporary copy.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-ci.txt
python tools/verify_evidence.py --study-dir study --report build/verification.json
python tools/verify_publication.py --repo-dir . --report build/publication.json
```

This validation preserves the packaged study. It does not retrain models or regenerate simulated histories. Full regeneration additionally requires 15 original dependency archives and a compatible Linux environment. See [CI.md](docs/CI.md) for the precise verification scope and [REPRODUCIBILITY.md](docs/REPRODUCIBILITY.md) for full regeneration commands and limits.

## Evidence and verification

| Recorded evidence | Result | Source |
|---|---|---|
| Independent v0.16 audit | 223 checks passed | [v16_audit.json](study/results/v16_audit.json) |
| Inherited baseline replay | 47 checks passed, including preservation of 1,068 v0.14 files | [INTEGRATED_QA.json](study/results/baseline_replay/INTEGRATED_QA.json) |
| Recorded full replay comparison | 11 result JSON files and 2,631 arrays in 327 evaluation files matched, with no recorded mismatches | [full_replay.json](study/results/full_replay.json) |

These are receipts from the recorded study. A release CI run verifies the checks it executes on its own revision; it does not by itself repeat the full experiment. Hash verification establishes that files match the release manifest, while the audit tests calculations and internal consistency. Neither replaces an independent replication of the research conclusions.

## Repository contents

| Path | Contents |
|---|---|
| `study/PROTOCOL.md` | Primary samples, controls, and promotion criteria |
| `study/MAPSCALE_FOLLOWUP_PROTOCOL.md` | Follow-up design specified after the primary MAPSCALE result |
| `study/code/` | Branch implementations, dependency restoration, full replay, comparison, and audit |
| `study/results/` | Fitted model bundles, recorded evaluation arrays, branch summaries, and verification receipts |
| `study/history/` | Earlier design and result documents from v0.01 through v0.15 |
| `study/INPUT_SHA256.json` | Expected hashes for inherited dependencies |
| `study/CONTENTS_SHA256.json` | File manifest for the packaged study |
| `docs/reports/` | English reports, figures, source-linked supporting material and publication checksums |
| `docs/RESULTS.md` | Quantitative results, failed criteria, limitations, and research directions |
| `docs/REPRODUCIBILITY.md` | Saved-data validation and full experiment regeneration |
| `docs/PORTABILITY.md` | Transfer verification, offline repository recovery, and setup on another computer |
| `docs/PROVENANCE.md` | Source archive identity and the distinction between study receipts and release validation |
| `tools/verify_evidence.py`, `tools/verify_publication.py`, `docs/CI.md` | Evidence and publication verification commands and their scope |
| `tools/restore_latest.sh`, `tools/restore_checkpoint.py` | Offline recovery of the current source overlay using the preserved base payload |

## Extending the work

The present evidence motivates targeted follow-ups: protect the few action changes that create new planning risk; make MAPSCALE preserve both legacy repair gains and OOD raw performance; address native-intervention tail concentration; improve correction response against the strongest control while retaining risk constraints; and distinguish value of information from simulation noise in TwinResolve. Each requires a new frozen protocol and independent confirmation data. These are proposed research directions, not demonstrated improvements.
