## 10 Cross project findings and quantitative achievements

### 10.1 What improved and what those improvements establish

The completed studies show that useful improvements can arise from better information, explicit physical structure, targeted correction, and selective computation. They also show why the source of an improvement must be identified. A temporal segmentation input can help even when a particular residual architecture adds little beyond a direct predictor. A physical intervention can improve effect accuracy while an output control explains much of the gain. A forecast can improve while the resulting action policy fails its safety or value requirement. The project supplies evidence for each of these distinctions. [S-HCLAIMS; S-SUPPLEMENT; S-CLAIMS]

The strongest positive statements remain attached to their original endpoint. The v0.02 PrePlan point-prediction result supports lower ADE on its 256 synthetic scenarios. The v0.07 segmentation comparison supports the value of temporal information under a controlled source distribution. The v0.10 appearance repair supports the effectiveness of a strong simple comparator. The v0.11 segmentation result supports conditional recovery by retaining the original mask in periodic cases that defeated repair. The v0.11 physical intervention result supports a specific checkpoint and command under its recorded controls. None of these statements requires a claim that every later learned selector improved. [S-HCLAIMS; S-V07-MAP; S-V10-MAP; S-V11-MAP; S-V11-PC]

The original reports add complementary evidence. Field charging predictions benefited from physical residuals in the reported cohorts; additional sensing changed what could be inferred from selected observations; censoring-aware reconstruction substantially affected the apparent quality of session forecasts; and restricted daily schedule exchange passed its own recorded requirements. Their independent units, comparators, information assumptions, and objective units differ from the latest synthetic branches. They remain separate findings in the full claim index. [S-PC; S-TWIN; S-SUPPLEMENT]

### 10.2 Strong comparators change the conclusion

A candidate-versus-original comparison asks whether an intervention has value relative to doing nothing. A candidate-versus-strong-control comparison asks whether the new method is needed to obtain that value. The research suite repeatedly finds that the answers differ. In the latest Physical Output study, the selected natural-distribution transition policy reduces response error against the original predictor, yet the older v0.12 policy achieves lower response error on the same confirmation cohort. The difference is therefore not explained away by comparing different data. [S-OUTPUT-RESULT]

The native representation study similarly separates targeted learning from global shrinkage and a simple observation-based guard. The v0.13 effect improvement remains measurable, but its invariance bound fails. In v0.16, improving average effect accuracy does not eliminate the large-command null distortion. These comparisons prevent a purely representational explanation from being accepted when a simpler output or control policy is competitive. [S-V13-PC; S-NATIVE-RESULT]

MAPSCALE illustrates a different comparison problem. The latest additional-candidate policy improves mean F1 against the original mask, the union candidate, and the established 19-feature selector on the eight ID conditions. Large losses on clean OOD conditions nevertheless defeat the full rule. The follow-up's fallback removes those OOD losses by reproducing the original output there, but damages legacy conditions and fails to establish the required improvement over the stronger selector. These are different failure mechanisms in separately generated cohorts. [S-MAP-RESULT; S-GUARD-RESULT]

Table 20. Interpretation of the latest candidate comparisons

| Branch | Positive observation | Comparison or protection that prevents replacement |
|---|---|---|
| Representation | Learned guarding improves mean effect error versus matched output | The 0.1 A null protection bound fails; some effective shrinkage choices lose effect accuracy |
| Output | Response and MSE improve relative to the original predictor | The stronger v0.12 response comparator wins, and the selected candidate fails its earlier calibration rule |
| MAPSCALE main | ID F1 improves relative to all named main comparators | Two clean OOD conditions lose substantially |
| PrePlan | Eleven safe opportunities are captured across three replicas | Two new unsafe choices, no gain in one replica, and inadequate headroom prevent acceptance |
| TwinResolve | Some individual scenarios benefit from selective information use | All six learned policies have higher mean confirmation cost than the strong fixed information policy |

The separate MAPSCALE follow-up also fails. The table is a comparison of logical findings, not a common effect-size scale. [S-RESULTS; S-CONTRACTS]

