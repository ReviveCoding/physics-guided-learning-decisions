## 7. MAPSCALE and MAPSCALE-RepairSelect

### 7.1 Problem, lineage, and the evidence boundary

MAPSCALE studies when a segmentation result should be changed. A correction can recover missed lane-marking pixels while adding false positives, or improve aggregate F1 while removing pixels that the original model classified correctly. MAPSCALE-RepairSelect extends this problem to temporal observations and to choosing among fixed correction procedures. Its central object is the utility of an edit under a specified comparison, rather than the complexity of the correction model. The experiments therefore distinguish better candidate masks, better selection between candidates, and preservation of a previously successful result. [S-MAP] (pp.1–5); [S-DOS] (§6.1).

Three computational layers occur in this lineage. The original study refines the outputs of image-segmentation backbones on real lane-marking images. Early experiments in the research suite train small synthetic current-frame and temporal predictors. Later experiments freeze these predictors and learn a routing rule over their outputs. The v0.16 contribution belongs to the third layer: four small regressors select existing masks. It does not represent a newly trained image backbone or a demonstrated improvement on the original real-image evaluation. [S-DOS] (§§6.2.1–6.2.3); [S-MAP-CODE].

This distinction also explains the change in data. The recovered source trees examined during v0.02 contained code and reports but no materialized image, probability, or sequence arrays needed for the proposed temporal experiment. The recorded inspection covered two recovered trees, not every possible location of the original data. The research suite consequently introduced an explicit synthetic generator and retained the original study as a separate evidence stream. [S-DOS] (§6.2.1); [S-HISTORY].

### 7.2 Original real-image refinement: architecture, controls, and results

#### 7.2.1 Data and evaluation population

The original November 16, 2026 interim report uses U-Net with ResNet-18, DeepLabv3 with ResNet-50, and SegFormer with MiT-B0. The frozen deep scores average three existing backbone seeds. A fourth historical pipeline combines YOLOPv2 with an RGB logistic-regression filter and is therefore distinct from unfiltered YOLOPv2. Backbone fitting contains 27 frames from four contexts; residual fitting and development each contain 16 frames from two contexts. All 59 current fitting/development frames had earlier R7 exposure. The development population contains 39,319,840 valid pixels, 431,319 positive pixels, and 65 connected semantic regions, but positive labels occur in only one of its two contexts. Connected regions are not independently tracked objects, and millions of pixels do not supply millions of independent scenes. The snapshot records zero completed independent confirmation evaluations. [S-MAP] (pp.2–4); [S-SUPPLEMENT] (OMP-01 to OMP-04).

The label adapter treats lane-marker label 21 as positive and unknown label 0 as invalid, rather than negative. It also tracks the identities of original true-positive pixels. Newly recovered positives cannot conceal the loss of previously correct positives in an identity-preservation check. These details are material because a method can increase recall or F1 while violating the intended preservation contract. [S-DOS] (§6.2.1).

#### 7.2.2 Candidate support and learned acceptance

For original mask \(M\), the near-mask candidate ring at radius \(r\) is

\[
S_r=\operatorname{dilation}(M,r)\setminus M,
\qquad r\in\{0,1,2,4\}.
\]

Radii are measured in original-resolution Euclidean pixels. A separate new-support set excludes the original mask and its four-pixel ring, preventing near recovery from being counted again as new-region recovery. Candidate ownership, source priority, and coordinate ties are deterministic. The usual operation adds accepted candidates; original-pixel removal is a separate experimental arm. Fixed inflation, component-size and uncertainty rules, a linear controller, and a 15-input/16-hidden-unit/four-action MLP compare different ways to choose the candidate support. The 15 controller inputs describe component geometry and observed score statistics, including area, perimeter, aspect ratio, fill, score quantiles, and ring scores. Ground-truth object size is not an inference input. [S-MAP] (pp.4–5).

The residual predictor modifies a frozen score \(q\) through

\[
\widetilde q=\sigma\!\left(\operatorname{logit}(q)+\delta_\theta\right).
\]

The study compares this residual form with direct prediction without the frozen-logit offset. A representative model adds ten candidate-conditioning channels and 15 geometry/score features to a 94-feature pixel representation, producing a 119→16→1 network with 1,937 parameters. A 94→20→1 capacity control has 1,921 parameters. Other arms change pixel versus component decisions, whole-component sampling, region-coverage loss, coordinate information, and shared versus separate near/new heads. These comparisons separate several design choices, although a change that simultaneously alters sampling and loss cannot identify either factor alone. [S-MAP] (pp.6–8).

The residual recipe uses float64, a Tanh hidden layer, zero final-layer initialization, Adam with learning rate 0.003 and weight decay 0.0001, normally 800 updates, and microbatches of 512 sites. Two context folds produce controller-training scores from correctors fitted on the opposite fold, followed by a full-fit corrector. Newly introduced feature scales are fitted within the training fold; the inherited 94-feature transform is source-transductive, so the entire representation is not fold-exclusive. Sequential, simultaneous, alternating, leader–follower, and scale-minimax variants were implemented. Their finite optimization runs do not establish a Stackelberg equilibrium. An additional-compute control also failed to match measured active time across backbones, limiting conclusions about equal-compute optimization. [S-MAP] (pp.7–8).

#### 7.2.3 What the original performance supports

The headline configurations are retrospective development maxima on the same population. Their new refinement modules use one seed, whereas the frozen backbone scores average three seeds. Each row below retains one selected configuration; it does not combine the best precision, recall, and F1 from different configurations. [S-MAP] (pp.10–11); [S-SUPPLEMENT] (OMP-01 to OMP-03).

