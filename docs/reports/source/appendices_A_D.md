## Appendix A Implementation terminology

The explanatory chapters use the agreed project names and ordinary technical terms. This appendix maps those terms to exact saved keys so a reader can locate the evidence without treating implementation labels as scientific concepts. A policy key, a data-group key, an expert index, and a purchased-view index are different identifiers. [S-CONTRACTS]

| Branch | Exact identifier | Technical meaning |
|---|---|---|
| PrePlan | ordinary | Frozen baseline calibrated planner |
| PrePlan | boundary | Frozen planner using a boundary-trained calibration head |
| PrePlan | full | Frozen planner using the complete inherited observation features |
| PrePlan | learned | Latest adjacent-action selection using the quantile score |
| MAPSCALE | raw | Original predicted mask |
| MAPSCALE | repair | Inherited original repair |
| MAPSCALE | full19 | Frozen selector using the 19 observation features |
| MAPSCALE | union | Inherited candidate-combination selector; its fallback is original repair, not always raw |
| MAPSCALE | v15 | Frozen v0.15 policy evaluated on the current cohort |
| MAPSCALE | extra | Latest selector with three additional fixed candidates; also described as sparse3 in older prose |
| MAPSCALE | guard | Follow-up policy that can return the original mask |
| Physical Output | A / B | Acceptance-related paired response groups |
| Physical Output | ordinary | General history group with broad state-of-charge variation |
| Physical Output | S / T | State-of-charge and taper intervention groups with maximum acceptance held fixed |
| Physical Output | none | Not an exact current group key; do not substitute it for ordinary |
| Physical Output | raw / full | Original predictor / complete physical correction |
| Physical Output | natural_transition | Selected transition-target policy fitted on the natural distribution |
| Physical Representation | output / hybrid / learned | Matched output control / targeted hybrid / learned guarded hybrid |
| TwinResolve | no_query | Fixed policy using the base information without an additional purchased view |
| TwinResolve | on_cost | Fixed policy allowing up to two extra historical views through cost-weighted continuation |
| TwinResolve | teacher | Frozen entry selector choosing the no-query or cost-weighted path; not a future-truth oracle |
| TwinResolve | view 1 / view 2 | Extra stay/request history / extra current-response history |
| TwinResolve | Q | Number of actually purchased additional historical views |
| TwinResolve | expert 0 / 1 / 2 | No-query / frozen entry selector / cost-weighted policy |
| TwinResolve | action 0 / 1 / 2 / 3 / 4 | Offset update steps (0,0), (32,0), (0,32), (32,32), (16,16); update units 0,1,1,2,1 |

The implementation-specific feature names below are preserved exactly for reproduction. They are not claims that every column is an independent observation or a separately measured physical quantity.


## Appendix B Data and version lineage

The archive and report identities establish which materials support the analysis. A later version may reuse a generator, a fitted model, or historical fitting scenarios while generating new confirmation scenarios. Version order does not define a monotonic performance curve. [S-HISTORY; S-PROVENANCE]


### B1 Original report identities

ORIG-PC: Physical_Causal_Interpretability_Interim_Technical_Report_EN_Audited.pdf  
Size 3,184,881 bytes  
SHA-256 `f61ac4771dd5853dc3ceef7aa9206f436a414a8172a3ddc4d4d93c9e4640d129`  
Source [S-PC].

ORIG-TWIN: TwinResolve_Final_Technical_Report_EN(1).pdf  
Size 1,044,766 bytes  
SHA-256 `2542cc9cd8c9a0ebe04ed037f0984be967b3941242eac07377065f900d3ec301`  
Source [S-TWIN].

ORIG-MAP: MAPSCALE_Interim_Technical_Report(5).pdf  
Size 75,132 bytes  
SHA-256 `fd297e9f671d1d6c712506e5cbbed9a93845fcf8c3af285892e247caf5e7af6a`  
Source [S-MAP].

ORIG-PRE: PrePlan_RiskFM_Interim_Research_Report_2026-10-22_KO.md  
Size 36,209 bytes  
SHA-256 `05676dc125c209702d09cfe00d677ca6a690838d1b99247b3e12559823c92241`  
Source [S-PRE].


### B2 Development record from v0.01 through v0.16

#### v0.01 Evaluation interfaces and source recovery

Added NumPy evaluators for causal repair, budgeted charging decisions, temporal segmentation, and forecast-to-action evaluation. Preserved original checkpoints and previously reported results.

Software validation and source contracts were implemented; no new model training or independent confirmation was completed in this stage.

Evidence: `study/history/v01/README_KO.md`, `study/history/v01/DEVELOPMENT_PLAN_KO.md`, `study/history/v01/DECISION_CHANGES_KO.md`. [S-HISTORY]

#### v0.02 First learned extensions

Replayed the native Transformer in NumPy; trained diagnostic acquisition and residual repair, budgeted Twin heads, temporal fusion, and history-only trajectory corrections.

Synthetic PrePlan point ADE improved 3.53% against quadratic history. Its coverage and downstream planning did not meet the intended evidence standard. The other three candidates did not beat the relevant strong controls.

Evidence: `study/history/v02/README_KO.md`. [S-HISTORY]

#### v0.03 Align diagnostics with the decision target

Tested response-aligned internal ablation, query-effect decomposition, directional temporal-edit utility, and pairwise planning-margin contrasts.

Internal features predicted some physical errors and learned observation selection showed exploratory signals. All four projects lacked convincing superiority over their decisive simple controls.

Evidence: `study/history/v03/README_KO.md`, `study/history/v03/physical_causal/METHOD_KO.md`, `study/history/v03/twinresolve/METHOD_KO.md`. [S-HISTORY]

#### v0.04 Match information, capacity, and policy comparisons

Added paired Physical objectives and alignment controls; separated temporal history and quality in MAPSCALE; tested cross-fitted query decisions; evaluated PSD covariance and policy guards.

Paired response improved over the matched MLP but missed protection and strong HGB criteria. MAPSCALE, TwinResolve, and PrePlan did not establish a replacement policy.

Evidence: `study/history/v04/README_KO.md`, `study/history/v04/DEVELOPMENT_REVIEW_KO.md`. [S-HISTORY]

#### v0.05 Separate repair structure and available action headroom

Added bounded shared shifts, nonlinear and equal-threshold segmentation controls, root-excluded two-step queries, and conditional-tail planning correction.

Physical factual protection failed. MAPSCALE residual remained a bounded synthetic candidate; region work stopped at insufficient training headroom. Twin and PrePlan did not show the required distinctive benefit.

Evidence: `study/history/v05/README_KO.md`, `study/history/v05/DEVELOPMENT_REVIEW_KO.md`. [S-HISTORY]

#### v0.06 Implement exact physical constraints and model interventions

Built exact source-law output projection and a 24-to-8-to-24 native adapter, direct/residual segmentation comparisons, full-root planning heads, and policy-aligned continuation targets.

Internal adapter learning was executed, but discovered alignment was not better than the factual control. Shape repair missed a factual guard. MAPSCALE favored a direct model in this source; the planning and query policies were retained.

Evidence: `study/history/v06/DEVELOPMENT_REVIEW_KO.md`, `study/history/v06/README_KO.md`. [S-HISTORY]

#### v0.07 Isolate learning and protection effects

Ran shape-by-dual and alignment-objective-by-initialization controls; bounded physical correction; controlled histogram bins and duplicate rows; assessed planning weights and selected-path query calibration.

Joint correction improved mean errors but increased P99; no clear response advantage over simple radial correction. Direct segmentation beat residual by 0.043420 pp at locked thresholds, while temporal versus current-only benefit was 1.500931 pp. Region learners stopped for insufficient action headroom.

Evidence: `study/history/v07/DEVELOPMENT_REVIEW_KO.md`, `study/history/v07/README_KO.md`. [S-HISTORY]

#### v0.08 Add explicit tail and action-feasibility checks

Confirmed frozen Physical corrections on fresh roots with a paired 7 A root-tail endpoint; tested action-coupled segmentation regions and alignment/appearance factorials; assessed planning calibration weighting and signed query returns.

Physical mean gains survived but the combined tail gate failed. MAPSCALE learned selection lost to simple fallback. PrePlan did not advance. Twin comparisons used historical panels and were inconclusive.

Evidence: `study/history/v08/physical_causal/RESULTS_KO.md`, `study/history/v08/mapscale/RESULTS_KO.md`, `study/history/v08/preplan/RESULTS_KO.md`, `study/history/v08/twinresolve/RESULTS_KO.md`. [S-HISTORY]

#### v0.09 Improve controlled selection mechanisms

Profiled native intervention directions, combined invariant segmentation features with centered utility, made planning weights tie-aware with shrinkage, and learned a first-query gate.

Factual native passed the specified pilot method comparison; IIT did not. MAPSCALE gained 0.156575 pp over simple fallback on 80 fresh test roots, conditional on the four-condition mixture. PrePlan and Twin retained their baselines.

Evidence: `study/history/v09/physical_causal/RESULTS_KO.md`, `study/history/v09/mapscale/RESULTS_KO.md`, `study/history/v09/preplan/RESULTS_KO.md`, `study/history/v09/twinresolve/RESULTS_KO.md`. [S-HISTORY]

#### v0.10 Strengthen controls and restore fresh Twin simulation

Matched native intervention strength more closely, formalized photometric-repair fallback, tested finite planning-group perturbations, and recovered the exact 512-row Twin calibration CSV and simulator source.

Profiled direction superiority did not persist under stronger strength-only controls. Photometric fallback improved F1 0.464794 pp versus original fallback on the same test data. PrePlan development gains reversed in confirmation. Twin gained new simulation roots but no candidate passed its required policy gates.

Evidence: `study/history/v10/physical_causal/RESULTS_KO.md`, `study/history/v10/mapscale/RESULTS_KO.md`, `study/history/v10/preplan/RESULTS_KO.md`, `study/history/v10/twinresolve/RESULTS_KO.md`. [S-HISTORY]

#### v0.11 Freeze candidates before independent confirmation

Used root-aware physical risk learning and a single selected native checkpoint; added raw/repair routing with 19 observable features; tested decision-focused planning heads and observable query-policy value.

MAPSCALE passed its defined research gate with 22.589196 to 24.302772 pp stress recovery. Selected factual checkpoint97 passed six native research endpoints. Physical external failed its tail criterion; PrePlan and Twin did not advance.

Evidence: `study/history/v11/docs/Implementation_and_Results_KO.md`, `study/history/v11/mapscale/RESULTS_KO.md`, `study/history/v11/physical_causal/RESULTS_KO.md`. [S-HISTORY]

#### v0.12 Challenge previous gains with stronger comparators

Crossed physical parameters/history/noise and matched output interpolation; used raw-centered constrained correction; tested brightness-invariant segmentation routing; matched planning parameterization and query targets.

No new candidate satisfied every replacement condition. Native weighted intervention did not meet the required adjusted upper-bound superiority versus output interpolation. MAPSCALE brightness invariance did not guarantee preservation. Planning and Twin stopped after development failure.

Evidence: `study/history/v12/docs/WorldMechanics_v12_Implemented_and_Verified_KO.md`. [S-HISTORY]

#### v0.13 Learn conditional actions and diagnose solver failures

Added 17/34-parameter native conditional heads and equal-input/output controls, raw/half/full correction choices, a 64-action repair union, final-ensemble planning heads, and query cost models.

Conditional rotation had a strong 16/24 A diagnostic effect signal but failed earlier stages and null protection. Expanded action menus did not reliably beat simpler controls. A Twin inference adapter preserved decisions while removing redundant checkpoint-head computation. All scientific baseline replacements remained unadopted.

Evidence: `study/history/v13/docs/WorldMechanics_v13_Implementation_and_Results_KO.md`. [S-HISTORY]

#### v0.14 Target specific protection and decision failures

Added root-tail native penalties, local action-cost regression, deduplicated/raw-relative repair selection, matched boundary head training, and prequery geometry/bagging.

Native null distortion was reduced at the cost of effect accuracy, exposing a 24 A-specific benefit. Output response improved over v13 binary but did not pass absolute tail criteria. MAPSCALE, PrePlan, and Twin lacked simultaneous replacement evidence.

Evidence: `study/history/v14/docs/WorldMechanics_v14_Implementation_and_Results_KO.md`. [S-HISTORY]

#### v0.15 Use conservative conditional routing

Compared hidden/output families with equal observable inputs and capacity; separated benefit and lower-tail margin; introduced conservative mask routing, boundary-enriched planning, and geometry-only query residuals.

No default policy was replaced. Native routing lost its development advantage in 256-root diagnostic confirmation. MAPSCALE did not beat full19 reliably. PrePlan improved progress in all three replicas but introduced one unsafe change. Some scopes were reduced before outcomes because of runtime limits.

Evidence: `study/history/v15/docs/WorldMechanics_v15_Experiments_and_Results_KO.md`, `study/history/v15/docs/WorldMechanics_v15_QA_and_Corrections_KO.md`. [S-HISTORY]

#### v0.16 Test five branch hypotheses and a separate OOD follow-up

Evaluated one-step action acceleration, sparse repair candidates, a 24 A hybrid plus 32 A guard, transition-aware output correction, and equal-budget query models. Added separately fixed MAPSCALE raw fallback.

The workload was 44,368 new roots, including 13,376 confirmation roots across distinct experiments. No primary candidate or MAPSCALE follow-up met every replacement criterion. Specific gains and adverse results remain inspectable; current private release and CI are separate engineering milestones.

Evidence: `docs/RESULTS.md`, `study/PROTOCOL.md`, `study/MAPSCALE_FOLLOWUP_PROTOCOL.md`, `docs/REPRODUCIBILITY.md`. [S-HISTORY]


### B3 Data quality and use conditions

Data quality is assessed at the level required by each result: session or device exposure for charging, independent image context for segmentation, scene and endpoint validity for trajectory forecasting, and scenario-level separation for synthetic policy comparisons. A complete new raw-field-data audit was not performed for every original result. Public accessibility does not by itself resolve data or derived-artifact redistribution rights.

ACN source access conditions are separate from the ACN-Sim software license. Electric Nation field definitions and data-license conditions depend on the accessed export. The KIT source record provides a CC BY 4.0 license. The ETH source site describes research use; the exact UCY original-data license was not directly established in this review. A model repository's MIT license does not determine the rights of data mirrored through it. Waymo data use and official evaluation have their own terms. Exact versions used in experiments are determined by project artifacts, not by a later website update. [D-ACN; D-ACN-REGISTER; D-ACNSIM-CODE; D-UK-LICENSE; D-KIT; D-ETH; D-UCY; D-ETHUCY-MIRROR; D-WAYMO-TERMS]


## Appendix C Features models and experiment settings

The following definitions and settings are transcribed from inspected code and fitted metadata. The current count is 22 new estimators, not 22 backbones or 22 independent training repetitions. Exact artifact hashes and implementation paths are retained in the accompanying model inventory. [S-MODELS; S-CONTRACTS]


### C1 Feature layouts


#### PrePlan 339-column input blocks

| Zero-based columns | Count | Construction |
|---|---|---|
| 0 to 3 | 4 | Ordinary calibrated lower margins for four actions |
| 4 to 7 | 4 | Boundary-trained calibrated lower margins for four actions |
| 8 to 11 | 4 | Full-feature calibrated lower margins for four actions |
| 12 to 15 | 4 | Frozen action-specific uncertainty scales |
| 16 to 16 | 1 | Ordinary action index |
| 17 to 17 | 1 | Ordinary lower margin of adjacent faster action |
| 18 to 18 | 1 | Ordinary lower margin of ordinary selected action |
| 19 to 338 | 320 | Flattened four-by-80 full-feature array |


#### MAPSCALE 78-column input blocks

