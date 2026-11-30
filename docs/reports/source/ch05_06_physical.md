## 5. Physical-Causal Interpretability: Physics, Observability, and Original Studies

### 5.1 Research question and evidence scope

Physical-Causal Interpretability studies the difference between predicting an electric vehicle's charging current and understanding how that current would change under an intervention. The distinction matters because the charging command describes available supply, whereas delivered current also depends on the vehicle's ability to accept charge. A vehicle drawing 6 A under a 6 A command may be supply constrained, battery constrained, or compatible with several different battery states. Accurate prediction under the observed command does not by itself determine the response to a higher command or to a change in a latent physical variable. ([S-PC], pp. 1–3; [S-DOS], §5.1)

The original project addressed five connected questions: factual forecasting, the magnitude and sign of physical intervention effects, the functional role of internal representations, the value of additional observations or training labels, and the protection of cases that should remain unchanged. Its six research rounds combined public measurements from US and UK charging systems, controlled German vehicle records, and synthetic physical experiments. The research suite subsequently extended this work through Physical-Causal-Intervention, whose Representation and Output branches are examined in Chapter 6. The original field evaluations and the later synthetic intervention experiments have different populations, targets, and evidence levels. ([S-PC], pp. 3–16; [S-ORIGINAL-SYNTHESIS], §§3.1, 5)

The original numerical results below were checked against the audited technical report and its page-level claim register. They have not all been independently reconstructed from original field prediction arrays for this report. The later results in this research suite additionally connect to archived code, result files, and recorded array audits. This distinction preserves the positive field evidence without presenting it as fresh validation of the latest intervention policies. ([S-SUPPLEMENT], OPC-01–OPC-14; [S-AUDIT]; [S-BASELINE-QA])

### 5.2 The charging law and the five-minute prediction target

Let \(s\) denote state of charge, \(T\) the state of charge at which tapering begins, \(P\) the maximum acceptance current before tapering, \(C\) battery capacity in kWh, and \(u\) the commanded supply current in amperes. In the inherited source model, instantaneous acceptance is

\[
I_{\mathrm{acc}}(s)=P\min\left(1,\frac{1-s}{1-T}\right),
\qquad I(s,u)=\min\{u,I_{\mathrm{acc}}(s)\}.
\]

The distinction between \(P\) and instantaneous acceptance is essential: a vehicle with a large \(P\) may accept little current near full charge. The model uses a fixed voltage of 208 V and integrates the state transition over five minutes. With \(K=208/12000\), energy conservation over one interval gives

\[
C(s^+-s)=K\bar I,
\]

where \(\bar I\) is the interval's mean current. The forecasting target is therefore an integrated mean, rather than the instantaneous current at the query time. Meter noise is added separately to observations. ([S-DOS], §5.1.2; [S-PC], pp. 5, 22–23)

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

These cases distinguish an interval that remains supply limited, an interval that enters taper limitation, and an interval that starts taper limited. Integrating the changing state is necessary even when the command is constant. The resulting command-response curve starts at zero, is nondecreasing and concave, and has slope at most one. Those properties later support a constrained output projection. They are properties of this specified law; their applicability to another charging law or a noisy field target requires separate checking. ([S-DOS], §§5.1.2, 5.4.3)

The original numerical cross-check compared this law with ACN-Sim on 512 trajectories and 4,608 bins, reporting agreement within approximately \(2.6\times10^{-13}\) A. This establishes a precise implementation correspondence for the tested configurations. It does not establish that the model captures every vehicle's battery dynamics. Other taper laws and degraded sensors were accordingly treated as separate experimental conditions. ([S-PC], pp. 5, 10–11, 25)

### 5.3 Observability: what the same charging history cannot identify

A constructive example makes the information limit explicit. Two vehicles have capacity 64 kWh, initial state of charge 0.90, and a 32 A command. One has \((T,P)=(0.80,16\,\mathrm{A})\); the other has \((0.70,24\,\mathrm{A})\). Both have \(P/(1-T)=80\) A and generate the same current and state trajectories over the observed 80-minute taper history. Setting \(P\) to 20 A nevertheless produces effects of +0.800943 A and −0.646336 A. A policy receiving only the identical history cannot distinguish the two intervention signs. Under equal prior weight on this pair, its sign accuracy is at most 50%, and its minimum possible worst-case absolute effect error is half the 1.447279 A separation, approximately 0.7236 A. ([S-PC], p. 11; [S-DOS], §5.1.3)

[[FIGURE:F11]]

This is a finite counterexample under a stated observation contract. It does not estimate how often such ambiguity occurs in field data. It also does not imply that all observed model error is unavoidable. In a later blind synthetic evaluation, the 32 A factual lower bound was 3.887733 A, while the evaluated boosting predictor had MAE 12.644305 A. An irreducible information limit and substantial avoidable approximation error can coexist. Additional sensing can change the former; better fitting or a better inductive structure can address the latter. ([S-DOS], §§5.1.3, 5.5.2)

This distinction also constrains interpretation of probes. A linear readout may recover an ordering correlated with \(P\) without identifying \(P\) uniquely. A successful representation patch may correct output bias without providing evidence that the patched direction is a necessary physical mechanism. The original project therefore added wrong-direction, random-direction, full-donor, output-correction, erasure, independent-rescue, and support checks. These tests ask different questions and cannot be replaced by a single prediction score. ([S-PC], pp. 3–5, 14–16)

### 5.4 Models, data, and field forecasting

