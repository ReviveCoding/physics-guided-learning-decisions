## Appendix E Mathematical interpretation and aggregation

### E1 Observational equivalence and a finite error bound

The physical counterexample in Chapter 5 contains two latent states that produce the same permitted observation h but different intervention effects, tau_1 and tau_2. Any deterministic estimator g(h) must return the same value for both states. The triangle inequality gives

$$
|\tau_1-\tau_2|\leq |g(h)-\tau_1|+|g(h)-\tau_2|.
$$

Consequently,

$$
\max\{|g(h)-\tau_1|,|g(h)-\tau_2|\}\geq\frac{|\tau_1-\tau_2|}{2}.
$$

Choosing the midpoint attains the bound for that pair. If the two effects have opposite signs and equal prior probability, an observation-only deterministic sign decision is correct on at most one of the two states. These statements concern the constructed pair and specified observation contract. They do not quantify how frequent such pairs are in real data or provide a lower bound for every different observation process. The numerical values in Chapter 5 are the original project's constructed example. [S-PC]

### E2 The algebra of a subspace intervention

Let U have orthonormal columns, so U transpose U is the identity. With recipient representation h_r and donor representation h_d, the subspace replacement is

$$
h'=h_r+UU^{\mathsf T}(h_d-h_r).
$$

Projecting onto U gives U transpose h' equal to U transpose h_d. Projecting onto the orthogonal complement leaves the recipient component unchanged. The intervention therefore replaces one selected subspace while preserving its orthogonal complement algebraically. This does not ensure that the physical effect depends only on that subspace, that the edited representation lies on the model's training support, or that the alignment is causally unique. The random, orthogonal, output, support, and invariance controls in the project test additional hypotheses beyond this identity. [S-PC; R-DAS; S-CONTRACTS]

### E3 Difference signs percentages and percentage points

For an error metric e with a positive comparator value, the relative reduction is

$$
100\frac{e_{\mathrm{comparator}}-e_{\mathrm{candidate}}}{e_{\mathrm{comparator}}}\%.
$$

This is distinct from the absolute difference e_candidate minus e_comparator in the metric's native unit. For an F1 fraction, the percentage-point difference is

$$
100(F1_{\mathrm{candidate}}-F1_{\mathrm{comparator}})\ \mathrm{pp}.
$$

Dividing that difference by the comparator fraction would produce a relative percentage change, which answers a different question. The report uses the measure recorded by the relevant study and does not replace a small absolute change with a large-sounding relative percentage without its denominator. A relative percentage is undefined or unstable when the comparator approaches zero.

### E4 Repeated conditions and scenario-level resampling

Suppose scenario i has K fixed checkpoints or conditions. If the protocol defines a within-scenario average contrast, it is

$$
d_i=\frac{1}{K}\sum_{k=1}^{K}\{L_{ik}(a)-L_{ik}(b)\},
\qquad \bar d=\frac{1}{n}\sum_{i=1}^{n}d_i.
$$

A scenario bootstrap samples n indices with replacement and recomputes the specified statistic while keeping all repeated observations of a selected scenario together. The stored procedures may calculate a nonlinear statistic or a maximum inside each resample, so their code must be followed rather than replacing every bound with a bootstrap of a simple grand mean. The number nK counts repeated measurements; it is not the number of independent scenarios. [S-CONTRACTS]

For TwinResolve, the relevant averaged comparison uses the three fixed checkpoint outcomes within each root. The selected one-sided quantile is 1-0.05/6. For MAPSCALE, F1 is first calculated from pooled counts within a scenario and condition, then aggregated under the prescribed condition set. For physical null protection, the maximum over the specified cell-command means is part of the relevant bound. These aggregation orders are retained in the reproducible calculation. [S-TWIN-CODE; S-MAP-CODE; S-NATIVE-CODE]

### E5 Planning risk and changed-support headroom

Let b_i be the baseline action, a_i the selected action, m_i(a) the true minimum clearance margin, and p(a) the progress associated with action a. A newly unsafe choice is

$$
N_i=\mathbf 1\{m_i(b_i)\geq0,\ m_i(a_i)<0\}.
$$

