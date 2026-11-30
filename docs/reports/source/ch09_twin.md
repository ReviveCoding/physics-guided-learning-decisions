## 9. TwinResolve and TwinResolve-ValueRoute

### 9.1 Research question and evidence boundaries

TwinResolve studies the connection between incomplete charging observations and useful control decisions. A vehicle can leave with unmet energy because its departure or requested energy was predicted incorrectly, its battery accepted less current than expected, its response was delayed, or other vehicles competed for the same feeder and phases. These explanations imply different corrections. The central question is whether identifying a discrepancy, obtaining another record, or updating a model changes a feasible allocation enough to improve energy delivery, cost, and individual outcomes. Better prediction is an intermediate result whose control value must be measured separately. [S-TWIN] pp.3–5; [S-ORIGINAL-SYNTHESIS] §3.2.

The original program contains several evidence families: measured current forecasting, historical schedule replay, empirical-calibrated control simulation, ACN-Sim intervention tests, and smaller studies of observation, allocation, and implementation. The latest extension, TwinResolve-ValueRoute, operates above fixed charging and information policies. It learns which information policy to execute from features available before purchasing another view. Its v0.16 result is a failure to meet the specified superiority and practical-improvement requirements: all six new routers have higher confirmation mean objective than the fit-selected constant information policy. That finding does not erase the earlier forecasting improvements or the separate daily exchange study that passed its own requirements. [S-TWIN] pp.16, 23–25; [S-TWIN-CONF]; [S-CLAIMS].

Original results below are reported in the source document and checked against its printed tables. They are not newly recomputed original prediction arrays. Latest results are tied to the frozen v0.16 code, saved policy losses, decisions, and claim ledger. Query-count summaries, symmetric oracle diagnostics, and the illustrative case are identified as saved-data analyses. Neither evidence family establishes the causal effect of deploying the candidate on a real charging site. [S-SUPPLEMENT]; [S-CONTRACTS]; [S-CASES].

### 9.2 Original data and measured forecasting results

The original session screening covered 27,736 Caltech and 14,519 JPL sessions and removed five sessions crossing split boundaries. The empirical simulator used at most 512 rows, sampled with seed 981 from 6,386 Caltech training records with the required dwell and reporting information. A simulated day sampled eight records with replacement and introduced arrival and forecast noise. The initial controller used a 64 A feeder, 32 A phase limits, commands in {0, 8, 16, 24, 32} A, five-minute dynamics, and four-hour model-predictive replanning every 15 minutes or at an arrival or departure. These are specified simulation conditions, not estimates of all charging infrastructure. [S-TWIN] pp.4–5.

Input availability is time dependent. A user declaration is available only after its recorded edit time; future departure and total delivered energy remain outcomes. Historical delivered energy can serve as a replay target, but it can understate requested energy and is not an observed measure of unmet demand. The human component models dwell and request; the physical component models acceptance and delay. The width-128, four-layer behavioral Transformer described in the original report was a proposed design. It is not the trained backbone of the latest router, whose executed estimator is Ridge regression over inherited policy features. [S-TWIN] pp.3–4, 13, 20; [S-CONTRACTS].

The strongest measured-current result concerns response after an issued command. Events required pilot levels of at least 6 A before and after the change, a change of at least 2 A, a command maintained for 24 seconds, timestamp matching within 2.5 seconds, and a sufficiently recent pre-observation. Absolute errors at 4, 12, and 24 seconds were averaged within an event, then across events within each session. Sessions received equal weight. Five-minute charge integration excluded gaps longer than eight seconds. The following intervals come from the later S00 site reanalysis, not the slightly different S06 intervals. [S-TWIN] pp.20, 24–25; [S-SUPPLEMENT] OTW-01–03.

| Site and evaluation support | Physics MAE, A | Direct boosting, A | Two-clock residual LSTM, A | Physics plus residual boosting, A | Gain over physics, A, reported 95% weekly interval |
|---|---:|---:|---:|---:|---:|
| Office 1: 698 sessions, 4,816 events, 85 weeks | 3.706 | 1.948 | 3.674 | 1.607 | 2.099 [1.695, 2.554] |
| JPL: 310 sessions, 6,237 events, 25 weeks | 1.968 | 1.698 | 1.962 | 1.626 | 0.342 [0.228, 0.483] |
| Caltech test: 9 sessions, 49 events, 4 weeks | 2.328 | 2.176 | 2.371 | 1.855 | 0.473 [−0.018, 1.472] |