The central neural reference is deliberately small. It takes eight history tokens and one query token, each containing normalized command, measured current, and a query indicator. A linear input map expands three channels to width 24, followed by learned positional representations, one Transformer encoder layer with three attention heads and feed-forward width 48, and a \(24\rightarrow32\rightarrow1\) GELU prediction head. The model has 6,017 parameters. Comparisons include a 4,745-parameter GRU, persistence and taper rules, observable Ridge and multilayer predictors, histogram gradient boosting, and physical inversion. The project consequently tests small-model structure and information use, rather than large-model scaling. ([S-PC], pp. 22–23)

Initial experiments already exposed the gap between a favorable intervention comparison and a sufficient explanation. Single-cause swaps in an effect-supervised model reduced MAE by 0.878 A against a random rank-four direction, with reported interval [0.861, 0.896] A. Under mixed donors, however, target-direction error was 2.558 A, compared with 2.303 A for full-donor transfer and 2.128 A for observable Ridge. Approximately 74–77% of edited representations exceeded a development support-distance threshold. In a separate matched retraining comparison, all-edge output supervision improved OOD error from 0.834 to 0.759 A, while interchange supervision reached 0.785 A and worsened mixed-donor error. These results motivated stronger observable controls and explicit support checks, rather than treating every successful patch as recovery of an isolated physical cause. ([S-PC], pp. 4–5, 18, 25)

The field records have different temporal and statistical meanings. US ACN-Data supplies current and pilot histories from Caltech, JPL, and Office 01. UK Electric Nation supplies measured current and charger-interpreted allocation, with measurement age and changing reporting cadence. KIT supplies controlled records across 16 vehicle types and 12 manufacturers, including short-horizon command responses. Field forecasting generally averages eligible windows within sessions before weighting sessions equally. KIT response analyses use their own event eligibility and vehicle-type weighting. Windows, seconds, sessions, chargers, and vehicle types are consequently not interchangeable sample counts. ([S-PC], pp. 3–11, 15, 26–27)

Table 7. Selected original field and information-acquisition results. Intervals are reproduced as reported; a confidence level is not supplied where the checked passage does not establish it.

| Study and claim | Population and comparator | Result | Scope and qualification |
|---|---|---|---|
| Frozen taper transfer, OPC-01 | UK: 249 chargers, 1,469 sessions, 16,898 windows; capped persistence | MAE 0.492→0.416 A; reported difference −0.0757 A; session interval [−0.0917, −0.0605] A | Week and device intervals also favor taper. Geographic and operational transfer is retrospective. |
| Recent-measurement residual, OPC-02 | 60 held-out chargers, 631 sessions, 3,461 windows; locally retrained gated residual | MAE 0.469401→0.407804 A, a 13.1% reduction | Only 3 chargers and 18 sessions were absent from every previous round. |
| Tail forecasting, OPC-03 | Same later UK cohort; taper reference | Severe errors 7.10%→5.42%; 95th-percentile absolute error 3.046→2.117 A | The comparator differs from the 13.1% result. |
| Large-drop prediction, OPC-04 | Same UK evaluation; training-prevalence predictor | Brier score 0.083→0.047; precision 75.4%, recall 54.9%, average precision 0.648 | Prediction of an observed current drop is not identification of an independently labeled physical fault. |
| Acceptance sensing, OPC-06 | 1,152 synthetic scenarios, 2,304 effects; equal-cost extra history | Sign reporting 23.52%→33.25%; conditional error 3.51%→1.31% | Noisy \(P\) sensor with standard deviation 1 A; added information changes the observation contract. |

Sources: ([S-PC], pp. 6–11, 24; [S-SUPPLEMENT], OPC-01–OPC-04, OPC-06).

The frozen taper rule extrapolates a stable decline only when recent command variation is small and the last three currents are nonincreasing; otherwise it returns to capped persistence. Its UK improvement was concentrated in conditions for which this assumption is useful. Stable-declining windows improved from 0.759 to 0.499 A, whereas the 106 restart windows remained at 4.240 A for both methods. The source records predate the US evaluation period, so the experiment is not a prospective deployment trial. ([S-PC], pp. 6–7)

The later residual model uses recent current, the preceding minute's current, local trend, and measurement age. Its result demonstrates the value of respecting the observation process. However, the much smaller cohort that was entirely new across all research rounds did not improve uniformly in both mean and tail error. The broader 60-charger result supports a current-round holdout claim, with explicit limits on project-wide novelty. ([S-PC], pp. 8–9; [S-SUPPLEMENT], OPC-02–OPC-04)

Timing semantics were independently consequential. Injecting a 120-second input delay into a replay of 828 UK sessions and 4,975 targets increased MAE from 0.4489 to 0.6621 A. This is a controlled replay perturbation, not a measurement of physical command-application latency. In KIT's separate downward-command study, 2,492 of 2,520 eligible events met the response criterion within 30 seconds, with reported median and 95th-percentile response times of one and two seconds among confirmed events. The seconds-scale response target is different from the five-minute forecast. ([S-PC], pp. 10–11, 24)

### 5.5 Inversion, selective signs, and additional sensing

Physical inversion searches for states compatible with a history and recomputes the intervention under those states. The original implementation combined 72 discrete states with 1,024 continuous Sobol candidates over initial state of charge, taper threshold, acceptance, capacity, and taper exponent, retaining 14 fits per history. It matched unchanged source/donor conditions, exchanged the requested coordinate, reintegrated the dynamics, and summarized effects through a weighted median. A separate 768-root calibration set expanded intervals using the maximum miss across the two effects. This construction makes the source-law assumptions visible, but a large compatible set can produce broad uncertainty. ([S-PC], pp. 6–7, 18)

