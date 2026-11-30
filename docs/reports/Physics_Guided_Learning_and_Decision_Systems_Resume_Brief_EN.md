# Physics-Guided Learning and Decision Systems

Physical Modeling, Counterfactual Prediction, and Risk-Aware Decision-Making

Resume Brief | Jinwoo Bae | Research through v0.16.0 | 30 November 2026

## A Project Overview

Physics-Guided Learning and Decision Systems is a research suite of ML methods and software for EV charging forecasts, segmentation repair, trajectory decisions and selective information acquisition. It extends Physical-Causal Interpretability, MAPSCALE, PrePlan-RiskFM and TwinResolve through physical modeling, observation-based correction and controlled evaluation.

Contribution scope: algorithm and model implementation, feature engineering, experimental design, inference optimization and reproducible software delivery. The v0.16 implementation contains 22 fitted estimators across five experimental branches.

Previously named WorldMechanics; historical source filenames and verification records retain that name.

## B Suggested Representative Resume Bullets

### B1 Physical state modeling for charging forecasts

Developed a shared-state Transformer for Physical-Causal Interpretability to forecast EV charging current using physical decoding and coordinate-swap supervision, reducing five-minute forecast MAE by 33.0% (0.6670 to 0.4469 A versus a neural output-difference baseline) at matched training updates on 10,368 synthetic out-of-distribution scenarios.

Keywords: Transformer; Physics-informed modeling; Shared latent state; Counterfactual supervision; Distribution-shift evaluation.

### B2 Conditional segmentation inference

Optimized MAPSCALE inference to reduce CPU processing time using selector-driven lazy candidate evaluation, cutting median per-case latency by 68.1% (41.05 to 13.11 ms versus eager evaluation) while preserving outputs on 120 matched timing cases from 10 synthetic scenarios, four conditions and three repeats.

Keywords: Conditional inference; Lazy evaluation; CPU profiling; Output parity; NumPy.

## C Resume Bullet Options

### C1 Measurement-aware charging forecasts

Developed an EV current forecaster to account for irregular telemetry using a gradient-boosted taper residual with recent current, measurement age and local trend, reducing session-averaged five-minute MAE by 13.1% (0.4694 to 0.4078 A versus a locally retrained gated residual) on 631 UK Electric Nation sessions from 60 chargers.

Keywords: Time-series forecasting; Gradient boosting; Feature engineering; Telemetry timing; Session-weighted evaluation.

### C2 Sensor-assisted intervention inference

Designed sensor-assisted physical inference to resolve ambiguous charging interventions using an independent acceptance-current measurement (noise standard deviation: 1 A) and selective sign prediction, increasing sign coverage from 23.52% to 33.25% and reducing error among reported signs from 3.51% to 1.31% versus equal-cost extra history across 1,152 simulated scenarios and 2,304 intervention effects.

Keywords: Sensor selection; Physical inversion; Selective prediction; Uncertainty calibration; Paired evaluation.

### C3 Batch acquisition for model improvement

Developed a batch active-learning scorer to select useful charging experiments using predicted retraining gains and sample diversity, reducing out-of-distribution forecast MAE by 6.7% (0.792 to 0.739 A versus uniform sampling) at matched budgets of 819 acquired scenarios and 200 training updates per pool across six synthetic evaluation pools.

Keywords: Batch active learning; Acquisition functions; Diversity sampling; Matched labeling budgets; Controlled retraining.

### C4 Numerically verified charging simulation

Implemented a piecewise 208 V charging simulator to generate factual and intervention rollouts using explicit state-of-charge and taper dynamics, matching ACN-Sim with a maximum current discrepancy of 2.6e-13 A across 512 trajectories and 4,608 time bins under the tested configurations.

Keywords: Physical simulation; EV charging dynamics; Numerical verification; Counterfactual rollouts; Reference implementation testing.

### C5 Conditional hidden-state intervention