Office 1 was excluded from training and calibration, and JPL used separate traces. Residual boosting reduced MAE relative to physics by approximately 56.6% and 17.4%, respectively. The benefit was strongly directional. Upward/downward gains were −0.102/+3.085 A at Office 1 and −0.169/+0.837 A at JPL. A simple rule using physics for upward changes and residual boosting for downward changes improved JPL by another 0.081 A [0.046, 0.113] over always using the residual. That rule did not show a clear Office 1 advantage and worsened Caltech by 0.398 A. Nominal 90% residual intervals covered 97.2%/97.8% at Office 1/JPL but averaged 15.42 A in width. Thus the result supports conditional short-horizon forecasting, with a stronger routing comparator and an uncertainty-width tradeoff. [S-TWIN] pp.24–25; [S-SUPPLEMENT] OTW-01–03.

Earlier five-minute residual forecasting produced smaller improvements over persistence: 0.4143 to 0.3933 A on 83 Caltech sessions and 0.6760 to 0.6584 A on 400 JPL sessions. No interval for those differences is supplied in the cited passage. Caltech departure prediction improved the reported Brier reference from 0.0975 to 0.0903 on 1,252 sessions, with a reported gain of 0.00716 [0.00479, 0.00954]; the exact reference implementation is not named there. At JPL, population logistic prediction scored 0.0670, better than personal-history boosting at 0.0797. Dwell interval-score improvements also depended on coverage: combined correction and expansion scored 657.3/780.5 minutes at Caltech/JPL, but nominal 80% coverage was 66.8%/81.7%. The combined method did not outperform both individual components. These findings preclude a general claim that more personal history or more correction is always better. [S-TWIN] pp.5, 7; [S-SUPPLEMENT] OTW-04–08.

### 9.3 Censoring, physical state, and what model improvements establish

A current meter close to a low commanded limit does not reveal the vehicle's maximum acceptance. It supplies a lower bound. A lower reading may reflect acceptance, delay, missingness, or stale telemetry. Treating every measured current as an exact acceptance label therefore biases the latent-state target. The original work separated observation censoring from a second design choice, whether acceptance evolution should be represented using wall time or an opportunity clock that accumulates effective charging exposure. [S-TWIN] p.14.

In a controlled comparison using the same six-step history and 820-parameter LSTM, 2,048 training sessions and 1,024 held-out sessions per condition were used. Censoring-aware loss reduced normal latent-current MAE from 5.031 to 2.455 A. A simple statistical EM comparator was still better at 1.934 A. In a separate study with 4,096 training sessions and 7,168 shared test sessions across seven conditions, meter-as-point-label treatment scored 6.048 A, censored wall time 1.853 A, and censored opportunity time 1.854 A. The approximately 69.4% reduction belongs to censoring treatment. Clock choice had almost no independent effect under that treatment. The 43 observer/seed runs reused the same sessions and do not create 43 independent test populations. [S-TWIN] pp.14, 16; [S-SUPPLEMENT] OTW-10–11.

Physical structure and learned residuals were also compared directly. On 46 measured Caltech traces with 302 windows, persistence scored 0.945 A, the physical transition rule 0.785 A, and a transition-conditioned LSTM combination 0.733 A. The reported 22.48% reduction over persistence describes the entire combination; the incremental LSTM contrast against physics had an interval spanning zero. On 1,536 held-out ACN-Sim intervention pairs, adding intervention supervision to the same four-dimensional Transformer reduced change-magnitude MAE from 0.558 to 0.445 A. Full donor-state transfer scored 0.444 A, and its contrast with the four-dimensional method was not resolved by the reported interval. [S-TWIN] pp.7, 16; [S-SUPPLEMENT] OTW-09, OTW-12.

These experiments establish useful distinctions between a valid observation model, a learned representation, and a better decision. An exact differential-pulse identity held on 232 ideal configurations, but none of 201 archived field records contained an eligible pulse sequence. Likewise, enumeration verified asymmetric restoration and deferral calculations in small networks without showing that learning separate directional heads necessarily improves policy choice. The physical identity, its field identifiability, and downstream performance require different evidence. [S-TWIN] pp.14–16.

