# TwinResolve: observable action-value learning v0.2

## Actual extension

Added 72 fitted histogram-gradient-boosting heads across three panel-bootstrap fits. For each available observation view, they estimate paired unmet-demand benefit and dollar-cost difference for no repair, H32, P32 and H32+P32 against H16+P16. The joint16 reference is exactly zero in both heads. A multiple-choice knapsack selects a panel's actions under the existing eight-block budget. The fifth action is therefore part of the learned action set, rather than just an evaluation reference.

Only archived historical support features enter inference. A fixed diagnostic policy chooses at most four additional observations from view-zero discrepancy features, and at most one observation per case. The action policy reads only its selected observation view. Hidden regime labels are not learner features. Future outcome arrays enter model fitting for train/calibration or downstream scoring, never the policy interface.

All new policies use the same observation rule. The original v1 and original same-info-joint policies are separately reproduced from their original saved observation plans. Their observation selection differs, so contrasts with original v1 are whole-policy contrasts rather than isolated action-head ablations.

## Frozen development choices

The archived splits contain 256 training panels, 32 calibration panels and 32 development panels, with eight cases per panel. Three fits use seeds 17, 43 and 97, resampling whole training panels. Five dollar-cost weights and four calibration-margin weights were declared before fitting. The calibration margin is the positive 75th percentile of gain overprediction. It is a heuristic margin, not a confidence interval or a guarantee of safe actions.

Selection minimizes development unmet demand subject to a mean cost increase of at most USD 0.02/session against same-view joint16. The development winner used cost weight 0 and margin weight 0. The data therefore did not support activating the proposed cost/risk penalties. Gain-only, cost-only and selected variants coincide in this run. No later result was used to change that choice.

Optimization blocks preserve the original action accounting. The original scalar head update also has a closed-form solution; eight blocks should not be described as measured wall-clock cost or a necessary computational limit. Query cost is counted in the query budget but is not included in the simulator electricity-cost metric.

## Results and decision

This run reuses historically exposed simulator roots. It generates no new confirmation cohort or new future fleets. The archived B array averages 32 pre-existing future fleets per support case, still on the same 64 OOD panels. It does not supply 32 times as many independent support panels. Confidence intervals are descriptive paired panel bootstraps after averaging the three fitted seeds.

On B, same-view all-joint16 unmet demand is 8.915590140 kWh/session; the new selected policy is 8.919072539. Candidate minus reference is +0.003482399 kWh/session, with a descriptive 95% interval of [-0.004143797, +0.011409317]. Candidate electricity cost increases USD 0.006401381/session. The interval does not establish a benefit. Against the original v1 policy, unmet demand increases 0.008712453 kWh/session, interval [0.000246654, 0.016589755], with different observation selection as noted above.

Decision: KEEP the existing research baseline. Do not promote this candidate or describe it as a new performance gain. The useful deliverable is the deployable-input action-learning implementation and evidence that this training/selection specification does not resolve the remaining policy gap.

## Reproduce

From this folder:

```bash
python3 -m unittest discover -s . -p 'test_*.py' -v
python3 action_learning.py --source source_reference/TwinResolve_v2 --out reproduced_run
python3 verify_results.py
```

The verifier checks the delivered results against archived original-policy panel rows and reconstructs all reported policy means. It reads `results/`, not `reproduced_run/`. The read-only source subset is copied byte-for-byte and checked by `source_reference/SOURCE_HASHES.json`. No simulator regeneration is claimed because the original calibration CSV is absent.

## Evidence and initial correction

`results/protocol_frozen.json` precedes model fitting. `results/development_selection.json` precedes evaluation-array loading. `results/plans_predictions_panel_metrics.npz` retains predictions, actions and panel outcomes. `results/results.json` contains all comparisons, budgets and seed effects.

The initial software audit used exact dictionary equality for floating-point means and failed at rounding precision. `results/initial_software_audit.txt` and `results/audit_correction.json` preserve that first version. The revised assertion compares the identical statistics to an absolute tolerance of 1e-14. It did not change any scientific result; training had not run yet.

## Next experiment

Preserve the new action set and observable-only contracts. Test a decision-loss-trained action-value model with grouped cross-fitting and a matched learned observation policy on newly generated support roots and independent future fleets. Freeze its decision loss, cost constraint and sample-size rule before those roots are produced. The current regression heads do not implement SPO or SPO+.

The motivation to assess downstream decisions rather than prediction error alone is consistent with Elmachtoub and Grigas, Smart Predict, then Optimize, https://arxiv.org/abs/1710.08005. This citation provides methodological context, not validation of this implementation.