| Frozen backbone | Original F1 | Refined F1 | Change | Precision, original→refined | Strong raw-threshold control F1 |
|---|---:|---:|---:|---:|---:|
| U-Net ResNet-18 | 82.9016% | 84.1272% | +1.2256 pp | 90.8467%→85.4564% | 84.7901% |
| DeepLabv3 ResNet-50 | 81.5363% | 83.0793% | +1.5430 pp | 86.1905%→84.2940% | 84.2312% |
| SegFormer MiT-B0 | 83.2248% | 86.1694% | +2.9446 pp | 93.2555%→88.7290% | 88.4723% |

The reported relative F1 gains are 1.48%, 1.89%, and 3.54%; these differ from percentage-point gains. False-negative counts fall by 28,485, 19,582, and 37,141, respectively, but precision falls in all three cases. The stronger threshold controls exceed every learned headline. For U-Net, a union with another backbone reaches 85.6088% F1. Moreover, recovery of previously zero-overlap regions to 80% coverage is only 1/22 for U-Net and 0/22 and 0/18 for the other two models. Pixel recovery therefore does not establish broad recovery of missed lane objects. No compatible boundary-F1 value was recorded for each exact winning configuration. [S-MAP] (pp.10–17); [S-SUPPLEMENT] (OMP-01 to OMP-03).

The historical preservation profiles answer a different question. One preserves original true-positive identities and region coverage while limiting false positives relative to fixed two-pixel inflation. Another preserves the true positives of that fixed-inflation baseline. The retrospective maxima were not automatically filtered through these profiles. Under a matched three-seed constrained comparison, false-positive cleanup removes 264, 685, and 52 pixels, with F1 gains of only 0.0244, 0.0615, and 0.0050 pp. This is a valid but much smaller preservation result. Several apparent first-seed loss advantages disappear after ensemble selection. [S-MAP] (p.23); [S-SUPPLEMENT] (OMP-04).

The implementation ledger contains 123 completed correction/controller fits and 180 registered arm/model cells; unrun advanced cells and scientifically infeasible configurations are retained as statuses. A prospective 1,000-image, 20-context evaluation was prepared with no context-ID overlap against the recorded exposure register, but image acquisition was incomplete at the dated snapshot and no completed performance result is established. The 319 passing CPU regression tests validate implementation contracts, not scene generalization. [S-MAP] (pp.24–28).

### 7.3 Synthetic temporal correction and the evolution of strong comparators

The first temporal generator combines painted lane patterns, camera motion, texture, opaque foreground objects, and structured segmentation error. The v0.02 configuration uses 48×72 images, 12-frame sequences, and 11 evaluated causal pairs, with 48 fitting, 16 selection, and 48 test roots. Later experiments use ten frames organized as five nonoverlapping pairs. A root is the independent sequence; pixels, frame pairs, corruption views, and training draws remain dependent measurements within it. [S-DOS] (§§6.3–6.4).

The current raw mask is obtained by thresholding its supplied probability at 0.5. Temporal candidates use observed photometric registration and frozen predictors. Truth is available for training targets and evaluation, but true displacement, condition names, and target masks are excluded from selector inputs. In v0.16, counts are pooled across the five masks within a root and condition before computing

\[
F_1=\frac{2TP}{2TP+FP+FN}.
\]

The eight designated in-distribution condition scores are then averaged within each root. This is neither mean pair-F1 nor F1 pooled across all roots. The original real-image pixel aggregate and the later equal-root mean are consequently different estimands. [S-MAP-CODE]; [S-CONTRACTS].

Edit direction matters. If an edit recovers \(R\) false negatives, loses \(L\) true positives, adds \(A\) false positives, and deletes \(D\) false positives, then \(\Delta TP=R-L\) and the predicted-positive count changes by \(R+A-L-D\). With positive before/after denominators and \(Z=2TP+FP+FN\), F1 increases exactly when

\[
Z(R-L)-TP(R+A-L-D)>0.
\]

The v0.03 work verified this count identity on constructed masks. It explains why correspondence sensitivity or a lower pixelwise squared error need not imply a useful thresholded edit; it is not an independent safety theorem. [S-DOS] (§§6.3 and 6.6).

| Versions | Design change and observation | Scientific consequence |
|---|---|---|
| v0.01–v0.02 | Temporal file contracts, then a Ridge predictor of Brier improvement. The selected gate improves raw F1 but is below temporal averaging and generic fusion; its false-negative rate increases. | A favorable average score against raw does not establish recovery or superiority to strong simple fusion. |
| v0.03–v0.04 | Aligned/broken controls and directional edit support, followed by factorized utility. Correspondence margins add no useful gain; sparse invalid-condition support forces fallback, and the added-FP bound fails. | Neither useful-edit identification nor a certified nontrivial policy follows from correspondence dependence alone. |
| v0.05 | Nonlinear temporal residual learning passes the specified two-risk guard on the synthetic source. | A bounded positive result is retained; augmentation is not beneficial. |
| v0.06–v0.07 | Matched direct prediction, repeated rows, frozen histogram bins, leaf controls, and three training draws. Direct prediction exceeds residual prediction; temporal information matters more than parameterization. | Stronger controls reverse an earlier impression of residual superiority. |
| v0.08–v0.09 | Nine-action ranking, then invariant features crossed with centered targets. The first selector loses 0.72536 pp to fallback; the revised selector gains 0.156575 pp on an equal four-condition mixture. | A positive mixture mean can coexist with losses in three conditions. |
| v0.10–v0.11 | Photometric reference repair, lazy execution, then an observable raw/repair router. | A strong simple repair improves the comparator; selective raw fallback resolves defined periodic failures. |
| v0.12–v0.13 | Brightness invariance, canonical inputs, exact whole-root action targets, and combined candidate menus. | Invariant routing is achievable, but removing brightness information is not sufficient when repair quality itself changes with brightness. |
| v0.14–v0.15 | Duplicate-action removal, relative gain targets, raw fallback, and regret weighting. | A raw option cannot protect against an incorrectly positive predicted gain. Strong-comparator and preservation conditions remain unmet. |

