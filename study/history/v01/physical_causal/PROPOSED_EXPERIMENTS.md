# Proposed experiments after the implemented evaluation layer

Status: proposed; no new training, sensor acquisition, or confirmatory outcomes.

## PC-A: Validate a native causal hypothesis

Preserve the factual predictor and original rank-1/rank-2 results. Validate the assay using an explicitly supervised known-use positive control and untrained, shuffled-label, random-direction, wrong-factor, and pooled-direction negative/comparison controls. Perfect probe ordering is insufficient because the original report found similar ordering in random representations and simple history summaries.

Independently vary maximum acceptance, instantaneous acceptance, SOC, and taper variables only where physically valid. Match command-limited inactive and acceptance-limited active cases. Test target erasure, independent rescue, wrong/pooled specificity, ordinary accuracy, and support sensitivity. Add a small prespecified distributed/nonlinear candidate family only after validating the assay. A failed axis test does not disprove every possible representation.

The 0.10 A replication thresholds retain the original scale. New-scale thresholds require development justification before final outcomes. The supplied intervention evaluator is a partial implementation: its pending-gate list prevents an incomplete test from becoming a native-mechanism claim.

## PC-B: Make information limitations explicit

Separate history-identifiable, history-ambiguous, and additional-measurement-resolvable cases under the simulator's stated assumptions. Keep oracle latent variables in evaluation, outside ordinary inference. Compare history-only uncertainty/abstention, strong boosting/physics inference, random measurement selection, output-error selection, and diagnostic selection under equal acquisition costs.

Measure error versus retained coverage, confident errors on ambiguous cases, value per extra observation, and factual/counterfactual error. A sensor oracle result cannot establish the same capability for a history-only model. Empirical matching does not prove universal identifiability.

## PC-C: Diagnosis-guided repair

This training family may proceed using the existing negative diagnosis; it does not require first finding a successful native causal representation.

Use independent arms for the frozen original, capacity-matched generic adapter, random extra data, output-error-prioritized data, diagnostic-selected data, and diagnostic-selected data plus a structural constraint. Keep data selection and structural training separately ablated. Retain strong history boosting and matched-support physics references.

Proposed primary comparison: target versus prespecified generic control on the fresh-root high-minus-low counterfactual response error, with an ordinary-distribution factual noninferiority guardrail. Also report every mandatory comparator, each seed, targeted/inactive subgroups, and full cost. The initial proposed configuration values are not an approved or frozen final protocol.

If target beats random but not output-error selection, claim data-selection utility only if supported. If repair succeeds but native gates fail, claim diagnosis-guided training utility, not native causal mechanism discovery. If the structural arm adds no value over the identical-data arm, keep the simpler treatment and report that result.

## Source-specific integration locations

| Existing file | Existing role | Additive integration |
| --- | --- | --- |
| R6/src/data6.py | Deterministic physical roots, named splits, paired commands | New separately named generator namespace; do not change old arrays |
| R6/src/net6.py | Native model, direction selection, adapter arms | Add actual repair arms in a separate module; preserve old checkpoints |
| R6/src/score.py | Saved factual, intervention, and comparator predictions | Export root-level rows from new run artifacts |
| R6/src/stats6.py | Original composite gates | Preserve original decisions; compare new claims with an independently frozen protocol |
| R6/src/lineage.py | Historical physical/history collision logic | Use the new exact fingerprint registry as an additional audit; reconstruct missing generated older populations before global freshness claims |
| R6/src/recheck_saved.py | Torch-dependent replay | Run later in the correct environment; this package only recomputes saved-array statistics |

## Stop and claim rules

Stop native interpretation if the assay cannot identify its known-use positive control or wrongly flags its negative controls. Stop new confirmation if split, history, label access, comparator matching, or protocol chronology cannot be established. Preserve negative or inconclusive outcomes. Do not convert successful software checks, proposed methods, or synthetic fixtures into demonstrated research achievements.
