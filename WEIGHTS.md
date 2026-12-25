# Fitted models for the five v0.16 experiments

The seven fitted bundles cover MAPSCALE, TwinResolve, two physical intervention experiments and three PrePlan replicas. The experiment retained the existing baselines under its confirmation criteria.

[study-models.zip](https://github.com/ReviveCoding/physics-guided-learning-decisions/releases/download/weights-study-v0.16/study-models.zip) · [SHA256SUMS](https://github.com/ReviveCoding/physics-guided-learning-decisions/releases/download/weights-study-v0.16/SHA256SUMS)

From the download directory, run `sha256sum --ignore-missing -c SHA256SUMS` on Linux to check the files you downloaded.

## Reproduce the saved predictions

Use an LF checkout and Python 3.12 with the versions in [the study requirements](study/requirements.txt). Keep the downloaded ZIP in the repository root. Joblib deserialization can execute code. Only load the trusted release with its original repository manifest. The scorer verifies every model against [the v0.16 file digests](study/CONTENTS_SHA256.json) before loading any estimator.

```bash
python -m pip install -r study/requirements.txt
python study/code/verify_bundle.py
python tools/infer_study.py --weights study-models.zip
python tools/verify_evidence.py --study-dir study --report build/verification.json
```

The scorer evaluates the pair and extra selectors on 1,120 confirmation rows for MAPSCALE and 1,120 rows for the follow-up. It compares the selected F1 values with the archived arrays and checks the follow-up fallback. For TwinResolve it reconstructs the pooled design and verifies 1,728 actions across six allocation and feature configurations.

The native branch checks 512 switches using archived scores. PrePlan checks 1,536 actions for each of three replicas from the stored scores and calibration cutoffs. The output gates run on synthetic features. Rebuilding the original feature matrices for these three experiments requires the [inherited sources](docs/REPRODUCIBILITY.md). The evidence audit independently checks the performance summaries from the saved study arrays.

## Score an encoded batch

Supply an NPZ file with a numeric array named `x` in the original feature order. Use a new output path. These two examples run with the files in the checkout.

```bash
python tools/infer_study.py --branch twin --input study/results/twin/confirmation_bank.npz --output twin-actions.npz
python tools/infer_study.py --branch mapscale --input study/results/mapscale/rows/confirmation_000.npz --output map-actions.npz
```

| Branch | Input shape | Output |
|---|---|---|
| [mapscale](study/code/mapscale.py) | N × 78 | Pair and extra mask indices. A value of −1 delegates to the original Full19 selector and 31 selects the raw mask. |
| [twin](study/code/twin.py) | 3 × N × 36 | One action per checkpoint and observation for each fit. Codes 0, 1 and 2 mean no query, teacher and on-cost. |
| [native](study/code/native.py) | N × 78 | Estimated advantage and the switch to the protected output. |
| [output](study/code/output.py) | N × 16 | Four Boolean masks selecting the full prediction over the raw prediction. |
| [preplan0, preplan1, preplan2](study/code/preplan.py) | N × 339 | Estimated seventh percentile of the margin for the adjacent action. |

The two 78-column designs use different variables. The linked feature builders define their order. The scripts read the original decision settings from the checkout. The model archive includes no evaluation rows or simulated histories.