Sources: [S-DOS] (§§6.5–6.10); [S-HISTORY]. These rows describe different cohorts and objectives, not a longitudinal performance curve.

Several positive comparisons remain useful. In v0.07, the locked-threshold direct ensemble exceeds the residual ensemble by 0.043420 pp on 200 roots, with an adjusted interval [0.030406, 0.056437] pp. Temporal versus current-only improvement is much larger, about 1.50 pp in that comparison. In v0.10, photometric repair improves F1 from 0.959851097 to 0.964499042 on 80 fresh roots: +0.464794 pp, interval [0.401119, 0.522580] pp, without new fitting. The earlier learned selector is worse than this stronger repair on the same roots. [S-HCLAIMS] (H07-MAP-DIRECT, H10-MAP-REPAIR); [S-V07-MAP]; [S-V10-MAP].

The v0.11 router provides the clearest historical promotion result. Its 19 observed features include photometric alignment costs, gray-level and horizontal-lag statistics, spectral concentration, probability entropy and spread, foreground fraction, and differences between current and warped observations. A small histogram-gradient-boosting regressor predicts raw-minus-repair F1. On 100 confirmation roots, four periodic conditions improve by 22.5892–24.3028 pp, with family-adjusted lower bounds of 21.0224–22.4618 pp. The 400 root-condition views in the four main conditions retain identical masks. Those views are still 100 independent roots. The periodic endpoint F1 remains approximately 0.427–0.430, and the wavelength holdout changes parameters within the same synthetic family. Calibration and confirmation pass the then-defined research gate; field segmentation or arbitrary corruption generalization does not follow. [S-V11-MAP]; [S-HCLAIMS] (H11-MAP-ROUTER).

Two stopped directions also inform the design. Region-edit oracles repeatedly fall below a 0.05 pp practical threshold under restricted reachable-support budgets, so several proposed region learners were never trained. Separately, noisy appearance damages segmentation even when estimated alignment is correct, and periodic appearance also harms the current-only expert. These results rule out alignment error as a complete explanation of the observed failures. [S-DOS] (§§6.4.2 and 6.7).

### 7.4 v0.16 candidate construction and learning

#### 7.4.1 Fixed components and observed features

The latest experiment retains the unmodified mask, original photometric repair, frozen 19-feature raw/repair router, candidate-union router, and the v0.15 conservative router. Original and brightness-canonical repair share frozen predictors. The canonical transform shifts the observed-window gray mean to the inherited reference 0.3070144491761112; this differs from the reference in the initial v0.13 experiment. Probability and truth are unchanged. Because canonicalization uses the supplied observed window, the result is an offline observed-window contract rather than evidence of strict frame-by-frame online tracking. [S-DOS] (§§6.10.2 and 6.11.1); [S-MAP-CODE].

The inherited repair first selects a photometric reference from seven observed horizontal-shift candidates. Its fixed quality rule returns to a current-frame predictor when matching residual or forward/reverse consistency is inadequate; otherwise it uses the aligned temporal predictor. Thus this synthetic repair is distinct from the original real-image mask-dilation procedure. The later view design crosses clean/noisy contrast with low/high brightness: a centered contrast field normalized to maximum absolute value 0.25 receives offsets 0.30 or 0.55 without clipping. Periodic in-distribution views use wavelengths 2/4, while held-out views use 3/5. Gray appearance changes, but probability and labels remain fixed, which explains the identical raw score across views within a root. [S-DOS] (§§6.4.3 and 6.9).

The new selector uses 78 features, assembled as follows. [S-CONTRACTS]; [S-MAP-CODE] (function `observation`).

| Observed or frozen-model-derived quantity | Columns |
|---|---:|
| Mean and five pairwise disagreements between the 19-feature router and raw mask | 6 |
| Pairwise mean and standard deviation of the original 19-feature descriptors | 38 |
| Mean of the canonical 19-feature descriptors | 19 |
| Five frozen-router raw-selection bits | 5 |
| Five selected-mask foreground fractions | 5 |
| Five original/canonical repair disagreements | 5 |
| Total | 78 |

These inputs already require repaired masks. The inexpensive v0.11 decision before running repair and the v0.16 decision after constructing repair-dependent features therefore occupy different computational positions.

There are 32 original-repair/raw configurations across five pairs and 32 canonical-repair/raw configurations. Their all-raw configuration is duplicated, leaving 63 unique masks. This menu does not allow all \(3^5=243\) arbitrary pairwise mixtures of three experts. From the 63 possibilities, fitting data select three additions: original repair for every pair; canonical repair for the first three pairs and raw for the last two; and raw for the first three pairs with canonical repair for the last two. Selection greedily maximizes remaining positive oracle gain over the better of raw and the frozen 19-feature router. The oracle is confined to fitting and chooses the candidate menu, not the inference action. [S-MAP-CODE] (training; saved action identifiers 0, 56, 39); [S-MAP-RESULT] (short).

#### 7.4.2 Target, model, and decision rule

The four regressors predict whole-root F1 differences relative to the frozen 19-feature router: one for raw and one for each additional candidate. Targets are multiplied by 100 during fitting and predictions divided by 100 for decisions. Each model uses squared-error loss, 75 iterations, at most nine leaves, minimum leaf size 24, L2 regularization 2, learning rate 0.1, and random seed 291602. All four saved models have 78 inputs and completed 75 iterations. [S-MODELS]; [S-MAP-CODE].

Let \(\widehat d_0\) be predicted raw gain and \(\widehat d_k\) predicted gain for additional candidate \(k\), all relative to the frozen router. First select raw if \(\widehat d_0>m\), otherwise retain the router. Let \(u=\mathbf1[\widehat d_0>m]\). The best extra candidate is accepted only when