Implemented Physical-Causal-Intervention hidden-state editing to estimate charging effects using a 34-parameter conditional rank-two rotation, reducing effect MAE by 8.83% (1.6270 to 1.4833 A versus an equal-input, equal-parameter output-interpolation control) on 768 synthetic scenarios in the 16 A and 24 A diagnostic evaluation.

Keywords: Representation intervention; Low-rank rotation; Matched-capacity controls; Causal effect evaluation; Ablation studies.

### C6 Selective output correction

Built Physical-Causal-Intervention output correction to improve charging-response estimates using gradient-boosted benefit, quantile-margin and event-risk models with shape projection, reducing response MAE by 2.11% (2.0491 to 2.0058 A versus the uncorrected predictor) on 3,200 response-eligible synthetic confirmation scenarios.

Keywords: Gradient boosting; Quantile regression; Constrained postprocessing; Selective correction; Event-risk modeling.

### C7 Temporal information in segmentation

Trained MAPSCALE temporal segmentation ensembles to improve mask prediction using aligned prior-frame features, matched histogram-gradient-boosting controls and fixed binning, increasing scenario-mean F1 by 1.5009 percentage points versus a current-only residual model across 200 synthetic test scenarios and three training draws.

Keywords: Temporal feature fusion; Gradient boosting; Model ensembles; Histogram binning; Controlled ablations.

### C8 Observation-based segmentation repair

Built a MAPSCALE-RepairSelect router to select useful mask repair using 19 photometric, spectral and probability features with histogram gradient boosting, improving F1 by 22.59 to 24.30 percentage points versus fixed photometric repair across four periodic conditions on 100 synthetic confirmation scenarios while preserving the repair masks in all 400 ordinary-condition evaluations.

Keywords: Selective prediction; Photometric registration; Spectral features; Gradient boosting; Distribution-shift testing.

### C9 History-based trajectory forecasting

Developed a PrePlan-RiskFM trajectory predictor to improve eight-second forecasts using quadratic-history kinematics and standardized Ridge residual learning, reducing average displacement error by 3.53% (2.1416 to 2.0660 m versus a quadratic-history predictor) on 256 held-out synthetic scenes containing 768 agent tracks.

Keywords: Trajectory forecasting; Polynomial kinematics; Ridge regression; Feature standardization; Scene-based validation.

### C10 Forecast-to-action evaluation

Built a PrePlan-Boundary benchmark to evaluate acceleration decisions using 339 observation features, lower-quantile gradient boosting and frozen calibration rules, producing three fitted replica models and paired progress, safety-transition and opportunity evaluations against three frozen planning baselines across 23,040 synthetic scenarios, including three separate 1,536-scenario confirmation cohorts.

Keywords: Quantile regression; Risk calibration; Policy evaluation; Action feasibility; Reproducible experimental design.

### C11 Measured charging-response prediction

Developed TwinResolve response forecasts to predict current 4, 12 and 24 seconds after charging commands using a physical model plus residual boosting, reducing session-averaged MAE by 56.6% (3.706 to 1.607 A) at Office 1 and 17.4% (1.968 to 1.626 A) at JPL versus physics alone on 698 and 310 ACN-Data sessions, respectively.

Keywords: Physics-informed residual learning; Short-horizon forecasting; Gradient boosting; Command-response modeling; Site-based evaluation.

### C12 Censoring-aware state estimation

Implemented a censoring-aware charging observer to estimate latent vehicle acceptance using wall-clock dynamics and a censored observation model, reducing latent-current MAE by 69.4% (6.048 to 1.853 A versus treating meter readings as exact labels) across 7,168 shared simulated test sessions covering seven conditions.

Keywords: Censored observations; Latent-state estimation; Observation modeling; Time-series dynamics; Controlled simulation.

### C13 Decision-focused information acquisition

Developed a TwinResolve query policy to select useful, timely charging information by jointly modeling response content and arrival, reducing reported charging deficit by 21.5% (0.06404 to 0.05024 kWh versus random queries) in a 2,500-panel simulation with 40,000 vehicles and four queries per panel.

Keywords: Value of information; Response-arrival modeling; Budgeted acquisition; Simulation-based evaluation; Decision-focused learning.

