# TwinResolve development extension

## Implemented in this increment

The existing forecasting and control research is preserved. This directory adds a budgeted repair allocator and a paired panel evaluator. Both run with NumPy and the Python standard library. They do not require PyTorch, a GPU, a network connection, or the private original repository.

The allocator receives predicted unmet energy for actions after a fixed observation policy has acquired its permitted measurements. It solves a finite multi-choice budget allocation problem exactly with dynamic programming. It preserves a zero-cost fallback and rejects infeasible action contracts. It does not consume future realized outcomes or choose unseen probe values. Whether its predictions improve charging service remains an empirical question.

The evaluator pairs the complete panel-by-seed grid, averages seeds within each panel, and bootstraps panels. It rejects duplicates, missing pairs, mismatched information IDs, oracle policies in operational comparisons, non-finite values, and incorrect fulfillment scales. Its pointwise intervals are conditional on the supplied training seeds. It does not establish general robustness over model training or certify deployment.

## Reproduction command

From this directory:

```bash
python3 -m unittest discover -s . -p 'test_*.py' -v
python3 twinresolve_extension.py --saved-diagnostics /path/to/TwinResolve_v2 --out results
```

The second command expects the unchanged `TwinResolve_v2_Diagnostic_Evidence.zip` contents. It does not fit the archived models, generate new simulated fleets, or modify the source directory. The package manifest supplies the original archive identity and SHA-256.

## Historical reanalysis

`results/historical_reanalysis.json` recomputes the original selective-versus-matched-joint comparison and the saved future-fleet B comparison. These remain historical exploratory data. B contains repeated future fleets conditional on the same 64 support panels; it is not a new independent set of physical roots.

The original v2 proposal's 0.10 kWh/session mean improvement and 0.02 USD/session upper cost-increase limits are retained as descriptive screens. They are not newly selected performance targets. The statistical screen cannot turn historical data into fresh confirmation. Every output retains `confirmation_status: NOT VERIFIED` until an external source, split, selection and protocol audit is performed.

The existing six-hour physics planning result belongs to a later control benchmark with different cohorts. Do not append its aggregate score to the older paired panel table. The next fresh controller comparison must run it on exactly the same scenarios and operational information as the new candidate.

## Next actual model/control experiment

1. Freeze the input-observation policy, planner, constraints, objective, action/update accounting and data split.
2. Compare existing heads, improved generic heads and diagnosis-guided heads under the same controller. Keep selection and controller changes separate.
3. Include no repair, matched joint repair, the strongest development-selected simple selector and the strong six-hour physics planner where their information contracts match.
4. Evaluate fresh station-scenario panels. All sessions sharing station capacity, counterfactual worlds and repeated future fleets remain in the same group.
5. Report unmet energy, cost, fulfillment, constraint magnitude/duration, solver failures, latency, and affected-session harm. The current panel evaluator covers the archived aggregate fields; a new action-level exporter must add constraint magnitude/duration and harmed-session evidence before adoption.

Retrospective ACNData current forecasting remains separate from simulated policy evaluation. Neither establishes a field control deployment.

## Required model inputs and output rows

`allocate_repairs(predicted_unmet, action_units, block_budget, allowed)` accepts an N-by-A matrix from a model fit on training data. Oracle future-outcome matrices are prohibited for operational selection. The function alone cannot verify the provenance of a supplied prediction matrix; preserve the predictor checkpoint hash and feature cutoff in the run manifest.

`paired_panel_summary` accepts rows with `panel, seed, policy, score_fleets, unmet, cost, fulfilled, peak, violations, solves`. The fields retain the units of the archived benchmark: unmet energy kWh/session, cost USD/session, fulfillment fraction, peak kW, original equipment-violation measure, and solver count. Information IDs must describe the same permitted observations, horizon, prior, update and solver budgets. Do not give different information sets the same ID.

An operational claim additionally needs action/session logs. The proposed schema is in `extension_protocol.json`. No training result or policy superiority is supplied by the unit tests.