\[
\max_k\widehat d_k-u\widehat d_0>n.
\]

Development fixes \(m=0\) and \(n=0.002\) F1. Thus the extra candidate must beat the currently selected basic policy, rather than merely have positive predicted gain against the original reference. The two-policy control omits the extra step. A simple disagreement-threshold control selects the frozen router everywhere under its chosen threshold. [S-MAP-CODE] (evaluation); [S-MAP-RESULT] (fixed_choices).

Fitting reuses 160 v0.14 and 20 v0.15 training roots. Six nonperiodic views per root produce 1,080 equally weighted rows. Four fresh periodic in-distribution views join four normal views in the development objective, while two legacy views enforce preservation. Periodic views are excluded from new regression fitting and menu selection, but not development selection or inherited model history. Consequently, this is not a zero-shot periodic-family experiment. [S-PROTOCOL]; [S-MAP-CODE].

| Role | Independent roots | Conditions per root | Use |
|---|---:|---:|---|
| Reused fitting | 180 | 6 | Select additions and fit four models |
| Development | 32 | 10 | Choose fixed thresholds, prioritizing legacy protection then ID8 mean |
| Calibration | 48 | 10 | Evaluate frozen policies; no OOD views |
| Confirmation | 80 | 14 | Evaluate frozen policies including four OOD views |

### 7.5 Primary confirmation: a bounded gain and a decisive failure

For each comparator, the paired statistic is the rootwise average of eight in-distribution F1 differences. A 4,000-draw root bootstrap with seed 2916 supplies its 1% quantile as a one-sided 99% lower bound. Calibration and confirmation require nonnegative bounds against raw, the frozen 19-feature router, and the candidate-union router. Each legacy condition must also remain within 0.001 F1 of original repair. Confirmation applies the same tolerance against raw separately in each OOD condition. The latter conditions use point means, not simultaneous confidence bounds. There is no measured OOD calibration pass: no such views exist in primary calibration. [S-PROTOCOL]; [S-CONTRACTS]; [S-MAP-CODE].

The three-candidate selector achieves confirmation ID8 F1 43.548008%. Its bounded improvement over strong frozen comparators is supported by the registered contrasts. [S-MAP-RESULT] (confirmation.extra); [S-CLAIMS].

| Confirmation comparator, same 80 roots | Comparator ID8 F1 | Candidate-minus-comparator | One-sided 99% lower |
|---|---:|---:|---:|
| Raw probability mask | 42.550021% | +0.997987 pp | +0.726253 pp |
| Frozen 19-feature router | 43.328878% | +0.219131 pp | +0.131207 pp |
| Candidate-union router | 43.158329% | +0.389679 pp | +0.220672 pp |

Legacy clean/noisy conditions match original repair at approximately 99.7604% and 92.9860% F1. However, clean periodic OOD high/low conditions achieve only 17.8843% and 11.8578%, against raw at 42.5500%, losses of 24.6657 and 30.6922 pp. All three new control/selector arms fail overall promotion. An improvement of 0.2191 pp over the strong in-distribution router therefore remains a valid local claim, while replacement of the retained system remains unsupported. [S-MAP-RESULT] (confirmation and decisions).

The saved-value decomposition locates approximately 99% of the summed ID8 gain over the frozen router in the two bright normal conditions. Their gains are +1.0490 and +0.6870 pp; other condition differences are small or zero. Across OOD conditions the two policies have identical saved rootwise F1 values. This is a posthoc explanation of where the mean improvement occurs, not a new subgroup test or proof of pixel-identical masks. [S-DOS] (§6.11.9).

### 7.6 Separate follow-up: raw fallback protection and its cost

After observing the primary failure, a separate protocol froze a deterministic composition: when the earlier conservative router selects the all-raw configuration, return raw; otherwise retain the frozen three-candidate selector. It uses no condition label, introduces no new fit or threshold search, and evaluates new calibration and confirmation cohorts of 48 and 80 roots. All 14 conditions are present in both roles. Its requirements add nonnegative ID8 lower bounds against the earlier conservative router to the primary comparison and protection conditions. [S-FOLLOWUP]; [S-GUARD-RESULT].

[[FIGURE:F06]]

On the new confirmation cohort, all 80 roots in each OOD condition follow the raw return, eliminating the recorded raw-relative OOD loss. ID8 F1 is 44.317469%, but the lower bound against the 19-feature router is −0.082295 pp and that against the earlier conservative router is −0.024098 pp. Legacy clean/noisy F1 falls by 2.922107 and 0.679285 pp relative to original repair, exceeding the 0.1 pp tolerance. Calibration also fails its overall comparison requirements. [S-GUARD-RESULT] (stages.calibration and stages.confirmation).

The follow-up does not show a gain from 43.548008% to 44.317469%: those values come from different roots, whose raw baselines are themselves different. On the follow-up roots, adding the protection decreases ID8 by 0.152543 pp relative to the unguarded selector. The saved-value legacy decomposition is similarly specific. Original-repair clean F1 is 99.735753%; the unguarded selector already loses 1.193527 pp, and the raw-return rule adds another 1.728579 pp loss. Three roots trigger the clean fallback loss; one triggers the noisy loss. The rule is responsible for an additional loss, but it is not the sole source of all legacy degradation. [S-GUARD-RESULT]; [S-DOS] (§6.12).

### 7.7 Efficiency and the resulting technical conclusion

Measured efficiency improvements belong to the implementations and scopes actually timed. The v0.10 lazy evaluation of the original fallback reduces case-median time from 41.0543 to 13.1083 ms, with direct-model calls decreasing from five to 1.25 on average, while stored outputs remain identical. The benchmark covers ten roots, four conditions, and three timing repetitions with rotated order. Aggregating by root before taking a median gives a different ratio, and generating base probabilities, external data, and I/O are outside the measured scope. [S-V10-MAP].