### C14 Budget-constrained information and action selection

Implemented TwinResolve-ValueRoute to allocate charging repairs from available observations using a query-before-information interface and exact multiple-choice knapsack optimization, selecting among five actions across eight contexts under an eight-block update budget with two purchasable information views.

Keywords: Dynamic programming; Multiple-choice knapsack; Resource allocation; Information-access controls; Decision interfaces.

### C15 Decision-preserving model execution

Optimized TwinResolve inference to execute only requested prediction heads using selective checkpoint evaluation and short-circuit routing, preserving all 27,648 development choices and matching 648 action-and-resource checks plus three short-circuit branch checks against the original execution path.

Keywords: Selective model execution; Inference optimization; Control-flow testing; Decision parity; Resource accounting.

### C16 Automated research verification and CI

Built a research verification pipeline to validate released evidence using strict JSON and array checks, SHA-256 manifests and GitHub Actions, passing 223 saved-data checks over a 506-file evidence set with successful main-branch and release-tag CI runs.

Keywords: GitHub Actions; Continuous integration; Schema and integrity validation; SHA-256 provenance; Scientific software testing.

### C17 Deterministic experiment replay

Validated reproducible execution of the research suite using fixed seeds, frozen source versions and exact JSON-and-array comparisons, reproducing all 11 result JSON files and 2,631 arrays across 327 evaluation files in the recorded replay.

Keywords: Deterministic replay; Regression testing; Seed management; Artifact comparison; Reproducible research.

### C18 Portable research environment restoration

Packaged a portable Linux research environment to recover the verified experiment state using pinned offline dependencies, archive checksums and scripted restoration, restoring 8,103 files from 15 dependency archives with zero hash or CRC mismatches and passing six native-library loads plus 223 audit checks at a fresh Linux path.

Keywords: Bash automation; Offline dependency packaging; Linux and WSL2; Native library integration; Checksum-verified restoration.

## D Technical Skills and Applied Capabilities

### Programming Languages and Libraries

| Skill or Technology | Application in the Project |
|---|---|
| Python | Implemented model and experiment orchestration, feature construction, evaluation, evidence validation and restoration utilities. |
| NumPy | Computed vectorized features, policy losses, paired contrasts, seeded resampling and exact array comparisons. |
| SciPy | Calculated beta-distribution quantiles for conditional binomial confidence bounds in saved-data audits. |
| pandas | Processed historical TwinResolve calibration CSVs, constructed panel and case tables, and produced grouped policy summaries. |
| PyTorch | Implemented original Physical neural-model workflows and CPU saved-model validation. |
| scikit-learn | Fitted histogram gradient-boosted regressors and classifiers, Ridge models and training-only feature scalers. |
| joblib | Serialized fitted estimators and inspected model classes, feature dimensions and hyperparameters. |
| Bash | Automated portable runtime startup, checksum validation, offline environment setup and archive restoration. |

### Machine Learning, Modeling and Algorithms

| Skill or Technology | Application in the Project |
|---|---|
| Transformers, GRUs and LSTMs | Modeled charging sequences and evaluated recurrent and attention-based forecasting references. |
| Physics-guided latent states and residual learning | Combined explicit charging dynamics with shared latent-state decoding and learned corrections to physical forecasts. |
| Histogram gradient boosting | Learned intervention benefits, event risks, segmentation repair values and planning scores. |
| Quantile regression | Estimated lower-tail planning scores and correction margins for calibrated selection. |
| Multi-output Ridge regression | Predicted relative information-policy costs with standardized features and checkpoint-specific interactions. |
| Counterfactual and coordinate-swap supervision | Trained and compared representations using paired factual and intervention targets. |
| Low-rank representation intervention | Implemented conditional rotations and subspace edits with matched output-level controls. |
| Batch active learning | Selected experiment batches using predicted retraining gains and sample diversity. |
| Segmentation backbones and residual MLPs | Refined frozen U-Net, DeepLabv3 and SegFormer outputs using geometry-conditioned residual corrections and cross-fitted scores. |

