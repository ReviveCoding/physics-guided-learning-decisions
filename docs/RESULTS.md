# Results and evidence scope

[Samples](#samples-and-analysis-units) · [PrePlan](#preplan-riskfm) · [MAPSCALE](#mapscale) · [Native interventions](#physical-causal-interpretability-native-interventions) · [Output correction](#physical-causal-interpretability-output-correction) · [TwinResolve](#twinresolve) · [Research directions](#research-directions)

## Decision

The v0.16 research checkpoint tested five primary candidates across four research projects. None met all criteria for replacing its baseline. The separate MAPSCALE follow-up also failed its complete replacement criteria. Positive average effects are retained alongside the controls, uncertainty estimates, and conditions that prevented promotion.

The v0.16 additions use synthetic generators and inherited fixed checkpoints. Earlier project reports include field and public-data experiments; those earlier findings are not fresh v0.16 field validation. The [primary protocol](../study/PROTOCOL.md), [follow-up protocol](../study/MAPSCALE_FOLLOWUP_PROTOCOL.md), and branch results are the evidence for the figures below.

## Samples and analysis units

An independent generator root is the sampling unit. Conditions, command interventions, replicas, and simulated futures attached to a root must not be counted as independent observations.

| Branch | Fit evidence | Development roots | Calibration roots | Confirmation roots |
|---|---|---:|---:|---:|
| PrePlan | 4,096 fresh fit roots per replica | 1,024 per replica | 1,024 per replica | 1,536 per replica |
| MAPSCALE primary | 180 historical roots; non-periodic views used for new fitting | 32 | 48 | 80 |
| Physical native | 512 historical roots | 192 | 384 | 512 |
| Physical output | 2,400 natural roots and a separate 6,400-root enrichment pool | 800 | 2,000 | 8,000 |
| TwinResolve | 128 fresh histories in a shared conditional-future bank | 64 | 64 | 96 |
| MAPSCALE follow-up | No new fitting or threshold selection | None | 48 | 80 |

PrePlan has three frozen replicas. The output branch uses a 2,400-root enriched subset selected from its 6,400-root pool; the subset is not additional generated evidence. The native branch did not use the optional 256 fresh fit roots. TwinResolve evaluates three frozen checkpoints with 32 common future draws per evaluation root. Its shared fit bank contains 128 × 32 future draws, while each allocation scheme uses 2,048 selected draws. Sources: [primary protocol](../study/PROTOCOL.md), [output provenance](../study/results/output/DATA_PROVENANCE.json), [TwinResolve allocation](../study/results/twin/allocation.json).

The complete execution ledger contains 44,368 new generator roots, including 13,376 confirmation roots across branches and the follow-up. These totals describe workload. They are not a pooled sample size for a single hypothesis or a common benchmark score.

## PrePlan-RiskFM

The new rule predicts a lower safety-margin quantile and considers only the next faster action relative to the ordinary policy. Development chooses the largest progress gain with no newly unsafe actions; calibration may only make that rule more conservative. The promotion criterion applies separately to each replica: positive progress gain, no newly unsafe changes, and at least 0.05 m of safe headroom on changed support. Sources: [protocol](../study/PROTOCOL.md), [implementation](../study/code/preplan.py).

| Replica | Confirmation roots | Available safe opportunities | Changes | Safe opportunities captured | Newly unsafe changes | Mean progress gain versus ordinary, m | 95% interval, m | Safe headroom, m |
|---|---:|---:|---:|---:|---:|---:|---|---:|
| 0 | 1,536 | 101 | 11 | 10 | 1 | +0.085938 | [0.039063, 0.140625] | 0.078125 |
| 1 | 1,536 | 74 | 0 | 0 | 0 | 0.000000 | [0.000000, 0.000000] | 0.000000 |
| 2 | 1,536 | 95 | 2 | 1 | 1 | +0.015625 | [0.000000, 0.039063] | 0.007813 |

Sources: [replica 0](../study/results/preplan/rep0.json), [replica 1](../study/results/preplan/rep1.json), [replica 2](../study/results/preplan/rep2.json).

The rule captured 11 of 270 safe opportunities, or 4.07%, while introducing two unsafe changes. Of the 270 opportunities, 255 were reachable by the permitted one-step action. The mean progress gain across the equally sized replicas was 0.033854 m per root, including progress from unsafe changes. It therefore cannot be reported as wholly safe progress. The inherited boundary rule captured 32 safe opportunities with no newly unsafe changes, but had negative mean progress gain in replica 2. This evidence supports further investigation of action selection and margin calibration; it does not establish a better replacement planner. Additional diagnostics: [diagnostics.json](../study/results/diagnostics.json).

## MAPSCALE

The primary experiment fits new selectors on non-periodic views from historical training roots. It uses 78 observable root features and compares a simple selector, a raw/full19 pairwise selector, and a sparse extension with three extra candidate actions selected on training data. The inherited comparison named full19 refers to its original feature design, not the dimensionality of the new models. Source: [implementation](../study/code/mapscale.py).

### Primary confirmation

| Policy | ID8 F1, % | Difference versus raw, percentage points | Difference versus full19, percentage points |
|---|---:|---:|---:|
| Raw | 42.550 | 0.000 | -0.779 |
| Repair | 22.630 | -19.920 | -20.699 |
| full19 | 43.329 | +0.779 | 0.000 |
| v0.13 union | 43.158 | +0.608 | -0.171 |
| v0.15 selector | 43.340 | +0.790 | +0.011 |
| Simple selector | 43.329 | +0.779 | 0.000 |
| Pairwise selector | 43.471 | +0.921 | +0.142 |
| Sparse selector | 43.548 | +0.998 | +0.219 |

The sparse selector's paired 99% lower bounds were +0.726 percentage points versus raw, +0.131 versus full19, and +0.221 versus the union control. It preserved the required legacy repair performance. Nevertheless, its clean periodic OOD F1 fell 24.666 and 30.692 points below raw in the bright and dim conditions. Primary development and calibration contain no OOD views, so their recorded OOD flags are not evidence of observed OOD success. Source: [primary results](../study/results/mapscale/results.json).

Periodic views were excluded from the new fitting step, but periodic ID views occur in development, and inherited models had historical periodic exposure. The experiment therefore does not establish that the entire pipeline generalizes to a wholly unseen corruption family.

### Separate follow-up

The follow-up was specified after the primary results and used distinct roots. It kept the sparse candidate fixed, falling back to raw whenever the frozen v0.15 selector explicitly chose raw. It added no fit or threshold search. Both calibration and confirmation included all four periodic OOD views. Source: [follow-up protocol](../study/MAPSCALE_FOLLOWUP_PROTOCOL.md).

On 80 new confirmation roots, the guard matched raw in all four OOD conditions. Its ID8 F1 was 44.317%, with +0.962 percentage points versus raw and +0.050 versus full19. The paired 99% lower bound versus full19 was -0.082 points. Legacy clean and noise F1 were 2.922 and 0.679 points below repair, exceeding the allowed 0.1-point loss. The follow-up therefore demonstrates a useful OOD defense within this experiment, while failing the complete replacement requirements. Its 44.317% score comes from a different cohort and is not a paired gain over the primary 43.548% result. Source: [follow-up results](../study/results/map_guard/results.json).

## Physical-Causal Interpretability: native interventions

The native branch tests a hybrid that uses hidden-state intervention at 24 A and output routing elsewhere, together with global or selective protection at 32 A. The learned guard uses archived training data and observed model disagreement to predict null-distortion reduction. Its observation is a crossed recipient/donor condition bundle; this experiment does not establish a policy based on one unpaired field history. Source: [implementation](../study/code/native.py).

The gate requires both calibration and confirmation to have a paired 99% upper bound below -0.02 A for effect MAE difference versus output routing, and a simultaneous upper bound at most 0.10 A for the maximum null cell-command mean. Confirmation contains 512 roots.

| Policy | Effect MAE, A | Difference versus output, A | Difference upper bound, 99%, A | Null upper bound, 99%, A |
|---|---:|---:|---:|---:|
| Output router | 1.770021 | 0.000000 | 0.000000 | 0.134299 |
| 24 A hybrid | 1.722192 | -0.047829 | -0.020638 | 0.134299 |
| Hybrid with global 32 A shrinkage | 1.819140 | +0.049119 | +0.076007 | 0.117512 |
| Simple disagreement guard | 1.738635 | -0.031386 | -0.001532 | 0.128934 |
| Learned guard | 1.725963 | -0.044058 | -0.016911 | 0.126239 |

Source: [native results](../study/results/native/results.json).

The learned guard passed calibration but missed both confirmation thresholds. Its maximum null cell-command point estimate, 0.073952 A, was below 0.10 A; the uncertainty bound was not. At 24 A the hybrid reduced effect MAE from 2.818751 A to 2.627433 A, while the learned 32 A guard did not improve the corresponding effect error. Source: [native results](../study/results/native/results.json), [command diagnostics](../study/results/diagnostics.json).

A post hoc calculation for the learned policy ranks roots by 32 A null distortion averaged across null cells. The five largest roots account for 48.59% of that distortion, and the learned guard selected none of them. These results motivate targeting the concentrated tail, with a new confirmation cohort required for any revised rule. Calculation source: `learned_identity` and `learned_switched` in the [saved confirmation arrays](../study/results/native/confirmation.npz).

## Physical-Causal Interpretability: output correction

The output branch compares natural and enriched training data under old and transition-aware selection rules. Each of the two training datasets fits four heads for benefit, continuous margin, harm, and avoidance, giving eight fitted heads in total. The old rule uses benefit and margin; the transition rule additionally constrains predicted harm and the harm-minus-avoidance contrast. The primary policy, natural_transition, was selected on development data. The output and native branches use different metrics and statistical procedures; their bounds are not interchangeable. Sources: [implementation](../study/code/output.py), [branch results](../study/results/output/results.json).

Confirmation contains 8,000 roots, equally divided among A, B, ordinary, S, and T groups. Response MAE concerns the A/B response contrast; factual MSE is measured in A². Tail events use the recorded 7 A error threshold.

| Policy | Response MAE, A | Factual MSE difference versus raw, A² | Added harm roots | Avoided harm roots | Tail events |
|---|---:|---:|---:|---:|---:|
| Raw | 2.049102 | 0.000000 | 0 | 0 | 287 |
| Full correction | 1.986922 | -0.010642 | 24 | 12 | 299 |
| Frozen v0.12 | 1.984425 | -0.004011 | 8 | 5 | 290 |
| Frozen v0.15 | 2.010437 | -0.014213 | 2 | 4 | 285 |
| Natural, old rule | 2.005168 | -0.018147 | 1 | 1 | 287 |
| Natural, transition rule | 2.005790 | -0.018186 | 1 | 4 | 284 |
| Enriched, old rule | 2.005857 | -0.019907 | 2 | 7 | 282 |
| Enriched, transition rule | 2.005543 | -0.020014 | 2 | 7 | 282 |

Source: [confirmation results](../study/results/output/confirmation.json).

The primary response MAE difference versus raw was -0.043312 A, with a 95% interval of [-0.049291, -0.037270]. Versus frozen v0.12 it was +0.021366 A, with interval [+0.015923, +0.026875], meaning the stronger control remained better on response error. Versus v0.15 the difference was -0.004647 A with interval [-0.009547, +0.000231], which did not establish improvement.

The primary confirmation policy passed the recorded compound raw-relative risk and accuracy check. Its conservative tail-risk increase upper bound was +0.3546 percentage points against a +0.5-point allowance. However, calibration had two added harm roots and one avoided harm root, increasing tail-event frequency by 0.05 points and failing a required nonincrease condition. That calibration failure and the v0.12 comparison prevent replacement. The smaller event count in confirmation does not erase either result. Sources: [calibration](../study/results/output/calibration.json), [confirmation](../study/results/output/confirmation.json).

## TwinResolve

TwinResolve compares no_query, teacher, and on_cost information actions. The objective uses unserved energy, a price weight of 5, and an information-acquisition penalty of 0.01 in the simulator's objective units. These constants are not reported electricity tariffs. The experiment fits 20-feature and 36-feature cost-difference models under three allocation schemes, using shared future draws for paired action evaluation. Sources: [protocol](../study/PROTOCOL.md), [implementation](../study/code/twin.py).

| Allocation | Selected fit budget | Confirmation cost difference versus on_cost, base20 | Confirmation cost difference versus on_cost, geometry36 |
|---|---|---:|---:|
| Wide | 128 roots × 16 futures | +0.000415 | +0.001656 |
| Deep | 64 roots × 32 futures | +0.001108 | +0.001000 |
| Adaptive | 128 roots × 8 futures, plus 64 × 16 extra futures | +0.001110 | +0.000759 |

Lower cost is better. The 96 confirmation roots are evaluated at three fixed checkpoints with 32 futures each. Adaptive allocation uses pilot draws both to allocate additional computation and in the fitted target, so it is not an estimate independent of the allocation procedure. Sources: [allocation](../study/results/twin/allocation.json), [confirmation](../study/results/twin/confirmation.json).

The primary adaptive base20 model improved against on_cost on development and calibration, then reversed to +0.001110 on confirmation. Its multiplicity-adjusted upper bound was +0.003640; it was worse than on_cost at all three checkpoints. Against no_query its mean difference was -0.000841, but the adjusted upper bound was +0.002259. The required simultaneous superiority and practical 0.001 improvement were not established. The primary was also +0.001208 worse than the frozen v0.15 policy on the same confirmation data. Sources: [branch results](../study/results/twin/results.json), [confirmation](../study/results/twin/confirmation.json).

Split-future action agreement was 76.7%. Symmetric selection optimism was approximately 0.003045 objective units, exceeding the 0.001 practical improvement target. Sources: [confirmation results](../study/results/twin/confirmation.json), [diagnostics](../study/results/diagnostics.json).

A post hoc oracle calculation chooses an action using one 16-future half, evaluates that choice on the other half, and averages both directions. Its contrast against on_cost is approximately -0.005661. This privileged result indicates potential under information unavailable to the policy; it is not an achieved deployable policy result. Calculation source: `loss` in the [saved confirmation future bank](../study/results/twin/confirmation_bank.npz).

## Verification and interpretation

The recorded study has a [223-check audit receipt](../study/results/v16_audit.json), a [47-check inherited baseline replay receipt](../study/results/baseline_replay/INTEGRATED_QA.json), and a [full replay comparison](../study/results/full_replay.json) with no recorded mismatches across 11 JSON result files and 2,631 arrays in 327 files. These receipts concern the recorded experiment. Current release validation and a new complete regeneration are separate operations, described in [REPRODUCIBILITY.md](REPRODUCIBILITY.md).

The evidence supports concrete implementation capabilities: feature construction from allowed observations; fixed model comparisons; separate fitting, development, calibration, and confirmation roles; risk-aware selection; paired analysis at the generator-root level; reproducible simulator execution; and preservation of adverse results. It does not establish universal physical understanding, superiority of all learned interventions, or field-ready deployment.

## Research directions

| Observed limitation | Proposed extension | Evidence needed |
|---|---|---|
| Sparse safe opportunity capture in PrePlan | Improve action-conditioned margin estimates and examine the unsafe changes. | Positive safe progress with zero newly unsafe changes and sufficient headroom in every new replica. |
| MAPSCALE's ID, legacy, and OOD tradeoff | Develop a guard that preserves useful legacy repair while rejecting harmful OOD changes. | Independent paired gains against raw, full19, union, and v0.15 with all protection criteria satisfied. |
| Concentrated native null distortion | Learn a tail-sensitive guard with sufficient coverage of high-distortion roots. | Both the effect and simultaneous null bounds passing on fresh roots. |
| Output correction trailing a strong control | Improve response targeting while retaining local and tail-risk protection. | Successful calibration followed by confirmation improvement against v0.12 and v0.15. |
| TwinResolve differences below simulation noise | Improve allocation, conditional uncertainty estimates, and abstention. | Stable gains over every constant control, including the practical threshold and checkpoint criteria. |
| Evidence limited to current generators and checkpoints | Extend to new checkpoints and separately designed public or field datasets. | A new protocol, appropriate data provenance, independent confirmation, and matched controls. |

These are hypotheses for future work. No extension in this table is counted as a completed performance result.