Longer history helped in some conditions and hurt in others. Extending 40 to 80 minutes reduced unseen-combination effect MAE from 0.268 to 0.010 A, but off-grid MAE increased from 1.330 to 1.419 A. Off-grid joint coverage of 95.3% came with mean interval width 9.669 A and sign resolution of only 10.6%. Robust treatment of battery-management observations subsequently reduced MAE from 0.827 to 0.759 A and width from 10.803 to 7.091 A across 1,152 roots in six conditions. Pooled joint coverage changed from 97.0% to 95.1%, while the law-shift condition reached only 91.1%. High pooled coverage therefore did not establish uniform conditional coverage. ([S-PC], pp. 6–9, 19, 25; [S-SUPPLEMENT], OPC-05)

The acceptance-sensor comparison in Table 7 reported 440 effects under both policies, 102 under extra history alone, and 326 under \(P\) sensing alone. Among the shared reports, extra history made five errors and sensing made two. The paired, condition-stratified intervals were [+7.94, +11.46] percentage points for reporting coverage and [−3.87, −0.57] percentage points for conditional error. The cited passage does not specify the confidence level. A pre-taper-history alternative reported more signs, 808, with 16 errors, so the sensor's advantage is not uniform over every information-acquisition option. ([S-PC], p. 11; [S-SUPPLEMENT], OPC-06)

Information availability and solver quality also separated sharply. Restricting the witness solver to the two true candidates yielded 1,999 correct joint reports in 2,000 sensor draws; the unrestricted inverse reported once and was wrong. On an opposite-sign benchmark, frozen target axes recovered neither pair of signs in 256 base-law and 260 alternate-law eligible cases, despite often ordering effect magnitudes correctly. Direct inversion reached 73.8% and 43.1% both-sign accuracy; adding a linear residual increased these to 80.9% and 56.2%. A further \(P\)-measurement experiment reduced \(P\)-effect MAE from 1.521 to 0.788 A but increased factual MAE from 0.420 to 0.495 A. These are separate benefits and costs of an expanded observation contract. ([S-PC], pp. 10–11, 19–20, 24; [S-SUPPLEMENT], OPC-07–OPC-08)

### 5.6 Acquisition and computation: gains depend on the accounting boundary

Early individual-label utility estimates did not predict the value of a selected batch reliably. Frozen-encoder proxy scores showed positive ranking correlations, yet uniform random acquisition outperformed the resulting 819-root batches. The next method consequently trained on actual batch retraining gains and added a diversity term. With 819 selected roots and 200 updates across six pools, it reduced MAE from 0.792 to 0.739 A, whereas gain-only selection reached 0.823 A. All six pool directions improved. A warmed equal-time comparison remained favorable at 0.755 versus 0.792 A, with reported difference −0.037 A and interval [−0.063, −0.013] A. ([S-PC], pp. 6–9, 19, 25; [S-SUPPLEMENT], OPC-09)

The acquisition scorer required development work. Charging its reported 74.1–139.9 CPU seconds entirely to one short acquisition run exhausted that run's budget and produced MAE 2.967 A. Under a new law, the frozen scorer reduced random-selection MAE from 0.8469 to 0.7626 A, approximately 9.96%, but only four of six pools improved and the exact two-sided sign-flip test gave \(p=0.156\). A reported bootstrap interval excluding zero did not remove the small-pool uncertainty. Both methods reached a specified target at 351 roots, so that experiment did not identify a unique annotation-saving rate. ([S-PC], pp. 8–11, 19, 25; [S-SUPPLEMENT], OPC-09–OPC-10)

Adaptive physical search provided a more direct cost-quality tradeoff. Expanding only selected cases to the dense search reduced measured whole-test time from 6.42 to 4.77 seconds, approximately 25.7%, while effect MAE increased from 0.7652 to 0.7708 A. Against a count-matched uniform search, the reported accuracy interval included zero. These measurements support a bounded engineering tradeoff on the measured host. They do not establish an end-to-end deployment speedup or a computation-free acquisition benefit. ([S-PC], pp. 10, 25; [S-SUPPLEMENT], OPC-13)

### 5.7 Structured physical state and the limits of native-mechanism claims

The shared-state study explicitly engineered a connection between forecasting and intervention. A Transformer adjusted likelihoods over 256 fixed Sobol candidates for \((S,T,P,C)\), retained the top 16, and used a physical decoder for both tasks. Shared-state models used the same distribution for factual prediction and intervention; coordinate-swap supervision encouraged the exchanged state to produce the requested effect. The factorial comparison separated shared versus parallel state representations from coordinate-swap versus output-edge supervision. Structural models had 5,584 parameters; the legacy neural reference had 6,017. ([S-PC], pp. 12, 22–23)

Table 8. Canonical shared-state results, with distinct comparators retained.

| Comparison | Recorded result | Interpretation |
|---|---|---|
| Output-edge neural reference to shared state with coordinate swaps | 0.667041→0.446862 A on 10,368 OOD roots | Approximately 33.0% lower factual MAE at equal update count; reported gain interval [0.206, 0.233] A. |
| Shared state with edge supervision to coordinate swaps | Gain 0.051 A; interval [0.048, 0.055] A | Supervision benefit within the shared architecture. |
| Matched, untrained 256-candidate physics | 0.446429 A | Learning-specific factual advantage is unresolved; reported gain interval [−0.00731, +0.00646] A. |
| Larger 1,096-candidate inversion | 0.400061 A | A stronger comparator with larger candidate support. |
| Same-case joint improvement over shared edge supervision | Wins 6.40%, losses 2.64%; net +3.76 pp, interval [2.85, 4.65] pp | Requires newly correct opposite signs and factual improvement of at least 0.10 A on the same eligible case. |