| Zero-based columns | Count | Construction |
|---|---|---|
| 0 to 0 | 1 | Mean frozen full-feature router/raw mask disagreement |
| 1 to 5 | 5 | Five pair-specific full-feature router/raw mask disagreements |
| 6 to 24 | 19 | Mean original-observation cheap features across five pairs |
| 25 to 43 | 19 | Standard deviation of original cheap features across five pairs |
| 44 to 62 | 19 | Mean canonical-observation cheap features across five pairs |
| 63 to 67 | 5 | Frozen full-feature raw/repair choices, one bit per pair |
| 68 to 72 | 5 | Chosen full-feature mask foreground fractions |
| 73 to 77 | 5 | Original-repair versus canonical-repair mask disagreement per pair |

PrePlan full-feature construction: 17 action-specific observed/predicted witness features plus center and scale form local19. Concatenate all four local19 vectors to 76 and append the selected action one-hot4. Repeated whole-root features are not independent sensor measurements. Witness selection: Closest predicted agent/time for each fixed ego action; observed kinematics and predicted trajectory geometry, not actual future witness.

Its 17 witness features are ego speed, predicted clearance, witness time, second-agent clearance gap, relative direction x, relative direction y, velocity x, velocity y, acceleration x, acceleration y, history noise, agent-type indicator 1, agent-type indicator 2, agent-type indicator 3, last observed position x, last observed position y, center distance. The local block adds center and scale. [S-CONTRACTS]


#### Physical Representation local features

| Index | Exact name | Definition |
|---|---|---|
| 0 | recipient_prediction | Unpatched recipient prediction divided by 32. Unit: A/32. |
| 1 | donor_prediction | Unpatched donor prediction divided by 32. Unit: A/32. |
| 2 | prediction_difference | (donor minus recipient prediction)/32. Unit: A/32. |
| 3 | query_command | Query command stored in the query token, normalized by 32. Unit: A/32. |
| 4 | recipient_current_last | Last recipient observed current token. Unit: A/32. |
| 5 | donor_current_last | Last donor observed current token. Unit: A/32. |
| 6 | recipient_current_mean | Mean of eight recipient observed current tokens. Unit: A/32. |
| 7 | donor_current_mean | Mean of eight donor observed current tokens. Unit: A/32. |
| 8 | recipient_current_std | Population standard deviation of eight recipient current tokens. Unit: A/32. |
| 9 | donor_current_std | Population standard deviation of eight donor current tokens. Unit: A/32. |
| 10 | recipient_current_change | Recipient last minus penultimate observed current. Unit: A/32. |
| 11 | donor_current_change | Donor last minus penultimate observed current. Unit: A/32. |
| 12 | recipient_command_mean | Mean of recipient eight normalized command tokens. Unit: A/32. |
| 13 | donor_command_mean | Mean of donor eight normalized command tokens. Unit: A/32. |
| 14 | hidden_difference_norm | L2 norm of donor minus recipient hidden vector divided by sqrt(24). Unit: representation units. |
| 15 | weighted_projection_norm | L2 norm of hidden difference projected onto frozen weighted subspace divided by sqrt(24). Unit: representation units. |


#### Physical Output local features

| Index | Exact name | Definition |
|---|---|---|
| 0 | current_last | Last observed current. Unit: A. |
| 1 | current_last_change | Last minus penultimate observed current. Unit: A. |
| 2 | current_range | Maximum minus minimum of eight observed currents. Unit: A. |
| 3 | current_mean | Mean observed current. Unit: A. |
| 4 | current_std | Population standard deviation of observed current. Unit: A. |
| 5 | command_last | Last historical command, not the prospective output query. Unit: A. |
| 6 | command_mean | Mean of eight historical commands. Unit: A. |
| 7 | command_range | Maximum minus minimum historical command. Unit: A. |
| 8 | baseline_at_32 | Raw HGB prediction at the final output-axis command, 32 A. Unit: A. |
| 9 | baseline_distance_zero | Absolute raw 32 A prediction. Unit: A. |
| 10 | baseline_distance_32 | Absolute distance of raw 32 A prediction from 32 A. Unit: A. |
| 11 | candidate_change_at_32 | Raw-centered capped candidate minus raw prediction at 32 A. Unit: A. |
| 12 | candidate_max_change | Maximum absolute candidate-minus-raw over the four output commands. Unit: A. |
| 13 | raw_shape_projection_distance | Maximum absolute projected-raw minus raw over four commands. Unit: A. |
| 14 | shape_ensemble_variance_at_32 | Population variance across inherited shape-vector predictors at 32 A. Unit: A^2. |
| 15 | shape_ensemble_mean_at_32 | Mean inherited shape-vector prediction at 32 A. Unit: A. |


#### MAPSCALE inherited observation features

| Index | Exact name | Definition |
|---|---|---|
| 0 | photo_min | Minimum photometric cost over seven horizontal shifts. Unit: dimensionless or grayscale/probability scale. |
| 1 | photo_gap | Photometric cost gap returned by the frozen matching routine. Unit: dimensionless or grayscale/probability scale. |
| 2 | photo_range | Maximum minus minimum of seven photometric costs. Unit: dimensionless or grayscale/probability scale. |
| 3 | photo_argmin_scaled | (Chosen shift index minus 3)/3. Unit: dimensionless or grayscale/probability scale. |
| 4 | gray_mean | Mean current grayscale. Unit: dimensionless or grayscale/probability scale. |
| 5 | gray_std | Population standard deviation of current grayscale. Unit: dimensionless or grayscale/probability scale. |
| 6 | gray_dx_abs | Mean absolute horizontal first difference. Unit: dimensionless or grayscale/probability scale. |
| 7 | gray_lag2_abs | Mean absolute horizontal lag-2 difference. Unit: dimensionless or grayscale/probability scale. |
| 8 | gray_lag3_abs | Mean absolute horizontal lag-3 difference. Unit: dimensionless or grayscale/probability scale. |
| 9 | gray_lag4_abs | Mean absolute horizontal lag-4 difference. Unit: dimensionless or grayscale/probability scale. |
| 10 | gray_lag5_abs | Mean absolute horizontal lag-5 difference. Unit: dimensionless or grayscale/probability scale. |
| 11 | gray_spectrum_peak_share | Largest non-DC horizontal rFFT frequency power divided by summed non-DC power, after row demeaning. Unit: dimensionless or grayscale/probability scale. |
| 12 | probability_entropy | Mean binary entropy with probabilities clipped to [1e-7,1-1e-7]. Unit: dimensionless or grayscale/probability scale. |
| 13 | probability_std | Population standard deviation of current probability. Unit: dimensionless or grayscale/probability scale. |
| 14 | raw_foreground_fraction | Fraction of current probabilities at least 0.5. Unit: dimensionless or grayscale/probability scale. |
| 15 | warped_probability_abs_difference | Mean absolute difference between photometrically shifted previous probability and current probability; inherited zero fill and whole-array mean. Unit: dimensionless or grayscale/probability scale. |
| 16 | probability_mean | Mean current probability. Unit: dimensionless or grayscale/probability scale. |
| 17 | gray_range | Maximum minus minimum current grayscale. Unit: dimensionless or grayscale/probability scale. |
| 18 | unwarped_gray_abs_difference | Mean same-coordinate absolute grayscale difference between current and previous frame. Unit: dimensionless or grayscale/probability scale. |


#### TwinResolve pre-query features

| Index | Exact name | Definition |
|---|---|---|
| 0 | best_action_gap_mean | Mean across eight contexts of largest minus second-largest predicted action utility. |
| 1 | best_action_gap_max | Maximum best-versus-second predicted utility gap. |
| 2 | within_context_utility_std_mean | Mean population standard deviation across five predicted action utilities. |
| 3 | electrical_log_residual_abs_max | Maximum absolute base electrical-response log-residual mean, base column16. |
| 4 | behavior_log_residual_spread_mean | Mean abs(stay log-residual mean)+abs(request log-residual mean), columns12 and14. |
| 5 | price_scaled | Price weight divided by5; equals1 in this single-condition study. |
| 6 | gap_q25 | 25th percentile of eight context utility gaps. |
| 7 | gap_q50 | Median of context utility gaps. |
| 8 | gap_q75 | 75th percentile of context utility gaps. |
| 9 | gap_std | Population standard deviation of context utility gaps. |
| 10 | best_utility_mean | Mean of unconstrained best predicted utility by context. |
| 11 | best_utility_std | Standard deviation of unconstrained best predicted utility by context. |
| 12 | unconstrained_units_mean | Mean update units of each context's unconstrained best action. |
| 13 | unconstrained_units_std | Standard deviation of unconstrained best-action update units. |
| 14 | unconstrained_no_repair_fraction | Fraction of contexts whose unconstrained best action is action0. |
| 15 | stay_log_residual_mean | Mean across contexts of base column12, historical stay log-ratio mean. |
| 16 | stay_log_residual_std | Standard deviation across contexts of base column12. |
| 17 | request_log_residual_mean | Mean across contexts of base column14, historical request log-ratio mean. |
| 18 | request_log_residual_std | Standard deviation across contexts of base column14. |
| 19 | electrical_log_residual_std | Standard deviation across contexts of base column16. |
| 20 | unconstrained_budget_excess | (Total unconstrained update units minus8)/8; signed, may be negative. |
| 21 | allocation_opportunity_loss | Mean unconstrained best utility minus budget-constrained chosen utility. |
| 22 | allocation_disagreement | Fraction of contexts whose constrained action differs from unconstrained best. |
| 23 | budget_slack | (8 minus constrained used update units)/8. |
| 24 | value_of_eighth_unit | (Exact optimum at budget8 minus optimum at budget7)/8. |
| 25 | value_of_ninth_unit | (Exact optimum at budget9 minus optimum at budget8)/8. |
| 26 | feasible_swap_margin_min | Minimum chosen-minus-best-alternative utility under one-context replacement feasibility. |
| 27 | feasible_swap_margin_mean | Mean of feasible one-context replacement margins. |
| 28 | feasible_swap_margin_std | Population standard deviation of replacement margins. |
| 29 | feasible_swap_margin_q25 | 25th percentile of replacement margins. |
| 30 | allocated_value_mean | Mean predicted utility of constrained chosen actions. |
| 31 | allocated_value_std | Standard deviation of constrained chosen utilities. |
| 32 | allocated_zero_fraction | Fraction of constrained actions exactly action0, no repair. |
| 33 | allocated_two_unit_fraction | Fraction of constrained actions costing two update units. |
| 34 | context_regret_max | Largest unconstrained-versus-constrained predicted utility loss. |
| 35 | regret_observation_spread_correlation | Correlation between context regret and abs(base12)+abs(base14);0 if either standard deviation<=1e-12. |

TwinResolve basic features are the first 20 columns; the expanded set has all 36. Checkpoint interactions produce 84- and 148-column Ridge design matrices. The feature list records observable summaries, not privileged future targets. [S-CONTRACTS]


### C2 Fitted estimator settings

#### preplan_0

Estimator HistGradientBoostingRegressor; fitted input columns 339. Recorded iterations 100. Settings: loss quantile; learning rate 0.1; max iter 100; max leaf nodes 9; min samples leaf 18; l2 regularization 2; early stopping auto; quantile 0.07; random state 291600.

Artifact: `study/results/preplan/model0.joblib`.  
SHA-256 `1dd6da52f28bc2ca37a79e8b29b7cda938b8498a275275f76779a6d70e266ff7`.

#### preplan_1

Estimator HistGradientBoostingRegressor; fitted input columns 339. Recorded iterations 100. Settings: loss quantile; learning rate 0.1; max iter 100; max leaf nodes 9; min samples leaf 18; l2 regularization 2; early stopping auto; quantile 0.07; random state 291601.

Artifact: `study/results/preplan/model1.joblib`.  
SHA-256 `b947397a54a6d7f1a4c4dac09363d5b38773702a46f19362e38167c34dd82453`.

#### preplan_2

Estimator HistGradientBoostingRegressor; fitted input columns 339. Recorded iterations 100. Settings: loss quantile; learning rate 0.1; max iter 100; max leaf nodes 9; min samples leaf 18; l2 regularization 2; early stopping auto; quantile 0.07; random state 291602.

Artifact: `study/results/preplan/model2.joblib`.  
SHA-256 `78be110fc164f56aa27cb0dafb1f1c0b8ed5facd8edc7e6a6fee2bbb3f67d292`.

#### native_guard

Estimator HistGradientBoostingRegressor; fitted input columns 78. Recorded iterations 70. Settings: loss squared_error; learning rate 0.1; max iter 70; max leaf nodes 7; min samples leaf 22; l2 regularization 2; early stopping false; quantile not specified; random state 291603.

Artifact: `study/results/native/model.joblib`.  
SHA-256 `277e075ade09e9a0423d3dbdf77837f7176a5b47e4e662f01082fc9cecb25f0d`.

#### map_raw_pair

Estimator HistGradientBoostingRegressor; fitted input columns 78. Recorded iterations 75. Settings: loss squared_error; learning rate 0.1; max iter 75; max leaf nodes 9; min samples leaf 24; l2 regularization 2; early stopping auto; quantile not specified; random state 291602.

Artifact: `study/results/mapscale/models.joblib`.  
SHA-256 `eefbc3aaab42bc64acbbaee2dd308f399f18076258513a2fc74b41faa77aea02`.

#### map_extra_0

Estimator HistGradientBoostingRegressor; fitted input columns 78. Recorded iterations 75. Settings: loss squared_error; learning rate 0.1; max iter 75; max leaf nodes 9; min samples leaf 24; l2 regularization 2; early stopping auto; quantile not specified; random state 291602.

Artifact: `study/results/mapscale/models.joblib`.  
SHA-256 `eefbc3aaab42bc64acbbaee2dd308f399f18076258513a2fc74b41faa77aea02`.

#### map_extra_56

Estimator HistGradientBoostingRegressor; fitted input columns 78. Recorded iterations 75. Settings: loss squared_error; learning rate 0.1; max iter 75; max leaf nodes 9; min samples leaf 24; l2 regularization 2; early stopping auto; quantile not specified; random state 291602.

Artifact: `study/results/mapscale/models.joblib`.  
SHA-256 `eefbc3aaab42bc64acbbaee2dd308f399f18076258513a2fc74b41faa77aea02`.

#### map_extra_39

Estimator HistGradientBoostingRegressor; fitted input columns 78. Recorded iterations 75. Settings: loss squared_error; learning rate 0.1; max iter 75; max leaf nodes 9; min samples leaf 24; l2 regularization 2; early stopping auto; quantile not specified; random state 291602.

Artifact: `study/results/mapscale/models.joblib`.  
SHA-256 `eefbc3aaab42bc64acbbaee2dd308f399f18076258513a2fc74b41faa77aea02`.

#### output_natural_benefit

Estimator HistGradientBoostingRegressor; fitted input columns 16. Recorded iterations 100. Settings: loss squared_error; learning rate 0.05; max iter 100; max leaf nodes 15; min samples leaf 50; l2 regularization 2; early stopping false; quantile not specified; random state 271540.

Artifact: `study/results/output/models.joblib`.  
SHA-256 `b96c2a4a6bd674f052de5810f81111cfea5747fba3fee6a472c46c2f8259800a`.

#### output_natural_margin_q10

Estimator HistGradientBoostingRegressor; fitted input columns 16. Recorded iterations 100. Settings: loss quantile; learning rate 0.05; max iter 100; max leaf nodes 15; min samples leaf 50; l2 regularization 2; early stopping false; quantile 0.1; random state 271541.

Artifact: `study/results/output/models.joblib`.  
SHA-256 `b96c2a4a6bd674f052de5810f81111cfea5747fba3fee6a472c46c2f8259800a`.

#### output_natural_harm

Estimator HistGradientBoostingClassifier; fitted input columns 16. Recorded iterations 80. Settings: loss log_loss; learning rate 0.1; max iter 80; max leaf nodes 7; min samples leaf 45; l2 regularization 4; early stopping false; random state 291641.

Artifact: `study/results/output/models.joblib`.  
SHA-256 `b96c2a4a6bd674f052de5810f81111cfea5747fba3fee6a472c46c2f8259800a`.

#### output_natural_avoid

Estimator HistGradientBoostingClassifier; fitted input columns 16. Recorded iterations 80. Settings: loss log_loss; learning rate 0.1; max iter 80; max leaf nodes 7; min samples leaf 45; l2 regularization 4; early stopping false; random state 291641.

