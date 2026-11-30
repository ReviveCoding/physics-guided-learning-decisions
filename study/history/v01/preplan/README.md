# PrePlan-RiskFM: dynamics and decision audit extension

Status: additive implementation with CPU software validation. New learned-model efficacy, fresh real-data evaluation, original P77 reproduction, and Waymax execution are NOT VERIFIED.

This directory contains the first implemented extension stage. It preserves both recovered archives. It does not replace the established research baseline or convert a synthetic integration check into new research evidence.

## What is implemented

- Exact physical-horizon trajectory auditing at 1, 3, 5 and 8 seconds, with explicit future masks and endpoint counts. An invalid 8-second endpoint does not become a 7-second FDE.
- Separate pointwise radial-envelope coverage and full-trajectory coverage. Incomplete trajectories cannot count as fully covered.
- Paired comparison with equal scenario weighting. The aggregation order is model seeds, windows within each agent, agents within each scenario, then scenarios. The bootstrap resamples whole scenarios. Repeated seeds or overlapping windows do not increase the independent-scenario count.
- Agent-type and scenario-type diagnostics with family-adjusted descriptive intervals. The provided intervals do not account for prior adaptive research or unknown correlations between different scenarios.
- A GT-free candidate selector. Its input API contains predicted agent trajectories and predicted uncertainty only. Outcome scoring is a separate API. Missing predictions stop selection; missing outcome data cannot establish absence of overlap.
- An exact arc-length kinematic-bicycle step under piecewise constant acceleration and steering, including within-step stopping. This addresses the physically important distinction between zero speed and negative travel after braking.
- A controlled replay/reactive toy check. A hand-written following rule reacts only to the current ego state. Logged replay keeps other-agent trajectories fixed. This is a simulator instrumentation check, not a learned dynamics model.
- A read-only integration adapter for the recovered v0.3 foundation generator and its existing CV/CA implementations.

## Source identities

Two different archives were recovered and inspected:

| Archive | Verified identity | Use in this extension |
| --- | --- | --- |
| preplan-riskfm-research-foundation-v0.3.zip | Its README explicitly describes an independently implemented research foundation, not original P77 | Existing synthetic generator and CV/CA APIs used for an integration check |
| preplan_riskfm_v4_optimized.zip | Its README describes an offline synthetic/WOMD-style planning benchmark | Inspected for methods and claim boundaries; not overwritten or fully rerun |

Neither archive establishes recovery of the original `preplan_riskfm_specialty_prunable_project_light.zip` used for the historical P77 result. The historical 22.17% minADE and 19.77% minFDE improvements remain historical, separate evidence. This extension does not reproduce or modify those claims. Exact inspected paths and SHA-256 values are in `SOURCE_AUDIT.json`.

## Run the implementation

Requirements: Python 3.10 or later and NumPy. No GPU, PyTorch, or network access is required for these checks.

```bash
python3 -m unittest -v test_preplan_extension.py
```

To repeat the integration check against the recovered foundation source:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 preplan_extension.py demo \
  --foundation-root /path/to/preplan-riskfm-research-foundation \
  --out results/foundation_integration_check.json
```

The run generates 12 toy scenarios, 36 tracks, two existing deterministic predictors, and 288 horizon metric rows. It performs no training. Its output is labeled `SOFTWARE_INTEGRATION_CHECK_ONLY`. These data do not measure performance on ETH/UCY, WOMD, or real road traffic.

For saved predictions from a future experiment:

```bash
python3 preplan_extension.py evaluate \
  --input /path/to/frozen_predictions.json \
  --out /path/to/audit.json
```

Input top level contains `records`, `candidate`, `baseline`, optional `horizons_s`, `metric`, `margin`, and `lower_is_better`. Each record contains:

| Field | Required meaning |
| --- | --- |
| scenario_id | The independent simulation or recording context; use the same ID for all its variants |
| agent_id, window_id | Agent and prediction-origin identities within that scenario |
| seed, model | Training seed and predictor name; every case needs the same paired seed set |
| agent_type, scenario_type | Frozen evaluation slices |
| source | Exact dataset/generator source; separate different sources |
| evaluation_mode | `open_loop_forecast` for this metric API |
| times_s | Positive, strictly increasing forecast offsets; requested horizons must appear exactly |
| predicted_xy | One predicted trajectory, shape T by 2, in meters |
| target_xy | Evaluation-only ground truth, shape T by 2 |
| future_valid | Explicit Boolean mask of length T; never infer validity from coordinate zero |
| radius_m | Optional predicted/frozen radial envelope, one nonnegative radius per timestamp |

The metric API accepts one mode per model. It intentionally does not label its ADE/FDE as official WOMD minADE/minFDE. It evaluates every supplied timestamp through each horizon; supply the same time grid to every model. If official metrics are needed, run the official evaluator independently and preserve its definitions.

## Experimental extension sequence

1. Freeze the actual model, prediction export, dataset roles, and historical exposure list. Recover the original P77 source before any claim of direct P77 improvement.
2. Audit prediction error and interval coverage at each horizon, by pedestrian/cyclist/vehicle and motion condition. Preserve the existing CV comparator; add stronger predictors only with matched observations and tuning budgets.
3. Use training/development diagnostics to select a repair or gate. Freeze its thresholds before scoring a new set of independent scenarios. Compare the repair with a generic capacity-matched correction and an output-error-based selection policy.
4. Hold the candidate action set fixed while testing whether prediction or uncertainty changes improve the decision tradeoff. Evaluate progress alongside overlap and false-greenlight proxies. Wider envelopes cannot earn a success claim solely by forcing universal stopping.
5. Run separate rollout conditions: logged other-agent replay, specified reactive simulation, and any later real-world observations. A response in reactive simulation is conditional on that simulator. Replay cannot establish how real road users respond to changed ego behavior.
6. Only after actual training and held-out evaluation, record any demonstrated improvement. New scores, success rates, or world-model claims are not supported by the present software tests.

The machine-readable protocol in `EXPERIMENT_PROTOCOL.json` records what remains open. It is a development draft, not a retrospectively claimed preregistration.

## Deliberate limits

The implemented dynamics use known state and a hand-written equation. They do not show a neural model learning physical state. Circle overlap is a geometric proxy, not a physical crash definition. The uncertainty evaluator measures coverage supplied to it; it does not fit intervals or guarantee nominal coverage. The comparison tool requires independent scenario IDs from the caller and cannot prove that two external recordings are independent.

Success in this stage means the software correctly separates data roles, measurements, and claims. Closing the research gap still requires the prospective model and dataset experiments in the protocol.