Sources: ([S-PC], pp. 12–13, 19–23; [S-SUPPLEMENT], OPC-11–OPC-12).

The canonical experiment excluded 184,741 historical four-world signatures after an initial execution contained 55 test overlaps. Its factual and joint-improvement requirements passed, while both-sign superiority, nuisance-null preservation, and mediation requirements failed. Identity substitution was exact in more than ten million tensor checks, yet different histories with equal latent state still produced spurious effects in some cases. Exact software identity therefore did not establish semantic invariance. Equal-CPU composite claims also failed: median training time was 8.62 seconds for the shared-swap model versus 2.70 seconds for the neural edge reference. Field-specific taper or residual methods remained substantially stronger. ([S-PC], pp. 12–13, 20)

The final original study returned to a different question: whether factual training had produced a distinctive, functionally necessary acceptance direction. Three factual-only networks correctly ordered the 2,048 high-supply challenge pairs, but predicted separation was approximately 0.970 A against a true 4.959 A. Near-perfect supervised probe ordering was also obtainable from an untrained network or a simple history summary. Erasure and independent rescue failed the required 0.10 A effects. A 26-parameter targeted rank-two correction lowered factual MAE from 3.308471 to 2.811396 A, but generic internal correction reached 2.390 A, direct output correction 2.433 A, and full-history boosting 1.489 A. ([S-PC], pp. 14–15, 20, 23; [S-SUPPLEMENT], OPC-14)

A descriptive decomposition attributed 97.46% of the targeted correction's aggregate gain to common-level error and 2.54% to the between-world gap. This is a decomposition of prediction error, not a neural mediation proportion. All four original primary composite claims failed. The positive forecasting and structured-state results remain valid within their comparisons, while the claim of a uniquely identified acceptance mechanism remains unsupported. The audited source also removed 40 factual placeholder cells attached to an effect-only method; those cells are not treated as factual evidence here. ([S-PC], pp. 14–17)

## 6. Physical-Causal-Intervention: Representation and Output

### 6.1 Two intervention locations and two information contracts

Physical-Causal-Intervention extends the original study by testing how an existing predictor should be changed. The Representation branch intervenes in an internal hidden state and asks whether physical effects improve while unchanged conditions are preserved. The Output branch changes the predicted current vector and learns when a bounded correction should be used. The two branches share physical ideas but do not receive identical operational inputs. Representation experiments deliberately provide recipient, donor, and crossed-condition observations. Output inference receives the observable history of one world and features derived from fixed predictors. ([S-CONTRACTS], §§1–2, 6)

[[FIGURE:F03]]

A Representation root crosses acceptance change, command-history change, and independent observation noise in a \(2\times2\times2\) design. Query-time state of charge, taper threshold, and capacity are matched; initial state is solved so each proposed history reaches that query state. All required combinations must be feasible before a root is retained. Four cells change acceptance and four are physical nulls. Each has two worlds and four commands, 8, 16, 24, and 32 A. These dependent views remain together in evaluation and bootstrap resampling. The v0.16 confirmation set therefore contains 512 independent roots, not 32,768 independent predictions. ([S-DOS], §5.3.2; [S-NATIVE-CODE]; [S-CONTRACTS], §§2, 5)

Output roots contain two worlds and the same four query commands. Five equally weighted groups comprise two response challenges, A and B, a broader ordinary group, and interventions in initial state of charge or taper threshold. The challenges use physical truth and observation conditions to construct informative comparisons; they do not represent the prevalence of cases arriving at a charging station. Hidden state, group identity, the other world's history, and future truth are excluded from the local execution features. They can nevertheless determine training targets, enriched sampling, and evaluation strata. ([S-DOS], §5.3.1; [S-CONTRACTS], §6, L06)

### 6.2 Endpoints: response fidelity, counterfactual error, and protection

Let \(b\) be an unpatched recipient prediction, \(p\) the intervention prediction, and \(y_B,y_D\) the physical recipient and donor-world targets. The Representation endpoints are

\[
e_{\mathrm{effect}}=|(p-b)-(y_D-y_B)|,\qquad
e_{\mathrm{CF}}=|p-y_D|,\qquad
e_{\mathrm{null}}=|p-b|\quad\text{on null cells}.
\]

Effect error measures the change induced by the intervention. Counterfactual error additionally includes the base predictor's bias. Agreement with the donor's model prediction is another quantity and does not replace agreement with physical truth. Null preservation is summarized through an overall mean, a maximum across cell-command means, and a mean of within-root maxima. These aggregation orders answer different safety questions. ([S-DOS], §5.3.3; [S-CONTRACTS], §5)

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

A new event created by correction is harm; removal of an existing event is avoidance. The paired risk difference is the difference between those probabilities. A percentile over individual prediction errors is not the same endpoint as this within-root maximum event. ([S-OUTPUT-RESULT]; [S-CONTRACTS], §5)

### 6.3 Intervention and projection methods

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