Its empirical count is the sum of N_i; its empirical rate divides that count by the entire evaluated cohort. Mean progress is the cohort average of p(a_i), including distance from unsafe choices. It therefore cannot replace the risk endpoint.

The changed-support headroom statistic averages the attainable truth-safe improvement on the scenarios where the policy changed the action, with the full cohort in the denominator. It describes how much safe progress was available within the changed support. It is not minimum physical clearance and does not imply that the selected action actually realized all of the available safe gain. The exact action-menu calculation is in the saved evaluation implementation. [S-PRE-CODE; S-CONTRACTS]

### E6 Scope of theoretical statements

The equations above explain recorded definitions and elementary consequences of stated assumptions. They do not supply a new guarantee of causal identification, distribution-free planning safety, global optimal information acquisition, or operation outside the evaluated population. The piecewise charging law and constrained correction in Chapters 5 and 6 depend on their physical assumptions. The literature's theoretical claims remain attached to its own algorithms and conditions. [R-IIT; R-DAS; R-LTT; R-IDENT; R-E2E; R-DEFER]

A common asymptotic time and memory analysis for every algorithm is not currently available. Model dimensions, action counts, candidate counts, future budgets, and measured call reductions are reported where recorded. Extending those facts into full complexity and scalability claims requires the additional analysis and measurements identified in Chapter 13.

## Appendix F Reproduction procedures and artifact identities

### F1 Establish the source baseline

Use the repository at tag v0.16.0 and commit f0eaa04089cb1f30ee281dfe84165861cd914af7. Match the source archive or checkout to its manifest before running numerical checks. Preserve the original result directory. A deliberately edited file requires a new identity and review of the affected claims; regenerating a checksum manifest alone does not validate the changed science. [S-PROVENANCE; S-CI]

The following commands reproduce the operations documented by the frozen repository. Paths in angle-free examples are user-selected locations. They do not refer to directories bundled with this report. [S-REPRO]

### F2 Verify packaged files

From the repository root with Python 3.11 or later:

```bash
python study/code/verify_bundle.py
```

This uses the standard library and checks the packaged study against its contents manifest. A successful identity check is not a model performance evaluation.

### F3 Recompute saved-data evidence