### 10.3 Opportunity does not equal learnable improvement

An oracle comparison can show that some candidate action would have been better if its true outcome were known. That establishes opportunity within the finite menu. It does not show that the allowed observation features identify which action is better. PrePlan makes this distinction concrete: most safe opportunities are reachable by the permitted adjacent action, but the learned score captures only a small fraction and sometimes crosses into unsafe behavior. The action menu therefore explains only part of the missed gain. [S-DIAGNOSTICS; S-PRE-CODE]

TwinResolve provides an analogous example. Multiple information policies are evaluated under shared futures, but estimates of their small differences vary with sampled futures. The split-future agreement rate is 221/288 checkpoint-scenario decisions, or 76.736%. The independent scenario count remains 96. The result measures decision instability under the saved construction; it does not prove that every disagreement is irreducible uncertainty. Insufficient pre-query features, a weak regression model, an inappropriate loss target, and finite-future estimation noise remain possible explanations that require separate tests. [S-DIAGNOSTICS; S-TWIN-CONF]

The physical work makes an even stronger logical distinction. When two latent states yield identical allowed observations and different intervention responses, no deterministic predictor of those observations can uniquely recover both responses without additional assumptions or information. A larger model cannot remove this observational ambiguity by itself. The empirical question is then whether a sensor, a longer history, or a different intervention contract provides the missing information. [S-PC]

### 10.4 Average gain and rare harm require separate accounting

The Output event analysis distinguishes existing large errors that remain, errors that are avoided, and newly introduced large errors. The latest selected candidate changes the original tail count from 287 to 284 among 8,000 scenarios: four events are avoided and one is introduced. A lower total count does not imply zero added harm. Nor does the confirmation result erase a failed calibration-stage condition under a different recorded event rule. [S-OUTPUT-RESULT]

The native null analysis uses a maximum over specified cell and command means. It must not be described as the largest error in the entire dataset. Conversely, a mean of within-scenario maxima is sensitive to a different aspect of the distribution. Keeping both descriptions prevents an average protection statistic from being mistaken for a worst-case guarantee. [S-NATIVE-RESULT; S-CONTRACTS]

PrePlan's progress calculation includes the distance traveled by unsafe upgrades. Its positive mean therefore requires a separate safety interpretation. The saved failure case in Chapter 8 demonstrates why a favorable average and a plausible score threshold do not establish a safe decision. These are reasons to preserve multiple endpoints, not reasons to replace them with a single unrecorded utility function.

### 10.5 Implementation efficiency and its measurement boundary

The clearest measured speed result is the v0.10 MAPSCALE implementation that computes candidate outputs only when the selector needs them. On the recorded 10-root, four-condition, three-repeat timing experiment, case-median processing time fell from 41.0543 to 13.1083 ms for the original selection configuration, a reduction of approximately 68.1%. Average direct calls fell from five to 1.25. All 720 replay masks matched their stored outputs. The timing excludes data preparation, file input/output, and acquisition of external reference information. [S-V10-MAP]

Aggregation changes the reported ratio. Averaging within each root and then taking the median gives 43.1762 to 20.2401 ms. The repair selection configuration gives case medians of 41.1261 to 29.7509 ms and reduces average direct calls from five to 2.5. These alternatives are retained rather than choosing the largest reduction without defining how it was calculated. [S-V10-MAP]

The v0.11 segmentation routing times improved sharply in some periodic stress and holdout conditions, but that policy can choose a different output. Those timing differences are not the same type of result as skipping computation while preserving every decision. TwinResolve's requested-head adapter preserved 27,648 decisions and the recorded branch, action, and resource choices. Shared processor load prevents a controlled wall-time speedup claim from that comparison. Its separate early-stopping trial saved zero rows in 144 decisions and increased the recorded median time from 18.158 to 55.946 ms. [S-V11-MAP; S-V13-TWIN]

[[FIGURE:F13]]