The v0.11 inexpensive router reduces periodic-stress median time from 46.187 to 3.534 ms, chiefly by choosing raw before expensive correction. Main-condition time is nearly unchanged, 53.718 versus 53.237 ms. This is a policy-and-computation comparison; it is not an equal-output optimization in every condition. The v0.16 sparse menu has no demonstrated end-to-end speedup, because its feature construction still requires the inherited repairs. [S-V11-MAP]; [S-CONTRACTS].

The cumulative result is a technically useful but conditional selection system. Temporal information and simple photometric repair produce reproducible gains within defined synthetic comparisons. Observable raw selection can protect against particular failures, and v0.16 improves an explicitly strong in-distribution comparator. The remaining obstacle is accurate gain prediction when the correction process changes under distribution shift. A candidate's availability, an invariant feature representation, or a conservative fallback margin cannot by itself establish that the selector recognizes when the candidate is harmful. The primary and follow-up failures expose that distinction directly. [S-MAP-RESULT]; [S-GUARD-RESULT]; [S-DOS] (§§6.10–6.14).

## 8. PrePlan-RiskFM and PrePlan-Boundary

### 8.1 Forecast quality, uncertainty, and action quality

PrePlan-RiskFM asks whether a more accurate trajectory forecast produces more reliable uncertainty estimates and better decisions. These are separate objectives. Lower average displacement error can coexist with worse vulnerable-road-user performance, undercoverage in a new scene, or an unsafe action near a decision boundary. Conversely, a conservative uncertainty estimate can reduce observed unsafe events by stopping more often. PrePlan-Boundary studies this last connection through a fixed menu of motion actions, with progress and safety evaluated together. [S-PRE] (§§0–1); [S-DOS] (§7.1).

Three lineages must remain distinct: the historical P76/P77 reports; a separately implemented lightweight research foundation and its ETH/UCY exploration; and the research suite's v0.01–v0.16 experiments, which inherits the foundation's observation contracts and synthetic generators. Similar version numbers in the foundation and this research suite identify different projects. The CPU Ridge and gradient-boosting experiments do not reproduce the historical P77 neural/GPU predictor. [S-PRE] (§2); [S-HISTORY].

### 8.2 Original forecasting and planning evidence

#### 8.2.1 Historical P77 and the lightweight synthetic foundation

The original report records P77 results on an unofficial WOMD-validation-derived subset of 1,000 scenarios containing 4,493 tracks: 3,905 vehicles, 469 pedestrians, and 119 cyclists. On 704 selected test tracks, the historical hybrid predictor reports minADE 7.320 m and minFDE 20.544 m, reductions of 22.17% and 19.77% relative to its constant-velocity reference. The original decision is REVIEW because miss@2m and pedestrian/cyclist slices worsen. Original source/checkpoint reproduction and exposure auditing were incomplete. These numbers are historically reported outcomes, not newly reproduced official WOMD performance, and their minimum-over-candidates metrics cannot be substituted for single-prediction ADE/FDE. Historical P76's zero collision/false-greenlight proxy on 12 evaluation scenarios has the same reproduction limitation. [S-PRE] (§2); [S-SUPPLEMENT] (OPR-04).

The independent synthetic foundation is more directly inspectable. Its initial experiment generates 240 scenes and evaluates 36 held-out scenes containing 108 tracks, with 105 valid exact endpoints. A Ridge residual over a constant-velocity baseline reduces ADE from 5.7126 to 4.1502 m and FDE from 15.7121 to 11.3329 m. Paired-scene 95% intervals for the reported differences are [−2.2268, −1.0037] m and [−6.1713, −2.8473] m. Constant acceleration is a stronger baseline than constant velocity, and no corresponding paired hybrid-versus-acceleration interval is supplied. The hybrid's miss@2m remains 95.24%, showing how substantial mean improvement can still leave the forecast unsuitable for a demanding endpoint criterion. [S-PRE] (§6); [S-SUPPLEMENT] (OPR-01).

#### 8.2.2 ETH/UCY: observable correction and scene shift

The real-data exploration uses ETH, HOTEL, ZARA1, ZARA2, and UNIV, with eight observations at 0.4-second intervals and 12 predicted positions. The residual is learned in a longitudinal/lateral coordinate frame derived from observed motion. Its eight main inputs summarize speed, squared speed, long-term velocity components, longitudinal/lateral acceleration, and speed–acceleration interactions; the output contains 24 residual coordinates. Standardization is training-only and the Ridge intercept is unpenalized. Three scenes fit the model, one supports selection/calibration, and the remaining scene supplies evaluation, with pedestrian groups separated within the selection/calibration scene in the later foundation. [S-PRE] (§§3–4); [S-DOS] (§7.1).

Restoring 679 near-stop windows changes the later population to 4,419 overlapping windows. This is not 4,419 independent final-holdout trajectories: windows share people and time, and all five scenes were repeatedly inspected. The earlier 3,740-window analysis demonstrates the aggregation issue directly. The hybrid worsens scene-macro ADE by 5.71%, yet improves the window-weighted average by about 0.76%, because UNIV supplies 68.8% of windows. Equal-scene and equal-window weighting answer different questions. [S-PRE] (§§7–8).

| Later ETH/UCY policy | Scene-macro ADE |
|---|---:|
| Recent constant velocity | 0.588375 m |
| Always apply hybrid residual | 0.620453 m |
| Development-selected Ridge | 0.606852 m |
| Observable selective hybrid | 0.587089 m |
| Social-feature Ridge | 0.627245 m |