Fixed orthogonal bases preserve rank and orthonormality. Strength alone uses 17 parameters; strength plus rotation uses 34. Comparisons against output interpolation with the same information and parameter count test whether the location of correction contributes beyond flexible output adjustment. Equal intervention strength is weaker matching than equal achieved distortion and is identified as such in the historical results. ([S-DOS], §5.4.4; [S-V13-PC])

The lineage includes genuine adapter training. In v0.06, a \(24\rightarrow8\rightarrow24\) residual adapter with 416 parameters was trained while the encoder and prediction head remained fixed. Factual versus interchange supervision and identity regularization formed a factorial comparison. The configured intervention slot and an alignment discovered afterward were both evaluated. This applies ideas associated with interchange intervention training and distributed alignment to a specific charging problem; the successful implementation does not itself establish the general causal-abstraction conclusions of those research frameworks. ([S-DOS], §§5.4.4, 5.5.2; [R-IIT]; [R-DAS]; [S-RELATED])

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

The inequality follows from \((v-p)^\top(y-p)\le0\). It concerns squared error for the same vector. It does not guarantee improvement in absolute response error, every command, or rare-event risk. ([S-DOS], §5.4.3)

Early bounded corrections were centered on the projected baseline. From v0.12, the action instead projects into \(\mathcal C\cap B_\infty(b_{\mathrm{raw}},0.20\,\mathrm{A})\), preserving a 0.2 A movement limit relative to the actual original prediction. If the intersection is infeasible or lacks a numerical certificate, the action returns the original prediction. The resulting contract is bounded movement and nonincrease of the recorded shape violation, not universal membership in \(\mathcal C\). A coordinatewise movement bound \(\delta\) also bounds the change in the four-term response contrast by \(4\delta\); it does not bound that contrast's error against truth by the same amount. ([S-V12-PC]; [S-DOS], §5.4.3)

### 6.4 Development through v0.15: what successive controls resolved

The development sequence progressively separated diagnostic usefulness, average prediction gains, intervention-specific gains, and protection. It cannot be represented as a single monotonic accuracy curve because populations, comparators, and acceptance criteria changed. Table 9 summarizes the early stages; the later stages are discussed separately because they supply the frozen components of v0.16. ([S-HISTORY]; [S-DOS], §5.5)

Table 9. Early Physical-Causal-Intervention development and the inference supported by each stage.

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
| v0.10 | A refined 57-point strength control tested that alternative | Profiled optimization became worse by approximately 0.017–0.018 A; further complexity was stopped. Rare-event gating also failed. |

Sources: ([S-DOS], §§5.5.1–5.5.3; [S-V08-PC]; [S-HISTORY]).

Several findings explain why apparently promising approaches were not advanced. In v0.03, better error prediction did not become a unique retraining benefit, and diagnostic ablations added substantial forward-pass cost. In v0.06, the configured interchange slot improved from 2.454224 to 1.117236 A with joint interchange and identity training, but independently discovered effect MAE was 0.791063 A against 0.750612 A for factual training. Learning to use a designated path and discovering a generally superior alignment are different outcomes. In v0.10, nonzero feasible intervention strength was not supported across all three checkpoints. ([S-DOS], §§5.5.1–5.5.3)

The v0.11 Representation study selected one frozen factual checkpoint, 97, with rank-two direction and strength 0.1. It evaluated 512 effect roots and 256 identity roots. Effect MAE differences against no intervention, random direction, and orthogonal direction were −0.235204, −0.305175, and −0.188432 A, with adjusted upper bounds −0.215944, −0.282060, and −0.173837 A. Mean identity distortion was 0.038780 A with upper bound 0.046898 A, satisfying that study's criteria. However, 27 of 256 identity roots exceeded 0.1 A in root-mean distortion, and the random controls matched strength rather than achieved distortion. This is a positive, restricted intervention result. ([S-V11-PC]; [S-HCLAIMS], H11-NATIVE-CONTROLS)

The crossed v0.12 benchmark introduced history and noise nuisances and stronger interpolation controls matched on discovery distortion. On 768 confirmation roots, the internal method's effect MAE was 2.741013 A versus 2.764414 A for output interpolation. The difference, −0.023401 A, was favorable, but its adjusted upper bound −0.015322 A did not clear the required −0.02 A practical improvement. Identity protection passed. In the Output branch, the new cap centered on the original prediction obtained 11,972 certificates and 828 infeasible fallbacks among 12,800 histories, with no numerical fallback. Its mean improvements still did not satisfy the tail criterion. ([S-V12-PC]; [S-HCLAIMS], H12-NATIVE-OUTPUT)

Conditional rotation in v0.13 produced a larger diagnostic effect gain at 16 and 24 A: 1.483341 A versus 1.627005 A for the matched 34-parameter output comparator on 768 roots, an 8.83% reduction. The adjusted upper difference was −0.109109 A. Yet development at the fitted 8/32 A commands had favored the output comparator, and calibration and confirmation null bounds exceeded 0.1 A. Output's expanded raw/half/full menu likewise failed; optimizer continuation did not find a threshold meeting response and risk conditions on the additional development data. The positive diagnostic comparison did not erase those failures. ([S-V13-PC]; [S-HCLAIMS], H13-NATIVE-ROTATION)

In v0.14, stronger protection reduced mean root-maximum null distortion from 0.227770 to 0.032864 A and roots above 0.1 A from 317 to 67 of 768. Effect MAE worsened from 1.613258 to 1.867534 A. Command-level analysis localized the substantial internal benefit at 24 A; other commands favored output correction. The contemporaneous Output cost policy improved over the previous binary policy but remained statistically indistinguishable from the stronger v0.12 response reference and failed risk conditions. [S-V14-PC]

