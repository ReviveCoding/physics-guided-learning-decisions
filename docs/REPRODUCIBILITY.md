# Reproducibility

The v0.16 research checkpoint supports three distinct operations: verifying packaged files, recomputing results from saved evaluation data, and regenerating the experiments from inherited source archives. Completing one operation does not imply that the others have been completed.

The commands below use Bash on Linux or WSL2, from the repository root. Use [PORTABILITY.md](PORTABILITY.md) to recover the current source overlay with the separately supplied v0.16.0 offline payload. The [CI guide](CI.md) defines the lightweight verification scope. The installed-environment commands use a package index; the recovered-workspace commands below use the included interpreter and packages without network access.

## 1. Verify the packaged study

Run from the repository root with Python 3.11 or later. This command uses only the Python standard library.

```bash
python3 study/code/verify_bundle.py
```

The verifier checks each member listed in [CONTENTS_SHA256.json](../study/CONTENTS_SHA256.json). The manifest describes the packaged study, including its documentation. A hash match confirms file identity against that manifest; it is not a test of the scientific conclusion.

## 2. Recompute the saved-data audit

The release verification command uses Python 3.12 and the lightweight dependency set. It verifies the manifest's complete coverage, parses JSON and NPZ evidence, checks Python syntax, and reruns the 223-check audit on a temporary copy:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-ci.txt
python tools/verify_evidence.py --study-dir study --report build/verification.json
```

The verifier preserves the original study and writes the current validation receipt to `build/verification.json`. It checks the regenerated audit against the saved receipt and the regenerated diagnostics against their recorded values. The source tree is checked again after execution. See [CI.md](CI.md) for exact comparison tolerances and workflow behavior.

The underlying audit can also be run directly. It recomputes metrics and consistency checks from saved predictions and decisions without fitting or loading the inherited experiment models. It writes `results/v16_audit.json` and `results/diagnostics.json`, so use a copy to preserve the packaged evidence:

```bash
PROJECT_AUDIT_DIR=$(mktemp -d "${TMPDIR:-/tmp}/physics-guided-v016-audit.XXXXXX")
cp -a study "$PROJECT_AUDIT_DIR/study"
python "$PROJECT_AUDIT_DIR/study/code/audit.py"
```

The unique temporary directory keeps each direct audit separate. The audit dependencies are NumPy, SciPy, and threadpoolctl. The original audit receipt records 223 passed checks and no failures. A newly completed run should be reported separately with its own environment and revision. Source: [audit implementation](../study/code/audit.py), [saved receipt](../study/results/v16_audit.json).

## Offline verification in a recovered workspace

After `restore_latest.sh` completes, use the workspace launcher with the recovered current repository. It resolves the included runtime relative to the workspace and keeps the original archive files intact:

```bash
PROJECT_WORKSPACE="$HOME/physics-guided-learning-decisions-work"
cd "$PROJECT_WORKSPACE/repository"
bash "$PROJECT_WORKSPACE/run-python.sh" tools/verify_evidence.py \
  --study-dir study --report build/verification.json
bash "$PROJECT_WORKSPACE/run-python.sh" tools/verify_publication.py \
  --repo-dir . --report build/publication.json
