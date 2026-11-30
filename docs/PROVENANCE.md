# Provenance and verification records

## Project identity

The current project title is Physics-Guided Learning and Decision Systems, with the subtitle Physical Modeling, Counterfactual Prediction, and Risk-Aware Decision-Making. The current repository is [ReviveCoding/physics-guided-learning-decisions](https://github.com/ReviveCoding/physics-guided-learning-decisions).

Earlier releases were published under the name WorldMechanics. Original archive filenames, frozen study identifiers, base-payload filenames and historical receipts retain that name to preserve their source identities and hashes. The current name does not change the scientific code, models, recorded results or conclusions.

## Scientific source

The v0.16 study was prepared from the original scientific source ZIP with this SHA-256:

```text
fa737831e43c116c06ceff6c97a59a988b44be6e932c029ccbdf2b1a1d7fa224
```

That digest identifies the original source archive. A repository snapshot or newly packaged release has different archive bytes and must be verified against its own published digest. The source archive digest must not be used as the expected hash of a repackaged release.

The release retains the source study's scientific evaluation arrays and fitted-model files. Documentation and packaging are prepared for the repository, so the current [study file manifest](../study/CONTENTS_SHA256.json) describes the released tree. The inherited dependency hashes in [INPUT_SHA256.json](../study/INPUT_SHA256.json) continue to identify the original archives expected by the full regeneration runner.

## Three evidence layers

| Layer | Contents | Interpretation |
|---|---|---|
| Earlier project evidence | Historical design and result documents from v0.01 to v0.15, including summaries of original research | Establishes the development history and the evidence available when v0.16 was designed. Reading those records does not reproduce every original experiment. |
| v0.16 experimental evidence | Separate fit, development, calibration, and confirmation roles; fixed checkpoints; saved model and evaluation artifacts | Supports the branch-specific simulator conclusions and recorded promotion decisions. |
| Release validation | File-integrity and saved-data checks run on the released revision | Tests the released package and its recorded calculations. It does not establish a new complete training run or new scientific generalization. |

The original project lineages include field and public-data experiments. The additional v0.16 samples are generated synthetically. Statements about original research and statements about the new simulator experiments should retain their respective datasets, controls, dates, and limitations.

## Recorded study receipts

| Record | Recorded outcome |
|---|---|
| [Independent audit](../study/results/v16_audit.json) | 223 checks passed; no failures recorded. |
| [Inherited baseline replay](../study/results/baseline_replay/INTEGRATED_QA.json) | 47 checks passed, including byte-level preservation of 1,068 v0.14 files. |
| [Full replay comparison](../study/results/full_replay.json) | 11 result JSON files and 2,631 arrays in 327 evaluation files matched; no mismatches recorded. |

These receipts are retained as records of the original study runs. Their presence is not evidence that a new release workflow reran the full experiment. A current validation record should identify its revision, environment, and executed commands separately.

The current verification entry point is `tools/verify_evidence.py`. It writes a separate receipt, reruns the saved-data audit in a temporary directory, and checks that the packaged study remains unchanged. See [CI.md](CI.md) for the executed checks and their precise limits.

## Reproduction inputs

Complete experiment regeneration requires the 15 original dependency archives identified by [INPUT_SHA256.json](../study/INPUT_SHA256.json). The archives must be supplied locally and must pass the restoration code's expected-hash checks. The repository's historical documentation is not a replacement for those archives. The repository does not redistribute the complete set of original report PDFs or all inherited source archives.

See [PORTABILITY.md](PORTABILITY.md) for the separately supplied v0.16.0 offline backup, its recovery commands, and the recorded restoration scope. That package pins its own source commit; later repository releases do not update it. See [REPRODUCIBILITY.md](REPRODUCIBILITY.md) for file validation, saved-data auditing, and full regeneration commands. See [RESULTS.md](RESULTS.md) for quantitative claims and their direct evidence paths.