The observable selective gate uses measured speed and disagreement between the constant-velocity and hybrid forecasts. An earlier gate that depended on ground-truth error was discarded and is not the final policy. The selective-versus-recent-velocity difference is approximately −0.001285 m, with five-scene 95% interval [−0.004672, +0.001584] m. It is an uncertain exploratory effect, not confirmed superiority. The original report's 46 passing Python tests cover fixtures and synthetic pipelines; its field numbers were computed from eight original text files through a separate JavaScript path, without a completed independent Python end-to-end comparison at that report date. [S-PRE] (§§8, 11–12); [S-SUPPLEMENT] (OPR-02).

Calibration does not resolve scene shift automatically. Against a nominal 90% radial-coverage target over the first 3.2 seconds, ETH coverage is 32.84% for global constant-velocity calibration, 37.31% for globally calibrated selected Ridge, and 41.79% for speed-binned Ridge. High coverage near 99.2% in UNIV comes with larger radii. These observations distinguish a nominal marginal calibration target from demonstrated scene-conditional reliability. [S-PRE] (§8 E6); [S-SUPPLEMENT] (OPR-05).

The foundation's separate toy planning test makes the risk–progress tradeoff explicit. Across 270 test scenes, constant-velocity point prediction produces eight false-greenlight proxy events and mean progress 22.38 m; the uncalibrated hybrid produces five and 22.22 m; calibrated hybrid produces zero and 19.67 m. Zero observed events neither establishes zero population risk nor compensates for the lost progress. This is straight-line, point-circle planning, without oriented boxes, road constraints, reactive traffic, or real closed-loop driving. [S-PRE] (§9); [S-SUPPLEMENT] (OPR-03).

### 8.3 The decision model

Each synthetic root contains three agents with one second of observed position history, sampled at 11 time points, and observed agent types. The generator includes cruising, lead braking, cut-in, pedestrian crossing, cyclist merging, and intersection turning. Scenario-type labels and future maneuvers are not inference features. Four ego actions travel straight for three seconds at 8, 4, 2, or 0 m/s, producing progress \(p=(24,12,6,0)\) m. Evaluation uses 30 future positions at 0.1-second intervals, ego radius 1.5 m, and vehicle/pedestrian/cyclist radii of 2.2/0.6/1.0 m. [S-DOS] (§7.2); [S-CONTRACTS].

For action \(a\), the actual margin is

\[
m_{ia}=\min_{j,\,t\in\{0.1,0.2,\ldots,3.0\}}
\left(\lVert e_a(t)-Y_{ij}(t)\rVert_2-r_{\rm ego}-r_j\right).
\]

A negative margin is unsafe under this sampled geometric definition. It does not include continuous-time collision checking, acceleration feasibility, maps, or other agents' reactions. Slower actions are not necessarily safer: the timing of an encounter can make an intermediate speed unsafe when a faster action is safe. A stop fallback therefore still receives an actual-margin evaluation. [S-DOS] (§7.2).

The inherited uncertainty pipeline produces center \(c_{ia}\), positive scale \(s_{ia}\), and a calibrated lower margin

\[
L_{ia}=c_{ia}-q s_{ia},\qquad
S_i=\max\left(0,\max_a\frac{c_{ia}-m_{ia}}{s_{ia}}\right).
\]

An order statistic of calibration scores sets \(q\). The policy chooses the fastest action with nonnegative lower margin, falling back to stop if none is permitted. Joint margin coverage, trajectory coverage, selected-action unsafe events, and newly unsafe events relative to another policy are different quantities. A 90% coverage target does not imply a 1% unsafe-action guarantee. The earlier false-greenlight definition also excluded stop, whereas later unsafe accounting includes fallback actions. [S-DOS] (§§7.2–7.3).

The geometry is structured rather than a collection of four scalar scores. Each action's predicted critical witness is the agent/time giving minimum predicted clearance. Seventeen features encode ego speed, clearance, witness time, the gap to the second-closest agent, relative direction, observed velocity/acceleration, history noise, agent type, last observed position, and center distance. Adding margin center and scale gives 19 local features. Concatenating all four local vectors and an action one-hot code gives an 80-column action representation. Point forecasts, margin-error models, covariance-based geometry, and these feature transforms are inherited and frozen in v0.16. [S-CONTRACTS]; [S-DOS] (§7.3).

### 8.4 Historical evolution: what improved and what did not

The strongest early forecast result is the v0.02 comparison with quadratic history, rather than the weaker constant-velocity baseline. On 256 synthetic test scenes, valid-timestamp ADE through eight seconds decreases from 2.141592 to 2.066033 m, a 3.53% reduction with paired-scene 95% difference interval [−0.109766, −0.043435] m. Yet eight-second scene coverage is 87.30% against a 90% target, and the planning-progress difference, +0.01563 m, has interval [−0.21094, +0.25000] m. A positive forecast claim survives while the intended reliability and planning claims remain unestablished. [S-HCLAIMS] (H02-PRE-POINT); [S-DOS] (§7.6).

| Versions | Main intervention | Result and retained decision |
|---|---|---|
| v0.01–v0.02 | Exact endpoint/mask contracts, toy integration, then kinematic residual forecasting and scene calibration | Integration is demonstrated; a strong quadratic comparator is improved, but meaningful planning gain is not. |
| v0.03–v0.04 | Witness-based absolute/contrast margins, graph closure, directional covariance, and a separate risk guard | Some bounds tighten without changing actions. Coherent closure gives zero additional bound gain; pairwise calibration can increase conservatism. |
| v0.05–v0.06 | Boundary weighting, quantile error heads, full-root information, pivotality and relative scales | Small progress changes versus matched unweighted controls have intervals including zero; full information is not uniformly better. |
| v0.07–v0.09 | Cross-fitted calibration importance, rank/variance-matched and permuted weights, scale transport | A training-only importance-prediction signal appears, but final hard-action utility does not pass. A selected blend can reduce to the unchanged baseline. |
| v0.10 | Actual reweighting, refitting, own-calibration, and hard-action evaluation across development and confirmation replicas | A policy positive in all three development replicas has confirmation changes −0.008789/−0.032227/+0.038086 m; mean −0.000977 m. |
| v0.11–v0.12 | Bounded residuals optimized for soft decision utility, then constrained objectives and a nonredundant parameterization | Training objectives improve without reliable held-out hard-action improvement; development gates stop further confirmation. |
| v0.13–v0.14 | Heads after the final ensemble, matched optimizers, own calibration, hard checkpoints, normalized opportunity terms | Small improvements or optimization success fail direction, new-harm, or changed-support conditions. Confirmation is not run after failed gates. |
| v0.15 | Opportunity enrichment and capped normalization | Boundary-minus-matched-baseline progress is positive in all replicas, but one replica creates a new unsafe action and comparisons with the full-feature policy are inconsistent. |
| v0.16 | One-step acceleration with a new lower-tail ranking score and conservative threshold adjustment | Sparse useful changes coexist with two new unsafe actions and one inactive replica; overall promotion fails. |