The v0.15 routers learned predicted effect and null costs over fixed actions. Their 256-root diagnostic confirmation, reduced before outcome inspection from a planned 768 because of runtime constraints, showed internal effect MAE 1.854796 A versus output routing 1.849494 A. A 24 A internal advantage remained, but the overall difference favored output routing. Output's benefit-and-margin selector improved over the original model while losing to the frozen v0.12 reference. The historical narrative's secondary output-router values were later reconciled to saved-data replay: absolute counterfactual MAE 2.033047726495206 A and mean root-maximum null distortion 0.07241218106616065 A. The primary effect and decision were unchanged. ([S-DOS], §5.5.6; [S-BASELINE-QA])

### 6.5 v0.16 Representation: preserving the 24 A benefit while protecting 32 A

#### 6.5.1 Architecture, training, and selection

The latest Representation experiment freezes the encoder, prediction head, adapters, directions, standard and protected interventions, and v0.15 routers. It adds one histogram gradient boosting regressor predicting how much a protected 32 A output would reduce within-root null distortion. Training reuses 512 archived v0.15 roots; fresh development, calibration, and confirmation contain 192, 384, and 512 roots. The protocol's optional 256-root fallback fit was not used. Thus 1,088 roots are newly generated for this experiment, and the old fitting roots are not counted again as new evidence. ([S-PROTOCOL]; [S-NATIVE-CODE]; [S-NATIVE-RESULT])

The regressor's 78 inputs combine 69 aggregated recipient/donor features with three disagreement summaries, three predicted null costs, and three predicted effect costs. The 69-feature block summarizes 16 local features using mean, standard deviation, minimum, and maximum, adds four baseline-prediction summaries, and includes the command. Local features cover predictions, recent-current summaries, command summaries, hidden-state distance, and projected distance. This is an observable contract within the supplied intervention assay; it has not been demonstrated as a single-vehicle field input interface. ([S-CONTRACTS], §§2, 6, L05; [S-DOS], §5.3.2a)

For root \(r\), the training target is

\[
t_r=
\max_{\mathrm{null},w}|p_{\mathrm{ordinary},r,w,32}-b_{r,w,32}|
-\max_{\mathrm{null},w}|p_{\mathrm{protected},r,w,32}-b_{r,w,32}|.
\]

It predicts reduction in intervention distortion, not factual current error or a calibrated event probability. The model uses squared-error loss, 70 boosting iterations, learning rate 0.1, at most seven leaves, at least 22 samples per leaf, L2 regularization 2, and no early stopping. ([S-NATIVE-CODE]; [S-MODELS])

The principal hybrid uses the internal router at 24 A and output routing at 8, 16, and 32 A. Alternatives shrink the 32 A intervention amplitude to 0.875 of its original value, or replace it with protected output when a simple disagreement score or the learned score exceeds a threshold. Development considers six nominal upper-score fractions, from 5% through 100%, prioritizes the null bound, and then ranks mean effect differences. Both guards selected the nominal 5% option. The learned threshold was 0.0588062, but a frozen score threshold does not enforce a fixed fraction on later data: it switched 29 of 512 confirmation roots. ([S-NATIVE-CODE]; [S-NATIVE-RESULT])

#### 6.5.2 Confirmation results and the protection failure

At both calibration and confirmation, adoption requires the one-sided 99% upper bound on effect-MAE difference versus output routing to be below −0.02 A, and the 99% upper bound on the maximum null cell-command mean to be at most 0.10 A. Both bounds use 2,000 whole-root bootstrap draws. The null statistic takes the maximum over 16 cell-command means after averaging worlds; it is not a guarantee that every root has distortion below 0.10 A. ([S-CONTRACTS], §§4–5; [S-PROTOCOL])

Table 10. Representation confirmation on the same 512 roots. Differences are candidate minus output routing; all current composite criteria fail.

| Policy | Effect MAE, A | Absolute CF MAE, A | Effect difference, A | 99% effect upper, A | 99% null upper, A |
|---|---:|---:|---:|---:|---:|
| Frozen output router | 1.770021 | 1.906516 | 0 | 0 | 0.134299 |
| Internal intervention at 24 A | 1.722192 | 1.853716 | −0.047829 | −0.020638 | 0.134299 |
| Hybrid with global 32 A shrinkage | 1.819140 | 1.948809 | +0.049119 | +0.076007 | 0.117512 |
| Hybrid with disagreement guard | 1.738635 | 1.870136 | −0.031386 | −0.001532 | 0.128934 |
| Hybrid with learned guard | 1.725963 | 1.857454 | −0.044058 | −0.016911 | 0.126239 |

Sources: ([S-NATIVE-RESULT]; [S-CLAIMS], WM16-NATIVE-OUTPUT-EFFECT through WM16-NATIVE-SIMPLE-NULL).

[[FIGURE:F04]]

The unguarded hybrid clears the effect criterion but fails protection. The learned guard lowers its mean effect error relative to output routing, yet neither confirmation bound clears the required threshold. Its calibration bounds had passed: effect upper −0.028008 A and null upper 0.059459 A. The change from calibration to confirmation is retained as a failure of the frozen policy, rather than repaired by selecting a new confirmation threshold. The baseline router itself exceeds the current null bound, showing that the protection problem also affects inherited output routing. ([S-CLAIMS], WM16-NATIVE-CALIBRATION, WM16-NATIVE-LEARNED-EFFECT, WM16-NATIVE-LEARNED-NULL)

