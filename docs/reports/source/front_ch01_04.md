# Physics-Guided Learning and Decision Systems

Comprehensive Technical Report

Physical Modeling, Counterfactual Prediction, and Risk-Aware Decision-Making

Evidence through v0.16.0  
Report date 30 November 2026  
Code baseline f0eaa04089cb1f30ee281dfe84165861cd914af7

## Abstract

Physics-Guided Learning and Decision Systems studies whether information available before a decision can identify useful interventions on a prediction or control system. It extends four research projects: Physical-Causal Interpretability, MAPSCALE, PrePlan-RiskFM, and TwinResolve. The work combines small predictive models, explicit physical and decision constraints, selective correction, and paired evaluation against strong alternatives. The resulting research package contains five current experimental branches because physical intervention is evaluated separately at the internal representation and output levels.

The evidence includes original studies using public electric vehicle charging, image, and trajectory data; controlled synthetic studies; development across versions v0.01 through v0.16; and saved implementation, evaluation, and reproduction records. Positive results are specific to their conditions. Examples include a 3.53% reduction in trajectory average displacement error against a quadratic-history comparator in v0.02, a 1.500931 percentage point segmentation F1 gain from temporal information in v0.07, and an 8.83% reduction in physical intervention effect error in v0.13. The last result did not satisfy its separate invariance condition. In the latest output-correction study, response error decreased by 0.043312 A relative to the original predictor, but the candidate remained worse than the stronger v0.12 policy. The latest mask selector improved mean F1 on its eight in-distribution conditions while losing substantially on two clean conditions outside that distribution. [S-HCLAIMS; S-CLAIMS]

None of the five v0.16 candidates met every condition required to replace its fixed baseline. A separate MAPSCALE follow-up also failed its full acceptance rule. These outcomes identify limits of conditional selection, weakly observed intervention targets, rare-harm protection, and simulation-based estimates of information value. The report distinguishes these findings from untested explanations and separates original reported results, saved-array checks, recorded reruns, and external reproduction. It provides the mathematical definitions, architectures, implementation contracts, quantitative comparisons, limitations, and reproducibility procedures needed to assess the work and design subsequent experiments. [S-RESULTS; S-PROTOCOL; S-FOLLOWUP]

## Executive summary

The central result is a set of conditional improvements together with a clear record of where those improvements cease to justify replacing an existing policy. Average prediction error, recovery of a physical intervention effect, safe progress, and the net value of additional information are different objectives. The project measures them separately and retains negative results when a new method helps one objective but harms another.

The original charging studies provide evidence that physical residuals, censoring-aware targets, additional sensing, and restricted schedule changes can help under specified data and control assumptions. The image and trajectory studies motivate selective repair and decisions near safety boundaries. The project's extensions make the alternatives explicit: an internal intervention is compared with a matched output correction; a repaired mask is compared with preserving the original mask; a faster action is compared with the existing action and a simple margin rule; and a learned information policy is compared with fixed policies that already exploit useful historical information. [S-PC; S-TWIN; S-MAP; S-PRE; S-PLAN]

Current performance should be assessed in three layers. First, earlier positive experiments remain valid within their stated cohorts and comparators. Second, v0.16 contains measurable local improvements, including output correction against the original predictor and segmentation gains on selected in-distribution conditions. Third, the full replacement decisions are negative because accuracy, safety, invariance, or performance against stronger alternatives failed somewhere in the required evaluation. Aggregating those layers into a single project success rate would discard the research questions that distinguish them. [S-HCLAIMS; S-CLAIMS; S-CONTRACTS]

The implementation is a research execution and evidence package. It supports dependency restoration, controlled simulation and fitting, evaluation, saved-data auditing, and result inspection. It does not establish operational readiness for autonomous driving, charger control, or an online prediction service. The current record includes 22 newly fitted estimators in v0.16, a 223-check saved-data audit, and an earlier full-replay record covering 11 result JSON files and 2,631 arrays in 327 evaluation files. A separate restoration check verified the archived dependencies in a new Linux location on the same physical computer. A full run on a second physical computer and independent external reproduction remain unperformed. [S-MODELS; S-AUDIT; S-REPLAY; S-RESTORE]

The next experiments should address the failures directly. Priority questions are whether pre-decision features can rank genuinely safe planning improvements, whether segmentation repair and fallback can preserve both ordinary and shifted conditions, whether physical invariance can be protected without losing intervention accuracy, and whether information-value estimates contain usable signal beyond fixed policies. New confirmation data are necessary after a rule is changed using the current confirmation results. The final chapters specify these proposals without treating their expected benefits as observed performance.

