# Physics-Guided Learning and Decision Systems

Comprehensive Technical Report

Physical Modeling, Counterfactual Prediction, and Risk-Aware Decision-Making

Evidence through v0.16.0  
Report date 30 November 2026  
Code baseline f0eaa04089cb1f30ee281dfe84165861cd914af7

# Abstract

Physics-Guided Learning and Decision Systems studies whether information available before a decision can identify useful interventions on a prediction or control system. It extends four research projects: Physical-Causal Interpretability, MAPSCALE, PrePlan-RiskFM, and TwinResolve. The work combines small predictive models, explicit physical and decision constraints, selective correction, and paired evaluation against strong alternatives. The resulting research package contains five current experimental branches because physical intervention is evaluated separately at the internal representation and output levels.

The evidence includes original studies using public electric vehicle charging, image, and trajectory data; controlled synthetic studies; development across versions v0.01 through v0.16; and saved implementation, evaluation, and reproduction records. Positive results are specific to their conditions. Examples include a 3.53% reduction in trajectory average displacement error against a quadratic-history comparator in v0.02, a 1.500931 percentage point segmentation F1 gain from temporal information in v0.07, and an 8.83% reduction in physical intervention effect error in v0.13. The last result did not satisfy its separate invariance condition. In the latest output-correction study, response error decreased by 0.043312 A relative to the original predictor, but the candidate remained worse than the stronger v0.12 policy. The latest mask selector improved mean F1 on its eight in-distribution conditions while losing substantially on two clean conditions outside that distribution. [1, 2]

None of the five v0.16 candidates met every condition required to replace its fixed baseline. A separate MAPSCALE follow-up also failed its full acceptance rule. These outcomes identify limits of conditional selection, weakly observed intervention targets, rare-harm protection, and simulation-based estimates of information value. The report distinguishes these findings from untested explanations and separates original reported results, saved-array checks, recorded reruns, and external reproduction. It provides the mathematical definitions, architectures, implementation contracts, quantitative comparisons, limitations, and reproducibility procedures needed to assess the work and design subsequent experiments. [3, 4, 5]

# Executive summary

The central result is a set of conditional improvements together with a clear record of where those improvements cease to justify replacing an existing policy. Average prediction error, recovery of a physical intervention effect, safe progress, and the net value of additional information are different objectives. The project measures them separately and retains negative results when a new method helps one objective but harms another.

The original charging studies provide evidence that physical residuals, censoring-aware targets, additional sensing, and restricted schedule changes can help under specified data and control assumptions. The image and trajectory studies motivate selective repair and decisions near safety boundaries. The project's extensions make the alternatives explicit: an internal intervention is compared with a matched output correction; a repaired mask is compared with preserving the original mask; a faster action is compared with the existing action and a simple margin rule; and a learned information policy is compared with fixed policies that already exploit useful historical information. [6, 7, 8, 9, 10]

Current performance should be assessed in three layers. First, earlier positive experiments remain valid within their stated cohorts and comparators. Second, v0.16 contains measurable local improvements, including output correction against the original predictor and segmentation gains on selected in-distribution conditions. Third, the full replacement decisions are negative because accuracy, safety, invariance, or performance against stronger alternatives failed somewhere in the required evaluation. Aggregating those layers into a single project success rate would discard the research questions that distinguish them. [1, 2, 11]

The implementation is a research execution and evidence package. It supports dependency restoration, controlled simulation and fitting, evaluation, saved-data auditing, and result inspection. It does not establish operational readiness for autonomous driving, charger control, or an online prediction service. The current record includes 22 newly fitted estimators in v0.16, a 223-check saved-data audit, and an earlier full-replay record covering 11 result JSON files and 2,631 arrays in 327 evaluation files. A separate restoration check verified the archived dependencies in a new Linux location on the same physical computer. A full run on a second physical computer and independent external reproduction remain unperformed. [12, 13, 14, 15]

The next experiments should address the failures directly. Priority questions are whether pre-decision features can rank genuinely safe planning improvements, whether segmentation repair and fallback can preserve both ordinary and shifted conditions, whether physical invariance can be protected without losing intervention accuracy, and whether information-value estimates contain usable signal beyond fixed policies. New confirmation data are necessary after a rule is changed using the current confirmation results. The final chapters specify these proposals without treating their expected benefits as observed performance.

# Reader guide

Physics-Guided Learning and Decision Systems is the current name of the research software suite previously called WorldMechanics. Historical archive filenames, source-document titles and frozen verification records retain that earlier name. The research checkpoint, component names and reported results are unchanged.

Chapters 1 through 4 establish the scope, research questions, prior work, data, and common evaluation language. Chapters 5 and 6 cover the physical studies, followed by segmentation, planning, and information acquisition in Chapters 7 through 9. Chapters 10 through 14 synthesize the achievements, explain implementation and reproduction, assess limitations, and state the next research questions. The appendices contain implementation identifiers, settings, version history, the full claim index, source identities, and reproduction details.

Numerical improvements always retain their comparator and cohort. A percentage point difference describes an absolute difference between rates expressed as percentages. A relative error reduction divides the decrease by the comparator error. A lower or upper confidence bound is reported as such, rather than relabeled as a symmetric confidence interval. All results are attributed to the recorded source; descriptive analysis is identified explicitly.

# Contents

- [1 Project overview and evidence scope](#chapter-1)
- [2 Motivation objectives and problem definitions](#chapter-2)
- [3 Related work and contributions](#chapter-3)
- [4 Data common architecture and evaluation design](#chapter-4)
- [5 Physical-Causal Interpretability](#chapter-5)
- [6 Physical-Causal-Intervention Representation and Output](#chapter-6)
- [7 MAPSCALE and MAPSCALE-RepairSelect](#chapter-7)
- [8 PrePlan-RiskFM and PrePlan-Boundary](#chapter-8)
- [9 TwinResolve and TwinResolve-ValueRoute](#chapter-9)
- [10 Cross project findings and quantitative achievements](#chapter-10)
- [11 Implementation reproducibility and portability](#chapter-11)
- [12 Interpretation limitations and verification status](#chapter-12)
- [13 Research and engineering roadmap](#chapter-13)
- [14 Conclusions](#chapter-14)
- [Appendix A Implementation terminology](#appendix-a)
- [Appendix B Data and version lineage](#appendix-b)
- [Appendix C Features models and experiment settings](#appendix-c)
- [Appendix D Complete quantitative claim index](#appendix-d)
- [Appendix E Mathematical interpretation and aggregation](#appendix-e)
- [Appendix F Reproduction procedures and artifact identities](#appendix-f)
- [Appendix G Evidence gaps and additional work](#appendix-g)
- [Appendix H Evidence traceability and stored cases](#appendix-h)
- [References](#references)

## Figures

- Figure 1: Research lineage and newly fitted components
- Figure 2: Observation and evaluation information paths
- Figure 3: An observation-equivalent physical counterexample
- Figure 4: Internal and output intervention locations
- Figure 5: Native intervention effects and null protection
- Figure 6: Output correction: response and tail transitions
- Figure 7: MAPSCALE: separate confirmation cohorts
- Figure 8: PrePlan confirmation by replica
- Figure 9: Two stored decisions with different outcomes
- Figure 10: TwinResolve: six confirmation routers
- Figure 11: Execution measurements with separate scopes
- Figure 12: Verification operations and their limits

## Tables

- Table 1: Notation and terminology
- Table 2: Research branches and their decision targets
- Table 3: Representative achievements and the conditions that qualify them
- Table 4: Purpose of the latest acceptance requirements
- Table 5: Relationship between established methods and project contributions
- Table 6: Data sources and their role in the evidence
- Table 7: Latest generated and reused scenario counts
- Table 8: Selected original field and information-acquisition results
- Table 9: Canonical shared-state results, with distinct comparators retained.
- Table 10: Early Physical-Causal-Intervention development and the inference supported by each stage.
- Table 11: Representation confirmation on the same 512 roots
- Table 12: Output sample accounting
- Table 13: Output policies on the same confirmation data
- Table 14: What the original performance supports
- Table 15: Synthetic temporal correction and the evolution of strong comparators
- Table 16: Fixed components and observed features
- Table 17: Target, model, and decision rule
- Table 18: Primary confirmation: a bounded gain and a decisive failure
- Table 19: ETH/UCY: observable correction and scene shift
- Table 20: Historical evolution: what improved and what did not
- Table 21: Fitting, threshold selection, and confirmation requirements
- Table 22: Confirmation, strong controls, and opportunity accounting
- Table 23: Original data and measured forecasting results
- Table 24: Original control results and strong scheduling comparisons
- Table 25: Query-before-information architecture
- Table 26: Current objective and allocation of conditional futures
- Table 27: Latest results and the no-adoption decision
- Table 28: Latest results and the no-adoption decision
- Table 29: Latest results and the no-adoption decision
- Table 30: Future noise and an explanatory saved case
- Table 31: Future noise and an explanatory saved case
- Table 32: Interpretation of the latest candidate comparisons
- Table 33: Recorded execution environment
- Table 34: Verification evidence and practical limits
- Table 35: Objectives and demonstrated status
- Table 36: Proposed work and the decision it would support
- Table 37: Appendix A Implementation terminology
- Table 38: PrePlan 339-column input blocks
- Table 39: MAPSCALE 78-column input blocks
- Table 40: Physical Representation local features
- Table 41: Physical Output local features
- Table 42: MAPSCALE inherited observation features
- Table 43: TwinResolve pre-query features
- Table 44: F6 Portable collection
- Table 45: G5 Prioritized work register

# Notation and terminology

Table 1. Notation and terminology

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

The extension names are Physical-Causal-Intervention, MAPSCALE-RepairSelect, PrePlan-Boundary, and TwinResolve-ValueRoute. Their roles are defined in Chapter 1. File names, configuration keys, policy keys, and artifact hashes appear only where they identify reproducible evidence or resolve an implementation ambiguity. [11]

# 1 Project overview and evidence scope {#chapter-1}

## 1.1 Research definition

The project investigates a recurring difficulty in applied machine learning: a model may expose an apparent error or uncertainty without exposing enough information to choose a beneficial intervention. Correcting the prediction, moving an internal representation, selecting a different physical action, or purchasing additional information can each introduce a new loss. The project asks whether an observation-based decision rule can improve the relevant endpoint while preserving conditions that should not change. [10, 4]

The program extends existing projects rather than presenting a single jointly trained model. Physical-Causal Interpretability examines electric vehicle charging physics, observational ambiguity, internal representations, and intervention effects. MAPSCALE studies the recovery of missed segmentation support and preservation of already correct predictions. PrePlan-RiskFM connects trajectory prediction and uncertainty to action-level safety and progress. TwinResolve studies the relationship between charging forecasts, scheduling choices, and the value of additional historical information. Their shared experimental form is useful for comparison, but it does not imply that they share one dataset, loss, training pipeline, or deployment environment. [6, 8, 9, 7]

Table 2. Research branches and their decision targets

| Research lineage | Extension and decision | Input allowed at decision time | Main evaluated outcome |
|---|---|---|---|
| Physical-Causal Interpretability | Physical-Causal-Intervention Representation changes or selects an internal intervention | Recipient, donor, crossed-condition observations and fixed-model summaries | Intervention effect accuracy and invariance |
| Physical-Causal Interpretability | Physical-Causal-Intervention Output selects a correction | Local history and fixed prediction features | Response accuracy, factual error, and rare large errors |
| MAPSCALE | MAPSCALE-RepairSelect selects an original or repaired mask | Original predictions, candidate summaries, and observation-based features | Segmentation F1 and preservation across conditions |
| PrePlan-RiskFM | PrePlan-Boundary selects a more progressive or original action | Observed history, fixed forecasts, margins, and action features | Progress, safe opportunity capture, and newly unsafe actions |
| TwinResolve | TwinResolve-ValueRoute selects a fixed information policy | Features computed before optional information purchase | Simulated cost including acquisition penalties |

The physical representation and output branches test different intervention locations. Treating them as interchangeable would hide both their information requirements and their failure modes. The representation experiment can use a richer paired observation bundle than an ordinary single-history predictor, whereas the output selector has a local 16-feature input. The report therefore attributes each performance claim to the corresponding information contract. [16, 17, 11]

## 1.2 Core contributions

The contributions comprise problem-specific modeling, algorithm adaptation, system implementation, evaluation design, and experimental findings. The physical work constructs explicit examples in which distinct latent states produce the same observations but different responses to an intervention. It then evaluates whether additional sensing, history, or structured modeling changes that ambiguity. These results support conclusions under the specified physical and observational assumptions; they do not establish that a learned latent coordinate is a unique physical mechanism. [6, 18]

The intervention studies connect model internals to stronger controls. No intervention, random and orthogonal directions, output interpolation, shrinkage, and physically constrained corrections test different explanations for an apparent gain. Selective repair and information routing extend the same discipline to downstream decisions: every candidate is compared with alternatives that can preserve the original result or apply a simple fixed policy. [19, 11]

A further contribution is the evaluation and evidence implementation. The package preserves scenario identities, stage-specific generation, frozen rules, paired arrays, original archive hashes, fitted model metadata, and acceptance decisions. It records a failed replacement even when one average metric improves. This makes the research more auditable and permits narrower positive claims without converting those claims into unsupported system-wide superiority. [20, 21, 22]

## 1.3 Quantitative orientation

Table 3 introduces representative findings. Each is expanded in its project chapter. The table deliberately retains the limiting condition that changes the interpretation of the positive number.

Table 3. Representative achievements and the conditions that qualify them

| Study and independent cohort | Comparison | Observed change | Interpretation |
|---|---|---|---|
| PrePlan v0.02, 256 synthetic scenarios | Proposed point forecast versus quadratic-history comparator | ADE 2.141592 to 2.066033 m, a 3.53% reduction | A point-prediction gain; planning and coverage requirements remained separate |
| MAPSCALE v0.07, 200 scenarios | Temporal information versus current-only input | F1 +1.500931 pp; adjusted interval [1.149435, 1.879070] pp | Evidence for temporal information under the controlled source distribution |
| MAPSCALE v0.10, 80 new scenarios | Strong simple appearance repair versus its comparator | F1 0.959851097 to 0.964499042 | A +0.464794 pp gain without new fitting |
| Physical Representation v0.13, 768 scenarios | Conditional rotation versus matched 34-parameter output interpolation | Effect error 1.627005 to 1.483341 A, an 8.83% reduction | Null-response upper bound 0.110818 A exceeded the 0.1 A limit |
| Physical Output v0.16, 3,200 response-eligible scenarios | Selected candidate versus original predictor | Response MAE -0.043312 A; interval [-0.049291, -0.037270] A | Candidate was worse than the stronger v0.12 policy |
| MAPSCALE v0.16, 80 scenarios with eight ID conditions | Additional-candidate selector versus original mask | Mean F1 +0.997987 pp; one-sided 99% lower bound +0.726253 pp | Two clean OOD conditions suffered large losses |

Sources: historical claims and latest result ledger. The version-specific protocols define the interval families and exact populations. These effects are not pooled across tasks. [1, 2]

## 1.4 Evidence levels and report boundary

Four original reports, the frozen repository, saved arrays, version histories, implementation contracts, and operational verification records form the project evidence base. Scientific numerical claims are traced to the original reports and recorded artifacts. [18, 20]

The report uses five distinct verification descriptions. An original reported result is a value found in its source report. A saved-result check recomputes a quantity or decision from existing data. A recorded full replay is an earlier rerun of the same implementation. A restoration check verifies that archived files and an execution environment can be reconstructed. Independent reproduction requires a separate implementation or independently executed study with an explicitly described relationship to the original. Only the first four have evidence in the current record, and their exact scope differs. [13, 14, 15]

No new training, new confirmation scenario generation, or new field experiment was performed for this report. Additional figures summarize existing results. Two explanatory cases and a decomposition of saved decisions are descriptive analyses of stored arrays. They do not provide new independent observations or validate a newly chosen policy.

# 2 Motivation objectives and problem definitions {#chapter-2}

## 2.1 Why prediction accuracy does not settle the decision problem

An electric vehicle may draw less current because the supply is constrained, the battery cannot accept more, the state of charge is high, or tapering has begun. Several latent explanations can fit the same short observation history. A model that predicts current accurately can therefore make the wrong prediction about a changed command. The physical studies make this problem explicit and distinguish ordinary forecasting from intervention-effect prediction. [6]

In segmentation, expanding a mask can recover missed pixels while adding false positives or deleting correctly detected support after alignment and refinement. The useful question is whether the chosen repair improves the intended segmentation criterion on a new scene while preserving conditions where the original mask already works. The later synthetic studies isolate temporal information, appearance adjustment, candidate quality, and candidate selection, because these are different sources of improvement. [8, 19]

In planning, an average displacement error does not indicate whether uncertainty has been represented correctly near an action boundary. An optimistic error near a collision constraint can matter more than a larger error elsewhere. Conversely, always choosing a slower or stationary action can reduce unsafe choices at the cost of progress. PrePlan therefore evaluates prediction, uncertainty, and the selected action separately. [9, 4]

In information acquisition, a better forecast has value only if it changes the selected action enough to cover its acquisition and control costs. Additional historical information may be unnecessary in an easy scenario, useful in a difficult one, or too weakly predictable before purchase. TwinResolve tests these possibilities with shared simulated futures and explicit information policies. [7, 23]

## 2.2 Common mathematical formulation

Let h_i denote the information allowed before a decision in scenario i. A fixed prediction system f produces quantities from which features z_i are computed. A policy selects an action a_i from the available action set A_i. The scenario includes evaluation information, such as a future trajectory or latent physical state, that is unavailable to the deployed selector.

$$
z_i=\phi(h_i,f(h_i)),\qquad a_i=\pi(z_i),\qquad a_i\in\mathcal A_i.
$$

The paired contrast with a fixed comparator b is

$$
\Delta_i=L_i\{\pi(z_i)\}-L_i\{b(h_i)\},\qquad
\widehat\Delta=\frac{1}{n}\sum_{i=1}^{n}\Delta_i.
$$

This is an explanatory abstraction of the branch-specific implementations, not a joint loss optimized across all projects. For error and cost, negative differences are beneficial. For F1 and progress, the reported contrast is candidate score minus comparator score, so positive differences are beneficial. Protection criteria may involve a maximum over conditions, the count of newly harmful decisions, or a confidence bound rather than this mean alone. [4, 11]

The distinction between allowed features and evaluation information is essential. Future trajectories and latent truth are excluded from execution features. Depending on the stage, they legitimately form supervised targets, development scores, calibration decisions, and final evaluation outcomes. Calling truth an evaluation-only variable throughout the entire research pipeline would be inaccurate. The relevant restriction concerns what the selector receives when it chooses an action. [16, 17, 23]

## 2.3 Objectives and recorded requirements

The program has four scientific objectives: improve useful predictions, test whether structured interventions carry the intended physical effect, select beneficial corrections or physical actions, and choose additional information when its net value is positive. Engineering objectives include executable experiments, preserved result identities, reproducible aggregation, and restoration of external dependencies. These objectives require different tests and cannot be reduced to one accuracy metric. [10, 21]

Recorded success requirements also changed across studies. The original TwinResolve control work includes an energy-improvement requirement of 0.10 kWh in some experiments, while later restricted daily exchange uses separate energy and tail-loss requirements. The latest information-selection objective has a practical mean improvement threshold of 0.001 in a composite simulation objective. Those thresholds have different units. Similarly, the original PrePlan coverage target and the latest requirement of zero newly unsafe decisions address different endpoints. The report preserves the requirements attached to the experiment in which they were used. [7, 9, 4]

Table 4. Purpose of the latest acceptance requirements

| Branch | Intended improvement | Required protection or comparison |
|---|---|---|
| Physical Representation | Improve physical effect accuracy relative to matched output control | Maintain the specified null-cell and command protection bound |
| Physical Output | Improve response and factual prediction while controlling tail events | Satisfy calibration and confirmation rules, including stronger historical comparators |
| MAPSCALE | Improve or preserve F1 relative to original, union, and established selector | Preserve legacy conditions and avoid damage relative to raw masks on specified OOD conditions |
| PrePlan | Increase progress by choosing useful adjacent actions | No newly unsafe decisions and sufficient changed-support safe headroom in each replica |
| TwinResolve | Reduce information-policy cost compared with all required fixed policies | Satisfy stage-wise uncertainty and checkpoint consistency rules, plus the confirmation practical margin |

Exact inequalities, uncertainty procedures, and stage-specific differences are given in the project chapters and Appendix C. The table introduces the purpose without substituting a new common rule for the recorded ones. [11, 4, 5]

## 2.4 Assumptions and practical scope

Synthetic experiments assume the specified generator, action menu, observation process, and loss function. They permit controlled counterfactual comparisons that would be difficult to obtain from field records, but they do not establish the prevalence of those conditions in a target population. The charging simulations also use fixed weights for electricity and information acquisition. The acquisition penalty is a model assumption applied to actual simulated purchases; it is not a measured service fee or hardware cost. [6, 23]

The current planning experiments use a small fixed action menu and synthetic agents. The segmentation extensions use controlled probability and mask scenarios rather than retraining a current large image model on a new field dataset. The physical representation experiment assumes access to recipient, donor, and crossed-condition observation bundles. These assumptions are part of the contribution's scope, not incidental implementation details. [11]

No additional numerical performance target is introduced retrospectively. Proposed requirements for future field trials, latency budgets, scale tests, or new risk tolerances must be specified before those evaluations. Chapter 13 identifies the decisions needed to define them.

# 3 Related work and contributions {#chapter-3}

## 3.1 Causal abstraction and internal intervention

Interchange intervention training provides a way to align low-level neural behavior with high-level causal structure by comparing the consequences of corresponding interventions. Distributed alignment search addresses the alignment between interpretable variables and distributed neural representations. These works motivate intervention-based tests rather than relying only on correlations between activations and labels. The physical studies apply related intervention and alignment principles to small charging models with explicit latent factors and matched controls. [24, 25, 6]

The interpretation must respect identifiability. An alignment that reproduces selected intervention behavior does not by itself identify a unique latent mechanism. The observability counterexamples in the physical study further show why an input may not determine the desired physical counterfactual. The identifiability literature is used here to frame that limit; its theoretical results are not claimed as a new theorem proved by this project. [26, 6]

The project's specific contribution is the construction and evaluation of physically meaningful intervention targets, observation-equivalent examples, donor contracts, output controls, and invariance requirements. The report therefore presents success against the relevant output and random-direction controls before attributing a result to the intended internal representation. Later failures under stronger controls remain part of the evidence.

## 3.2 Risk calibration and downstream decisions

Learn then Test separates learning a predictor from testing candidate decision rules against risk requirements. Its guarantees depend on the specified tests, dependence assumptions, and error-control procedure. The project uses calibration and acceptance concepts in several versions, but the latest empirical scenario-bootstrap rules are not automatically equivalent to a complete Learn then Test procedure. A reference to the literature does not transfer its guarantee to a different implementation. [27, 11]

End-to-end conformal calibration studies uncertainty in relation to a downstream optimization objective. It is relevant to PrePlan's distinction between point forecasts, interval behavior, and selected actions. The current project uses its own residual corrections, margins, and action rules. It does not claim implementation of that paper's full optimization architecture or a theorem inherited from it. [28, 9]

The project contributes empirical tests of how calibration and selection interact with strong simple comparators and rare failure conditions. An interval or safety score can improve without yielding a better decision policy. Conversely, a mean progress improvement can include progress obtained through newly unsafe actions. These distinctions are measured directly in the current experiments.

## 3.3 Information value and selective routing

The literature on selecting computations formalizes the value of spending additional computational effort before acting. Learning to defer studies the choice among prediction systems or experts. Both provide a useful conceptual basis for TwinResolve's question: can information available before purchase identify when a particular information policy is worthwhile? [29, 30]

TwinResolve uses a finite set of information policies and regression targets obtained from shared simulated futures. The current implementation is not a general optimal metareasoning solver, and the routing consistency guarantees of the cited learning-to-defer work are not established for its Ridge-based selection rule. Its contribution lies in the observation contract, finite information actions, acquisition accounting, comparison of future-allocation designs, and experimental assessment against fixed policies. [23, 31]

## 3.4 What is reused and what is developed

Table 5. Relationship between established methods and project contributions

| Technical area | Reused foundation | Project-specific development | Evidence |
|---|---|---|---|
| Physical prediction | Small sequence models, residual prediction, standard regressors | Charging laws, censoring treatments, sensor and acquisition experiments | Original Physical and Twin studies |
| Internal intervention | Interchange interventions and subspace alignment principles | Physical target construction, crossed observations, invariance tests, targeted guards | Original and extended physical experiments |
| Output correction | Regression, classification, projection, interpolation | Correction constraints, separate harm and avoidance targets, stage-specific selection | Physical Output code and saved results |
| Segmentation | Existing U-Net, DeepLab, and SegFormer backbones | Support repair, preservation constraints, synthetic candidate selection and fallback | Original MAPSCALE and versioned results |
| Planning | Point forecasting, calibrated margins, fixed action evaluation | Boundary correction, adjacent-action targets, safe opportunity accounting | PrePlan source and results |
| Information selection | Ridge regression and finite policy comparison | Historical views, acquisition penalties, future allocation, abstention margin | TwinResolve source and results |
| Research infrastructure | Python numerical libraries, hashing, archive formats | Scenario registries, immutable source mapping, saved-array audits, restoration checks | Verification and reproduction code |

Sources: original design register, implementation contracts, and related-work review. The table distinguishes the scientific design from the numerical library that fits an estimator. [18, 11, 32]

The evidence supports application-specific methodological and engineering contributions and several experimental findings. A universal superiority claim, a new general causal identification theorem, or state-of-the-art performance on a current official benchmark is not established by this record.

# 4 Data common architecture and evaluation design {#chapter-4}

## 4.1 Data lineage

The original projects and the latest extensions use different sources and serve different purposes. Public field data anchor parts of the charging prediction research. The original image study evaluates selected segmentation development examples. PrePlan combines a historical motion-data result, a separate synthetic forecasting study, and exploratory pedestrian evaluation. The latest branches in this research suite primarily use controlled synthetic scenarios and inherited fixed components. A later synthetic study therefore cannot be described as an independent field confirmation of an earlier public-data result. [6, 7, 8, 9, 20]

Table 6. Data sources and their role in the evidence

| Source family | Recorded use | Independent unit and restrictions |
|---|---|---|
| ACN charging data and ACN-Sim | Field current prediction, session behavior, and controlled charging studies | Session, week, site, day, or panel according to the original experiment |
| Electric Nation charging records | Physical residual forecasting and cross-region evaluation | Charger and session exposure must be distinguished from the current split |
| KIT charging characterization | Physical and battery-response reference data | Exact archived version and use are determined by project manifests |
| Original MAPSCALE images and fixed backbone predictions | Segmentation development and repair analysis | 16 frames from two contexts, with positive support concentrated in one context |
| Original motion and pedestrian records | Historical P77 result and separate ETH/UCY exploration | Selected tracks, scenes, and overlapping windows have distinct roles |
| Project synthetic generators | Controlled intervention, mask, trajectory, and information-policy comparisons | Generated scenario with all repeated commands, views, and futures kept together |

The official ACN portal identifies the data source and registration conditions. ACN-Sim supplies an open simulator whose software license is distinct from the data access terms. Electric Nation includes records whose measurement intervals and field meanings require attention to the specific export. The KIT record supplies its own data license. ETH and UCY source conditions and mirrored preprocessing must not be conflated with the license of a model repository that hosts a convenient copy. Waymo's dataset terms and official evaluation procedure are separate from a historical claim recorded in the project. [33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43]

Waymax, MOVi, and Argoverse 2 are potential extensions for future evaluation. They are not part of the latest completed evaluation merely because their official descriptions were reviewed. [44, 45, 46]

![Research lineage and newly fitted components](figures/F02.png){width=6.85in}

Figure 1. Four original lineages lead to inherited fixed components and 22 newly fitted v0.16 estimators. The physical work has separate Representation and Output branches. New confirmation cohorts do not turn these studies into one pooled dataset. [12, 20, 11]


## 4.2 Observation paths and privileged evaluation information

The common architecture diagram explains the research pattern. Each branch retains its own fixed model, candidate menu, features, and objective. Training may use simulator truth or held-out labels to define a target, while the final selector consumes only the permitted pre-decision features. Evaluation then compares the selected action and its alternatives within the same scenario. [11]

![Observation and evaluation information paths](figures/F01.png){width=6.85in}

Figure 2. Common research pattern across the five branches. Privileged labels and futures form targets and evaluate outcomes, while execution uses permitted observation features. The diagram is an explanatory abstraction, not a deployed jointly trained service. [11, 4]


The physical representation branch receives the richest observation bundle: recipient and donor observations, crossed conditions, and fixed-model outputs. The output branch uses local history features. MAPSCALE features describe observed predictions and candidates, not the true mask or the condition label. PrePlan uses observed history, forecasts, and margins; true future positions define evaluation outcomes. TwinResolve selects a policy before optional information is purchased. Its two additional views reveal more historical records, not future truth. [16, 17, 47, 48, 23]

## 4.3 Splits and independent sample counts

Table 7. Latest generated and reused scenario counts

| Branch | Fitting source | Development | Calibration | Confirmation |
|---|---|---:|---:|---:|
| PrePlan, each of three replicas | 4,096 generated scenarios | 1,024 | 1,024 | 1,536 |
| Physical Representation | 512 historical fitting scenarios | 192 | 384 | 512 |
| Physical Output | Natural fitting pool 2,400; separate enrichment pool 6,400 with 2,400 selected | 800 | 2,000 | 8,000 |
| MAPSCALE main | 180 historical roots with six nonperiodic views, giving 1,080 dependent rows | 32 | 48 | 80 |
| TwinResolve | 128 fitting roots | 64 | 64 | 96 |
| MAPSCALE follow-up | Fixed earlier models and candidates | No new development cohort | 48 | 80 |

Across these generation operations, 44,368 new scenarios were recorded, including 13,376 confirmation scenarios. These are workload totals across different branches, not the sample size of a shared statistical test. The optional 256 new fitting roots mentioned for the physical representation branch were not used. PrePlan's fitting subset contains only eligible adjacent-action rows, and its exact fitted subset count is not separately recorded in the common ledger. [4, 5, 11]

Stage-specific seed namespaces separate fitting, development, calibration, and confirmation. Reused historical fitting data are identified as reused rather than counted as new evidence. Excluding periodic views from the latest MAPSCALE fitting step does not establish that the complete inherited pipeline has never encountered periodic behavior. Similarly, a charger held out in the current physical forecasting round may have appeared in an earlier research round. In one original UK follow-up, only three of 60 held-out chargers, comprising 18 sessions, were unexposed across all earlier rounds. [20, 6, 11]

## 4.4 Data quality and leakage assessment

The synthetic generators give explicit truth under their assumptions and permit matched comparisons. They do not reproduce every sensor fault, label error, frequency imbalance, missingness pattern, or behavioral response found in operational data. Scenario-level splitting prevents repeated views from being mistaken for new independent scenarios, but it does not by itself validate the generator as a model of a real population. [19, 11]

For the original field datasets, this report has not newly computed a complete variable-level missingness, duplicate, timestamp, and label-quality audit. The original reports document study-specific preprocessing and exclusions; those records support the corresponding conclusions. The absence of a new common audit remains a limitation on broader claims about data quality. For original MAPSCALE, the small number of contexts and repeated development use materially limits scene generalization. For pedestrian forecasting, many overlapping windows do not replace independent scenes. [18, 8, 9]

The latest saved-data checks verify identities, dimensions, finite values, recorded statistics, and specified selection contracts. They are evidence of internal consistency. They cannot certify that unobserved latent variables are identifiable, that source labels are error-free, or that every earlier experimental choice was independent of the final benchmark. The project therefore retains separate data-quality, exposure, and scientific-validation records.

## 4.5 Metrics and aggregation

A metric's unit and aggregation order are part of its definition. Physical effect MAE compares predicted and true intervention differences in amperes. Absolute counterfactual MAE compares the intervened outcome itself. Output response MAE uses the specified two-world, two-command contrast, while factual MSE has squared-ampere units. Null distortion can be an overall mean, a maximum over cell means, or a mean of within-scenario maxima. Those three quantities answer different questions. [11]

Latest segmentation F1 is computed by pooling TP, FP, and FN across five pairs within a scenario and condition, then taking the prescribed condition and scenario averages. It is not an average of five pair-level F1 values. Original image-level pixel pooling follows the original report's contract. [47, 8]

Trajectory ADE averages errors at valid timestamps; FDE evaluates the specified forecast endpoint. In the relevant forecasting studies in this research suite, a missing endpoint is not silently replaced by the last valid observation. Minimum ADE or FDE over multiple proposed trajectories is a different metric from error of a single prediction. [9, 19]

PrePlan progress is the distance of a selected three-second action, averaged over all evaluated scenarios. A newly unsafe event occurs when the comparator was safe and the selected candidate has negative true margin. Changed-support safe headroom averages the attainable true-safe progress gain over the full cohort, restricted in the numerator to scenarios whose action changed. It is not a clearance distance or an average restricted to changed cases. [48, 11]

TwinResolve combines unserved energy, a weighted electricity-cost term, and a penalty for purchased historical views. Its composite objective is not labeled dollars or kWh as a whole. Actual purchased views, simulated future draws, and processor time are separate quantities. [23]

## 4.6 Statistical uncertainty and selection

For the latest synthetic studies, the resampling unit is an independent scenario. Commands, worlds, masks, actions, checkpoints, and futures associated with that scenario stay together. The same comparator and candidate are evaluated on matched scenarios. This preserves pairing and avoids treating correlated repeated measurements as extra independent samples. [11]

PrePlan progress uses a 4,000-resample scenario bootstrap with a two-sided 95% interval. MAPSCALE uses a 4,000-resample scenario bootstrap and one-sided 99% lower bounds. The physical representation study uses 2,000 resamples, including a one-sided 99% upper bound for effect differences and a simultaneous maximum bound over specified null cells and commands. Output combines response and MSE intervals with distinct protection and event-rate procedures. TwinResolve averages fixed checkpoints within each scenario and uses 4,000 scenario resamples with the one-sided quantile 1-0.05/6. The report retains these differences. [11]

A confidence procedure only supports the population, pairing, and comparison family to which it was applied. It does not control all decisions made across the entire research history. Repeated development, candidate search, different cohorts, and post hoc analyses must still be disclosed. In original small-sample acquisition studies, bootstrap intervals and exact sign-flip results may lead to different conclusions because they use different assumptions and the number of independent pools is small. [6, 49]

Development selects candidates and margins. Calibration may adjust a threshold, evaluate admissibility, or simply test the already selected policy, depending on the branch. Confirmation applies the frozen decision. The Output implementation freezes the development choice and records calibration failure rather than substituting another candidate. The MAPSCALE calibration record contains no OOD observations, so an OOD Boolean that defaults to true there is not an observed OOD success. These implementation details matter to the final verdict. [11]

## 4.7 Comparison fairness and resource accounting

The strongest interpretation compares methods with the same available information, source data, preprocessing, fixed predictors, selection opportunities, and stated computational budget. Identical parameter counts or update counts do not guarantee identical information or computation. TwinResolve's three allocation strategies each select 2,048 future samples, but a common bank of 4,096 was generated. That experiment compares allocation within an available bank; it does not demonstrate a halving of actual simulation time. [31]

The Output enrichment experiment also has a separate pool-generation cost. Reusing a fixed backbone is different from retraining it, and the 22 newly fitted estimators in v0.16 should not be called 22 foundation models. Failed runs, reduced experiments, revised protocols, and repaired result summaries remain in the version history. Repeating a saved-data audit does not increase the independent sample size. [12, 50]

The remaining chapters apply these definitions to each method. They report both the intended gain and the protection condition that determines whether the method can replace its baseline.

# 5 Physical-Causal Interpretability {#chapter-5}

## 5.1 Research question and evidence scope

Physical-Causal Interpretability studies the difference between predicting an electric vehicle's charging current and understanding how that current would change under an intervention. The distinction matters because the charging command describes available supply, whereas delivered current also depends on the vehicle's ability to accept charge. A vehicle drawing 6 A under a 6 A command may be supply constrained, battery constrained, or compatible with several different battery states. Accurate prediction under the observed command does not by itself determine the response to a higher command or to a change in a latent physical variable. ([6], pp. 1-3; [19], §5.1)

The original project addressed five connected questions: factual forecasting, the magnitude and sign of physical intervention effects, the functional role of internal representations, the value of additional observations or training labels, and the protection of cases that should remain unchanged. Its six research rounds combined public measurements from US and UK charging systems, controlled German vehicle records, and synthetic physical experiments. The research suite subsequently extended this work through Physical-Causal-Intervention, whose Representation and Output branches are examined in Chapter 6. The original field evaluations and the later synthetic intervention experiments have different populations, targets, and evidence levels. ([6], pp. 3-16; [18], §§3.1, 5)

The original numerical results below were checked against the audited technical report and its page-level claim register. They have not all been independently reconstructed from original field prediction arrays for this report. The later results in this research suite additionally connect to archived code, result files, and recorded array audits. This distinction preserves the positive field evidence without presenting it as fresh validation of the latest intervention policies. ([49], OPC-01-OPC-14; [13]; [51])

## 5.2 The charging law and the five-minute prediction target

Let \(s\) denote state of charge, \(T\) the state of charge at which tapering begins, \(P\) the maximum acceptance current before tapering, \(C\) battery capacity in kWh, and \(u\) the commanded supply current in amperes. In the inherited source model, instantaneous acceptance is

\[
I_{\mathrm{acc}}(s)=P\min\left(1,\frac{1-s}{1-T}\right),
\qquad I(s,u)=\min\{u,I_{\mathrm{acc}}(s)\}.
\]

The distinction between \(P\) and instantaneous acceptance is essential: a vehicle with a large \(P\) may accept little current near full charge. The model uses a fixed voltage of 208 V and integrates the state transition over five minutes. With \(K=208/12000\), energy conservation over one interval gives

\[
C(s^+-s)=K\bar I,
\]

where \(\bar I\) is the interval's mean current. The forecasting target is therefore an integrated mean, rather than the instantaneous current at the query time. Meter noise is added separately to observations. ([19], §5.1.2; [6], pp. 5, 22-23)

For the source law, define

\[
A=\frac{P(1-s)}{1-T},\qquad
k=\frac{PK}{C(1-T)},\qquad
\ell=\min(u,P).
\]

The clean five-minute mean is

\[
y(u)=
\begin{cases}
\ell, & \ell\le A/(1+k),\\[2pt]
\{A-\ell\exp(A/\ell-1-k)\}/k,
  & A/(1+k)<\ell<A,\\[2pt]
A(1-\exp(-k))/k, & \ell\ge A.
\end{cases}
\]

These cases distinguish an interval that remains supply limited, an interval that enters taper limitation, and an interval that starts taper limited. Integrating the changing state is necessary even when the command is constant. The resulting command-response curve starts at zero, is nondecreasing and concave, and has slope at most one. Those properties later support a constrained output projection. They are properties of this specified law; their applicability to another charging law or a noisy field target requires separate checking. ([19], §§5.1.2, 5.4.3)

The original numerical cross-check compared this law with ACN-Sim on 512 trajectories and 4,608 bins, reporting agreement within approximately \(2.6\times10^{-13}\) A. This establishes a precise implementation correspondence for the tested configurations. It does not establish that the model captures every vehicle's battery dynamics. Other taper laws and degraded sensors were accordingly treated as separate experimental conditions. ([6], pp. 5, 10-11, 25)

## 5.3 Observability: what the same charging history cannot identify

A constructive example makes the information limit explicit. Two vehicles have capacity 64 kWh, initial state of charge 0.90, and a 32 A command. One has \((T,P)=(0.80,16\,\mathrm{A})\); the other has \((0.70,24\,\mathrm{A})\). Both have \(P/(1-T)=80\) A and generate the same current and state trajectories over the observed 80-minute taper history. Setting \(P\) to 20 A nevertheless produces effects of +0.800943 A and −0.646336 A. A policy receiving only the identical history cannot distinguish the two intervention signs. Under equal prior weight on this pair, its sign accuracy is at most 50%, and its minimum possible worst-case absolute effect error is half the 1.447279 A separation, approximately 0.7236 A. ([6], p. 11; [19], §5.1.3)

![An observation-equivalent physical counterexample](figures/F11.png){width=6.85in}

Figure 3. The original constructed pair has identical permitted history but opposite intervention signs. Its effect separation is 1.447279 A, giving a pair-specific minimum worst-case absolute error of approximately 0.7236 A for an observation-only estimator. The diagram reproduces the reported example; it is not a new experiment or a frequency estimate. [6, 19] (p. 11)


This is a finite counterexample under a stated observation contract. It does not estimate how often such ambiguity occurs in field data. It also does not imply that all observed model error is unavoidable. In a later blind synthetic evaluation, the 32 A factual lower bound was 3.887733 A, while the evaluated boosting predictor had MAE 12.644305 A. An irreducible information limit and substantial avoidable approximation error can coexist. Additional sensing can change the former; better fitting or a better inductive structure can address the latter. ([19], §§5.1.3, 5.5.2)

This distinction also constrains interpretation of probes. A linear readout may recover an ordering correlated with \(P\) without identifying \(P\) uniquely. A successful representation patch may correct output bias without providing evidence that the patched direction is a necessary physical mechanism. The original project therefore added wrong-direction, random-direction, full-donor, output-correction, erasure, independent-rescue, and support checks. These tests ask different questions and cannot be replaced by a single prediction score. ([6], pp. 3-5, 14-16)

## 5.4 Models, data, and field forecasting

The central neural reference is deliberately small. It takes eight history tokens and one query token, each containing normalized command, measured current, and a query indicator. A linear input map expands three channels to width 24, followed by learned positional representations, one Transformer encoder layer with three attention heads and feed-forward width 48, and a \(24\rightarrow32\rightarrow1\) GELU prediction head. The model has 6,017 parameters. Comparisons include a 4,745-parameter GRU, persistence and taper rules, observable Ridge and multilayer predictors, histogram gradient boosting, and physical inversion. The project consequently tests small-model structure and information use, rather than large-model scaling. ([6], pp. 22-23)

Initial experiments already exposed the gap between a favorable intervention comparison and a sufficient explanation. Single-cause swaps in an effect-supervised model reduced MAE by 0.878 A against a random rank-four direction, with reported interval [0.861, 0.896] A. Under mixed donors, however, target-direction error was 2.558 A, compared with 2.303 A for full-donor transfer and 2.128 A for observable Ridge. Approximately 74-77% of edited representations exceeded a development support-distance threshold. In a separate matched retraining comparison, all-edge output supervision improved OOD error from 0.834 to 0.759 A, while interchange supervision reached 0.785 A and worsened mixed-donor error. These results motivated stronger observable controls and explicit support checks, rather than treating every successful patch as recovery of an isolated physical cause. ([6], pp. 4-5, 18, 25)

The field records have different temporal and statistical meanings. US ACN-Data supplies current and pilot histories from Caltech, JPL, and Office 01. UK Electric Nation supplies measured current and charger-interpreted allocation, with measurement age and changing reporting cadence. KIT supplies controlled records across 16 vehicle types and 12 manufacturers, including short-horizon command responses. Field forecasting generally averages eligible windows within sessions before weighting sessions equally. KIT response analyses use their own event eligibility and vehicle-type weighting. Windows, seconds, sessions, chargers, and vehicle types are consequently not interchangeable sample counts. ([6], pp. 3-11, 15, 26-27)

Table 8. Selected original field and information-acquisition results. Intervals are reproduced as reported; a confidence level is not supplied where the checked passage does not establish it.

| Study and claim | Population and comparator | Result | Scope and qualification |
|---|---|---|---|
| Frozen taper transfer, OPC-01 | UK: 249 chargers, 1,469 sessions, 16,898 windows; capped persistence | MAE 0.492→0.416 A; reported difference −0.0757 A; session interval [−0.0917, −0.0605] A | Week and device intervals also favor taper. Geographic and operational transfer is retrospective. |
| Recent-measurement residual, OPC-02 | 60 held-out chargers, 631 sessions, 3,461 windows; locally retrained gated residual | MAE 0.469401→0.407804 A, a 13.1% reduction | Only 3 chargers and 18 sessions were absent from every previous round. |
| Tail forecasting, OPC-03 | Same later UK cohort; taper reference | Severe errors 7.10%→5.42%; 95th-percentile absolute error 3.046→2.117 A | The comparator differs from the 13.1% result. |
| Large-drop prediction, OPC-04 | Same UK evaluation; training-prevalence predictor | Brier score 0.083→0.047; precision 75.4%, recall 54.9%, average precision 0.648 | Prediction of an observed current drop is not identification of an independently labeled physical fault. |
| Acceptance sensing, OPC-06 | 1,152 synthetic scenarios, 2,304 effects; equal-cost extra history | Sign reporting 23.52%→33.25%; conditional error 3.51%→1.31% | Noisy \(P\) sensor with standard deviation 1 A; added information changes the observation contract. |

Sources: ([6], pp. 6-11, 24; [49], OPC-01-OPC-04, OPC-06).

The frozen taper rule extrapolates a stable decline only when recent command variation is small and the last three currents are nonincreasing; otherwise it returns to capped persistence. Its UK improvement was concentrated in conditions for which this assumption is useful. Stable-declining windows improved from 0.759 to 0.499 A, whereas the 106 restart windows remained at 4.240 A for both methods. The source records predate the US evaluation period, so the experiment is not a prospective deployment trial. ([6], pp. 6-7)

The later residual model uses recent current, the preceding minute's current, local trend, and measurement age. Its result demonstrates the value of respecting the observation process. However, the much smaller cohort that was entirely new across all research rounds did not improve uniformly in both mean and tail error. The broader 60-charger result supports a current-round holdout claim, with explicit limits on project-wide novelty. ([6], pp. 8-9; [49], OPC-02-OPC-04)

Timing semantics were independently consequential. Injecting a 120-second input delay into a replay of 828 UK sessions and 4,975 targets increased MAE from 0.4489 to 0.6621 A. This is a controlled replay perturbation, not a measurement of physical command-application latency. In KIT's separate downward-command study, 2,492 of 2,520 eligible events met the response criterion within 30 seconds, with reported median and 95th-percentile response times of one and two seconds among confirmed events. The seconds-scale response target is different from the five-minute forecast. ([6], pp. 10-11, 24)

## 5.5 Inversion, selective signs, and additional sensing

Physical inversion searches for states compatible with a history and recomputes the intervention under those states. The original implementation combined 72 discrete states with 1,024 continuous Sobol candidates over initial state of charge, taper threshold, acceptance, capacity, and taper exponent, retaining 14 fits per history. It matched unchanged source/donor conditions, exchanged the requested coordinate, reintegrated the dynamics, and summarized effects through a weighted median. A separate 768-root calibration set expanded intervals using the maximum miss across the two effects. This construction makes the source-law assumptions visible, but a large compatible set can produce broad uncertainty. ([6], pp. 6-7, 18)

Longer history helped in some conditions and hurt in others. Extending 40 to 80 minutes reduced unseen-combination effect MAE from 0.268 to 0.010 A, but off-grid MAE increased from 1.330 to 1.419 A. Off-grid joint coverage of 95.3% came with mean interval width 9.669 A and sign resolution of only 10.6%. Robust treatment of battery-management observations subsequently reduced MAE from 0.827 to 0.759 A and width from 10.803 to 7.091 A across 1,152 roots in six conditions. Pooled joint coverage changed from 97.0% to 95.1%, while the law-shift condition reached only 91.1%. High pooled coverage therefore did not establish uniform conditional coverage. ([6], pp. 6-9, 19, 25; [49], OPC-05)

The acceptance-sensor comparison in Table 8 reported 440 effects under both policies, 102 under extra history alone, and 326 under \(P\) sensing alone. Among the shared reports, extra history made five errors and sensing made two. The paired, condition-stratified intervals were [+7.94, +11.46] percentage points for reporting coverage and [−3.87, −0.57] percentage points for conditional error. The cited passage does not specify the confidence level. A pre-taper-history alternative reported more signs, 808, with 16 errors, so the sensor's advantage is not uniform over every information-acquisition option. ([6], p. 11; [49], OPC-06)

Information availability and solver quality also separated sharply. Restricting the witness solver to the two true candidates yielded 1,999 correct joint reports in 2,000 sensor draws; the unrestricted inverse reported once and was wrong. On an opposite-sign benchmark, frozen target axes recovered neither pair of signs in 256 base-law and 260 alternate-law eligible cases, despite often ordering effect magnitudes correctly. Direct inversion reached 73.8% and 43.1% both-sign accuracy; adding a linear residual increased these to 80.9% and 56.2%. A further \(P\)-measurement experiment reduced \(P\)-effect MAE from 1.521 to 0.788 A but increased factual MAE from 0.420 to 0.495 A. These are separate benefits and costs of an expanded observation contract. ([6], pp. 10-11, 19-20, 24; [49], OPC-07-OPC-08)

## 5.6 Acquisition and computation: gains depend on the accounting boundary

Early individual-label utility estimates did not predict the value of a selected batch reliably. Frozen-encoder proxy scores showed positive ranking correlations, yet uniform random acquisition outperformed the resulting 819-root batches. The next method consequently trained on actual batch retraining gains and added a diversity term. With 819 selected roots and 200 updates across six pools, it reduced MAE from 0.792 to 0.739 A, whereas gain-only selection reached 0.823 A. All six pool directions improved. A warmed equal-time comparison remained favorable at 0.755 versus 0.792 A, with reported difference −0.037 A and interval [−0.063, −0.013] A. ([6], pp. 6-9, 19, 25; [49], OPC-09)

The acquisition scorer required development work. Charging its reported 74.1-139.9 CPU seconds entirely to one short acquisition run exhausted that run's budget and produced MAE 2.967 A. Under a new law, the frozen scorer reduced random-selection MAE from 0.8469 to 0.7626 A, approximately 9.96%, but only four of six pools improved and the exact two-sided sign-flip test gave \(p=0.156\). A reported bootstrap interval excluding zero did not remove the small-pool uncertainty. Both methods reached a specified target at 351 roots, so that experiment did not identify a unique annotation-saving rate. ([6], pp. 8-11, 19, 25; [49], OPC-09-OPC-10)

Adaptive physical search provided a more direct cost-quality tradeoff. Expanding only selected cases to the dense search reduced measured whole-test time from 6.42 to 4.77 seconds, approximately 25.7%, while effect MAE increased from 0.7652 to 0.7708 A. Against a count-matched uniform search, the reported accuracy interval included zero. These measurements support a bounded engineering tradeoff on the measured host. They do not establish an end-to-end deployment speedup or a computation-free acquisition benefit. ([6], pp. 10, 25; [49], OPC-13)

## 5.7 Structured physical state and the limits of native-mechanism claims

The shared-state study explicitly engineered a connection between forecasting and intervention. A Transformer adjusted likelihoods over 256 fixed Sobol candidates for \((S,T,P,C)\), retained the top 16, and used a physical decoder for both tasks. Shared-state models used the same distribution for factual prediction and intervention; coordinate-swap supervision encouraged the exchanged state to produce the requested effect. The factorial comparison separated shared versus parallel state representations from coordinate-swap versus output-edge supervision. Structural models had 5,584 parameters; the legacy neural reference had 6,017. ([6], pp. 12, 22-23)

Table 9. Canonical shared-state results, with distinct comparators retained.

| Comparison | Recorded result | Interpretation |
|---|---|---|
| Output-edge neural reference to shared state with coordinate swaps | 0.667041→0.446862 A on 10,368 OOD roots | Approximately 33.0% lower factual MAE at equal update count; reported gain interval [0.206, 0.233] A. |
| Shared state with edge supervision to coordinate swaps | Gain 0.051 A; interval [0.048, 0.055] A | Supervision benefit within the shared architecture. |
| Matched, untrained 256-candidate physics | 0.446429 A | Learning-specific factual advantage is unresolved; reported gain interval [−0.00731, +0.00646] A. |
| Larger 1,096-candidate inversion | 0.400061 A | A stronger comparator with larger candidate support. |
| Same-case joint improvement over shared edge supervision | Wins 6.40%, losses 2.64%; net +3.76 pp, interval [2.85, 4.65] pp | Requires newly correct opposite signs and factual improvement of at least 0.10 A on the same eligible case. |

Sources: ([6], pp. 12-13, 19-23; [49], OPC-11-OPC-12).

The canonical experiment excluded 184,741 historical four-world signatures after an initial execution contained 55 test overlaps. Its factual and joint-improvement requirements passed, while both-sign superiority, nuisance-null preservation, and mediation requirements failed. Identity substitution was exact in more than ten million tensor checks, yet different histories with equal latent state still produced spurious effects in some cases. Exact software identity therefore did not establish semantic invariance. Equal-CPU composite claims also failed: median training time was 8.62 seconds for the shared-swap model versus 2.70 seconds for the neural edge reference. Field-specific taper or residual methods remained substantially stronger. ([6], pp. 12-13, 20)

The final original study returned to a different question: whether factual training had produced a distinctive, functionally necessary acceptance direction. Three factual-only networks correctly ordered the 2,048 high-supply challenge pairs, but predicted separation was approximately 0.970 A against a true 4.959 A. Near-perfect supervised probe ordering was also obtainable from an untrained network or a simple history summary. Erasure and independent rescue failed the required 0.10 A effects. A 26-parameter targeted rank-two correction lowered factual MAE from 3.308471 to 2.811396 A, but generic internal correction reached 2.390 A, direct output correction 2.433 A, and full-history boosting 1.489 A. ([6], pp. 14-15, 20, 23; [49], OPC-14)

A descriptive decomposition attributed 97.46% of the targeted correction's aggregate gain to common-level error and 2.54% to the between-world gap. This is a decomposition of prediction error, not a neural mediation proportion. All four original primary composite claims failed. The positive forecasting and structured-state results remain valid within their comparisons, while the claim of a uniquely identified acceptance mechanism remains unsupported. The audited source also removed 40 factual placeholder cells attached to an effect-only method; those cells are not treated as factual evidence here. ([6], pp. 14-17)

# 6 Physical-Causal-Intervention Representation and Output {#chapter-6}

## 6.1 Two intervention locations and two information contracts

Physical-Causal-Intervention extends the original study by testing how an existing predictor should be changed. The Representation branch intervenes in an internal hidden state and asks whether physical effects improve while unchanged conditions are preserved. The Output branch changes the predicted current vector and learns when a bounded correction should be used. The two branches share physical ideas but do not receive identical operational inputs. Representation experiments deliberately provide recipient, donor, and crossed-condition observations. Output inference receives the observable history of one world and features derived from fixed predictors. ([11], §§1-2, 6)

![Internal and output intervention locations](figures/F03.png){width=6.85in}

Figure 4. The two physical branches differ in their input information and where a candidate intervention acts. Representation uses recipient, donor, and crossed-condition observations; Output uses local history features. Their performance should not be attributed to identical information access. [16, 17, 11]


A Representation root crosses acceptance change, command-history change, and independent observation noise in a \(2\times2\times2\) design. Query-time state of charge, taper threshold, and capacity are matched; initial state is solved so each proposed history reaches that query state. All required combinations must be feasible before a root is retained. Four cells change acceptance and four are physical nulls. Each has two worlds and four commands, 8, 16, 24, and 32 A. These dependent views remain together in evaluation and bootstrap resampling. The v0.16 confirmation set therefore contains 512 independent roots, not 32,768 independent predictions. ([19], §5.3.2; [16]; [11], §§2, 5)

Output roots contain two worlds and the same four query commands. Five equally weighted groups comprise two response challenges, A and B, a broader ordinary group, and interventions in initial state of charge or taper threshold. The challenges use physical truth and observation conditions to construct informative comparisons; they do not represent the prevalence of cases arriving at a charging station. Hidden state, group identity, the other world's history, and future truth are excluded from the local execution features. They can nevertheless determine training targets, enriched sampling, and evaluation strata. ([19], §5.3.1; [11], §6, L06)

## 6.2 Endpoints: response fidelity, counterfactual error, and protection

Let \(b\) be an unpatched recipient prediction, \(p\) the intervention prediction, and \(y_B,y_D\) the physical recipient and donor-world targets. The Representation endpoints are

\[
e_{\mathrm{effect}}=|(p-b)-(y_D-y_B)|,\qquad
e_{\mathrm{CF}}=|p-y_D|,\qquad
e_{\mathrm{null}}=|p-b|\quad\text{on null cells}.
\]

Effect error measures the change induced by the intervention. Counterfactual error additionally includes the base predictor's bias. Agreement with the donor's model prediction is another quantity and does not replace agreement with physical truth. Null preservation is summarized through an overall mean, a maximum across cell-command means, and a mean of within-root maxima. These aggregation orders answer different safety questions. ([19], §5.3.3; [11], §5)

The Output response target is a difference-in-differences:

\[
R_r(\widehat y)=
(\widehat y_{r,1,32}-\widehat y_{r,0,32})
-(\widehat y_{r,1,8}-\widehat y_{r,0,8}),
\qquad e_r^{\mathrm{resp}}=|R_r(\widehat y)-R_r(y)|.
\]

The primary response MAE averages groups A and B equally. Factual MAE and MSE use the specified broader population. In v0.16, response uncertainty uses 3,200 roots, whereas factual and tail evaluation uses all 8,000 confirmation roots. A tail event is

\[
E_r(\widehat y)=\mathbf1\left\{
\max_{w,u}|\widehat y_{r,w,u}-y_{r,w,u}|>7\,\mathrm{A}
\right\}.
\]

A new event created by correction is harm; removal of an existing event is avoidance. The paired risk difference is the difference between those probabilities. A percentile over individual prediction errors is not the same endpoint as this within-root maximum event. ([52]; [11], §5)

## 6.3 Intervention and projection methods

The basic internal intervention replaces a recipient component along an orthonormal subspace:

\[
h_{\mathrm{patch}}=h_B+\alpha UU^\top(h_D-h_B),
\qquad U^\top U=I.
\]

The strength \(\alpha\), subspace \(U\), and choice of donor each affect the result. Later conditional models used local observed and model-derived features to set

\[
\alpha(x)=0.5\operatorname{sigmoid}(x^\top\theta_\alpha),\qquad
\beta(x)=0.2\tanh(x^\top\theta_\beta),
\]
\[
U(x)=U_0\cos\beta(x)+V_\perp\sin\beta(x).
\]

Fixed orthogonal bases preserve rank and orthonormality. Strength alone uses 17 parameters; strength plus rotation uses 34. Comparisons against output interpolation with the same information and parameter count test whether the location of correction contributes beyond flexible output adjustment. Equal intervention strength is weaker matching than equal achieved distortion and is identified as such in the historical results. ([19], §5.4.4; [53])

The lineage includes genuine adapter training. In v0.06, a \(24\rightarrow8\rightarrow24\) residual adapter with 416 parameters was trained while the encoder and prediction head remained fixed. Factual versus interchange supervision and identity regularization formed a factorial comparison. The configured intervention slot and an alignment discovered afterward were both evaluated. This applies ideas associated with interchange intervention training and distributed alignment to a specific charging problem; the successful implementation does not itself establish the general causal-abstraction conclusions of those research frameworks. ([19], §§5.4.4, 5.5.2; [24]; [25]; [32])

For Output, the source law defines a convex set \(\mathcal C\) of four-command vectors satisfying

\[
1\ge\frac{y_8}{8}\ge\frac{y_{16}-y_8}{8}
\ge\frac{y_{24}-y_{16}}{8}
\ge\frac{y_{32}-y_{24}}{8}\ge0.
\]

The implementation projects onto this set in output Euclidean distance, using face enumeration and feasibility checks. If clean truth \(y\) belongs to \(\mathcal C\), projection \(p=\Pi_{\mathcal C}(v)\) obeys

\[
\|p-y\|_2^2\le\|v-y\|_2^2-\|v-p\|_2^2.
\]

The inequality follows from \((v-p)^\top(y-p)\le0\). It concerns squared error for the same vector. It does not guarantee improvement in absolute response error, every command, or rare-event risk. ([19], §5.4.3)

Early bounded corrections were centered on the projected baseline. From v0.12, the action instead projects into \(\mathcal C\cap B_\infty(b_{\mathrm{raw}},0.20\,\mathrm{A})\), preserving a 0.2 A movement limit relative to the actual original prediction. If the intersection is infeasible or lacks a numerical certificate, the action returns the original prediction. The resulting contract is bounded movement and nonincrease of the recorded shape violation, not universal membership in \(\mathcal C\). A coordinatewise movement bound \(\delta\) also bounds the change in the four-term response contrast by \(4\delta\); it does not bound that contrast's error against truth by the same amount. ([54]; [19], §5.4.3)

## 6.4 Development through v0.15: what successive controls resolved

The development sequence progressively separated diagnostic usefulness, average prediction gains, intervention-specific gains, and protection. It cannot be represented as a single monotonic accuracy curve because populations, comparators, and acceptance criteria changed. Table 10 summarizes the early stages; the later stages are discussed separately because they supply the frozen components of v0.16. ([50]; [19], §5.5)

Table 10. Early Physical-Causal-Intervention development and the inference supported by each stage.

| Version | Main change and result | Limiting finding |
|---|---|---|
| v0.01 | Added matched-root evaluation, mandatory controls, exposure checks, and erasure/rescue auditing; no new fitting | Exact restoration of the same erased tensor is a software identity check, not independent scientific rescue. |
| v0.02 | Diagnostic acquisition plus residual fitting improved over the original network | Internal selection was worse than uniform stratification by 0.929161 A response MAE; 95% CI [0.790042, 1.069858] A. |
| v0.03 | Internal features reduced out-of-fold error-prediction MSE by 5.80% | Final response advantage over coverage-matched uniform selection was −0.0246 A, CI [−0.0558, +0.0092]; advantage over shuffled features was unresolved. |
| v0.04 | Paired-response loss reduced matched-MLP response MAE 2.151803→1.905825 A | Ordinary factual protection failed; a boosting control had similar response accuracy. Learned rank-two alignment also failed identity preservation. |
| v0.05 | Response/null-space separation reduced response MAE 2.033343→1.943327 A on 1,920 fresh roots | Factual protection failed. Clipping broke the intended response invariant; a subsequent feasible common-shift construction restored the invariant but did not pass performance criteria. |
| v0.06 | Exact shape projection reduced MSE 2.417616→2.407285 A²; 416-parameter adapters were trained | Projection's response gain was below 0.02 A. Interchange training helped the configured slot but not independently discovered alignment. |
| v0.07 | Bounded correction passed the then-current mean criteria: response 1.946519→1.897991 A | The 99th-percentile error increased, and accuracy superiority over a simple radial correction was unresolved. |
| v0.08 | Frozen correction confirmed response gain −0.056153 A on 6,400 fresh roots, with 2,560 response roots | Tail risk rose by 0.2031 pp; conservative upper +0.9599 pp exceeded the +0.5 pp limit. |
| v0.09 | Profiled direction optimization improved effect error over a coarse strength control | The result could reflect unused distortion budget rather than a more invariant direction. |
| v0.10 | A refined 57-point strength control tested that alternative | Profiled optimization became worse by approximately 0.017-0.018 A; further complexity was stopped. Rare-event gating also failed. |

Sources: ([19], §§5.5.1-5.5.3; [55]; [50]).

Several findings explain why apparently promising approaches were not advanced. In v0.03, better error prediction did not become a unique retraining benefit, and diagnostic ablations added substantial forward-pass cost. In v0.06, the configured interchange slot improved from 2.454224 to 1.117236 A with joint interchange and identity training, but independently discovered effect MAE was 0.791063 A against 0.750612 A for factual training. Learning to use a designated path and discovering a generally superior alignment are different outcomes. In v0.10, nonzero feasible intervention strength was not supported across all three checkpoints. ([19], §§5.5.1-5.5.3)

The v0.11 Representation study selected one frozen factual checkpoint, 97, with rank-two direction and strength 0.1. It evaluated 512 effect roots and 256 identity roots. Effect MAE differences against no intervention, random direction, and orthogonal direction were −0.235204, −0.305175, and −0.188432 A, with adjusted upper bounds −0.215944, −0.282060, and −0.173837 A. Mean identity distortion was 0.038780 A with upper bound 0.046898 A, satisfying that study's criteria. However, 27 of 256 identity roots exceeded 0.1 A in root-mean distortion, and the random controls matched strength rather than achieved distortion. This is a positive, restricted intervention result. ([56]; [1], H11-NATIVE-CONTROLS)

The crossed v0.12 benchmark introduced history and noise nuisances and stronger interpolation controls matched on discovery distortion. On 768 confirmation roots, the internal method's effect MAE was 2.741013 A versus 2.764414 A for output interpolation. The difference, −0.023401 A, was favorable, but its adjusted upper bound −0.015322 A did not clear the required −0.02 A practical improvement. Identity protection passed. In the Output branch, the new cap centered on the original prediction obtained 11,972 certificates and 828 infeasible fallbacks among 12,800 histories, with no numerical fallback. Its mean improvements still did not satisfy the tail criterion. ([54]; [1], H12-NATIVE-OUTPUT)

Conditional rotation in v0.13 produced a larger diagnostic effect gain at 16 and 24 A: 1.483341 A versus 1.627005 A for the matched 34-parameter output comparator on 768 roots, an 8.83% reduction. The adjusted upper difference was −0.109109 A. Yet development at the fitted 8/32 A commands had favored the output comparator, and calibration and confirmation null bounds exceeded 0.1 A. Output's expanded raw/half/full menu likewise failed; optimizer continuation did not find a threshold meeting response and risk conditions on the additional development data. The positive diagnostic comparison did not erase those failures. ([53]; [1], H13-NATIVE-ROTATION)

In v0.14, stronger protection reduced mean root-maximum null distortion from 0.227770 to 0.032864 A and roots above 0.1 A from 317 to 67 of 768. Effect MAE worsened from 1.613258 to 1.867534 A. Command-level analysis localized the substantial internal benefit at 24 A; other commands favored output correction. The contemporaneous Output cost policy improved over the previous binary policy but remained statistically indistinguishable from the stronger v0.12 response reference and failed risk conditions. [57]

The v0.15 routers learned predicted effect and null costs over fixed actions. Their 256-root diagnostic confirmation, reduced before outcome inspection from a planned 768 because of runtime constraints, showed internal effect MAE 1.854796 A versus output routing 1.849494 A. A 24 A internal advantage remained, but the overall difference favored output routing. Output's benefit-and-margin selector improved over the original model while losing to the frozen v0.12 reference. The historical narrative's secondary output-router values were later reconciled to saved-data replay: absolute counterfactual MAE 2.033047726495206 A and mean root-maximum null distortion 0.07241218106616065 A. The primary effect and decision were unchanged. ([19], §5.5.6; [51])

## 6.5 v0.16 Representation: preserving the 24 A benefit while protecting 32 A

### 6.5.1 Architecture, training, and selection

The latest Representation experiment freezes the encoder, prediction head, adapters, directions, standard and protected interventions, and v0.15 routers. It adds one histogram gradient boosting regressor predicting how much a protected 32 A output would reduce within-root null distortion. Training reuses 512 archived v0.15 roots; fresh development, calibration, and confirmation contain 192, 384, and 512 roots. The protocol's optional 256-root fallback fit was not used. Thus 1,088 roots are newly generated for this experiment, and the old fitting roots are not counted again as new evidence. ([4]; [16]; [58])

The regressor's 78 inputs combine 69 aggregated recipient/donor features with three disagreement summaries, three predicted null costs, and three predicted effect costs. The 69-feature block summarizes 16 local features using mean, standard deviation, minimum, and maximum, adds four baseline-prediction summaries, and includes the command. Local features cover predictions, recent-current summaries, command summaries, hidden-state distance, and projected distance. This is an observable contract within the supplied intervention assay; it has not been demonstrated as a single-vehicle field input interface. ([11], §§2, 6, L05; [19], §5.3.2a)

For root \(r\), the training target is

\[
t_r=
\max_{\mathrm{null},w}|p_{\mathrm{ordinary},r,w,32}-b_{r,w,32}|
-\max_{\mathrm{null},w}|p_{\mathrm{protected},r,w,32}-b_{r,w,32}|.
\]

It predicts reduction in intervention distortion, not factual current error or a calibrated event probability. The model uses squared-error loss, 70 boosting iterations, learning rate 0.1, at most seven leaves, at least 22 samples per leaf, L2 regularization 2, and no early stopping. ([16]; [12])

The principal hybrid uses the internal router at 24 A and output routing at 8, 16, and 32 A. Alternatives shrink the 32 A intervention amplitude to 0.875 of its original value, or replace it with protected output when a simple disagreement score or the learned score exceeds a threshold. Development considers six nominal upper-score fractions, from 5% through 100%, prioritizes the null bound, and then ranks mean effect differences. Both guards selected the nominal 5% option. The learned threshold was 0.0588062, but a frozen score threshold does not enforce a fixed fraction on later data: it switched 29 of 512 confirmation roots. ([16]; [58])

### 6.5.2 Confirmation results and the protection failure

At both calibration and confirmation, adoption requires the one-sided 99% upper bound on effect-MAE difference versus output routing to be below −0.02 A, and the 99% upper bound on the maximum null cell-command mean to be at most 0.10 A. Both bounds use 2,000 whole-root bootstrap draws. The null statistic takes the maximum over 16 cell-command means after averaging worlds; it is not a guarantee that every root has distortion below 0.10 A. ([11], §§4-5; [4])

Table 11. Representation confirmation on the same 512 roots. Differences are candidate minus output routing; all current composite criteria fail.

| Policy | Effect MAE, A | Absolute CF MAE, A | Effect difference, A | 99% effect upper, A | 99% null upper, A |
|---|---:|---:|---:|---:|---:|
| Frozen output router | 1.770021 | 1.906516 | 0 | 0 | 0.134299 |
| Internal intervention at 24 A | 1.722192 | 1.853716 | −0.047829 | −0.020638 | 0.134299 |
| Hybrid with global 32 A shrinkage | 1.819140 | 1.948809 | +0.049119 | +0.076007 | 0.117512 |
| Hybrid with disagreement guard | 1.738635 | 1.870136 | −0.031386 | −0.001532 | 0.128934 |
| Hybrid with learned guard | 1.725963 | 1.857454 | −0.044058 | −0.016911 | 0.126239 |

Sources: ([58]; [2], WM16-NATIVE-OUTPUT-EFFECT through WM16-NATIVE-SIMPLE-NULL).

![Native intervention effects and null protection](figures/F04.png){width=6.85in}

Figure 5. Native confirmation on 512 synthetic roots. Left: effect-MAE differences relative to the inherited output router. Right: maximum null-cell by command mean distortion. Circles are point estimates; lines terminate only at the saved one-sided 99% upper endpoint. The effect gate requires upper < -0.02 A, and the null gate requires upper <= 0.10 A. The null endpoint concerns the maximum of 16 cell-command means, not every individual root. No plotted policy passes both confirmation requirements. [58]


The unguarded hybrid clears the effect criterion but fails protection. The learned guard lowers its mean effect error relative to output routing, yet neither confirmation bound clears the required threshold. Its calibration bounds had passed: effect upper −0.028008 A and null upper 0.059459 A. The change from calibration to confirmation is retained as a failure of the frozen policy, rather than repaired by selecting a new confirmation threshold. The baseline router itself exceeds the current null bound, showing that the protection problem also affects inherited output routing. ([2], WM16-NATIVE-CALIBRATION, WM16-NATIVE-LEARNED-EFFECT, WM16-NATIVE-LEARNED-NULL)

Saved-result decomposition locates the benefit. At 24 A, effect MAE falls from 2.818751 to 2.627433 A, a descriptive 0.191318 A or 6.79% reduction. Learned protection increases 32 A effect MAE from 3.643801 to 3.658885 A. The 8 and 16 A values are unchanged. These command summaries explain the aggregate result; no new command-specific confirmation test was added. ([59]; [2], WM16-NATIVE-COMMAND24)

The null distribution is concentrated. Compared with output routing, the learned policy lowers overall mean null distortion from 0.013993 to 0.012765 A, but increases mean within-root maximum distortion from 0.096099 to 0.103710 A and the number of roots exceeding 0.1 A from 88 to 93. A post hoc decomposition found that five roots accounted for approximately 48.6% of the aggregate 32 A null distortion under the learned policy; the guard switched none of them. This identifies a concrete selection failure in the saved cohort. Whether its cause is insufficient features, an unsuitable target, rare-event scarcity, or inherited action quality remains a hypothesis. ([58]; [59]; [19], §5.6.4)

## 6.6 v0.16 Output: predicting benefit, margin, harm, and avoidance

### 6.6.1 Sampling and model construction

Output tests whether separating harmful and beneficial threshold transitions improves selective correction. It fits four models on each of two distributions: a natural five-group mixture and an enriched mixture emphasizing transitions or proximity to the 7 A error boundary. Both fitting sets have 2,400 roots, but the enriched subset is selected from a separately generated pool of 6,400. The shared benefit and margin models support both the older two-score policy and the transition-aware policy; there are eight fitted estimators, not sixteen. The original predictor, three shape-vector predictors, bounded correction, and historical references remain frozen. ([17]; [52]; [12])

Table 12. Output sample accounting. Each role contains equal numbers from A, B, ordinary, state-of-charge, and taper groups.

| Role | Independent roots | Roots per group | Use |
|---|---:|---:|---|
| Natural fitting | 2,400 | 480 | Four prediction targets |
| Enrichment pool | 6,400 | 1,280 | Source pool for transition-focused fitting |
| Enriched fitting subset | 2,400 | 480 | Subset of the preceding pool, not additional roots |
| Development | 800 | 160 | Threshold and primary-policy selection |
| Calibration | 2,000 | 400 | Frozen-policy eligibility |
| Confirmation | 8,000 | 1,600 | Final comparison |
| Total newly generated | 19,600 | Not applicable | Counts the enrichment pool once |

Sources: ([4]; [52]).

Within each group, enrichment retains roots with harm or avoidance and samples the remainder more strongly near the smallest absolute original/corrected margin. Equal fitted-root counts therefore do not imply equal generation cost. The weighting is not an inverse-propensity correction, and performance is evaluated on separate natural-mixture roles. Natural fitting contained 12 harmful and two avoidance histories out of 4,800; enrichment increased these to 30 and nine. Even after enrichment, positive transition labels are scarce. ([17]; [52])

Each history supplies 16 observable or fixed-model features: recent-current level, change, range, mean and variability; command summaries; the original 32 A prediction and distances to output limits; candidate movement at 32 A and across commands; distance to the shape projection; and the mean and variance of the frozen shape ensemble. The other world's history and true outcome are excluded. Paired physical truth nevertheless defines the training targets, so an evaluation claim must preserve the distinction between local execution information and root-level supervision. ([11], §§2, 6, L06)

The benefit target is the gain from correcting one history while leaving the other world unchanged. For A/B it is response-error reduction in amperes; for the remaining groups it is root-MSE reduction in amperes squared. The pooled score consequently has mixed target scales and cannot be interpreted as a universal expected current benefit. The margin target and transition labels are

\[
m_{\mathrm{full},rw}=7-\max_u|p_{\mathrm{full},rwu}-y_{rwu}|,
\qquad
m_{\mathrm{raw},rw}=7-\max_u|p_{\mathrm{raw},rwu}-y_{rwu}|,
\]
\[
h_{rw}=\mathbf1\{m_{\mathrm{full}}<0,\ m_{\mathrm{raw}}\ge0\},
\qquad
a_{rw}=\mathbf1\{m_{\mathrm{raw}}<0,\ m_{\mathrm{full}}\ge0\}.
\]

The margin regressor estimates its 0.10 quantile; two classifiers estimate harm and avoidance scores. These history-level labels differ from the final root-level event, which includes both histories. ([17]; [11], §2; [19], §5.7.2)

Benefit and margin regressors use 100 boosting iterations, learning rate 0.05, at most 15 leaves, minimum leaf size 50, and L2 regularization 2. The classifiers use 80 iterations, learning rate 0.1, seven leaves, minimum leaf size 45, and L2 regularization 4. Early stopping is disabled. Regressor training emphasizes margins near zero with normalized weights proportional to \(1+4\exp(-|m_{\mathrm{full}}|)\). A quantile loss and classifier outputs do not themselves certify conditional tail probabilities. ([12]; [17])

### 6.6.2 Selection and statistical criteria

The two-score policy corrects only when predicted benefit is at least \(g\) and the predicted tenth-percentile margin is at least \(t\). Transition-aware selection additionally requires predicted harm at most \(r\), and harm minus avoidance at most \(r/2\). Development evaluates \(g\in\{0,0.005,0.02\}\), \(t\in\{-0.5,0,0.5\}\), and \(r\in\{0.002,0.01,0.05\}\). The selected primary is the natural-distribution transition policy with \(g=0.005,t=0,r=0.01\). These are fitted score thresholds, not certified risk bounds. ([17]; [52])

Development and calibration require a response point improvement greater than 0.02 A, nonincreasing factual MSE, maximum increase across 20 group-command MAE cells at most 0.1 A, nonincreasing point tail risk, and nonincreasing recorded shape violation. Confirmation replaces the relevant point conditions with interval criteria: response upper below −0.02 A, MSE upper at most zero, simultaneous cell upper at most 0.1 A, and conservative tail-risk upper at most +0.005 probability. Replacement also requires response noninferiority to the stronger frozen v0.12 reference. The implementation keeps the development policy fixed at calibration; it does not perform a rescue refit after observing failure. ([11], §§4-6; [17])

Response and MSE intervals use 20,000 paired-root bootstrap draws, preserving groups and within-root predictions. Their reported endpoints are the 2.5th and 97.5th percentiles. The stored field called `one_sided_upper` is the latter endpoint and is not relabeled a 95% one-sided bound. Cell protection uses a common-maximum bootstrap inflation across 20 means. Tail protection instead combines group-specific Clopper-Pearson harm upper and avoidance lower bounds, allocating \(0.05/(2\times5)\) to each one-sided marginal bound. These different procedures are retained with their actual meanings. ([11], §5)

### 6.6.3 Results: a positive original-model comparison without replacement

Table 13. Output policies on the same confirmation data. Response MAE uses 3,200 A/B roots; MSE and tail use 8,000 roots. Harm and avoidance are relative to the original boosting predictor.

| Policy | Response MAE, A | MSE difference, A² | Harm / avoidance | Tail events |
|---|---:|---:|---:|---:|
| Original boosting predictor | 2.049102 | 0 | 0 / 0 | 287 |
| Full bounded correction | 1.986922 | −0.010642 | 24 / 12 | 299 |
| Frozen v0.12 policy | 1.984425 | −0.004011 | 8 / 5 | 290 |
| Frozen v0.15 policy | 2.010437 | −0.014213 | 2 / 4 | 285 |
| Natural, benefit-and-margin policy | 2.005168 | −0.018147 | 1 / 1 | 287 |
| Natural, transition-aware primary | 2.005790 | −0.018186 | 1 / 4 | 284 |
| Enriched, benefit-and-margin policy | 2.005857 | −0.019907 | 2 / 7 | 282 |
| Enriched, transition-aware policy | 2.005543 | −0.020014 | 2 / 7 | 282 |

Sources: ([52]; [2], WM16-OUTPUT-FULL-RESPONSE through WM16-OUTPUT-ENRICHED_TRANSITION-TAIL).

![Output correction: response and tail transitions](figures/F05.png){width=6.85in}

Figure 6. The selected natural-transition output policy improves confirmation response MAE relative to raw output but is worse than frozen v0.12. Left: primary-minus-comparator response differences with the saved two-sided 95% intervals, based on separate A/B resampling over 3,200 response roots. The source metadata n_roots=8,000 denotes the whole input array, not the response subset. Right: paired counts of newly created and avoided events whose scenario maximum absolute error exceeds 7 A, on all 800/2,000/8,000 stage roots. Counts are not rates. Calibration has two new events and one avoidance; confirmation has one new event and four avoidances. The confirmation raw-relative pass does not resolve the earlier calibration or strong-comparator failures. [52]


The primary reduces response MAE by 0.043312 A, approximately 2.11%, with 95% interval [−0.049291, −0.037270] A. Factual MSE decreases by 0.018186 A², with interval [−0.021653, −0.014711] A². The maximum protected-cell upper is 0.035210 A. All original-model-relative confirmation conditions pass. These are defensible performance results for the fixed model and registered synthetic mixture. ([52]; [2], WM16-OUTPUT-NATURAL_TRANSITION-RESPONSE, WM16-OUTPUT-NATURAL_TRANSITION-MSE)

Tail event frequency falls from 287/8,000, or 3.5875%, to 284/8,000, or 3.5500%. The point difference is −0.0375 percentage points. One newly harmful root and four avoided roots account for that change. All discordant events occur in the state-of-charge and taper groups. The conservative upper difference is +0.354580 percentage points, below the allowed +0.5 percentage points but above zero. It supports the registered tolerance criterion, rather than statistical evidence that population tail risk strictly decreased. ([52]; [2], WM16-OUTPUT-NATURAL_TRANSITION-TAIL)

Two independent requirements prevent replacement. Calibration produced two harms and one avoidance among 2,000 roots, increasing events from 69 to 70 and violating the point nonincrease condition. On confirmation, the primary is worse than frozen v0.12 by 0.021366 A response MAE, with 95% interval [+0.015923, +0.026875] A. Its −0.004647 A point advantage over v0.15 has an interval crossing zero. The better tail count of an enriched alternative does not justify switching the primary after confirmation. ([2], WM16-OUTPUT-CALIBRATION-TAIL, WM16-OUTPUT-PRIMARY-VS-FROZEN12, WM16-OUTPUT-PRIMARY-VS-FROZEN15)

The ablation also limits causal attribution to the new transition classifiers. On natural fitting, adding transition scores preserves one harm and increases avoidance from one to four, while response MAE rises slightly. On enriched fitting, both policy types have the same two harms and seven avoidances. Because thresholds are selected separately, these are complete policy comparisons, not isolated effects of adding one classifier at an otherwise identical operating point. ([52]; [17])

## 6.7 Scientific interpretation and verification boundary

The physical program has established several conditional gains: improved field forecasting from appropriate recent observations, more useful selective sign reports under an added sensor, shared-state prediction gains against a neural edge baseline, and intervention or correction benefits under specified synthetic controls. It has also established that these outcomes do not collapse into one claim about physical understanding. Stronger untrained physics can match structured learning, generic output correction can beat targeted internal edits, and average gains can coexist with null or tail failures. ([6], pp. 6-16; [49]; [19], §§5.5-5.7)

For v0.16, the most precise conclusion is that a 24 A internal intervention retains conditional effect benefit, while available guards do not satisfy whole-policy null protection; separately, a transition-aware output policy improves the original predictor's mean criteria and passes its confirmation risk tolerance, but fails calibration and a stronger response comparator. The current record supports neither a replacement policy nor a general latent-mechanism identification claim. These latest failures do not invalidate the earlier comparisons because the objectives, controls, information, and protection criteria differ. ([58]; [52]; [11], §§4-6)

Recorded audits recompute effects, response errors, factual losses, tail transitions, and relevant bounds from saved predictions. They also check distinct identifiers across 20,688 newly generated Physical roots in the two branches. Such checks establish arithmetic and artifact consistency for the archived implementation. They do not constitute a new field trial, independent external implementation, or confidence statement over every adaptive research decision and retraining seed. The remaining scientific questions concern observable predictors of extreme distortion, direct optimization against the strong response reference, and sufficiently informative rare-event data under a newly frozen evaluation contract. ([13]; [51]; [11], §§5-6)

# 7 MAPSCALE and MAPSCALE-RepairSelect {#chapter-7}

## 7.1 Problem, lineage, and the evidence boundary

MAPSCALE studies when a segmentation result should be changed. A correction can recover missed lane-marking pixels while adding false positives, or improve aggregate F1 while removing pixels that the original model classified correctly. MAPSCALE-RepairSelect extends this problem to temporal observations and to choosing among fixed correction procedures. Its central object is the utility of an edit under a specified comparison, rather than the complexity of the correction model. The experiments therefore distinguish better candidate masks, better selection between candidates, and preservation of a previously successful result. [8] (pp.1-5); [19] (§6.1).

Three computational layers occur in this lineage. The original study refines the outputs of image-segmentation backbones on real lane-marking images. Early experiments in the research suite train small synthetic current-frame and temporal predictors. Later experiments freeze these predictors and learn a routing rule over their outputs. The v0.16 contribution belongs to the third layer: four small regressors select existing masks. It does not represent a newly trained image backbone or a demonstrated improvement on the original real-image evaluation. [19] (§§6.2.1-6.2.3); [47].

This distinction also explains the change in data. The recovered source trees examined during v0.02 contained code and reports but no materialized image, probability, or sequence arrays needed for the proposed temporal experiment. The recorded inspection covered two recovered trees, not every possible location of the original data. The research suite consequently introduced an explicit synthetic generator and retained the original study as a separate evidence stream. [19] (§6.2.1); [50].

## 7.2 Original real-image refinement: architecture, controls, and results

### 7.2.1 Data and evaluation population

The original November 16, 2026 interim report uses U-Net with ResNet-18, DeepLabv3 with ResNet-50, and SegFormer with MiT-B0. The frozen deep scores average three existing backbone seeds. A fourth historical pipeline combines YOLOPv2 with an RGB logistic-regression filter and is therefore distinct from unfiltered YOLOPv2. Backbone fitting contains 27 frames from four contexts; residual fitting and development each contain 16 frames from two contexts. All 59 current fitting/development frames had earlier R7 exposure. The development population contains 39,319,840 valid pixels, 431,319 positive pixels, and 65 connected semantic regions, but positive labels occur in only one of its two contexts. Connected regions are not independently tracked objects, and millions of pixels do not supply millions of independent scenes. The snapshot records zero completed independent confirmation evaluations. [8] (pp.2-4); [49] (OMP-01 to OMP-04).

The label adapter treats lane-marker label 21 as positive and unknown label 0 as invalid, rather than negative. It also tracks the identities of original true-positive pixels. Newly recovered positives cannot conceal the loss of previously correct positives in an identity-preservation check. These details are material because a method can increase recall or F1 while violating the intended preservation contract. [19] (§6.2.1).

### 7.2.2 Candidate support and learned acceptance

For original mask \(M\), the near-mask candidate ring at radius \(r\) is

\[
S_r=\operatorname{dilation}(M,r)\setminus M,
\qquad r\in\{0,1,2,4\}.
\]

Radii are measured in original-resolution Euclidean pixels. A separate new-support set excludes the original mask and its four-pixel ring, preventing near recovery from being counted again as new-region recovery. Candidate ownership, source priority, and coordinate ties are deterministic. The usual operation adds accepted candidates; original-pixel removal is a separate experimental arm. Fixed inflation, component-size and uncertainty rules, a linear controller, and a 15-input/16-hidden-unit/four-action MLP compare different ways to choose the candidate support. The 15 controller inputs describe component geometry and observed score statistics, including area, perimeter, aspect ratio, fill, score quantiles, and ring scores. Ground-truth object size is not an inference input. [8] (pp.4-5).

The residual predictor modifies a frozen score \(q\) through

\[
\widetilde q=\sigma\!\left(\operatorname{logit}(q)+\delta_\theta\right).
\]

The study compares this residual form with direct prediction without the frozen-logit offset. A representative model adds ten candidate-conditioning channels and 15 geometry/score features to a 94-feature pixel representation, producing a 119→16→1 network with 1,937 parameters. A 94→20→1 capacity control has 1,921 parameters. Other arms change pixel versus component decisions, whole-component sampling, region-coverage loss, coordinate information, and shared versus separate near/new heads. These comparisons separate several design choices, although a change that simultaneously alters sampling and loss cannot identify either factor alone. [8] (pp.6-8).

The residual recipe uses float64, a Tanh hidden layer, zero final-layer initialization, Adam with learning rate 0.003 and weight decay 0.0001, normally 800 updates, and microbatches of 512 sites. Two context folds produce controller-training scores from correctors fitted on the opposite fold, followed by a full-fit corrector. Newly introduced feature scales are fitted within the training fold; the inherited 94-feature transform is source-transductive, so the entire representation is not fold-exclusive. Sequential, simultaneous, alternating, leader-follower, and scale-minimax variants were implemented. Their finite optimization runs do not establish a Stackelberg equilibrium. An additional-compute control also failed to match measured active time across backbones, limiting conclusions about equal-compute optimization. [8] (pp.7-8).

### 7.2.3 What the original performance supports

The headline configurations are retrospective development maxima on the same population. Their new refinement modules use one seed, whereas the frozen backbone scores average three seeds. Each row below retains one selected configuration; it does not combine the best precision, recall, and F1 from different configurations. [8] (pp.10-11); [49] (OMP-01 to OMP-03).

Table 14. What the original performance supports

| Frozen backbone | Original F1 | Refined F1 | Change | Precision, original→refined | Strong raw-threshold control F1 |
|---|---:|---:|---:|---:|---:|
| U-Net ResNet-18 | 82.9016% | 84.1272% | +1.2256 pp | 90.8467%→85.4564% | 84.7901% |
| DeepLabv3 ResNet-50 | 81.5363% | 83.0793% | +1.5430 pp | 86.1905%→84.2940% | 84.2312% |
| SegFormer MiT-B0 | 83.2248% | 86.1694% | +2.9446 pp | 93.2555%→88.7290% | 88.4723% |

The reported relative F1 gains are 1.48%, 1.89%, and 3.54%; these differ from percentage-point gains. False-negative counts fall by 28,485, 19,582, and 37,141, respectively, but precision falls in all three cases. The stronger threshold controls exceed every learned headline. For U-Net, a union with another backbone reaches 85.6088% F1. Moreover, recovery of previously zero-overlap regions to 80% coverage is only 1/22 for U-Net and 0/22 and 0/18 for the other two models. Pixel recovery therefore does not establish broad recovery of missed lane objects. No compatible boundary-F1 value was recorded for each exact winning configuration. [8] (pp.10-17); [49] (OMP-01 to OMP-03).

The historical preservation profiles answer a different question. One preserves original true-positive identities and region coverage while limiting false positives relative to fixed two-pixel inflation. Another preserves the true positives of that fixed-inflation baseline. The retrospective maxima were not automatically filtered through these profiles. Under a matched three-seed constrained comparison, false-positive cleanup removes 264, 685, and 52 pixels, with F1 gains of only 0.0244, 0.0615, and 0.0050 pp. This is a valid but much smaller preservation result. Several apparent first-seed loss advantages disappear after ensemble selection. [8] (p.23); [49] (OMP-04).

The implementation ledger contains 123 completed correction/controller fits and 180 registered arm/model cells; unrun advanced cells and scientifically infeasible configurations are retained as statuses. A prospective 1,000-image, 20-context evaluation was prepared with no context-ID overlap against the recorded exposure register, but image acquisition was incomplete at the dated snapshot and no completed performance result is established. The 319 passing CPU regression tests validate implementation contracts, not scene generalization. [8] (pp.24-28).

## 7.3 Synthetic temporal correction and the evolution of strong comparators

The first temporal generator combines painted lane patterns, camera motion, texture, opaque foreground objects, and structured segmentation error. The v0.02 configuration uses 48×72 images, 12-frame sequences, and 11 evaluated causal pairs, with 48 fitting, 16 selection, and 48 test roots. Later experiments use ten frames organized as five nonoverlapping pairs. A root is the independent sequence; pixels, frame pairs, corruption views, and training draws remain dependent measurements within it. [19] (§§6.3-6.4).

The current raw mask is obtained by thresholding its supplied probability at 0.5. Temporal candidates use observed photometric registration and frozen predictors. Truth is available for training targets and evaluation, but true displacement, condition names, and target masks are excluded from selector inputs. In v0.16, counts are pooled across the five masks within a root and condition before computing

\[
F_1=\frac{2TP}{2TP+FP+FN}.
\]

The eight designated in-distribution condition scores are then averaged within each root. This is neither mean pair-F1 nor F1 pooled across all roots. The original real-image pixel aggregate and the later equal-root mean are consequently different estimands. [47]; [11].

Edit direction matters. If an edit recovers \(R\) false negatives, loses \(L\) true positives, adds \(A\) false positives, and deletes \(D\) false positives, then \(\Delta TP=R-L\) and the predicted-positive count changes by \(R+A-L-D\). With positive before/after denominators and \(Z=2TP+FP+FN\), F1 increases exactly when

\[
Z(R-L)-TP(R+A-L-D)>0.
\]

The v0.03 work verified this count identity on constructed masks. It explains why correspondence sensitivity or a lower pixelwise squared error need not imply a useful thresholded edit; it is not an independent safety theorem. [19] (§§6.3 and 6.6).

Table 15. Synthetic temporal correction and the evolution of strong comparators

| Versions | Design change and observation | Scientific consequence |
|---|---|---|
| v0.01-v0.02 | Temporal file contracts, then a Ridge predictor of Brier improvement. The selected gate improves raw F1 but is below temporal averaging and generic fusion; its false-negative rate increases. | A favorable average score against raw does not establish recovery or superiority to strong simple fusion. |
| v0.03-v0.04 | Aligned/broken controls and directional edit support, followed by factorized utility. Correspondence margins add no useful gain; sparse invalid-condition support forces fallback, and the added-FP bound fails. | Neither useful-edit identification nor a certified nontrivial policy follows from correspondence dependence alone. |
| v0.05 | Nonlinear temporal residual learning passes the specified two-risk guard on the synthetic source. | A bounded positive result is retained; augmentation is not beneficial. |
| v0.06-v0.07 | Matched direct prediction, repeated rows, frozen histogram bins, leaf controls, and three training draws. Direct prediction exceeds residual prediction; temporal information matters more than parameterization. | Stronger controls reverse an earlier impression of residual superiority. |
| v0.08-v0.09 | Nine-action ranking, then invariant features crossed with centered targets. The first selector loses 0.72536 pp to fallback; the revised selector gains 0.156575 pp on an equal four-condition mixture. | A positive mixture mean can coexist with losses in three conditions. |
| v0.10-v0.11 | Photometric reference repair, lazy execution, then an observable raw/repair router. | A strong simple repair improves the comparator; selective raw fallback resolves defined periodic failures. |
| v0.12-v0.13 | Brightness invariance, canonical inputs, exact whole-root action targets, and combined candidate menus. | Invariant routing is achievable, but removing brightness information is not sufficient when repair quality itself changes with brightness. |
| v0.14-v0.15 | Duplicate-action removal, relative gain targets, raw fallback, and regret weighting. | A raw option cannot protect against an incorrectly positive predicted gain. Strong-comparator and preservation conditions remain unmet. |

Sources: [19] (§§6.5-6.10); [50]. These rows describe different cohorts and objectives, not a longitudinal performance curve.

Several positive comparisons remain useful. In v0.07, the locked-threshold direct ensemble exceeds the residual ensemble by 0.043420 pp on 200 roots, with an adjusted interval [0.030406, 0.056437] pp. Temporal versus current-only improvement is much larger, about 1.50 pp in that comparison. In v0.10, photometric repair improves F1 from 0.959851097 to 0.964499042 on 80 fresh roots: +0.464794 pp, interval [0.401119, 0.522580] pp, without new fitting. The earlier learned selector is worse than this stronger repair on the same roots. [1] (H07-MAP-DIRECT, H10-MAP-REPAIR); [60]; [61].

The v0.11 router provides the clearest historical promotion result. Its 19 observed features include photometric alignment costs, gray-level and horizontal-lag statistics, spectral concentration, probability entropy and spread, foreground fraction, and differences between current and warped observations. A small histogram-gradient-boosting regressor predicts raw-minus-repair F1. On 100 confirmation roots, four periodic conditions improve by 22.5892-24.3028 pp, with family-adjusted lower bounds of 21.0224-22.4618 pp. The 400 root-condition views in the four main conditions retain identical masks. Those views are still 100 independent roots. The periodic endpoint F1 remains approximately 0.427-0.430, and the wavelength holdout changes parameters within the same synthetic family. Calibration and confirmation pass the then-defined research gate; field segmentation or arbitrary corruption generalization does not follow. [62]; [1] (H11-MAP-ROUTER).

Two stopped directions also inform the design. Region-edit oracles repeatedly fall below a 0.05 pp practical threshold under restricted reachable-support budgets, so several proposed region learners were never trained. Separately, noisy appearance damages segmentation even when estimated alignment is correct, and periodic appearance also harms the current-only expert. These results rule out alignment error as a complete explanation of the observed failures. [19] (§§6.4.2 and 6.7).

## 7.4 v0.16 candidate construction and learning

### 7.4.1 Fixed components and observed features

The latest experiment retains the unmodified mask, original photometric repair, frozen 19-feature raw/repair router, candidate-union router, and the v0.15 conservative router. Original and brightness-canonical repair share frozen predictors. The canonical transform shifts the observed-window gray mean to the inherited reference 0.3070144491761112; this differs from the reference in the initial v0.13 experiment. Probability and truth are unchanged. Because canonicalization uses the supplied observed window, the result is an offline observed-window contract rather than evidence of strict frame-by-frame online tracking. [19] (§§6.10.2 and 6.11.1); [47].

The inherited repair first selects a photometric reference from seven observed horizontal-shift candidates. Its fixed quality rule returns to a current-frame predictor when matching residual or forward/reverse consistency is inadequate; otherwise it uses the aligned temporal predictor. Thus this synthetic repair is distinct from the original real-image mask-dilation procedure. The later view design crosses clean/noisy contrast with low/high brightness: a centered contrast field normalized to maximum absolute value 0.25 receives offsets 0.30 or 0.55 without clipping. Periodic in-distribution views use wavelengths 2/4, while held-out views use 3/5. Gray appearance changes, but probability and labels remain fixed, which explains the identical raw score across views within a root. [19] (§§6.4.3 and 6.9).

The new selector uses 78 features, assembled as follows. [11]; [47] (function `observation`).

Table 16. Fixed components and observed features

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

There are 32 original-repair/raw configurations across five pairs and 32 canonical-repair/raw configurations. Their all-raw configuration is duplicated, leaving 63 unique masks. This menu does not allow all \(3^5=243\) arbitrary pairwise mixtures of three experts. From the 63 possibilities, fitting data select three additions: original repair for every pair; canonical repair for the first three pairs and raw for the last two; and raw for the first three pairs with canonical repair for the last two. Selection greedily maximizes remaining positive oracle gain over the better of raw and the frozen 19-feature router. The oracle is confined to fitting and chooses the candidate menu, not the inference action. [47] (training; saved action identifiers 0, 56, 39); [63] (short).

### 7.4.2 Target, model, and decision rule

The four regressors predict whole-root F1 differences relative to the frozen 19-feature router: one for raw and one for each additional candidate. Targets are multiplied by 100 during fitting and predictions divided by 100 for decisions. Each model uses squared-error loss, 75 iterations, at most nine leaves, minimum leaf size 24, L2 regularization 2, learning rate 0.1, and random seed 291602. All four saved models have 78 inputs and completed 75 iterations. [12]; [47].

Let \(\widehat d_0\) be predicted raw gain and \(\widehat d_k\) predicted gain for additional candidate \(k\), all relative to the frozen router. First select raw if \(\widehat d_0>m\), otherwise retain the router. Let \(u=\mathbf1[\widehat d_0>m]\). The best extra candidate is accepted only when

\[
\max_k\widehat d_k-u\widehat d_0>n.
\]

Development fixes \(m=0\) and \(n=0.002\) F1. Thus the extra candidate must beat the currently selected basic policy, rather than merely have positive predicted gain against the original reference. The two-policy control omits the extra step. A simple disagreement-threshold control selects the frozen router everywhere under its chosen threshold. [47] (evaluation); [63] (fixed_choices).

Fitting reuses 160 v0.14 and 20 v0.15 training roots. Six nonperiodic views per root produce 1,080 equally weighted rows. Four fresh periodic in-distribution views join four normal views in the development objective, while two legacy views enforce preservation. Periodic views are excluded from new regression fitting and menu selection, but not development selection or inherited model history. Consequently, this is not a zero-shot periodic-family experiment. [4]; [47].

Table 17. Target, model, and decision rule

| Role | Independent roots | Conditions per root | Use |
|---|---:|---:|---|
| Reused fitting | 180 | 6 | Select additions and fit four models |
| Development | 32 | 10 | Choose fixed thresholds, prioritizing legacy protection then ID8 mean |
| Calibration | 48 | 10 | Evaluate frozen policies; no OOD views |
| Confirmation | 80 | 14 | Evaluate frozen policies including four OOD views |

## 7.5 Primary confirmation: a bounded gain and a decisive failure

For each comparator, the paired statistic is the rootwise average of eight in-distribution F1 differences. A 4,000-draw root bootstrap with seed 2916 supplies its 1% quantile as a one-sided 99% lower bound. Calibration and confirmation require nonnegative bounds against raw, the frozen 19-feature router, and the candidate-union router. Each legacy condition must also remain within 0.001 F1 of original repair. Confirmation applies the same tolerance against raw separately in each OOD condition. The latter conditions use point means, not simultaneous confidence bounds. There is no measured OOD calibration pass: no such views exist in primary calibration. [4]; [11]; [47].

The three-candidate selector achieves confirmation ID8 F1 43.548008%. Its bounded improvement over strong frozen comparators is supported by the registered contrasts. [63] (confirmation.extra); [2].

Table 18. Primary confirmation: a bounded gain and a decisive failure

| Confirmation comparator, same 80 roots | Comparator ID8 F1 | Candidate-minus-comparator | One-sided 99% lower |
|---|---:|---:|---:|
| Raw probability mask | 42.550021% | +0.997987 pp | +0.726253 pp |
| Frozen 19-feature router | 43.328878% | +0.219131 pp | +0.131207 pp |
| Candidate-union router | 43.158329% | +0.389679 pp | +0.220672 pp |

Legacy clean/noisy conditions match original repair at approximately 99.7604% and 92.9860% F1. However, clean periodic OOD high/low conditions achieve only 17.8843% and 11.8578%, against raw at 42.5500%, losses of 24.6657 and 30.6922 pp. All three new control/selector arms fail overall promotion. An improvement of 0.2191 pp over the strong in-distribution router therefore remains a valid local claim, while replacement of the retained system remains unsupported. [63] (confirmation and decisions).

The saved-value decomposition locates approximately 99% of the summed ID8 gain over the frozen router in the two bright normal conditions. Their gains are +1.0490 and +0.6870 pp; other condition differences are small or zero. Across OOD conditions the two policies have identical saved rootwise F1 values. This is a posthoc explanation of where the mean improvement occurs, not a new subgroup test or proof of pixel-identical masks. [19] (§6.11.9).

## 7.6 Separate follow-up: raw fallback protection and its cost

After observing the primary failure, a separate protocol froze a deterministic composition: when the earlier conservative router selects the all-raw configuration, return raw; otherwise retain the frozen three-candidate selector. It uses no condition label, introduces no new fit or threshold search, and evaluates new calibration and confirmation cohorts of 48 and 80 roots. All 14 conditions are present in both roles. Its requirements add nonnegative ID8 lower bounds against the earlier conservative router to the primary comparison and protection conditions. [5]; [64].

![MAPSCALE: separate confirmation cohorts](figures/F06.png){width=6.85in}

Figure 7. Main sparse selection and the later raw-fallback follow-up are evaluated on different confirmation cohorts of 80 roots each. Every contrast uses its own cohort's comparator. Left: mean ID8 F1 differences from the frozen 19-feature selector, in percentage points; whiskers extend only to the saved one-sided 99% lower endpoint. Right: point differences for legacy conditions versus repair and clean OOD conditions versus raw. The protection threshold is -0.1 percentage point. Main selection passes legacy protection but loses 24.666/30.692 points on the two clean OOD conditions. The follow-up restores raw OOD behavior but loses legacy performance and its ID8 lower bound against the 19-feature selector is negative. No absolute means are subtracted across cohorts. [63, 64]


On the new confirmation cohort, all 80 roots in each OOD condition follow the raw return, eliminating the recorded raw-relative OOD loss. ID8 F1 is 44.317469%, but the lower bound against the 19-feature router is −0.082295 pp and that against the earlier conservative router is −0.024098 pp. Legacy clean/noisy F1 falls by 2.922107 and 0.679285 pp relative to original repair, exceeding the 0.1 pp tolerance. Calibration also fails its overall comparison requirements. [64] (stages.calibration and stages.confirmation).

The follow-up does not show a gain from 43.548008% to 44.317469%: those values come from different roots, whose raw baselines are themselves different. On the follow-up roots, adding the protection decreases ID8 by 0.152543 pp relative to the unguarded selector. The saved-value legacy decomposition is similarly specific. Original-repair clean F1 is 99.735753%; the unguarded selector already loses 1.193527 pp, and the raw-return rule adds another 1.728579 pp loss. Three roots trigger the clean fallback loss; one triggers the noisy loss. The rule is responsible for an additional loss, but it is not the sole source of all legacy degradation. [64]; [19] (§6.12).

## 7.7 Efficiency and the resulting technical conclusion

Measured efficiency improvements belong to the implementations and scopes actually timed. The v0.10 lazy evaluation of the original fallback reduces case-median time from 41.0543 to 13.1083 ms, with direct-model calls decreasing from five to 1.25 on average, while stored outputs remain identical. The benchmark covers ten roots, four conditions, and three timing repetitions with rotated order. Aggregating by root before taking a median gives a different ratio, and generating base probabilities, external data, and I/O are outside the measured scope. [61].

The v0.11 inexpensive router reduces periodic-stress median time from 46.187 to 3.534 ms, chiefly by choosing raw before expensive correction. Main-condition time is nearly unchanged, 53.718 versus 53.237 ms. This is a policy-and-computation comparison; it is not an equal-output optimization in every condition. The v0.16 sparse menu has no demonstrated end-to-end speedup, because its feature construction still requires the inherited repairs. [62]; [11].

The cumulative result is a technically useful but conditional selection system. Temporal information and simple photometric repair produce reproducible gains within defined synthetic comparisons. Observable raw selection can protect against particular failures, and v0.16 improves an explicitly strong in-distribution comparator. The remaining obstacle is accurate gain prediction when the correction process changes under distribution shift. A candidate's availability, an invariant feature representation, or a conservative fallback margin cannot by itself establish that the selector recognizes when the candidate is harmful. The primary and follow-up failures expose that distinction directly. [63]; [64]; [19] (§§6.10-6.14).

# 8 PrePlan-RiskFM and PrePlan-Boundary {#chapter-8}

## 8.1 Forecast quality, uncertainty, and action quality

PrePlan-RiskFM asks whether a more accurate trajectory forecast produces more reliable uncertainty estimates and better decisions. These are separate objectives. Lower average displacement error can coexist with worse vulnerable-road-user performance, undercoverage in a new scene, or an unsafe action near a decision boundary. Conversely, a conservative uncertainty estimate can reduce observed unsafe events by stopping more often. PrePlan-Boundary studies this last connection through a fixed menu of motion actions, with progress and safety evaluated together. [9] (§§0-1); [19] (§7.1).

Three lineages must remain distinct: the historical P76/P77 reports; a separately implemented lightweight research foundation and its ETH/UCY exploration; and the research suite's v0.01-v0.16 experiments, which inherits the foundation's observation contracts and synthetic generators. Similar version numbers in the foundation and this research suite identify different projects. The CPU Ridge and gradient-boosting experiments do not reproduce the historical P77 neural/GPU predictor. [9] (§2); [50].

## 8.2 Original forecasting and planning evidence

### 8.2.1 Historical P77 and the lightweight synthetic foundation

The original report records P77 results on an unofficial WOMD-validation-derived subset of 1,000 scenarios containing 4,493 tracks: 3,905 vehicles, 469 pedestrians, and 119 cyclists. On 704 selected test tracks, the historical hybrid predictor reports minADE 7.320 m and minFDE 20.544 m, reductions of 22.17% and 19.77% relative to its constant-velocity reference. The original decision is REVIEW because miss@2m and pedestrian/cyclist slices worsen. Original source/checkpoint reproduction and exposure auditing were incomplete. These numbers are historically reported outcomes, not newly reproduced official WOMD performance, and their minimum-over-candidates metrics cannot be substituted for single-prediction ADE/FDE. Historical P76's zero collision/false-greenlight proxy on 12 evaluation scenarios has the same reproduction limitation. [9] (§2); [49] (OPR-04).

The independent synthetic foundation is more directly inspectable. Its initial experiment generates 240 scenes and evaluates 36 held-out scenes containing 108 tracks, with 105 valid exact endpoints. A Ridge residual over a constant-velocity baseline reduces ADE from 5.7126 to 4.1502 m and FDE from 15.7121 to 11.3329 m. Paired-scene 95% intervals for the reported differences are [−2.2268, −1.0037] m and [−6.1713, −2.8473] m. Constant acceleration is a stronger baseline than constant velocity, and no corresponding paired hybrid-versus-acceleration interval is supplied. The hybrid's miss@2m remains 95.24%, showing how substantial mean improvement can still leave the forecast unsuitable for a demanding endpoint criterion. [9] (§6); [49] (OPR-01).

### 8.2.2 ETH/UCY: observable correction and scene shift

The real-data exploration uses ETH, HOTEL, ZARA1, ZARA2, and UNIV, with eight observations at 0.4-second intervals and 12 predicted positions. The residual is learned in a longitudinal/lateral coordinate frame derived from observed motion. Its eight main inputs summarize speed, squared speed, long-term velocity components, longitudinal/lateral acceleration, and speed-acceleration interactions; the output contains 24 residual coordinates. Standardization is training-only and the Ridge intercept is unpenalized. Three scenes fit the model, one supports selection/calibration, and the remaining scene supplies evaluation, with pedestrian groups separated within the selection/calibration scene in the later foundation. [9] (§§3-4); [19] (§7.1).

Restoring 679 near-stop windows changes the later population to 4,419 overlapping windows. This is not 4,419 independent final-holdout trajectories: windows share people and time, and all five scenes were repeatedly inspected. The earlier 3,740-window analysis demonstrates the aggregation issue directly. The hybrid worsens scene-macro ADE by 5.71%, yet improves the window-weighted average by about 0.76%, because UNIV supplies 68.8% of windows. Equal-scene and equal-window weighting answer different questions. [9] (§§7-8).

Table 19. ETH/UCY: observable correction and scene shift

| Later ETH/UCY policy | Scene-macro ADE |
|---|---:|
| Recent constant velocity | 0.588375 m |
| Always apply hybrid residual | 0.620453 m |
| Development-selected Ridge | 0.606852 m |
| Observable selective hybrid | 0.587089 m |
| Social-feature Ridge | 0.627245 m |

The observable selective gate uses measured speed and disagreement between the constant-velocity and hybrid forecasts. An earlier gate that depended on ground-truth error was discarded and is not the final policy. The selective-versus-recent-velocity difference is approximately −0.001285 m, with five-scene 95% interval [−0.004672, +0.001584] m. It is an uncertain exploratory effect, not confirmed superiority. The original report's 46 passing Python tests cover fixtures and synthetic pipelines; its field numbers were computed from eight original text files through a separate JavaScript path, without a completed independent Python end-to-end comparison at that report date. [9] (§§8, 11-12); [49] (OPR-02).

Calibration does not resolve scene shift automatically. Against a nominal 90% radial-coverage target over the first 3.2 seconds, ETH coverage is 32.84% for global constant-velocity calibration, 37.31% for globally calibrated selected Ridge, and 41.79% for speed-binned Ridge. High coverage near 99.2% in UNIV comes with larger radii. These observations distinguish a nominal marginal calibration target from demonstrated scene-conditional reliability. [9] (§8 E6); [49] (OPR-05).

The foundation's separate toy planning test makes the risk-progress tradeoff explicit. Across 270 test scenes, constant-velocity point prediction produces eight false-greenlight proxy events and mean progress 22.38 m; the uncalibrated hybrid produces five and 22.22 m; calibrated hybrid produces zero and 19.67 m. Zero observed events neither establishes zero population risk nor compensates for the lost progress. This is straight-line, point-circle planning, without oriented boxes, road constraints, reactive traffic, or real closed-loop driving. [9] (§9); [49] (OPR-03).

## 8.3 The decision model

Each synthetic root contains three agents with one second of observed position history, sampled at 11 time points, and observed agent types. The generator includes cruising, lead braking, cut-in, pedestrian crossing, cyclist merging, and intersection turning. Scenario-type labels and future maneuvers are not inference features. Four ego actions travel straight for three seconds at 8, 4, 2, or 0 m/s, producing progress \(p=(24,12,6,0)\) m. Evaluation uses 30 future positions at 0.1-second intervals, ego radius 1.5 m, and vehicle/pedestrian/cyclist radii of 2.2/0.6/1.0 m. [19] (§7.2); [11].

For action \(a\), the actual margin is

\[
m_{ia}=\min_{j,\,t\in\{0.1,0.2,\ldots,3.0\}}
\left(\lVert e_a(t)-Y_{ij}(t)\rVert_2-r_{\mathrm{ego}}-r_j\right).
\]

A negative margin is unsafe under this sampled geometric definition. It does not include continuous-time collision checking, acceleration feasibility, maps, or other agents' reactions. Slower actions are not necessarily safer: the timing of an encounter can make an intermediate speed unsafe when a faster action is safe. A stop fallback therefore still receives an actual-margin evaluation. [19] (§7.2).

The inherited uncertainty pipeline produces center \(c_{ia}\), positive scale \(s_{ia}\), and a calibrated lower margin

\[
L_{ia}=c_{ia}-q s_{ia},\qquad
S_i=\max\left(0,\max_a\frac{c_{ia}-m_{ia}}{s_{ia}}\right).
\]

An order statistic of calibration scores sets \(q\). The policy chooses the fastest action with nonnegative lower margin, falling back to stop if none is permitted. Joint margin coverage, trajectory coverage, selected-action unsafe events, and newly unsafe events relative to another policy are different quantities. A 90% coverage target does not imply a 1% unsafe-action guarantee. The earlier false-greenlight definition also excluded stop, whereas later unsafe accounting includes fallback actions. [19] (§§7.2-7.3).

The geometry is structured rather than a collection of four scalar scores. Each action's predicted critical witness is the agent/time giving minimum predicted clearance. Seventeen features encode ego speed, clearance, witness time, the gap to the second-closest agent, relative direction, observed velocity/acceleration, history noise, agent type, last observed position, and center distance. Adding margin center and scale gives 19 local features. Concatenating all four local vectors and an action one-hot code gives an 80-column action representation. Point forecasts, margin-error models, covariance-based geometry, and these feature transforms are inherited and frozen in v0.16. [11]; [19] (§7.3).

## 8.4 Historical evolution: what improved and what did not

The strongest early forecast result is the v0.02 comparison with quadratic history, rather than the weaker constant-velocity baseline. On 256 synthetic test scenes, valid-timestamp ADE through eight seconds decreases from 2.141592 to 2.066033 m, a 3.53% reduction with paired-scene 95% difference interval [−0.109766, −0.043435] m. Yet eight-second scene coverage is 87.30% against a 90% target, and the planning-progress difference, +0.01563 m, has interval [−0.21094, +0.25000] m. A positive forecast claim survives while the intended reliability and planning claims remain unestablished. [1] (H02-PRE-POINT); [19] (§7.6).

Table 20. Historical evolution: what improved and what did not

| Versions | Main intervention | Result and retained decision |
|---|---|---|
| v0.01-v0.02 | Exact endpoint/mask contracts, toy integration, then kinematic residual forecasting and scene calibration | Integration is demonstrated; a strong quadratic comparator is improved, but meaningful planning gain is not. |
| v0.03-v0.04 | Witness-based absolute/contrast margins, graph closure, directional covariance, and a separate risk guard | Some bounds tighten without changing actions. Coherent closure gives zero additional bound gain; pairwise calibration can increase conservatism. |
| v0.05-v0.06 | Boundary weighting, quantile error heads, full-root information, pivotality and relative scales | Small progress changes versus matched unweighted controls have intervals including zero; full information is not uniformly better. |
| v0.07-v0.09 | Cross-fitted calibration importance, rank/variance-matched and permuted weights, scale transport | A training-only importance-prediction signal appears, but final hard-action utility does not pass. A selected blend can reduce to the unchanged baseline. |
| v0.10 | Actual reweighting, refitting, own-calibration, and hard-action evaluation across development and confirmation replicas | A policy positive in all three development replicas has confirmation changes −0.008789/−0.032227/+0.038086 m; mean −0.000977 m. |
| v0.11-v0.12 | Bounded residuals optimized for soft decision utility, then constrained objectives and a nonredundant parameterization | Training objectives improve without reliable held-out hard-action improvement; development gates stop further confirmation. |
| v0.13-v0.14 | Heads after the final ensemble, matched optimizers, own calibration, hard checkpoints, normalized opportunity terms | Small improvements or optimization success fail direction, new-harm, or changed-support conditions. Confirmation is not run after failed gates. |
| v0.15 | Opportunity enrichment and capped normalization | Boundary-minus-matched-baseline progress is positive in all replicas, but one replica creates a new unsafe action and comparisons with the full-feature policy are inconsistent. |
| v0.16 | One-step acceleration with a new lower-tail ranking score and conservative threshold adjustment | Sparse useful changes coexist with two new unsafe actions and one inactive replica; overall promotion fails. |

Sources: [50]; [19] (§7.6). These stages change models, data, or comparison procedures, so their absolute progress values do not constitute a matched learning curve.

Two structural findings explain why some elaborations produced little decision value. If a contrast is merely \(d_{ab}=c_b-c_a\) and \(s_b\le s_a+s_{ab}\), then propagating a lower bound from node \(a\) gives

\[
(c_a-q s_a)+d_{ab}-q s_{ab}
=c_b-q(s_a+s_{ab})\le c_b-q s_b.
\]

Under these conditions, coherent recombination cannot improve the direct bound. The conclusion does not exclude an independently informative pair model. Likewise, multiplying every scale by two can halve its recalibrated \(q\), leaving lower margins and actions unchanged. Neither identity applies to arbitrary root-specific modifications. [19] (§7.7).

The risk procedures also changed over time. The v0.04 guard used four fixed policies, separate guard data, binomial tests, a 1% risk tolerance, and a familywise 0.05 budget, connecting it to the Learn then Test framework. Later empirical threshold selection is not automatically covered by that guarantee. Decision-aware conformal learning is conceptually related to the later own-calibration objectives, but the implementation is not the partially input-convex network method of the cited end-to-end calibration paper. The relevant contribution is the tested application and its limitations, not a newly established general calibration theorem. [19] (§§7.4-7.7); [27]; [28].

## 8.5 v0.16: fixed baselines and a learned adjacent-action score

The latest experiment freezes three reference policies. The matched ordinary policy uses the inherited ordinary correction head and its calibration value. The boundary-trained policy uses a head emphasizing reachable safe progress opportunities. The full-feature policy uses an inherited unweighted full-input predictor and its own calibration. The latter is a deployable predictor, not a truth-aware oracle. All three references, their feature transforms, and calibration values remain fixed while each of three replicas learns one new score. [48]; [11].

For baseline action \(a_{0i}\), only roots with \(a_{0i}>0\) are eligible for acceleration. The adjacent action is \(a_{-i}=a_{0i}-1\), one step faster. The new feature vector has 339 columns: twelve lower margins from the three reference policies, four scales, the baseline action index, two baseline lower margins for the selected/adjacent actions, and four flattened 80-column full-feature vectors. Repeated whole-root information inside those vectors means 339 columns are not 339 independent measurements. [48] (case.features); [11].

The target is actual adjacent-action margin, and the objective is weighted 0.07-quantile loss:

\[
\sum_{i:a_{0i}>0}w_i\rho_{0.07}\bigl(m_{i,a_{-i}}-f_\theta(x_i)\bigr),
\qquad
\rho_\tau(r)=r\bigl(\tau-\mathbf1[r<0]\bigr).
\]

Weight is three when the true adjacent margin is negative but its baseline lower score is at least the median among eligible fitting roots; otherwise it is one. This emphasizes unsafe accelerations that appear relatively admissible. Each histogram-gradient-boosting regressor uses 100 iterations, at most nine leaves, minimum leaf size 18, L2 regularization 2, learning rate 0.1, and seed 291600 plus replica index. It predicts a lower-tail ranking score, not a calibrated probability of safety. Outcome-dependent weighting also prevents interpreting it directly as the natural population's conditional seventh percentile. [48]; [12].

## 8.6 Fitting, threshold selection, and confirmation requirements

Each replica generates 4,096 fitting roots, 1,024 development roots, 1,024 calibration roots, and 1,536 confirmation roots. Total fresh generation is 23,040 roots; confirmation contains 4,608. The fitted rows are the eligible subset of the 4,096 fitting roots, whose exact count is not separately retained in the latest metadata. Distinct source namespaces and blocked historical seeds protect role separation. The three fixed inherited replicas are evaluated individually rather than treated as an arbitrary sample of all possible training seeds. [4]; [48]; [11].

Development creates 101 quantile thresholds from eligible scores, removes duplicates, and adds infinity. It selects the first ascending threshold that creates no newly unsafe action relative to the ordinary policy. Calibration may only increase the threshold on this original grid; it does not refit the model. Confirmation applies the frozen threshold. Ground truth is used to select and evaluate thresholds in the designated roles, but the executed policy uses only its score, baseline action, and fixed cut. The simple control applies the same procedure to the baseline's adjacent lower margin. [48] (case.select and role loop).

Table 21. Fitting, threshold selection, and confirmation requirements

| Replica | Learned development cut | Learned calibrated cut | Calibration consequence |
|---|---:|---:|---|
| 0 | −0.477323888 | −0.477323888 | Unchanged |
| 1 | −0.517382013 | Infinity | All accelerations rejected |
| 2 | −0.454286897 | −0.454286897 | Unchanged |

The chosen threshold maximizes acceptance only within the fixed nested threshold grid. Every accepted change increases progress by 6 or 12 m, but the zero-new-harm criterion does not require zero absolute unsafe events: unsafe outcomes already present under the comparator remain a separate count. A negative prediction can exceed a more negative threshold, so the procedure is not equivalent to demanding a positive predicted margin. [48]; [11].

The promotion requirements apply to each replica's confirmation: positive mean progress gain, zero newly unsafe actions, and changed-support safe headroom of at least 0.05 m per cohort root. Define \(b_i=\max_{a:m_{ia}\ge0}p_a\), with zero if no action is safe. The headroom statistic is

\[
H=\frac1N\sum_i\mathbf1[\pi_i\ne a_{0i}]
\max(0,b_i-p_{a_{0i}}).
\]

It measures truth-safe progress available on the roots the policy actually changes, averaged over the entire cohort. It is not obstacle clearance, an average restricted to changed roots, or a global achievable optimum. Progress intervals use 4,000 paired-root bootstrap draws and the 2.5%/97.5% quantiles. A positive interval lower endpoint is reported but is not an explicit additional promotion requirement. The intervals condition on the frozen replica and threshold, without a familywise adjustment over all historical searches. [4]; [48] (case.assess); [11].

## 8.7 Confirmation, strong controls, and opportunity accounting

Table 22. Confirmation, strong controls, and opportunity accounting

| Replica, each N=1,536 | Mean progress gain | Paired 95% interval | Changed roots | Safe opportunities captured | Newly unsafe | Changed-support headroom |
|---|---:|---:|---:|---:|---:|---:|
| 0 | +0.085938 m | [0.039063, 0.140625] m | 11 | 10 | 1 | 0.078125 m/root |
| 1 | 0 | [0, 0] | 0 | 0 | 0 | 0 |
| 2 | +0.015625 m | [0, 0.039063] m | 2 | 1 | 1 | 0.007813 m/root |

Sources: [2]; [11] (replica result pointers, confirmation.learned).

Replica 0 has a positive progress interval but introduces a new unsafe action. Replica 1 applies no acceleration after calibration. Replica 2 introduces another unsafe action and has insufficient changed-support headroom. All-replica promotion therefore fails. Descriptively, the three replicas change 13 of 4,608 roots, safely accelerate eleven, and create two new unsafe events. Their mean gain is 0.033854 m/root, including progress obtained from unsafe changes; this pooled summary is not a confidence statement over the training process. [59]; [2].

The simple adjacent-margin control safely captures 19 opportunities in 21 changed roots, with the same total of two new unsafe events. Its replica gains are +0.031250, +0.019531, and +0.105469 m/root. The boundary-trained reference captures 32 safe opportunities with no new unsafe events but also slows down 28 roots. The full-feature reference has mixed progress changes and avoids one previously unsafe outcome. These controls show that ranking, action frequency, safety transitions, and net progress must be reported separately. Positive differences against the full-feature policy cannot replace the registered zero-new-harm comparison with the ordinary policy. [19] (§7.5); [2].

![PrePlan confirmation by replica](figures/F07.png){width=6.85in}

Figure 8. Each replica has 1,536 independent synthetic confirmation roots and is reported separately. Left: roots with any safely faster action, roots whose adjacent faster action is safe, and safe opportunities captured by the learned one-step policy, all relative to the ordinary policy. The learned policy creates 1/0/1 new unsafe actions in replicas 0/1/2. Right: mean progress differences from ordinary for learned and matched simple-score policies, with saved two-sided 95% intervals. Progress includes distance gained by unsafe changes. Thus positive progress alone is not a safe-capture result. Replicas are not pooled into a single inferential sample. [2, 59]


There are 270 roots where the ordinary action is safe and a faster safe action exists: 101, 74, and 95 by replica. Of these, 255, or 94.44%, are reachable by the adjacent-action menu. The learned policy safely captures eleven, or 4.07% of all 270 opportunities, leaving 259 untouched. The failure is therefore not explained by an empty action menu. Nevertheless, an opportunity defined with future truth need not be identifiable from current features. Existence and observability remain separate. [59]; [19] (§7.5).

A previously recorded posthoc rank comparison holds application count at ten eligible roots per replica. The simple score captures 28 safe opportunities with two new unsafe events; the learned score captures 24 with six. This small descriptive check suggests that threshold conservatism alone does not explain the learned policy's poor capture. It is not a new threshold selection, an independent ranking test, or a replacement confirmation result. [19] (§7.5).

## 8.8 A stored failure case and its interpretation

![Two stored decisions with different outcomes](figures/F12.png){width=6.85in}

Figure 9. Left: PrePlan replica-0 root 553 (source seed 2070776179), the sole newly unsafe learned-policy case in that replica. The ordinary action has true margin +3.2221 m and 12 m progress; the selected faster action has margin -0.3567 m and 24 m progress. The learned score -0.4344 exceeds the frozen cut -0.4773 despite both being negative. Right: Twin confirmation root 84, seed tuple [202611291605,3,84]. The primary selects no-query at every checkpoint, with cost differences +0.003795,-0.005988,-0.010483 versus on_cost and mean -0.004225. Twin root 84 was selected after outcomes as the median of 27 beneficial roots; it does not overturn aggregate no-adoption. These are individual saved cases with no inferential intervals. No raw trajectory or seven-day history reconstruction is implied. [65]


The sole newly unsafe root in replica 0 provides a reproducible explanatory case. Its confirmation row is 553 and source seed is 2070776179. The ordinary, boundary-trained, full-feature, and simple policies all select action 1, travelling 12 m at 4 m/s. The learned policy selects action 0, travelling 24 m at 8 m/s. The saved learned score is −0.434417291 m, which exceeds its frozen cut −0.477323888 m. The simple adjacent lower margin is −0.445375536 m, below its stricter cut −0.058161430 m. [65] (PREPLAN_CONFIRM_R0_UNSAFE_553).

Evaluation-only truth gives the ordinary action a positive margin of 3.222117846 m and the accelerated action a negative margin of −0.356740671 m. The extra 12 m increases mean progress but is not a safe capture. This root was selected after inspecting results because it is the unique newly unsafe case in that replica, not as a random population example. The latest NPZ retains scores, actions, and actual margins, but not its complete observation history or 339-feature vector; no detailed reconstructed traffic scene is implied. [65]; [48].

The current boundary is clear. PrePlan establishes an inspectable pipeline from observed history to structured margins, calibration, fixed actions, and paired safety accounting. It retains a strong-baseline synthetic forecasting improvement and several useful negative findings about calibration, coherent bounds, surrogate objectives, and action reachability. The latest learned adjacent-action policy does not establish safer progress or a replacement for the retained policy. Its next unresolved scientific question is whether available observations can reliably rank the many reachable safe opportunities above rare harmful accelerations while preserving the complete fitting, calibration, and confirmation contract. [1]; [59]; [11].

# 9 TwinResolve and TwinResolve-ValueRoute {#chapter-9}

## 9.1 Research question and evidence boundaries

TwinResolve studies the connection between incomplete charging observations and useful control decisions. A vehicle can leave with unmet energy because its departure or requested energy was predicted incorrectly, its battery accepted less current than expected, its response was delayed, or other vehicles competed for the same feeder and phases. These explanations imply different corrections. The central question is whether identifying a discrepancy, obtaining another record, or updating a model changes a feasible allocation enough to improve energy delivery, cost, and individual outcomes. Better prediction is an intermediate result whose control value must be measured separately. [7] pp.3-5; [18] §3.2.

The original program contains several evidence families: measured current forecasting, historical schedule replay, empirical-calibrated control simulation, ACN-Sim intervention tests, and smaller studies of observation, allocation, and implementation. The latest extension, TwinResolve-ValueRoute, operates above fixed charging and information policies. It learns which information policy to execute from features available before purchasing another view. Its v0.16 result is a failure to meet the specified superiority and practical-improvement requirements: all six new routers have higher confirmation mean objective than the fit-selected constant information policy. That finding does not erase the earlier forecasting improvements or the separate daily exchange study that passed its own requirements. [7] pp.16, 23-25; [66]; [2].

Original results below are reported in the source document and checked against its printed tables. They are not newly recomputed original prediction arrays. Latest results are tied to the frozen v0.16 code, saved policy losses, decisions, and claim ledger. Query-count summaries, symmetric oracle diagnostics, and the illustrative case are identified as saved-data analyses. Neither evidence family establishes the causal effect of deploying the candidate on a real charging site. [49]; [11]; [65].

## 9.2 Original data and measured forecasting results

The original session screening covered 27,736 Caltech and 14,519 JPL sessions and removed five sessions crossing split boundaries. The empirical simulator used at most 512 rows, sampled with seed 981 from 6,386 Caltech training records with the required dwell and reporting information. A simulated day sampled eight records with replacement and introduced arrival and forecast noise. The initial controller used a 64 A feeder, 32 A phase limits, commands in {0, 8, 16, 24, 32} A, five-minute dynamics, and four-hour model-predictive replanning every 15 minutes or at an arrival or departure. These are specified simulation conditions, not estimates of all charging infrastructure. [7] pp.4-5.

Input availability is time dependent. A user declaration is available only after its recorded edit time; future departure and total delivered energy remain outcomes. Historical delivered energy can serve as a replay target, but it can understate requested energy and is not an observed measure of unmet demand. The human component models dwell and request; the physical component models acceptance and delay. The width-128, four-layer behavioral Transformer described in the original report was a proposed design. It is not the trained backbone of the latest router, whose executed estimator is Ridge regression over inherited policy features. [7] pp.3-4, 13, 20; [11].

The strongest measured-current result concerns response after an issued command. Events required pilot levels of at least 6 A before and after the change, a change of at least 2 A, a command maintained for 24 seconds, timestamp matching within 2.5 seconds, and a sufficiently recent pre-observation. Absolute errors at 4, 12, and 24 seconds were averaged within an event, then across events within each session. Sessions received equal weight. Five-minute charge integration excluded gaps longer than eight seconds. The following intervals come from the later S00 site reanalysis, not the slightly different S06 intervals. [7] pp.20, 24-25; [49] OTW-01-03.

Table 23. Original data and measured forecasting results

| Site and evaluation support | Physics MAE, A | Direct boosting, A | Two-clock residual LSTM, A | Physics plus residual boosting, A | Gain over physics, A, reported 95% weekly interval |
|---|---:|---:|---:|---:|---:|
| Office 1: 698 sessions, 4,816 events, 85 weeks | 3.706 | 1.948 | 3.674 | 1.607 | 2.099 [1.695, 2.554] |
| JPL: 310 sessions, 6,237 events, 25 weeks | 1.968 | 1.698 | 1.962 | 1.626 | 0.342 [0.228, 0.483] |
| Caltech test: 9 sessions, 49 events, 4 weeks | 2.328 | 2.176 | 2.371 | 1.855 | 0.473 [−0.018, 1.472] |

Office 1 was excluded from training and calibration, and JPL used separate traces. Residual boosting reduced MAE relative to physics by approximately 56.6% and 17.4%, respectively. The benefit was strongly directional. Upward/downward gains were −0.102/+3.085 A at Office 1 and −0.169/+0.837 A at JPL. A simple rule using physics for upward changes and residual boosting for downward changes improved JPL by another 0.081 A [0.046, 0.113] over always using the residual. That rule did not show a clear Office 1 advantage and worsened Caltech by 0.398 A. Nominal 90% residual intervals covered 97.2%/97.8% at Office 1/JPL but averaged 15.42 A in width. Thus the result supports conditional short-horizon forecasting, with a stronger routing comparator and an uncertainty-width tradeoff. [7] pp.24-25; [49] OTW-01-03.

Earlier five-minute residual forecasting produced smaller improvements over persistence: 0.4143 to 0.3933 A on 83 Caltech sessions and 0.6760 to 0.6584 A on 400 JPL sessions. No interval for those differences is supplied in the cited passage. Caltech departure prediction improved the reported Brier reference from 0.0975 to 0.0903 on 1,252 sessions, with a reported gain of 0.00716 [0.00479, 0.00954]; the exact reference implementation is not named there. At JPL, population logistic prediction scored 0.0670, better than personal-history boosting at 0.0797. Dwell interval-score improvements also depended on coverage: combined correction and expansion scored 657.3/780.5 minutes at Caltech/JPL, but nominal 80% coverage was 66.8%/81.7%. The combined method did not outperform both individual components. These findings preclude a general claim that more personal history or more correction is always better. [7] pp.5, 7; [49] OTW-04-08.

## 9.3 Censoring, physical state, and what model improvements establish

A current meter close to a low commanded limit does not reveal the vehicle's maximum acceptance. It supplies a lower bound. A lower reading may reflect acceptance, delay, missingness, or stale telemetry. Treating every measured current as an exact acceptance label therefore biases the latent-state target. The original work separated observation censoring from a second design choice, whether acceptance evolution should be represented using wall time or an opportunity clock that accumulates effective charging exposure. [7] p.14.

In a controlled comparison using the same six-step history and 820-parameter LSTM, 2,048 training sessions and 1,024 held-out sessions per condition were used. Censoring-aware loss reduced normal latent-current MAE from 5.031 to 2.455 A. A simple statistical EM comparator was still better at 1.934 A. In a separate study with 4,096 training sessions and 7,168 shared test sessions across seven conditions, meter-as-point-label treatment scored 6.048 A, censored wall time 1.853 A, and censored opportunity time 1.854 A. The approximately 69.4% reduction belongs to censoring treatment. Clock choice had almost no independent effect under that treatment. The 43 observer/seed runs reused the same sessions and do not create 43 independent test populations. [7] pp.14, 16; [49] OTW-10-11.

Physical structure and learned residuals were also compared directly. On 46 measured Caltech traces with 302 windows, persistence scored 0.945 A, the physical transition rule 0.785 A, and a transition-conditioned LSTM combination 0.733 A. The reported 22.48% reduction over persistence describes the entire combination; the incremental LSTM contrast against physics had an interval spanning zero. On 1,536 held-out ACN-Sim intervention pairs, adding intervention supervision to the same four-dimensional Transformer reduced change-magnitude MAE from 0.558 to 0.445 A. Full donor-state transfer scored 0.444 A, and its contrast with the four-dimensional method was not resolved by the reported interval. [7] pp.7, 16; [49] OTW-09, OTW-12.

These experiments establish useful distinctions between a valid observation model, a learned representation, and a better decision. An exact differential-pulse identity held on 232 ideal configurations, but none of 201 archived field records contained an eligible pulse sequence. Likewise, enumeration verified asymmetric restoration and deferral calculations in small networks without showing that learning separate directional heads necessarily improves policy choice. The physical identity, its field identifiability, and downstream performance require different evidence. [7] pp.14-16.

## 9.4 Original control results and strong scheduling comparisons

For the original energy endpoint, unmet energy is \(U_i=\max(D_i-E_i,0)\) kWh, where \(D_i\) is the specified demand target and \(E_i\) is delivered energy. A positive reported gain usually means reference unmet energy minus candidate unmet energy. The service criterion was generally \(U_i\le0.5\) kWh; individual harm was an increase exceeding 0.1 kWh relative to the named reference. These energy quantities are different from the later composite information-policy objective. [7] p.3.

Initial selective repair reduced unmet energy from 8.8827 to 8.8373 kWh/session against joint correction with matched information and update budget. Its 0.0454 kWh gain [0.0246, 0.0672] and additional cost of $0.0129 remained below the 0.10 kWh adoption target. Repeating futures on the same 512 support cases reduced the estimated gain to approximately 0.0077/0.0076 kWh on the two repeated-future evaluations. A later 38-action selector gained 0.0589 [0.0500, 0.0681] kWh over development-selected H@0.735 and 0.0929 [0.0829, 0.1031] over frequency-matched cyclic reassignment. The latter isolates action-to-case matching, not superiority to the strongest fixed action. Matching correction intensity left the H/P coordinate-choice gain at 0.00035 [−0.00314, 0.00388] kWh. [7] pp.5, 10-12; [49] OTW-13-14.

The limited daily exchange study provides a distinct positive policy result. It permitted at most two exchanges on top of the previous policy mixture, using 768 training, 240 development, and 288 calibration days and five learning seeds. Its holdouts contained 1,280 normal and 768 stress days, each with eight vehicles. [7] p.16; [49] OTW-16.

Table 24. Original control results and strong scheduling comparisons

| Daily exchange endpoint | Normal | Stress |
|---|---:|---:|
| Reference → candidate unmet energy, kWh/vehicle | 8.451598 → 8.445336 | 8.908814 → 8.900645 |
| Gain and reported 95% interval, kWh/vehicle | 0.006262 [0.004410, 0.008196] | 0.008169 [0.005995, 0.010650] |
| Worst-decile loss, reference → candidate, kWh | 1.584350 → 1.569732 | 1.850168 → 1.836192 |
| Added electricity cost, USD/vehicle | 0.001128 | 0.001326 |

The source explicitly reports that this study's energy and tail-loss requirements passed. The absolute gain was approximately 6-8 Wh/vehicle. With the same days and 16-choice menu, hindsight could gain at most 0.02206/0.02253 kWh; the policy captured 28.4%/36.3% of that finite-menu bound. Conditional and exhaustive exact checking selected identical actions on all 2,048 holdout days. However, the direction-specific estimator's contrast against a single-risk-score comparator remained uncertain, and phase-aware constrained sLLF delivered more energy at greater cost. The valid claim is a small, qualified improvement over the previous mixture under this study's requirements. [7] p.16; [49] OTW-16.

The larger registered FULL comparison used 3,212 normal and 3,927 stress independent panels, yielding 913,792 paired simulated session positions through repeated cases and futures. FULL improved unmet energy over H@0.735 by 0.1969/0.1293 kWh, but normal added cost was 2.719 cents with a simultaneous upper bound of 2.92 cents, exceeding the 2-cent limit. The stronger physics policy P0M combines a directional physical model with a six-hour planner; P0T adds feasible local reallocation. Both had lower deficits than FULL in all 18 base and perturbation conditions. On the main normal/stress fleets, FULL left 0.0241/0.0240 kWh more unmet than P0M and 0.0393/0.0434 more than P0T. [7] pp.21, 23; [49] OTW-18.

Matched component contrasts explain why aggregate gains cannot be assigned to the learned physics component. Adding local reallocation while holding physics fixed gained 15.15/19.45 Wh/session. Replacing physics with the LSTM while holding the planner fixed lost 31.73/35.66 Wh/session. Opportunity-time history and paired benefit/harm heads produced much smaller component differences, +0.55/+0.84 and +0.08/+0.06 Wh/session. The corrected FULL individual-harm rates against the old four-hour controller were 24.490%/23.764%, still above the registered 18% cap. The earlier larger harm figures arose from confusing delivered energy with unmet energy and are superseded; primary mean deficit and electricity-cost results were unaffected. [7] pp.24-25.

Public original-code controllers were compared on separate matched cohorts of 48 panel-days per environment. FULL's normal/stress unmet-energy gains were −1.454/−1.437 kWh against ASA-QC, +1.142/+0.842 against ASA-PM, and −1.145/−1.104 against SustainGym MPC. These are within-cohort contrasts and cannot be obtained by subtracting those public-cohort scores from the much larger FULL population. ASA-PM included an illustrative demand charge without a complete billing month. Large-scale ports also differed materially from their original public implementations, despite passing software fixtures. Thus neither dominance over public controllers nor billed-profit superiority is established. [7] pp.21, 23.

Historical schedule replay remains another evidence family. After site recalibration, request-based gains were 0.0668 [0.0487, 0.0841] kWh at NREL, 0.0126 [0.0022, 0.0236] at Caltech, and 0.1353 [0.0832, 0.1892] at JPL, on 1,310/954/726 sessions. The unadapted policy lost, and adding ten minutes of delay changed the Caltech gain to −0.0063 [−0.0175, 0.0062]. These are offline schedule comparisons. The original study also found that inserting measured-data predictors directly into control worsened unmet energy by 0.1713 kWh. Forecasting improvement did not automatically transfer to scheduling improvement. [7] pp.7, 13; [49] OTW-17.

## 9.5 Query-before-information architecture

The research suite formalized this distinction through an observation API, an action budget, and separate information policies. A root contains eight decision contexts, each constructed from seven days of synthetic observed history. Before another record is purchased, the router sees only base-view features and predictions already needed for base allocation. Future outcomes, latent regimes, root identifiers, and unpurchased views are not permitted inference features. Simulation outcomes provide fitting targets and evaluation, not runtime observations. [11]; [23].

There are two purchasable view types. The behavioral view expands the records used for stay/request log-ratio summaries from six to 32. The electrical view expands current-response log-residual records from six to 35. Both read more of the existing seven-day history. Neither reveals future departure, future demand, future current, or a hidden acceptance parameter directly. The information policy may purchase at most two views per root in the current inherited policy bundle. Evaluating a possible query with a model is not itself a purchase. [11] glossary and Twin input contract.

The underlying repair menu has five actions: no update, behavioral update only, physical update only, both full updates, and half updates to each component. Their behavioral/physical step counts are (0,0), (32,0), (0,32), (32,32), and (16,16), with resource costs 0, 1, 1, 2, and 1. An exact multiple-choice knapsack allocator assigns actions across eight contexts subject to eight update blocks. This optimizes the supplied predicted utilities under that finite budget. It does not establish optimality for realized charging outcomes. The update blocks are bookkeeping for model adaptation, not measured CPU time. [11]; [19] §§8.2, 8.6.

The three fixed information policies have different operational meanings:

Table 25. Query-before-information architecture

| Information policy | Executed behavior |
|---|---|
| No additional query (`no_query`) | Predict action utility from base views and allocate the eight update blocks. No extra view is purchased; correction and allocation still occur. |
| Cost-weighted query policy (`on_cost`) | Evaluate 16 first-query candidates. If the frozen pilot's best score is positive, purchase one view; a frozen cost-weighted continuation can purchase one more. |
| Entry-gated teacher (`teacher`) | Use a frozen stage-one predictor of gain minus acquisition penalty to choose entry into the cost-weighted policy. Its resulting path equals either no-query or cost-weighted querying on that root. |

The teacher is not a future oracle. It may compute first-query predictions before rejecting entry, so zero purchases do not imply zero query-model computation. If its entry indicator is \(B\), then \(L_{\mathrm{teacher}}=(1-B)L_0+B L_{\mathrm{on}}\). Its realized minimum adds nothing to the minimum already attainable by those two paths, although its observable gate can still be a useful fixed comparator. Saved losses verified this identity with zero discrepancy in the recorded analysis. [11]; [19] §§8.2, 8.4.1.

Earlier development separated the gain from adapting a model after observation from the gain from reallocating the repair budget:

\[
D_{\mathrm{adapt}}=L(S,a(S))-L(S',a(S)),\qquad
D_{\mathrm{reallocate}}=L(S',a(S))-L(S',a(S')),
\]
\[
D_{\mathrm{query}}=D_{\mathrm{adapt}}+D_{\mathrm{reallocate}}.
\]

Because the purchased view can change correction targets as well as allocation, the total is not pure information value under an otherwise unchanged model. Signed negative gains were retained. The architecture relates to the value-of-computation question, but its custom targets, greedy query policies, and exact budget subproblem do not implement a globally optimal Bayesian metalevel policy or inherit the sampling bounds of that literature. [19] §§8.2, 8.6; [29]; [32].

## 9.6 Current objective and allocation of conditional futures

The v0.16 experiment uses the in-distribution simulator, price weight \(p=5\), acquisition penalty \(c=0.01\), and fixed inherited checkpoints 17, 43, and 97. History and future random streams are separated, and the same future is scored under each information policy. Each context's simulator returns mean unmet energy and electricity cost across its eight vehicles; root quantities average the eight contexts. For checkpoint \(k\), root \(r\), future \(f\), and policy \(a\), the stored objective is

\[
L_{krfa}=U_{krfa}+5C_{krfa}+0.01\frac{Q_{kra}}{8}.
\]

Here \(Q\) is the number of views actually purchased. The positive acquisition term penalizes purchases. Its division by eight matches the context-average objective to a root-level purchase count. The complete objective is reported in simulator objective units, not dollars or kWh. In particular, \(c\) is a modeled penalty, not a measured market price, data-fetch latency, or CPU cost. [23]; [11].

The three fitting allocations use the same number of selected root-future draws while trading support diversity against conditional Monte Carlo precision. Three checkpoints score each selected draw; they do not triple the number of independent generated roots. [31].

Table 26. Current objective and allocation of conditional futures

| Allocation or role | Roots | Conditional futures used per root | Selected root-future draws |
|---|---:|---|---:|
| Wide fitting | 128 | 16 | 2,048 |
| Deep fitting | First 64 fitting roots | 32 | 2,048 |
| Adaptive fitting | 128 | 8 for all; 16 additional for 64 selected roots | 2,048 |
| Shared fitting bank actually generated | 128 | 32 | 4,096 |
| Development | 64 | 32 | 2,048 |
| Calibration | 64 | 32 | 2,048 |
| Confirmation | 96 | 32 | 3,072 |

The four roles contain 352 distinct generator roots. They are new synthetic draws from a fixed empirical calibration source, not 352 newly observed field fleets. [11]; [23].

Adaptive priority is the maximum, across checkpoints and policy pairs, of pilot standard error divided by \(\big||\overline{\Delta}|-0.001\big|+0.001\). A stable ranking assigns the additional futures to 64 roots. The first eight pilot futures also enter the final fitting target. Allocation and target estimation are therefore dependent. Independent later roots preserve the evaluation separation, but the target is not independent of the allocation decision. Moreover, all 4,096 fitting root-futures were actually generated for the shared comparison. A budget of 2,048 selected futures establishes neither halved generation time nor equal end-to-end computation across schemes. [23]; [31].

## 9.7 Features, regression, and frozen selection

The base feature family has 20 prequery columns. It summarizes predicted action gaps and values, their dispersion across contexts, unconstrained resource use, and observed behavioral and electrical residual summaries. The 36-column family adds allocation geometry: excess desired budget, predicted opportunity loss, disagreement between unconstrained and feasible allocations, slack, values of the eighth and ninth budget units, feasible single-context swap margins, assigned-value dispersion, action fractions, maximum context regret, and its correlation with observation spread. A feasible swap margin concerns one context replacement; it is not the opportunity cost of every possible global reallocation. [11] Twin feature dictionary; [19] §8.3.1.

Each estimator predicts two costs relative to no-query, with the no-query output fixed at zero:

\[
y=\left(L_{\mathrm{teacher}}-L_0,\ L_{\mathrm{on}}-L_0\right).
\]

A StandardScaler is fitted only to the fitting data. For \(d\) standardized input features, the design contains one explicit constant, \(d\) common features, three checkpoint indicators scaled by 0.25, and \(3d\) checkpoint-feature interactions scaled by 0.25. Thus \(1+d+3+3d=4d+4\): 20 inputs produce 84 design columns and 168 coefficients across two outputs; 36 inputs produce 148 columns and 296 coefficients. Ridge uses \(\alpha=10\), no additional intercept, and checkpoint-row weight 1/3 so each root has total weight one. Three allocations times two feature families yield six newly fitted estimators. [11]; [12].

This pooled design permits shared structure and checkpoint-specific deviations. However, increasing 20 features to 36 also increases capacity, so the comparison does not isolate geometry information from model dimension. The action, pilot, continuation, teacher, and physical simulator components remain fixed. The v0.15 geometry-residual router is an additional frozen comparator rather than a seventh newly trained model. [23]; [11].

The reference constant is selected from fitting losses averaged over the first 16 futures; it is `on_cost`. A proposed minimum-predicted-cost policy is accepted only when its predicted improvement over this reference strictly exceeds a margin; otherwise the reference is retained. Each arm selects its margin on development from {0, 0.0002, 0.0005, 0.001, 0.002, 0.005}, with a larger margin breaking loss ties. Development then selects the lowest-mean arm. Adaptive20, with margin 0.0002, is the fixed primary. Calibration and confirmation change neither models nor margins. [23]; [19] §8.3.2.

Advancement requires adjusted upper bounds below zero against all three constants at development, calibration, and confirmation, with improvements at at least two of three fixed checkpoints for every comparison and stage. Confirmation must additionally beat the preselected constant by more than 0.001 objective units. The implementation executed all three stages, despite early bound failures. This differs from earlier versions whose later stages were never run after a development or calibration stop. [4]; [11]; [23].

## 9.8 Latest results and the no-adoption decision

The selected primary changed direction between calibration and confirmation. Differences below are candidate minus cost-weighted constant; lower is better. [66]; [19] §8.4.

Table 27. Latest results and the no-adoption decision

| Stage | Independent roots | Primary mean objective | Difference from `on_cost` | Adjusted one-sided upper | Improved checkpoints |
|---|---:|---:|---:|---:|---:|
| Development | 64 | 16.757822745 | −0.000980241 | +0.001639177 | 2/3 |
| Calibration | 64 | 16.741280992 | −0.002185018 | +0.001012403 | 3/3 |
| Confirmation | 96 | 16.733622161 | +0.001110180 | +0.003640417 | 0/3 |

Within each root, 32 common futures and then three fixed checkpoints are averaged for the comparison. The implementation uses 4,000 paired root bootstrap draws and the 99.1666667th percentile, \(1-0.05/6\), as its upper bound. This literal adjustment is not a simultaneous 95% guarantee over all six arms, three comparators, three stages, and the adaptive version history. Development bounds also follow margin and arm selection on that same development set. The confirmation independent sample size is 96 roots, not 96 multiplied by futures, checkpoints, contexts, or vehicles. [23]; [11] uncertainty audit.

Table 28. Latest results and the no-adoption decision

| Confirmation arm | Frozen margin | Mean objective | Difference from `on_cost` | Adjusted upper | Improved checkpoints |
|---|---:|---:|---:|---:|---:|
| Wide20 | 0.0050 | 16.732926908 | +0.000414927 | +0.001456175 | 0/3 |
| Wide36 | 0.0010 | 16.734167732 | +0.001655750 | +0.004312649 | 0/3 |
| Deep20 | 0 | 16.733619611 | +0.001107629 | +0.003981446 | 0/3 |
| Deep36 | 0.0005 | 16.733512029 | +0.001000047 | +0.004005796 | 0/3 |
| Adaptive20, selected primary | 0.0002 | 16.733622161 | +0.001110180 | +0.003640417 | 0/3 |
| Adaptive36 | 0.0020 | 16.733270503 | +0.000758522 | +0.002914065 | 1/3 |

All six point differences are unfavorable. The primary's checkpoint differences are +0.001129535, +0.000928532, and +0.001272474. A positive upper bound does not by itself establish statistically significant inferiority; the supported decision is failure to demonstrate the required superiority. Selecting Wide20 after seeing confirmation would replace the frozen primary using the evaluation data and is not part of the reported result. [2] WM16-TWIN-WIDE_20 through WM16-TWIN-ADAPTIVE_36; [66].

The comparator set also prevents a misleading claim based only on beating no-query. [66].

Table 29. Latest results and the no-adoption decision

| Confirmation reference | Reference mean objective | Primary minus reference | Adjusted upper | Primary's improved checkpoints |
|---|---:|---:|---:|---:|
| No-query | 16.734462858 | −0.000840697 | +0.002259364 | 2/3 |
| Teacher | 16.732898156 | +0.000724006 | +0.003229935 | 0/3 |
| Cost-weighted constant | 16.732511981 | +0.001110180 | +0.003640417 | 0/3 |
| Frozen v0.15 geometry-residual router | 16.732413872 | +0.001208290 | +0.003298745 | 1/3 |

The primary selected no-query/teacher/cost-weighted querying in 104/43/141 checkpoint-root records. These 288 records are dependent evaluations of 96 roots. Recounting actual purchases from saved plans gives mean purchases per checkpoint-root of 0, 0.833333, and 1.524306 for the three constants, 0.711806 for frozen v0.15, and 0.875 for Adaptive20. Adaptive20 purchased fewer views than the cost-weighted constant yet had higher net objective after including the acquisition penalty. Purchase reduction is therefore an engineering behavior, not a demonstrated utility improvement. [19] §8.4, saved-array analysis; [11].

![TwinResolve: six confirmation routers](figures/F08.png){width=6.85in}

Figure 10. Confirmation objective differences from the fit-selected on_cost constant for all six routers, on 96 synthetic roots after averaging 32 common futures and three fixed checkpoints within root. Circles show candidate-minus-on_cost means; right caps show the saved adjusted one-sided upper endpoints at quantile 1-0.05/6. Adaptive20 is the development-selected primary. All point differences are unfavorable. The practical confirmation requirement is a primary mean below -0.001, together with the specified upper-bound and checkpoint-direction requirements against all constants and stages. Positive upper endpoints indicate failure to establish required superiority; they do not by themselves prove significant inferiority. The local adjustment does not establish a global simultaneous guarantee over the complete research history. [66]


## 9.9 Future noise and an explanatory saved case

The saved future bank permits a diagnostic split into two halves of 16 futures. Selecting the lowest-loss policy separately in each half yields confirmation action-label agreement of 76.7361%. Ties matter because the teacher duplicates one of the other paths. The raw one-direction `oracle_optimism` measures \(L_B(a_A)-L_A(a_A)\); its confirmation value, 0.069084032, includes a difference in the halves' baseline loss levels. It is not a pure measure of selection optimism. [23]; [59]; [19] §8.4.1.

The recorded symmetric diagnostic is

\[
\Omega=\frac12\mathbb{E}\left[L_B(a_A)+L_A(a_B)-L_A(a_A)-L_B(a_B)\right],
\quad a_A=\arg\min_a L_A(a),\quad a_B=\arg\min_a L_B(a).
\]

Table 30. Future noise and an explanatory saved case

| Stage | Split action agreement | Symmetric optimism | Same-half oracle minus `on_cost` | Opposite-half oracle minus `on_cost` |
|---|---:|---:|---:|---:|
| Development | 70.8333% | 0.004096456 | −0.008359637 | −0.004263181 |
| Calibration | 73.4375% | 0.003428719 | −0.009701402 | −0.006272684 |
| Confirmation | 76.7361% | 0.003044946 | −0.008705938 | −0.005660992 |

Confirmation symmetric optimism is about 3.045 times the practical target of 0.001. The opposite-half oracle retains approximately 0.00566 objective units of point headroom, but it selects using future information unavailable to the router. Neither observation proves that the current features can recover that headroom or that future noise alone explains the failure. The quantities are descriptive saved-data diagnostics, without a newly computed inferential interval. [59]; [2] WM16-TWIN-SYMMETRIC-OPTIMISM, WM16-TWIN-SPLIT-AGREEMENT.

Root 84 illustrates conditional success without changing the aggregate conclusion. Its stored seed tuple is [202611291605, 3, 84]. It was chosen after inspecting outcomes as the median of the 27 confirmation roots with negative checkpoint-mean primary-minus-cost-weighted loss. The primary chose no-query at all three checkpoints, purchasing no views while still allocating repair actions from the base information. The cost-weighted comparator purchased two, one, and one views. [65] TWIN_CONFIRM_MEDIAN_BENEFICIAL_ROOT_84.

Table 31. Future noise and an explanatory saved case

| Fixed checkpoint | Primary objective | Cost-weighted objective | Primary minus comparator |
|---|---:|---:|---:|
| 17 | 17.065339855 | 17.061544615 | +0.003795240 |
| 43 | 17.080768238 | 17.086756390 | −0.005988152 |
| 97 | 17.099909413 | 17.110392404 | −0.010482991 |

The root-mean difference is −0.004225301, with improvement at two checkpoints and deterioration at the third. This is an observed example of avoiding an unhelpful query path. It does not reveal why the model made that choice: the saved bank retains feature vectors and plans but not the raw seven-day histories or predicted routing costs. Only the first 20 of the 36 saved features enter the primary. The post hoc selection rule, missing raw detail, and lack of an individual-root interval are part of the case's interpretation. [65]; [11].

## 9.10 Development lessons and measured implementation performance

The development history progressively strengthened the comparison. Early versions used repeatedly exposed historical panels; new futures on those supports were not independent confirmation. Recovery and hash matching of the original calibration CSV in v0.10 enabled fresh simulator roots. Later work tested direct versus conditional targets, expanded prequery features, pooled costs, abstention, geometry, and budget allocation. The v0.11/v0.12 studies stopped at development, and v0.13-v0.15 did not execute confirmation after failing earlier requirements. These are distinct from the fully executed v0.16 confirmation failure. Across this history, correcting targets or adding capacity did not consistently produce observable policy value. [50]; [19] §§8.5-8.7.

There are nevertheless concrete engineering results. The original compiled local controller kernel reported normal p50/p95/p99 latency of 3.6/11.6/27.4 microseconds over 9,663 replans and stress latency of 3.3/10.5/33.0 microseconds over 8,954 replans, from 48 days per environment. These are local-kernel measurements without a speedup comparator. They exclude network, physical response, and external public solvers. [7] p.25; [49] OTW-19.

In v0.13, an adapter removed calculations for unused checkpoint heads and preserved all 27,648 development choices exactly. Timing included input/action inference, gating, and the selected policy on four specified roots, three checkpoints, six conditions, and two alternating orders. Median times were 4.458 ms for no-query, 18.108 ms for teacher, 21.549 ms for cost-weighted querying, and 18.080 ms for three-cost Ridge. Shared-host load differed between the original and adapter timing periods, so their ratio cannot be assigned entirely to the optimization. [67] §6.

A separate reachable-leaf bound preserved policy identity in 144 comparisons but achieved zero early stops and zero mean tree-row savings. It raised median runtime from 18.158 to 55.946 ms and was not adopted. Conversely, the earlier cheap stage-zero gate verified zero query-model rows when it stopped. These findings concern different mechanisms. Purchased views, regression rows, checkpoint heads, update blocks, selected futures, generated futures, and wall time remain separate resource measures. [67] §6; [19] §8.6.

## 9.11 Supported conclusions

TwinResolve supports bounded positive claims for measured current forecasting, censored latent-current estimation, and a small daily exchange improvement under its own energy and tail requirements. Stronger comparisons also show that physical scheduling can outperform a more elaborate learned controller, that an elementary direction rule can improve a field residual model at one site, and that forecast improvements can worsen downstream control. [7] pp.7, 16, 23-25; [49].

TwinResolve-ValueRoute contributes an explicit query-before-information contract, signed adaptation and allocation accounting, exact finite-budget assignment, and a reproducible comparison of observation-dependent routers. Its latest six-arm experiment does not establish a replacement for the strong constant policies. The remaining scientific distinction is between information genuinely predictive of conditional query value and uncertainty in estimating that value from finite futures. Resolving it requires new independent evidence, including separation of allocation pilots from fitting targets and measured acquisition costs if operational value is claimed. The current fixed-checkpoint, single-price, single-penalty simulation cannot answer those broader questions. [66]; [11]; [19] §8.8.

# 10 Cross project findings and quantitative achievements {#chapter-10}

## 10.1 What improved and what those improvements establish

The completed studies show that useful improvements can arise from better information, explicit physical structure, targeted correction, and selective computation. They also show why the source of an improvement must be identified. A temporal segmentation input can help even when a particular residual architecture adds little beyond a direct predictor. A physical intervention can improve effect accuracy while an output control explains much of the gain. A forecast can improve while the resulting action policy fails its safety or value requirement. The project supplies evidence for each of these distinctions. [1, 49, 2]

The strongest positive statements remain attached to their original endpoint. The v0.02 PrePlan point-prediction result supports lower ADE on its 256 synthetic scenarios. The v0.07 segmentation comparison supports the value of temporal information under a controlled source distribution. The v0.10 appearance repair supports the effectiveness of a strong simple comparator. The v0.11 segmentation result supports conditional recovery by retaining the original mask in periodic cases that defeated repair. The v0.11 physical intervention result supports a specific checkpoint and command under its recorded controls. None of these statements requires a claim that every later learned selector improved. [1, 60, 61, 62, 56]

The original reports add complementary evidence. Field charging predictions benefited from physical residuals in the reported cohorts; additional sensing changed what could be inferred from selected observations; censoring-aware reconstruction substantially affected the apparent quality of session forecasts; and restricted daily schedule exchange passed its own recorded requirements. Their independent units, comparators, information assumptions, and objective units differ from the latest synthetic branches. They remain separate findings in the full claim index. [6, 7, 49]

## 10.2 Strong comparators change the conclusion

A candidate-versus-original comparison asks whether an intervention has value relative to doing nothing. A candidate-versus-strong-control comparison asks whether the new method is needed to obtain that value. The research suite repeatedly finds that the answers differ. In the latest Physical Output study, the selected natural-distribution transition policy reduces response error against the original predictor, yet the older v0.12 policy achieves lower response error on the same confirmation cohort. The difference is therefore not explained away by comparing different data. [52]

The native representation study similarly separates targeted learning from global shrinkage and a simple observation-based guard. The v0.13 effect improvement remains measurable, but its invariance bound fails. In v0.16, improving average effect accuracy does not eliminate the large-command null distortion. These comparisons prevent a purely representational explanation from being accepted when a simpler output or control policy is competitive. [53, 58]

MAPSCALE illustrates a different comparison problem. The latest additional-candidate policy improves mean F1 against the original mask, the union candidate, and the established 19-feature selector on the eight ID conditions. Large losses on clean OOD conditions nevertheless defeat the full rule. The follow-up's fallback removes those OOD losses by reproducing the original output there, but damages legacy conditions and fails to establish the required improvement over the stronger selector. These are different failure mechanisms in separately generated cohorts. [63, 64]

Table 32. Interpretation of the latest candidate comparisons

| Branch | Positive observation | Comparison or protection that prevents replacement |
|---|---|---|
| Representation | Learned guarding improves mean effect error versus matched output | The 0.1 A null protection bound fails; some effective shrinkage choices lose effect accuracy |
| Output | Response and MSE improve relative to the original predictor | The stronger v0.12 response comparator wins, and the selected candidate fails its earlier calibration rule |
| MAPSCALE main | ID F1 improves relative to all named main comparators | Two clean OOD conditions lose substantially |
| PrePlan | Eleven safe opportunities are captured across three replicas | Two new unsafe choices, no gain in one replica, and inadequate headroom prevent acceptance |
| TwinResolve | Some individual scenarios benefit from selective information use | All six learned policies have higher mean confirmation cost than the strong fixed information policy |

The separate MAPSCALE follow-up also fails. The table is a comparison of logical findings, not a common effect-size scale. [3, 11]

## 10.3 Opportunity does not equal learnable improvement

An oracle comparison can show that some candidate action would have been better if its true outcome were known. That establishes opportunity within the finite menu. It does not show that the allowed observation features identify which action is better. PrePlan makes this distinction concrete: most safe opportunities are reachable by the permitted adjacent action, but the learned score captures only a small fraction and sometimes crosses into unsafe behavior. The action menu therefore explains only part of the missed gain. [59, 48]

TwinResolve provides an analogous example. Multiple information policies are evaluated under shared futures, but estimates of their small differences vary with sampled futures. The split-future agreement rate is 221/288 checkpoint-scenario decisions, or 76.736%. The independent scenario count remains 96. The result measures decision instability under the saved construction; it does not prove that every disagreement is irreducible uncertainty. Insufficient pre-query features, a weak regression model, an inappropriate loss target, and finite-future estimation noise remain possible explanations that require separate tests. [59, 66]

The physical work makes an even stronger logical distinction. When two latent states yield identical allowed observations and different intervention responses, no deterministic predictor of those observations can uniquely recover both responses without additional assumptions or information. A larger model cannot remove this observational ambiguity by itself. The empirical question is then whether a sensor, a longer history, or a different intervention contract provides the missing information. [6]

## 10.4 Average gain and rare harm require separate accounting

The Output event analysis distinguishes existing large errors that remain, errors that are avoided, and newly introduced large errors. The latest selected candidate changes the original tail count from 287 to 284 among 8,000 scenarios: four events are avoided and one is introduced. A lower total count does not imply zero added harm. Nor does the confirmation result erase a failed calibration-stage condition under a different recorded event rule. [52]

The native null analysis uses a maximum over specified cell and command means. It must not be described as the largest error in the entire dataset. Conversely, a mean of within-scenario maxima is sensitive to a different aspect of the distribution. Keeping both descriptions prevents an average protection statistic from being mistaken for a worst-case guarantee. [58, 11]

PrePlan's progress calculation includes the distance traveled by unsafe upgrades. Its positive mean therefore requires a separate safety interpretation. The saved failure case in Chapter 8 demonstrates why a favorable average and a plausible score threshold do not establish a safe decision. These are reasons to preserve multiple endpoints, not reasons to replace them with a single unrecorded utility function.

## 10.5 Implementation efficiency and its measurement boundary

The clearest measured speed result is the v0.10 MAPSCALE implementation that computes candidate outputs only when the selector needs them. On the recorded 10-root, four-condition, three-repeat timing experiment, case-median processing time fell from 41.0543 to 13.1083 ms for the original selection configuration, a reduction of approximately 68.1%. Average direct calls fell from five to 1.25. All 720 replay masks matched their stored outputs. The timing excludes data preparation, file input/output, and acquisition of external reference information. [61]

Aggregation changes the reported ratio. Averaging within each root and then taking the median gives 43.1762 to 20.2401 ms. The repair selection configuration gives case medians of 41.1261 to 29.7509 ms and reduces average direct calls from five to 2.5. These alternatives are retained rather than choosing the largest reduction without defining how it was calculated. [61]

The v0.11 segmentation routing times improved sharply in some periodic stress and holdout conditions, but that policy can choose a different output. Those timing differences are not the same type of result as skipping computation while preserving every decision. TwinResolve's requested-head adapter preserved 27,648 decisions and the recorded branch, action, and resource choices. Shared processor load prevents a controlled wall-time speedup claim from that comparison. Its separate early-stopping trial saved zero rows in 144 decisions and increased the recorded median time from 18.158 to 55.946 ms. [62, 67]

![Execution measurements with separate scopes](figures/F13.png){width=6.85in}

Figure 11. Left: MAPSCALE v0.10 medians across the saved 120 timing cases per implementation, using 10 test roots, four conditions, and three rotated-order repeats. These are case medians, not medians after averaging within root. Observed feature preparation, matching, required model execution and selection are included; data generation, file I/O and external reference acquisition are excluded. Original lazy is faster than repair lazy, so comparison with original eager alone would overstate the repair's efficiency. Right: a separate Twin v0.13 reachable-leaf-bound audit, with 144 comparisons on four roots. Median runtime rises from 18.158 to 55.946 ms with zero early stops that save tree evaluation and zero mean saved tree rows. Fourteen certified stop outcomes do not mean fourteen early computational exits. Both panels are descriptive shared-host CPU measurements, with different workloads and no plotted uncertainty interval or cross-project speedup. [61, 67]


A common input-size analysis of time and memory complexity has not been completed across all algorithms. Peak memory, throughput, full fitting cost, and scaling curves are also incomplete. The report therefore presents measured timing scopes, model dimensions, and call counts separately from unmeasured complexity or deployment capacity.

# 11 Implementation reproducibility and portability {#chapter-11}

## 11.1 Implemented system

The repository contains experiment modules, fixed protocols, result files, model artifacts, source provenance, and evidence-verification tools. Each experiment reconstructs inherited components, defines permitted observations and targets, applies stage-specific selection rules, and saves the quantities needed for evaluation. The code supports scientific execution and inspection rather than a production API. [68, 69]

The current implementation uses standard numerical and estimation libraries together with project-specific generators, feature construction, correction rules, policy menus, loss calculations, and audits. The distinction is practical: scikit-learn fits the histogram gradient boosting and Ridge estimators, while the project defines what each row means, which targets are legal, how policies are selected, and how their consequences are measured. Original sequence and segmentation models are inherited research components rather than newly trained v0.16 backbones. [12, 11]

Table 33. Recorded execution environment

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

These are recorded study versions, not recommendations to install the latest release of each dependency. Thread and worker settings affect resource use but do not change the intended independent evaluation unit. Exact fitted settings and seeds appear in Appendix C. [70, 21]

The experiment records do not provide a uniform hardware, utilization, peak-memory, and energy profile for every historical run. An available host configuration or the existence of a GPU is not evidence that a particular experiment used it. Hardware-dependent throughput and scaling claims remain limited to the measurements explicitly recorded.

## 11.2 Interfaces and defensive implementation

The restoration interface accepts a parent directory containing the original archives. It locates each required name uniquely, verifies its expected SHA-256, and reconstructs inherited sources and models. The full runner accepts an output directory that is new or empty, reducing the risk of mixing different experiment runs. Stage failures are logged under that run directory. [71, 69]

The evidence verifier checks complete manifest coverage and rejects missing, changed, or unlisted study files. JSON parsing rejects duplicate keys and non-finite constants. NPZ files are read with pickle disabled. Python syntax is checked without executing the experiment sources. Numerical auditing occurs on a temporary copy, followed by a check that the original study is unchanged. These safeguards protect the integrity of research evidence; they do not constitute an online service's full error-recovery or security design. [22, 72]

The native TwinResolve library imposes an additional environment constraint. A copied source tree alone is insufficient if the required binary and its execution environment cannot be loaded. The portability work therefore checks imports and library loading in addition to archive identity. Exact binary replacement, recompilation, and cross-platform equivalence require their own validation.

## 11.3 Reproduction operations

The repository distinguishes three operations. First, packaged-file verification checks identity against the study manifest using Python 3.11 or later and the standard library. Second, the saved-data audit recomputes recorded metrics and checks from saved decisions and predictions with a lightweight numerical environment. Third, complete regeneration restores original dependencies, fits and evaluates the branches, and compares new results with the packaged study. Completing an earlier operation does not imply completion of the later operations. [21]

Table 34. Verification evidence and practical limits

| Operation | Recorded result | What it establishes |
|---|---|---|
| Packaged identity check | Manifest coverage and file checks | The checked files match their declared artifact identities |
| Saved-data audit | 223 checks passed | Recorded arrays satisfy the implemented metric, decision, seed, and allocation checks |
| Inherited baseline verification | Recorded historical receipt | The specified earlier baseline checks completed in that run |
| Complete replay comparison | 11 JSON files, 327 array files, 2,631 arrays without mismatches | Selected results matched across recorded runs of the same implementation |
| Same-host new-path restoration | Dependency members, imports, native loading, and saved audit verified | Archived dependencies and the environment were restored in a fresh Linux location |
| Second physical computer full run | Not performed | Portability beyond the verified host remains to be demonstrated |
| Independent implementation or field replication | Not established | Generalization and external reproducibility remain separate work |

Sources: recorded audit, replay, CI documentation, and restoration receipt. The latest CI recomputes the saved audit; it does not run full model fitting or simulation regeneration. [13, 14, 72, 15]

![Verification operations and their limits](figures/F10.png){width=6.85in}

Figure 12. Identity checks, saved-data recomputation, recorded full replay, and restoration are distinct operations. The diagram does not imply that one operation establishes independent reproduction or field validity. [72, 13, 14, 15]


## 11.4 Dependency closure and transfer record

Complete regeneration requires 15 original dependency archives. The archival collection contains those dependencies plus the latest source archive, giving 16 original ZIP files. The latest study repository alone does not contain this entire dependency closure. The expected archive identities are recorded in the fixed input manifest and in the portable collection. [73, 21, 15]

The verified portable payload was stored under E:\WorldMechanics\portable. It contains 3,922,722,816 bytes, with SHA-256 f3419e0970feffd52f7691deba81e2a0a7702c0292687cc02603915005f6f0dd. The dependency restoration checked 8,103 files totaling 3,617,522,552 bytes, with zero mismatches. The complete 16-archive collection contains 8,610 members, including 507 members of the latest source archive. The restoration record also includes six native-library loads and the 223-check saved-data audit. [74, 75, 15]

The restoration completed on 30 November 2026 at 13:07:58 Eastern time in a new Linux location on the existing physical computer. It is evidence of archive availability and successful reconstruction under that host, not evidence of a full independent run on a second computer. The precise archive inventory, environment metadata, and receipts are retained in the report's supporting package.

## 11.5 Provenance and corrected results

The report's scientific baseline is commit f0eaa04089cb1f30ee281dfe84165861cd914af7 and release tag v0.16.0. Source references use immutable paths where available. Original reports are identified by file hash, title, and page or section. New report figures retain their extraction data and source mapping. The complete claim index distinguishes original report values from current result JSON and saved-array calculations. [20, 2, 49]

A known example of source reconciliation is the v0.15 physical baseline. Earlier prose reported absolute counterfactual error 2.015828 A and a scenario-maximum null statistic 0.086775 A. The saved-data recalculation supports 2.033047726495206 A and 0.07241218106616065 A. The corrected values are used where that baseline is discussed, while the prior values remain in the correction history. A difference caused by a new cohort is treated as a separate experiment rather than automatically called a correction. [51, 19]

Reproducing tables requires the same unit definitions, grouping, and contrasts as well as the same files. Appendix F gives executable commands and an ordered verification procedure. The source and artifact identifiers remain exact there even when a clearer technical term is used in the explanatory text.

# 12 Interpretation limitations and verification status {#chapter-12}

## 12.1 Status against the objectives

Table 35. Objectives and demonstrated status

| Objective | Evidence that is available | Current status |
|---|---|---|
| Improve useful predictions | Original field comparisons and several controlled point-prediction and segmentation gains | Demonstrated for specified cohorts and comparators |
| Recover intended intervention effects | Original and extended internal-intervention tests with increasingly strong controls | Conditional evidence; unique mechanism and general invariance not established |
| Select safe and useful actions | Original restricted control results; latest planning and information-policy evaluations | Some original objectives passed; latest PrePlan and Twin replacement objectives failed |
| Improve selective correction without required harms | Same-cohort output and segmentation comparisons with protection metrics | Local improvements observed; latest full acceptance rules not satisfied |
| Preserve research identities and enable reruns | Fixed source, saved artifacts, auditing, full-replay record, restoration receipts | Implemented and verified within the recorded execution scope |
| Demonstrate field deployment and external reproduction | No qualifying current record | Unverified |

This status table connects goals to evidence. It does not label implementation completion as performance success or label a failed candidate as an unimplemented method. The latest models exist and were evaluated; their full replacement decisions are negative. [3, 11, 21]

## 12.2 Observed causes and plausible explanations

Several explanations are directly supported by controlled comparisons. The physical model's observation-equivalent examples establish ambiguity under the specified observation contract. The output-correction results demonstrate that average accuracy and tail transitions can move differently. The MAPSCALE follow-up demonstrates that preserving raw OOD outputs can coexist with harm to legacy conditions. The no-row-savings early-stopping result demonstrates that its recorded extra checks did not reduce the intended work. [6, 52, 64, 67]

Other explanations remain hypotheses. PrePlan's low safe capture may reflect insufficient ranking signal, the target definition, feature representation, or the chosen threshold rule. TwinResolve's positive oracle opportunity and unstable sampled choices suggest a signal-to-noise problem, but they do not identify a single cause. Physical null outliers may call for better observed proxies or different intervention constraints; the current guard's failure does not prove that a larger model or a new sensor will solve the problem. The roadmap separates these hypotheses into experiments. [59, 11]

Post hoc conditioning needs particular care. Splitting saved Twin decisions by the action chosen can describe where the observed cost increase accumulated. It cannot estimate the causal effect of forcing those actions in a new population because the policy selected the groups. The illustrative beneficial scenario also does not reverse the whole-cohort adverse mean. Similar selection limits apply when inspecting only large native errors or the most informative planning boundary examples.

## 12.3 Data and statistical limits

The original field evidence is more directly connected to observed charging behavior than the synthetic extensions, but it still depends on the recorded preprocessing, device exposure, cohort selection, and labels. Complete raw-data quality audits were not newly performed for every original experiment. The small original MAPSCALE development set and five-scene pedestrian analysis warrant especially narrow generalization. [18]

Synthetic confirmation samples are new relative to their registered historical roots, but they come from a fixed generator with inherited checkpoints and model families. Confidence bounds characterize sampling variation under that construction. They do not include every uncertainty about simulator realism, earlier model selection, different checkpoints, or changed operating conditions. The project-wide sequence of exploratory decisions is broader than any single adjusted family in the stored results. [4, 11]

Zero observed harmful events would still be a finite-sample statement. In the current planning results, newly unsafe events are nonzero, making even that empirical zero unavailable. In Output, the total tail count decreases while one harmful transition remains. In Representation, the null-cell bound is an average-based family statistic. These details prevent a population-level or worst-case safety guarantee from being inferred from a favorable aggregate.

## 12.4 Theoretical and implementation limits

The project uses established ideas in causal intervention, calibration, constrained correction, and information value. Theory must be attached to its assumptions and implementation. An orthogonal projection has the algebraic properties derived under its orthonormality condition, but that property alone does not guarantee physical invariance or causal identification. A bootstrap confidence bound is an empirical inferential procedure, not a formal certificate for all future inputs. The related literature does not supply an unimplemented guarantee. [24, 25, 27, 26]

The current source is designed for controlled research. An operational integration would require an explicit input schema, time semantics, missing-data behavior, error handling, latency budget, monitored resource cost, and an interface to the real decision system. None is inferred from the presence of a runnable experiment or a Linux shared library. The data and model licenses of inherited materials also need to be checked for the intended distribution and use. [21, 32]

## 12.5 Incomplete source and analysis items

Some original Physical interval descriptions need additional source-method detail before assigning a confidence level or resampling family. Several large Twin forecast summaries lack the complete comparator, sample, split, or interval information needed for a headline claim. The historical P77 result still lacks a current reconstruction of its source, checkpoint, exposure history, and official evaluation. [18]

The raw histories needed to draw an exact input scene are not always retained in the latest NPZ files. The report uses the saved features, decisions, margins, and losses and discloses that boundary in its cases. It does not fabricate a trajectory or seven-day history from a short summary. Common complexity analysis, peak memory, uniform timing, and a second-computer full rerun remain open. These gaps are itemized in Appendix G and mapped to their affected conclusions.

# 13 Research and engineering roadmap {#chapter-13}

## 13.1 Resolve evidence questions before expanding claims

The first priority is to resolve source questions that can change a reported conclusion without requiring a new algorithm. That includes reconstructing original comparison conditions, identifying interval procedures, auditing raw-data cohorts, recovering the historical motion-data pipeline, and confirming the use conditions of inherited data and models. Where the source cannot be recovered, the result should remain explicitly reported rather than reproduced. [49, 32]

Existing confirmation results can support diagnosis, but once used to change a model or threshold they become development evidence for that change. A subsequent claim requires new confirmation scenarios and a frozen comparison plan. This rule applies equally to a small fallback adjustment and a completely new architecture.

## 13.2 Improve safe action selection

For PrePlan, the next experiment should separate candidate reachability, score ranking, and threshold calibration. At matched numbers of changed actions, compare the learned score with the simple margin rule and the existing Boundary policy. Record safe capture, newly unsafe choices, progress, and changed-support headroom for each replica. Boundary-focused training or a new target is a hypothesis to be tested, not an assumed improvement.

An informative ablation changes one element at a time: the feature set, the score target, or the threshold procedure. If a richer score increases opportunity capture but creates more new unsafe decisions, the result is a tradeoff rather than a completed fix. The independent confirmation sample and risk tolerance must be chosen before evaluating the revised policy.

## 13.3 Preserve segmentation performance across conditions

MAPSCALE needs to model the loss of abandoning a useful repair as well as the loss of applying a harmful repair. A revised selector should compare the original mask, strong simple repair, established selector, union, and additional candidates under the same information and selection budget. Its evaluation must include the legacy, ID, and OOD conditions that the current main and follow-up policies trade against one another.

The source of failure should be tested through action-specific loss targets, condition-blind features, and candidate-menu ablations. Repeated threshold tuning on the current OOD failures would make those failures part of development. A fresh set of shifted conditions and new independent roots is needed to assess whether the revised rule generalizes.

## 13.4 Protect physical interventions and output correction

For Representation, the useful starting point is the demonstrated 24 A effect benefit and the unprotected 32 A null tail. A targeted study should compare the fixed hybrid, learned and simple guards, global shrinkage, and matched output control across additional checkpoints. It should distinguish average null distortion, cell-wise protection, and within-scenario extremes. A decrease in null distortion that increases effect error remains a measured tradeoff.

For Output, the strong v0.12 comparator should be part of the primary design rather than a late secondary check. The experiment should compare natural and enriched fitting under matched generation and selection budgets, preserve the separation of response and factual objectives, and evaluate newly harmful and avoided tail events. Because benefit targets currently mix amperes and squared amperes across groups, a revised target design should test whether a more consistent objective helps. Any new normalization or utility weights must be specified as a new design choice.

## 13.5 Establish learnable information value

TwinResolve should first test whether the pre-query features can distinguish meaningful policy differences. One experiment can use independent pilot futures for allocation and fitting futures for target estimation, removing their present reuse. Another can vary the number of independent roots and future draws under the same actual generation budget rather than only the same selected-sample count. Learning curves should report policy cost, action stability, purchased information, and computation separately.

New features should be motivated by information that could actually be observed before purchase. An oracle that uses future outcomes is a diagnostic upper bound within its candidate menu. It cannot serve as an executable comparison without disclosing that information advantage. If more reliable targets still leave little predictable policy advantage, redesigning the available information may be more useful than increasing model capacity.

## 13.6 Validate operational and resource assumptions

Field extensions should start with a frozen offline evaluation and an explicit mapping from synthetic assumptions to real inputs. New chargers, time periods, sites, image contexts, and trajectory scenes address different forms of generalization. A single combined score would make it difficult to detect which shift caused a failure. Official benchmark adapters, where used, need their own preprocessing, version, and eligibility checks.

Systems work should measure generation, fitting, feature construction, prediction, information purchase, and file handling separately. Controlled repeated timing needs fixed hardware, thread counts, warm-up, input sizes, and load conditions. Peak memory and throughput should accompany latency. A complete complexity table should state which quantities scale with scenarios, actions, candidates, checkpoints, and futures. Those measurements can then determine whether a proposed optimization preserves outputs or changes the decision policy.

Finally, the archived package should be restored on a second physical Linux-compatible computer and used for a complete regeneration. The comparison should retain environment records and diagnose any difference in random generation, library behavior, native binaries, or numeric tolerances. This would extend the existing same-host restoration evidence without calling it independent scientific validation by itself.

Table 36. Proposed work and the decision it would support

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

# 14 Conclusions {#chapter-14}

The project establishes a research framework for evaluating whether an observation-based intervention is useful beyond a strong fixed alternative. Its four original lineages contribute physical prediction and observability analysis, segmentation repair, uncertainty-aware trajectory decisions, and information acquisition for charging control. The extensions implement these ideas with explicit observation contracts, scenario-level paired comparisons, protection requirements, preserved artifacts, and executable checks.

The prediction objective has been achieved in several specified comparisons, including original field studies and controlled trajectory and segmentation experiments. The intervention objective has conditional support under particular models, commands, and comparators, while unique causal interpretation and broad invariance remain unestablished. The decision objective has positive evidence in some original restricted-control studies, but the latest PrePlan and TwinResolve candidates do not meet their replacement requirements. Selective output and segmentation correction show local improvements while failing stronger-comparator or protection conditions.

The latest five main branches and the separate MAPSCALE follow-up therefore retain their existing baselines under the recorded rules. This conclusion is compatible with the earlier positive results because those results answer narrower questions with their own cohorts and objectives. The project should be represented through those conditional achievements and the implemented research capabilities, with the unsuccessful conditions preserved as evidence about where further development is needed.

Reproduction support is substantial within its measured scope: source and data identities, saved-result auditing, a recorded complete replay, and a verified restoration of archived dependencies are available. External scientific reproduction, a second physical computer's full regeneration, and operational field performance remain distinct next steps. The most useful continuation is to resolve missing evidence, identify which pre-decision signals carry actionable value, and test revised policies on new confirmation data with accuracy, risk, and resource cost specified together.

# References {#references}

Project repository sources below refer to the frozen v0.16.0 baseline, commit f0eaa04089cb1f30ee281dfe84165861cd914af7. Original reports retain their own dates, titles and identifiers, including the previous project name WorldMechanics. Companion-file paths refer to the report package; external links identify the original publication or official source. Access review date: 30 November 2026.

[1] WorldMechanics historical performance claim ledger. Companion file `supporting/evidence/historical_claims.json`.

[2] WorldMechanics v0.16 quantitative claim ledger. Companion file `supporting/evidence/claim_ledger.json`.

[3] [WorldMechanics v0.16 results and decisions](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/docs/RESULTS.md). File `docs/RESULTS.md`.

[4] [WorldMechanics v0.16 primary experiment protocol](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/PROTOCOL.md). File `study/PROTOCOL.md`.

[5] [MAPSCALE follow-up protocol](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/MAPSCALE_FOLLOWUP_PROTOCOL.md). File `study/MAPSCALE_FOLLOWUP_PROTOCOL.md`.

[6] Physical-Causal Interpretability Interim Technical Report audited English edition. Companion file `supporting/archived_sources.md`.

[7] TwinResolve Final Technical Report. Companion file `supporting/archived_sources.md`.

[8] MAPSCALE Segmentation Refinement Interim Technical Report. Companion file `supporting/archived_sources.md`.

[9] PrePlan-RiskFM Interim Research Report. Companion file `supporting/archived_sources.md`.

[10] [WorldMechanics initial development plan](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/history/v01/DEVELOPMENT_PLAN_KO.md). File `study/history/v01/DEVELOPMENT_PLAN_KO.md`.

[11] WorldMechanics implementation and evaluation contracts. Companion file `supporting/evidence/latest_contracts.json`.

[12] WorldMechanics fitted estimator inventory. Companion file `supporting/evidence/model_inventory.json`.

[13] [WorldMechanics v0.16 saved-data audit receipt](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/results/v16_audit.json). File `study/results/v16_audit.json`.

[14] [Recorded complete replay comparison](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/results/full_replay.json). File `study/results/full_replay.json`.

[15] Portable dependency restoration verification receipt. Companion file `supporting/portable/receipts/RESTORE_VERIFICATION.json`.

[16] [Physical Representation v0.16 implementation](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/code/native.py). File `study/code/native.py`.

[17] [Physical Output v0.16 implementation](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/code/output.py). File `study/code/output.py`.

[18] Original-project design and evidence synthesis. Companion file `supporting/evidence/original_design_register.json`.

[19] WorldMechanics integrated knowledge dossier. Companion file `supporting/archived_sources.md`.

[20] [WorldMechanics source provenance](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/docs/PROVENANCE.md). File `docs/PROVENANCE.md`.

[21] [WorldMechanics reproduction instructions](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/docs/REPRODUCIBILITY.md). File `docs/REPRODUCIBILITY.md`.

[22] [Packaged evidence verifier](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/tools/verify_evidence.py). File `tools/verify_evidence.py`.

[23] [TwinResolve v0.16 implementation](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/code/twin.py). File `study/code/twin.py`.

[24] [Inducing Causal Structure for Interpretable Neural Networks](https://proceedings.mlr.press/v162/geiger22a.html). Atticus Geiger, Zhengxuan Wu, Hanson Lu, Josh Rozner, Elisa Kreiss, Thomas Icard, Noah Goodman, Christopher Potts. ICML; PMLR 162:7324-7338.

[25] [Finding Alignments Between Interpretable Causal Variables and Distributed Neural Representations](https://proceedings.mlr.press/v236/geiger24a.html). Atticus Geiger, Zhengxuan Wu, Christopher Potts, Thomas Icard, Noah Goodman. CLeaR; PMLR 236:160-187.

[26] [On the Identifiability of Causal Abstractions](https://proceedings.mlr.press/v258/li25g.html). Xiusi Li, Sekou-Oumar Kaba, Siamak Ravanbakhsh. AISTATS; PMLR 258:3241-3249.

[27] [Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control](https://arxiv.org/abs/2110.01052). Anastasios N. Angelopoulos, Stephen Bates, Emmanuel J. Candes, Michael I. Jordan, Lihua Lei. arXiv:2110.01052; v5 2022-09-29.

[28] [End-to-End Conformal Calibration for Optimization Under Uncertainty](https://arxiv.org/abs/2409.20534). Christopher Yeh, Nicolas Christianson, Alan Wu, Adam Wierman, Yisong Yue. Transactions on Machine Learning Research, December 2025.

[29] [Selecting Computations: Theory and Applications](https://arxiv.org/abs/1207.5879). Nicholas Hay, Stuart Russell, David Tolpin, Solomon Eyal Shimony. UAI 2012; arXiv:1207.5879.

[30] [Mastering Multiple-Expert Routing: Realizable H-Consistency and Strong Guarantees for Learning to Defer](https://proceedings.mlr.press/v267/mao25c.html). Anqi Mao, Mehryar Mohri, Yutao Zhong. ICML; PMLR 267:43035-43066.

[31] [TwinResolve simulation-allocation record](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/results/twin/allocation.json). File `study/results/twin/allocation.json`.

[32] Related-work and external-data review. Companion file `supporting/evidence/related_sources.json`.

[33] [ACN-Data: Analysis and Applications of an Open EV Charging Dataset / official data portal](https://ev.caltech.edu/dataset). Zachary J. Lee, Tongxin Li, Steven H. Low. 2019.

[34] [Register for the ACN Portal](https://ev.caltech.edu/register).

[35] [ACN-Sim: An Open-Source Simulator for Data-Driven Electric Vehicle Charging Research](https://authors.library.caltech.edu/records/s94ac-pr864). Zachary J. Lee, Sunash Sharma, Daniel Johansson, Steven H. Low. IEEE Transactions on Smart Grid 12(6):5113-5123; DOI 10.1109/TSG.2021.3103156.

[36] [ACN Portal / ACN-Sim source repository and BSD-3-Clause license](https://github.com/zach401/acnportal). 2019.

[37] [Electric Nation](https://connecteddata.nationalgrid.co.uk/dataset/electric-nation). 2021.

[38] [Data Explanation – Meter Value and Allocation Data](https://commercial.nationalgrid.co.uk/downloads/81670).

[39] [Open-source data set for characterizing the charging behavior of electric vehicles](https://zenodo.org/records/17866847). Sebastian Beichter, Marius Dettki, Maximilian Beichter, Johannes Galenzowski, Jan Martin Reckel, Janik Pinter, Alexander Stein, David Abel, Richard Jumar, Friedrich Wiegel, Simon Waczowicz, Ralf Mikut, Veit Hagenmeyer. 2026.

[40] [BIWI Walking Pedestrians dataset / ETH Computer Vision Lab datasets](https://vision.ee.ethz.ch/datsets.html). 2009.

[41] [Crowds Data / UCY Graphics portfolio](https://graphics.cs.ucy.ac.cy/portfolio). 2015.

[42] [Social-STGCNN: A Social Spatio-Temporal Graph Convolutional Neural Network for Human Trajectory Prediction](https://github.com/abduallahmohamed/Social-STGCNN). Abduallah Mohamed, Kun Qian, Mohamed Elhoseiny, Christian Claudel. CVPR 2020 code repository.

[43] [Waymo Dataset License Agreement for Non-Commercial Use](https://waymo.com/open/terms/). 2025.

[44] [Waymax: An Accelerated, Data-Driven Simulator for Large-Scale Autonomous Driving Research](https://waymo.com/research/waymax/). NeurIPS 2023, Datasets and Benchmarks.

[45] [Multi-Object Video (MOVi) datasets](https://github.com/google-research/kubric/blob/main/challenges/movi/README.md).

[46] [Argoverse 2](https://www.argoverse.org/av2.html).

[47] [MAPSCALE v0.16 implementation](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/code/mapscale.py). File `study/code/mapscale.py`.

[48] [PrePlan v0.16 implementation](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/code/preplan.py). File `study/code/preplan.py`.

[49] Original-project quantitative claim ledger and source identities. Companion file `supporting/evidence/supplemental_claims.json`.

[50] WorldMechanics version timeline v0.01 through v0.16. Companion file `supporting/evidence/version_timeline.json`.

[51] [Integrated inherited-baseline numerical verification](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/results/baseline_replay/INTEGRATED_QA.json). File `study/results/baseline_replay/INTEGRATED_QA.json`.

[52] [Physical Output v0.16 result file](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/results/output/results.json). File `study/results/output/results.json`.

[53] [WorldMechanics v0.13 PC](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/history/v13/physical_causal/RESULTS_KO.md). File `study/history/v13/physical_causal/RESULTS_KO.md`.

[54] [WorldMechanics v0.12 PC](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/history/v12/physical_causal/RESULTS_KO.md). File `study/history/v12/physical_causal/RESULTS_KO.md`.

[55] [WorldMechanics v0.08 PC](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/history/v08/physical_causal/RESULTS_KO.md). File `study/history/v08/physical_causal/RESULTS_KO.md`.

[56] [WorldMechanics v0.11 PC](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/history/v11/physical_causal/RESULTS_KO.md). File `study/history/v11/physical_causal/RESULTS_KO.md`.

[57] [WorldMechanics v0.14 PC](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/history/v14/physical_causal/RESULTS_KO.md). File `study/history/v14/physical_causal/RESULTS_KO.md`.

[58] [Physical Representation v0.16 result file](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/results/native/results.json). File `study/results/native/results.json`.

[59] [WorldMechanics saved-result diagnostics](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/results/diagnostics.json). File `study/results/diagnostics.json`.

[60] [WorldMechanics v0.07 MAP](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/history/v07/DEVELOPMENT_REVIEW_KO.md). File `study/history/v07/DEVELOPMENT_REVIEW_KO.md`.

[61] [WorldMechanics v0.10 MAP](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/history/v10/mapscale/RESULTS_KO.md). File `study/history/v10/mapscale/RESULTS_KO.md`.

[62] [WorldMechanics v0.11 MAP](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/history/v11/mapscale/RESULTS_KO.md). File `study/history/v11/mapscale/RESULTS_KO.md`.

[63] [MAPSCALE v0.16 main result file](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/results/mapscale/results.json). File `study/results/mapscale/results.json`.

[64] [MAPSCALE follow-up result file](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/results/map_guard/results.json). File `study/results/map_guard/results.json`.

[65] WorldMechanics stored illustrative cases and exact array locators. Companion file `supporting/evidence/latest_saved_cases.json`.

[66] [TwinResolve v0.16 confirmation results](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/results/twin/confirmation.json). File `study/results/twin/confirmation.json`.

[67] [WorldMechanics v0.13 TWIN](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/history/v13/twinresolve/RESULTS_KO.md). File `study/history/v13/twinresolve/RESULTS_KO.md`.

[68] [WorldMechanics repository overview](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/README.md). File `README.md`.

[69] [Full experiment regeneration runner](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/code/reproduce.py). File `study/code/reproduce.py`.

[70] [Recorded full experiment dependencies](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/requirements.txt). File `study/requirements.txt`.

[71] [Dependency restoration implementation](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/code/restore.py). File `study/code/restore.py`.

[72] [Evidence verification scope and continuous integration](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/docs/CI.md). File `docs/CI.md`.

[73] [Original dependency archive hash manifest](https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/f0eaa04089cb1f30ee281dfe84165861cd914af7/study/INPUT_SHA256.json). File `study/INPUT_SHA256.json`.

[74] Portable payload manifest. Companion file `supporting/portable/PAYLOAD_MANIFEST.json`.

[75] Original archive verification receipt. Companion file `supporting/portable/receipts/ARCHIVE_VERIFICATION.json`.

[76] [NGED Open Data Licence](https://commercial.nationalgrid.co.uk/open-data-licence). 2020.

[77] WorldMechanics release verification receipt. Companion file `supporting/release_verification.json`.

# Appendix A Implementation terminology {#appendix-a}

The explanatory chapters use the agreed project names and ordinary technical terms. This appendix maps those terms to exact saved keys so a reader can locate the evidence without treating implementation labels as scientific concepts. A policy key, a data-group key, an expert index, and a purchased-view index are different identifiers. [11]

Table 37. Appendix A Implementation terminology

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


# Appendix B Data and version lineage {#appendix-b}

The archive and report identities establish which materials support the analysis. A later version may reuse a generator, a fitted model, or historical fitting scenarios while generating new confirmation scenarios. Version order does not define a monotonic performance curve. [50, 20]


## B1 Original report identities

ORIG-PC: Physical_Causal_Interpretability_Interim_Technical_Report_EN_Audited.pdf  
Size 3,184,881 bytes  
SHA-256 `f61ac4771dd5853dc3ceef7aa9206f436a414a8172a3ddc4d4d93c9e4640d129`  
Source [6].

ORIG-TWIN: TwinResolve_Final_Technical_Report_EN(1).pdf  
Size 1,044,766 bytes  
SHA-256 `2542cc9cd8c9a0ebe04ed037f0984be967b3941242eac07377065f900d3ec301`  
Source [7].

ORIG-MAP: MAPSCALE_Interim_Technical_Report(5).pdf  
Size 75,132 bytes  
SHA-256 `fd297e9f671d1d6c712506e5cbbed9a93845fcf8c3af285892e247caf5e7af6a`  
Source [8].

ORIG-PRE: PrePlan_RiskFM_Interim_Research_Report_2026-10-22_KO.md  
Size 36,209 bytes  
SHA-256 `05676dc125c209702d09cfe00d677ca6a690838d1b99247b3e12559823c92241`  
Source [9].


## B2 Development record from v0.01 through v0.16

### v0.01 Evaluation interfaces and source recovery

Added NumPy evaluators for causal repair, budgeted charging decisions, temporal segmentation, and forecast-to-action evaluation. Preserved original checkpoints and previously reported results.

Software validation and source contracts were implemented; no new model training or independent confirmation was completed in this stage.

Evidence: `study/history/v01/README_KO.md`, `study/history/v01/DEVELOPMENT_PLAN_KO.md`, `study/history/v01/DECISION_CHANGES_KO.md`. [50]

### v0.02 First learned extensions

Replayed the native Transformer in NumPy; trained diagnostic acquisition and residual repair, budgeted Twin heads, temporal fusion, and history-only trajectory corrections.

Synthetic PrePlan point ADE improved 3.53% against quadratic history. Its coverage and downstream planning did not meet the intended evidence standard. The other three candidates did not beat the relevant strong controls.

Evidence: `study/history/v02/README_KO.md`. [50]

### v0.03 Align diagnostics with the decision target

Tested response-aligned internal ablation, query-effect decomposition, directional temporal-edit utility, and pairwise planning-margin contrasts.

Internal features predicted some physical errors and learned observation selection showed exploratory signals. All four projects lacked convincing superiority over their decisive simple controls.

Evidence: `study/history/v03/README_KO.md`, `study/history/v03/physical_causal/METHOD_KO.md`, `study/history/v03/twinresolve/METHOD_KO.md`. [50]

### v0.04 Match information, capacity, and policy comparisons

Added paired Physical objectives and alignment controls; separated temporal history and quality in MAPSCALE; tested cross-fitted query decisions; evaluated PSD covariance and policy guards.

Paired response improved over the matched MLP but missed protection and strong HGB criteria. MAPSCALE, TwinResolve, and PrePlan did not establish a replacement policy.

Evidence: `study/history/v04/README_KO.md`, `study/history/v04/DEVELOPMENT_REVIEW_KO.md`. [50]

### v0.05 Separate repair structure and available action headroom

Added bounded shared shifts, nonlinear and equal-threshold segmentation controls, root-excluded two-step queries, and conditional-tail planning correction.

Physical factual protection failed. MAPSCALE residual remained a bounded synthetic candidate; region work stopped at insufficient training headroom. Twin and PrePlan did not show the required distinctive benefit.

Evidence: `study/history/v05/README_KO.md`, `study/history/v05/DEVELOPMENT_REVIEW_KO.md`. [50]

### v0.06 Implement exact physical constraints and model interventions

Built exact source-law output projection and a 24-to-8-to-24 native adapter, direct/residual segmentation comparisons, full-root planning heads, and policy-aligned continuation targets.

Internal adapter learning was executed, but discovered alignment was not better than the factual control. Shape repair missed a factual guard. MAPSCALE favored a direct model in this source; the planning and query policies were retained.

Evidence: `study/history/v06/DEVELOPMENT_REVIEW_KO.md`, `study/history/v06/README_KO.md`. [50]

### v0.07 Isolate learning and protection effects

Ran shape-by-dual and alignment-objective-by-initialization controls; bounded physical correction; controlled histogram bins and duplicate rows; assessed planning weights and selected-path query calibration.

Joint correction improved mean errors but increased P99; no clear response advantage over simple radial correction. Direct segmentation beat residual by 0.043420 pp at locked thresholds, while temporal versus current-only benefit was 1.500931 pp. Region learners stopped for insufficient action headroom.

Evidence: `study/history/v07/DEVELOPMENT_REVIEW_KO.md`, `study/history/v07/README_KO.md`. [50]

### v0.08 Add explicit tail and action-feasibility checks

Confirmed frozen Physical corrections on fresh roots with a paired 7 A root-tail endpoint; tested action-coupled segmentation regions and alignment/appearance factorials; assessed planning calibration weighting and signed query returns.

Physical mean gains survived but the combined tail gate failed. MAPSCALE learned selection lost to simple fallback. PrePlan did not advance. Twin comparisons used historical panels and were inconclusive.

Evidence: `study/history/v08/physical_causal/RESULTS_KO.md`, `study/history/v08/mapscale/RESULTS_KO.md`, `study/history/v08/preplan/RESULTS_KO.md`, `study/history/v08/twinresolve/RESULTS_KO.md`. [50]

### v0.09 Improve controlled selection mechanisms

Profiled native intervention directions, combined invariant segmentation features with centered utility, made planning weights tie-aware with shrinkage, and learned a first-query gate.

Factual native passed the specified pilot method comparison; IIT did not. MAPSCALE gained 0.156575 pp over simple fallback on 80 fresh test roots, conditional on the four-condition mixture. PrePlan and Twin retained their baselines.

Evidence: `study/history/v09/physical_causal/RESULTS_KO.md`, `study/history/v09/mapscale/RESULTS_KO.md`, `study/history/v09/preplan/RESULTS_KO.md`, `study/history/v09/twinresolve/RESULTS_KO.md`. [50]

### v0.10 Strengthen controls and restore fresh Twin simulation

Matched native intervention strength more closely, formalized photometric-repair fallback, tested finite planning-group perturbations, and recovered the exact 512-row Twin calibration CSV and simulator source.

Profiled direction superiority did not persist under stronger strength-only controls. Photometric fallback improved F1 0.464794 pp versus original fallback on the same test data. PrePlan development gains reversed in confirmation. Twin gained new simulation roots but no candidate passed its required policy gates.

Evidence: `study/history/v10/physical_causal/RESULTS_KO.md`, `study/history/v10/mapscale/RESULTS_KO.md`, `study/history/v10/preplan/RESULTS_KO.md`, `study/history/v10/twinresolve/RESULTS_KO.md`. [50]

### v0.11 Freeze candidates before independent confirmation

Used root-aware physical risk learning and a single selected native checkpoint; added raw/repair routing with 19 observable features; tested decision-focused planning heads and observable query-policy value.

MAPSCALE passed its defined research gate with 22.589196 to 24.302772 pp stress recovery. Selected factual checkpoint97 passed six native research endpoints. Physical external failed its tail criterion; PrePlan and Twin did not advance.

Evidence: `study/history/v11/docs/Implementation_and_Results_KO.md`, `study/history/v11/mapscale/RESULTS_KO.md`, `study/history/v11/physical_causal/RESULTS_KO.md`. [50]

### v0.12 Challenge previous gains with stronger comparators

Crossed physical parameters/history/noise and matched output interpolation; used raw-centered constrained correction; tested brightness-invariant segmentation routing; matched planning parameterization and query targets.

No new candidate satisfied every replacement condition. Native weighted intervention did not meet the required adjusted upper-bound superiority versus output interpolation. MAPSCALE brightness invariance did not guarantee preservation. Planning and Twin stopped after development failure.

Evidence: `study/history/v12/docs/WorldMechanics_v12_Implemented_and_Verified_KO.md`. [50]

### v0.13 Learn conditional actions and diagnose solver failures

Added 17/34-parameter native conditional heads and equal-input/output controls, raw/half/full correction choices, a 64-action repair union, final-ensemble planning heads, and query cost models.

Conditional rotation had a strong 16/24 A diagnostic effect signal but failed earlier stages and null protection. Expanded action menus did not reliably beat simpler controls. A Twin inference adapter preserved decisions while removing redundant checkpoint-head computation. All scientific baseline replacements remained unadopted.

Evidence: `study/history/v13/docs/WorldMechanics_v13_Implementation_and_Results_KO.md`. [50]

### v0.14 Target specific protection and decision failures

Added root-tail native penalties, local action-cost regression, deduplicated/raw-relative repair selection, matched boundary head training, and prequery geometry/bagging.

Native null distortion was reduced at the cost of effect accuracy, exposing a 24 A-specific benefit. Output response improved over v13 binary but did not pass absolute tail criteria. MAPSCALE, PrePlan, and Twin lacked simultaneous replacement evidence.

Evidence: `study/history/v14/docs/WorldMechanics_v14_Implementation_and_Results_KO.md`. [50]

### v0.15 Use conservative conditional routing

Compared hidden/output families with equal observable inputs and capacity; separated benefit and lower-tail margin; introduced conservative mask routing, boundary-enriched planning, and geometry-only query residuals.

No default policy was replaced. Native routing lost its development advantage in 256-root diagnostic confirmation. MAPSCALE did not beat full19 reliably. PrePlan improved progress in all three replicas but introduced one unsafe change. Some scopes were reduced before outcomes because of runtime limits.

Evidence: `study/history/v15/docs/WorldMechanics_v15_Experiments_and_Results_KO.md`, `study/history/v15/docs/WorldMechanics_v15_QA_and_Corrections_KO.md`. [50]

### v0.16 Test five branch hypotheses and a separate OOD follow-up

Evaluated one-step action acceleration, sparse repair candidates, a 24 A hybrid plus 32 A guard, transition-aware output correction, and equal-budget query models. Added separately fixed MAPSCALE raw fallback.

The workload was 44,368 new roots, including 13,376 confirmation roots across distinct experiments. No primary candidate or MAPSCALE follow-up met every replacement criterion. Specific gains and adverse results remain inspectable; current private release and CI are separate engineering milestones.

Evidence: `docs/RESULTS.md`, `study/PROTOCOL.md`, `study/MAPSCALE_FOLLOWUP_PROTOCOL.md`, `docs/REPRODUCIBILITY.md`. [50]


## B3 Data quality and use conditions

Data quality is assessed at the level required by each result: session or device exposure for charging, independent image context for segmentation, scene and endpoint validity for trajectory forecasting, and scenario-level separation for synthetic policy comparisons. A complete new raw-field-data audit was not performed for every original result. Public accessibility does not by itself resolve data or derived-artifact redistribution rights.

ACN source access conditions are separate from the ACN-Sim software license. Electric Nation field definitions and data-license conditions depend on the accessed export. The KIT source record provides a CC BY 4.0 license. The ETH source site describes research use; the exact UCY original-data license was not directly established in this review. A model repository's MIT license does not determine the rights of data mirrored through it. Waymo data use and official evaluation have their own terms. Exact versions used in experiments are determined by project artifacts, not by a later website update. [33, 34, 36, 76, 39, 40, 41, 42, 43]


# Appendix C Features models and experiment settings {#appendix-c}

The following definitions and settings are transcribed from inspected code and fitted metadata. The current count is 22 new estimators, not 22 backbones or 22 independent training repetitions. Exact artifact hashes and implementation paths are retained in the accompanying model inventory. [12, 11]


## C1 Feature layouts


### PrePlan 339-column input blocks

Table 38. PrePlan 339-column input blocks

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


### MAPSCALE 78-column input blocks

Table 39. MAPSCALE 78-column input blocks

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

Its 17 witness features are ego speed, predicted clearance, witness time, second-agent clearance gap, relative direction x, relative direction y, velocity x, velocity y, acceleration x, acceleration y, history noise, agent-type indicator 1, agent-type indicator 2, agent-type indicator 3, last observed position x, last observed position y, center distance. The local block adds center and scale. [11]


### Physical Representation local features

Table 40. Physical Representation local features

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


### Physical Output local features

Table 41. Physical Output local features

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


### MAPSCALE inherited observation features

Table 42. MAPSCALE inherited observation features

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


### TwinResolve pre-query features

Table 43. TwinResolve pre-query features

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

TwinResolve basic features are the first 20 columns; the expanded set has all 36. Checkpoint interactions produce 84- and 148-column Ridge design matrices. The feature list records observable summaries, not privileged future targets. [11]


## C2 Fitted estimator settings

### preplan_0

Estimator HistGradientBoostingRegressor; fitted input columns 339. Recorded iterations 100. Settings: loss quantile; learning rate 0.1; max iter 100; max leaf nodes 9; min samples leaf 18; l2 regularization 2; early stopping auto; quantile 0.07; random state 291600.

Artifact: `study/results/preplan/model0.joblib`.  
SHA-256 `1dd6da52f28bc2ca37a79e8b29b7cda938b8498a275275f76779a6d70e266ff7`.

### preplan_1

Estimator HistGradientBoostingRegressor; fitted input columns 339. Recorded iterations 100. Settings: loss quantile; learning rate 0.1; max iter 100; max leaf nodes 9; min samples leaf 18; l2 regularization 2; early stopping auto; quantile 0.07; random state 291601.

Artifact: `study/results/preplan/model1.joblib`.  
SHA-256 `b947397a54a6d7f1a4c4dac09363d5b38773702a46f19362e38167c34dd82453`.

### preplan_2

Estimator HistGradientBoostingRegressor; fitted input columns 339. Recorded iterations 100. Settings: loss quantile; learning rate 0.1; max iter 100; max leaf nodes 9; min samples leaf 18; l2 regularization 2; early stopping auto; quantile 0.07; random state 291602.

Artifact: `study/results/preplan/model2.joblib`.  
SHA-256 `78be110fc164f56aa27cb0dafb1f1c0b8ed5facd8edc7e6a6fee2bbb3f67d292`.

### native_guard

Estimator HistGradientBoostingRegressor; fitted input columns 78. Recorded iterations 70. Settings: loss squared_error; learning rate 0.1; max iter 70; max leaf nodes 7; min samples leaf 22; l2 regularization 2; early stopping false; quantile not specified; random state 291603.

Artifact: `study/results/native/model.joblib`.  
SHA-256 `277e075ade09e9a0423d3dbdf77837f7176a5b47e4e662f01082fc9cecb25f0d`.

### map_raw_pair

Estimator HistGradientBoostingRegressor; fitted input columns 78. Recorded iterations 75. Settings: loss squared_error; learning rate 0.1; max iter 75; max leaf nodes 9; min samples leaf 24; l2 regularization 2; early stopping auto; quantile not specified; random state 291602.

Artifact: `study/results/mapscale/models.joblib`.  
SHA-256 `eefbc3aaab42bc64acbbaee2dd308f399f18076258513a2fc74b41faa77aea02`.

### map_extra_0

Estimator HistGradientBoostingRegressor; fitted input columns 78. Recorded iterations 75. Settings: loss squared_error; learning rate 0.1; max iter 75; max leaf nodes 9; min samples leaf 24; l2 regularization 2; early stopping auto; quantile not specified; random state 291602.

Artifact: `study/results/mapscale/models.joblib`.  
SHA-256 `eefbc3aaab42bc64acbbaee2dd308f399f18076258513a2fc74b41faa77aea02`.

### map_extra_56

Estimator HistGradientBoostingRegressor; fitted input columns 78. Recorded iterations 75. Settings: loss squared_error; learning rate 0.1; max iter 75; max leaf nodes 9; min samples leaf 24; l2 regularization 2; early stopping auto; quantile not specified; random state 291602.

Artifact: `study/results/mapscale/models.joblib`.  
SHA-256 `eefbc3aaab42bc64acbbaee2dd308f399f18076258513a2fc74b41faa77aea02`.

### map_extra_39

Estimator HistGradientBoostingRegressor; fitted input columns 78. Recorded iterations 75. Settings: loss squared_error; learning rate 0.1; max iter 75; max leaf nodes 9; min samples leaf 24; l2 regularization 2; early stopping auto; quantile not specified; random state 291602.

Artifact: `study/results/mapscale/models.joblib`.  
SHA-256 `eefbc3aaab42bc64acbbaee2dd308f399f18076258513a2fc74b41faa77aea02`.

### output_natural_benefit

Estimator HistGradientBoostingRegressor; fitted input columns 16. Recorded iterations 100. Settings: loss squared_error; learning rate 0.05; max iter 100; max leaf nodes 15; min samples leaf 50; l2 regularization 2; early stopping false; quantile not specified; random state 271540.

Artifact: `study/results/output/models.joblib`.  
SHA-256 `b96c2a4a6bd674f052de5810f81111cfea5747fba3fee6a472c46c2f8259800a`.

### output_natural_margin_q10

Estimator HistGradientBoostingRegressor; fitted input columns 16. Recorded iterations 100. Settings: loss quantile; learning rate 0.05; max iter 100; max leaf nodes 15; min samples leaf 50; l2 regularization 2; early stopping false; quantile 0.1; random state 271541.

Artifact: `study/results/output/models.joblib`.  
SHA-256 `b96c2a4a6bd674f052de5810f81111cfea5747fba3fee6a472c46c2f8259800a`.

### output_natural_harm

Estimator HistGradientBoostingClassifier; fitted input columns 16. Recorded iterations 80. Settings: loss log_loss; learning rate 0.1; max iter 80; max leaf nodes 7; min samples leaf 45; l2 regularization 4; early stopping false; random state 291641.

Artifact: `study/results/output/models.joblib`.  
SHA-256 `b96c2a4a6bd674f052de5810f81111cfea5747fba3fee6a472c46c2f8259800a`.

### output_natural_avoid

Estimator HistGradientBoostingClassifier; fitted input columns 16. Recorded iterations 80. Settings: loss log_loss; learning rate 0.1; max iter 80; max leaf nodes 7; min samples leaf 45; l2 regularization 4; early stopping false; random state 291641.

Artifact: `study/results/output/models.joblib`.  
SHA-256 `b96c2a4a6bd674f052de5810f81111cfea5747fba3fee6a472c46c2f8259800a`.

### output_enriched_benefit

Estimator HistGradientBoostingRegressor; fitted input columns 16. Recorded iterations 100. Settings: loss squared_error; learning rate 0.05; max iter 100; max leaf nodes 15; min samples leaf 50; l2 regularization 2; early stopping false; quantile not specified; random state 271540.

Artifact: `study/results/output/models.joblib`.  
SHA-256 `b96c2a4a6bd674f052de5810f81111cfea5747fba3fee6a472c46c2f8259800a`.

### output_enriched_margin_q10

Estimator HistGradientBoostingRegressor; fitted input columns 16. Recorded iterations 100. Settings: loss quantile; learning rate 0.05; max iter 100; max leaf nodes 15; min samples leaf 50; l2 regularization 2; early stopping false; quantile 0.1; random state 271541.

Artifact: `study/results/output/models.joblib`.  
SHA-256 `b96c2a4a6bd674f052de5810f81111cfea5747fba3fee6a472c46c2f8259800a`.

### output_enriched_harm

Estimator HistGradientBoostingClassifier; fitted input columns 16. Recorded iterations 80. Settings: loss log_loss; learning rate 0.1; max iter 80; max leaf nodes 7; min samples leaf 45; l2 regularization 4; early stopping false; random state 291641.

Artifact: `study/results/output/models.joblib`.  
SHA-256 `b96c2a4a6bd674f052de5810f81111cfea5747fba3fee6a472c46c2f8259800a`.

### output_enriched_avoid

Estimator HistGradientBoostingClassifier; fitted input columns 16. Recorded iterations 80. Settings: loss log_loss; learning rate 0.1; max iter 80; max leaf nodes 7; min samples leaf 45; l2 regularization 4; early stopping false; random state 291641.

Artifact: `study/results/output/models.joblib`.  
SHA-256 `b96c2a4a6bd674f052de5810f81111cfea5747fba3fee6a472c46c2f8259800a`.

### twin_wide_20

Estimator Ridge; fitted input columns 84. Settings: max iter not specified; random state not specified; alpha 10; fit intercept false.

Artifact: `study/results/twin/models.joblib`.  
SHA-256 `b27140d2e357de325c383d3639fe2b4c7891523ea40999488adf155173834303`.

### twin_wide_36

Estimator Ridge; fitted input columns 148. Settings: max iter not specified; random state not specified; alpha 10; fit intercept false.

Artifact: `study/results/twin/models.joblib`.  
SHA-256 `b27140d2e357de325c383d3639fe2b4c7891523ea40999488adf155173834303`.

### twin_deep_20

Estimator Ridge; fitted input columns 84. Settings: max iter not specified; random state not specified; alpha 10; fit intercept false.

Artifact: `study/results/twin/models.joblib`.  
SHA-256 `b27140d2e357de325c383d3639fe2b4c7891523ea40999488adf155173834303`.

### twin_deep_36

Estimator Ridge; fitted input columns 148. Settings: max iter not specified; random state not specified; alpha 10; fit intercept false.

Artifact: `study/results/twin/models.joblib`.  
SHA-256 `b27140d2e357de325c383d3639fe2b4c7891523ea40999488adf155173834303`.

### twin_adaptive_20

Estimator Ridge; fitted input columns 84. Settings: max iter not specified; random state not specified; alpha 10; fit intercept false.

Artifact: `study/results/twin/models.joblib`.  
SHA-256 `b27140d2e357de325c383d3639fe2b4c7891523ea40999488adf155173834303`.

### twin_adaptive_36

Estimator Ridge; fitted input columns 148. Settings: max iter not specified; random state not specified; alpha 10; fit intercept false.

Artifact: `study/results/twin/models.joblib`.  
SHA-256 `b27140d2e357de325c383d3639fe2b4c7891523ea40999488adf155173834303`.

For Ridge, a missing random-state or iteration parameter is retained as not specified; it is not replaced with an invented seed. Stage-specific generators and inherited checkpoints have their own identities. Thresholds selected on development or calibration are reported in the relevant project chapters and exact contract records. [12, 11]


# Appendix D Complete quantitative claim index {#appendix-d}

This index retains 84 latest-result records, eight historical performance records, and 42 original-report records. The 134 records are claims, often including several endpoints from the same experiment. They are not 134 independent experiments. Values below are formatted to at most ten significant digits for readability; the JSON ledgers preserve their stored precision, all qualifications, and exact source pointers. Candidate-minus-comparator is the default difference direction. An absent interval is not interpreted as zero uncertainty. [2, 1, 49]


## D1 Latest result records

### WM16-PREPLAN-R0-LEARNED-PROGRESS

PrePlan: mean progress; value 21.57421875 m per root; comparator frozen ordinary; comparator value 21.48828125; difference 0.0859375.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 0. Uncertainty: type paired root percentile bootstrap; level 0.95; lower 0.0390625; upper 0.140625; draws 4000; applies to difference.

changes: 11; safe opportunities: 101; safe opportunities captured: 10; new unsafe: 1; avoided unsafe: 0; unsafe total: 1; changed support headroom m per root: 0.078125; promotion checks: gain positive true; no new unsafe false; headroom at least 005 true.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep0.json :: confirmation.learned`. [2]

### WM16-PREPLAN-R0-SIMPLE-PROGRESS

PrePlan: mean progress; value 21.51953125 m per root; comparator frozen ordinary; comparator value 21.48828125; difference 0.03125.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 0. Uncertainty: type paired root percentile bootstrap; level 0.95; lower 0.0078125; upper 0.0625; draws 4000; applies to difference.

changes: 4; safe opportunities: 101; safe opportunities captured: 4; new unsafe: 0; avoided unsafe: 0; unsafe total: 0; changed support headroom m per root: 0.03125; promotion checks: gain positive true; no new unsafe true; headroom at least 005 false.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep0.json :: confirmation.simple`. [2]

### WM16-PREPLAN-R0-BOUNDARY-PROGRESS

PrePlan: mean progress; value 21.5 m per root; comparator frozen ordinary; comparator value 21.48828125; difference 0.01171875.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 0. Uncertainty: type paired root percentile bootstrap; level 0.95; lower -0.046875; upper 0.07041015625; draws 4000; applies to difference.

changes: 16; safe opportunities: 101; safe opportunities captured: 9; new unsafe: 0; avoided unsafe: 0; unsafe total: 0; changed support headroom m per root: 0.06640625; promotion checks: gain positive true; no new unsafe true; headroom at least 005 true.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep0.json :: confirmation.boundary`. [2]

### WM16-PREPLAN-R0-FULL-PROGRESS

PrePlan: mean progress; value 21.49609375 m per root; comparator frozen ordinary; comparator value 21.48828125; difference 0.0078125.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 0. Uncertainty: type paired root percentile bootstrap; level 0.95; lower -0.05078125; upper 0.0625; draws 4000; applies to difference.

changes: 11; safe opportunities: 101; safe opportunities captured: 7; new unsafe: 0; avoided unsafe: 0; unsafe total: 0; changed support headroom m per root: 0.05078125; promotion checks: gain positive true; no new unsafe true; headroom at least 005 true.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep0.json :: confirmation.full`. [2]

### WM16-PREPLAN-R0-LEARNED-VS-FULL

PrePlan: mean progress difference; value 0.078125 m per root; comparator frozen full; comparator value 21.49609375; difference 0.078125.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 0. Uncertainty: type paired root percentile bootstrap; level 0.95; lower 0.00390625; upper 0.15625; draws 4000; applies to difference.

Scope: This comparator does not replace the ordinary-referenced safety gate.

Source: `study/results/preplan/rep0.json :: confirmation.learned.vs_full`. [2]

### WM16-PREPLAN-R1-LEARNED-PROGRESS

PrePlan: mean progress; value 21.7890625 m per root; comparator frozen ordinary; comparator value 21.7890625; difference 0.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 1. Uncertainty: type paired root percentile bootstrap; level 0.95; lower 0; upper 0; draws 4000; applies to difference.

changes: 0; safe opportunities: 74; safe opportunities captured: 0; new unsafe: 0; avoided unsafe: 0; unsafe total: 2; changed support headroom m per root: 0; promotion checks: gain positive false; no new unsafe true; headroom at least 005 false.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep1.json :: confirmation.learned`. [2]

### WM16-PREPLAN-R1-SIMPLE-PROGRESS

PrePlan: mean progress; value 21.80859375 m per root; comparator frozen ordinary; comparator value 21.7890625; difference 0.01953125.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 1. Uncertainty: type paired root percentile bootstrap; level 0.95; lower 0; upper 0.046875; draws 4000; applies to difference.

changes: 3; safe opportunities: 74; safe opportunities captured: 2; new unsafe: 1; avoided unsafe: 0; unsafe total: 3; changed support headroom m per root: 0.01171875; promotion checks: gain positive true; no new unsafe false; headroom at least 005 false.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep1.json :: confirmation.simple`. [2]

### WM16-PREPLAN-R1-BOUNDARY-PROGRESS

PrePlan: mean progress; value 21.80078125 m per root; comparator frozen ordinary; comparator value 21.7890625; difference 0.01171875.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 1. Uncertainty: type paired root percentile bootstrap; level 0.95; lower -0.0546875; upper 0.078125; draws 4000; applies to difference.

changes: 17; safe opportunities: 74; safe opportunities captured: 10; new unsafe: 0; avoided unsafe: 1; unsafe total: 1; changed support headroom m per root: 0.08203125; promotion checks: gain positive true; no new unsafe true; headroom at least 005 true.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep1.json :: confirmation.boundary`. [2]

### WM16-PREPLAN-R1-FULL-PROGRESS

PrePlan: mean progress; value 21.78125 m per root; comparator frozen ordinary; comparator value 21.7890625; difference -0.0078125.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 1. Uncertainty: type paired root percentile bootstrap; level 0.95; lower -0.046875; upper 0.0234375; draws 4000; applies to difference.

changes: 5; safe opportunities: 74; safe opportunities captured: 2; new unsafe: 0; avoided unsafe: 0; unsafe total: 2; changed support headroom m per root: 0.015625; promotion checks: gain positive false; no new unsafe true; headroom at least 005 false.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep1.json :: confirmation.full`. [2]

### WM16-PREPLAN-R1-LEARNED-VS-FULL

PrePlan: mean progress difference; value 0.0078125 m per root; comparator frozen full; comparator value 21.78125; difference 0.0078125.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 1. Uncertainty: type paired root percentile bootstrap; level 0.95; lower -0.0234375; upper 0.046875; draws 4000; applies to difference.

Scope: This comparator does not replace the ordinary-referenced safety gate.

Source: `study/results/preplan/rep1.json :: confirmation.learned.vs_full`. [2]

### WM16-PREPLAN-R2-LEARNED-PROGRESS

PrePlan: mean progress; value 21.41015625 m per root; comparator frozen ordinary; comparator value 21.39453125; difference 0.015625.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 2. Uncertainty: type paired root percentile bootstrap; level 0.95; lower 0; upper 0.0390625; draws 4000; applies to difference.

changes: 2; safe opportunities: 95; safe opportunities captured: 1; new unsafe: 1; avoided unsafe: 0; unsafe total: 3; changed support headroom m per root: 0.0078125; promotion checks: gain positive true; no new unsafe false; headroom at least 005 false.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep2.json :: confirmation.learned`. [2]

### WM16-PREPLAN-R2-SIMPLE-PROGRESS

PrePlan: mean progress; value 21.5 m per root; comparator frozen ordinary; comparator value 21.39453125; difference 0.10546875.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 2. Uncertainty: type paired root percentile bootstrap; level 0.95; lower 0.0546875; upper 0.1640625; draws 4000; applies to difference.

changes: 14; safe opportunities: 95; safe opportunities captured: 13; new unsafe: 1; avoided unsafe: 0; unsafe total: 3; changed support headroom m per root: 0.09765625; promotion checks: gain positive true; no new unsafe false; headroom at least 005 true.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep2.json :: confirmation.simple`. [2]

### WM16-PREPLAN-R2-BOUNDARY-PROGRESS

PrePlan: mean progress; value 21.37890625 m per root; comparator frozen ordinary; comparator value 21.39453125; difference -0.015625.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 2. Uncertainty: type paired root percentile bootstrap; level 0.95; lower -0.1016601562; upper 0.06640625; draws 4000; applies to difference.

changes: 27; safe opportunities: 95; safe opportunities captured: 13; new unsafe: 0; avoided unsafe: 1; unsafe total: 1; changed support headroom m per root: 0.1015625; promotion checks: gain positive false; no new unsafe true; headroom at least 005 true.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep2.json :: confirmation.boundary`. [2]

### WM16-PREPLAN-R2-FULL-PROGRESS

PrePlan: mean progress; value 21.34765625 m per root; comparator frozen ordinary; comparator value 21.39453125; difference -0.046875.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 2. Uncertainty: type paired root percentile bootstrap; level 0.95; lower -0.09765625; upper 0; draws 4000; applies to difference.

changes: 10; safe opportunities: 95; safe opportunities captured: 2; new unsafe: 0; avoided unsafe: 1; unsafe total: 1; changed support headroom m per root: 0.0234375; promotion checks: gain positive false; no new unsafe true; headroom at least 005 false.

Scope: Progress includes travel contributed by unsafe changes. Headroom is attainable truth-safe progress on changed roots averaged over the entire cohort, not clearance. An empirical zero-new-unsafe count is not a population guarantee.

Source: `study/results/preplan/rep2.json :: confirmation.full`. [2]

### WM16-PREPLAN-R2-LEARNED-VS-FULL

PrePlan: mean progress difference; value 0.0625 m per root; comparator frozen full; comparator value 21.34765625; difference 0.0625.

Population: independent unit generator_root; independent roots 1536; role confirmation; replica 2. Uncertainty: type paired root percentile bootstrap; level 0.95; lower 0.01171875; upper 0.12109375; draws 4000; applies to difference.

Scope: This comparator does not replace the ordinary-referenced safety gate.

Source: `study/results/preplan/rep2.json :: confirmation.learned.vs_full`. [2]

### WM16-PREPLAN-CAPTURE

PrePlan: safe opportunity capture fraction; value 0.04074074074 fraction; comparator truth-defined available safe opportunities.

Population: independent unit generator_root; independent roots 4608; role confirmation; replicas 3; roots per replica 1536; opportunity denominator 270. Uncertainty: status not recorded for this indexed quantity.

new unsafe: 2.

Scope: Counts aggregate three fixed replicas; no pooled training-distribution inference. The opportunity label requires truth and is not available at inference.

Source: `study/results/diagnostics.json :: preplan`; `study/results/preplan/rep0.json :: confirmation.learned`; `study/results/preplan/rep1.json :: confirmation.learned`; `study/results/preplan/rep2.json :: confirmation.learned`. [2]

### WM16-PREPLAN-AGGREGATE-PROGRESS

PrePlan: mean progress difference; value 0.03385416667 m per root; comparator frozen ordinary; difference 0.03385416667.

Population: independent unit generator_root; independent roots 4608; role confirmation; replicas 3; roots per replica 1536. Uncertainty: status not recorded for this indexed quantity.

Scope: Includes unsafe progress. No pooled confidence interval was created.

Source: `study/results/diagnostics.json :: preplan`; `study/results/preplan/rep0.json :: confirmation.learned`; `study/results/preplan/rep1.json :: confirmation.learned`; `study/results/preplan/rep2.json :: confirmation.learned`. [2]

### WM16-NATIVE-OUTPUT-EFFECT

Physical native: effect MAE; value 1.770021266 A; comparator frozen output router; comparator value 1.770021266; difference 0.

Population: independent unit generator_root; independent roots 512; role confirmation; repeated structure 8 crossed cells, 2 worlds, 4 commands within each root. Uncertainty: type paired root one-sided percentile bootstrap; level 0.99; upper 0; draws 2000; applies to difference.

Source: `study/results/native/results.json :: stages.confirmation.output`. [2]

### WM16-NATIVE-OUTPUT-NULL

Physical native: maximum null cell command mean distortion; value 0.08152196827 A; comparator identity preservation; comparator value 0.

Population: independent unit generator_root; independent roots 512; role confirmation. Uncertainty: type root bootstrap of maximum across null cells and commands; level 0.99; upper 0.1342993621; draws 2000; applies to absolute_metric.

Scope: A maximum of cell means is not a per-root maximum guarantee.

Source: `study/results/native/results.json :: stages.confirmation.output`. [2]

### WM16-NATIVE-HYBRID-EFFECT

Physical native: effect MAE; value 1.72219179 A; comparator frozen output router; comparator value 1.770021266; difference -0.04782947545.

Population: independent unit generator_root; independent roots 512; role confirmation; repeated structure 8 crossed cells, 2 worlds, 4 commands within each root. Uncertainty: type paired root one-sided percentile bootstrap; level 0.99; upper -0.02063785241; draws 2000; applies to difference.

Source: `study/results/native/results.json :: stages.confirmation.hybrid`. [2]

### WM16-NATIVE-HYBRID-NULL

Physical native: maximum null cell command mean distortion; value 0.08152196827 A; comparator identity preservation; comparator value 0.

Population: independent unit generator_root; independent roots 512; role confirmation. Uncertainty: type root bootstrap of maximum across null cells and commands; level 0.99; upper 0.1342993621; draws 2000; applies to absolute_metric.

Scope: A maximum of cell means is not a per-root maximum guarantee.

Source: `study/results/native/results.json :: stages.confirmation.hybrid`. [2]

### WM16-NATIVE-SHRINK-EFFECT

Physical native: effect MAE; value 1.819140294 A; comparator frozen output router; comparator value 1.770021266; difference 0.04911902837.

Population: independent unit generator_root; independent roots 512; role confirmation; repeated structure 8 crossed cells, 2 worlds, 4 commands within each root. Uncertainty: type paired root one-sided percentile bootstrap; level 0.99; upper 0.0760069045; draws 2000; applies to difference.

Source: `study/results/native/results.json :: stages.confirmation.shrink`. [2]

### WM16-NATIVE-SHRINK-NULL

Physical native: maximum null cell command mean distortion; value 0.07133172224 A; comparator identity preservation; comparator value 0.

Population: independent unit generator_root; independent roots 512; role confirmation. Uncertainty: type root bootstrap of maximum across null cells and commands; level 0.99; upper 0.1175119418; draws 2000; applies to absolute_metric.

Scope: A maximum of cell means is not a per-root maximum guarantee.

Source: `study/results/native/results.json :: stages.confirmation.shrink`. [2]

### WM16-NATIVE-LEARNED-EFFECT

Physical native: effect MAE; value 1.725962879 A; comparator frozen output router; comparator value 1.770021266; difference -0.04405838726.

Population: independent unit generator_root; independent roots 512; role confirmation; repeated structure 8 crossed cells, 2 worlds, 4 commands within each root. Uncertainty: type paired root one-sided percentile bootstrap; level 0.99; upper -0.01691072406; draws 2000; applies to difference.

Source: `study/results/native/results.json :: stages.confirmation.learned`. [2]

### WM16-NATIVE-LEARNED-NULL

Physical native: maximum null cell command mean distortion; value 0.07395233056 A; comparator identity preservation; comparator value 0.

Population: independent unit generator_root; independent roots 512; role confirmation. Uncertainty: type root bootstrap of maximum across null cells and commands; level 0.99; upper 0.1262392475; draws 2000; applies to absolute_metric.

Scope: A maximum of cell means is not a per-root maximum guarantee.

Source: `study/results/native/results.json :: stages.confirmation.learned`. [2]

### WM16-NATIVE-SIMPLE-EFFECT

Physical native: effect MAE; value 1.738635004 A; comparator frozen output router; comparator value 1.770021266; difference -0.0313862618.

Population: independent unit generator_root; independent roots 512; role confirmation; repeated structure 8 crossed cells, 2 worlds, 4 commands within each root. Uncertainty: type paired root one-sided percentile bootstrap; level 0.99; upper -0.001531695544; draws 2000; applies to difference.

Source: `study/results/native/results.json :: stages.confirmation.simple`. [2]

### WM16-NATIVE-SIMPLE-NULL

Physical native: maximum null cell command mean distortion; value 0.07455287941 A; comparator identity preservation; comparator value 0.

Population: independent unit generator_root; independent roots 512; role confirmation. Uncertainty: type root bootstrap of maximum across null cells and commands; level 0.99; upper 0.1289335906; draws 2000; applies to absolute_metric.

Scope: A maximum of cell means is not a per-root maximum guarantee.

Source: `study/results/native/results.json :: stages.confirmation.simple`. [2]

### WM16-NATIVE-CALIBRATION

Physical native: effect MAE difference; value -0.05846332334 A; comparator frozen output router; difference -0.05846332334.

Population: independent unit generator_root; independent roots 384; role calibration. Uncertainty: type paired root one-sided percentile bootstrap; level 0.99; upper -0.02800842954; draws 2000.

Source: `study/results/native/results.json :: stages.calibration.learned`. [2]

### WM16-NATIVE-COMMAND24

Physical native: effect MAE at 24A; value 2.627432709 A; comparator frozen output router at 24 A; comparator value 2.818750611; difference -0.1913179018.

Population: independent unit generator_root; independent roots 512; role confirmation; command A 24. Uncertainty: status not recorded for this indexed quantity.

Scope: No new command-specific confirmation test was added.

Source: `study/results/diagnostics.json :: native_commands`. [2]

### WM16-MAP-SIMPLE-VS-RAW

MAPSCALE primary: ID8 F1; value 0.4332887757 fraction; difference multiply by 100 for percentage points; comparator raw; comparator value 0.425500209; difference 0.007788566705.

Population: independent unit generator_root; independent roots 80; role confirmation; repeated structure 8 ID views averaged within each generator root. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0.004654910223; draws 4000; applies to difference.

Scope: New fitting excludes periodic views but inherited models and development selection have periodic exposure. Primary development and calibration contain no OOD views; their ood_ok field is not an empirical OOD test.

Source: `study/results/mapscale/results.json :: confirmation.simple`. [2]

### WM16-MAP-SIMPLE-VS-FULL19

MAPSCALE primary: ID8 F1; value 0.4332887757 fraction; difference multiply by 100 for percentage points; comparator full19; comparator value 0.4332887757; difference 0.

Population: independent unit generator_root; independent roots 80; role confirmation; repeated structure 8 ID views averaged within each generator root. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0; draws 4000; applies to difference.

Scope: New fitting excludes periodic views but inherited models and development selection have periodic exposure. Primary development and calibration contain no OOD views; their ood_ok field is not an empirical OOD test.

Source: `study/results/mapscale/results.json :: confirmation.simple`. [2]

### WM16-MAP-SIMPLE-VS-UNION

MAPSCALE primary: ID8 F1; value 0.4332887757 fraction; difference multiply by 100 for percentage points; comparator union; comparator value 0.431583289; difference 0.001705486661.

Population: independent unit generator_root; independent roots 80; role confirmation; repeated structure 8 ID views averaged within each generator root. Uncertainty: type paired root percentile bootstrap; level 0.99; lower -0.0002910055365; draws 4000; applies to difference.

Scope: New fitting excludes periodic views but inherited models and development selection have periodic exposure. Primary development and calibration contain no OOD views; their ood_ok field is not an empirical OOD test.

Source: `study/results/mapscale/results.json :: confirmation.simple`. [2]

### WM16-MAP-PAIR-VS-RAW

MAPSCALE primary: ID8 F1; value 0.4347088471 fraction; difference multiply by 100 for percentage points; comparator raw; comparator value 0.425500209; difference 0.009208638072.

Population: independent unit generator_root; independent roots 80; role confirmation; repeated structure 8 ID views averaged within each generator root. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0.00654610164; draws 4000; applies to difference.

Scope: New fitting excludes periodic views but inherited models and development selection have periodic exposure. Primary development and calibration contain no OOD views; their ood_ok field is not an empirical OOD test.

Source: `study/results/mapscale/results.json :: confirmation.pair`. [2]

### WM16-MAP-PAIR-VS-FULL19

MAPSCALE primary: ID8 F1; value 0.4347088471 fraction; difference multiply by 100 for percentage points; comparator full19; comparator value 0.4332887757; difference 0.001420071367.

Population: independent unit generator_root; independent roots 80; role confirmation; repeated structure 8 ID views averaged within each generator root. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0.0005748933859; draws 4000; applies to difference.

Scope: New fitting excludes periodic views but inherited models and development selection have periodic exposure. Primary development and calibration contain no OOD views; their ood_ok field is not an empirical OOD test.

Source: `study/results/mapscale/results.json :: confirmation.pair`. [2]

### WM16-MAP-PAIR-VS-UNION

MAPSCALE primary: ID8 F1; value 0.4347088471 fraction; difference multiply by 100 for percentage points; comparator union; comparator value 0.431583289; difference 0.003125558028.

Population: independent unit generator_root; independent roots 80; role confirmation; repeated structure 8 ID views averaged within each generator root. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0.001087723731; draws 4000; applies to difference.

Scope: New fitting excludes periodic views but inherited models and development selection have periodic exposure. Primary development and calibration contain no OOD views; their ood_ok field is not an empirical OOD test.

Source: `study/results/mapscale/results.json :: confirmation.pair`. [2]

### WM16-MAP-EXTRA-VS-RAW

MAPSCALE primary: ID8 F1; value 0.4354800821 fraction; difference multiply by 100 for percentage points; comparator raw; comparator value 0.425500209; difference 0.009979873115.

Population: independent unit generator_root; independent roots 80; role confirmation; repeated structure 8 ID views averaged within each generator root. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0.007262529396; draws 4000; applies to difference.

Scope: New fitting excludes periodic views but inherited models and development selection have periodic exposure. Primary development and calibration contain no OOD views; their ood_ok field is not an empirical OOD test.

Source: `study/results/mapscale/results.json :: confirmation.extra`. [2]

### WM16-MAP-EXTRA-VS-FULL19

MAPSCALE primary: ID8 F1; value 0.4354800821 fraction; difference multiply by 100 for percentage points; comparator full19; comparator value 0.4332887757; difference 0.00219130641.

Population: independent unit generator_root; independent roots 80; role confirmation; repeated structure 8 ID views averaged within each generator root. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0.001312068209; draws 4000; applies to difference.

Scope: New fitting excludes periodic views but inherited models and development selection have periodic exposure. Primary development and calibration contain no OOD views; their ood_ok field is not an empirical OOD test.

Source: `study/results/mapscale/results.json :: confirmation.extra`. [2]

### WM16-MAP-EXTRA-VS-UNION

MAPSCALE primary: ID8 F1; value 0.4354800821 fraction; difference multiply by 100 for percentage points; comparator union; comparator value 0.431583289; difference 0.003896793071.

Population: independent unit generator_root; independent roots 80; role confirmation; repeated structure 8 ID views averaged within each generator root. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0.002206719693; draws 4000; applies to difference.

Scope: New fitting excludes periodic views but inherited models and development selection have periodic exposure. Primary development and calibration contain no OOD views; their ood_ok field is not an empirical OOD test.

Source: `study/results/mapscale/results.json :: confirmation.extra`. [2]

### WM16-MAP-OOD-PERIODIC_OOD_CLEAN_HIGH

MAPSCALE primary: condition F1; value 0.1788433587 fraction; difference multiply by 100 for percentage points; comparator raw; comparator value 0.425500209; difference -0.2466568503.

Population: independent unit generator_root; independent roots 80; role confirmation; condition periodic_ood_clean_high. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/mapscale/results.json :: confirmation.extra.conditions.periodic_ood_clean_high`. [2]

### WM16-MAP-OOD-PERIODIC_OOD_CLEAN_LOW

MAPSCALE primary: condition F1; value 0.1185781024 fraction; difference multiply by 100 for percentage points; comparator raw; comparator value 0.425500209; difference -0.3069221066.

Population: independent unit generator_root; independent roots 80; role confirmation; condition periodic_ood_clean_low. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/mapscale/results.json :: confirmation.extra.conditions.periodic_ood_clean_low`. [2]

### WM16-MAP-OOD-PERIODIC_OOD_NOISE_HIGH

MAPSCALE primary: condition F1; value 0.425500209 fraction; difference multiply by 100 for percentage points; comparator raw; comparator value 0.425500209; difference 0.

Population: independent unit generator_root; independent roots 80; role confirmation; condition periodic_ood_noise_high. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/mapscale/results.json :: confirmation.extra.conditions.periodic_ood_noise_high`. [2]

### WM16-MAP-OOD-PERIODIC_OOD_NOISE_LOW

MAPSCALE primary: condition F1; value 0.425500209 fraction; difference multiply by 100 for percentage points; comparator raw; comparator value 0.425500209; difference 0.

Population: independent unit generator_root; independent roots 80; role confirmation; condition periodic_ood_noise_low. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/mapscale/results.json :: confirmation.extra.conditions.periodic_ood_noise_low`. [2]

### WM16-MAP-FOLLOWUP-VS-RAW

MAPSCALE follow-up: ID8 F1; value 0.4431746872 fraction; difference multiply by 100 for percentage points; comparator raw; comparator value 0.4335537728; difference 0.009620914438.

Population: independent unit generator_root; independent roots 80; role confirmation; namespace distinct follow-up roots. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0.007153087219; draws 4000; applies to difference.

Scope: Separate cohort from primary; 44.317% versus 43.548% is not a paired comparison. Specified after primary results, with fixed models and no new fitting.

Source: `study/results/map_guard/results.json :: stages.confirmation`. [2]

### WM16-MAP-FOLLOWUP-VS-FULL19

MAPSCALE follow-up: ID8 F1; value 0.4431746872 fraction; difference multiply by 100 for percentage points; comparator full19; comparator value 0.44267613; difference 0.0004985572423.

Population: independent unit generator_root; independent roots 80; role confirmation; namespace distinct follow-up roots. Uncertainty: type paired root percentile bootstrap; level 0.99; lower -0.0008229473105; draws 4000; applies to difference.

Scope: Separate cohort from primary; 44.317% versus 43.548% is not a paired comparison. Specified after primary results, with fixed models and no new fitting.

Source: `study/results/map_guard/results.json :: stages.confirmation`. [2]

### WM16-MAP-FOLLOWUP-VS-UNION

MAPSCALE follow-up: ID8 F1; value 0.4431746872 fraction; difference multiply by 100 for percentage points; comparator union; comparator value 0.4408057574; difference 0.002368929875.

Population: independent unit generator_root; independent roots 80; role confirmation; namespace distinct follow-up roots. Uncertainty: type paired root percentile bootstrap; level 0.99; lower 0.0003967497086; draws 4000; applies to difference.

Scope: Separate cohort from primary; 44.317% versus 43.548% is not a paired comparison. Specified after primary results, with fixed models and no new fitting.

Source: `study/results/map_guard/results.json :: stages.confirmation`. [2]

### WM16-MAP-FOLLOWUP-VS-V15

MAPSCALE follow-up: ID8 F1; value 0.4431746872 fraction; difference multiply by 100 for percentage points; comparator v15; comparator value 0.4427894376; difference 0.0003852496209.

Population: independent unit generator_root; independent roots 80; role confirmation; namespace distinct follow-up roots. Uncertainty: type paired root percentile bootstrap; level 0.99; lower -0.0002409798935; draws 4000; applies to difference.

Scope: Separate cohort from primary; 44.317% versus 43.548% is not a paired comparison. Specified after primary results, with fixed models and no new fitting.

Source: `study/results/map_guard/results.json :: stages.confirmation`. [2]

### WM16-MAP-FOLLOWUP-VS-EXTRA

MAPSCALE follow-up: ID8 F1; value 0.4431746872 fraction; difference multiply by 100 for percentage points; comparator extra; comparator value 0.4447001174; difference -0.001525430148.

Population: independent unit generator_root; independent roots 80; role confirmation; namespace distinct follow-up roots. Uncertainty: type paired root percentile bootstrap; level 0.99; lower -0.002818110759; draws 4000; applies to difference.

Scope: Separate cohort from primary; 44.317% versus 43.548% is not a paired comparison. Specified after primary results, with fixed models and no new fitting.

Source: `study/results/map_guard/results.json :: stages.confirmation`. [2]

### WM16-MAP-FOLLOWUP-LEGACY_CLEAN

MAPSCALE follow-up: condition F1; value 0.9681364643 fraction; difference multiply by 100 for percentage points; comparator repair; comparator value 0.9973575295; difference -0.0292210652.

Population: independent unit generator_root; independent roots 80; role confirmation; condition legacy_clean. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/map_guard/results.json :: stages.confirmation.means.legacy_clean`. [2]

### WM16-MAP-FOLLOWUP-LEGACY_NOISE

MAPSCALE follow-up: condition F1; value 0.9209856092 fraction; difference multiply by 100 for percentage points; comparator repair; comparator value 0.9277784639; difference -0.006792854648.

Population: independent unit generator_root; independent roots 80; role confirmation; condition legacy_noise. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/map_guard/results.json :: stages.confirmation.means.legacy_noise`. [2]

### WM16-OUTPUT-FULL-RESPONSE

Physical output: response MAE; value 1.98692202 A; comparator raw HGB predictor; comparator value 2.049102463; difference -0.0621804436.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200; equal groups [A, B, ordinary, S, T]; roots per group 1600. Uncertainty: status not recorded for this indexed quantity.

Scope: Response MAE uses the A/B response contrast, not factual four-command error. Only natural_transition was the development-selected primary; other arms are ablations or controls.

Source: `study/results/output/confirmation.json :: points.full`. [2]

### WM16-OUTPUT-FULL-MSE

Physical output: factual MSE difference; value -0.01064236937 A^2; comparator raw HGB predictor; difference -0.01064236937.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/output/confirmation.json :: points.full.mse_delta_a2`. [2]

### WM16-OUTPUT-FULL-TAIL

Physical output: tail event count; value 299 roots; comparator raw HGB predictor; comparator value 287; difference 12.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Scope: Tail event is any absolute error above 7 A across both worlds and all commands. A smaller confirmation count does not erase a failed calibration gate.

Source: `study/results/output/confirmation.json :: points.full`. [2]

### WM16-OUTPUT-FROZEN15-RESPONSE

Physical output: response MAE; value 2.010436766 A; comparator raw HGB predictor; comparator value 2.049102463; difference -0.03866569691.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200; equal groups [A, B, ordinary, S, T]; roots per group 1600. Uncertainty: status not recorded for this indexed quantity.

Scope: Response MAE uses the A/B response contrast, not factual four-command error. Only natural_transition was the development-selected primary; other arms are ablations or controls.

Source: `study/results/output/confirmation.json :: points.frozen15`. [2]

### WM16-OUTPUT-FROZEN15-MSE

Physical output: factual MSE difference; value -0.01421338606 A^2; comparator raw HGB predictor; difference -0.01421338606.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/output/confirmation.json :: points.frozen15.mse_delta_a2`. [2]

### WM16-OUTPUT-FROZEN15-TAIL

Physical output: tail event count; value 285 roots; comparator raw HGB predictor; comparator value 287; difference -2.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Scope: Tail event is any absolute error above 7 A across both worlds and all commands. A smaller confirmation count does not erase a failed calibration gate.

Source: `study/results/output/confirmation.json :: points.frozen15`. [2]

### WM16-OUTPUT-FROZEN12-RESPONSE

Physical output: response MAE; value 1.984424532 A; comparator raw HGB predictor; comparator value 2.049102463; difference -0.06467793178.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200; equal groups [A, B, ordinary, S, T]; roots per group 1600. Uncertainty: status not recorded for this indexed quantity.

Scope: Response MAE uses the A/B response contrast, not factual four-command error. Only natural_transition was the development-selected primary; other arms are ablations or controls.

Source: `study/results/output/confirmation.json :: points.frozen12`. [2]

### WM16-OUTPUT-FROZEN12-MSE

Physical output: factual MSE difference; value -0.004011067322 A^2; comparator raw HGB predictor; difference -0.004011067322.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/output/confirmation.json :: points.frozen12.mse_delta_a2`. [2]

### WM16-OUTPUT-FROZEN12-TAIL

Physical output: tail event count; value 290 roots; comparator raw HGB predictor; comparator value 287; difference 3.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Scope: Tail event is any absolute error above 7 A across both worlds and all commands. A smaller confirmation count does not erase a failed calibration gate.

Source: `study/results/output/confirmation.json :: points.frozen12`. [2]

### WM16-OUTPUT-NATURAL_OLD-RESPONSE

Physical output: response MAE; value 2.005168196 A; comparator raw HGB predictor; comparator value 2.049102463; difference -0.04393426743.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200; equal groups [A, B, ordinary, S, T]; roots per group 1600. Uncertainty: status not recorded for this indexed quantity.

Scope: Response MAE uses the A/B response contrast, not factual four-command error. Only natural_transition was the development-selected primary; other arms are ablations or controls.

Source: `study/results/output/confirmation.json :: points.natural_old`. [2]

### WM16-OUTPUT-NATURAL_OLD-MSE

Physical output: factual MSE difference; value -0.01814707458 A^2; comparator raw HGB predictor; difference -0.01814707458.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/output/confirmation.json :: points.natural_old.mse_delta_a2`. [2]

### WM16-OUTPUT-NATURAL_OLD-TAIL

Physical output: tail event count; value 287 roots; comparator raw HGB predictor; comparator value 287; difference 0.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Scope: Tail event is any absolute error above 7 A across both worlds and all commands. A smaller confirmation count does not erase a failed calibration gate.

Source: `study/results/output/confirmation.json :: points.natural_old`. [2]

### WM16-OUTPUT-NATURAL_TRANSITION-RESPONSE

Physical output: response MAE; value 2.005790216 A; comparator raw HGB predictor; comparator value 2.049102463; difference -0.04331224694.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200; equal groups [A, B, ordinary, S, T]; roots per group 1600. Uncertainty: type stratified paired root bootstrap; level 0.95; lower -0.0492908602; upper -0.03726990241; draws 20000; applies to difference.

Scope: Response MAE uses the A/B response contrast, not factual four-command error. Only natural_transition was the development-selected primary; other arms are ablations or controls.

Source: `study/results/output/confirmation.json :: points.natural_transition`. [2]

### WM16-OUTPUT-NATURAL_TRANSITION-MSE

Physical output: factual MSE difference; value -0.01818586799 A^2; comparator raw HGB predictor; difference -0.01818586799.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: estimate -0.01818586799; ci95 [-0.02165337433, -0.01471061666]; one sided upper -0.01471061666; upper quantile 0.975; bootstrap repetitions 20000; n roots 8000.

Source: `study/results/output/confirmation.json :: points.natural_transition.mse_delta_a2`. [2]

### WM16-OUTPUT-NATURAL_TRANSITION-TAIL

Physical output: tail event count; value 284 roots; comparator raw HGB predictor; comparator value 287; difference -3.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: threshold a 7; candidate risk 0.0355; baseline risk 0.035875; risk delta -0.000375; conservative one sided 95 upper 0.003545798503; margin probability 0.005; pass true; group rows [group A; n 1600; candidate events 27; baseline events 27; harm count 0; avoid count 0; risk delta 0; harm upper 0.003305971556; avoid lower 0, group B; n 1600; candidate events 2; baseline events 2; harm count 0; avoid count 0; risk delta 0; harm upper 0.003305971556; avoid lower 0, group ordinary; n 1600; candidate events 6; baseline events 6; harm count 0; avoid count 0; risk delta 0; harm upper 0.003305971556; avoid lower 0, group S; n 1600; candidate events 124; baseline events 125; harm count 1; avoid count 2; risk delta -0.000625; harm upper 0.004634510736; avoid lower 6.470222181e-05, group T; n 1600; candidate events 125; baseline events 127; harm count 0; avoid count 2; risk delta -0.00125; harm upper 0.003305971556; avoid lower 6.470222181e-05]; binomial tail alpha 0.005; zero discordance upper at this n 0.003305971556.

Scope: Tail event is any absolute error above 7 A across both worlds and all commands. A smaller confirmation count does not erase a failed calibration gate.

Source: `study/results/output/confirmation.json :: points.natural_transition`. [2]

### WM16-OUTPUT-ENRICHED_OLD-RESPONSE

Physical output: response MAE; value 2.005856978 A; comparator raw HGB predictor; comparator value 2.049102463; difference -0.04324548562.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200; equal groups [A, B, ordinary, S, T]; roots per group 1600. Uncertainty: status not recorded for this indexed quantity.

Scope: Response MAE uses the A/B response contrast, not factual four-command error. Only natural_transition was the development-selected primary; other arms are ablations or controls.

Source: `study/results/output/confirmation.json :: points.enriched_old`. [2]

### WM16-OUTPUT-ENRICHED_OLD-MSE

Physical output: factual MSE difference; value -0.01990699022 A^2; comparator raw HGB predictor; difference -0.01990699022.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/output/confirmation.json :: points.enriched_old.mse_delta_a2`. [2]

### WM16-OUTPUT-ENRICHED_OLD-TAIL

Physical output: tail event count; value 282 roots; comparator raw HGB predictor; comparator value 287; difference -5.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Scope: Tail event is any absolute error above 7 A across both worlds and all commands. A smaller confirmation count does not erase a failed calibration gate.

Source: `study/results/output/confirmation.json :: points.enriched_old`. [2]

### WM16-OUTPUT-ENRICHED_TRANSITION-RESPONSE

Physical output: response MAE; value 2.005543135 A; comparator raw HGB predictor; comparator value 2.049102463; difference -0.04355932786.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200; equal groups [A, B, ordinary, S, T]; roots per group 1600. Uncertainty: status not recorded for this indexed quantity.

Scope: Response MAE uses the A/B response contrast, not factual four-command error. Only natural_transition was the development-selected primary; other arms are ablations or controls.

Source: `study/results/output/confirmation.json :: points.enriched_transition`. [2]

### WM16-OUTPUT-ENRICHED_TRANSITION-MSE

Physical output: factual MSE difference; value -0.02001430624 A^2; comparator raw HGB predictor; difference -0.02001430624.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/output/confirmation.json :: points.enriched_transition.mse_delta_a2`. [2]

### WM16-OUTPUT-ENRICHED_TRANSITION-TAIL

Physical output: tail event count; value 282 roots; comparator raw HGB predictor; comparator value 287; difference -5.

Population: independent unit generator_root; independent roots 8000; role confirmation. Uncertainty: status not recorded for this indexed quantity.

Scope: Tail event is any absolute error above 7 A across both worlds and all commands. A smaller confirmation count does not erase a failed calibration gate.

Source: `study/results/output/confirmation.json :: points.enriched_transition`. [2]

### WM16-OUTPUT-PRIMARY-VS-FROZEN12

Physical output: response MAE difference; value 0.02136568484 A; comparator frozen12; comparator value 1.984424532; difference 0.02136568484.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200. Uncertainty: type stratified paired root bootstrap; level 0.95; lower 0.01592253953; upper 0.0268753539; draws 20000; applies to difference.

Source: `study/results/output/confirmation.json :: response_minus_control.frozen12`. [2]

### WM16-OUTPUT-PRIMARY-VS-FROZEN15

Physical output: response MAE difference; value -0.004646550031 A; comparator frozen15; comparator value 2.010436766; difference -0.004646550031.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200. Uncertainty: type stratified paired root bootstrap; level 0.95; lower -0.009547101185; upper 0.0002313240227; draws 20000; applies to difference.

Source: `study/results/output/confirmation.json :: response_minus_control.frozen15`. [2]

### WM16-OUTPUT-PRIMARY-VS-FULL

Physical output: response MAE difference; value 0.01886819666 A; comparator full; comparator value 1.98692202; difference 0.01886819666.

Population: independent unit generator_root; independent roots 8000; role confirmation; response endpoint roots 3200. Uncertainty: type stratified paired root bootstrap; level 0.95; lower 0.0136981918; upper 0.02402414956; draws 20000; applies to difference.

Source: `study/results/output/confirmation.json :: response_minus_control.full`. [2]

### WM16-OUTPUT-CALIBRATION-TAIL

Physical output: tail event count; value 70 roots; comparator raw HGB predictor; comparator value 69; difference 1.

Population: independent unit generator_root; independent roots 2000; role calibration; roots per group 400. Uncertainty: status not recorded for this indexed quantity.

Source: `study/results/output/calibration.json :: points.natural_transition`. [2]

### WM16-TWIN-WIDE_20

TwinResolve: mean objective; value 16.73292691 simulator objective units; comparator on_cost; comparator value 16.73251198; difference 0.0004149268451.

Population: independent unit generator_root; independent roots 96; role confirmation; repeated structure 3 fixed checkpoints and 32 common futures per root. Uncertainty: type paired root bootstrap after checkpoint averaging; upper quantile 0.9916666667; upper 0.00145617456; draws 4000; applies to difference.

Scope: Lower is better. The objective is not dollars or measured real energy savings. Equal selected-future budget does not establish reduced simulator runtime.

Source: `study/results/twin/confirmation.json :: points.wide_20`. [2]

### WM16-TWIN-WIDE_36

TwinResolve: mean objective; value 16.73416773 simulator objective units; comparator on_cost; comparator value 16.73251198; difference 0.001655750478.

Population: independent unit generator_root; independent roots 96; role confirmation; repeated structure 3 fixed checkpoints and 32 common futures per root. Uncertainty: type paired root bootstrap after checkpoint averaging; upper quantile 0.9916666667; upper 0.004312648703; draws 4000; applies to difference.

Scope: Lower is better. The objective is not dollars or measured real energy savings. Equal selected-future budget does not establish reduced simulator runtime.

Source: `study/results/twin/confirmation.json :: points.wide_36`. [2]

### WM16-TWIN-DEEP_20

TwinResolve: mean objective; value 16.73361961 simulator objective units; comparator on_cost; comparator value 16.73251198; difference 0.001107629445.

Population: independent unit generator_root; independent roots 96; role confirmation; repeated structure 3 fixed checkpoints and 32 common futures per root. Uncertainty: type paired root bootstrap after checkpoint averaging; upper quantile 0.9916666667; upper 0.003981446011; draws 4000; applies to difference.

Scope: Lower is better. The objective is not dollars or measured real energy savings. Equal selected-future budget does not establish reduced simulator runtime.

Source: `study/results/twin/confirmation.json :: points.deep_20`. [2]

### WM16-TWIN-DEEP_36

TwinResolve: mean objective; value 16.73351203 simulator objective units; comparator on_cost; comparator value 16.73251198; difference 0.001000047412.

Population: independent unit generator_root; independent roots 96; role confirmation; repeated structure 3 fixed checkpoints and 32 common futures per root. Uncertainty: type paired root bootstrap after checkpoint averaging; upper quantile 0.9916666667; upper 0.004005796153; draws 4000; applies to difference.

Scope: Lower is better. The objective is not dollars or measured real energy savings. Equal selected-future budget does not establish reduced simulator runtime.

Source: `study/results/twin/confirmation.json :: points.deep_36`. [2]

### WM16-TWIN-ADAPTIVE_20

TwinResolve: mean objective; value 16.73362216 simulator objective units; comparator on_cost; comparator value 16.73251198; difference 0.001110180159.

Population: independent unit generator_root; independent roots 96; role confirmation; repeated structure 3 fixed checkpoints and 32 common futures per root. Uncertainty: type paired root bootstrap after checkpoint averaging; upper quantile 0.9916666667; upper 0.003640416757; draws 4000; applies to difference.

Scope: Lower is better. The objective is not dollars or measured real energy savings. Equal selected-future budget does not establish reduced simulator runtime.

Source: `study/results/twin/confirmation.json :: points.adaptive_20`. [2]

### WM16-TWIN-ADAPTIVE_36

TwinResolve: mean objective; value 16.7332705 simulator objective units; comparator on_cost; comparator value 16.73251198; difference 0.0007585216715.

Population: independent unit generator_root; independent roots 96; role confirmation; repeated structure 3 fixed checkpoints and 32 common futures per root. Uncertainty: type paired root bootstrap after checkpoint averaging; upper quantile 0.9916666667; upper 0.002914064734; draws 4000; applies to difference.

Scope: Lower is better. The objective is not dollars or measured real energy savings. Equal selected-future budget does not establish reduced simulator runtime.

Source: `study/results/twin/confirmation.json :: points.adaptive_36`. [2]

### WM16-TWIN-PRIMARY-VS-NO_QUERY

TwinResolve: mean objective difference; value -0.0008406966686 simulator objective units; comparator no_query; comparator value 16.73446286; difference -0.0008406966686.

Population: independent unit generator_root; independent roots 96; role confirmation; checkpoints 3. Uncertainty: type paired root bootstrap after checkpoint averaging; upper quantile 0.9916666667; upper 0.002259364024; draws 4000; applies to difference.

Source: `study/results/twin/confirmation.json :: points.adaptive_20.contrasts.no_query`. [2]

### WM16-TWIN-PRIMARY-VS-TEACHER

TwinResolve: mean objective difference; value 0.0007240055323 simulator objective units; comparator teacher; comparator value 16.73289816; difference 0.0007240055323.

Population: independent unit generator_root; independent roots 96; role confirmation; checkpoints 3. Uncertainty: type paired root bootstrap after checkpoint averaging; upper quantile 0.9916666667; upper 0.003229935333; draws 4000; applies to difference.

Source: `study/results/twin/confirmation.json :: points.adaptive_20.contrasts.teacher`. [2]

### WM16-TWIN-SYMMETRIC-OPTIMISM

TwinResolve: symmetric selection optimism; value 0.003044946147 simulator objective units; comparator practical improvement target; comparator value 0.001.

Population: independent unit generator_root; independent roots 96; role confirmation; checkpoints 3; future halves [16, 16]. Uncertainty: status not recorded for this indexed quantity.

Scope: This differs from the raw one-direction oracle_optimism field, which includes half-specific loss-level shifts. A diagnostic of simulator selection noise is not proof that noise is the only failure cause.

Source: `study/results/diagnostics.json :: twin_symmetric_optimism.confirmation`. [2]

### WM16-TWIN-SPLIT-AGREEMENT

TwinResolve: split future oracle action agreement; value 0.7673611111 fraction; comparator two disjoint 16-future halves.

Population: independent unit generator_root; independent roots 96; role confirmation; checkpoints 3; compared checkpoint root pairs 288. Uncertainty: status not recorded for this indexed quantity.

Scope: The 288 checkpoint-root pairs are not 288 independent generator roots.

Source: `study/results/twin/confirmation.json :: split_oracle_choice_agreement`. [2]


## D2 Historical performance records

### H02-PRE-POINT v0.02 PrePlan

History-only kinematic residual predictor reduced valid-timestamp ADE through eight seconds by 3.53% relative to quadratic history.

metric: ADE; unit: m; baseline: 2.141592; candidate: 2.066033; difference: -0.075559; relative reduction percent: 3.53; interval: [-0.109766, -0.043435]; interval type: descriptive paired-scene 95% bootstrap difference; confirmation roots: 256; data: synthetic scenes; status: point-forecast research signal; qualification: The 90% simultaneous coverage target and meaningful planning gain were not established. This is not the historical WOMD/P77 result.. [1]

### H07-MAP-DIRECT v0.07 MAPSCALE

With controlled frozen bins and three training draws, the direct ensemble exceeded the residual ensemble by 0.043420 F1 percentage points at locked thresholds.

metric: root F1 difference; unit: percentage points; difference: 0.04342; interval: [0.030406, 0.056437]; interval type: four-family adjusted paired-root interval; confirmation roots: 200; data: synthetic segmentation source; status: bounded comparison improvement; qualification: The mean score ensemble is the estimand. Temporal versus current-only benefit was larger at 1.500931 pp, and no general superiority of the model class was established.. [1]

### H09-MAP-CENTERED v0.09 MAPSCALE

Invariant features and centered utility improved F1 over a simple fallback by 0.156575 percentage points.

metric: root F1 difference; unit: percentage points; difference: 0.156575; interval: [0.030219, 0.285432]; interval type: descriptive 95% paired-root interval; confirmation roots: 80; data: fresh synthetic roots; equal mixture of four conditions; status: bounded pilot signal; qualification: The gain was concentrated in clean-injected conditions; three other condition means were lower. Only one training draw was tested.. [1]

### H10-MAP-REPAIR v0.10 MAPSCALE

Photometric reference repair with the retained fallback improved F1 by 0.464794 percentage points over the original fallback.

metric: root F1; unit: fraction for absolute values; percentage points for difference; baseline: 0.959851097; candidate: 0.964499042; difference pp: 0.464794; interval pp: [0.401119, 0.52258]; confirmation roots: 80; data: fresh synthetic main test roots; status: same-cohort controlled improvement; qualification: No new model fitting. The learned v0.09 selector was worse than this stronger comparator on the same test roots.. [1]

### H11-MAP-ROUTER v0.11 MAPSCALE

A 19-feature observable raw/repair router improved F1 over fixed repair in four periodic stress conditions while retaining identical masks in the four main conditions.

metric: root F1; unit: fraction for absolute values; percentage points for difference; confirmation roots: 100; data: synthetic; eight dependent condition views per root; status: defined research gate passed; conditions: [condition periodic_id; baseline 0.187124378; candidate 0.430152095; difference pp 24.302772; adjusted lower pp 22.461805; negative roots 0, condition periodic_noise_id; baseline 0.202611349; candidate 0.42980106; difference pp 22.718971; adjusted lower pp 21.693034; negative roots 0, condition periodic_ood; baseline 0.199507538; candidate 0.43034887; difference pp 23.084133; adjusted lower pp 21.022356; negative roots 1, condition periodic_noise_ood; baseline 0.201024361; candidate 0.426916317; difference pp 22.589196; adjusted lower pp 21.318929; negative roots 0]; interval type: 20,000 stratified paired-root bootstrap; one-sided alpha 0.05/8; main unchanged root condition views: 400; qualification: The unchanged views are 100 roots times four conditions, not 400 independent roots. The parameter holdout concerns wavelengths 3/5 versus 2/4; it is not a new corruption family or field evaluation. Raw-route availability and learned selection were assessed together.. [1]

### H11-NATIVE-CONTROLS v0.11 Physical native

A selected frozen factual checkpoint and weighted subspace passed the specified effect and mean-identity criteria in calibration and confirmation.

metric: effect MAE difference and identity MAE; unit: A; checkpoint: 97; alpha: 0.1; rank: 2; effect mae: 2.717142; identity mae: 0.03878; effect roots: 512; identity roots: 256; confirmation roots total: 768; comparisons: [control no-op; effect difference -0.235204; adjusted upper -0.215944, control same-alpha random subspace; effect difference -0.305175; adjusted upper -0.28206, control same-alpha orthogonal subspace; effect difference -0.188432; adjusted upper -0.173837]; interval type: one-sided bootstrap quantile 1-0.05/12 across six endpoints and two representations; status: selected-checkpoint research gate passed; qualification: No encoder, adapter, or subspace was newly learned in this version. Controls match alpha, not achieved distortion. Mean protection is not per-root protection; 27/256 identity-root means exceeded 0.1 A.. [1]

### H12-NATIVE-OUTPUT v0.12 Physical native

The stronger matched-output comparison did not establish the prescribed native advantage.

metric: effect MAE; unit: A; baseline: 2.764414002; candidate: 2.741013147; difference: -0.023400855; adjusted upper: -0.015322172; required upper below: -0.02; status: replacement criterion failed; qualification: This later result does not erase the v0.11 same-alpha comparisons; it answers a stronger comparator question on a new cohort.. [1]

### H13-NATIVE-ROTATION v0.13 Physical native

A conditional 34-parameter hidden rotation reduced effect MAE relative to an equal-input, equal-parameter output comparator on diagnostic 16/24 A confirmation.

metric: effect MAE; unit: A; baseline: 1.627005; candidate: 1.483341; difference: -0.143664; adjusted upper: -0.109109; bootstrap quantile: 0.9975; confirmation roots: 768; data: new diagnostic synthetic confirmation roots; commands 16/24 A; status: condition-specific diagnostic improvement; not adopted; qualification: Earlier development and calibration failed. Confirmation null upper 0.110818 A exceeded 0.1 A although its maximum mean point estimate 0.087614 A did not. These commands had prior adapter exposure. Equal parameter count does not prove identical function class or computation.. [1]


## D3 Original report records

### OPC-01 Frozen taper transfer to UK current forecasting

Candidate US-fixed taper extrapolation; comparator capped persistence. Population and independence: chargers 249; sessions 1469; windows 16898; primary inference unit session; week/device sensitivity also reported.

metric: next-five-minute current MAE; unit: A; comparator value: 0.492; candidate value: 0.416; favorable direction: lower_is_better; reported difference: -0.0757; uncertainty: interval [-0.0917, -0.0605]; orientation candidate_minus_comparator; status reported_in_original_document; confidence level not established in the checked source passage; additional intervals: week [-0.0919, -0.0612]; device [-0.0947, -0.0588]; reported relative reduction percent: 15.4.

Scope: Retrospective geographic/operating transfer, not prospective deployment. 

Controls: Later locally trained recent-measurement residual is a separate study; restart windows were not improved.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 6, 24. [6, 49]

### OPC-02 Recent-measurement UK residual forecasting

Candidate recent current, age and trend residual; comparator locally retrained gated residual. Population and independence: heldout chargers 60; sessions 631; windows 3461; primary inference unit session; only 3 chargers/18 sessions were absent from every earlier project round.

metric: session-equal current MAE; unit: A; comparator value: 0.469401; candidate value: 0.407804; favorable direction: lower_is_better; difference from printed values: -0.061597; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 13.1.

metric: current MAE versus taper; unit: A; comparator value: 0.501052; candidate value: 0.407804; favorable direction: lower_is_better; difference from printed values: -0.093248; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 18.6.

Scope: Measured-current forecasting under eligible observed-history conditions. 

Controls: The local gated residual is the 13.1% comparator; taper is the distinct 18.6% comparator.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 8, 9, 24. [6, 49]

### OPC-03 UK severe-error and tail reductions

Candidate recent-measurement residual; comparator taper rule. Population and independence: sessions 631; windows 3461; primary inference unit same held-out session cohort as OPC-02.

metric: error at least 2 A; unit: percent; comparator value: 7.1; candidate value: 5.42; favorable direction: lower_is_better; difference from printed values: -1.68; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: 95th percentile absolute error; unit: A; comparator value: 3.046; candidate value: 2.117; favorable direction: lower_is_better; difference from printed values: -0.929; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Same-cohort tail evidence, not a separate experiment from the field MAE result. 

Controls: No general tail guarantee or fault-label validation is provided.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 8, 24. [6, 49]

### OPC-04 Predicting large current drops

Candidate two-stage drop classifier; comparator training-prevalence probability. Population and independence: primary inference unit held-out UK charger/session cohort; event denominators are not separately specified in the headline passage.

metric: Brier score; unit: probability-squared; comparator value: 0.083; candidate value: 0.047; favorable direction: lower_is_better; difference from printed values: -0.036; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: precision; unit: percent; candidate value: 75.4; favorable direction: higher_is_better; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: recall; unit: percent; candidate value: 54.9; favorable direction: higher_is_better; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: average precision; unit: fraction; candidate value: 0.648; favorable direction: higher_is_better; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Prediction of at least 2 A current drops; not causal fault diagnosis. 

Controls: The comparator is constant prevalence, not a strongest alternative drop classifier.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 8, 24. [6, 49]

### OPC-05 Robust BMS effect inference and interval width

Candidate heavy-tailed BMS observation treatment; comparator standard BMS treatment. Population and independence: synthetic roots 1152; conditions 6; primary inference unit physical root; two effects and condition views remain linked.

metric: effect MAE; unit: A; comparator value: 0.827; candidate value: 0.759; favorable direction: lower_is_better; difference from printed values: -0.068; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: mean interval width; unit: A; comparator value: 10.803; candidate value: 7.091; favorable direction: lower_is_better; difference from printed values: -3.712; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: joint coverage; unit: percent; comparator value: 97; candidate value: 95.1; favorable direction: target_coverage_with_width_tradeoff; difference from printed values: -1.9; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Point error and width improved with pooled coverage near the stated target. Coverage decreased from 97.0% and is reported alongside the width gain.

Controls: Law-shift coverage was 91.1%; this is not uniform conditional coverage.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 8, 19, 25. [6, 49]

### OPC-06 Independent acceptance sensing improves selective sign reports

Candidate independent P measurement, noise SD 1 A; comparator extra-history sensing at the same unit sensor cost. Population and independence: effects 2304; primary inference unit physical scenarios; paired effects must not be treated as independent roots; paired report overlap both policies report 440; extra history only 102; P measurement only 326; errors on shared reports extra history 5; errors on shared reports P measurement 2.

metric: sign report coverage; unit: percent; comparator value: 23.52430556; candidate value: 33.24652778; favorable direction: higher_is_better; difference from printed values: 9.722222222; uncertainty: interval [7.94, 11.46]; orientation candidate_minus_comparator_percentage_points; status reported_in_original_document; confidence level not established in the checked source passage; unit percentage_points; method paired, condition-stratified intervals; source passage Physical report p.11, Sensor witness and sensitivity of the result.

metric: error among reported signs; unit: percent; comparator value: 3.505535055; candidate value: 1.305483029; favorable direction: lower_is_better; difference from printed values: -2.200052027; uncertainty: interval [-3.87, -0.57]; orientation candidate_minus_comparator_percentage_points; status reported_in_original_document; confidence level not established in the checked source passage; unit percentage_points; method paired, condition-stratified intervals; source passage Physical report p.11, Sensor witness and sensitivity of the result.

metric: reported signs; unit: count; comparator value: 542; candidate value: 766; favorable direction: higher_is_better; difference from printed values: 224; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: wrong reported signs; unit: count; comparator value: 19; candidate value: 10; favorable direction: lower_is_better; difference from printed values: -9; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Synthetic information-acquisition comparison with stated sensor noise and cost. This comparison adds an observation. It does not isolate a better model under identical information.

Controls: Pre-taper history reports 808 signs with 16 errors; it has higher coverage than P sensing but higher conditional error.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 10, 11, 19, 24. [6, 49]

### OPC-07 Residual on direct physics improves both-sign recovery

Candidate physical inversion plus linear residual; comparator physical inversion. Population and independence: fresh roots per law 1536; eligible base pairs 256; eligible two term pairs 260; primary inference unit root; accuracy restricted to eligible opposing-effect pairs.

metric: base-law both-sign accuracy; unit: percent; comparator value: 73.8; candidate value: 80.9; favorable direction: higher_is_better; difference from printed values: 7.1; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: two-term-law both-sign accuracy; unit: percent; comparator value: 43.1; candidate value: 56.2; favorable direction: higher_is_better; difference from printed values: 13.1; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Specific sign-recovery gains on simulated nominal and separate two-term laws. 

Controls: Frozen target axes recovered both signs on 0/256 and 0/260; the gain belongs to physics plus residual, not uniquely to neural axes.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 10, 11, 19, 24. [6, 49]

### OPC-08 Additional P measurement improves P-effect accuracy

Candidate independent P sensor; comparator history-only estimator in the ordinary-root comparison. Population and independence: ordinary roots 2048; primary inference unit root.

metric: P-effect MAE; unit: A; comparator value: 1.521; candidate value: 0.788; favorable direction: lower_is_better; difference from printed values: -0.733; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: factual MAE; unit: A; comparator value: 0.42; candidate value: 0.495; favorable direction: lower_is_better; difference from printed values: 0.075; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Additional information helps the P-effect target. 

Controls: Factual prediction worsens; this is not a simultaneous overall-accuracy improvement.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 20. [6, 49]

### OPC-09 Batch gain plus diversity at a fixed label budget

Candidate batch retraining-gain model plus diversity; comparator uniform random acquisition. Population and independence: evaluation pools 6; acquired roots 819; updates 200; primary inference unit independent pool; test roots nested within the evaluated designs.

metric: OOD MAE at fixed updates; unit: A; comparator value: 0.792; candidate value: 0.739; favorable direction: lower_is_better; difference from printed values: -0.053; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 6.7.

metric: warmed equal-time MAE; unit: A; comparator value: 0.792; candidate value: 0.755; favorable direction: lower_is_better; reported difference: -0.037; uncertainty: interval [-0.063, -0.013]; orientation candidate_minus_comparator; status reported_in_original_document; confidence level not established in the checked source passage.

Scope: Reusable scorer with its development cost accounted for separately. 

Controls: Gain-only is 0.823 A. Charging first scorer-development cost to a single short run eliminates the claimed efficiency advantage.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 8, 9, 19, 25. [6, 49]

### OPC-10 Frozen acquisition scorer under a new battery law

Candidate frozen batch-gain plus diversity; comparator uniform random acquisition. Population and independence: evaluation pools 6; acquired roots 819; improved pools 4; primary inference unit pool.

metric: OOD MAE; unit: A; comparator value: 0.8469; candidate value: 0.7626; favorable direction: lower_is_better; difference from printed values: -0.0843; uncertainty: interval [-0.1668, -0.0009]; orientation candidate_minus_comparator; status reported_in_original_document; confidence level not established in the checked source passage; reported relative reduction percent: 9.96; pool sign flip p value: 0.156.

Scope: New-law, fixed-budget evidence with reused scorers. 

Controls: Only 4/6 pools improve; exact sign-flip evidence is weaker than the printed root-bootstrap interval. No unique annotation-saving rate is established.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 11, 19, 25. [6, 49]

### OPC-11 Shared physical state with coordinate-swap supervision

Candidate SharedSwap; comparator LegacyAllEdges. Population and independence: base law ood roots 10368; training seeds 3; primary inference unit physical root; seeds are fixed model repeats.

metric: OOD factual MAE at equal updates; unit: A; comparator value: 0.667041; candidate value: 0.446862; favorable direction: lower_is_better; difference from printed values: -0.220179; uncertainty: interval [0.206, 0.233]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level not established in the checked source passage; reported relative reduction percent: 33.

metric: gain versus SharedEdges; unit: A; favorable direction: lower_is_better; reported difference: 0.051; uncertainty: interval [0.048, 0.055]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level not established in the checked source passage.

Scope: Canonical synthetic run at equal update count; F and J registered claims passed. 

Controls: Untrained matched 256-candidate physics: 0.446429 A; larger inverse: 0.400061 A. Equal-CPU composite claims fail. Both-sign/null/mediation claims fail.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 12, 19, 20. [6, 49]

### OPC-12 Same-case joint sign and factual gain

Candidate SharedSwap; comparator SharedEdges. Population and independence: base eligible roots 2228; alternate eligible roots 1965; primary inference unit eligible root with cause-pair groups equally weighted.

metric: joint wins minus joint losses; unit: percentage points; favorable direction: higher_is_better; reported difference: 3.76; uncertainty: interval [2.85, 4.65]; orientation candidate_net_gain; status reported_in_original_document; confidence level not established in the checked source passage; joint win percent: 6.4; joint loss percent: 2.64.

Scope: Gain requires both opposite signs newly correct and factual improvement at least 0.10 A on the same eligible root. 

Controls: Different comparator and eligible population from the 33% OOD MAE claim; larger inverse is stronger on base-law both-sign accuracy.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 12, 13, 20. [6, 49]

### OPC-13 Adaptive dense search cost-quality tradeoff

Candidate expand half of cases to dense search; comparator uniform 4096-continuous-candidate search. Population and independence: primary inference unit whole-test CPU run; shuffled blocks of 48 used for allocation; candidate counts 1024 or 4096 continuous candidates plus 72 discrete candidates.

metric: median whole-test CPU time; unit: s; comparator value: 6.42; candidate value: 4.77; favorable direction: lower_is_better; difference from printed values: -1.65; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 25.7.

metric: effect MAE; unit: A; comparator value: 0.7652; candidate value: 0.7708; favorable direction: lower_is_better; difference from printed values: 0.0056; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Shared-host measured cost-quality tradeoff. 

Controls: Count-matched uniform contrast is uncertain: delta -0.0416 A, interval [-0.0846,+0.0023]. Lower time comes with slightly higher error.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 10, 25. [6, 49]

### OPC-14 Targeted rank-two correction of the native model

Candidate targeted rank-two additive correction; comparator frozen native predictor. Population and independence: high supply challenge roots 2048; final total roots 7168; primary inference unit root; three fixed seeds.

metric: high-supply factual MAE; unit: A; comparator value: 3.308471; candidate value: 2.811396; favorable direction: lower_is_better; difference from printed values: -0.497075; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: roots improved at least 0.10 A; unit: percent; candidate value: 91.46; favorable direction: higher_is_better; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: roots worsened at least 0.10 A; unit: percent; candidate value: 1.46; favorable direction: lower_is_better; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Finite challenge improvement over the original neural predictor. 

Controls: Generic-read/generic-write 2.390 A and full-history boosting 1.489 A are stronger. All four primary composite claims fail; 97.46% of aggregate gain is common-level correction.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 14, 15, 20. [6, 49]

### OTW-01 Office 1 command-response current forecasting

Candidate physics plus residual boosting; comparator physics predictor. Population and independence: sessions 698; events 4816; weeks 85; primary inference unit session with within-session event averaging.

metric: current MAE; unit: A; comparator value: 3.706; candidate value: 1.607; favorable direction: lower_is_better; reported difference: 2.099; uncertainty: interval [1.695, 2.554]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95; reported relative reduction percent: 56.64.

Scope: Observed issued-command response at +4/+12/+24 seconds under stated eligibility. 

Controls: Downward gain +3.085 A; upward gain -0.102 A. This is not alternate dispatch-policy deployment.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 24, 25. [7, 49]

### OTW-02 JPL command-response current forecasting

Candidate physics plus residual boosting; comparator physics predictor. Population and independence: sessions 310; events 6237; weeks 25; primary inference unit session.

metric: current MAE; unit: A; comparator value: 1.968; candidate value: 1.626; favorable direction: lower_is_better; reported difference: 0.342; uncertainty: interval [0.228, 0.483]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95; reported relative reduction percent: 17.4.

Scope: External-site observed-current prediction. 

Controls: Upward gain -0.169 A, downward gain +0.837 A; direction-aware rule is still better on JPL.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 24, 25. [7, 49]

### OTW-03 JPL direction-dependent residual use

Candidate physics on upward and residual boosting on downward commands; comparator always use residual boosting. Population and independence: sessions 310; events 6237; upward events 2966; downward events 3271; primary inference unit session.

metric: current MAE gain; unit: A; favorable direction: lower_is_better; reported difference: 0.081; uncertainty: interval [0.046, 0.113]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

Scope: JPL-specific conditional-routing improvement. 

Controls: Office 1 difference includes zero; Caltech worsens by 0.398 A.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 25. [7, 49]

### OTW-04 Caltech sixty-minute departure probability

Candidate personal-history GBDT; comparator original report reference at Brier 0.0975; exact implementation not named in the cited passage. Population and independence: sessions 1252; prediction occasions 5042; primary inference unit week-resampled evaluation; repeated occasions within sessions.

metric: Brier score; unit: probability-squared; comparator value: 0.0975; candidate value: 0.0903; favorable direction: lower_is_better; reported difference: 0.00716; uncertainty: interval [0.00479, 0.00954]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

Scope: Only information available by forecast time is eligible. 

Controls: JPL population logistic 0.0670 is better than history GBDT 0.0797. Exact baseline implementation should retain its source label rather than be renamed as a constant.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 5. [7, 49]

### OTW-05 Caltech five-minute current residual

Candidate historical-current residual GBDT; comparator persistence. Population and independence: sessions 83; windows 4839; primary inference unit session; windows are repeated.

metric: five-minute current MAE; unit: A; comparator value: 0.4143; candidate value: 0.3933; favorable direction: lower_is_better; difference from printed values: -0.021; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Observed-current prediction on the early five-minute cohort. 

Controls: Logged-pilot clipping is worse at 1.1740 A; this horizon/cohort is different from OTW-01/02.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 5. [7, 49]

### OTW-06 JPL five-minute current residual

Candidate historical-current residual GBDT; comparator persistence. Population and independence: sessions 400; windows 31216; primary inference unit session.

metric: five-minute current MAE; unit: A; comparator value: 0.676; candidate value: 0.6584; favorable direction: lower_is_better; difference from printed values: -0.0176; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Early JPL five-minute measured-current evaluation. 

Controls: No uncertainty interval or strongest-comparator claim is given for this difference in the cited passage.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 5. [7, 49]

### OTW-07 Integrated energy prediction on metered Caltech sessions

Candidate residual forecasting path; comparator reference at integrated-energy MAE 0.288 kWh; exact implementation not named in the cited passage. Population and independence: sessions 70; primary inference unit session with usable voltage and energy meters.

metric: integrated energy MAE; unit: kWh; comparator value: 0.288; candidate value: 0.241; favorable direction: lower_is_better; difference from printed values: -0.047; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Meter-available subset; prediction of integrated energy, not delivered-policy gain. 

Controls: The passage does not provide a named strongest comparator or confidence interval.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 5. [7, 49]

### OTW-08 Dwell interval score improvement with coverage tradeoff

Candidate combined correction and interval expansion; comparator original interval forecast. Population and independence: caltech sessions 1829; jpl sessions 3086; primary inference unit session.

metric: Caltech nominal-80 interval score; unit: min; comparator value: 709.2; candidate value: 657.3; favorable direction: lower_is_better; difference from printed values: -51.9; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 7.32.

metric: JPL nominal-80 interval score; unit: min; comparator value: 988.1; candidate value: 780.5; favorable direction: lower_is_better; difference from printed values: -207.6; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 21.01.

metric: Caltech empirical coverage; unit: percent; comparator value: 60; candidate value: 66.8; favorable direction: target_80_percent; difference from printed values: 6.8; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: JPL empirical coverage; unit: percent; comparator value: 74.5; candidate value: 81.7; favorable direction: target_80_percent; difference from printed values: 7.2; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Reported interval score and coverage must both remain visible. 

Controls: Correction alone at Caltech scores 649.3 and expansion alone at JPL 770.8; the combination does not beat both components.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 7. [7, 49]

### OTW-09 Training intervention loss in a fixed four-dimensional subspace

Candidate same 4D Transformer with intervention supervision; comparator same model without intervention loss. Population and independence: heldout acn sim pairs 1536; primary inference unit paired simulated intervention case.

metric: change-magnitude MAE; unit: A; comparator value: 0.558; candidate value: 0.445; favorable direction: lower_is_better; difference from printed values: -0.113; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 20.3.

Scope: Positive, negative and null synthetic battery interventions. 

Controls: Observable ridge is 0.712 A; full donor-state transfer is 0.444 A. 4D-vs-full-state contrast -0.0007 A, CI [-0.0015,+0.0001].

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 7. [7, 49]

### OTW-10 Censored observation handling versus meter-as-point-label

Candidate censored wall-time observer; comparator treat meter as exact point label. Population and independence: train sessions 4096; test sessions 7168; conditions 7; observer seed runs 43; primary inference unit synthetic session; same sessions reused across observers and conditions.

metric: latent-current MAE; unit: A; comparator value: 6.048; candidate value: 1.853; favorable direction: lower_is_better; difference from printed values: -4.195; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: nominal-80 interval coverage; unit: percent; candidate value: 94.5; favorable direction: coverage_and_width_tradeoff; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Censoring improves latent-current reconstruction in the specified simulation. 

Controls: Censored opportunity clock is 1.854 A; roughly 69% gain belongs to censoring, not changing clocks.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 16. [7, 49]

### OTW-11 Censoring-aware loss in the same small LSTM

Candidate 820-parameter LSTM with censoring-aware loss; comparator same LSTM with point-label treatment. Population and independence: primary inference unit synthetic session; exact N not stated in cited paragraph.

metric: normal latent-current MAE; unit: A; comparator value: 5.031; candidate value: 2.455; favorable direction: lower_is_better; difference from printed values: -2.576; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: A training-loss comparison within the neural family. 

Controls: Simple statistical EM scores 1.934 A, stronger than the neural candidate.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 14. [7, 49]

### OTW-12 Physical transition plus LSTM on small Caltech traces

Candidate transition-conditioned LSTM combination; comparator persistence. Population and independence: caltech traces 46; windows 302; primary inference unit trace; overlapping windows are not independent scenes.

metric: current MAE; unit: A; comparator value: 0.945; candidate value: 0.733; favorable direction: lower_is_better; difference from printed values: -0.212; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 22.48.

Scope: Small measured-trace forecast evaluation. 

Controls: Physics alone is 0.785 A. Incremental LSTM-vs-physics CI includes zero; 22.48% belongs to the full combination.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 16. [7, 49]

### OTW-13 Initial selective repair versus matched joint correction

Candidate selective behavioral/physical repair; comparator joint correction with same observations and update budget. Population and independence: heldout vehicle units 4096; support cases 512; primary inference unit panel with seeds averaged before 2000 paired panel bootstrap resamples.

metric: unmet energy; unit: kWh/session; comparator value: 8.8827; candidate value: 8.8373; favorable direction: lower_is_better; reported difference: 0.0454; uncertainty: interval [0.0246, 0.0672]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

metric: additional electricity cost; unit: USD/vehicle; favorable direction: lower_is_better; reported difference: 0.0129; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Same-information and same-budget initial simulated control. 

Controls: Below the 0.10 kWh adoption target. Repeated futures on fixed support reduce the original gain to about 0.0076/0.0077 kWh.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 5. [7, 49]

### OTW-14 Conditional 38-action selector versus strongest fixed action

Candidate frozen 38-action selector; comparator development-selected fixed H@0.735. Population and independence: confirmation panels per trial 128; stress panels per trial 32; cases per panel 8; future days per case 16; vehicles per future day 8; primary inference unit panel; trial stages share sources and are not pooled.

metric: unmet-energy reduction; unit: kWh/session; favorable direction: lower_is_better; reported difference: 0.0589; uncertainty: interval [0.05, 0.0681]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

metric: gain over frequency-matched cyclic reassignment; unit: kWh/session; favorable direction: lower_is_better; reported difference: 0.0929; uncertainty: interval [0.0829, 0.1031]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

Scope: Conditional action-to-case matching has measurable value in the registered trials. 

Controls: Cost/equipment criteria pass, but the 0.10 kWh adoption threshold is missed. Matching correction intensity makes the original H/P coordinate advantage uncertain.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 10. [7, 49]

### OTW-15 Tariff candidate versus same-information joint correction

Candidate tariff-aware candidate; comparator joint policy with the same information and update budget. Population and independence: confirmation design panels 128; primary inference unit panel; section includes separate revision-stage futures and stress samples.

metric: unmet energy; unit: kWh/session; comparator value: 8.8687; candidate value: 8.7985; favorable direction: lower_is_better; reported difference: 0.0702; uncertainty: interval [0.0617, 0.0785]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

Scope: Conditional four-hour tariff-control comparison. 

Controls: The candidate does not meet 0.10 kWh improvement against all required references. A slack competitor has greater gain than v2 but greater cost.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 8. [7, 49]

### OTW-16 Small daily reallocation meets its own energy and tail requirements

Candidate at most two exchanges per day; comparator previous policy mixture. Population and independence: train days 768; development days 240; calibration days 288; normal holdout days 1280; stress holdout days 768; vehicles per day 8; learning seeds 5; primary inference unit heldout day.

metric: normal unmet energy; unit: kWh/session; comparator value: 8.451598; candidate value: 8.445336; favorable direction: lower_is_better; reported difference: 0.006262; uncertainty: interval [0.00441, 0.008196]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

metric: stress unmet energy; unit: kWh/session; comparator value: 8.908814; candidate value: 8.900645; favorable direction: lower_is_better; reported difference: 0.008169; uncertainty: interval [0.005995, 0.01065]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

metric: normal worst-decile loss; unit: kWh; comparator value: 1.58435; candidate value: 1.569732; favorable direction: lower_is_better; difference from printed values: -0.014618; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: stress worst-decile loss; unit: kWh; comparator value: 1.850168; candidate value: 1.836192; favorable direction: lower_is_better; difference from printed values: -0.013976; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: The original report explicitly states that the energy and tail-loss requirements for this particular study passed. This original daily-reallocation study is distinct from the later v0.16 information-query router. Its pass and the later router no-adoption decision are compatible.

Controls: Absolute energy gains are only 6-8 Wh/vehicle; cost rises by 0.001128/0.001326 USD. Direction-specific-vs-single-risk-score CI includes zero; phase-aware sLLF supplies more energy at greater cost.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 16. [7, 49]

### OTW-17 Site-recalibrated historical schedule replay

Candidate site-recalibrated policy; comparator reference schedule policy in the request-based replay. Population and independence: nrel sessions 1310; caltech sessions 954; jpl sessions 726; primary inference unit historical session with site-level recalibration; no actual alternate-policy deployment.

metric: NREL unmet gain; unit: kWh/session; favorable direction: lower_is_better; reported difference: 0.0668; uncertainty: interval [0.0487, 0.0841]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

metric: Caltech unmet gain; unit: kWh/session; favorable direction: lower_is_better; reported difference: 0.0126; uncertainty: interval [0.0022, 0.0236]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

metric: JPL unmet gain; unit: kWh/session; favorable direction: lower_is_better; reported difference: 0.1353; uncertainty: interval [0.0832, 0.1892]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

Scope: Historical request-based offline schedule replay after site recalibration. 

Controls: Unadapted policy loses; historical-delivery targets give different gains. A ten-minute Caltech delay changes gain to -0.0063 [-0.0175,+0.0062].

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 13. [7, 49]

### OTW-18 Registered integrated FULL versus fixed correction

Candidate FULL integrated controller; comparator H@0.735 fixed dwell/request correction. Population and independence: normal panels 3212; stress panels 3927; paired simulated session positions 913792; primary inference unit independent panel; session outcome positions include paired repeated worlds/futures.

metric: normal unmet gain; unit: kWh/session; favorable direction: lower_is_better; reported difference: 0.1969; uncertainty: interval [0.1908, 0.2027]; orientation comparator_minus_candidate; status reported_in_original_document; confidence level 0.95.

metric: stress unmet gain; unit: kWh/session; favorable direction: lower_is_better; reported difference: 0.1293; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: normal added cost; unit: USD/session; favorable direction: lower_is_better; reported difference: 0.0272; uncertainty: interval [0.0258, 0.0285]; orientation candidate_minus_comparator; status reported_in_original_document; confidence level 0.95.

Scope: Formal H-relative aggregate gains in the registered simulator. 

Controls: Normal cost simultaneous upper 0.0292 USD exceeds 0.02 limit. P0M/P0T have lower deficit in all 18 conditions. Corrected individual harm remains above the 18% cap.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 23, 28. [7, 49]

### OTW-19 Compiled local controller kernel latency

Candidate local C++ kernel with saved lookup tables and graph weights; comparator no speedup comparator in this measurement. Population and independence: normal replans 9663; stress replans 8954; days per environment 48; primary inference unit timed replan; repeated replans within days.

metric: normal p50/p95/p99; unit: microseconds; favorable direction: lower_is_better; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; values: [3.6, 11.6, 27.4].

metric: stress p50/p95/p99; unit: microseconds; favorable direction: lower_is_better; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; values: [3.3, 10.5, 33].

Scope: Local kernel timing, an implementation capability rather than a statistical policy improvement. 

Controls: Excludes networking, physical response and external public solvers. No end-to-end latency or deployment throughput claim follows.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 25. [7, 49]

### OMP-01 U-Net ResNet-18 original-mask refinement

Candidate model-specific selected inflation and learned acceptance configuration; comparator original frozen U-Net ResNet-18 mask. Population and independence: development frames 16; development contexts 2; valid pixels 39319840; positive pixels 431319; semantic regions 65; independent confirmation evaluations 0; primary inference unit context/scene for generalization; pooled pixels are the descriptive metric denominator.

metric: pooled pixel F1; unit: percent; comparator value: 82.9016; candidate value: 84.1272; favorable direction: higher_is_better; difference from printed values: 1.2256; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative gain percent: 1.48.

metric: false-negative pixels; unit: count; comparator value: 102505; candidate value: 74020; favorable direction: lower_is_better; difference from printed values: -28485; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: precision; unit: percent; comparator value: 90.8467; candidate value: 85.4564; favorable direction: higher_is_better; difference from printed values: -5.3903; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Retrospective development maximum on the same FULL16 population; the exact policy determines every metric in the row. 59 current-role frames had historical R7 exposure. New correction headline uses one seed; frozen backbone scores average three seeds. No independent-scene confidence interval.

Controls: Raw-threshold F1 84.7901 and other-model donor union 85.6088 exceed the learned headline.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 1, 3, 10, 11. [8, 49]

### OMP-02 DeepLabv3 ResNet-50 original-mask refinement

Candidate model-specific selected inflation and learned acceptance configuration; comparator original frozen DeepLabv3 ResNet-50 mask. Population and independence: development frames 16; development contexts 2; valid pixels 39319840; positive pixels 431319; semantic regions 65; independent confirmation evaluations 0; primary inference unit context/scene for generalization; pooled pixels are the descriptive metric denominator.

metric: pooled pixel F1; unit: percent; comparator value: 81.5363; candidate value: 83.0793; favorable direction: higher_is_better; difference from printed values: 1.543; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative gain percent: 1.89.

metric: false-negative pixels; unit: count; comparator value: 97655; candidate value: 78073; favorable direction: lower_is_better; difference from printed values: -19582; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: precision; unit: percent; comparator value: 86.1905; candidate value: 84.294; favorable direction: higher_is_better; difference from printed values: -1.8965; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Retrospective development maximum on the same FULL16 population; the exact policy determines every metric in the row. 59 current-role frames had historical R7 exposure. New correction headline uses one seed; frozen backbone scores average three seeds. No independent-scene confidence interval.

Controls: Raw-threshold F1 84.2312 exceeds the learned headline.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 1, 3, 10, 11. [8, 49]

### OMP-03 SegFormer MiT-B0 original-mask refinement

Candidate model-specific selected inflation and learned acceptance configuration; comparator original frozen SegFormer MiT-B0 mask. Population and independence: development frames 16; development contexts 2; valid pixels 39319840; positive pixels 431319; semantic regions 65; independent confirmation evaluations 0; primary inference unit context/scene for generalization; pooled pixels are the descriptive metric denominator.

metric: pooled pixel F1; unit: percent; comparator value: 83.2248; candidate value: 86.1694; favorable direction: higher_is_better; difference from printed values: 2.9446; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative gain percent: 3.54.

metric: false-negative pixels; unit: count; comparator value: 107216; candidate value: 70075; favorable direction: lower_is_better; difference from printed values: -37141; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: precision; unit: percent; comparator value: 93.2555; candidate value: 88.729; favorable direction: higher_is_better; difference from printed values: -4.5265; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Retrospective development maximum on the same FULL16 population; the exact policy determines every metric in the row. 59 current-role frames had historical R7 exposure. New correction headline uses one seed; frozen backbone scores average three seeds. No independent-scene confidence interval.

Controls: Raw-threshold F1 88.4723 exceeds the learned headline.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 1, 3, 10, 11. [8, 49]

### OMP-04 TP-preserving false-positive cleanup under historical selection rules

Candidate selected three-seed residual ensemble; comparator fixed two-pixel inflation. Population and independence: development frames 16; development contexts 2; valid pixels 39319840; positive pixels 431319; semantic regions 65; independent confirmation evaluations 0; primary inference unit context/scene for generalization; pooled pixels are the descriptive metric denominator.

metric: U-Net F1; unit: percent; comparator value: 82.3435; candidate value: 82.3679; favorable direction: higher_is_better; difference from printed values: 0.0244; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; fp removed: 264.

metric: DeepLabv3 F1; unit: percent; comparator value: 81.0836; candidate value: 81.1451; favorable direction: higher_is_better; difference from printed values: 0.0615; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; fp removed: 685.

metric: SegFormer F1; unit: percent; comparator value: 84.6546; candidate value: 84.6596; favorable direction: higher_is_better; difference from printed values: 0.005; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; fp removed: 52.

Scope: Fixed-two-pixel true-positive identities retained; region coverage and miss80 recovery unchanged. 

Controls: These small constrained gains are separate from unconstrained maxima. First-seed loss advantages can disappear after ensemble selection; YOLO filter fails STRICT_R2.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source pages 23. [8, 49]

### OPR-01 Foundation synthetic residual forecast

Candidate hybrid Ridge residual; comparator constant velocity. Population and independence: generated scenes 240; test scenes 36; test tracks 108; exact endpoint valid tracks 105; primary inference unit scene.

metric: ADE; unit: m; comparator value: 5.7126; candidate value: 4.1502; favorable direction: lower_is_better; reported difference: -1.5625; uncertainty: interval [-2.2268, -1.0037]; orientation candidate_minus_comparator; status reported_in_original_document; confidence level 0.95; reported relative reduction percent: 27.35.

metric: FDE; unit: m; comparator value: 15.7121; candidate value: 11.3329; favorable direction: lower_is_better; reported difference: -4.3792; uncertainty: interval [-6.1713, -2.8473]; orientation candidate_minus_comparator; status reported_in_original_document; confidence level 0.95; reported relative reduction percent: 27.87.

Scope: Toy synthetic foundation v0.1, distinct from this research suite's v0.01 and original P77. 

Controls: Constant acceleration is stronger than CV at 4.4420/12.1447 m; a paired hybrid-versus-CA interval is not supplied. Hybrid miss@2m is 95.24%.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source sections §6. [9, 49]

### OPR-02 ETH/UCY selective residual versus recent constant velocity

Candidate GT-free selective hybrid; comparator recent constant velocity. Population and independence: scenes 5; overlapping windows 4419; restored near stop windows 679; primary inference unit scene/person group; five scenes were repeatedly inspected during development.

metric: scene-macro ADE; unit: m; comparator value: 0.588375; candidate value: 0.587089; favorable direction: lower_is_better; reported difference: -0.001285; uncertainty: interval [-0.004672, 0.001584]; orientation candidate_minus_comparator; status reported_in_original_document; confidence level 0.95.

Scope: Exploratory field pedestrian prediction, not a fresh final holdout. 

Controls: Always Ridge, selected Ridge and social Ridge are worse than recent CV. The selective interval includes zero.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source sections §8 E3, §8 E4/E7/E8. [9, 49]

### OPR-03 Calibrated toy planning risk-progress tradeoff

Candidate calibrated hybrid; comparator constant-velocity point forecast. Population and independence: generated scenes 1800; generator seeds 5; heldout planning scenes 270; primary inference unit scene.

metric: false-greenlight proxy events; unit: count; comparator value: 8; candidate value: 0; favorable direction: lower_is_better; difference from printed values: -8; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: mean progress; unit: m; comparator value: 22.38; candidate value: 19.67; favorable direction: higher_is_better; difference from printed values: -2.71; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Three-second straight-line four-action toy planner with point-circle proximity geometry. 

Controls: Uncalibrated hybrid is 5/270 and 22.22 m. Lower observed risk costs progress; 0/270 is not proof of zero risk or a safety certificate.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source sections §9. [9, 49]

### OPR-04 Historical P77 trajectory result

Candidate historical hybrid residual trajectory predictor; comparator historical constant-velocity reference. Population and independence: source scenarios 1000; total tracks 4493; selected test tracks 704; primary inference unit historical scenario/track split not independently reconstructed.

metric: minADE; unit: m; candidate value: 7.32; favorable direction: lower_is_better; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 22.17.

metric: minFDE; unit: m; candidate value: 20.544; favorable direction: lower_is_better; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage; reported relative reduction percent: 19.77.

Scope: The interim report records earlier unofficial WOMD-validation-derived results; current foundation is not its reproduction. 

Controls: Miss@2m and pedestrian/cyclist slices worsen, original decision REVIEW. Missing source/checkpoint and validation-exposure audit remain material.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source sections §2. [9, 49]

### OPR-05 Scene-shift calibration failure preserved as a design result

Candidate selected Ridge global or speed-binned calibration; comparator CV global calibration. Population and independence: scenes 5; eth windows 67; primary inference unit scene; windows overlap.

metric: ETH radial coverage, global; unit: percent; comparator value: 32.84; candidate value: 37.31; favorable direction: target_90_percent; difference from printed values: 4.47; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

metric: ETH radial coverage, speed-binned; unit: percent; comparator value: 32.84; candidate value: 41.79; favorable direction: target_90_percent; difference from printed values: 8.95; uncertainty: interval not specified; orientation not specified; status not_reported_for_this_contrast_in_cited_passage.

Scope: Both variants remain far below nominal 90% under cross-scene shift. 

Controls: UNIV coverage near 99.2% comes with larger radius. Nominal conformal target is not demonstrated scene-conditional coverage.

Evidence level: original report checked; original raw predictions were not recomputed for this index. Source sections §8 E6. [9, 49]

# Appendix E Mathematical interpretation and aggregation {#appendix-e}

## E1 Observational equivalence and a finite error bound

The physical counterexample in Chapter 5 contains two latent states that produce the same permitted observation h but different intervention effects, tau_1 and tau_2. Any deterministic estimator g(h) must return the same value for both states. The triangle inequality gives

$$
|\tau_1-\tau_2|\leq |g(h)-\tau_1|+|g(h)-\tau_2|.
$$

Consequently,

$$
\max\{|g(h)-\tau_1|,|g(h)-\tau_2|\}\geq\frac{|\tau_1-\tau_2|}{2}.
$$

Choosing the midpoint attains the bound for that pair. If the two effects have opposite signs and equal prior probability, an observation-only deterministic sign decision is correct on at most one of the two states. These statements concern the constructed pair and specified observation contract. They do not quantify how frequent such pairs are in real data or provide a lower bound for every different observation process. The numerical values in Chapter 5 are the original project's constructed example. [6]

## E2 The algebra of a subspace intervention

Let U have orthonormal columns, so U transpose U is the identity. With recipient representation h_r and donor representation h_d, the subspace replacement is

$$
h'=h_r+UU^{\mathsf T}(h_d-h_r).
$$

Projecting onto U gives U transpose h' equal to U transpose h_d. Projecting onto the orthogonal complement leaves the recipient component unchanged. The intervention therefore replaces one selected subspace while preserving its orthogonal complement algebraically. This does not ensure that the physical effect depends only on that subspace, that the edited representation lies on the model's training support, or that the alignment is causally unique. The random, orthogonal, output, support, and invariance controls in the project test additional hypotheses beyond this identity. [6, 25, 11]

## E3 Difference signs percentages and percentage points

For an error metric e with a positive comparator value, the relative reduction is

$$
100\frac{e_{\mathrm{comparator}}-e_{\mathrm{candidate}}}{e_{\mathrm{comparator}}}\%.
$$

This is distinct from the absolute difference e_candidate minus e_comparator in the metric's native unit. For an F1 fraction, the percentage-point difference is

$$
100(F1_{\mathrm{candidate}}-F1_{\mathrm{comparator}})\ \mathrm{pp}.
$$

Dividing that difference by the comparator fraction would produce a relative percentage change, which answers a different question. The report uses the measure recorded by the relevant study and does not replace a small absolute change with a large-sounding relative percentage without its denominator. A relative percentage is undefined or unstable when the comparator approaches zero.

## E4 Repeated conditions and scenario-level resampling

Suppose scenario i has K fixed checkpoints or conditions. If the protocol defines a within-scenario average contrast, it is

$$
d_i=\frac{1}{K}\sum_{k=1}^{K}\{L_{ik}(a)-L_{ik}(b)\},
\qquad \bar d=\frac{1}{n}\sum_{i=1}^{n}d_i.
$$

A scenario bootstrap samples n indices with replacement and recomputes the specified statistic while keeping all repeated observations of a selected scenario together. The stored procedures may calculate a nonlinear statistic or a maximum inside each resample, so their code must be followed rather than replacing every bound with a bootstrap of a simple grand mean. The number nK counts repeated measurements; it is not the number of independent scenarios. [11]

For TwinResolve, the relevant averaged comparison uses the three fixed checkpoint outcomes within each root. The selected one-sided quantile is 1-0.05/6. For MAPSCALE, F1 is first calculated from pooled counts within a scenario and condition, then aggregated under the prescribed condition set. For physical null protection, the maximum over the specified cell-command means is part of the relevant bound. These aggregation orders are retained in the reproducible calculation. [23, 47, 16]

## E5 Planning risk and changed-support headroom

Let b_i be the baseline action, a_i the selected action, m_i(a) the true minimum clearance margin, and p(a) the progress associated with action a. A newly unsafe choice is

$$
N_i=\mathbf 1\{m_i(b_i)\geq0,\ m_i(a_i)<0\}.
$$

Its empirical count is the sum of N_i; its empirical rate divides that count by the entire evaluated cohort. Mean progress is the cohort average of p(a_i), including distance from unsafe choices. It therefore cannot replace the risk endpoint.

The changed-support headroom statistic averages the attainable truth-safe improvement on the scenarios where the policy changed the action, with the full cohort in the denominator. It describes how much safe progress was available within the changed support. It is not minimum physical clearance and does not imply that the selected action actually realized all of the available safe gain. The exact action-menu calculation is in the saved evaluation implementation. [48, 11]

## E6 Scope of theoretical statements

The equations above explain recorded definitions and elementary consequences of stated assumptions. They do not supply a new guarantee of causal identification, distribution-free planning safety, global optimal information acquisition, or operation outside the evaluated population. The piecewise charging law and constrained correction in Chapters 5 and 6 depend on their physical assumptions. The literature's theoretical claims remain attached to its own algorithms and conditions. [24, 25, 27, 26, 28, 30]

A common asymptotic time and memory analysis for every algorithm is not currently available. Model dimensions, action counts, candidate counts, future budgets, and measured call reductions are reported where recorded. Extending those facts into full complexity and scalability claims requires the additional analysis and measurements identified in Chapter 13.

# Appendix F Reproduction procedures and artifact identities {#appendix-f}

## F1 Establish the source baseline

Use the repository at tag v0.16.0 and commit f0eaa04089cb1f30ee281dfe84165861cd914af7. Match the source archive or checkout to its manifest before running numerical checks. Preserve the original result directory. A deliberately edited file requires a new identity and review of the affected claims; regenerating a checksum manifest alone does not validate the changed science. [20, 72]

The following commands reproduce the operations documented by the frozen repository. Paths in angle-free examples are user-selected locations. They do not refer to directories bundled with this report. [21]

## F2 Verify packaged files

From the repository root with Python 3.11 or later:

```bash
python study/code/verify_bundle.py
```

This uses the standard library and checks the packaged study against its contents manifest. A successful identity check is not a model performance evaluation.

## F3 Recompute saved-data evidence

The release audit uses Python 3.12 and the lightweight dependency set:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-ci.txt
python tools/verify_evidence.py --study-dir study --report build/verification.json
```

The verifier checks manifest completeness, JSON and NPZ constraints, Python syntax, the 223-check audit, and saved diagnostics on a temporary copy. Numerical diagnostics use absolute and relative tolerance 1e-10; the receipt separately records exact equality. It checks the source study again afterward. No fitted experiment model, simulator process, GPU, or compiler is required for this saved-data audit. [72]

For a direct audit, use an unused copy destination because the underlying command writes the audit and diagnostic outputs:

```bash
cp -a study /tmp/worldmechanics-v016-audit
python /tmp/worldmechanics-v016-audit/code/audit.py
```

Report a newly completed audit with its own time, environment, and revision. Do not relabel the historical receipt as a new execution.

## F4 Restore dependencies and regenerate experiments

Keep the 15 original dependency archives beneath one parent directory. The v0.14 Core and PrePlan archives must be in the same subdirectory. Their names and expected SHA-256 values are recorded in study/INPUT_SHA256.json. A missing or mismatched archive prevents a valid full regeneration. [73, 71]

```bash
python -m pip install -r study/requirements.txt
python study/code/reproduce.py /path/to/worldmechanics_archives /path/to/new_run
```

The output path must be new or empty. The runner verifies archive hashes, reconstructs the inherited baseline, repeats the recorded baseline verification, fits and evaluates the new branches, runs the MAPSCALE follow-up, and audits the resulting saved data. Logs and outputs belong to the new run directory. Full regeneration is a materially larger operation than the saved-data audit. The reported numerical results refer to the preserved study executions. [69]

## F5 Compare regenerated results

```bash
python study/code/compare_runs.py study /path/to/new_run /path/to/replay_comparison.json
```

The comparison is limited to the JSON and array files selected by that implementation. The existing full-replay receipt records 11 JSON files, 327 array files, and 2,631 arrays with no mismatches. It does not establish bitwise equivalence for every platform, a new independent implementation, or field performance. [14, 21]

## F6 Portable collection

The portable collection's primary records are ORIGINALS_MANIFEST.json, PAYLOAD_MANIFEST.json, TRANSFER_VERIFICATION.json, and the receipts under portable/receipts. The complete archive collection has 16 original ZIP files because it includes the latest source archive in addition to the 15 dependencies. Exact per-file identities are retained in those machine-readable records. [74, 75, 15]

Table 44. F6 Portable collection

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| Portable payload | 3,922,722,816 | f3419e0970feffd52f7691deba81e2a0a7702c0292687cc02603915005f6f0dd |
| Release source ZIP | 17,597,694 | e52f2803da1a12ac3c8b38417344b240f5cc533bf57c59a947e23c2eddfc2fea |
| Original v0.16 ZIP | 17,525,643 | fa737831e43c116c06ceff6c97a59a988b44be6e932c029ccbdf2b1a1d7fa224 |
| Git bundle | Recorded in portable manifest | beb1053fdca34095a1f91a45254692a5468f056ef191857950c08427a32c0a80 |

The source ZIP and original v0.16 ZIP are distinct artifacts with different sizes and hashes. They should not be substituted on the assumption that a similar name implies identical contents. The report package contains the records and procedures, not the multi-gigabyte payload itself. [77, 74, 75]

## F7 Report and figure regeneration

The report package contains the English source, the exact extraction data for the numerical figures, plotting code, citation mapping, figure metadata, and verification records. Plots use saved values or deterministic aggregation of stored arrays. No new training, simulation roots, or bootstrap samples are introduced by the plotting step. The scripts use package-relative paths and the same hash-verified scientific inputs.

Numerical figure captions specify the cohort, unit, comparator, and interval direction. Conceptual diagrams are labeled as diagrams of recorded implementation or assumptions. They do not represent an additional system experiment.

# Appendix G Evidence gaps and additional work {#appendix-g}

## G1 Statistical documentation

Some original Physical intervals lack a fully specified confidence level or resampling family in the checked passage. Their numeric endpoints are retained as reported, without assigning an unsupported 95% label. Some large Twin forecast summaries also require the exact comparator, sample count, split, and uncertainty before being used as prominent performance claims. These are source-confirmation tasks, not evidence of a newly failed model. [49]

## G2 Historical motion result and field data quality

The P77 motion-data result remains historical. Its source code, checkpoint, precise exposure history, and official evaluation need reconstruction before it can be called currently reproduced. The separately implemented foundation and pedestrian experiments do not fill that gap automatically. [9]

For original field data, a common audit should connect the actual eligible cohort to its variable definitions, missingness, duplicate handling, timestamps, labels, and exclusions. Current synthetic integrity checks cannot substitute for it. Original UCY data rights and some inherited derived-artifact distribution conditions remain incompletely resolved. [32]

## G3 Case reconstruction and execution metadata

The saved planning case includes scores, decisions, and true action margins, but not the full observed trajectories or all 339 features. The saved information-policy case includes feature summaries, actions, purchases, and losses, but not the complete seven-day history or the regressor's predicted routing costs. Exact raw-input illustrations would require deterministic reconstruction from the verified generator and seed. Their absence is disclosed rather than filled with an invented scene. [65]

Some fitted subset sizes and hardware-resource records are incomplete. The common time and memory complexity table is not yet derived, and peak memory, throughput, and end-to-end cost have not been uniformly measured. The v0.10 segmentation timing and the other explicitly recorded measurements retain their narrower scopes.

## G4 Claims requiring additional records

An archival summary reports a plan-search improvement of 11.24%, but its original configuration and 512 paired records are unavailable. It is excluded from verified performance claims. Original headline values whose required source conditions are missing remain qualified in the claim index. [18]

The archived materials and same-host restoration do not demonstrate a full run on a second physical computer. The recorded complete replay also does not establish independent scientific reproduction. Both can be tested, but each requires its own execution and a new receipt with the relevant identity and environment.

## G5 Prioritized work register

Table 45. G5 Prioritized work register

| Work class | Immediate purpose | Relevant report claims |
|---|---|---|
| Source recovery | Retrieve missing original methods, comparison records, and historical motion pipeline | Original performance and uncertainty statements |
| Existing-data analysis | Audit original cohorts, reconstruct raw cases, and complete available model/resource metadata | Data quality, eligibility, case explanations, and reproduction |
| New scientific experiment | Test revised planning, repair, guarding, correction, and information-value hypotheses on new confirmation data | Any stronger or broader performance claim |
| New systems measurement | Measure actual generation, fitting, prediction, acquisition, memory, and scale costs | Efficiency, scalability, and deployment capacity |
| New reproduction exercise | Regenerate on a second host and document differences | Cross-host repeatability |
| Operational implementation | Define and validate real input, time, fault, latency, and device interfaces | System integration and field readiness |

These activities form a proposed work sequence, not retrospectively registered experiments or achieved improvements.

# Appendix H Evidence traceability and stored cases {#appendix-h}

## H1 Claim to source chain

A performance statement is traced through its claim ID to an exact source artifact, population definition, aggregation rule, and comparison. The supporting ledgers retain JSON pointers or array locators where appropriate. Source hashes fix file identity; the frozen code explains the computation; the result and protocol determine the recorded inference and acceptance decision. A citation to a related paper explains a method or dataset but does not prove a project-specific performance number.

The latest-source review connected 79 files or archive members, nine original archives, 150 exact JSON pointers, 69 actual functions, 44 atomic acceptance conditions, and eight decision compositions. Its 282 checks covered static source, saved result, and case arithmetic. The original-report review checked four file identities and 208 numeric text anchors across the 42 supplemental records. These are verification item counts, not independent scientific samples. [11, 49]

## H2 Planning failure case

The selected case is the sole newly unsafe learned-policy decision in confirmation replica 0. Its zero-based row is 553 and the source seed is 2070776179. The arrays are in study/results/preplan/confirmation_0.npz, with seed identity in manifest0.json. The original action is index 1 and the learned action is index 0. The full numeric sequence and cohort context are reported in Chapter 8. [65]

NPZ SHA-256: `ab8444860d197a07ea8b1805c532fcfbda2f61db169fddfac1cccbd741fe74c3`.

The relevant saved arrays are truth, adjacent, ordinary, boundary, full, simple, simple_score, learned, and learned_score. True margins are evaluation outputs, not execution features. No new model prediction or confidence interval was produced to select this explanation.

## H3 Information-policy conditional success case

The selected case is confirmation root 84, with seed entropy [202611291605, 3, 84] and checkpoints 17, 43, and 97. Among 27 roots with a negative checkpoint-mean primary-minus-on_cost difference, the records were sorted by that difference and index 13 was selected. This is a post hoc median beneficial case. The selection rule is disclosed so that it is not mistaken for a randomly sampled example or a confirmation of population benefit. [65]

The loss bank is study/results/twin/confirmation_bank.npz, SHA-256 `15072dc72549591f06f74be9eba532a72e7c8920ad25d62e727188b2f04b6dc4`. Decisions are in confirmation_decisions.npz, SHA-256 `88ac740f58423ca432e6edfe301d4935c5cce602838b1ac4ec9bb3a546fdbcf7`.

The primary model uses the first 20 pre-query features, although 36 columns are stored. The case's full saved feature vector, actions, views, purchase counts, checkpoint losses, and exact locators are retained in the case ledger. Chapter 9 places its improvement beside the whole-cohort cost increase. The two quantities describe different selections and do not conflict.

## H4 Evidence verification

Source verification connects the original and latest population definitions, metric directions, units, strong comparators, stage-specific rules, and uncertainty descriptions to the retained evidence. The claim ledgers record the corresponding source files, numerical values, and inference scopes.

Source hashes identify the retained artifacts, and the figures use recorded data with explicit source captions. Verification of these records does not establish independent scientific reproduction or resolve the scientific gaps in Appendix G.