Saved-result decomposition locates the benefit. At 24 A, effect MAE falls from 2.818751 to 2.627433 A, a descriptive 0.191318 A or 6.79% reduction. Learned protection increases 32 A effect MAE from 3.643801 to 3.658885 A. The 8 and 16 A values are unchanged. These command summaries explain the aggregate result; no new command-specific confirmation test was added. ([S-DIAGNOSTICS]; [S-CLAIMS], WM16-NATIVE-COMMAND24)

The null distribution is concentrated. Compared with output routing, the learned policy lowers overall mean null distortion from 0.013993 to 0.012765 A, but increases mean within-root maximum distortion from 0.096099 to 0.103710 A and the number of roots exceeding 0.1 A from 88 to 93. A post hoc decomposition found that five roots accounted for approximately 48.6% of the aggregate 32 A null distortion under the learned policy; the guard switched none of them. This identifies a concrete selection failure in the saved cohort. Whether its cause is insufficient features, an unsuitable target, rare-event scarcity, or inherited action quality remains a hypothesis. ([S-NATIVE-RESULT]; [S-DIAGNOSTICS]; [S-DOS], §5.6.4)

### 6.6 v0.16 Output: predicting benefit, margin, harm, and avoidance

#### 6.6.1 Sampling and model construction

Output tests whether separating harmful and beneficial threshold transitions improves selective correction. It fits four models on each of two distributions: a natural five-group mixture and an enriched mixture emphasizing transitions or proximity to the 7 A error boundary. Both fitting sets have 2,400 roots, but the enriched subset is selected from a separately generated pool of 6,400. The shared benefit and margin models support both the older two-score policy and the transition-aware policy; there are eight fitted estimators, not sixteen. The original predictor, three shape-vector predictors, bounded correction, and historical references remain frozen. ([S-OUTPUT-CODE]; [S-OUTPUT-RESULT]; [S-MODELS])

Table 11. Output sample accounting. Each role contains equal numbers from A, B, ordinary, state-of-charge, and taper groups.

| Role | Independent roots | Roots per group | Use |
|---|---:|---:|---|
| Natural fitting | 2,400 | 480 | Four prediction targets |
| Enrichment pool | 6,400 | 1,280 | Source pool for transition-focused fitting |
| Enriched fitting subset | 2,400 | 480 | Subset of the preceding pool, not additional roots |
| Development | 800 | 160 | Threshold and primary-policy selection |
| Calibration | 2,000 | 400 | Frozen-policy eligibility |
| Confirmation | 8,000 | 1,600 | Final comparison |
| Total newly generated | 19,600 | Not applicable | Counts the enrichment pool once |

Sources: ([S-PROTOCOL]; [S-OUTPUT-RESULT]).

Within each group, enrichment retains roots with harm or avoidance and samples the remainder more strongly near the smallest absolute original/corrected margin. Equal fitted-root counts therefore do not imply equal generation cost. The weighting is not an inverse-propensity correction, and performance is evaluated on separate natural-mixture roles. Natural fitting contained 12 harmful and two avoidance histories out of 4,800; enrichment increased these to 30 and nine. Even after enrichment, positive transition labels are scarce. ([S-OUTPUT-CODE]; [S-OUTPUT-RESULT])

Each history supplies 16 observable or fixed-model features: recent-current level, change, range, mean and variability; command summaries; the original 32 A prediction and distances to output limits; candidate movement at 32 A and across commands; distance to the shape projection; and the mean and variance of the frozen shape ensemble. The other world's history and true outcome are excluded. Paired physical truth nevertheless defines the training targets, so an evaluation claim must preserve the distinction between local execution information and root-level supervision. ([S-CONTRACTS], §§2, 6, L06)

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

The margin regressor estimates its 0.10 quantile; two classifiers estimate harm and avoidance scores. These history-level labels differ from the final root-level event, which includes both histories. ([S-OUTPUT-CODE]; [S-CONTRACTS], §2; [S-DOS], §5.7.2)

Benefit and margin regressors use 100 boosting iterations, learning rate 0.05, at most 15 leaves, minimum leaf size 50, and L2 regularization 2. The classifiers use 80 iterations, learning rate 0.1, seven leaves, minimum leaf size 45, and L2 regularization 4. Early stopping is disabled. Regressor training emphasizes margins near zero with normalized weights proportional to \(1+4\exp(-|m_{\mathrm{full}}|)\). A quantile loss and classifier outputs do not themselves certify conditional tail probabilities. ([S-MODELS]; [S-OUTPUT-CODE])

#### 6.6.2 Selection and statistical criteria

The two-score policy corrects only when predicted benefit is at least \(g\) and the predicted tenth-percentile margin is at least \(t\). Transition-aware selection additionally requires predicted harm at most \(r\), and harm minus avoidance at most \(r/2\). Development evaluates \(g\in\{0,0.005,0.02\}\), \(t\in\{-0.5,0,0.5\}\), and \(r\in\{0.002,0.01,0.05\}\). The selected primary is the natural-distribution transition policy with \(g=0.005,t=0,r=0.01\). These are fitted score thresholds, not certified risk bounds. ([S-OUTPUT-CODE]; [S-OUTPUT-RESULT])