A common input-size analysis of time and memory complexity has not been completed across all algorithms. Peak memory, throughput, full fitting cost, and scaling curves are also incomplete. The report therefore presents measured timing scopes, model dimensions, and call counts separately from unmeasured complexity or deployment capacity.

## 11 Implementation reproducibility and portability

### 11.1 Implemented system

The repository contains experiment modules, fixed protocols, result files, model artifacts, source provenance, and evidence-verification tools. Each experiment reconstructs inherited components, defines permitted observations and targets, applies stage-specific selection rules, and saves the quantities needed for evaluation. The code supports scientific execution and inspection rather than a production API. [S-README; S-RUN-CODE]

The current implementation uses standard numerical and estimation libraries together with project-specific generators, feature construction, correction rules, policy menus, loss calculations, and audits. The distinction is practical: scikit-learn fits the histogram gradient boosting and Ridge estimators, while the project defines what each row means, which targets are legal, how policies are selected, and how their consequences are measured. Original sequence and segmentation models are inherited research components rather than newly trained v0.16 backbones. [S-MODELS; S-CONTRACTS]

Table 21. Recorded execution environment

| Component | Recorded version or requirement |
|---|---|
| Platform | Linux x86_64; WSL2 x86_64 is used for the Windows host workflow |
| Python | 3.12.14 for the full recorded environment |
| NumPy and SciPy | 2.3.5 and 1.17.0 |
| scikit-learn and joblib | 1.8.0 and 1.5.3 |
| threadpoolctl and pandas | 3.6.0 and 2.2.3 |
| matplotlib and Pillow | 3.10.8 and 13.0.0 |
| Native dependency | Inherited Linux dispatch.so used by TwinResolve |
| Parallel execution settings | WM_MAP_WORKERS for MAPSCALE and WM_WORKERS for TwinResolve |

These are recorded study versions, not recommendations to install the latest release of each dependency. Thread and worker settings affect resource use but do not change the intended independent evaluation unit. Exact fitted settings and seeds appear in Appendix C. [S-REQUIREMENTS; S-REPRO]

The experiment records do not provide a uniform hardware, utilization, peak-memory, and energy profile for every historical run. An available host configuration or the existence of a GPU is not evidence that a particular experiment used it. Hardware-dependent throughput and scaling claims remain limited to the measurements explicitly recorded.

### 11.2 Interfaces and defensive implementation

The restoration interface accepts a parent directory containing the original archives. It locates each required name uniquely, verifies its expected SHA-256, and reconstructs inherited sources and models. The full runner accepts an output directory that is new or empty, reducing the risk of mixing different experiment runs. Stage failures are logged under that run directory. [S-RESTORE-CODE; S-RUN-CODE]

The evidence verifier checks complete manifest coverage and rejects missing, changed, or unlisted study files. JSON parsing rejects duplicate keys and non-finite constants. NPZ files are read with pickle disabled. Python syntax is checked without executing the experiment sources. Numerical auditing occurs on a temporary copy, followed by a check that the original study is unchanged. These safeguards protect the integrity of research evidence; they do not constitute an online service's full error-recovery or security design. [S-VERIFY-CODE; S-CI]

The native TwinResolve library imposes an additional environment constraint. A copied source tree alone is insufficient if the required binary and its execution environment cannot be loaded. The portability work therefore checks imports and library loading in addition to archive identity. Exact binary replacement, recompilation, and cross-platform equivalence require their own validation.

### 11.3 Reproduction operations

The repository distinguishes three operations. First, packaged-file verification checks identity against the study manifest using Python 3.11 or later and the standard library. Second, the saved-data audit recomputes recorded metrics and checks from saved decisions and predictions with a lightweight numerical environment. Third, complete regeneration restores original dependencies, fits and evaluates the branches, and compares new results with the packaged study. Completing an earlier operation does not imply completion of the later operations. [S-REPRO]

Table 22. Verification evidence and practical limits

