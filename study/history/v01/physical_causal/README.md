# Physical-Causal Interpretability extension

Status: additive CPU evaluation implementation completed; model training NOT RUN; new causal and confirmation claims NOT VERIFIED.

The existing R6 and R5 sources were inspected and remain unchanged. This folder supplies an auditable extension layer rather than replacing their training code or original composite decision rules.

## Implemented

1. Matched repair evaluation: target versus all mandatory controls, exact root/seed/case matching, equal-stratum weighting, and paired root bootstrap. Missing controls, seeds, non-finite errors, duplicate pseudo-independent observations, and mismatched case fingerprints fail explicitly.
2. Partial intervention audit: matched active/inactive blocks, erasure damage, independent rescue, and target specificity against wrong and pooled directions. Support and inactive-event rates are reported. This is deliberately not a complete native-mechanism authorization engine.
3. Historical exposure registry: root ID, exact physical path, observed history, and whole-root observed multiverse hashes. Renaming an old root cannot bypass the physical/history check.
4. R6 saved-prediction adapter: reads NPZ arrays without importing Torch, pickle models, or archived executable modules. Recomputes current target/generic/strong-baseline comparisons from original saved predictions.
5. Meaningful CPU tests and a deliberately labeled synthetic integration fixture.

## Scope of completed verification

See `results/r6_retrospective_repair_audit.json` for a fresh calculation of existing predictions, not newly trained performance. Native and target factual MAE are checked against the archived audit summary. The response metric here is the high-minus-low command contrast, which is explicitly different from a high-command-only effect metric.

The initial audit used an unnecessarily strict 1e-10 A comparison between the archive's float32 forward-replay summary and the float64 saved prediction targets. It flagged a 5.80e-7 A difference. The preserved initial report records that finding. The final audit uses the original source's 1e-5 A replay tolerance and independently checks the matching float64 comparison table to 1e-10 A. No predictions, metrics, source data, or model results were changed to make the check pass.

Independent code review subsequently found two input-validation defects in the first extension implementation: empty candidate populations/worlds could receive a vacuous disjointness PASS, and duplicated intervention model seeds could overweight a seed. Both were corrected before delivery. Fingerprinting now rejects empty root/world/history/state dimensions and misaligned required axes; intervention evaluation rejects empty or duplicate seed lists. Targeted regression tests preserve these cases. The actual archived R6 populations and delivered seed configurations were nonempty and unique, so the saved baseline results were unaffected.

See `results/r6_exposure_registry_manifest.json` for the exact indexed source files. This registry covers supplied R6 arrays. It does not recreate every generated R1-R5 population, certify chronology, or prove complete global freshness. A disjointness PASS only means disjointness from the supplied registry. The global freshness field stays NOT VERIFIED.

`results/old_final_as_new_rejection.json` deliberately submits the old R6 final A test roots as candidates. Its expected FAIL demonstrates rejection of previously exposed data. This is a software integrity check, not a new scientific experiment.

## Run

Only Python 3 and NumPy are required.

```bash
cd physical_causal
python -m unittest discover -s tests -v
python pc_extension.py retrospective-r6 --r6 /absolute/path/to/R6 --output results/r6_recomputed.json
python pc_extension.py build-registry --data-dir /absolute/path/to/R6/data --registry results/new_registry.sqlite --output results/new_registry_manifest.json
python pc_extension.py audit-candidates --registry results/new_registry.sqlite --candidate /absolute/path/to/new_roots.npz --output results/candidate_audit.json
python pc_extension.py repair --rows new_model_rows.jsonl --config config/repair_v2_proposed.json --output results/new_repair_audit.json
python pc_extension.py interventions --rows new_intervention_rows.jsonl --config config/interventions_v2_proposed.json --output results/new_intervention_audit.json
```

The proposed intervention configuration intentionally leaves the calibrated support threshold null. The last command must fail until a calibration-derived threshold is supplied. Do not fill it from final test outcomes.

## Repair row contract

Each JSONL row is one physical root, one arm, one model seed, and one stratum. Repeated windows and counterfactual worlds must be aggregated within their root before export.

Required fields:

```text
root_id: nonempty string
stratum: one of the protocol's primary or ordinary strata
seed: one prespecified model seed
arm: target or mandatory control name
evaluation_case_fingerprint: SHA256 of the identical evaluation input/target case set
factual_mae_a: nonnegative root-mean absolute error in amperes
response_mae_a: nonnegative root-level high-minus-low command contrast error
```

For two physical worlds and two commands, define the response as:

```text
(current(world1, 32A) - current(world0, 32A))
  - (current(world1, 8A) - current(world0, 8A))
```

`response_mae_a` is the absolute difference between predicted and simulator responses. It is not a new independent sample per command, world, seed, or window. Ordinary rows need factual MAE only; omission prevents a noninferiority PASS.

The adapter fingerprints original observed history, schedule, and simulator targets. Saved R6 prediction arrays use the original source's positional correspondence with dataset root IDs. Their file hashes are retained; no independent model replay or fresh inference was run.

## Intervention row contract

One row is one model seed and one condition in a prespecified independent matched block. Both active and inactive conditions are required for every seed. Fields are:

```text
pair_id, root_id, stratum, seed, condition
native_loss_a, target_erasure_loss_a, wrong_erasure_loss_a
pooled_erasure_loss_a, independent_rescue_loss_a, null_shift_a
erasure_support_score, rescue_support_score
independent_rescue, donor_available, target_label_used_at_inference
```

`independent_rescue` must be true and `target_label_used_at_inference` false. These required assertions document the intended protocol; they do not replace review of how donor/rescue data were produced. A rescue created by restoring exactly the removed tensor is a software identity check, not independent scientific rescue.

## Interpretation rules

- Positive repair benefit means control error exceeds target error.
- Bootstrap confidence intervals resample independent roots within strata after averaging the supplied model seeds. They are conditional on those model seeds. Per-seed means are also retained.
- These descriptive intervals do not reproduce the original R6 multiplicity-adjusted gate system.
- The complete native-causal claim still requires calibrated assay controls, factor-specific semantic checks, donor independence, support/null coverage inference, prospective chronology, and historical-exposure review.
- Passing metrics on a test fixture cannot authorize any research claim.
- A claimed causal direction may fail while diagnosis-guided repair succeeds. Those are separate findings.
- New repair results must include strong generic, output-error/data-selection, and physical baselines. A random direction adapter is not a substitute for a random additional-data acquisition arm.
- Equal parameter counts, equal optimizer updates, and equal measured compute budgets are different forms of matching. Record each separately, including diagnostic search cost.

## Next implementation boundary

The R6 archive includes Torch training and intervention modules. This extension does not silently substitute a simpler model. To execute the new training comparison, use the recovered original model code in a Torch-capable environment, connect the actual extra-data selection arms, freeze new splits and budgets, and export rows with this contract.

Keep the historical 7,168-root final population as a replication/regression set. New confirmatory conclusions need newly reserved roots whose histories and physical paths are checked against the complete available prior exposure inventory.

See `PROPOSED_EXPERIMENTS.md` for the implementation sequence and scientific claim gates.