## Reader guide

Physics-Guided Learning and Decision Systems is the current name of the research software suite previously called WorldMechanics. Historical archive filenames, source-document titles and frozen verification records retain that earlier name. The research checkpoint, component names and reported results are unchanged.

Chapters 1 through 4 establish the scope, research questions, prior work, data, and common evaluation language. Chapters 5 and 6 cover the physical studies, followed by segmentation, planning, and information acquisition in Chapters 7 through 9. Chapters 10 through 14 synthesize the achievements, explain implementation and reproduction, assess limitations, and state the next research questions. The appendices contain implementation identifiers, settings, version history, the full claim index, source identities, and reproduction details.

Numerical improvements always retain their comparator and cohort. A percentage point difference describes an absolute difference between rates expressed as percentages. A relative error reduction divides the decrease by the comparator error. A lower or upper confidence bound is reported as such, rather than relabeled as a symmetric confidence interval. All results are attributed to the recorded source; descriptive analysis is identified explicitly.

## Notation and terminology

| Symbol or term | Meaning | Unit or interpretation |
|---|---|---|
| i | Independent scenario, or the study-specific independent observational unit | The statistical unit is specified for each study |
| h_i | Information available before the decision | History, observation, or permitted observation bundle |
| z_i | Features derived from permitted information | A model input, not an additional sensor count |
| a_i | Chosen correction, physical action, or information policy | Its meaning depends on the branch |
| L_i or J_i | Evaluated loss or decision objective | Lower is better; units are branch-specific |
| Delta | Candidate value minus comparator value | Negative improves error or cost; positive improves F1 or progress |
| I, u, P, C | Current, commanded supply current, maximum pre-taper acceptance current, and battery capacity | I, u, and P are in A; C is in kWh in the physical source law |
| SOC | State of charge | Fraction unless a source states otherwise |
| m and L | True safety margin and estimated lower safety margin | Metres in planning studies |
| sigma | Predictive scale | Kept separate from the SOC symbol |
| TP, FP, FN | True positive, false positive, and false negative counts | Pixel counts before the specified F1 aggregation |
| ADE and FDE | Average and final displacement error | Metres; endpoint and valid-observation rules differ |
| ID and OOD | In-distribution and out-of-distribution evaluation conditions | Relative to the specific development protocol |
| pp | Percentage points | A change of 0.01 in an F1 fraction is 1 pp |
| Scenario | One independent generated root and all its repeated conditions | Code uses the identifier root |
| Confirmation | Evaluation of a policy after its selection rules are frozen | Its later reuse for design requires new confirmation |
| Acceptance rule | Recorded conjunction of required performance and protection criteria | Code and historical documents often call this a gate |
| Original predictor | Prediction before the evaluated repair or policy | Often stored with the key raw |

The extension names are Physical-Causal-Intervention, MAPSCALE-RepairSelect, PrePlan-Boundary, and TwinResolve-ValueRoute. Their roles are defined in Chapter 1. File names, configuration keys, policy keys, and artifact hashes appear only where they identify reproducible evidence or resolve an implementation ambiguity. [S-CONTRACTS]

## 1 Project overview and evidence scope

### 1.1 Research definition

The project investigates a recurring difficulty in applied machine learning: a model may expose an apparent error or uncertainty without exposing enough information to choose a beneficial intervention. Correcting the prediction, moving an internal representation, selecting a different physical action, or purchasing additional information can each introduce a new loss. The project asks whether an observation-based decision rule can improve the relevant endpoint while preserving conditions that should not change. [S-PLAN; S-PROTOCOL]

The program extends existing projects rather than presenting a single jointly trained model. Physical-Causal Interpretability examines electric vehicle charging physics, observational ambiguity, internal representations, and intervention effects. MAPSCALE studies the recovery of missed segmentation support and preservation of already correct predictions. PrePlan-RiskFM connects trajectory prediction and uncertainty to action-level safety and progress. TwinResolve studies the relationship between charging forecasts, scheduling choices, and the value of additional historical information. Their shared experimental form is useful for comparison, but it does not imply that they share one dataset, loss, training pipeline, or deployment environment. [S-PC; S-MAP; S-PRE; S-TWIN]

Table 1. Research branches and their decision targets