| Operation | Recorded result | What it establishes |
|---|---|---|
| Packaged identity check | Manifest coverage and file checks | The checked files match their declared artifact identities |
| Saved-data audit | 223 checks passed | Recorded arrays satisfy the implemented metric, decision, seed, and allocation checks |
| Inherited baseline verification | Recorded historical receipt | The specified earlier baseline checks completed in that run |
| Complete replay comparison | 11 JSON files, 327 array files, 2,631 arrays without mismatches | Selected results matched across recorded runs of the same implementation |
| Same-host new-path restoration | Dependency members, imports, native loading, and saved audit verified | Archived dependencies and the environment were restored in a fresh Linux location |
| Second physical computer full run | Not performed | Portability beyond the verified host remains to be demonstrated |
| Independent implementation or field replication | Not established | Generalization and external reproducibility remain separate work |

Sources: recorded audit, replay, CI documentation, and restoration receipt. The latest CI recomputes the saved audit; it does not run full model fitting or simulation regeneration. [S-AUDIT; S-REPLAY; S-CI; S-RESTORE]

[[FIGURE:F10]]

### 11.4 Dependency closure and transfer record

Complete regeneration requires 15 original dependency archives. The archival collection contains those dependencies plus the latest source archive, giving 16 original ZIP files. The latest study repository alone does not contain this entire dependency closure. The expected archive identities are recorded in the fixed input manifest and in the portable collection. [S-INPUTS; S-REPRO; S-RESTORE]

The verified portable payload was stored under E:\WorldMechanics\portable. It contains 3,922,722,816 bytes, with SHA-256 f3419e0970feffd52f7691deba81e2a0a7702c0292687cc02603915005f6f0dd. The dependency restoration checked 8,103 files totaling 3,617,522,552 bytes, with zero mismatches. The complete 16-archive collection contains 8,610 members, including 507 members of the latest source archive. The restoration record also includes six native-library loads and the 223-check saved-data audit. [S-PAYLOAD; S-ARCHIVE; S-RESTORE]

The restoration completed on 30 November 2026 at 13:07:58 Eastern time in a new Linux location on the existing physical computer. It is evidence of archive availability and successful reconstruction under that host, not evidence of a full independent run on a second computer. The precise archive inventory, environment metadata, and receipts are retained in the report's supporting package.

### 11.5 Provenance and corrected results

The report's scientific baseline is commit f0eaa04089cb1f30ee281dfe84165861cd914af7 and release tag v0.16.0. Source references use immutable paths where available. Original reports are identified by file hash, title, and page or section. New report figures retain their extraction data and source mapping. The complete claim index distinguishes original report values from current result JSON and saved-array calculations. [S-PROVENANCE; S-CLAIMS; S-SUPPLEMENT]

A known example of source reconciliation is the v0.15 physical baseline. Earlier prose reported absolute counterfactual error 2.015828 A and a scenario-maximum null statistic 0.086775 A. The saved-data recalculation supports 2.033047726495206 A and 0.07241218106616065 A. The corrected values are used where that baseline is discussed, while the prior values remain in the correction history. A difference caused by a new cohort is treated as a separate experiment rather than automatically called a correction. [S-BASELINE-QA; S-DOS]

Reproducing tables requires the same unit definitions, grouping, and contrasts as well as the same files. Appendix F gives executable commands and an ordered verification procedure. The source and artifact identifiers remain exact there even when a clearer technical term is used in the explanatory text.

## 12 Interpretation limitations and verification status

### 12.1 Status against the objectives

Table 23. Objectives and demonstrated status

| Objective | Evidence that is available | Current status |
|---|---|---|
| Improve useful predictions | Original field comparisons and several controlled point-prediction and segmentation gains | Demonstrated for specified cohorts and comparators |
| Recover intended intervention effects | Original and extended internal-intervention tests with increasingly strong controls | Conditional evidence; unique mechanism and general invariance not established |
| Select safe and useful actions | Original restricted control results; latest planning and information-policy evaluations | Some original objectives passed; latest PrePlan and Twin replacement objectives failed |
| Improve selective correction without required harms | Same-cohort output and segmentation comparisons with protection metrics | Local improvements observed; latest full acceptance rules not satisfied |
| Preserve research identities and enable reruns | Fixed source, saved artifacts, auditing, full-replay record, restoration receipts | Implemented and verified within the recorded execution scope |
| Demonstrate field deployment and external reproduction | No qualifying current record | Unverified |