Development and calibration require a response point improvement greater than 0.02 A, nonincreasing factual MSE, maximum increase across 20 group-command MAE cells at most 0.1 A, nonincreasing point tail risk, and nonincreasing recorded shape violation. Confirmation replaces the relevant point conditions with interval criteria: response upper below −0.02 A, MSE upper at most zero, simultaneous cell upper at most 0.1 A, and conservative tail-risk upper at most +0.005 probability. Replacement also requires response noninferiority to the stronger frozen v0.12 reference. The implementation keeps the development policy fixed at calibration; it does not perform a rescue refit after observing failure. ([S-CONTRACTS], §§4–6; [S-OUTPUT-CODE])

Response and MSE intervals use 20,000 paired-root bootstrap draws, preserving groups and within-root predictions. Their reported endpoints are the 2.5th and 97.5th percentiles. The stored field called `one_sided_upper` is the latter endpoint and is not relabeled a 95% one-sided bound. Cell protection uses a common-maximum bootstrap inflation across 20 means. Tail protection instead combines group-specific Clopper–Pearson harm upper and avoidance lower bounds, allocating \(0.05/(2\times5)\) to each one-sided marginal bound. These different procedures are retained with their actual meanings. ([S-CONTRACTS], §5)

#### 6.6.3 Results: a positive original-model comparison without replacement

Table 12. Output policies on the same confirmation data. Response MAE uses 3,200 A/B roots; MSE and tail use 8,000 roots. Harm and avoidance are relative to the original boosting predictor.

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

Sources: ([S-OUTPUT-RESULT]; [S-CLAIMS], WM16-OUTPUT-FULL-RESPONSE through WM16-OUTPUT-ENRICHED_TRANSITION-TAIL).

[[FIGURE:F05]]

The primary reduces response MAE by 0.043312 A, approximately 2.11%, with 95% interval [−0.049291, −0.037270] A. Factual MSE decreases by 0.018186 A², with interval [−0.021653, −0.014711] A². The maximum protected-cell upper is 0.035210 A. All original-model-relative confirmation conditions pass. These are defensible performance results for the fixed model and registered synthetic mixture. ([S-OUTPUT-RESULT]; [S-CLAIMS], WM16-OUTPUT-NATURAL_TRANSITION-RESPONSE, WM16-OUTPUT-NATURAL_TRANSITION-MSE)

Tail event frequency falls from 287/8,000, or 3.5875%, to 284/8,000, or 3.5500%. The point difference is −0.0375 percentage points. One newly harmful root and four avoided roots account for that change. All discordant events occur in the state-of-charge and taper groups. The conservative upper difference is +0.354580 percentage points, below the allowed +0.5 percentage points but above zero. It supports the registered tolerance criterion, rather than statistical evidence that population tail risk strictly decreased. ([S-OUTPUT-RESULT]; [S-CLAIMS], WM16-OUTPUT-NATURAL_TRANSITION-TAIL)

Two independent requirements prevent replacement. Calibration produced two harms and one avoidance among 2,000 roots, increasing events from 69 to 70 and violating the point nonincrease condition. On confirmation, the primary is worse than frozen v0.12 by 0.021366 A response MAE, with 95% interval [+0.015923, +0.026875] A. Its −0.004647 A point advantage over v0.15 has an interval crossing zero. The better tail count of an enriched alternative does not justify switching the primary after confirmation. ([S-CLAIMS], WM16-OUTPUT-CALIBRATION-TAIL, WM16-OUTPUT-PRIMARY-VS-FROZEN12, WM16-OUTPUT-PRIMARY-VS-FROZEN15)

The ablation also limits causal attribution to the new transition classifiers. On natural fitting, adding transition scores preserves one harm and increases avoidance from one to four, while response MAE rises slightly. On enriched fitting, both policy types have the same two harms and seven avoidances. Because thresholds are selected separately, these are complete policy comparisons, not isolated effects of adding one classifier at an otherwise identical operating point. ([S-OUTPUT-RESULT]; [S-OUTPUT-CODE])

### 6.7 Scientific interpretation and verification boundary

The physical program has established several conditional gains: improved field forecasting from appropriate recent observations, more useful selective sign reports under an added sensor, shared-state prediction gains against a neural edge baseline, and intervention or correction benefits under specified synthetic controls. It has also established that these outcomes do not collapse into one claim about physical understanding. Stronger untrained physics can match structured learning, generic output correction can beat targeted internal edits, and average gains can coexist with null or tail failures. ([S-PC], pp. 6–16; [S-SUPPLEMENT]; [S-DOS], §§5.5–5.7)

For v0.16, the most precise conclusion is that a 24 A internal intervention retains conditional effect benefit, while available guards do not satisfy whole-policy null protection; separately, a transition-aware output policy improves the original predictor's mean criteria and passes its confirmation risk tolerance, but fails calibration and a stronger response comparator. The current record supports neither a replacement policy nor a general latent-mechanism identification claim. These latest failures do not invalidate the earlier comparisons because the objectives, controls, information, and protection criteria differ. ([S-NATIVE-RESULT]; [S-OUTPUT-RESULT]; [S-CONTRACTS], §§4–6)

Recorded audits recompute effects, response errors, factual losses, tail transitions, and relevant bounds from saved predictions. They also check distinct identifiers across 20,688 newly generated Physical roots in the two branches. Such checks establish arithmetic and artifact consistency for the archived implementation. They do not constitute a new field trial, independent external implementation, or confidence statement over every adaptive research decision and retraining seed. The remaining scientific questions concern observable predictors of extreme distortion, direct optimization against the strong response reference, and sufficiently informative rare-event data under a newly frozen evaluation contract. ([S-AUDIT]; [S-BASELINE-QA]; [S-CONTRACTS], §§5–6)