Artifact: `study/results/output/models.joblib`.  
SHA-256 `b96c2a4a6bd674f052de5810f81111cfea5747fba3fee6a472c46c2f8259800a`.

#### output_enriched_benefit

Estimator HistGradientBoostingRegressor; fitted input columns 16. Recorded iterations 100. Settings: loss squared_error; learning rate 0.05; max iter 100; max leaf nodes 15; min samples leaf 50; l2 regularization 2; early stopping false; quantile not specified; random state 271540.

Artifact: `study/results/output/models.joblib`.  
SHA-256 `b96c2a4a6bd674f052de5810f81111cfea5747fba3fee6a472c46c2f8259800a`.

#### output_enriched_margin_q10

Estimator HistGradientBoostingRegressor; fitted input columns 16. Recorded iterations 100. Settings: loss quantile; learning rate 0.05; max iter 100; max leaf nodes 15; min samples leaf 50; l2 regularization 2; early stopping false; quantile 0.1; random state 271541.

Artifact: `study/results/output/models.joblib`.  
SHA-256 `b96c2a4a6bd674f052de5810f81111cfea5747fba3fee6a472c46c2f8259800a`.

#### output_enriched_harm

Estimator HistGradientBoostingClassifier; fitted input columns 16. Recorded iterations 80. Settings: loss log_loss; learning rate 0.1; max iter 80; max leaf nodes 7; min samples leaf 45; l2 regularization 4; early stopping false; random state 291641.

Artifact: `study/results/output/models.joblib`.  
SHA-256 `b96c2a4a6bd674f052de5810f81111cfea5747fba3fee6a472c46c2f8259800a`.

#### output_enriched_avoid

Estimator HistGradientBoostingClassifier; fitted input columns 16. Recorded iterations 80. Settings: loss log_loss; learning rate 0.1; max iter 80; max leaf nodes 7; min samples leaf 45; l2 regularization 4; early stopping false; random state 291641.

Artifact: `study/results/output/models.joblib`.  
SHA-256 `b96c2a4a6bd674f052de5810f81111cfea5747fba3fee6a472c46c2f8259800a`.

#### twin_wide_20

Estimator Ridge; fitted input columns 84. Settings: max iter not specified; random state not specified; alpha 10; fit intercept false.

Artifact: `study/results/twin/models.joblib`.  
SHA-256 `b27140d2e357de325c383d3639fe2b4c7891523ea40999488adf155173834303`.

#### twin_wide_36

Estimator Ridge; fitted input columns 148. Settings: max iter not specified; random state not specified; alpha 10; fit intercept false.

Artifact: `study/results/twin/models.joblib`.  
SHA-256 `b27140d2e357de325c383d3639fe2b4c7891523ea40999488adf155173834303`.

#### twin_deep_20

Estimator Ridge; fitted input columns 84. Settings: max iter not specified; random state not specified; alpha 10; fit intercept false.

Artifact: `study/results/twin/models.joblib`.  
SHA-256 `b27140d2e357de325c383d3639fe2b4c7891523ea40999488adf155173834303`.

#### twin_deep_36

Estimator Ridge; fitted input columns 148. Settings: max iter not specified; random state not specified; alpha 10; fit intercept false.

Artifact: `study/results/twin/models.joblib`.  
SHA-256 `b27140d2e357de325c383d3639fe2b4c7891523ea40999488adf155173834303`.

#### twin_adaptive_20

Estimator Ridge; fitted input columns 84. Settings: max iter not specified; random state not specified; alpha 10; fit intercept false.

Artifact: `study/results/twin/models.joblib`.  
SHA-256 `b27140d2e357de325c383d3639fe2b4c7891523ea40999488adf155173834303`.

#### twin_adaptive_36

Estimator Ridge; fitted input columns 148. Settings: max iter not specified; random state not specified; alpha 10; fit intercept false.

Artifact: `study/results/twin/models.joblib`.  
SHA-256 `b27140d2e357de325c383d3639fe2b4c7891523ea40999488adf155173834303`.

For Ridge, a missing random-state or iteration parameter is retained as not specified; it is not replaced with an invented seed. Stage-specific generators and inherited checkpoints have their own identities. Thresholds selected on development or calibration are reported in the relevant project chapters and exact contract records. [S-MODELS; S-CONTRACTS]


## Appendix D Complete quantitative claim index

This index retains 84 latest-result records, eight historical performance records, and 42 original-report records. The 134 records are claims, often including several endpoints from the same experiment. They are not 134 independent experiments. Values below are formatted to at most ten significant digits for readability; the JSON ledgers preserve their stored precision, all qualifications, and exact source pointers. Candidate-minus-comparator is the default difference direction. An absent interval is not interpreted as zero uncertainty. [S-CLAIMS; S-HCLAIMS; S-SUPPLEMENT]


### D1 Latest result records

#### WM16-PREPLAN-R0-LEARNED-PROGRESS

PrePlan: mean progress; value 21.57421875 m per root; comparator frozen ordinary; comparator value 21.48828125; difference 0.0859375.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 0. Uncertainty: type paired root percentile bootstrap; level 0.95; lower 0.0390625; upper 0.140625; draws 4000; applies to difference.

changes: 11; safe opportunities: 101; safe opportunities captured: 10; new unsafe: 1; avoided unsafe: 0; unsafe total: 1; changed support headroom m per root: 0.078125; promotion checks: gain positive true; no new unsafe false; headroom at least 005 true.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep0.json :: confirmation.learned`. [S-CLAIMS]

#### WM16-PREPLAN-R0-SIMPLE-PROGRESS

PrePlan: mean progress; value 21.51953125 m per root; comparator frozen ordinary; comparator value 21.48828125; difference 0.03125.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 0. Uncertainty: type paired root percentile bootstrap; level 0.95; lower 0.0078125; upper 0.0625; draws 4000; applies to difference.

changes: 4; safe opportunities: 101; safe opportunities captured: 4; new unsafe: 0; avoided unsafe: 0; unsafe total: 0; changed support headroom m per root: 0.03125; promotion checks: gain positive true; no new unsafe true; headroom at least 005 false.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep0.json :: confirmation.simple`. [S-CLAIMS]

#### WM16-PREPLAN-R0-BOUNDARY-PROGRESS

PrePlan: mean progress; value 21.5 m per root; comparator frozen ordinary; comparator value 21.48828125; difference 0.01171875.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 0. Uncertainty: type paired root percentile bootstrap; level 0.95; lower -0.046875; upper 0.07041015625; draws 4000; applies to difference.

changes: 16; safe opportunities: 101; safe opportunities captured: 9; new unsafe: 0; avoided unsafe: 0; unsafe total: 0; changed support headroom m per root: 0.06640625; promotion checks: gain positive true; no new unsafe true; headroom at least 005 true.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep0.json :: confirmation.boundary`. [S-CLAIMS]

#### WM16-PREPLAN-R0-FULL-PROGRESS

PrePlan: mean progress; value 21.49609375 m per root; comparator frozen ordinary; comparator value 21.48828125; difference 0.0078125.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 0. Uncertainty: type paired root percentile bootstrap; level 0.95; lower -0.05078125; upper 0.0625; draws 4000; applies to difference.

changes: 11; safe opportunities: 101; safe opportunities captured: 7; new unsafe: 0; avoided unsafe: 0; unsafe total: 0; changed support headroom m per root: 0.05078125; promotion checks: gain positive true; no new unsafe true; headroom at least 005 true.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep0.json :: confirmation.full`. [S-CLAIMS]

#### WM16-PREPLAN-R0-LEARNED-VS-FULL

PrePlan: mean progress difference; value 0.078125 m per root; comparator frozen full; comparator value 21.49609375; difference 0.078125.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 0. Uncertainty: type paired root percentile bootstrap; level 0.95; lower 0.00390625; upper 0.15625; draws 4000; applies to difference.

Scope: This comparator does not replace the ordinary-referenced safety gate.

Source: `study/results/preplan/rep0.json :: confirmation.learned.vs_full`. [S-CLAIMS]

#### WM16-PREPLAN-R1-LEARNED-PROGRESS

PrePlan: mean progress; value 21.7890625 m per root; comparator frozen ordinary; comparator value 21.7890625; difference 0.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 1. Uncertainty: type paired root percentile bootstrap; level 0.95; lower 0; upper 0; draws 4000; applies to difference.

changes: 0; safe opportunities: 74; safe opportunities captured: 0; new unsafe: 0; avoided unsafe: 0; unsafe total: 2; changed support headroom m per root: 0; promotion checks: gain positive false; no new unsafe true; headroom at least 005 false.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep1.json :: confirmation.learned`. [S-CLAIMS]

#### WM16-PREPLAN-R1-SIMPLE-PROGRESS

PrePlan: mean progress; value 21.80859375 m per root; comparator frozen ordinary; comparator value 21.7890625; difference 0.01953125.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 1. Uncertainty: type paired root percentile bootstrap; level 0.95; lower 0; upper 0.046875; draws 4000; applies to difference.

changes: 3; safe opportunities: 74; safe opportunities captured: 2; new unsafe: 1; avoided unsafe: 0; unsafe total: 3; changed support headroom m per root: 0.01171875; promotion checks: gain positive true; no new unsafe false; headroom at least 005 false.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep1.json :: confirmation.simple`. [S-CLAIMS]

#### WM16-PREPLAN-R1-BOUNDARY-PROGRESS

PrePlan: mean progress; value 21.80078125 m per root; comparator frozen ordinary; comparator value 21.7890625; difference 0.01171875.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 1. Uncertainty: type paired root percentile bootstrap; level 0.95; lower -0.0546875; upper 0.078125; draws 4000; applies to difference.

changes: 17; safe opportunities: 74; safe opportunities captured: 10; new unsafe: 0; avoided unsafe: 1; unsafe total: 1; changed support headroom m per root: 0.08203125; promotion checks: gain positive true; no new unsafe true; headroom at least 005 true.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep1.json :: confirmation.boundary`. [S-CLAIMS]

#### WM16-PREPLAN-R1-FULL-PROGRESS

PrePlan: mean progress; value 21.78125 m per root; comparator frozen ordinary; comparator value 21.7890625; difference -0.0078125.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 1. Uncertainty: type paired root percentile bootstrap; level 0.95; lower -0.046875; upper 0.0234375; draws 4000; applies to difference.

changes: 5; safe opportunities: 74; safe opportunities captured: 2; new unsafe: 0; avoided unsafe: 0; unsafe total: 2; changed support headroom m per root: 0.015625; promotion checks: gain positive false; no new unsafe true; headroom at least 005 false.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep1.json :: confirmation.full`. [S-CLAIMS]

#### WM16-PREPLAN-R1-LEARNED-VS-FULL

PrePlan: mean progress difference; value 0.0078125 m per root; comparator frozen full; comparator value 21.78125; difference 0.0078125.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 1. Uncertainty: type paired root percentile bootstrap; level 0.95; lower -0.0234375; upper 0.046875; draws 4000; applies to difference.

Scope: This comparator does not replace the ordinary-referenced safety gate.

Source: `study/results/preplan/rep1.json :: confirmation.learned.vs_full`. [S-CLAIMS]

#### WM16-PREPLAN-R2-LEARNED-PROGRESS

PrePlan: mean progress; value 21.41015625 m per root; comparator frozen ordinary; comparator value 21.39453125; difference 0.015625.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 2. Uncertainty: type paired root percentile bootstrap; level 0.95; lower 0; upper 0.0390625; draws 4000; applies to difference.

changes: 2; safe opportunities: 95; safe opportunities captured: 1; new unsafe: 1; avoided unsafe: 0; unsafe total: 3; changed support headroom m per root: 0.0078125; promotion checks: gain positive true; no new unsafe false; headroom at least 005 false.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep2.json :: confirmation.learned`. [S-CLAIMS]

#### WM16-PREPLAN-R2-SIMPLE-PROGRESS

PrePlan: mean progress; value 21.5 m per root; comparator frozen ordinary; comparator value 21.39453125; difference 0.10546875.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 2. Uncertainty: type paired root percentile bootstrap; level 0.95; lower 0.0546875; upper 0.1640625; draws 4000; applies to difference.

changes: 14; safe opportunities: 95; safe opportunities captured: 13; new unsafe: 1; avoided unsafe: 0; unsafe total: 3; changed support headroom m per root: 0.09765625; promotion checks: gain positive true; no new unsafe false; headroom at least 005 true.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep2.json :: confirmation.simple`. [S-CLAIMS]

#### WM16-PREPLAN-R2-BOUNDARY-PROGRESS

PrePlan: mean progress; value 21.37890625 m per root; comparator frozen ordinary; comparator value 21.39453125; difference -0.015625.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 2. Uncertainty: type paired root percentile bootstrap; level 0.95; lower -0.1016601562; upper 0.06640625; draws 4000; applies to difference.

changes: 27; safe opportunities: 95; safe opportunities captured: 13; new unsafe: 0; avoided unsafe: 1; unsafe total: 1; changed support headroom m per root: 0.1015625; promotion checks: gain positive false; no new unsafe true; headroom at least 005 true.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep2.json :: confirmation.boundary`. [S-CLAIMS]

#### WM16-PREPLAN-R2-FULL-PROGRESS

PrePlan: mean progress; value 21.34765625 m per root; comparator frozen ordinary; comparator value 21.39453125; difference -0.046875.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 2. Uncertainty: type paired root percentile bootstrap; level 0.95; lower -0.09765625; upper 0; draws 4000; applies to difference.

changes: 10; safe opportunities: 95; safe opportunities captured: 2; new unsafe: 0; avoided unsafe: 1; unsafe total: 1; changed support headroom m per root: 0.0234375; promotion checks: gain positive false; no new unsafe true; headroom at least 005 false.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep2.json :: confirmation.full`. [S-CLAIMS]

#### WM16-PREPLAN-R2-LEARNED-VS-FULL

PrePlan: mean progress difference; value 0.0625 m per root; comparator frozen full; comparator value 21.34765625; difference 0.0625.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 2. Uncertainty: type paired root percentile bootstrap; level 0.95; lower 0.01171875; upper 0.12109375; draws 4000; applies to difference.

Scope: This comparator does not replace the ordinary-referenced safety gate.

Source: `study/results/preplan/rep2.json :: confirmation.learned.vs_full`. [S-CLAIMS]

#### WM16-PREPLAN-CAPTURE

PrePlan: safe opportunity capture fraction; value 0.04074074074 fraction; comparator truth-defined available safe opportunities.

Population: independent unit generator_root; independent roots 4608; role confirmation; replicas 3; roots per replica 1536; opportunity denominator 270. Uncertainty: status not recorded for this indexed quantity.

new unsafe: 2.

Scope: Counts aggregate three fixed replicas; no pooled training-distribution inference. The opportunity label requires truth and is not available at inference.

Source: `study/results/diagnostics.json :: preplan`; `study/results/preplan/rep0.json :: confirmation.learned`; `study/results/preplan/rep1.json :: confirmation.learned`; `study/results/preplan/rep2.json :: confirmation.learned`. [S-CLAIMS]

#### WM16-PREPLAN-AGGREGATE-PROGRESS

PrePlan: mean progress difference; value 0.03385416667 m per root; comparator frozen ordinary; difference 0.03385416667.

Population: independent unit generator_root; independent roots 4608; role confirmation; replicas 3; roots per replica 1536. Uncertainty: status not recorded for this indexed quantity.

Scope: Includes unsafe progress. No pooled confidence interval was created.

Source: `study/results/diagnostics.json :: preplan`; `study/results/preplan/rep0.json :: confirmation.learned`; `study/results/preplan/rep1.json :: confirmation.learned`; `study/results/preplan/rep2.json :: confirmation.learned`. [S-CLAIMS]

#### WM16-NATIVE-OUTPUT-EFFECT

Physical native: effect MAE; value 1.770021266 A; comparator frozen output router; comparator value 1.770021266; difference 0.