### 9.4 Original control results and strong scheduling comparisons

For the original energy endpoint, unmet energy is \(U_i=\max(D_i-E_i,0)\) kWh, where \(D_i\) is the specified demand target and \(E_i\) is delivered energy. A positive reported gain usually means reference unmet energy minus candidate unmet energy. The service criterion was generally \(U_i\le0.5\) kWh; individual harm was an increase exceeding 0.1 kWh relative to the named reference. These energy quantities are different from the later composite information-policy objective. [S-TWIN] p.3.

Initial selective repair reduced unmet energy from 8.8827 to 8.8373 kWh/session against joint correction with matched information and update budget. Its 0.0454 kWh gain [0.0246, 0.0672] and additional cost of $0.0129 remained below the 0.10 kWh adoption target. Repeating futures on the same 512 support cases reduced the estimated gain to approximately 0.0077/0.0076 kWh on the two repeated-future evaluations. A later 38-action selector gained 0.0589 [0.0500, 0.0681] kWh over development-selected H@0.735 and 0.0929 [0.0829, 0.1031] over frequency-matched cyclic reassignment. The latter isolates action-to-case matching, not superiority to the strongest fixed action. Matching correction intensity left the H/P coordinate-choice gain at 0.00035 [−0.00314, 0.00388] kWh. [S-TWIN] pp.5, 10–12; [S-SUPPLEMENT] OTW-13–14.

The limited daily exchange study provides a distinct positive policy result. It permitted at most two exchanges on top of the previous policy mixture, using 768 training, 240 development, and 288 calibration days and five learning seeds. Its holdouts contained 1,280 normal and 768 stress days, each with eight vehicles. [S-TWIN] p.16; [S-SUPPLEMENT] OTW-16.

| Daily exchange endpoint | Normal | Stress |
|---|---:|---:|
| Reference → candidate unmet energy, kWh/vehicle | 8.451598 → 8.445336 | 8.908814 → 8.900645 |
| Gain and reported 95% interval, kWh/vehicle | 0.006262 [0.004410, 0.008196] | 0.008169 [0.005995, 0.010650] |
| Worst-decile loss, reference → candidate, kWh | 1.584350 → 1.569732 | 1.850168 → 1.836192 |
| Added electricity cost, USD/vehicle | 0.001128 | 0.001326 |

The source explicitly reports that this study's energy and tail-loss requirements passed. The absolute gain was approximately 6–8 Wh/vehicle. With the same days and 16-choice menu, hindsight could gain at most 0.02206/0.02253 kWh; the policy captured 28.4%/36.3% of that finite-menu bound. Conditional and exhaustive exact checking selected identical actions on all 2,048 holdout days. However, the direction-specific estimator's contrast against a single-risk-score comparator remained uncertain, and phase-aware constrained sLLF delivered more energy at greater cost. The valid claim is a small, qualified improvement over the previous mixture under this study's requirements. [S-TWIN] p.16; [S-SUPPLEMENT] OTW-16.

The larger registered FULL comparison used 3,212 normal and 3,927 stress independent panels, yielding 913,792 paired simulated session positions through repeated cases and futures. FULL improved unmet energy over H@0.735 by 0.1969/0.1293 kWh, but normal added cost was 2.719 cents with a simultaneous upper bound of 2.92 cents, exceeding the 2-cent limit. The stronger physics policy P0M combines a directional physical model with a six-hour planner; P0T adds feasible local reallocation. Both had lower deficits than FULL in all 18 base and perturbation conditions. On the main normal/stress fleets, FULL left 0.0241/0.0240 kWh more unmet than P0M and 0.0393/0.0434 more than P0T. [S-TWIN] pp.21, 23; [S-SUPPLEMENT] OTW-18.

Matched component contrasts explain why aggregate gains cannot be assigned to the learned physics component. Adding local reallocation while holding physics fixed gained 15.15/19.45 Wh/session. Replacing physics with the LSTM while holding the planner fixed lost 31.73/35.66 Wh/session. Opportunity-time history and paired benefit/harm heads produced much smaller component differences, +0.55/+0.84 and +0.08/+0.06 Wh/session. The corrected FULL individual-harm rates against the old four-hour controller were 24.490%/23.764%, still above the registered 18% cap. The earlier larger harm figures arose from confusing delivered energy with unmet energy and are superseded; primary mean deficit and electricity-cost results were unaffected. [S-TWIN] pp.24–25.