This status table connects goals to evidence. It does not label implementation completion as performance success or label a failed candidate as an unimplemented method. The latest models exist and were evaluated; their full replacement decisions are negative. [S-RESULTS; S-CONTRACTS; S-REPRO]

### 12.2 Observed causes and plausible explanations

Several explanations are directly supported by controlled comparisons. The physical model's observation-equivalent examples establish ambiguity under the specified observation contract. The output-correction results demonstrate that average accuracy and tail transitions can move differently. The MAPSCALE follow-up demonstrates that preserving raw OOD outputs can coexist with harm to legacy conditions. The no-row-savings early-stopping result demonstrates that its recorded extra checks did not reduce the intended work. [S-PC; S-OUTPUT-RESULT; S-GUARD-RESULT; S-V13-TWIN]

Other explanations remain hypotheses. PrePlan's low safe capture may reflect insufficient ranking signal, the target definition, feature representation, or the chosen threshold rule. TwinResolve's positive oracle opportunity and unstable sampled choices suggest a signal-to-noise problem, but they do not identify a single cause. Physical null outliers may call for better observed proxies or different intervention constraints; the current guard's failure does not prove that a larger model or a new sensor will solve the problem. The roadmap separates these hypotheses into experiments. [S-DIAGNOSTICS; S-CONTRACTS]

Post hoc conditioning needs particular care. Splitting saved Twin decisions by the action chosen can describe where the observed cost increase accumulated. It cannot estimate the causal effect of forcing those actions in a new population because the policy selected the groups. The illustrative beneficial scenario also does not reverse the whole-cohort adverse mean. Similar selection limits apply when inspecting only large native errors or the most informative planning boundary examples.

### 12.3 Data and statistical limits

The original field evidence is more directly connected to observed charging behavior than the synthetic extensions, but it still depends on the recorded preprocessing, device exposure, cohort selection, and labels. Complete raw-data quality audits were not newly performed for every original experiment. The small original MAPSCALE development set and five-scene pedestrian analysis warrant especially narrow generalization. [S-ORIGINAL-SYNTHESIS]

Synthetic confirmation samples are new relative to their registered historical roots, but they come from a fixed generator with inherited checkpoints and model families. Confidence bounds characterize sampling variation under that construction. They do not include every uncertainty about simulator realism, earlier model selection, different checkpoints, or changed operating conditions. The project-wide sequence of exploratory decisions is broader than any single adjusted family in the stored results. [S-PROTOCOL; S-CONTRACTS]

Zero observed harmful events would still be a finite-sample statement. In the current planning results, newly unsafe events are nonzero, making even that empirical zero unavailable. In Output, the total tail count decreases while one harmful transition remains. In Representation, the null-cell bound is an average-based family statistic. These details prevent a population-level or worst-case safety guarantee from being inferred from a favorable aggregate.

### 12.4 Theoretical and implementation limits

The project uses established ideas in causal intervention, calibration, constrained correction, and information value. Theory must be attached to its assumptions and implementation. An orthogonal projection has the algebraic properties derived under its orthonormality condition, but that property alone does not guarantee physical invariance or causal identification. A bootstrap confidence bound is an empirical inferential procedure, not a formal certificate for all future inputs. The related literature does not supply an unimplemented guarantee. [R-IIT; R-DAS; R-LTT; R-IDENT]

The current source is designed for controlled research. An operational integration would require an explicit input schema, time semantics, missing-data behavior, error handling, latency budget, monitored resource cost, and an interface to the real decision system. None is inferred from the presence of a runnable experiment or a Linux shared library. The data and model licenses of inherited materials also need to be checked for the intended distribution and use. [S-REPRO; S-RELATED]

### 12.5 Incomplete source and analysis items