Population: independent unit generator_root; independent roots 512; role confirmation; repeated structure 8 crossed cells, 2 worlds, 4 commands within each root. Uncertainty: type paired root one-sided percentile bootstrap; level 0.99; upper 0; draws 2000; applies to difference.

Source: `study/results/native/results.json :: stages.confirmation.output`. [S-CLAIMS]

#### WM16-NATIVE-OUTPUT-NULL

Physical native: maximum null cell command mean distortion; value 0.08152196827 A; comparator identity preservation; comparator value 0.

Population: independent unit generator_root; independent roots 512; role confirmation. Uncertainty: type root bootstrap of maximum across null cells and commands; level 0.99; upper 0.1342993621; draws 2000; applies to absolute_metric.

Scope: A maximum of cell means is not a per-root maximum guarantee.

Source: `study/results/native/results.json :: stages.confirmation.output`. [S-CLAIMS]

#### WM16-NATIVE-HYBRID-EFFECT

Physical native: effect MAE; value 1.72219179 A; comparator frozen output router; comparator value 1.770021266; difference -0.04782947545.

Population: independent unit generator_root; independent roots 512; role confirmation; repeated structure 8 crossed cells, 2 worlds, 4 commands within each root. Uncertainty: type paired root one-sided percentile bootstrap; level 0.99; upper -0.02063785241; draws 2000; applies to difference.

Source: `study/results/native/results.json :: stages.confirmation.hybrid`. [S-CLAIMS]

#### WM16-NATIVE-HYBRID-NULL

Physical native: maximum null cell command mean distortion; value 0.08152196827 A; comparator identity preservation; comparator value 0.

Population: independent unit generator_root; independent roots 512; role confirmation. Uncertainty: type root bootstrap of maximum across null cells and commands; level 0.99; upper 0.1342993621; draws 2000; applies to absolute_metric.

Scope: A maximum of cell means is not a per-root maximum guarantee.

Source: `study/results/native/results.json :: stages.confirmation.hybrid`. [S-CLAIMS]

#### WM16-NATIVE-SHRINK-EFFECT

Physical native: effect MAE; value 1.819140294 A; comparator frozen output router; comparator value 1.770021266; difference 0.04911902837.

Population: independent unit generator_root; independent roots 512; role confirmation; repeated structure 8 crossed cells, 2 worlds, 4 commands within each root. Uncertainty: type paired root one-sided percentile bootstrap; level 0.99; upper 0.0760069045; draws 2000; applies to difference.

Source: `study/results/native/results.json :: stages.confirmation.shrink`. [S-CLAIMS]

#### WM16-NATIVE-SHRINK-NULL

Physical native: maximum null cell command mean distortion; value 0.07133172224 A; comparator identity preservation; comparator value 0.

Population: independent unit generator_root; independent roots 512; role confirmation. Uncertainty: type root bootstrap of maximum across null cells and commands; level 0.99; upper 0.1175119418; draws 2000; applies to absolute_metric.

Scope: A maximum of cell means is not a per-root maximum guarantee.

Source: `study/results/native/results.json :: stages.confirmation.shrink`. [S-CLAIMS]

#### WM16-NATIVE-LEARNED-EFFECT

Physical native: effect MAE; value 1.725962879 A; comparator frozen output router; comparator value 1.770021266; difference -0.04405838726.

Population: independent unit generator_root; independent roots 512; role confirmation; repeated structure 8 crossed cells, 2 worlds, 4 commands within each root. Uncertainty: type paired root one-sided percentile bootstrap; level 0.99; upper -0.01691072406; draws 2000; applies to difference.

Source: `study/results/native/results.json :: stages.confirmation.learned`. [S-CLAIMS]

#### WM16-NATIVE-LEARNED-NULL

Physical native: maximum null cell command mean distortion; value 0.07395233056 A; comparator identity preservation; comparator value 0.

Population: independent unit generator_root; independent roots 512; role confirmation. Uncertainty: type root bootstrap of maximum across null cells and commands; level 0.99; upper 0.1262392475; draws 2000; applies to absolute_metric.

Scope: A maximum of cell means is not a per-root maximum guarantee.

Source: `study/results/native/results.json :: stages.confirmation.learned`. [S-CLAIMS]

#### WM16-NATIVE-SIMPLE-EFFECT

Physical native: effect MAE; value 1.738635004 A; comparator frozen output router; comparator value 1.770021266; difference -0.0313862618.

Population: independent unit generator_root; independent roots 512; role confirmation; repeated structure 8 crossed cells, 2 worlds, 4 commands within each root. Uncertainty: type paired root one-sided percentile bootstrap; level 0.99; upper -0.001531695544; draws 2000; applies to difference.

Source: `study/results/native/results.json :: stages.confirmation.simple`. [S-CLAIMS]

#### WM16-NATIVE-SIMPLE-NULL

Physical native: maximum null cell command mean distortion; value 0.07455287941 A; comparator identity preservation; comparator value 0.

Population: independent unit generator_root; independent roots 512; role confirmation. Uncertainty: type root bootstrap of maximum across null cells and commands; level 0.99; upper 0.1289335906; draws 2000; applies to absolute_metric.

Scope: A maximum of cell means is not a per-root maximum guarantee.

Source: `study/results/native/results.json :: stages.confirmation.simple`. [S-CLAIMS]

#### WM16-NATIVE-CALIBRATION

Physical native: effect MAE difference; value -0.05846332334 A; comparator frozen output router; difference -0.05846332334.

Population: independent unit generator_root; independent roots 384; role calibration. Uncertainty: type paired root one-sided percentile bootstrap; level 0.99; upper -0.02800842954; draws 2000.

Source: `study/results/native/results.json :: stages.calibration.learned`. [S-CLAIMS]

#### WM16-NATIVE-COMMAND24

Physical native: effect MAE at 24A; value 2.627432709 A; comparator frozen output router at 24 A; comparator value 2.818750611; difference -0.1913179018.

Population: independent unit generator_root; independent roots 512; role confirmation; command A 24. Uncertainty: status not recorded for this indexed quantity.

Scope: No new command-specific confirmation test was added.

Source: `study/results/diagnostics.json :: native_commands`. [S-CLAIMS]

#### WM16-MAP-SIMPLE-VS-RAW

MAPSCALE primary: ID8 F1; value 0.4332887757 fraction; difference multiply by 100 for percentage points; comparator raw; comparator value 0.425500209; difference 0.007788566705.

Population: independent unit generator_root; independent roots 80; role confirmation; repeated structure 8 ID views averaged within each generator root. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0.004654910223; draws 4000; applies to difference.

Scope: New fitting excludes periodic views but inherited models and development selection have periodic exposure. Primary development and calibration contain no OOD views; their ood_ok field is not an empirical OOD test.

Source: `study/results/mapscale/results.json :: confirmation.simple`. [S-CLAIMS]

#### WM16-MAP-SIMPLE-VS-FULL19

MAPSCALE primary: ID8 F1; value 0.4332887757 fraction; difference multiply by 100 for percentage points; comparator full19; comparator value 0.4332887757; difference 0.

Population: independent unit generator_root; independent roots 80; role confirmation; repeated structure 8 ID views averaged within each generator root. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0; draws 4000; applies to difference.

Scope: New fitting excludes periodic views but inherited models and development selection have periodic exposure. Primary development and calibration contain no OOD views; their ood_ok field is not an empirical OOD test.

Source: `study/results/mapscale/results.json :: confirmation.simple`. [S-CLAIMS]

#### WM16-MAP-SIMPLE-VS-UNION

MAPSCALE primary: ID8 F1; value 0.4332887757 fraction; difference multiply by 100 for percentage points; comparator union; comparator value 0.431583289; difference 0.001705486661.

Population: independent unit generator_root; independent roots 80; role confirmation; repeated structure 8 ID views averaged within each generator root. Uncertainty: type paired root percentile bootstrap; level 0.99; lower -0.0002910055365; draws 4000; applies to difference.

Scope: New fitting excludes periodic views but inherited models and development selection have periodic exposure. Primary development and calibration contain no OOD views; their ood_ok field is not an empirical OOD test.

Source: `study/results/mapscale/results.json :: confirmation.simple`. [S-CLAIMS]

#### WM16-MAP-PAIR-VS-RAW

MAPSCALE primary: ID8 F1; value 0.4347088471 fraction; difference multiply by 100 for percentage points; comparator raw; comparator value 0.425500209; difference 0.009208638072.

Population: independent unit generator_root; independent roots 80; role confirmation; repeated structure 8 ID views averaged within each generator root. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0.00654610164; draws 4000; applies to difference.

Scope: New fitting excludes periodic views but inherited models and development selection have periodic exposure. Primary development and calibration contain no OOD views; their ood_ok field is not an empirical OOD test.

Source: `study/results/mapscale/results.json :: confirmation.pair`. [S-CLAIMS]

#### WM16-MAP-PAIR-VS-FULL19

MAPSCALE primary: ID8 F1; value 0.4347088471 fraction; difference multiply by 100 for percentage points; comparator full19; comparator value 0.4332887757; difference 0.001420071367.

Population: independent unit generator_root; independent roots 80; role confirmation; repeated structure 8 ID views averaged within each generator root. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0.0005748933859; draws 4000; applies to difference.

Scope: New fitting excludes periodic views but inherited models and development selection have periodic exposure. Primary development and calibration contain no OOD views; their ood_ok field is not an empirical OOD test.

Source: `study/results/mapscale/results.json :: confirmation.pair`. [S-CLAIMS]

#### WM16-MAP-PAIR-VS-UNION

MAPSCALE primary: ID8 F1; value 0.4347088471 fraction; difference multiply by 100 for percentage points; comparator union; comparator value 0.431583289; difference 0.003125558028.

Population: independent unit generator_root; independent roots 80; role confirmation; repeated structure 8 ID views averaged within each generator root. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0.001087723731; draws 4000; applies to difference.

Scope: New fitting excludes periodic views but inherited models and development selection have periodic exposure. Primary development and calibration contain no OOD views; their ood_ok field is not an empirical OOD test.

Source: `study/results/mapscale/results.json :: confirmation.pair`. [S-CLAIMS]

#### WM16-MAP-EXTRA-VS-RAW

MAPSCALE primary: ID8 F1; value 0.4354800821 fraction; difference multiply by 100 for percentage points; comparator raw; comparator value 0.425500209; difference 0.009979873115.

Population: independent unit generator_root; independent roots 80; role confirmation; repeated structure 8 ID views averaged within each generator root. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0.007262529396; draws 4000; applies to difference.

Scope: New fitting excludes periodic views but inherited models and development selection have periodic exposure. Primary development and calibration contain no OOD views; their ood_ok field is not an empirical OOD test.

Source: `study/results/mapscale/results.json :: confirmation.extra`. [S-CLAIMS]

#### WM16-MAP-EXTRA-VS-FULL19

MAPSCALE primary: ID8 F1; value 0.4354800821 fraction; difference multiply by 100 for percentage points; comparator full19; comparator value 0.4332887757; difference 0.00219130641.

Population: independent unit generator_root; independent roots 80; role confirmation; repeated structure 8 ID views averaged within each generator root. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0.001312068209; draws 4000; applies to difference.

Scope: New fitting excludes periodic views but inherited models and development selection have periodic exposure. Primary development and calibration contain no OOD views; their ood_ok field is not an empirical OOD test.

Source: `study/results/mapscale/results.json :: confirmation.extra`. [S-CLAIMS]

#### WM16-MAP-EXTRA-VS-UNION

MAPSCALE primary: ID8 F1; value 0.4354800821 fraction; difference multiply by 100 for percentage points; comparator union; comparator value 0.431583289; difference 0.003896793071.

Population: independent unit generator_root; independent roots 80; role confirmation; repeated structure 8 ID views averaged within each generator root. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0.002206719693; draws 4000; applies to difference.

Scope: New fitting excludes periodic views but inherited models and development selection have periodic exposure. Primary development and calibration contain no OOD views; their ood_ok field is not an empirical OOD test.

Source: `study/results/mapscale/results.json :: confirmation.extra`. [S-CLAIMS]

#### WM16-MAP-OOD-PERIODIC_OOD_CLEAN_HIGH

MAPSCALE primary: condition F1; value 0.1788433587 fraction; difference multiply by 100 for percentage points; comparator raw; comparator value 0.425500209; difference -0.2466568503.

Population: independent unit generator_root; independent roots 80; role confirmation; condition periodic_ood_clean_high. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/mapscale/results.json :: confirmation.extra.conditions.periodic_ood_clean_high`. [S-CLAIMS]

#### WM16-MAP-OOD-PERIODIC_OOD_CLEAN_LOW

MAPSCALE primary: condition F1; value 0.1185781024 fraction; difference multiply by 100 for percentage points; comparator raw; comparator value 0.425500209; difference -0.3069221066.

Population: independent unit generator_root; independent roots 80; role confirmation; condition periodic_ood_clean_low. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/mapscale/results.json :: confirmation.extra.conditions.periodic_ood_clean_low`. [S-CLAIMS]

#### WM16-MAP-OOD-PERIODIC_OOD_NOISE_HIGH

MAPSCALE primary: condition F1; value 0.425500209 fraction; difference multiply by 100 for percentage points; comparator raw; comparator value 0.425500209; difference 0.

Population: independent unit generator_root; independent roots 80; role confirmation; condition periodic_ood_noise_high. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/mapscale/results.json :: confirmation.extra.conditions.periodic_ood_noise_high`. [S-CLAIMS]

#### WM16-MAP-OOD-PERIODIC_OOD_NOISE_LOW

MAPSCALE primary: condition F1; value 0.425500209 fraction; difference multiply by 100 for percentage points; comparator raw; comparator value 0.425500209; difference 0.

Population: independent unit generator_root; independent roots 80; role confirmation; condition periodic_ood_noise_low. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/mapscale/results.json :: confirmation.extra.conditions.periodic_ood_noise_low`. [S-CLAIMS]

#### WM16-MAP-FOLLOWUP-VS-RAW

MAPSCALE follow-up: ID8 F1; value 0.4431746872 fraction; difference multiply by 100 for percentage points; comparator raw; comparator value 0.4335537728; difference 0.009620914438.

Population: independent unit generator_root; independent roots 80; role confirmation; namespace distinct follow-up roots. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0.007153087219; draws 4000; applies to difference.

Scope: Separate cohort from primary; 44.317% versus 43.548% is not a paired comparison. Specified after primary results, with fixed models and no new fitting.

Source: `study/results/map_guard/results.json :: stages.confirmation`. [S-CLAIMS]

#### WM16-MAP-FOLLOWUP-VS-FULL19

MAPSCALE follow-up: ID8 F1; value 0.4431746872 fraction; difference multiply by 100 for percentage points; comparator full19; comparator value 0.44267613; difference 0.0004985572423.

Population: independent unit generator_root; independent roots 80; role confirmation; namespace distinct follow-up roots. Uncertainty: type paired root percentile bootstrap; level 0.99; lower -0.0008229473105; draws 4000; applies to difference.

Scope: Separate cohort from primary; 44.317% versus 43.548% is not a paired comparison. Specified after primary results, with fixed models and no new fitting.

Source: `study/results/map_guard/results.json :: stages.confirmation`. [S-CLAIMS]

#### WM16-MAP-FOLLOWUP-VS-UNION

MAPSCALE follow-up: ID8 F1; value 0.4431746872 fraction; difference multiply by 100 for percentage points; comparator union; comparator value 0.4408057574; difference 0.002368929875.

Population: independent unit generator_root; independent roots 80; role confirmation; namespace distinct follow-up roots. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0.0003967497086; draws 4000; applies to difference.

Scope: Separate cohort from primary; 44.317% versus 43.548% is not a paired comparison. Specified after primary results, with fixed models and no new fitting.

Source: `study/results/map_guard/results.json :: stages.confirmation`. [S-CLAIMS]

#### WM16-MAP-FOLLOWUP-VS-V15

MAPSCALE follow-up: ID8 F1; value 0.4431746872 fraction; difference multiply by 100 for percentage points; comparator v15; comparator value 0.4427894376; difference 0.0003852496209.