### Data Processing and Data Quality

| Skill or Technology | Application in the Project |
|---|---|
| Telemetry timestamp and eligibility handling | Aligned charging commands and measurements, tracked observation age and excluded invalid gaps or boundary-crossing sessions. |
| Censoring-aware target construction | Represented command-limited readings as partial information about latent vehicle acceptance. |
| Split and seed integrity | Separated fitting, development, calibration and confirmation roles and checked historical-seed overlap. |
| Grouped weighting and aggregation | Kept sessions, scenarios, repeated conditions, checkpoints and simulated futures aligned with their actual independent units. |
| Training-only normalization | Fitted feature scalers on training inputs and reused the frozen transforms during evaluation. |
| Structured experimental data | Processed CSV, JSON and NPZ artifacts while preserving scenario identity, field definitions and source lineage. |

### Evaluation, Benchmarking and Experimental Design

| Skill or Technology | Application in the Project |
|---|---|
| Matched controls and ablation studies | Compared information, architecture, capacity, supervision, action budgets and computation under explicit controls. |
| Frozen model selection and confirmation | Selected models and thresholds before evaluating separate confirmation cohorts. |
| Distribution-shift and stress evaluation | Tested altered charging laws, periodic image conditions, noise, missingness, command regimes and site-specific data. |
| Task-specific metrics | Evaluated current MAE and MSE, trajectory ADE and FDE, segmentation F1, Brier score, tail events, progress, unmet energy and query cost. |
| Counterfactual opportunity analysis | Separated available actions, feasible improvements and policy selections using paired scenario outcomes. |

### Statistics, Calibration and Optimization

| Skill or Technology | Application in the Project |
|---|---|
| Paired and clustered bootstrap inference | Computed scenario- or session-based differences, confidence intervals and one-sided bounds with study-specific multiplicity adjustments. |
| Conditional binomial confidence bounds | Used beta quantiles to bound added-harm and avoided-event probabilities. |
| Joint uncertainty calibration | Calibrated trajectory envelopes and physical-effect intervals using scenario-level maximum errors. |
| Threshold calibration and abstention | Selected benefit or risk thresholds and retained baseline actions when the observation-based rule did not select a change. |
| Sobol search and physical inversion | Searched compatible battery states, propagated counterfactual effects and combined retained physical fits. |
| Exact multiple-choice knapsack | Allocated finite update resources across contexts by dynamic programming over discrete action choices. |
| Shape-constrained projection | Enforced nonnegativity, command caps and monotonicity in corrected charging predictions. |

### ML Systems, Inference and Performance Engineering

| Skill or Technology | Application in the Project |
|---|---|
| Lazy candidate evaluation | Skipped direct segmentation-model execution when the frozen selector chose the existing prediction. |
| Selective checkpoint-head execution | Computed requested prediction heads and verified branch, decision and resource equivalence. |
| CPU multiprocessing and thread control | Generated evaluation banks with worker pools and constrained BLAS threading through threadpoolctl. |
| Performance instrumentation | Measured repeated CPU latency and model-call counts under recorded case, ordering and aggregation rules. |
| Python and native C++ integration | Compiled and loaded inherited shared libraries through ctypes and checked native loading after relocation. |

### Software Engineering, Testing and Reliability

| Skill or Technology | Application in the Project |
|---|---|
| Exact-equivalence regression testing | Compared saved masks, policy choices, actions, resource counts and numeric arrays. |
| Strict evidence validation | Checked manifest coverage, rejected invalid JSON and used safe array-loading rules. |
| SHA-256 and archive integrity | Verified original archives, released artifacts and restored files with SHA-256 and CRC checks. |
| Deterministic replay and provenance | Linked frozen source, seeds, serialized estimators and regenerated results to their stored identities. |
| Restoration verification | Reconstructed dependencies and executed import, native-library and saved-data audit checks at a fresh filesystem path. |

### Tools, Infrastructure and Execution Environments