Some original Physical interval descriptions need additional source-method detail before assigning a confidence level or resampling family. Several large Twin forecast summaries lack the complete comparator, sample, split, or interval information needed for a headline claim. The historical P77 result still lacks a current reconstruction of its source, checkpoint, exposure history, and official evaluation. [S-ORIGINAL-SYNTHESIS]

The raw histories needed to draw an exact input scene are not always retained in the latest NPZ files. The report uses the saved features, decisions, margins, and losses and discloses that boundary in its cases. It does not fabricate a trajectory or seven-day history from a short summary. Common complexity analysis, peak memory, uniform timing, and a second-computer full rerun remain open. These gaps are itemized in Appendix G and mapped to their affected conclusions.

## 13 Research and engineering roadmap

### 13.1 Resolve evidence questions before expanding claims

The first priority is to resolve source questions that can change a reported conclusion without requiring a new algorithm. That includes reconstructing original comparison conditions, identifying interval procedures, auditing raw-data cohorts, recovering the historical motion-data pipeline, and confirming the use conditions of inherited data and models. Where the source cannot be recovered, the result should remain explicitly reported rather than reproduced. [S-SUPPLEMENT; S-RELATED]

Existing confirmation results can support diagnosis, but once used to change a model or threshold they become development evidence for that change. A subsequent claim requires new confirmation scenarios and a frozen comparison plan. This rule applies equally to a small fallback adjustment and a completely new architecture.

### 13.2 Improve safe action selection

For PrePlan, the next experiment should separate candidate reachability, score ranking, and threshold calibration. At matched numbers of changed actions, compare the learned score with the simple margin rule and the existing Boundary policy. Record safe capture, newly unsafe choices, progress, and changed-support headroom for each replica. Boundary-focused training or a new target is a hypothesis to be tested, not an assumed improvement.

An informative ablation changes one element at a time: the feature set, the score target, or the threshold procedure. If a richer score increases opportunity capture but creates more new unsafe decisions, the result is a tradeoff rather than a completed fix. The independent confirmation sample and risk tolerance must be chosen before evaluating the revised policy.

### 13.3 Preserve segmentation performance across conditions

MAPSCALE needs to model the loss of abandoning a useful repair as well as the loss of applying a harmful repair. A revised selector should compare the original mask, strong simple repair, established selector, union, and additional candidates under the same information and selection budget. Its evaluation must include the legacy, ID, and OOD conditions that the current main and follow-up policies trade against one another.

The source of failure should be tested through action-specific loss targets, condition-blind features, and candidate-menu ablations. Repeated threshold tuning on the current OOD failures would make those failures part of development. A fresh set of shifted conditions and new independent roots is needed to assess whether the revised rule generalizes.

### 13.4 Protect physical interventions and output correction

For Representation, the useful starting point is the demonstrated 24 A effect benefit and the unprotected 32 A null tail. A targeted study should compare the fixed hybrid, learned and simple guards, global shrinkage, and matched output control across additional checkpoints. It should distinguish average null distortion, cell-wise protection, and within-scenario extremes. A decrease in null distortion that increases effect error remains a measured tradeoff.

For Output, the strong v0.12 comparator should be part of the primary design rather than a late secondary check. The experiment should compare natural and enriched fitting under matched generation and selection budgets, preserve the separation of response and factual objectives, and evaluate newly harmful and avoided tail events. Because benefit targets currently mix amperes and squared amperes across groups, a revised target design should test whether a more consistent objective helps. Any new normalization or utility weights must be specified as a new design choice.

### 13.5 Establish learnable information value

TwinResolve should first test whether the pre-query features can distinguish meaningful policy differences. One experiment can use independent pilot futures for allocation and fitting futures for target estimation, removing their present reuse. Another can vary the number of independent roots and future draws under the same actual generation budget rather than only the same selected-sample count. Learning curves should report policy cost, action stability, purchased information, and computation separately.

