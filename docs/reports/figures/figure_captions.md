# Figure captions and assembly instructions

All figures use the frozen evidence commit f0eaa04089cb1f30ee281dfe84165861cd914af7. PNGs are 300 dpi; PDFs are vector exports. No figure preview was opened.

## F04. Native intervention effects and null protection

Native confirmation on 512 synthetic roots. Left: effect-MAE differences relative to the inherited output router. Right: maximum null-cell by command mean distortion. Circles are point estimates; lines terminate only at the saved one-sided 99% upper endpoint. The effect gate requires upper < -0.02 A, and the null gate requires upper <= 0.10 A. The null endpoint concerns the maximum of 16 cell-command means, not every individual root. No plotted policy passes both confirmation requirements.

Assembly instruction: Keep the two gate definitions and the maximum-of-cell-means interpretation. Do not label the whiskers two-sided confidence intervals or per-root safety guarantees.

Sources: [S-NATIVE-RESULT].

## F05. Output correction: response and tail transitions

The selected natural-transition output policy improves confirmation response MAE relative to raw output but is worse than frozen v0.12. Left: primary-minus-comparator response differences with the saved two-sided 95% intervals, based on separate A/B resampling over 3,200 response roots. The source metadata n_roots=8,000 denotes the whole input array, not the response subset. Right: paired counts of newly created and avoided events whose scenario maximum absolute error exceeds 7 A, on all 800/2,000/8,000 stage roots. Counts are not rates. Calibration has two new events and one avoidance; confirmation has one new event and four avoidances. The confirmation raw-relative pass does not resolve the earlier calibration or strong-comparator failures.

Assembly instruction: Retain different response and tail denominators. Call the response whiskers two-sided 95% intervals; the stored one_sided_upper is their 97.5th-percentile endpoint. Do not infer a zero-risk policy from the small event counts.

Sources: [S-OUTPUT-RESULT].

## F06. MAPSCALE: separate confirmation cohorts

Main sparse selection and the later raw-fallback follow-up are evaluated on different confirmation cohorts of 80 roots each. Every contrast uses its own cohort's comparator. Left: mean ID8 F1 differences from the frozen 19-feature selector, in percentage points; whiskers extend only to the saved one-sided 99% lower endpoint. Right: point differences for legacy conditions versus repair and clean OOD conditions versus raw. The protection threshold is -0.1 percentage point. Main selection passes legacy protection but loses 24.666/30.692 points on the two clean OOD conditions. The follow-up restores raw OOD behavior but loses legacy performance and its ID8 lower bound against the 19-feature selector is negative. No absolute means are subtracted across cohorts.

Assembly instruction: Keep main and follow-up explicitly separated. The right panel has point changes only, not confidence intervals. Preserve the condition-specific comparator labels and percentage-point units.

Sources: [S-GUARD-RESULT]; [S-MAP-RESULT].

## F07. PrePlan confirmation by replica

Each replica has 1,536 independent synthetic confirmation roots and is reported separately. Left: roots with any safely faster action, roots whose adjacent faster action is safe, and safe opportunities captured by the learned one-step policy, all relative to the ordinary policy. The learned policy creates 1/0/1 new unsafe actions in replicas 0/1/2. Right: mean progress differences from ordinary for learned and matched simple-score policies, with saved two-sided 95% intervals. Progress includes distance gained by unsafe changes. Thus positive progress alone is not a safe-capture result. Replicas are not pooled into a single inferential sample.

Assembly instruction: Keep new-unsafe counts visible and retain the simple-score comparison. Do not treat all available faster actions as reachable by the one-step architecture or add the three replica counts as one confidence sample.

Sources: [S-CLAIMS]; [S-DIAGNOSTICS].

## F08. TwinResolve: six confirmation routers

Confirmation objective differences from the fit-selected on_cost constant for all six routers, on 96 synthetic roots after averaging 32 common futures and three fixed checkpoints within root. Circles show candidate-minus-on_cost means; right caps show the saved adjusted one-sided upper endpoints at quantile 1-0.05/6. Adaptive20 is the development-selected primary. All point differences are unfavorable. The practical confirmation requirement is a primary mean below -0.001, together with the specified upper-bound and checkpoint-direction requirements against all constants and stages. Positive upper endpoints indicate failure to establish required superiority; they do not by themselves prove significant inferiority. The local adjustment does not establish a global simultaneous guarantee over the complete research history.

Assembly instruction: Do not draw a left confidence endpoint or call the line a two-sided interval. Retain objective units, the primary identity and the three-checkpoint dependence; no dollar-saving claim is supported.

Sources: [S-TWIN-CONF].

## F12. Two stored decisions with different outcomes

Left: PrePlan replica-0 root 553 (source seed 2070776179), the sole newly unsafe learned-policy case in that replica. The ordinary action has true margin +3.2221 m and 12 m progress; the selected faster action has margin -0.3567 m and 24 m progress. The learned score -0.4344 exceeds the frozen cut -0.4773 despite both being negative. Right: Twin confirmation root 84, seed tuple [202611291605,3,84]. The primary selects no-query at every checkpoint, with cost differences +0.003795,-0.005988,-0.010483 versus on_cost and mean -0.004225. Twin root 84 was selected after outcomes as the median of 27 beneficial roots; it does not overturn aggregate no-adoption. These are individual saved cases with no inferential intervals. No raw trajectory or seven-day history reconstruction is implied.

Assembly instruction: Keep independent panel units and case-selection rules. Do not render synthetic trajectories or invent scene details absent from the retained arrays. The Twin checkpoints are dependent versions of one root, not three independent successes.

Sources: [S-CASES].

## F13. Execution measurements with separate scopes

Left: MAPSCALE v0.10 medians across the saved 120 timing cases per implementation, using 10 test roots, four conditions, and three rotated-order repeats. These are case medians, not medians after averaging within root. Observed feature preparation, matching, required model execution and selection are included; data generation, file I/O and external reference acquisition are excluded. Original lazy is faster than repair lazy, so comparison with original eager alone would overstate the repair's efficiency. Right: a separate Twin v0.13 reachable-leaf-bound audit, with 144 comparisons on four roots. Median runtime rises from 18.158 to 55.946 ms with zero early stops that save tree evaluation and zero mean saved tree rows. Fourteen certified stop outcomes do not mean fourteen early computational exits. Both panels are descriptive shared-host CPU measurements, with different workloads and no plotted uncertainty interval or cross-project speedup.

Assembly instruction: Never combine these panels into a pooled speedup. Keep case-median wording for MAP and zero tree-saving exits for Twin. Do not substitute the different median-of-root-means summary or the original microsecond controller-kernel timing.

Sources: [S-V10-MAP]; [S-V13-TWIN].