| Skill or Technology | Application in the Project |
|---|---|
| Git | Maintained versioned implementations, immutable result references and release tags. |
| GitHub Actions | Automated integrity and saved-data checks with pinned actions and verification artifacts. |
| Linux and WSL2 | Executed research code, integrated native libraries and validated the portable environment on Linux-compatible paths. |
| Pinned runtimes and offline wheelhouses | Packaged Python and dependency versions with hash-checked offline installation. |
| Matplotlib | Generated reproducible scientific figures from saved results, with explicit comparison cohorts and interval directions. |

### Domain-Specific Methods

| Skill or Technology | Application in the Project |
|---|---|
| EV charging physics | Modeled state of charge, taper thresholds, acceptance-current limits, supply commands and charging-response dynamics. |
| Trajectory kinematics and proximity planning | Combined polynomial motion estimates, fixed action menus, geometric margins and calibrated uncertainty. |
| Spatial and temporal segmentation | Used photometric alignment, spectral and probability features, dilation rings and non-overlapping support proposals. |
| Value of information and charging allocation | Connected response content, response arrival, information purchases and finite-budget repair decisions. |

## E Resume Skills Summary

Languages and libraries: Python, Bash, NumPy, pandas, SciPy, PyTorch, scikit-learn, joblib, ctypes.

Modeling: Transformers, GRU/LSTM, physics-guided forecasting, censoring-aware estimation, gradient boosting, quantile regression, Ridge regression, counterfactual supervision, active learning.

Vision and decisions: Semantic segmentation, photometric registration, spectral features, trajectory planning, selective prediction, dynamic programming, budget-constrained allocation.

Evaluation and statistics: Paired and clustered bootstrap, binomial bounds, uncertainty calibration, matched ablations, distribution-shift testing, output-parity validation.

Systems and tools: Conditional inference, CPU profiling, multiprocessing, Git, GitHub Actions, Linux/WSL2, reproducible environments, checksum-verified restoration, Matplotlib.

## F Source References

[Physics-Guided Learning and Decision Systems Comprehensive Technical Report](https://github.com/ReviveCoding/physics-guided-learning-decisions/releases/download/v0.16.3/Physics_Guided_Learning_and_Decision_Systems_Comprehensive_Technical_Report_EN.pdf), 30 November 2026, evidence through v0.16.0. Page numbers below refer to its 135-page PDF. The report links the original studies, versioned implementations, protocols and result artifacts.

R1 B1 and C1-C4. Comprehensive report Sections 5.2 and 5.4-5.7, pp. 19-24; Appendix D original Physical results. Original audited Physical-Causal Interpretability report, pp. 8-13, 19 and 22-25.

R2 C5-C6. Comprehensive report Sections 6.4 and 6.6, pp. 27-28 and 31-34; historical v0.13 conditional-rotation results and v0.16 Output confirmation results.

R3 B2 and C7-C8. Comprehensive report Sections 7.3 and 7.7, pp. 37-38 and 41-42; Section 10.5, p. 63; Appendix D historical v0.07, v0.10 and v0.11 records.

R4 C9-C10. Comprehensive report Sections 8.4-8.7, pp. 45-48; v0.02 trajectory-forecast results; v0.16 PrePlan implementation and protocol.

R5 C11-C13. Comprehensive report Sections 9.2-9.4, pp. 51-54, and Appendix D original TwinResolve results; original TwinResolve report, pp. 9, 16 and 24-25.

R6 C14-C15. Comprehensive report Sections 9.5-9.7, pp. 54-56, and Section 9.10, pp. 59-60; v0.16 TwinResolve code and v0.13 inference-equivalence records.

R7 C16-C18. Comprehensive report Sections 11.2-11.4, pp. 65-68; release CI verification, full-replay comparisons and portable restoration receipts.

R8 Technical skills and implementation details. Comprehensive report Chapters 5-9 and 11; Appendix C, pp. 84-92; source-linked model inventory and implementation contracts. Original MAPSCALE details appear in Section 7.2, pp. 35-37; inherited TwinResolve source and portable scripts support the data-processing and shell-integration entries.