Population: independent unit generator_root; independent roots 80; role confirmation; namespace distinct follow-up roots. Uncertainty: type paired root percentile bootstrap; level 0.99; lower -0.0002409798935; draws 4000; applies to difference.

Scope: Separate cohort from primary; 44.317% versus 43.548% is not a paired comparison. Specified after primary results, with fixed models and no new fitting.

Source: `study/results/map_guard/results.json :: stages.confirmation`. [S-CLAIMS]

#### WM16-MAP-FOLLOWUP-VS-EXTRA

MAPSCALE follow-up: ID8 F1; value 0.4431746872 fraction; difference multiply by 100 for percentage points; comparator extra; comparator value 0.4447001174; difference -0.001525430148.

Population: independent unit generator_root; independent roots 80; role confirmation; namespace distinct follow-up roots. Uncertainty: type paired root percentile bootstrap; level 0.99; lower -0.002818110759; draws 4000; applies to difference.

Scope: Separate cohort from primary; 44.317% versus 43.548% is not a paired comparison. Specified after primary results, with fixed models and no new fitting.

Source: `study/results/map_guard/results.json :: stages.confirmation`. [S-CLAIMS]

#### WM16-MAP-FOLLOWUP-LEGACY_CLEAN

MAPSCALE follow-up: condition F1; value 0.9681364643 fraction; difference multiply by 100 for percentage points; comparator repair; comparator value 0.9973575295; difference -0.0292210652.

Population: independent unit generator_root; independent roots 80; role confirmation; condition legacy_clean. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/map_guard/results.json :: stages.confirmation.means.legacy_clean`. [S-CLAIMS]

#### WM16-MAP-FOLLOWUP-LEGACY_NOISE

MAPSCALE follow-up: condition F1; value 0.9209856092 fraction; difference multiply by 100 for percentage points; comparator repair; comparator value 0.9277784639; difference -0.006792854648.

Population: independent unit generator_root; independent roots 80; role confirmation; condition legacy_noise. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/map_guard/results.json :: stages.confirmation.means.legacy_noise`. [S-CLAIMS]

#### WM16-OUTPUT-FULL-RESPONSE

Physical output: response MAE; value 1.98692202 A; comparator raw HGB predictor; comparator value 2.049102463; difference -0.0621804436.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200; equal groups [A, B, ordinary, S, T]; roots per group 1600. Uncertainty: status not recorded for this indexed quantity.

Scope: Response MAE uses the A/B response contrast, not factual four-command error. Only natural_transition was the development-selected primary; other arms are ablations or controls.

Source: `study/results/output/confirmation.json :: points.full`. [S-CLAIMS]

#### WM16-OUTPUT-FULL-MSE

Physical output: factual MSE difference; value -0.01064236937 A^2; comparator raw HGB predictor; difference -0.01064236937.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/output/confirmation.json :: points.full.mse_delta_a2`. [S-CLAIMS]

#### WM16-OUTPUT-FULL-TAIL

Physical output: tail event count; value 299 roots; comparator raw HGB predictor; comparator value 287; difference 12.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Scope: Tail event is any absolute error above 7 A across both worlds and all commands. A smaller confirmation count does not erase a failed calibration gate.

Source: `study/results/output/confirmation.json :: points.full`. [S-CLAIMS]

#### WM16-OUTPUT-FROZEN15-RESPONSE

Physical output: response MAE; value 2.010436766 A; comparator raw HGB predictor; comparator value 2.049102463; difference -0.03866569691.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200; equal groups [A, B, ordinary, S, T]; roots per group 1600. Uncertainty: status not recorded for this indexed quantity.

Scope: Response MAE uses the A/B response contrast, not factual four-command error. Only natural_transition was the development-selected primary; other arms are ablations or controls.

Source: `study/results/output/confirmation.json :: points.frozen15`. [S-CLAIMS]

#### WM16-OUTPUT-FROZEN15-MSE

Physical output: factual MSE difference; value -0.01421338606 A^2; comparator raw HGB predictor; difference -0.01421338606.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/output/confirmation.json :: points.frozen15.mse_delta_a2`. [S-CLAIMS]

#### WM16-OUTPUT-FROZEN15-TAIL

Physical output: tail event count; value 285 roots; comparator raw HGB predictor; comparator value 287; difference -2.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Scope: Tail event is any absolute error above 7 A across both worlds and all commands. A smaller confirmation count does not erase a failed calibration gate.

Source: `study/results/output/confirmation.json :: points.frozen15`. [S-CLAIMS]

#### WM16-OUTPUT-FROZEN12-RESPONSE

Physical output: response MAE; value 1.984424532 A; comparator raw HGB predictor; comparator value 2.049102463; difference -0.06467793178.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200; equal groups [A, B, ordinary, S, T]; roots per group 1600. Uncertainty: status not recorded for this indexed quantity.

Scope: Response MAE uses the A/B response contrast, not factual four-command error. Only natural_transition was the development-selected primary; other arms are ablations or controls.

Source: `study/results/output/confirmation.json :: points.frozen12`. [S-CLAIMS]

#### WM16-OUTPUT-FROZEN12-MSE

Physical output: factual MSE difference; value -0.004011067322 A^2; comparator raw HGB predictor; difference -0.004011067322.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/output/confirmation.json :: points.frozen12.mse_delta_a2`. [S-CLAIMS]

#### WM16-OUTPUT-FROZEN12-TAIL

Physical output: tail event count; value 290 roots; comparator raw HGB predictor; comparator value 287; difference 3.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Scope: Tail event is any absolute error above 7 A across both worlds and all commands. A smaller confirmation count does not erase a failed calibration gate.

Source: `study/results/output/confirmation.json :: points.frozen12`. [S-CLAIMS]

#### WM16-OUTPUT-NATURAL_OLD-RESPONSE

Physical output: response MAE; value 2.005168196 A; comparator raw HGB predictor; comparator value 2.049102463; difference -0.04393426743.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200; equal groups [A, B, ordinary, S, T]; roots per group 1600. Uncertainty: status not recorded for this indexed quantity.

Scope: Response MAE uses the A/B response contrast, not factual four-command error. Only natural_transition was the development-selected primary; other arms are ablations or controls.

Source: `study/results/output/confirmation.json :: points.natural_old`. [S-CLAIMS]

#### WM16-OUTPUT-NATURAL_OLD-MSE

Physical output: factual MSE difference; value -0.01814707458 A^2; comparator raw HGB predictor; difference -0.01814707458.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/output/confirmation.json :: points.natural_old.mse_delta_a2`. [S-CLAIMS]

#### WM16-OUTPUT-NATURAL_OLD-TAIL

Physical output: tail event count; value 287 roots; comparator raw HGB predictor; comparator value 287; difference 0.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Scope: Tail event is any absolute error above 7 A across both worlds and all commands. A smaller confirmation count does not erase a failed calibration gate.

Source: `study/results/output/confirmation.json :: points.natural_old`. [S-CLAIMS]

#### WM16-OUTPUT-NATURAL_TRANSITION-RESPONSE

Physical output: response MAE; value 2.005790216 A; comparator raw HGB predictor; comparator value 2.049102463; difference -0.04331224694.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200; equal groups [A, B, ordinary, S, T]; roots per group 1600. Uncertainty: type stratified paired root bootstrap; level 0.95; lower -0.0492908602; upper -0.03726990241; draws 20000; applies to difference.

Scope: Response MAE uses the A/B response contrast, not factual four-command error. Only natural_transition was the development-selected primary; other arms are ablations or controls.

Source: `study/results/output/confirmation.json :: points.natural_transition`. [S-CLAIMS]

#### WM16-OUTPUT-NATURAL_TRANSITION-MSE

Physical output: factual MSE difference; value -0.01818586799 A^2; comparator raw HGB predictor; difference -0.01818586799.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: estimate -0.01818586799; ci95 [-0.02165337433, -0.01471061666]; one sided upper -0.01471061666; upper quantile 0.975; bootstrap repetitions 20000; n roots 8000.

Source: `study/results/output/confirmation.json :: points.natural_transition.mse_delta_a2`. [S-CLAIMS]

#### WM16-OUTPUT-NATURAL_TRANSITION-TAIL

Physical output: tail event count; value 284 roots; comparator raw HGB predictor; comparator value 287; difference -3.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: threshold a 7; candidate risk 0.0355; baseline risk 0.035875; risk delta -0.000375; conservative one sided 95 upper 0.003545798503; margin probability 0.005; pass true; group rows [group A; n 1600; candidate events 27; baseline events 27; harm count 0; avoid count 0; risk delta 0; harm upper 0.003305971556; avoid lower 0, group B; n 1600; candidate events 2; baseline events 2; harm count 0; avoid count 0; risk delta 0; harm upper 0.003305971556; avoid lower 0, group ordinary; n 1600; candidate events 6; baseline events 6; harm count 0; avoid count 0; risk delta 0; harm upper 0.003305971556; avoid lower 0, group S; n 1600; candidate events 124; baseline events 125; harm count 1; avoid count 2; risk delta -0.000625; harm upper 0.004634510736; avoid lower 6.470222181e-05, group T; n 1600; candidate events 125; baseline events 127; harm count 0; avoid count 2; risk delta -0.00125; harm upper 0.003305971556; avoid lower 6.470222181e-05]; binomial tail alpha 0.005; zero discordance upper at this n 0.003305971556.

Scope: Tail event is any absolute error above 7 A across both worlds and all commands. A smaller confirmation count does not erase a failed calibration gate.

Source: `study/results/output/confirmation.json :: points.natural_transition`. [S-CLAIMS]

#### WM16-OUTPUT-ENRICHED_OLD-RESPONSE

Physical output: response MAE; value 2.005856978 A; comparator raw HGB predictor; comparator value 2.049102463; difference -0.04324548562.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200; equal groups [A, B, ordinary, S, T]; roots per group 1600. Uncertainty: status not recorded for this indexed quantity.

Scope: Response MAE uses the A/B response contrast, not factual four-command error. Only natural_transition was the development-selected primary; other arms are ablations or controls.

Source: `study/results/output/confirmation.json :: points.enriched_old`. [S-CLAIMS]

#### WM16-OUTPUT-ENRICHED_OLD-MSE

Physical output: factual MSE difference; value -0.01990699022 A^2; comparator raw HGB predictor; difference -0.01990699022.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/output/confirmation.json :: points.enriched_old.mse_delta_a2`. [S-CLAIMS]

#### WM16-OUTPUT-ENRICHED_OLD-TAIL

Physical output: tail event count; value 282 roots; comparator raw HGB predictor; comparator value 287; difference -5.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Scope: Tail event is any absolute error above 7 A across both worlds and all commands. A smaller confirmation count does not erase a failed calibration gate.

Source: `study/results/output/confirmation.json :: points.enriched_old`. [S-CLAIMS]

#### WM16-OUTPUT-ENRICHED_TRANSITION-RESPONSE

Physical output: response MAE; value 2.005543135 A; comparator raw HGB predictor; comparator value 2.049102463; difference -0.04355932786.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200; equal groups [A, B, ordinary, S, T]; roots per group 1600. Uncertainty: status not recorded for this indexed quantity.

Scope: Response MAE uses the A/B response contrast, not factual four-command error. Only natural_transition was the development-selected primary; other arms are ablations or controls.

Source: `study/results/output/confirmation.json :: points.enriched_transition`. [S-CLAIMS]

#### WM16-OUTPUT-ENRICHED_TRANSITION-MSE

Physical output: factual MSE difference; value -0.02001430624 A^2; comparator raw HGB predictor; difference -0.02001430624.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/output/confirmation.json :: points.enriched_transition.mse_delta_a2`. [S-CLAIMS]

#### WM16-OUTPUT-ENRICHED_TRANSITION-TAIL

Physical output: tail event count; value 282 roots; comparator raw HGB predictor; comparator value 287; difference -5.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Scope: Tail event is any absolute error above 7 A across both worlds and all commands. A smaller confirmation count does not erase a failed calibration gate.

Source: `study/results/output/confirmation.json :: points.enriched_transition`. [S-CLAIMS]

#### WM16-OUTPUT-PRIMARY-VS-FROZEN12

Physical output: response MAE difference; value 0.02136568484 A; comparator frozen12; comparator value 1.984424532; difference 0.02136568484.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200. Uncertainty: type stratified paired root bootstrap; level 0.95; lower 0.01592253953; upper 0.0268753539; draws 20000; applies to difference.

Source: `study/results/output/confirmation.json :: response_minus_control.frozen12`. [S-CLAIMS]

#### WM16-OUTPUT-PRIMARY-VS-FROZEN15

Physical output: response MAE difference; value -0.004646550031 A; comparator frozen15; comparator value 2.010436766; difference -0.004646550031.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200. Uncertainty: type stratified paired root bootstrap; level 0.95; lower -0.009547101185; upper 0.0002313240227; draws 20000; applies to difference.

Source: `study/results/output/confirmation.json :: response_minus_control.frozen15`. [S-CLAIMS]

#### WM16-OUTPUT-PRIMARY-VS-FULL

Physical output: response MAE difference; value 0.01886819666 A; comparator full; comparator value 1.98692202; difference 0.01886819666.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200. Uncertainty: type stratified paired root bootstrap; level 0.95; lower 0.0136981918; upper 0.02402414956; draws 20000; applies to difference.

Source: `study/results/output/confirmation.json :: response_minus_control.full`. [S-CLAIMS]

#### WM16-OUTPUT-CALIBRATION-TAIL

Physical output: tail event count; value 70 roots; comparator raw HGB predictor; comparator value 69; difference 1.