The release audit uses Python 3.12 and the lightweight dependency set:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-ci.txt
python tools/verify_evidence.py --study-dir study --report build/verification.json
```

The verifier checks manifest completeness, JSON and NPZ constraints, Python syntax, the 223-check audit, and saved diagnostics on a temporary copy. Numerical diagnostics use absolute and relative tolerance 1e-10; the receipt separately records exact equality. It checks the source study again afterward. No fitted experiment model, simulator process, GPU, or compiler is required for this saved-data audit. [S-CI]

For a direct audit, use an unused copy destination because the underlying command writes the audit and diagnostic outputs:

```bash
cp -a study /tmp/worldmechanics-v016-audit
python /tmp/worldmechanics-v016-audit/code/audit.py
```

Report a newly completed audit with its own time, environment, and revision. Do not relabel the historical receipt as a new execution.

### F4 Restore dependencies and regenerate experiments

Keep the 15 original dependency archives beneath one parent directory. The v0.14 Core and PrePlan archives must be in the same subdirectory. Their names and expected SHA-256 values are recorded in study/INPUT_SHA256.json. A missing or mismatched archive prevents a valid full regeneration. [S-INPUTS; S-RESTORE-CODE]

```bash
python -m pip install -r study/requirements.txt
python study/code/reproduce.py /path/to/worldmechanics_archives /path/to/new_run
```

The output path must be new or empty. The runner verifies archive hashes, reconstructs the inherited baseline, repeats the recorded baseline verification, fits and evaluates the new branches, runs the MAPSCALE follow-up, and audits the resulting saved data. Logs and outputs belong to the new run directory. Full regeneration is a materially larger operation than the saved-data audit. The reported numerical results refer to the preserved study executions. [S-RUN-CODE]

### F5 Compare regenerated results

```bash
python study/code/compare_runs.py study /path/to/new_run /path/to/replay_comparison.json
```

The comparison is limited to the JSON and array files selected by that implementation. The existing full-replay receipt records 11 JSON files, 327 array files, and 2,631 arrays with no mismatches. It does not establish bitwise equivalence for every platform, a new independent implementation, or field performance. [S-REPLAY; S-REPRO]

### F6 Portable collection

The portable collection's primary records are ORIGINALS_MANIFEST.json, PAYLOAD_MANIFEST.json, TRANSFER_VERIFICATION.json, and the receipts under portable/receipts. The complete archive collection has 16 original ZIP files because it includes the latest source archive in addition to the 15 dependencies. Exact per-file identities are retained in those machine-readable records. [S-PAYLOAD; S-ARCHIVE; S-RESTORE]

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| Portable payload | 3,922,722,816 | f3419e0970feffd52f7691deba81e2a0a7702c0292687cc02603915005f6f0dd |
| Release source ZIP | 17,597,694 | e52f2803da1a12ac3c8b38417344b240f5cc533bf57c59a947e23c2eddfc2fea |
| Original v0.16 ZIP | 17,525,643 | fa737831e43c116c06ceff6c97a59a988b44be6e932c029ccbdf2b1a1d7fa224 |
| Git bundle | Recorded in portable manifest | beb1053fdca34095a1f91a45254692a5468f056ef191857950c08427a32c0a80 |

The source ZIP and original v0.16 ZIP are distinct artifacts with different sizes and hashes. They should not be substituted on the assumption that a similar name implies identical contents. The report package contains the records and procedures, not the multi-gigabyte payload itself. [S-RELEASE; S-PAYLOAD; S-ARCHIVE]

### F7 Report and figure regeneration

The report package contains the English source, the exact extraction data for the numerical figures, plotting code, citation mapping, figure metadata, and verification records. Plots use saved values or deterministic aggregation of stored arrays. No new training, simulation roots, or bootstrap samples are introduced by the plotting step. The scripts use package-relative paths and the same hash-verified scientific inputs.

Numerical figure captions specify the cohort, unit, comparator, and interval direction. Conceptual diagrams are labeled as diagrams of recorded implementation or assumptions. They do not represent an additional system experiment.

## Appendix G Evidence gaps and additional work

### G1 Statistical documentation

Some original Physical intervals lack a fully specified confidence level or resampling family in the checked passage. Their numeric endpoints are retained as reported, without assigning an unsupported 95% label. Some large Twin forecast summaries also require the exact comparator, sample count, split, and uncertainty before being used as prominent performance claims. These are source-confirmation tasks, not evidence of a newly failed model. [S-SUPPLEMENT]

### G2 Historical motion result and field data quality

The P77 motion-data result remains historical. Its source code, checkpoint, precise exposure history, and official evaluation need reconstruction before it can be called currently reproduced. The separately implemented foundation and pedestrian experiments do not fill that gap automatically. [S-PRE]

For original field data, a common audit should connect the actual eligible cohort to its variable definitions, missingness, duplicate handling, timestamps, labels, and exclusions. Current synthetic integrity checks cannot substitute for it. Original UCY data rights and some inherited derived-artifact distribution conditions remain incompletely resolved. [S-RELATED]

### G3 Case reconstruction and execution metadata

The saved planning case includes scores, decisions, and true action margins, but not the full observed trajectories or all 339 features. The saved information-policy case includes feature summaries, actions, purchases, and losses, but not the complete seven-day history or the regressor's predicted routing costs. Exact raw-input illustrations would require deterministic reconstruction from the verified generator and seed. Their absence is disclosed rather than filled with an invented scene. [S-CASES]

Some fitted subset sizes and hardware-resource records are incomplete. The common time and memory complexity table is not yet derived, and peak memory, throughput, and end-to-end cost have not been uniformly measured. The v0.10 segmentation timing and the other explicitly recorded measurements retain their narrower scopes.

### G4 Claims requiring additional records

An archival summary reports a plan-search improvement of 11.24%, but its original configuration and 512 paired records are unavailable. It is excluded from verified performance claims. Original headline values whose required source conditions are missing remain qualified in the claim index. [S-ORIGINAL-SYNTHESIS]

The archived materials and same-host restoration do not demonstrate a full run on a second physical computer. The recorded complete replay also does not establish independent scientific reproduction. Both can be tested, but each requires its own execution and a new receipt with the relevant identity and environment.

### G5 Prioritized work register

| Work class | Immediate purpose | Relevant report claims |
|---|---|---|
| Source recovery | Retrieve missing original methods, comparison records, and historical motion pipeline | Original performance and uncertainty statements |
| Existing-data analysis | Audit original cohorts, reconstruct raw cases, and complete available model/resource metadata | Data quality, eligibility, case explanations, and reproduction |
| New scientific experiment | Test revised planning, repair, guarding, correction, and information-value hypotheses on new confirmation data | Any stronger or broader performance claim |
| New systems measurement | Measure actual generation, fitting, prediction, acquisition, memory, and scale costs | Efficiency, scalability, and deployment capacity |
| New reproduction exercise | Regenerate on a second host and document differences | Cross-host repeatability |
| Operational implementation | Define and validate real input, time, fault, latency, and device interfaces | System integration and field readiness |

These activities form a proposed work sequence, not retrospectively registered experiments or achieved improvements.

## Appendix H Evidence traceability and stored cases

### H1 Claim to source chain

A performance statement is traced through its claim ID to an exact source artifact, population definition, aggregation rule, and comparison. The supporting ledgers retain JSON pointers or array locators where appropriate. Source hashes fix file identity; the frozen code explains the computation; the result and protocol determine the recorded inference and acceptance decision. A citation to a related paper explains a method or dataset but does not prove a project-specific performance number.

The latest-source review connected 79 files or archive members, nine original archives, 150 exact JSON pointers, 69 actual functions, 44 atomic acceptance conditions, and eight decision compositions. Its 282 checks covered static source, saved result, and case arithmetic. The original-report review checked four file identities and 208 numeric text anchors across the 42 supplemental records. These are verification item counts, not independent scientific samples. [S-CONTRACTS; S-SUPPLEMENT]

### H2 Planning failure case

The selected case is the sole newly unsafe learned-policy decision in confirmation replica 0. Its zero-based row is 553 and the source seed is 2070776179. The arrays are in study/results/preplan/confirmation_0.npz, with seed identity in manifest0.json. The original action is index 1 and the learned action is index 0. The full numeric sequence and cohort context are reported in Chapter 8. [S-CASES]

NPZ SHA-256: `ab8444860d197a07ea8b1805c532fcfbda2f61db169fddfac1cccbd741fe74c3`.

The relevant saved arrays are truth, adjacent, ordinary, boundary, full, simple, simple_score, learned, and learned_score. True margins are evaluation outputs, not execution features. No new model prediction or confidence interval was produced to select this explanation.

### H3 Information-policy conditional success case

The selected case is confirmation root 84, with seed entropy [202611291605, 3, 84] and checkpoints 17, 43, and 97. Among 27 roots with a negative checkpoint-mean primary-minus-on_cost difference, the records were sorted by that difference and index 13 was selected. This is a post hoc median beneficial case. The selection rule is disclosed so that it is not mistaken for a randomly sampled example or a confirmation of population benefit. [S-CASES]

The loss bank is study/results/twin/confirmation_bank.npz, SHA-256 `15072dc72549591f06f74be9eba532a72e7c8920ad25d62e727188b2f04b6dc4`. Decisions are in confirmation_decisions.npz, SHA-256 `88ac740f58423ca432e6edfe301d4935c5cce602838b1ac4ec9bb3a546fdbcf7`.

The primary model uses the first 20 pre-query features, although 36 columns are stored. The case's full saved feature vector, actions, views, purchase counts, checkpoint losses, and exact locators are retained in the case ledger. Chapter 9 places its improvement beside the whole-cohort cost increase. The two quantities describe different selections and do not conflict.

### H4 Evidence verification

Source verification connects the original and latest population definitions, metric directions, units, strong comparators, stage-specific rules, and uncertainty descriptions to the retained evidence. The claim ledgers record the corresponding source files, numerical values, and inference scopes.

Source hashes identify the retained artifacts, and the figures use recorded data with explicit source captions. Verification of these records does not establish independent scientific reproduction or resolve the scientific gaps in Appendix G.