| Research lineage | Extension and decision | Input allowed at decision time | Main evaluated outcome |
|---|---|---|---|
| Physical-Causal Interpretability | Physical-Causal-Intervention Representation changes or selects an internal intervention | Recipient, donor, crossed-condition observations and fixed-model summaries | Intervention effect accuracy and invariance |
| Physical-Causal Interpretability | Physical-Causal-Intervention Output selects a correction | Local history and fixed prediction features | Response accuracy, factual error, and rare large errors |
| MAPSCALE | MAPSCALE-RepairSelect selects an original or repaired mask | Original predictions, candidate summaries, and observation-based features | Segmentation F1 and preservation across conditions |
| PrePlan-RiskFM | PrePlan-Boundary selects a more progressive or original action | Observed history, fixed forecasts, margins, and action features | Progress, safe opportunity capture, and newly unsafe actions |
| TwinResolve | TwinResolve-ValueRoute selects a fixed information policy | Features computed before optional information purchase | Simulated cost including acquisition penalties |

The physical representation and output branches test different intervention locations. Treating them as interchangeable would hide both their information requirements and their failure modes. The representation experiment can use a richer paired observation bundle than an ordinary single-history predictor, whereas the output selector has a local 16-feature input. The report therefore attributes each performance claim to the corresponding information contract. [S-NATIVE-CODE; S-OUTPUT-CODE; S-CONTRACTS]

### 1.2 Core contributions

The contributions comprise problem-specific modeling, algorithm adaptation, system implementation, evaluation design, and experimental findings. The physical work constructs explicit examples in which distinct latent states produce the same observations but different responses to an intervention. It then evaluates whether additional sensing, history, or structured modeling changes that ambiguity. These results support conclusions under the specified physical and observational assumptions; they do not establish that a learned latent coordinate is a unique physical mechanism. [S-PC; S-ORIGINAL-SYNTHESIS]

The intervention studies connect model internals to stronger controls. No intervention, random and orthogonal directions, output interpolation, shrinkage, and physically constrained corrections test different explanations for an apparent gain. Selective repair and information routing extend the same discipline to downstream decisions: every candidate is compared with alternatives that can preserve the original result or apply a simple fixed policy. [S-DOS; S-CONTRACTS]

A further contribution is the evaluation and evidence implementation. The package preserves scenario identities, stage-specific generation, frozen rules, paired arrays, original archive hashes, fitted model metadata, and acceptance decisions. It records a failed replacement even when one average metric improves. This makes the research more auditable and permits narrower positive claims without converting those claims into unsupported system-wide superiority. [S-PROVENANCE; S-REPRO; S-VERIFY-CODE]

### 1.3 Quantitative orientation

Table 2 introduces representative findings. Each is expanded in its project chapter. The table deliberately retains the limiting condition that changes the interpretation of the positive number.

Table 2. Representative achievements and the conditions that qualify them

| Study and independent cohort | Comparison | Observed change | Interpretation |
|---|---|---|---|
| PrePlan v0.02, 256 synthetic scenarios | Proposed point forecast versus quadratic-history comparator | ADE 2.141592 to 2.066033 m, a 3.53% reduction | A point-prediction gain; planning and coverage requirements remained separate |
| MAPSCALE v0.07, 200 scenarios | Temporal information versus current-only input | F1 +1.500931 pp; adjusted interval [1.149435, 1.879070] pp | Evidence for temporal information under the controlled source distribution |
| MAPSCALE v0.10, 80 new scenarios | Strong simple appearance repair versus its comparator | F1 0.959851097 to 0.964499042 | A +0.464794 pp gain without new fitting |
| Physical Representation v0.13, 768 scenarios | Conditional rotation versus matched 34-parameter output interpolation | Effect error 1.627005 to 1.483341 A, an 8.83% reduction | Null-response upper bound 0.110818 A exceeded the 0.1 A limit |
| Physical Output v0.16, 3,200 response-eligible scenarios | Selected candidate versus original predictor | Response MAE -0.043312 A; interval [-0.049291, -0.037270] A | Candidate was worse than the stronger v0.12 policy |
| MAPSCALE v0.16, 80 scenarios with eight ID conditions | Additional-candidate selector versus original mask | Mean F1 +0.997987 pp; one-sided 99% lower bound +0.726253 pp | Two clean OOD conditions suffered large losses |

Sources: historical claims and latest result ledger. The version-specific protocols define the interval families and exact populations. These effects are not pooled across tasks. [S-HCLAIMS; S-CLAIMS]

### 1.4 Evidence levels and report boundary

Four original reports, the frozen repository, saved arrays, version histories, implementation contracts, and operational verification records form the project evidence base. Scientific numerical claims are traced to the original reports and recorded artifacts. [S-ORIGINAL-SYNTHESIS; S-PROVENANCE]