New features should be motivated by information that could actually be observed before purchase. An oracle that uses future outcomes is a diagnostic upper bound within its candidate menu. It cannot serve as an executable comparison without disclosing that information advantage. If more reliable targets still leave little predictable policy advantage, redesigning the available information may be more useful than increasing model capacity.

### 13.6 Validate operational and resource assumptions

Field extensions should start with a frozen offline evaluation and an explicit mapping from synthetic assumptions to real inputs. New chargers, time periods, sites, image contexts, and trajectory scenes address different forms of generalization. A single combined score would make it difficult to detect which shift caused a failure. Official benchmark adapters, where used, need their own preprocessing, version, and eligibility checks.

Systems work should measure generation, fitting, feature construction, prediction, information purchase, and file handling separately. Controlled repeated timing needs fixed hardware, thread counts, warm-up, input sizes, and load conditions. Peak memory and throughput should accompany latency. A complete complexity table should state which quantities scale with scenarios, actions, candidates, checkpoints, and futures. Those measurements can then determine whether a proposed optimization preserves outputs or changes the decision policy.

Finally, the archived package should be restored on a second physical Linux-compatible computer and used for a complete regeneration. The comparison should retain environment records and diagnose any difference in random generation, library behavior, native binaries, or numeric tolerances. This would extend the existing same-host restoration evidence without calling it independent scientific validation by itself.

Table 24. Proposed work and the decision it would support

| Priority | Work | Evidence required before expanding the claim |
|---|---|---|
| First | Recover missing source methods and audit original cohorts | Comparator, population, split, uncertainty, and data rights are traceable |
| Next | PrePlan ranking and calibration ablations | Fresh confirmation meets both progress and risk requirements |
| Next | MAP repair and fallback loss modeling | Legacy, ordinary, and shifted conditions satisfy the same frozen rule |
| Next | Physical guard and Output target studies | Strong-comparator accuracy and protection criteria pass together |
| Next | Twin signal and actual-budget learning curves | Predictable net value survives new futures and confirmation scenarios |
| Later | Field and official-benchmark extensions | New environments and interfaces are evaluated under their own contract |
| Later | Resource profiling and second-host regeneration | Measured scaling and a documented cross-host comparison |
| Subsequent integration | Operational service or device-control interfaces | Explicit system requirements, fault handling, and environment validation |

These priorities are proposed from the observed bottlenecks. No numerical gain is forecast as if it had already been achieved. Sample sizes, latency limits, risk tolerances, and acceptance margins for new studies remain to be selected from their intended use and inferential design.

## 14 Conclusions

The project establishes a research framework for evaluating whether an observation-based intervention is useful beyond a strong fixed alternative. Its four original lineages contribute physical prediction and observability analysis, segmentation repair, uncertainty-aware trajectory decisions, and information acquisition for charging control. The extensions implement these ideas with explicit observation contracts, scenario-level paired comparisons, protection requirements, preserved artifacts, and executable checks.

The prediction objective has been achieved in several specified comparisons, including original field studies and controlled trajectory and segmentation experiments. The intervention objective has conditional support under particular models, commands, and comparators, while unique causal interpretation and broad invariance remain unestablished. The decision objective has positive evidence in some original restricted-control studies, but the latest PrePlan and TwinResolve candidates do not meet their replacement requirements. Selective output and segmentation correction show local improvements while failing stronger-comparator or protection conditions.

The latest five main branches and the separate MAPSCALE follow-up therefore retain their existing baselines under the recorded rules. This conclusion is compatible with the earlier positive results because those results answer narrower questions with their own cohorts and objectives. The project should be represented through those conditional achievements and the implemented research capabilities, with the unsuccessful conditions preserved as evidence about where further development is needed.

Reproduction support is substantial within its measured scope: source and data identities, saved-result auditing, a recorded complete replay, and a verified restoration of archived dependencies are available. External scientific reproduction, a second physical computer's full regeneration, and operational field performance remain distinct next steps. The most useful continuation is to resolve missing evidence, identify which pre-decision signals carry actionable value, and test revised policies on new confirmation data with accuracy, risk, and resource cost specified together.