Population: independent unit generator_root; independent roots 2000; role calibration; roots per group 400. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/output/calibration.json :: points.natural_transition`. [S-CLAIMS]

#### WM16-TWIN-WIDE_20

TwinResolve: mean objective; value 16.73292691 simulator objective units; comparator on_cost; comparator value 16.73251198; difference 0.0004149268451.

Population: independent unit generator_root; independent roots 96; role confirmation; repeated structure 3 fixed checkpoints and 32 common futures per root. Uncertainty: type paired root bootstrap after checkpoint averaging; upper quantile 0.9916666667; upper 0.00145617456; draws 4000; applies to difference.

Scope: Lower is better. The objective is not dollars or measured real energy savings. Equal selected-future budget does not establish reduced simulator runtime.

Source: `study/results/twin/confirmation.json :: points.wide_20`. [S-CLAIMS]

#### WM16-TWIN-WIDE_36

TwinResolve: mean objective; value 16.73416773 simulator objective units; comparator on_cost; comparator value 16.73251198; difference 0.001655750478.

Population: independent unit generator_root; independent roots 96; role confirmation; repeated structure 3 fixed checkpoints and 32 common futures per root. Uncertainty: type paired root bootstrap after checkpoint averaging; upper quantile 0.9916666667; upper 0.004312648703; draws 4000; applies to difference.

Scope: Lower is better. The objective is not dollars or measured real energy savings. Equal selected-future budget does not establish reduced simulator runtime.

Source: `study/results/twin/confirmation.json :: points.wide_36`. [S-CLAIMS]

#### WM16-TWIN-DEEP_20

TwinResolve: mean objective; value 16.73361961 simulator objective units; comparator on_cost; comparator value 16.73251198; difference 0.001107629445.

Population: independent unit generator_root; independent roots 96; role confirmation; repeated structure 3 fixed checkpoints and 32 common futures per root. Uncertainty: type paired root bootstrap after checkpoint averaging; upper quantile 0.9916666667; upper 0.003981446011; draws 4000; applies to difference.

Scope: Lower is better. The objective is not dollars or measured real energy savings. Equal selected-future budget does not establish reduced simulator runtime.

Source: `study/results/twin/confirmation.json :: points.deep_20`. [S-CLAIMS]

#### WM16-TWIN-DEEP_36

TwinResolve: mean objective; value 16.73351203 simulator objective units; comparator on_cost; comparator value 16.73251198; difference 0.001000047412.

Population: independent unit generator_root; independent roots 96; role confirmation; repeated structure 3 fixed checkpoints and 32 common futures per root. Uncertainty: type paired root bootstrap after checkpoint averaging; upper quantile 0.9916666667; upper 0.004005796153; draws 4000; applies to difference.

Scope: Lower is better. The objective is not dollars or measured real energy savings. Equal selected-future budget does not establish reduced simulator runtime.

Source: `study/results/twin/confirmation.json :: points.deep_36`. [S-CLAIMS]

#### WM16-TWIN-ADAPTIVE_20

TwinResolve: mean objective; value 16.73362216 simulator objective units; comparator on_cost; comparator value 16.73251198; difference 0.001110180159.

Population: independent unit generator_root; independent roots 96; role confirmation; repeated structure 3 fixed checkpoints and 32 common futures per root. Uncertainty: type paired root bootstrap after checkpoint averaging; upper quantile 0.9916666667; upper 0.003640416757; draws 4000; applies to difference.

Scope: Lower is better. The objective is not dollars or measured real energy savings. Equal selected-future budget does not establish reduced simulator runtime.

Source: `study/results/twin/confirmation.json :: points.adaptive_20`. [S-CLAIMS]

#### WM16-TWIN-ADAPTIVE_36

TwinResolve: mean objective; value 16.7332705 simulator objective units; comparator on_cost; comparator value 16.73251198; difference 0.0007585216715.

Population: independent unit generator_root; independent roots 96; role confirmation; repeated structure 3 fixed checkpoints and 32 common futures per root. Uncertainty: type paired root bootstrap after checkpoint averaging; upper quantile 0.9916666667; upper 0.002914064734; draws 4000; applies to difference.

Scope: Lower is better. The objective is not dollars or measured real energy savings. Equal selected-future budget does not establish reduced simulator runtime.

Source: `study/results/twin/confirmation.json :: points.adaptive_36`. [S-CLAIMS]

#### WM16-TWIN-PRIMARY-VS-NO_QUERY

TwinResolve: mean objective difference; value -0.0008406966686 simulator objective units; comparator no_query; comparator value 16.73446286; difference -0.0008406966686.

Population: independent unit generator_root; independent roots 96; role confirmation; checkpoints 3. Uncertainty: type paired root bootstrap after checkpoint averaging; upper quantile 0.9916666667; upper 0.002259364024; draws 4000; applies to difference.

Source: `study/results/twin/confirmation.json :: points.adaptive_20.contrasts.no_query`. [S-CLAIMS]

#### WM16-TWIN-PRIMARY-VS-TEACHER

TwinResolve: mean objective difference; value 0.0007240055323 simulator objective units; comparator teacher; comparator value 16.73289816; difference 0.0007240055323.

Population: independent unit generator_root; independent roots 96; role confirmation; checkpoints 3. Uncertainty: type paired root bootstrap after checkpoint averaging; upper quantile 0.9916666667; upper 0.003229935333; draws 4000; applies to difference.

Source: `study/results/twin/confirmation.json :: points.adaptive_20.contrasts.teacher`. [S-CLAIMS]

#### WM16-TWIN-SYMMETRIC-OPTIMISM

TwinResolve: symmetric selection optimism; value 0.003044946147 simulator objective units; comparator practical improvement target; comparator value 0.001.

Population: independent unit generator_root; independent roots 96; role confirmation; checkpoints 3; future halves [16, 16]. Uncertainty: status not recorded for this indexed quantity.

Scope: This differs from the raw one-direction oracle_optimism field, which includes half-specific loss-level shifts. A diagnostic of simulator selection noise is not proof that noise is the only failure cause.

Source: `study/results/diagnostics.json :: twin_symmetric_optimism.confirmation`. [S-CLAIMS]

#### WM16-TWIN-SPLIT-AGREEMENT

TwinResolve: split future oracle action agreement; value 0.7673611111 fraction; comparator two disjoint 16-future halves.

Population: independent unit generator_root; independent roots 96; role confirmation; checkpoints 3; compared checkpoint root pairs 288. Uncertainty: status not recorded for this indexed quantity.

Scope: The 288 checkpoint-root pairs are not 288 independent generator roots.

Source: `study/results/twin/confirmation.json :: split_oracle_choice_agreement`. [S-CLAIMS]


### D2 Historical performance records

#### H02-PRE-POINT v0.02 PrePlan

History-only kinematic residual predictor reduced valid-timestamp ADE through eight seconds by 3.53% relative to quadratic history.

metric: ADE; unit: m; baseline: 2.141592; candidate: 2.066033; difference: -0.075559; relative reduction percent: 3.53; interval: [-0.109766, -0.043435]; interval type: descriptive paired-scene 95% bootstrap difference; confirmation roots: 256; data: synthetic scenes; status: point-forecast research signal; qualification: The 90% simultaneous coverage target and meaningful planning gain were not established. This is not the historical WOMD/P77 result.. [S-HCLAIMS]

#### H07-MAP-DIRECT v0.07 MAPSCALE

With controlled frozen bins and three training draws, the direct ensemble exceeded the residual ensemble by 0.043420 F1 percentage points at locked thresholds.

metric: root F1 difference; unit: percentage points; difference: 0.04342; interval: [0.030406, 0.056437]; interval type: four-family adjusted paired-root interval; confirmation roots: 200; data: synthetic segmentation source; status: bounded comparison improvement; qualification: The mean score ensemble is the estimand. Temporal versus current-only benefit was larger at 1.500931 pp, and no general superiority of the model class was established.. [S-HCLAIMS]

#### H09-MAP-CENTERED v0.09 MAPSCALE

Invariant features and centered utility improved F1 over a simple fallback by 0.156575 percentage points.

metric: root F1 difference; unit: percentage points; difference: 0.156575; interval: [0.030219, 0.285432]; interval type: descriptive 95% paired-root interval; confirmation roots: 80; data: fresh synthetic roots; equal mixture of four conditions; status: bounded pilot signal; qualification: The gain was concentrated in clean-injected conditions; three other condition means were lower. Only one training draw was tested.. [S-HCLAIMS]

#### H10-MAP-REPAIR v0.10 MAPSCALE

Photometric reference repair with the retained fallback improved F1 by 0.464794 percentage points over the original fallback.

metric: root F1; unit: fraction for absolute values; percentage points for difference; baseline: 0.959851097; candidate: 0.964499042; difference pp: 0.464794; interval pp: [0.401119, 0.52258]; confirmation roots: 80; data: fresh synthetic main test roots; status: same-cohort controlled improvement; qualification: No new model fitting. The learned v0.09 selector was worse than this stronger comparator on the same test roots.. [S-HCLAIMS]

#### H11-MAP-ROUTER v0.11 MAPSCALE

A 19-feature observable raw/repair router improved F1 over fixed repair in four periodic stress conditions while retaining identical masks in the four main conditions.

metric: root F1; unit: fraction for absolute values; percentage points for difference; confirmation roots: 100; data: synthetic; eight dependent condition views per root; status: defined research gate passed; conditions: [condition periodic_id; baseline 0.187124378; candidate 0.430152095; difference pp 24.302772; adjusted lower pp 22.461805; negative roots 0, condition periodic_noise_id; baseline 0.202611349; candidate 0.42980106; difference pp 22.718971; adjusted lower pp 21.693034; negative roots 0, condition periodic_ood; baseline 0.199507538; candidate 0.43034887; difference pp 23.084133; adjusted lower pp 21.022356; negative roots 1, condition periodic_noise_ood; baseline 0.201024361; candidate 0.426916317; difference pp 22.589196; adjusted lower pp 21.318929; negative roots 0]; interval type: 20,000 stratified paired-root bootstrap; one-sided alpha 0.05/8; main unchanged root condition views: 400; qualification: The unchanged views are 100 roots times four conditions, not 400 independent roots. The parameter holdout concerns wavelengths 3/5 versus 2/4; it is not a new corruption family or field evaluation. Raw-route availability and learned selection were assessed together.. [S-HCLAIMS]

#### H11-NATIVE-CONTROLS v0.11 Physical native

A selected frozen factual checkpoint and weighted subspace passed the specified effect and mean-identity criteria in calibration and confirmation.

metric: effect MAE difference and identity MAE; unit: A; checkpoint: 97; alpha: 0.1; rank: 2; effect mae: 2.717142; identity mae: 0.03878; effect roots: 512; identity roots: 256; confirmation roots total: 768; comparisons: [control no-op; effect difference -0.235204; adjusted upper -0.215944, control same-alpha random subspace; effect difference -0.305175; adjusted upper -0.28206, control same-alpha orthogonal subspace; effect difference -0.188432; adjusted upper -0.173837]; interval type: one-sided bootstrap quantile 1-0.05/12 across six endpoints and two representations; status: selected-checkpoint research gate passed; qualification: No encoder, adapter, or subspace was newly learned in this version. Controls match alpha, not achieved distortion. Mean protection is not per-root protection; 27/256 identity-root means exceeded 0.1 A.. [S-HCLAIMS]

#### H12-NATIVE-OUTPUT v0.12 Physical native

The stronger matched-output comparison did not establish the prescribed native advantage.

metric: effect MAE; unit: A; baseline: 2.764414002; candidate: 2.741013147; difference: -0.023400855; adjusted upper: -0.015322172; required upper below: -0.02; status: replacement criterion failed; qualification: This later result does not erase the v0.11 same-alpha comparisons; it answers a stronger comparator question on a new cohort.. [S-HCLAIMS]

#### H13-NATIVE-ROTATION v0.13 Physical native

A conditional 34-parameter hidden rotation reduced effect MAE relative to an equal-input, equal-parameter output comparator on diagnostic 16/24 A confirmation.

metric: effect MAE; unit: A; baseline: 1.627005; candidate: 1.483341; difference: -0.143664; adjusted upper: -0.109109; bootstrap quantile: 0.9975; confirmation roots: 768; data: new diagnostic synthetic confirmation roots; commands 16/24 A; status: condition-specific diagnostic improvement; not adopted; qualification: Earlier development and calibration failed. Confirmation null upper 0.110818 A exceeded 0.1 A although its maximum mean point estimate 0.087614 A did not. These commands had prior adapter exposure. Equal parameter count does not prove identical function class or computation.. [S-HCLAIMS]


### D3 Original report records

#### OPC-01 Frozen taper transfer to UK current forecasting

Candidate US-fixed taper extrapolation; comparator capped persistence. Population and independence: chargers 249; sessions 1469; windows 16898; primary inference unit session; week/device sensitivity also reported.

metric: next-five-minute current MAE; unit: A; comparator value: 0.492; candidate value: 0.416; favorable direction: lower_is_better; reported difference: -0.0757; uncertainty: interval [-0.0917, -0.0605]; orientation candidate_minus_comparator; status reported_in_original_document; confidence level not established in the checked source passage; additional intervals: week [-0.0919, -0.0612]; device [-0.0947, -0.0588]; reported relative reduction percent: 15.4.

Scope: Retrospective geographic/operating transfer, not prospective deployment. 

Controls: Later locally trained recent-measurement residual is a separate study; restart windows were not improved.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 6, 24. [S-PC; S-SUPPLEMENT]

#### OPC-02 Recent-measurement UK residual forecasting

Candidate recent current, age and trend residual; comparator locally retrained gated residual. Population and independence: heldout chargers 60; sessions 631; windows 3461; primary inference unit session; only 3 chargers/18 sessions were absent from every earlier project round.

metric: session-equal current MAE; unit: A; comparator value: 0.469401; candidate value: 0.407804; favorable direction: lower_is_better; difference from printed values: -0.061597; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 13.1.

metric: current MAE versus taper; unit: A; comparator value: 0.501052; candidate value: 0.407804; favorable direction: lower_is_better; difference from printed values: -0.093248; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 18.6.

Scope: Measured-current forecasting under eligible observed-history conditions. 

Controls: The local gated residual is the 13.1% comparator; taper is the distinct 18.6% comparator.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 8, 9, 24. [S-PC; S-SUPPLEMENT]

#### OPC-03 UK severe-error and tail reductions

Candidate recent-measurement residual; comparator taper rule. Population and independence: sessions 631; windows 3461; primary inference unit same held-out session cohort as OPC-02.

metric: error at least 2 A; unit: percent; comparator value: 7.1; candidate value: 5.42; favorable direction: lower_is_better; difference from printed values: -1.68; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: 95th percentile absolute error; unit: A; comparator value: 3.046; candidate value: 2.117; favorable direction: lower_is_better; difference from printed values: -0.929; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Same-cohort tail evidence, not a separate experiment from the field MAE result. 

Controls: No general tail guarantee or fault-label validation is provided.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 8, 24. [S-PC; S-SUPPLEMENT]

#### OPC-04 Predicting large current drops

Candidate two-stage drop classifier; comparator training-prevalence probability. Population and independence: primary inference unit held-out UK charger/session cohort; event denominators are not separately specified in the headline passage.

metric: Brier score; unit: probability-squared; comparator value: 0.083; candidate value: 0.047; favorable direction: lower_is_better; difference from printed values: -0.036; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: precision; unit: percent; candidate value: 75.4; favorable direction: higher_is_better; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: recall; unit: percent; candidate value: 54.9; favorable direction: higher_is_better; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: average precision; unit: fraction; candidate value: 0.648; favorable direction: higher_is_better; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Prediction of at least 2 A current drops; not causal fault diagnosis. 

Controls: The comparator is constant prevalence, not a strongest alternative drop classifier.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 8, 24. [S-PC; S-SUPPLEMENT]

#### OPC-05 Robust BMS effect inference and interval width

Candidate heavy-tailed BMS observation treatment; comparator standard BMS treatment. Population and independence: synthetic roots 1152; conditions 6; primary inference unit physical root; two effects and condition views remain linked.

metric: effect MAE; unit: A; comparator value: 0.827; candidate value: 0.759; favorable direction: lower_is_better; difference from printed values: -0.068; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: mean interval width; unit: A; comparator value: 10.803; candidate value: 7.091; favorable direction: lower_is_better; difference from printed values: -3.712; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: joint coverage; unit: percent; comparator value: 97; candidate value: 95.1; favorable direction: target_coverage_with_width_tradeoff; difference from printed values: -1.9; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Point error and width improved with pooled coverage near the stated target. Coverage decreased from 97.0% and is reported alongside the width gain.

Controls: Law-shift coverage was 91.1%; this is not uniform conditional coverage.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 8, 19, 25. [S-PC; S-SUPPLEMENT]

#### OPC-06 Independent acceptance sensing improves selective sign reports

Candidate independent P measurement, noise SD 1 A; comparator extra-history sensing at the same unit sensor cost. Population and independence: effects 2304; primary inference unit physical scenarios; paired effects must not be treated as independent roots; paired report overlap both policies report 440; extra history only 102; P measurement only 326; errors on shared reports extra history 5; errors on shared reports P measurement 2.

metric: sign report coverage; unit: percent; comparator value: 23.52430556; candidate value: 33.24652778; favorable direction: higher_is_better; difference from printed values: 9.722222222; uncertainty: interval [7.94, 11.46]; orientation candidate_minus_comparator_percentage_points; status reported_in_original_document; confidence level not established in the checked source passage; unit percentage_points; method paired, condition-stratified intervals; source passage Physical report p.11, Sensor witness and sensitivity of the result.

metric: error among reported signs; unit: percent; comparator value: 3.505535055; candidate value: 1.305483029; favorable direction: lower_is_better; difference from printed values: -2.200052027; uncertainty: interval [-3.87, -0.57]; orientation candidate_minus_comparator_percentage_points; status reported_in_original_document; confidence level not established in the checked source passage; unit percentage_points; method paired, condition-stratified intervals; source passage Physical report p.11, Sensor witness and sensitivity of the result.

metric: reported signs; unit: count; comparator value: 542; candidate value: 766; favorable direction: higher_is_better; difference from printed values: 224; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: wrong reported signs; unit: count; comparator value: 19; candidate value: 10; favorable direction: lower_is_better; difference from printed values: -9; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Synthetic information-acquisition comparison with stated sensor noise and cost. This comparison adds an observation. It does not isolate a better model under identical information.

Controls: Pre-taper history reports 808 signs with 16 errors; it has higher coverage than P sensing but higher conditional error.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 10, 11, 19, 24. [S-PC; S-SUPPLEMENT]

#### OPC-07 Residual on direct physics improves both-sign recovery

Candidate physical inversion plus linear residual; comparator physical inversion. Population and independence: fresh roots per law 1536; eligible base pairs 256; eligible two term pairs 260; primary inference unit root; accuracy restricted to eligible opposing-effect pairs.

metric: base-law both-sign accuracy; unit: percent; comparator value: 73.8; candidate value: 80.9; favorable direction: higher_is_better; difference from printed values: 7.1; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: two-term-law both-sign accuracy; unit: percent; comparator value: 43.1; candidate value: 56.2; favorable direction: higher_is_better; difference from printed values: 13.1; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Specific sign-recovery gains on simulated nominal and separate two-term laws. 

Controls: Frozen target axes recovered both signs on 0/256 and 0/260; the gain belongs to physics plus residual, not uniquely to neural axes.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 10, 11, 19, 24. [S-PC; S-SUPPLEMENT]

#### OPC-08 Additional P measurement improves P-effect accuracy

Candidate independent P sensor; comparator history-only estimator in the ordinary-root comparison. Population and independence: ordinary roots 2048; primary inference unit root.

metric: P-effect MAE; unit: A; comparator value: 1.521; candidate value: 0.788; favorable direction: lower_is_better; difference from printed values: -0.733; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: factual MAE; unit: A; comparator value: 0.42; candidate value: 0.495; favorable direction: lower_is_better; difference from printed values: 0.075; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Additional information helps the P-effect target. 

Controls: Factual prediction worsens; this is not a simultaneous overall-accuracy improvement.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 20. [S-PC; S-SUPPLEMENT]

#### OPC-09 Batch gain plus diversity at a fixed label budget

Candidate batch retraining-gain model plus diversity; comparator uniform random acquisition. Population and independence: evaluation pools 6; acquired roots 819; updates 200; primary inference unit independent pool; test roots nested within the evaluated designs.

metric: OOD MAE at fixed updates; unit: A; comparator value: 0.792; candidate value: 0.739; favorable direction: lower_is_better; difference from printed values: -0.053; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 6.7.

metric: warmed equal-time MAE; unit: A; comparator value: 0.792; candidate value: 0.755; favorable direction: lower_is_better; reported difference: -0.037; uncertainty: interval [-0.063, -0.013]; orientation candidate_minus_comparator; status reported_in_original_document; confidence level not established in the checked source passage.

Scope: Reusable scorer with its development cost accounted for separately. 

Controls: Gain-only is 0.823 A. Charging first scorer-development cost to a single short run eliminates the claimed efficiency advantage.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 8, 9, 19, 25. [S-PC; S-SUPPLEMENT]

#### OPC-10 Frozen acquisition scorer under a new battery law

Candidate frozen batch-gain plus diversity; comparator uniform random acquisition. Population and independence: evaluation pools 6; acquired roots 819; improved pools 4; primary inference unit pool.

metric: OOD MAE; unit: A; comparator value: 0.8469; candidate value: 0.7626; favorable direction: lower_is_better; difference from printed values: -0.0843; uncertainty: interval [-0.1668, -0.0009]; orientation candidate_minus_comparator; status reported_in_original_document; confidence level not established in the checked source passage; reported relative reduction percent: 9.96; pool sign flip p value: 0.156.

Scope: New-law, fixed-budget evidence with reused scorers. 

Controls: Only 4/6 pools improve; exact sign-flip evidence is weaker than the printed root-bootstrap interval. No unique annotation-saving rate is established.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 11, 19, 25. [S-PC; S-SUPPLEMENT]

#### OPC-11 Shared physical state with coordinate-swap supervision

Candidate SharedSwap; comparator LegacyAllEdges. Population and independence: base law ood roots 10368; training seeds 3; primary inference unit physical root; seeds are fixed model repeats.

metric: OOD factual MAE at equal updates; unit: A; comparator value: 0.667041; candidate value: 0.446862; favorable direction: lower_is_better; difference from printed values: -0.220179; uncertainty: interval [0.206, 0.233]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level not established in the checked source passage; reported relative reduction percent: 33.

metric: gain versus SharedEdges; unit: A; favorable direction: lower_is_better; reported difference: 0.051; uncertainty: interval [0.048, 0.055]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level not established in the checked source passage.

Scope: Canonical synthetic run at equal update count; F and J registered claims passed. 

Controls: Untrained matched 256-candidate physics: 0.446429 A; larger inverse: 0.400061 A. Equal-CPU composite claims fail. Both-sign/null/mediation claims fail.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 12, 19, 20. [S-PC; S-SUPPLEMENT]

#### OPC-12 Same-case joint sign and factual gain

Candidate SharedSwap; comparator SharedEdges. Population and independence: base eligible roots 2228; alternate eligible roots 1965; primary inference unit eligible root with cause-pair groups equally weighted.

metric: joint wins minus joint losses; unit: percentage points; favorable direction: higher_is_better; reported difference: 3.76; uncertainty: interval [2.85, 4.65]; orientation candidate_net_gain; status reported_in_original_document; confidence level not established in the checked source passage; joint win percent: 6.4; joint loss percent: 2.64.

Scope: Gain requires both opposite signs newly correct and factual improvement at least 0.10 A on the same eligible root. 

Controls: Different comparator and eligible population from the 33% OOD MAE claim; larger inverse is stronger on base-law both-sign accuracy.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 12, 13, 20. [S-PC; S-SUPPLEMENT]

#### OPC-13 Adaptive dense search cost-quality tradeoff

Candidate expand half of cases to dense search; comparator uniform 4096-continuous-candidate search. Population and independence: primary inference unit whole-test CPU run; shuffled blocks of 48 used for allocation; candidate counts 1024 or 4096 continuous candidates plus 72 discrete candidates.

metric: median whole-test CPU time; unit: s; comparator value: 6.42; candidate value: 4.77; favorable direction: lower_is_better; difference from printed values: -1.65; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 25.7.

metric: effect MAE; unit: A; comparator value: 0.7652; candidate value: 0.7708; favorable direction: lower_is_better; difference from printed values: 0.0056; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Shared-host measured cost-quality tradeoff. 

Controls: Count-matched uniform contrast is uncertain: delta -0.0416 A, interval [-0.0846,+0.0023]. Lower time comes with slightly higher error.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 10, 25. [S-PC; S-SUPPLEMENT]

#### OPC-14 Targeted rank-two correction of the native model

Candidate targeted rank-two additive correction; comparator frozen native predictor. Population and independence: high supply challenge roots 2048; final total roots 7168; primary inference unit root; three fixed seeds.

metric: high-supply factual MAE; unit: A; comparator value: 3.308471; candidate value: 2.811396; favorable direction: lower_is_better; difference from printed values: -0.497075; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: roots improved at least 0.10 A; unit: percent; candidate value: 91.46; favorable direction: higher_is_better; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: roots worsened at least 0.10 A; unit: percent; candidate value: 1.46; favorable direction: lower_is_better; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Finite challenge improvement over the original neural predictor. 

Controls: Generic-read/generic-write 2.390 A and full-history boosting 1.489 A are stronger. All four primary composite claims fail; 97.46% of aggregate gain is common-level correction.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 14, 15, 20. [S-PC; S-SUPPLEMENT]

#### OTW-01 Office 1 command-response current forecasting

Candidate physics plus residual boosting; comparator physics predictor. Population and independence: sessions 698; events 4816; weeks 85; primary inference unit session with within-session event averaging.

metric: current MAE; unit: A; comparator value: 3.706; candidate value: 1.607; favorable direction: lower_is_better; reported difference: 2.099; uncertainty: interval [1.695, 2.554]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95; reported relative reduction percent: 56.64.

Scope: Observed issued-command response at +4/+12/+24 seconds under stated eligibility. 

Controls: Downward gain +3.085 A; upward gain -0.102 A. This is not alternate dispatch-policy deployment.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 24, 25. [S-TWIN; S-SUPPLEMENT]

#### OTW-02 JPL command-response current forecasting

Candidate physics plus residual boosting; comparator physics predictor. Population and independence: sessions 310; events 6237; weeks 25; primary inference unit session.

metric: current MAE; unit: A; comparator value: 1.968; candidate value: 1.626; favorable direction: lower_is_better; reported difference: 0.342; uncertainty: interval [0.228, 0.483]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95; reported relative reduction percent: 17.4.

Scope: External-site observed-current prediction. 

Controls: Upward gain -0.169 A, downward gain +0.837 A; direction-aware rule is still better on JPL.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 24, 25. [S-TWIN; S-SUPPLEMENT]

#### OTW-03 JPL direction-dependent residual use

Candidate physics on upward and residual boosting on downward commands; comparator always use residual boosting. Population and independence: sessions 310; events 6237; upward events 2966; downward events 3271; primary inference unit session.

metric: current MAE gain; unit: A; favorable direction: lower_is_better; reported difference: 0.081; uncertainty: interval [0.046, 0.113]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

Scope: JPL-specific conditional-routing improvement. 

Controls: Office 1 difference includes zero; Caltech worsens by 0.398 A.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 25. [S-TWIN; S-SUPPLEMENT]

#### OTW-04 Caltech sixty-minute departure probability

Candidate personal-history GBDT; comparator original report reference at Brier 0.0975; exact implementation not named in the cited passage. Population and independence: sessions 1252; prediction occasions 5042; primary inference unit week-resampled evaluation; repeated occasions within sessions.

metric: Brier score; unit: probability-squared; comparator value: 0.0975; candidate value: 0.0903; favorable direction: lower_is_better; reported difference: 0.00716; uncertainty: interval [0.00479, 0.00954]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

Scope: Only information available by forecast time is eligible. 

Controls: JPL population logistic 0.0670 is better than history GBDT 0.0797. Exact baseline implementation should retain its source label rather than be renamed as a constant.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 5. [S-TWIN; S-SUPPLEMENT]

#### OTW-05 Caltech five-minute current residual

Candidate historical-current residual GBDT; comparator persistence. Population and independence: sessions 83; windows 4839; primary inference unit session; windows are repeated.

metric: five-minute current MAE; unit: A; comparator value: 0.4143; candidate value: 0.3933; favorable direction: lower_is_better; difference from printed values: -0.021; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Observed-current prediction on the early five-minute cohort. 

Controls: Logged-pilot clipping is worse at 1.1740 A; this horizon/cohort is different from OTW-01/02.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 5. [S-TWIN; S-SUPPLEMENT]

#### OTW-06 JPL five-minute current residual

Candidate historical-current residual GBDT; comparator persistence. Population and independence: sessions 400; windows 31216; primary inference unit session.

metric: five-minute current MAE; unit: A; comparator value: 0.676; candidate value: 0.6584; favorable direction: lower_is_better; difference from printed values: -0.0176; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Early JPL five-minute measured-current evaluation. 

Controls: No uncertainty interval or strongest-comparator claim is given for this difference in the cited passage.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 5. [S-TWIN; S-SUPPLEMENT]

#### OTW-07 Integrated energy prediction on metered Caltech sessions

Candidate residual forecasting path; comparator reference at integrated-energy MAE 0.288 kWh; exact implementation not named in the cited passage. Population and independence: sessions 70; primary inference unit session with usable voltage and energy meters.

metric: integrated energy MAE; unit: kWh; comparator value: 0.288; candidate value: 0.241; favorable direction: lower_is_better; difference from printed values: -0.047; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Meter-available subset; prediction of integrated energy, not delivered-policy gain. 

Controls: The passage does not provide a named strongest comparator or confidence interval.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 5. [S-TWIN; S-SUPPLEMENT]

#### OTW-08 Dwell interval score improvement with coverage tradeoff

Candidate combined correction and interval expansion; comparator original interval forecast. Population and independence: caltech sessions 1829; jpl sessions 3086; primary inference unit session.

metric: Caltech nominal-80 interval score; unit: min; comparator value: 709.2; candidate value: 657.3; favorable direction: lower_is_better; difference from printed values: -51.9; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 7.32.

metric: JPL nominal-80 interval score; unit: min; comparator value: 988.1; candidate value: 780.5; favorable direction: lower_is_better; difference from printed values: -207.6; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 21.01.

metric: Caltech empirical coverage; unit: percent; comparator value: 60; candidate value: 66.8; favorable direction: target_80_percent; difference from printed values: 6.8; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: JPL empirical coverage; unit: percent; comparator value: 74.5; candidate value: 81.7; favorable direction: target_80_percent; difference from printed values: 7.2; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Reported interval score and coverage must both remain visible. 

Controls: Correction alone at Caltech scores 649.3 and expansion alone at JPL 770.8; the combination does not beat both components.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 7. [S-TWIN; S-SUPPLEMENT]

#### OTW-09 Training intervention loss in a fixed four-dimensional subspace

Candidate same 4D Transformer with intervention supervision; comparator same model without intervention loss. Population and independence: heldout acn sim pairs 1536; primary inference unit paired simulated intervention case.

metric: change-magnitude MAE; unit: A; comparator value: 0.558; candidate value: 0.445; favorable direction: lower_is_better; difference from printed values: -0.113; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 20.3.

Scope: Positive, negative and null synthetic battery interventions. 

Controls: Observable ridge is 0.712 A; full donor-state transfer is 0.444 A. 4D-vs-full-state contrast -0.0007 A, CI [-0.0015,+0.0001].

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 7. [S-TWIN; S-SUPPLEMENT]

#### OTW-10 Censored observation handling versus meter-as-point-label

Candidate censored wall-time observer; comparator treat meter as exact point label. Population and independence: train sessions 4096; test sessions 7168; conditions 7; observer seed runs 43; primary inference unit synthetic session; same sessions reused across observers and conditions.

metric: latent-current MAE; unit: A; comparator value: 6.048; candidate value: 1.853; favorable direction: lower_is_better; difference from printed values: -4.195; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: nominal-80 interval coverage; unit: percent; candidate value: 94.5; favorable direction: coverage_and_width_tradeoff; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Censoring improves latent-current reconstruction in the specified simulation. 

Controls: Censored opportunity clock is 1.854 A; roughly 69% gain belongs to censoring, not changing clocks.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 16. [S-TWIN; S-SUPPLEMENT]

#### OTW-11 Censoring-aware loss in the same small LSTM

Candidate 820-parameter LSTM with censoring-aware loss; comparator same LSTM with point-label treatment. Population and independence: primary inference unit synthetic session; exact N not stated in cited paragraph.

metric: normal latent-current MAE; unit: A; comparator value: 5.031; candidate value: 2.455; favorable direction: lower_is_better; difference from printed values: -2.576; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: A training-loss comparison within the neural family. 

Controls: Simple statistical EM scores 1.934 A, stronger than the neural candidate.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 14. [S-TWIN; S-SUPPLEMENT]

#### OTW-12 Physical transition plus LSTM on small Caltech traces

Candidate transition-conditioned LSTM combination; comparator persistence. Population and independence: caltech traces 46; windows 302; primary inference unit trace; overlapping windows are not independent scenes.

metric: current MAE; unit: A; comparator value: 0.945; candidate value: 0.733; favorable direction: lower_is_better; difference from printed values: -0.212; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 22.48.

Scope: Small measured-trace forecast evaluation. 

Controls: Physics alone is 0.785 A. Incremental LSTM-vs-physics CI includes zero; 22.48% belongs to the full combination.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 16. [S-TWIN; S-SUPPLEMENT]

#### OTW-13 Initial selective repair versus matched joint correction

Candidate selective behavioral/physical repair; comparator joint correction with same observations and update budget. Population and independence: heldout vehicle units 4096; support cases 512; primary inference unit panel with seeds averaged before 2000 paired panel bootstrap resamples.

metric: unmet energy; unit: kWh/session; comparator value: 8.8827; candidate value: 8.8373; favorable direction: lower_is_better; reported difference: 0.0454; uncertainty: interval [0.0246, 0.0672]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

metric: additional electricity cost; unit: USD/vehicle; favorable direction: lower_is_better; reported difference: 0.0129; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Same-information and same-budget initial simulated control. 

Controls: Below the 0.10 kWh adoption target. Repeated futures on fixed support reduce the original gain to about 0.0076/0.0077 kWh.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 5. [S-TWIN; S-SUPPLEMENT]

#### OTW-14 Conditional 38-action selector versus strongest fixed action

Candidate frozen 38-action selector; comparator development-selected fixed H@0.735. Population and independence: confirmation panels per trial 128; stress panels per trial 32; cases per panel 8; future days per case 16; vehicles per future day 8; primary inference unit panel; trial stages share sources and are not pooled.

metric: unmet-energy reduction; unit: kWh/session; favorable direction: lower_is_better; reported difference: 0.0589; uncertainty: interval [0.05, 0.0681]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

metric: gain over frequency-matched cyclic reassignment; unit: kWh/session; favorable direction: lower_is_better; reported difference: 0.0929; uncertainty: interval [0.0829, 0.1031]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

Scope: Conditional action-to-case matching has measurable value in the registered trials. 

Controls: Cost/equipment criteria pass, but the 0.10 kWh adoption threshold is missed. Matching correction intensity makes the original H/P coordinate advantage uncertain.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 10. [S-TWIN; S-SUPPLEMENT]

#### OTW-15 Tariff candidate versus same-information joint correction

Candidate tariff-aware candidate; comparator joint policy with the same information and update budget. Population and independence: confirmation design panels 128; primary inference unit panel; section includes separate revision-stage futures and stress samples.

metric: unmet energy; unit: kWh/session; comparator value: 8.8687; candidate value: 8.7985; favorable direction: lower_is_better; reported difference: 0.0702; uncertainty: interval [0.0617, 0.0785]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

Scope: Conditional four-hour tariff-control comparison. 

Controls: The candidate does not meet 0.10 kWh improvement against all required references. A slack competitor has greater gain than v2 but greater cost.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 8. [S-TWIN; S-SUPPLEMENT]

#### OTW-16 Small daily reallocation meets its own energy and tail requirements

Candidate at most two exchanges per day; comparator previous policy mixture. Population and independence: train days 768; development days 240; calibration days 288; normal holdout days 1280; stress holdout days 768; vehicles per day 8; learning seeds 5; primary inference unit heldout day.

metric: normal unmet energy; unit: kWh/session; comparator value: 8.451598; candidate value: 8.445336; favorable direction: lower_is_better; reported difference: 0.006262; uncertainty: interval [0.00441, 0.008196]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

metric: stress unmet energy; unit: kWh/session; comparator value: 8.908814; candidate value: 8.900645; favorable direction: lower_is_better; reported difference: 0.008169; uncertainty: interval [0.005995, 0.01065]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

metric: normal worst-decile loss; unit: kWh; comparator value: 1.58435; candidate value: 1.569732; favorable direction: lower_is_better; difference from printed values: -0.014618; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: stress worst-decile loss; unit: kWh; comparator value: 1.850168; candidate value: 1.836192; favorable direction: lower_is_better; difference from printed values: -0.013976; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: The original report explicitly states that the energy and tail-loss requirements for this particular study passed. This original daily-reallocation study is distinct from the later WorldMechanics v0.16 information-query router. Its pass and the later router no-adoption decision are compatible.

Controls: Absolute energy gains are only 6–8 Wh/vehicle; cost rises by 0.001128/0.001326 USD. Direction-specific-vs-single-risk-score CI includes zero; phase-aware sLLF supplies more energy at greater cost.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 16. [S-TWIN; S-SUPPLEMENT]

#### OTW-17 Site-recalibrated historical schedule replay

Candidate site-recalibrated policy; comparator reference schedule policy in the request-based replay. Population and independence: nrel sessions 1310; caltech sessions 954; jpl sessions 726; primary inference unit historical session with site-level recalibration; no actual alternate-policy deployment.

metric: NREL unmet gain; unit: kWh/session; favorable direction: lower_is_better; reported difference: 0.0668; uncertainty: interval [0.0487, 0.0841]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

metric: Caltech unmet gain; unit: kWh/session; favorable direction: lower_is_better; reported difference: 0.0126; uncertainty: interval [0.0022, 0.0236]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

metric: JPL unmet gain; unit: kWh/session; favorable direction: lower_is_better; reported difference: 0.1353; uncertainty: interval [0.0832, 0.1892]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

Scope: Historical request-based offline schedule replay after site recalibration. 

Controls: Unadapted policy loses; historical-delivery targets give different gains. A ten-minute Caltech delay changes gain to -0.0063 [-0.0175,+0.0062].

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 13. [S-TWIN; S-SUPPLEMENT]

#### OTW-18 Registered integrated FULL versus fixed correction

Candidate FULL integrated controller; comparator H@0.735 fixed dwell/request correction. Population and independence: normal panels 3212; stress panels 3927; paired simulated session positions 913792; primary inference unit independent panel; session outcome positions include paired repeated worlds/futures.

metric: normal unmet gain; unit: kWh/session; favorable direction: lower_is_better; reported difference: 0.1969; uncertainty: interval [0.1908, 0.2027]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

metric: stress unmet gain; unit: kWh/session; favorable direction: lower_is_better; reported difference: 0.1293; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: normal added cost; unit: USD/session; favorable direction: lower_is_better; reported difference: 0.0272; uncertainty: interval [0.0258, 0.0285]; orientation candidate_minus_comparator; status reported_in_original_document; confidence level 0.95.

Scope: Formal H-relative aggregate gains in the registered simulator. 

Controls: Normal cost simultaneous upper 0.0292 USD exceeds 0.02 limit. P0M/P0T have lower deficit in all 18 conditions. Corrected individual harm remains above the 18% cap.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 23, 28. [S-TWIN; S-SUPPLEMENT]

#### OTW-19 Compiled local controller kernel latency

Candidate local C++ kernel with saved lookup tables and graph weights; comparator no speedup comparator in this measurement. Population and independence: normal replans 9663; stress replans 8954; days per environment 48; primary inference unit timed replan; repeated replans within days.

metric: normal p50/p95/p99; unit: microseconds; favorable direction: lower_is_better; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; values: [3.6, 11.6, 27.4].

metric: stress p50/p95/p99; unit: microseconds; favorable direction: lower_is_better; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; values: [3.3, 10.5, 33].

Scope: Local kernel timing, an implementation capability rather than a statistical policy improvement. 

Controls: Excludes networking, physical response and external public solvers. No end-to-end latency or deployment throughput claim follows.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 25. [S-TWIN; S-SUPPLEMENT]

#### OMP-01 U-Net ResNet-18 original-mask refinement

Candidate model-specific selected inflation and learned acceptance configuration; comparator original frozen U-Net ResNet-18 mask. Population and independence: development frames 16; development contexts 2; valid pixels 39319840; positive pixels 431319; semantic regions 65; independent confirmation evaluations 0; primary inference unit context/scene for generalization; pooled pixels are the descriptive metric denominator.

metric: pooled pixel F1; unit: percent; comparator value: 82.9016; candidate value: 84.1272; favorable direction: higher_is_better; difference from printed values: 1.2256; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative gain percent: 1.48.

metric: false-negative pixels; unit: count; comparator value: 102505; candidate value: 74020; favorable direction: lower_is_better; difference from printed values: -28485; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: precision; unit: percent; comparator value: 90.8467; candidate value: 85.4564; favorable direction: higher_is_better; difference from printed values: -5.3903; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Retrospective development maximum on the same FULL16 population; the exact policy determines every metric in the row. 59 current-role frames had historical R7 exposure. New correction headline uses one seed; frozen backbone scores average three seeds. No independent-scene confidence interval.

Controls: Raw-threshold F1 84.7901 and other-model donor union 85.6088 exceed the learned headline.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 1, 3, 10, 11. [S-MAP; S-SUPPLEMENT]

#### OMP-02 DeepLabv3 ResNet-50 original-mask refinement

Candidate model-specific selected inflation and learned acceptance configuration; comparator original frozen DeepLabv3 ResNet-50 mask. Population and independence: development frames 16; development contexts 2; valid pixels 39319840; positive pixels 431319; semantic regions 65; independent confirmation evaluations 0; primary inference unit context/scene for generalization; pooled pixels are the descriptive metric denominator.

metric: pooled pixel F1; unit: percent; comparator value: 81.5363; candidate value: 83.0793; favorable direction: higher_is_better; difference from printed values: 1.543; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative gain percent: 1.89.

metric: false-negative pixels; unit: count; comparator value: 97655; candidate value: 78073; favorable direction: lower_is_better; difference from printed values: -19582; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: precision; unit: percent; comparator value: 86.1905; candidate value: 84.294; favorable direction: higher_is_better; difference from printed values: -1.8965; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Retrospective development maximum on the same FULL16 population; the exact policy determines every metric in the row. 59 current-role frames had historical R7 exposure. New correction headline uses one seed; frozen backbone scores average three seeds. No independent-scene confidence interval.

Controls: Raw-threshold F1 84.2312 exceeds the learned headline.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 1, 3, 10, 11. [S-MAP; S-SUPPLEMENT]

#### OMP-03 SegFormer MiT-B0 original-mask refinement

Candidate model-specific selected inflation and learned acceptance configuration; comparator original frozen SegFormer MiT-B0 mask. Population and independence: development frames 16; development contexts 2; valid pixels 39319840; positive pixels 431319; semantic regions 65; independent confirmation evaluations 0; primary inference unit context/scene for generalization; pooled pixels are the descriptive metric denominator.

metric: pooled pixel F1; unit: percent; comparator value: 83.2248; candidate value: 86.1694; favorable direction: higher_is_better; difference from printed values: 2.9446; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative gain percent: 3.54.

metric: false-negative pixels; unit: count; comparator value: 107216; candidate value: 70075; favorable direction: lower_is_better; difference from printed values: -37141; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: precision; unit: percent; comparator value: 93.2555; candidate value: 88.729; favorable direction: higher_is_better; difference from printed values: -4.5265; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Retrospective development maximum on the same FULL16 population; the exact policy determines every metric in the row. 59 current-role frames had historical R7 exposure. New correction headline uses one seed; frozen backbone scores average three seeds. No independent-scene confidence interval.

Controls: Raw-threshold F1 88.4723 exceeds the learned headline.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 1, 3, 10, 11. [S-MAP; S-SUPPLEMENT]

#### OMP-04 TP-preserving false-positive cleanup under historical selection rules

Candidate selected three-seed residual ensemble; comparator fixed two-pixel inflation. Population and independence: development frames 16; development contexts 2; valid pixels 39319840; positive pixels 431319; semantic regions 65; independent confirmation evaluations 0; primary inference unit context/scene for generalization; pooled pixels are the descriptive metric denominator.

metric: U-Net F1; unit: percent; comparator value: 82.3435; candidate value: 82.3679; favorable direction: higher_is_better; difference from printed values: 0.0244; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; fp removed: 264.

metric: DeepLabv3 F1; unit: percent; comparator value: 81.0836; candidate value: 81.1451; favorable direction: higher_is_better; difference from printed values: 0.0615; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; fp removed: 685.

metric: SegFormer F1; unit: percent; comparator value: 84.6546; candidate value: 84.6596; favorable direction: higher_is_better; difference from printed values: 0.005; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; fp removed: 52.

Scope: Fixed-two-pixel true-positive identities retained; region coverage and miss80 recovery unchanged. 

Controls: These small constrained gains are separate from unconstrained maxima. First-seed loss advantages can disappear after ensemble selection; YOLO filter fails STRICT_R2.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 23. [S-MAP; S-SUPPLEMENT]

#### OPR-01 Foundation synthetic residual forecast

Candidate hybrid Ridge residual; comparator constant velocity. Population and independence: generated scenes 240; test scenes 36; test tracks 108; exact endpoint valid tracks 105; primary inference unit scene.

metric: ADE; unit: m; comparator value: 5.7126; candidate value: 4.1502; favorable direction: lower_is_better; reported difference: -1.5625; uncertainty: interval [-2.2268, -1.0037]; orientation candidate_minus_comparator; status reported_in_original_document; confidence level 0.95; reported relative reduction percent: 27.35.

metric: FDE; unit: m; comparator value: 15.7121; candidate value: 11.3329; favorable direction: lower_is_better; reported difference: -4.3792; uncertainty: interval [-6.1713, -2.8473]; orientation candidate_minus_comparator; status reported_in_original_document; confidence level 0.95; reported relative reduction percent: 27.87.

Scope: Toy synthetic foundation v0.1, distinct from WorldMechanics v0.01 and original P77. 

Controls: Constant acceleration is stronger than CV at 4.4420/12.1447 m; a paired hybrid-versus-CA interval is not supplied. Hybrid miss@2m is 95.24%.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source sections §6. [S-PRE; S-SUPPLEMENT]

#### OPR-02 ETH/UCY selective residual versus recent constant velocity

Candidate GT-free selective hybrid; comparator recent constant velocity. Population and independence: scenes 5; overlapping windows 4419; restored near stop windows 679; primary inference unit scene/person group; five scenes were repeatedly inspected during development.

metric: scene-macro ADE; unit: m; comparator value: 0.588375; candidate value: 0.587089; favorable direction: lower_is_better; reported difference: -0.001285; uncertainty: interval [-0.004672, 0.001584]; orientation candidate_minus_comparator; status reported_in_original_document; confidence level 0.95.

Scope: Exploratory field pedestrian prediction, not a fresh final holdout. 

Controls: Always Ridge, selected Ridge and social Ridge are worse than recent CV. The selective interval includes zero.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source sections §8 E3, §8 E4/E7/E8. [S-PRE; S-SUPPLEMENT]

#### OPR-03 Calibrated toy planning risk-progress tradeoff

Candidate calibrated hybrid; comparator constant-velocity point forecast. Population and independence: generated scenes 1800; generator seeds 5; heldout planning scenes 270; primary inference unit scene.

metric: false-greenlight proxy events; unit: count; comparator value: 8; candidate value: 0; favorable direction: lower_is_better; difference from printed values: -8; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: mean progress; unit: m; comparator value: 22.38; candidate value: 19.67; favorable direction: higher_is_better; difference from printed values: -2.71; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Three-second straight-line four-action toy planner with point-circle proximity geometry. 

Controls: Uncalibrated hybrid is 5/270 and 22.22 m. Lower observed risk costs progress; 0/270 is not proof of zero risk or a safety certificate.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source sections §9. [S-PRE; S-SUPPLEMENT]

#### OPR-04 Historical P77 trajectory result

Candidate historical hybrid residual trajectory predictor; comparator historical constant-velocity reference. Population and independence: source scenarios 1000; total tracks 4493; selected test tracks 704; primary inference unit historical scenario/track split not independently reconstructed.

metric: minADE; unit: m; candidate value: 7.32; favorable direction: lower_is_better; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 22.17.

metric: minFDE; unit: m; candidate value: 20.544; favorable direction: lower_is_better; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 19.77.

Scope: The interim report records earlier unofficial WOMD-validation-derived results; current foundation is not its reproduction. 

Controls: Miss@2m and pedestrian/cyclist slices worsen, original decision REVIEW. Missing source/checkpoint and validation-exposure audit remain material.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source sections §2. [S-PRE; S-SUPPLEMENT]

#### OPR-05 Scene-shift calibration failure preserved as a design result

Candidate selected Ridge global or speed-binned calibration; comparator CV global calibration. Population and independence: scenes 5; eth windows 67; primary inference unit scene; windows overlap.

metric: ETH radial coverage, global; unit: percent; comparator value: 32.84; candidate value: 37.31; favorable direction: target_90_percent; difference from printed values: 4.47; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: ETH radial coverage, speed-binned; unit: percent; comparator value: 32.84; candidate value: 41.79; favorable direction: target_90_percent; difference from printed values: 8.95; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Both variants remain far below nominal 90% under cross-scene shift. 

Controls: UNIV coverage near 99.2% comes with larger radius. Nominal conformal target is not demonstrated scene-conditional coverage.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source sections §8 E6. [S-PRE; S-SUPPLEMENT]