The report uses five distinct verification descriptions. An original reported result is a value found in its source report. A saved-result check recomputes a quantity or decision from existing data. A recorded full replay is an earlier rerun of the same implementation. A restoration check verifies that archived files and an execution environment can be reconstructed. Independent reproduction requires a separate implementation or independently executed study with an explicitly described relationship to the original. Only the first four have evidence in the current record, and their exact scope differs. [S-AUDIT; S-REPLAY; S-RESTORE]

No new training, new confirmation scenario generation, or new field experiment was performed for this report. Additional figures summarize existing results. Two explanatory cases and a decomposition of saved decisions are descriptive analyses of stored arrays. They do not provide new independent observations or validate a newly chosen policy.

## 2 Motivation objectives and problem definitions

### 2.1 Why prediction accuracy does not settle the decision problem

An electric vehicle may draw less current because the supply is constrained, the battery cannot accept more, the state of charge is high, or tapering has begun. Several latent explanations can fit the same short observation history. A model that predicts current accurately can therefore make the wrong prediction about a changed command. The physical studies make this problem explicit and distinguish ordinary forecasting from intervention-effect prediction. [S-PC]

In segmentation, expanding a mask can recover missed pixels while adding false positives or deleting correctly detected support after alignment and refinement. The useful question is whether the chosen repair improves the intended segmentation criterion on a new scene while preserving conditions where the original mask already works. The later synthetic studies isolate temporal information, appearance adjustment, candidate quality, and candidate selection, because these are different sources of improvement. [S-MAP; S-DOS]

In planning, an average displacement error does not indicate whether uncertainty has been represented correctly near an action boundary. An optimistic error near a collision constraint can matter more than a larger error elsewhere. Conversely, always choosing a slower or stationary action can reduce unsafe choices at the cost of progress. PrePlan therefore evaluates prediction, uncertainty, and the selected action separately. [S-PRE; S-PROTOCOL]

In information acquisition, a better forecast has value only if it changes the selected action enough to cover its acquisition and control costs. Additional historical information may be unnecessary in an easy scenario, useful in a difficult one, or too weakly predictable before purchase. TwinResolve tests these possibilities with shared simulated futures and explicit information policies. [S-TWIN; S-TWIN-CODE]

### 2.2 Common mathematical formulation

Let h_i denote the information allowed before a decision in scenario i. A fixed prediction system f produces quantities from which features z_i are computed. A policy selects an action a_i from the available action set A_i. The scenario includes evaluation information, such as a future trajectory or latent physical state, that is unavailable to the deployed selector.

$$
z_i=\phi(h_i,f(h_i)),\qquad a_i=\pi(z_i),\qquad a_i\in\mathcal A_i.
$$

The paired contrast with a fixed comparator b is

$$
\Delta_i=L_i\{\pi(z_i)\}-L_i\{b(h_i)\},\qquad
\widehat\Delta=\frac{1}{n}\sum_{i=1}^{n}\Delta_i.
$$

This is an explanatory abstraction of the branch-specific implementations, not a joint loss optimized across all projects. For error and cost, negative differences are beneficial. For F1 and progress, the reported contrast is candidate score minus comparator score, so positive differences are beneficial. Protection criteria may involve a maximum over conditions, the count of newly harmful decisions, or a confidence bound rather than this mean alone. [S-PROTOCOL; S-CONTRACTS]

The distinction between allowed features and evaluation information is essential. Future trajectories and latent truth are excluded from execution features. Depending on the stage, they legitimately form supervised targets, development scores, calibration decisions, and final evaluation outcomes. Calling truth an evaluation-only variable throughout the entire research pipeline would be inaccurate. The relevant restriction concerns what the selector receives when it chooses an action. [S-NATIVE-CODE; S-OUTPUT-CODE; S-TWIN-CODE]

### 2.3 Objectives and recorded requirements

The program has four scientific objectives: improve useful predictions, test whether structured interventions carry the intended physical effect, select beneficial corrections or physical actions, and choose additional information when its net value is positive. Engineering objectives include executable experiments, preserved result identities, reproducible aggregation, and restoration of external dependencies. These objectives require different tests and cannot be reduced to one accuracy metric. [S-PLAN; S-REPRO]