```

These commands use the packaged Python 3.12.14 environment. They do not require `pip install`, a system Python installation, or a package-index connection. Recovery already runs both checks and stores its receipts under the workspace's `receipts/`; the commands above are available for verification during continued work. Use the launcher for project Python commands, and keep new outputs outside the frozen `study/` tree.

## 3. Regenerate the complete experiment

Full regeneration requires 15 original dependency archives containing inherited generators, source trees, models, and earlier experiment packages. These original archives are supplied separately from the GitHub repository. The expected archive hashes are recorded in [INPUT_SHA256.json](../study/INPUT_SHA256.json); the restoration logic is in [restore.py](../study/code/restore.py). The [portability guide](PORTABILITY.md) covers verifying the complete transfer before a new run.

Keep the original archives below one parent directory. The v0.14 Core and PrePlan archives must be in the same subdirectory. Use the Python 3.12 environment created above and supply a new or empty output directory outside `study/` so the frozen evidence remains intact:

```bash
python -m pip install -r study/requirements.txt
python study/code/reproduce.py /path/to/original_archives /path/to/new_run
```

The runner verifies archive hashes, restores the inherited baseline, repeats v0.15 verification, trains and evaluates the new branches, executes the MAPSCALE follow-up, and audits the newly saved data. It writes logs and results under the new run directory. The paths in this command are user-selected directories, not files included in the repository. Full regeneration is possible only when all required original archives are available and pass their hash checks.

After a complete regeneration, compare its recorded outputs with the packaged study:

```bash
python study/code/compare_runs.py study /path/to/new_run /path/to/replay_comparison.json
```

The comparison covers the selected result JSON files and evaluation arrays implemented in [compare_runs.py](../study/code/compare_runs.py). The original [full replay receipt](../study/results/full_replay.json) records 11 JSON files, 327 array files, and 2,631 arrays with no mismatches. It is a historical receipt, not evidence that the release CI has regenerated those results.

### Full regeneration with the offline runtime

The recovered workspace also supplies the 15 required historical archives under `payload/originals/`. To perform a new complete experiment, choose a new run directory and use the same launcher:

```bash
PROJECT_WORKSPACE="$HOME/physics-guided-learning-decisions-work"
PROJECT_RUN="$PROJECT_WORKSPACE/runs/reproduction-001"
cd "$PROJECT_WORKSPACE/repository"
bash "$PROJECT_WORKSPACE/run-python.sh" study/code/reproduce.py \
  "$PROJECT_WORKSPACE/payload/originals" "$PROJECT_RUN"
bash "$PROJECT_WORKSPACE/run-python.sh" study/code/compare_runs.py \
  study "$PROJECT_RUN" "$PROJECT_WORKSPACE/runs/reproduction-001-comparison.json"
```

These commands start new training and evaluation work. They are separate from the completed historical replay and from the archive, runtime, saved-data and publication checks performed during recovery. Use a fresh output directory for each complete run and retain its logs and comparison receipt.

## Recorded environment

| Component | Recorded version or requirement |
|---|---|
| Operating system | Linux x86_64 |
| Python | 3.12.14 |
| NumPy | 2.3.5 |
| SciPy | 1.17.0 |
| scikit-learn | 1.8.0 |
| joblib | 1.5.3 |
| threadpoolctl | 3.6.0 |
| pandas | 2.2.3 |
| matplotlib | 3.10.8 |
| Pillow | 13.0.0 |

The exact package list is in [requirements.txt](../study/requirements.txt). TwinResolve uses an inherited Linux x86_64 `dispatch.so` with `GLIBC_2.29` symbol requirements. Use a prepared glibc-based Linux x86_64 environment or WSL2 distribution with glibc 2.29 or later and a native Linux filesystem. The recorded portable restoration used Ubuntu 22.04 under WSL2; that record does not establish compatibility with every distribution. `WM_MAP_WORKERS` controls MAPSCALE concurrency and `WM_WORKERS` controls TwinResolve concurrency. Neither setting changes the intended evaluation unit.

## What the checks establish

| Check | What it establishes | What it does not establish |
|---|---|---|
| File manifest | Packaged members match their expected hashes. | Correct calculations or complete dependency availability. |
| Saved-data audit | Recorded arrays satisfy the implemented metric and consistency checks. | Fresh data generation or model retraining. |
| Baseline replay | The inherited verification completed and checked preserved v0.14 files. | Generalization of new policies. |
| Full replay comparison | Selected results and evaluation arrays matched across recorded complete runs. | Independent implementation, new checkpoints, or field validation. |

Each experimental role uses a separate seed namespace. Historical roots used for fitting or experiment design are excluded from the new confirmation evidence. Repeated views, counterfactual commands, checkpoints, and future draws remain attached to their generator root for paired analysis. See the [primary protocol](../study/PROTOCOL.md) and [follow-up protocol](../study/MAPSCALE_FOLLOWUP_PROTOCOL.md) for branch-specific criteria.