Public original-code controllers were compared on separate matched cohorts of 48 panel-days per environment. FULL's normal/stress unmet-energy gains were −1.454/−1.437 kWh against ASA-QC, +1.142/+0.842 against ASA-PM, and −1.145/−1.104 against SustainGym MPC. These are within-cohort contrasts and cannot be obtained by subtracting those public-cohort scores from the much larger FULL population. ASA-PM included an illustrative demand charge without a complete billing month. Large-scale ports also differed materially from their original public implementations, despite passing software fixtures. Thus neither dominance over public controllers nor billed-profit superiority is established. [S-TWIN] pp.21, 23.

Historical schedule replay remains another evidence family. After site recalibration, request-based gains were 0.0668 [0.0487, 0.0841] kWh at NREL, 0.0126 [0.0022, 0.0236] at Caltech, and 0.1353 [0.0832, 0.1892] at JPL, on 1,310/954/726 sessions. The unadapted policy lost, and adding ten minutes of delay changed the Caltech gain to −0.0063 [−0.0175, 0.0062]. These are offline schedule comparisons. The original study also found that inserting measured-data predictors directly into control worsened unmet energy by 0.1713 kWh. Forecasting improvement did not automatically transfer to scheduling improvement. [S-TWIN] pp.7, 13; [S-SUPPLEMENT] OTW-17.

### 9.5 Query-before-information architecture

The research suite formalized this distinction through an observation API, an action budget, and separate information policies. A root contains eight decision contexts, each constructed from seven days of synthetic observed history. Before another record is purchased, the router sees only base-view features and predictions already needed for base allocation. Future outcomes, latent regimes, root identifiers, and unpurchased views are not permitted inference features. Simulation outcomes provide fitting targets and evaluation, not runtime observations. [S-CONTRACTS]; [S-TWIN-CODE].

There are two purchasable view types. The behavioral view expands the records used for stay/request log-ratio summaries from six to 32. The electrical view expands current-response log-residual records from six to 35. Both read more of the existing seven-day history. Neither reveals future departure, future demand, future current, or a hidden acceptance parameter directly. The information policy may purchase at most two views per root in the current inherited policy bundle. Evaluating a possible query with a model is not itself a purchase. [S-CONTRACTS] glossary and Twin input contract.

The underlying repair menu has five actions: no update, behavioral update only, physical update only, both full updates, and half updates to each component. Their behavioral/physical step counts are (0,0), (32,0), (0,32), (32,32), and (16,16), with resource costs 0, 1, 1, 2, and 1. An exact multiple-choice knapsack allocator assigns actions across eight contexts subject to eight update blocks. This optimizes the supplied predicted utilities under that finite budget. It does not establish optimality for realized charging outcomes. The update blocks are bookkeeping for model adaptation, not measured CPU time. [S-CONTRACTS]; [S-DOS] §§8.2, 8.6.

The three fixed information policies have different operational meanings:

| Information policy | Executed behavior |
|---|---|
| No additional query (`no_query`) | Predict action utility from base views and allocate the eight update blocks. No extra view is purchased; correction and allocation still occur. |
| Cost-weighted query policy (`on_cost`) | Evaluate 16 first-query candidates. If the frozen pilot's best score is positive, purchase one view; a frozen cost-weighted continuation can purchase one more. |
| Entry-gated teacher (`teacher`) | Use a frozen stage-one predictor of gain minus acquisition penalty to choose entry into the cost-weighted policy. Its resulting path equals either no-query or cost-weighted querying on that root. |

The teacher is not a future oracle. It may compute first-query predictions before rejecting entry, so zero purchases do not imply zero query-model computation. If its entry indicator is \(B\), then \(L_{\mathrm{teacher}}=(1-B)L_0+B L_{\mathrm{on}}\). Its realized minimum adds nothing to the minimum already attainable by those two paths, although its observable gate can still be a useful fixed comparator. Saved losses verified this identity with zero discrepancy in the recorded analysis. [S-CONTRACTS]; [S-DOS] §§8.2, 8.4.1.