Recorded success requirements also changed across studies. The original TwinResolve control work includes an energy-improvement requirement of 0.10 kWh in some experiments, while later restricted daily exchange uses separate energy and tail-loss requirements. The latest information-selection objective has a practical mean improvement threshold of 0.001 in a composite simulation objective. Those thresholds have different units. Similarly, the original PrePlan coverage target and the latest requirement of zero newly unsafe decisions address different endpoints. The report preserves the requirements attached to the experiment in which they were used. [S-TWIN; S-PRE; S-PROTOCOL]

Table 3. Purpose of the latest acceptance requirements

| Branch | Intended improvement | Required protection or comparison |
|---|---|---|
| Physical Representation | Improve physical effect accuracy relative to matched output control | Maintain the specified null-cell and command protection bound |
| Physical Output | Improve response and factual prediction while controlling tail events | Satisfy calibration and confirmation rules, including stronger historical comparators |
| MAPSCALE | Improve or preserve F1 relative to original, union, and established selector | Preserve legacy conditions and avoid damage relative to raw masks on specified OOD conditions |
| PrePlan | Increase progress by choosing useful adjacent actions | No newly unsafe decisions and sufficient changed-support safe headroom in each replica |
| TwinResolve | Reduce information-policy cost compared with all required fixed policies | Satisfy stage-wise uncertainty and checkpoint consistency rules, plus the confirmation practical margin |

Exact inequalities, uncertainty procedures, and stage-specific differences are given in the project chapters and Appendix C. The table introduces the purpose without substituting a new common rule for the recorded ones. [S-CONTRACTS; S-PROTOCOL; S-FOLLOWUP]

### 2.4 Assumptions and practical scope

Synthetic experiments assume the specified generator, action menu, observation process, and loss function. They permit controlled counterfactual comparisons that would be difficult to obtain from field records, but they do not establish the prevalence of those conditions in a target population. The charging simulations also use fixed weights for electricity and information acquisition. The acquisition penalty is a model assumption applied to actual simulated purchases; it is not a measured service fee or hardware cost. [S-PC; S-TWIN-CODE]

The current planning experiments use a small fixed action menu and synthetic agents. The segmentation extensions use controlled probability and mask scenarios rather than retraining a current large image model on a new field dataset. The physical representation experiment assumes access to recipient, donor, and crossed-condition observation bundles. These assumptions are part of the contribution's scope, not incidental implementation details. [S-CONTRACTS]

No additional numerical performance target is introduced retrospectively. Proposed requirements for future field trials, latency budgets, scale tests, or new risk tolerances must be specified before those evaluations. Chapter 13 identifies the decisions needed to define them.

## 3 Related work and contributions

### 3.1 Causal abstraction and internal intervention

Interchange intervention training provides a way to align low-level neural behavior with high-level causal structure by comparing the consequences of corresponding interventions. Distributed alignment search addresses the alignment between interpretable variables and distributed neural representations. These works motivate intervention-based tests rather than relying only on correlations between activations and labels. The physical studies apply related intervention and alignment principles to small charging models with explicit latent factors and matched controls. [R-IIT; R-DAS; S-PC]

The interpretation must respect identifiability. An alignment that reproduces selected intervention behavior does not by itself identify a unique latent mechanism. The observability counterexamples in the physical study further show why an input may not determine the desired physical counterfactual. The identifiability literature is used here to frame that limit; its theoretical results are not claimed as a new theorem proved by this project. [R-IDENT; S-PC]

The project's specific contribution is the construction and evaluation of physically meaningful intervention targets, observation-equivalent examples, donor contracts, output controls, and invariance requirements. The report therefore presents success against the relevant output and random-direction controls before attributing a result to the intended internal representation. Later failures under stronger controls remain part of the evidence.

### 3.2 Risk calibration and downstream decisions

Learn then Test separates learning a predictor from testing candidate decision rules against risk requirements. Its guarantees depend on the specified tests, dependence assumptions, and error-control procedure. The project uses calibration and acceptance concepts in several versions, but the latest empirical scenario-bootstrap rules are not automatically equivalent to a complete Learn then Test procedure. A reference to the literature does not transfer its guarantee to a different implementation. [R-LTT; S-CONTRACTS]

End-to-end conformal calibration studies uncertainty in relation to a downstream optimization objective. It is relevant to PrePlan's distinction between point forecasts, interval behavior, and selected actions. The current project uses its own residual corrections, margins, and action rules. It does not claim implementation of that paper's full optimization architecture or a theorem inherited from it. [R-E2E; S-PRE]