Sources: [S-HISTORY]; [S-DOS] (§7.6). These stages change models, data, or comparison procedures, so their absolute progress values do not constitute a matched learning curve.

Two structural findings explain why some elaborations produced little decision value. If a contrast is merely \(d_{ab}=c_b-c_a\) and \(s_b\le s_a+s_{ab}\), then propagating a lower bound from node \(a\) gives

\[
(c_a-q s_a)+d_{ab}-q s_{ab}
=c_b-q(s_a+s_{ab})\le c_b-q s_b.
\]

Under these conditions, coherent recombination cannot improve the direct bound. The conclusion does not exclude an independently informative pair model. Likewise, multiplying every scale by two can halve its recalibrated \(q\), leaving lower margins and actions unchanged. Neither identity applies to arbitrary root-specific modifications. [S-DOS] (§7.7).

The risk procedures also changed over time. The v0.04 guard used four fixed policies, separate guard data, binomial tests, a 1% risk tolerance, and a familywise 0.05 budget, connecting it to the Learn then Test framework. Later empirical threshold selection is not automatically covered by that guarantee. Decision-aware conformal learning is conceptually related to the later own-calibration objectives, but the implementation is not the partially input-convex network method of the cited end-to-end calibration paper. The relevant contribution is the tested application and its limitations, not a newly established general calibration theorem. [S-DOS] (§§7.4–7.7); [R-LTT]; [R-E2E].

### 8.5 v0.16: fixed baselines and a learned adjacent-action score

The latest experiment freezes three reference policies. The matched ordinary policy uses the inherited ordinary correction head and its calibration value. The boundary-trained policy uses a head emphasizing reachable safe progress opportunities. The full-feature policy uses an inherited unweighted full-input predictor and its own calibration. The latter is a deployable predictor, not a truth-aware oracle. All three references, their feature transforms, and calibration values remain fixed while each of three replicas learns one new score. [S-PRE-CODE]; [S-CONTRACTS].

For baseline action \(a_{0i}\), only roots with \(a_{0i}>0\) are eligible for acceleration. The adjacent action is \(a_{-i}=a_{0i}-1\), one step faster. The new feature vector has 339 columns: twelve lower margins from the three reference policies, four scales, the baseline action index, two baseline lower margins for the selected/adjacent actions, and four flattened 80-column full-feature vectors. Repeated whole-root information inside those vectors means 339 columns are not 339 independent measurements. [S-PRE-CODE] (case.features); [S-CONTRACTS].

The target is actual adjacent-action margin, and the objective is weighted 0.07-quantile loss:

\[
\sum_{i:a_{0i}>0}w_i\rho_{0.07}\bigl(m_{i,a_{-i}}-f_\theta(x_i)\bigr),
\qquad
\rho_\tau(r)=r\bigl(\tau-\mathbf1[r<0]\bigr).
\]

Weight is three when the true adjacent margin is negative but its baseline lower score is at least the median among eligible fitting roots; otherwise it is one. This emphasizes unsafe accelerations that appear relatively admissible. Each histogram-gradient-boosting regressor uses 100 iterations, at most nine leaves, minimum leaf size 18, L2 regularization 2, learning rate 0.1, and seed 291600 plus replica index. It predicts a lower-tail ranking score, not a calibrated probability of safety. Outcome-dependent weighting also prevents interpreting it directly as the natural population's conditional seventh percentile. [S-PRE-CODE]; [S-MODELS].

### 8.6 Fitting, threshold selection, and confirmation requirements

Each replica generates 4,096 fitting roots, 1,024 development roots, 1,024 calibration roots, and 1,536 confirmation roots. Total fresh generation is 23,040 roots; confirmation contains 4,608. The fitted rows are the eligible subset of the 4,096 fitting roots, whose exact count is not separately retained in the latest metadata. Distinct source namespaces and blocked historical seeds protect role separation. The three fixed inherited replicas are evaluated individually rather than treated as an arbitrary sample of all possible training seeds. [S-PROTOCOL]; [S-PRE-CODE]; [S-CONTRACTS].

Development creates 101 quantile thresholds from eligible scores, removes duplicates, and adds infinity. It selects the first ascending threshold that creates no newly unsafe action relative to the ordinary policy. Calibration may only increase the threshold on this original grid; it does not refit the model. Confirmation applies the frozen threshold. Ground truth is used to select and evaluate thresholds in the designated roles, but the executed policy uses only its score, baseline action, and fixed cut. The simple control applies the same procedure to the baseline's adjacent lower margin. [S-PRE-CODE] (case.select and role loop).

| Replica | Learned development cut | Learned calibrated cut | Calibration consequence |
|---|---:|---:|---|
| 0 | −0.477323888 | −0.477323888 | Unchanged |
| 1 | −0.517382013 | Infinity | All accelerations rejected |
| 2 | −0.454286897 | −0.454286897 | Unchanged |