Earlier development separated the gain from adapting a model after observation from the gain from reallocating the repair budget:

\[
D_{\mathrm{adapt}}=L(S,a(S))-L(S',a(S)),\qquad
D_{\mathrm{reallocate}}=L(S',a(S))-L(S',a(S')),
\]
\[
D_{\mathrm{query}}=D_{\mathrm{adapt}}+D_{\mathrm{reallocate}}.
\]

Because the purchased view can change correction targets as well as allocation, the total is not pure information value under an otherwise unchanged model. Signed negative gains were retained. The architecture relates to the value-of-computation question, but its custom targets, greedy query policies, and exact budget subproblem do not implement a globally optimal Bayesian metalevel policy or inherit the sampling bounds of that literature. [S-DOS] §§8.2, 8.6; [R-COMPUTE]; [S-RELATED].

### 9.6 Current objective and allocation of conditional futures

The v0.16 experiment uses the in-distribution simulator, price weight \(p=5\), acquisition penalty \(c=0.01\), and fixed inherited checkpoints 17, 43, and 97. History and future random streams are separated, and the same future is scored under each information policy. Each context's simulator returns mean unmet energy and electricity cost across its eight vehicles; root quantities average the eight contexts. For checkpoint \(k\), root \(r\), future \(f\), and policy \(a\), the stored objective is

\[
L_{krfa}=U_{krfa}+5C_{krfa}+0.01\frac{Q_{kra}}{8}.
\]

Here \(Q\) is the number of views actually purchased. The positive acquisition term penalizes purchases. Its division by eight matches the context-average objective to a root-level purchase count. The complete objective is reported in simulator objective units, not dollars or kWh. In particular, \(c\) is a modeled penalty, not a measured market price, data-fetch latency, or CPU cost. [S-TWIN-CODE]; [S-CONTRACTS].

The three fitting allocations use the same number of selected root-future draws while trading support diversity against conditional Monte Carlo precision. Three checkpoints score each selected draw; they do not triple the number of independent generated roots. [S-TWIN-ALLOCATION].

| Allocation or role | Roots | Conditional futures used per root | Selected root-future draws |
|---|---:|---|---:|
| Wide fitting | 128 | 16 | 2,048 |
| Deep fitting | First 64 fitting roots | 32 | 2,048 |
| Adaptive fitting | 128 | 8 for all; 16 additional for 64 selected roots | 2,048 |
| Shared fitting bank actually generated | 128 | 32 | 4,096 |
| Development | 64 | 32 | 2,048 |
| Calibration | 64 | 32 | 2,048 |
| Confirmation | 96 | 32 | 3,072 |

The four roles contain 352 distinct generator roots. They are new synthetic draws from a fixed empirical calibration source, not 352 newly observed field fleets. [S-CONTRACTS]; [S-TWIN-CODE].

Adaptive priority is the maximum, across checkpoints and policy pairs, of pilot standard error divided by \(\big||\overline{\Delta}|-0.001\big|+0.001\). A stable ranking assigns the additional futures to 64 roots. The first eight pilot futures also enter the final fitting target. Allocation and target estimation are therefore dependent. Independent later roots preserve the evaluation separation, but the target is not independent of the allocation decision. Moreover, all 4,096 fitting root-futures were actually generated for the shared comparison. A budget of 2,048 selected futures establishes neither halved generation time nor equal end-to-end computation across schemes. [S-TWIN-CODE]; [S-TWIN-ALLOCATION].

### 9.7 Features, regression, and frozen selection

The base feature family has 20 prequery columns. It summarizes predicted action gaps and values, their dispersion across contexts, unconstrained resource use, and observed behavioral and electrical residual summaries. The 36-column family adds allocation geometry: excess desired budget, predicted opportunity loss, disagreement between unconstrained and feasible allocations, slack, values of the eighth and ninth budget units, feasible single-context swap margins, assigned-value dispersion, action fractions, maximum context regret, and its correlation with observation spread. A feasible swap margin concerns one context replacement; it is not the opportunity cost of every possible global reallocation. [S-CONTRACTS] Twin feature dictionary; [S-DOS] §8.3.1.

Each estimator predicts two costs relative to no-query, with the no-query output fixed at zero:

\[
y=\left(L_{\mathrm{teacher}}-L_0,\ L_{\mathrm{on}}-L_0\right).
\]

A StandardScaler is fitted only to the fitting data. For \(d\) standardized input features, the design contains one explicit constant, \(d\) common features, three checkpoint indicators scaled by 0.25, and \(3d\) checkpoint-feature interactions scaled by 0.25. Thus \(1+d+3+3d=4d+4\): 20 inputs produce 84 design columns and 168 coefficients across two outputs; 36 inputs produce 148 columns and 296 coefficients. Ridge uses \(\alpha=10\), no additional intercept, and checkpoint-row weight 1/3 so each root has total weight one. Three allocations times two feature families yield six newly fitted estimators. [S-CONTRACTS]; [S-MODELS].

This pooled design permits shared structure and checkpoint-specific deviations. However, increasing 20 features to 36 also increases capacity, so the comparison does not isolate geometry information from model dimension. The action, pilot, continuation, teacher, and physical simulator components remain fixed. The v0.15 geometry-residual router is an additional frozen comparator rather than a seventh newly trained model. [S-TWIN-CODE]; [S-CONTRACTS].

The reference constant is selected from fitting losses averaged over the first 16 futures; it is `on_cost`. A proposed minimum-predicted-cost policy is accepted only when its predicted improvement over this reference strictly exceeds a margin; otherwise the reference is retained. Each arm selects its margin on development from {0, 0.0002, 0.0005, 0.001, 0.002, 0.005}, with a larger margin breaking loss ties. Development then selects the lowest-mean arm. Adaptive20, with margin 0.0002, is the fixed primary. Calibration and confirmation change neither models nor margins. [S-TWIN-CODE]; [S-DOS] §8.3.2.

Advancement requires adjusted upper bounds below zero against all three constants at development, calibration, and confirmation, with improvements at at least two of three fixed checkpoints for every comparison and stage. Confirmation must additionally beat the preselected constant by more than 0.001 objective units. The implementation executed all three stages, despite early bound failures. This differs from earlier versions whose later stages were never run after a development or calibration stop. [S-PROTOCOL]; [S-CONTRACTS]; [S-TWIN-CODE].

### 9.8 Latest results and the no-adoption decision

The selected primary changed direction between calibration and confirmation. Differences below are candidate minus cost-weighted constant; lower is better. [S-TWIN-CONF]; [S-DOS] §8.4.

| Stage | Independent roots | Primary mean objective | Difference from `on_cost` | Adjusted one-sided upper | Improved checkpoints |
|---|---:|---:|---:|---:|---:|
| Development | 64 | 16.757822745 | −0.000980241 | +0.001639177 | 2/3 |
| Calibration | 64 | 16.741280992 | −0.002185018 | +0.001012403 | 3/3 |
| Confirmation | 96 | 16.733622161 | +0.001110180 | +0.003640417 | 0/3 |

Within each root, 32 common futures and then three fixed checkpoints are averaged for the comparison. The implementation uses 4,000 paired root bootstrap draws and the 99.1666667th percentile, \(1-0.05/6\), as its upper bound. This literal adjustment is not a simultaneous 95% guarantee over all six arms, three comparators, three stages, and the adaptive version history. Development bounds also follow margin and arm selection on that same development set. The confirmation independent sample size is 96 roots, not 96 multiplied by futures, checkpoints, contexts, or vehicles. [S-TWIN-CODE]; [S-CONTRACTS] uncertainty audit.

| Confirmation arm | Frozen margin | Mean objective | Difference from `on_cost` | Adjusted upper | Improved checkpoints |
|---|---:|---:|---:|---:|---:|
| Wide20 | 0.0050 | 16.732926908 | +0.000414927 | +0.001456175 | 0/3 |
| Wide36 | 0.0010 | 16.734167732 | +0.001655750 | +0.004312649 | 0/3 |
| Deep20 | 0 | 16.733619611 | +0.001107629 | +0.003981446 | 0/3 |
| Deep36 | 0.0005 | 16.733512029 | +0.001000047 | +0.004005796 | 0/3 |
| Adaptive20, selected primary | 0.0002 | 16.733622161 | +0.001110180 | +0.003640417 | 0/3 |
| Adaptive36 | 0.0020 | 16.733270503 | +0.000758522 | +0.002914065 | 1/3 |

All six point differences are unfavorable. The primary's checkpoint differences are +0.001129535, +0.000928532, and +0.001272474. A positive upper bound does not by itself establish statistically significant inferiority; the supported decision is failure to demonstrate the required superiority. Selecting Wide20 after seeing confirmation would replace the frozen primary using the evaluation data and is not part of the reported result. [S-CLAIMS] WM16-TWIN-WIDE_20 through WM16-TWIN-ADAPTIVE_36; [S-TWIN-CONF].

The comparator set also prevents a misleading claim based only on beating no-query. [S-TWIN-CONF].

| Confirmation reference | Reference mean objective | Primary minus reference | Adjusted upper | Primary's improved checkpoints |
|---|---:|---:|---:|---:|
| No-query | 16.734462858 | −0.000840697 | +0.002259364 | 2/3 |
| Teacher | 16.732898156 | +0.000724006 | +0.003229935 | 0/3 |
| Cost-weighted constant | 16.732511981 | +0.001110180 | +0.003640417 | 0/3 |
| Frozen v0.15 geometry-residual router | 16.732413872 | +0.001208290 | +0.003298745 | 1/3 |

The primary selected no-query/teacher/cost-weighted querying in 104/43/141 checkpoint-root records. These 288 records are dependent evaluations of 96 roots. Recounting actual purchases from saved plans gives mean purchases per checkpoint-root of 0, 0.833333, and 1.524306 for the three constants, 0.711806 for frozen v0.15, and 0.875 for Adaptive20. Adaptive20 purchased fewer views than the cost-weighted constant yet had higher net objective after including the acquisition penalty. Purchase reduction is therefore an engineering behavior, not a demonstrated utility improvement. [S-DOS] §8.4, saved-array analysis; [S-CONTRACTS].

[[FIGURE:F08]]

### 9.9 Future noise and an explanatory saved case

The saved future bank permits a diagnostic split into two halves of 16 futures. Selecting the lowest-loss policy separately in each half yields confirmation action-label agreement of 76.7361%. Ties matter because the teacher duplicates one of the other paths. The raw one-direction `oracle_optimism` measures \(L_B(a_A)-L_A(a_A)\); its confirmation value, 0.069084032, includes a difference in the halves' baseline loss levels. It is not a pure measure of selection optimism. [S-TWIN-CODE]; [S-DIAGNOSTICS]; [S-DOS] §8.4.1.

The recorded symmetric diagnostic is

\[
\Omega=\frac12\mathbb{E}\left[L_B(a_A)+L_A(a_B)-L_A(a_A)-L_B(a_B)\right],
\quad a_A=\arg\min_a L_A(a),\quad a_B=\arg\min_a L_B(a).
\]

| Stage | Split action agreement | Symmetric optimism | Same-half oracle minus `on_cost` | Opposite-half oracle minus `on_cost` |
|---|---:|---:|---:|---:|
| Development | 70.8333% | 0.004096456 | −0.008359637 | −0.004263181 |
| Calibration | 73.4375% | 0.003428719 | −0.009701402 | −0.006272684 |
| Confirmation | 76.7361% | 0.003044946 | −0.008705938 | −0.005660992 |

Confirmation symmetric optimism is about 3.045 times the practical target of 0.001. The opposite-half oracle retains approximately 0.00566 objective units of point headroom, but it selects using future information unavailable to the router. Neither observation proves that the current features can recover that headroom or that future noise alone explains the failure. The quantities are descriptive saved-data diagnostics, without a newly computed inferential interval. [S-DIAGNOSTICS]; [S-CLAIMS] WM16-TWIN-SYMMETRIC-OPTIMISM, WM16-TWIN-SPLIT-AGREEMENT.

Root 84 illustrates conditional success without changing the aggregate conclusion. Its stored seed tuple is [202611291605, 3, 84]. It was chosen after inspecting outcomes as the median of the 27 confirmation roots with negative checkpoint-mean primary-minus-cost-weighted loss. The primary chose no-query at all three checkpoints, purchasing no views while still allocating repair actions from the base information. The cost-weighted comparator purchased two, one, and one views. [S-CASES] TWIN_CONFIRM_MEDIAN_BENEFICIAL_ROOT_84.

| Fixed checkpoint | Primary objective | Cost-weighted objective | Primary minus comparator |
|---|---:|---:|---:|
| 17 | 17.065339855 | 17.061544615 | +0.003795240 |
| 43 | 17.080768238 | 17.086756390 | −0.005988152 |
| 97 | 17.099909413 | 17.110392404 | −0.010482991 |

The root-mean difference is −0.004225301, with improvement at two checkpoints and deterioration at the third. This is an observed example of avoiding an unhelpful query path. It does not reveal why the model made that choice: the saved bank retains feature vectors and plans but not the raw seven-day histories or predicted routing costs. Only the first 20 of the 36 saved features enter the primary. The post hoc selection rule, missing raw detail, and lack of an individual-root interval are part of the case's interpretation. [S-CASES]; [S-CONTRACTS].

### 9.10 Development lessons and measured implementation performance

The development history progressively strengthened the comparison. Early versions used repeatedly exposed historical panels; new futures on those supports were not independent confirmation. Recovery and hash matching of the original calibration CSV in v0.10 enabled fresh simulator roots. Later work tested direct versus conditional targets, expanded prequery features, pooled costs, abstention, geometry, and budget allocation. The v0.11/v0.12 studies stopped at development, and v0.13–v0.15 did not execute confirmation after failing earlier requirements. These are distinct from the fully executed v0.16 confirmation failure. Across this history, correcting targets or adding capacity did not consistently produce observable policy value. [S-HISTORY]; [S-DOS] §§8.5–8.7.

There are nevertheless concrete engineering results. The original compiled local controller kernel reported normal p50/p95/p99 latency of 3.6/11.6/27.4 microseconds over 9,663 replans and stress latency of 3.3/10.5/33.0 microseconds over 8,954 replans, from 48 days per environment. These are local-kernel measurements without a speedup comparator. They exclude network, physical response, and external public solvers. [S-TWIN] p.25; [S-SUPPLEMENT] OTW-19.

In v0.13, an adapter removed calculations for unused checkpoint heads and preserved all 27,648 development choices exactly. Timing included input/action inference, gating, and the selected policy on four specified roots, three checkpoints, six conditions, and two alternating orders. Median times were 4.458 ms for no-query, 18.108 ms for teacher, 21.549 ms for cost-weighted querying, and 18.080 ms for three-cost Ridge. Shared-host load differed between the original and adapter timing periods, so their ratio cannot be assigned entirely to the optimization. [S-V13-TWIN] §6.

A separate reachable-leaf bound preserved policy identity in 144 comparisons but achieved zero early stops and zero mean tree-row savings. It raised median runtime from 18.158 to 55.946 ms and was not adopted. Conversely, the earlier cheap stage-zero gate verified zero query-model rows when it stopped. These findings concern different mechanisms. Purchased views, regression rows, checkpoint heads, update blocks, selected futures, generated futures, and wall time remain separate resource measures. [S-V13-TWIN] §6; [S-DOS] §8.6.

### 9.11 Supported conclusions

TwinResolve supports bounded positive claims for measured current forecasting, censored latent-current estimation, and a small daily exchange improvement under its own energy and tail requirements. Stronger comparisons also show that physical scheduling can outperform a more elaborate learned controller, that an elementary direction rule can improve a field residual model at one site, and that forecast improvements can worsen downstream control. [S-TWIN] pp.7, 16, 23–25; [S-SUPPLEMENT].

TwinResolve-ValueRoute contributes an explicit query-before-information contract, signed adaptation and allocation accounting, exact finite-budget assignment, and a reproducible comparison of observation-dependent routers. Its latest six-arm experiment does not establish a replacement for the strong constant policies. The remaining scientific distinction is between information genuinely predictive of conditional query value and uncertainty in estimating that value from finite futures. Resolving it requires new independent evidence, including separation of allocation pilots from fitting targets and measured acquisition costs if operational value is claimed. The current fixed-checkpoint, single-price, single-penalty simulation cannot answer those broader questions. [S-TWIN-CONF]; [S-CONTRACTS]; [S-DOS] §8.8.