The project contributes empirical tests of how calibration and selection interact with strong simple comparators and rare failure conditions. An interval or safety score can improve without yielding a better decision policy. Conversely, a mean progress improvement can include progress obtained through newly unsafe actions. These distinctions are measured directly in the current experiments.

### 3.3 Information value and selective routing

The literature on selecting computations formalizes the value of spending additional computational effort before acting. Learning to defer studies the choice among prediction systems or experts. Both provide a useful conceptual basis for TwinResolve's question: can information available before purchase identify when a particular information policy is worthwhile? [R-COMPUTE; R-DEFER]

TwinResolve uses a finite set of information policies and regression targets obtained from shared simulated futures. The current implementation is not a general optimal metareasoning solver, and the routing consistency guarantees of the cited learning-to-defer work are not established for its Ridge-based selection rule. Its contribution lies in the observation contract, finite information actions, acquisition accounting, comparison of future-allocation designs, and experimental assessment against fixed policies. [S-TWIN-CODE; S-TWIN-ALLOCATION]

### 3.4 What is reused and what is developed

Table 4. Relationship between established methods and project contributions

| Technical area | Reused foundation | Project-specific development | Evidence |
|---|---|---|---|
| Physical prediction | Small sequence models, residual prediction, standard regressors | Charging laws, censoring treatments, sensor and acquisition experiments | Original Physical and Twin studies |
| Internal intervention | Interchange interventions and subspace alignment principles | Physical target construction, crossed observations, invariance tests, targeted guards | Original and extended physical experiments |
| Output correction | Regression, classification, projection, interpolation | Correction constraints, separate harm and avoidance targets, stage-specific selection | Physical Output code and saved results |
| Segmentation | Existing U-Net, DeepLab, and SegFormer backbones | Support repair, preservation constraints, synthetic candidate selection and fallback | Original MAPSCALE and versioned results |
| Planning | Point forecasting, calibrated margins, fixed action evaluation | Boundary correction, adjacent-action targets, safe opportunity accounting | PrePlan source and results |
| Information selection | Ridge regression and finite policy comparison | Historical views, acquisition penalties, future allocation, abstention margin | TwinResolve source and results |
| Research infrastructure | Python numerical libraries, hashing, archive formats | Scenario registries, immutable source mapping, saved-array audits, restoration checks | Verification and reproduction code |

Sources: original design register, implementation contracts, and related-work review. The table distinguishes the scientific design from the numerical library that fits an estimator. [S-ORIGINAL-SYNTHESIS; S-CONTRACTS; S-RELATED]

The evidence supports application-specific methodological and engineering contributions and several experimental findings. A universal superiority claim, a new general causal identification theorem, or state-of-the-art performance on a current official benchmark is not established by this record.

## 4 Data common architecture and evaluation design

### 4.1 Data lineage

The original projects and the latest extensions use different sources and serve different purposes. Public field data anchor parts of the charging prediction research. The original image study evaluates selected segmentation development examples. PrePlan combines a historical motion-data result, a separate synthetic forecasting study, and exploratory pedestrian evaluation. The latest branches in this research suite primarily use controlled synthetic scenarios and inherited fixed components. A later synthetic study therefore cannot be described as an independent field confirmation of an earlier public-data result. [S-PC; S-TWIN; S-MAP; S-PRE; S-PROVENANCE]

Table 5. Data sources and their role in the evidence

| Source family | Recorded use | Independent unit and restrictions |
|---|---|---|
| ACN charging data and ACN-Sim | Field current prediction, session behavior, and controlled charging studies | Session, week, site, day, or panel according to the original experiment |
| Electric Nation charging records | Physical residual forecasting and cross-region evaluation | Charger and session exposure must be distinguished from the current split |
| KIT charging characterization | Physical and battery-response reference data | Exact archived version and use are determined by project manifests |
| Original MAPSCALE images and fixed backbone predictions | Segmentation development and repair analysis | 16 frames from two contexts, with positive support concentrated in one context |
| Original motion and pedestrian records | Historical P77 result and separate ETH/UCY exploration | Selected tracks, scenes, and overlapping windows have distinct roles |
| Project synthetic generators | Controlled intervention, mask, trajectory, and information-policy comparisons | Generated scenario with all repeated commands, views, and futures kept together |

The official ACN portal identifies the data source and registration conditions. ACN-Sim supplies an open simulator whose software license is distinct from the data access terms. Electric Nation includes records whose measurement intervals and field meanings require attention to the specific export. The KIT record supplies its own data license. ETH and UCY source conditions and mirrored preprocessing must not be conflated with the license of a model repository that hosts a convenient copy. Waymo's dataset terms and official evaluation procedure are separate from a historical claim recorded in the project. [D-ACN; D-ACN-REGISTER; D-ACNSIM-PAPER; D-ACNSIM-CODE; D-UK; D-UK-FIELDS; D-KIT; D-ETH; D-UCY; D-ETHUCY-MIRROR; D-WAYMO-TERMS]

