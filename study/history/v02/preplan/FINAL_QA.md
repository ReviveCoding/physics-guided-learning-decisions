# Independent audit status

| Item | Status | Evidence |
| --- | --- | --- |
| History-only prediction input | PASS | Observation contains only history and agent type; future mutation tests |
| Original source preserved | PASS | Four byte-identical copied modules and source manifest |
| Train/dev/calibration/test separation | PASS within this experiment | Separate generator seeds, prefixed root IDs, no exact cross-split history overlap |
| Global historical exposure audit | NOT VERIFIED | This increment does not scan every historical dataset |
| Development-only method selection | PASS | Alpha and strongest control selected before test generation |
| Test coefficients frozen | PASS | Saved model reconstructs test predictions within float32 storage tolerance |
| Model seeds treated as roots | PASS | Three fits averaged per scene; paired interval uses 256 scene values |
| Exact horizon and missingness | PASS | Available endpoint required; complete-scene rule for simultaneous coverage |
| Nominal empirical 90% scene coverage | FAIL for candidate | 85.87% constant and 87.30% adaptive at 8s, 210 complete scenes |
| Useful learned forecast gain | Exploratory support | 8s ADE 2.14159 to 2.06603 m against development-selected quadratic control |
| Improved toy decisions | NOT VERIFIED | Progress interval includes zero; no safety inference from zero observed events |
| Real data / P77 / Waymax reproduction | NOT VERIFIED | Only the recovered synthetic foundation was used |

Fifteen focused software tests passed. Saved results reconciled with 18,432 raw scene metric rows and 8,448 planning rows. These counts are repeated method/seed/horizon rows, not independent sample sizes. The independent held-out unit is one of 256 scenes.

No initial result was replaced after observing the held-out sample. The only post-run code change to the experiment was an optional default path for the bundled original-source copy, added for distribution. It changes no fitting, prediction, selection or metric calculation. The original output records are retained unchanged.