The chosen threshold maximizes acceptance only within the fixed nested threshold grid. Every accepted change increases progress by 6 or 12 m, but the zero-new-harm criterion does not require zero absolute unsafe events: unsafe outcomes already present under the comparator remain a separate count. A negative prediction can exceed a more negative threshold, so the procedure is not equivalent to demanding a positive predicted margin. [S-PRE-CODE]; [S-CONTRACTS].

The promotion requirements apply to each replica's confirmation: positive mean progress gain, zero newly unsafe actions, and changed-support safe headroom of at least 0.05 m per cohort root. Define \(b_i=\max_{a:m_{ia}\ge0}p_a\), with zero if no action is safe. The headroom statistic is

\[
H=\frac1N\sum_i\mathbf1[\pi_i\ne a_{0i}]
\max(0,b_i-p_{a_{0i}}).
\]

It measures truth-safe progress available on the roots the policy actually changes, averaged over the entire cohort. It is not obstacle clearance, an average restricted to changed roots, or a global achievable optimum. Progress intervals use 4,000 paired-root bootstrap draws and the 2.5%/97.5% quantiles. A positive interval lower endpoint is reported but is not an explicit additional promotion requirement. The intervals condition on the frozen replica and threshold, without a familywise adjustment over all historical searches. [S-PROTOCOL]; [S-PRE-CODE] (case.assess); [S-CONTRACTS].

### 8.7 Confirmation, strong controls, and opportunity accounting

| Replica, each N=1,536 | Mean progress gain | Paired 95% interval | Changed roots | Safe opportunities captured | Newly unsafe | Changed-support headroom |
|---|---:|---:|---:|---:|---:|---:|
| 0 | +0.085938 m | [0.039063, 0.140625] m | 11 | 10 | 1 | 0.078125 m/root |
| 1 | 0 | [0, 0] | 0 | 0 | 0 | 0 |
| 2 | +0.015625 m | [0, 0.039063] m | 2 | 1 | 1 | 0.007813 m/root |

Sources: [S-CLAIMS]; [S-CONTRACTS] (replica result pointers, confirmation.learned).

Replica 0 has a positive progress interval but introduces a new unsafe action. Replica 1 applies no acceleration after calibration. Replica 2 introduces another unsafe action and has insufficient changed-support headroom. All-replica promotion therefore fails. Descriptively, the three replicas change 13 of 4,608 roots, safely accelerate eleven, and create two new unsafe events. Their mean gain is 0.033854 m/root, including progress obtained from unsafe changes; this pooled summary is not a confidence statement over the training process. [S-DIAGNOSTICS]; [S-CLAIMS].

The simple adjacent-margin control safely captures 19 opportunities in 21 changed roots, with the same total of two new unsafe events. Its replica gains are +0.031250, +0.019531, and +0.105469 m/root. The boundary-trained reference captures 32 safe opportunities with no new unsafe events but also slows down 28 roots. The full-feature reference has mixed progress changes and avoids one previously unsafe outcome. These controls show that ranking, action frequency, safety transitions, and net progress must be reported separately. Positive differences against the full-feature policy cannot replace the registered zero-new-harm comparison with the ordinary policy. [S-DOS] (§7.5); [S-CLAIMS].

[[FIGURE:F07]]

There are 270 roots where the ordinary action is safe and a faster safe action exists: 101, 74, and 95 by replica. Of these, 255, or 94.44%, are reachable by the adjacent-action menu. The learned policy safely captures eleven, or 4.07% of all 270 opportunities, leaving 259 untouched. The failure is therefore not explained by an empty action menu. Nevertheless, an opportunity defined with future truth need not be identifiable from current features. Existence and observability remain separate. [S-DIAGNOSTICS]; [S-DOS] (§7.5).

A previously recorded posthoc rank comparison holds application count at ten eligible roots per replica. The simple score captures 28 safe opportunities with two new unsafe events; the learned score captures 24 with six. This small descriptive check suggests that threshold conservatism alone does not explain the learned policy's poor capture. It is not a new threshold selection, an independent ranking test, or a replacement confirmation result. [S-DOS] (§7.5).

### 8.8 A stored failure case and its interpretation

[[FIGURE:F12]]

The sole newly unsafe root in replica 0 provides a reproducible explanatory case. Its confirmation row is 553 and source seed is 2070776179. The ordinary, boundary-trained, full-feature, and simple policies all select action 1, travelling 12 m at 4 m/s. The learned policy selects action 0, travelling 24 m at 8 m/s. The saved learned score is −0.434417291 m, which exceeds its frozen cut −0.477323888 m. The simple adjacent lower margin is −0.445375536 m, below its stricter cut −0.058161430 m. [S-CASES] (PREPLAN_CONFIRM_R0_UNSAFE_553).

Evaluation-only truth gives the ordinary action a positive margin of 3.222117846 m and the accelerated action a negative margin of −0.356740671 m. The extra 12 m increases mean progress but is not a safe capture. This root was selected after inspecting results because it is the unique newly unsafe case in that replica, not as a random population example. The latest NPZ retains scores, actions, and actual margins, but not its complete observation history or 339-feature vector; no detailed reconstructed traffic scene is implied. [S-CASES]; [S-PRE-CODE].

The current boundary is clear. PrePlan establishes an inspectable pipeline from observed history to structured margins, calibration, fixed actions, and paired safety accounting. It retains a strong-baseline synthetic forecasting improvement and several useful negative findings about calibration, coherent bounds, surrogate objectives, and action reachability. The latest learned adjacent-action policy does not establish safer progress or a replacement for the retained policy. Its next unresolved scientific question is whether available observations can reliably rank the many reachable safe opportunities above rare harmful accelerations while preserving the complete fitting, calibration, and confirmation contract. [S-HCLAIMS]; [S-DIAGNOSTICS]; [S-CONTRACTS].