Waymax, MOVi, and Argoverse 2 are potential extensions for future evaluation. They are not part of the latest completed evaluation merely because their official descriptions were reviewed. [P-WAYMAX; P-MOVI; P-AV2]

[[FIGURE:F02]]

### 4.2 Observation paths and privileged evaluation information

The common architecture diagram explains the research pattern. Each branch retains its own fixed model, candidate menu, features, and objective. Training may use simulator truth or held-out labels to define a target, while the final selector consumes only the permitted pre-decision features. Evaluation then compares the selected action and its alternatives within the same scenario. [S-CONTRACTS]

[[FIGURE:F01]]

The physical representation branch receives the richest observation bundle: recipient and donor observations, crossed conditions, and fixed-model outputs. The output branch uses local history features. MAPSCALE features describe observed predictions and candidates, not the true mask or the condition label. PrePlan uses observed history, forecasts, and margins; true future positions define evaluation outcomes. TwinResolve selects a policy before optional information is purchased. Its two additional views reveal more historical records, not future truth. [S-NATIVE-CODE; S-OUTPUT-CODE; S-MAP-CODE; S-PRE-CODE; S-TWIN-CODE]

### 4.3 Splits and independent sample counts

Table 6. Latest generated and reused scenario counts

| Branch | Fitting source | Development | Calibration | Confirmation |
|---|---|---:|---:|---:|
| PrePlan, each of three replicas | 4,096 generated scenarios | 1,024 | 1,024 | 1,536 |
| Physical Representation | 512 historical fitting scenarios | 192 | 384 | 512 |
| Physical Output | Natural fitting pool 2,400; separate enrichment pool 6,400 with 2,400 selected | 800 | 2,000 | 8,000 |
| MAPSCALE main | 180 historical roots with six nonperiodic views, giving 1,080 dependent rows | 32 | 48 | 80 |
| TwinResolve | 128 fitting roots | 64 | 64 | 96 |
| MAPSCALE follow-up | Fixed earlier models and candidates | No new development cohort | 48 | 80 |

Across these generation operations, 44,368 new scenarios were recorded, including 13,376 confirmation scenarios. These are workload totals across different branches, not the sample size of a shared statistical test. The optional 256 new fitting roots mentioned for the physical representation branch were not used. PrePlan's fitting subset contains only eligible adjacent-action rows, and its exact fitted subset count is not separately recorded in the common ledger. [S-PROTOCOL; S-FOLLOWUP; S-CONTRACTS]

Stage-specific seed namespaces separate fitting, development, calibration, and confirmation. Reused historical fitting data are identified as reused rather than counted as new evidence. Excluding periodic views from the latest MAPSCALE fitting step does not establish that the complete inherited pipeline has never encountered periodic behavior. Similarly, a charger held out in the current physical forecasting round may have appeared in an earlier research round. In one original UK follow-up, only three of 60 held-out chargers, comprising 18 sessions, were unexposed across all earlier rounds. [S-PROVENANCE; S-PC; S-CONTRACTS]

### 4.4 Data quality and leakage assessment

The synthetic generators give explicit truth under their assumptions and permit matched comparisons. They do not reproduce every sensor fault, label error, frequency imbalance, missingness pattern, or behavioral response found in operational data. Scenario-level splitting prevents repeated views from being mistaken for new independent scenarios, but it does not by itself validate the generator as a model of a real population. [S-DOS; S-CONTRACTS]

For the original field datasets, this report has not newly computed a complete variable-level missingness, duplicate, timestamp, and label-quality audit. The original reports document study-specific preprocessing and exclusions; those records support the corresponding conclusions. The absence of a new common audit remains a limitation on broader claims about data quality. For original MAPSCALE, the small number of contexts and repeated development use materially limits scene generalization. For pedestrian forecasting, many overlapping windows do not replace independent scenes. [S-ORIGINAL-SYNTHESIS; S-MAP; S-PRE]

The latest saved-data checks verify identities, dimensions, finite values, recorded statistics, and specified selection contracts. They are evidence of internal consistency. They cannot certify that unobserved latent variables are identifiable, that source labels are error-free, or that every earlier experimental choice was independent of the final benchmark. The project therefore retains separate data-quality, exposure, and scientific-validation records.

### 4.5 Metrics and aggregation

A metric's unit and aggregation order are part of its definition. Physical effect MAE compares predicted and true intervention differences in amperes. Absolute counterfactual MAE compares the intervened outcome itself. Output response MAE uses the specified two-world, two-command contrast, while factual MSE has squared-ampere units. Null distortion can be an overall mean, a maximum over cell means, or a mean of within-scenario maxima. Those three quantities answer different questions. [S-CONTRACTS]

Latest segmentation F1 is computed by pooling TP, FP, and FN across five pairs within a scenario and condition, then taking the prescribed condition and scenario averages. It is not an average of five pair-level F1 values. Original image-level pixel pooling follows the original report's contract. [S-MAP-CODE; S-MAP]

Trajectory ADE averages errors at valid timestamps; FDE evaluates the specified forecast endpoint. In the relevant forecasting studies in this research suite, a missing endpoint is not silently replaced by the last valid observation. Minimum ADE or FDE over multiple proposed trajectories is a different metric from error of a single prediction. [S-PRE; S-DOS]

PrePlan progress is the distance of a selected three-second action, averaged over all evaluated scenarios. A newly unsafe event occurs when the comparator was safe and the selected candidate has negative true margin. Changed-support safe headroom averages the attainable true-safe progress gain over the full cohort, restricted in the numerator to scenarios whose action changed. It is not a clearance distance or an average restricted to changed cases. [S-PRE-CODE; S-CONTRACTS]

TwinResolve combines unserved energy, a weighted electricity-cost term, and a penalty for purchased historical views. Its composite objective is not labeled dollars or kWh as a whole. Actual purchased views, simulated future draws, and processor time are separate quantities. [S-TWIN-CODE]

### 4.6 Statistical uncertainty and selection

For the latest synthetic studies, the resampling unit is an independent scenario. Commands, worlds, masks, actions, checkpoints, and futures associated with that scenario stay together. The same comparator and candidate are evaluated on matched scenarios. This preserves pairing and avoids treating correlated repeated measurements as extra independent samples. [S-CONTRACTS]

PrePlan progress uses a 4,000-resample scenario bootstrap with a two-sided 95% interval. MAPSCALE uses a 4,000-resample scenario bootstrap and one-sided 99% lower bounds. The physical representation study uses 2,000 resamples, including a one-sided 99% upper bound for effect differences and a simultaneous maximum bound over specified null cells and commands. Output combines response and MSE intervals with distinct protection and event-rate procedures. TwinResolve averages fixed checkpoints within each scenario and uses 4,000 scenario resamples with the one-sided quantile 1-0.05/6. The report retains these differences. [S-CONTRACTS]

A confidence procedure only supports the population, pairing, and comparison family to which it was applied. It does not control all decisions made across the entire research history. Repeated development, candidate search, different cohorts, and post hoc analyses must still be disclosed. In original small-sample acquisition studies, bootstrap intervals and exact sign-flip results may lead to different conclusions because they use different assumptions and the number of independent pools is small. [S-PC; S-SUPPLEMENT]

Development selects candidates and margins. Calibration may adjust a threshold, evaluate admissibility, or simply test the already selected policy, depending on the branch. Confirmation applies the frozen decision. The Output implementation freezes the development choice and records calibration failure rather than substituting another candidate. The MAPSCALE calibration record contains no OOD observations, so an OOD Boolean that defaults to true there is not an observed OOD success. These implementation details matter to the final verdict. [S-CONTRACTS]

### 4.7 Comparison fairness and resource accounting

The strongest interpretation compares methods with the same available information, source data, preprocessing, fixed predictors, selection opportunities, and stated computational budget. Identical parameter counts or update counts do not guarantee identical information or computation. TwinResolve's three allocation strategies each select 2,048 future samples, but a common bank of 4,096 was generated. That experiment compares allocation within an available bank; it does not demonstrate a halving of actual simulation time. [S-TWIN-ALLOCATION]

The Output enrichment experiment also has a separate pool-generation cost. Reusing a fixed backbone is different from retraining it, and the 22 newly fitted estimators in v0.16 should not be called 22 foundation models. Failed runs, reduced experiments, revised protocols, and repaired result summaries remain in the version history. Repeating a saved-data audit does not increase the independent sample size. [S-MODELS; S-HISTORY]

The remaining chapters apply these definitions to each method. They report both the intended gain and the protection condition that determines whether the method can replace its baseline.
