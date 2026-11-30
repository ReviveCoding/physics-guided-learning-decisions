# MAPSCALE temporal method extension v0.2

## Outcome

Implemented and trained a failure-conditioned temporal residual gate, then compared it with raw observations, warped previous probabilities, simple temporal averaging, and a generic learned fusion model. The new gate is not recommended for adoption: its synthetic F1 improved over raw predictions but was worse than both the simple temporal and same-feature learned controls. Its false-negative rate also increased over raw predictions.

This is a new controlled synthetic development experiment. It is not a Waymo experiment, a reproduction of MAPSCALE's original image results, a trained video backbone, a foundation-model result, or evidence for object permanence. The original MAPSCALE source, metrics and artifacts remain unchanged.

## Generator correction and preserved initial answer

An independent code check found that a fully offscreen rectangle used a negative Python slice stop. At x = -20 or -19, the intended empty rectangle incorrectly occluded most of the frame. This affected 12 of 48 training roots, 5 of 16 selection roots and 12 of 48 test roots, one defective frame per affected root. The test defect marked 9,306 pixels as occluded. Because noise generation depends on occluded area, subsequent RNG draws and frames in affected roots also change after correction.

Both rectangle endpoints are now clamped to the image and an empty intersection produces no occlusion. Five exact boundary and generator-integration tests were added. The method, feature set, grids, root seeds, statistical unit and selection rules were unchanged. This is a bug-correction rerun on previously evaluated seeds, not a fresh confirmation or an isolated pixel-only ablation.

The complete original code, protocol, model coefficients, predictions, scores, audit and README remain in initial_buggy_run/. INITIAL_BUGGY_RUN_SNAPSHOT.json pins that snapshot. The initial report is invalid for the intended generator. BUG_CORRECTION_COMPARISON.json retains exact initial and corrected metrics plus the independent affected-root audit.

| Method | Initial F1 with generator bug | Corrected F1 |
|---|---:|---:|
| Raw simulated source | 0.401242 | 0.400354 |
| Warped previous source | 0.400450 | 0.399760 |
| EMA | 0.611289 | 0.610443 |
| Generic ridge fusion | 0.948943 | 0.951600 |
| Failure-conditioned gate | 0.564465 | 0.565601 |

The decision is unchanged: do not adopt the candidate on this evidence. The corrected results remain exploratory.

## Source continuity and availability

The recovered MAPSCALE source snapshot contained 1,010 files and the interim-report snapshot contained 787 files. Neither contained materialized .npy, .npz, .png, .jpg, .jpeg, .parquet or .tfrecord files. The source describes frozen source predictions and target joins, but those external assets were not available in these recovered trees. This is a scoped asset inspection, not a claim that no real data exist elsewhere. Exact checks are in SOURCE_CONTINUITY.json.

The v0.1 evaluator remains unchanged. Its valid-pixel TP/FP/FN/TN conventions, undefined F1 for no positive target, and separate recovered-FN/lost-TP accounting are retained. The new executable supplies training and predictions in addition to evaluation.

## Actual method

Let p be the current simulated source probability and w be the previous source probability warped using estimated camera translation. For a fixed alpha, a proposed correction is q = (1 - alpha)p + alpha w.

The gate learns the expected Brier-loss improvement, (p - y)^2 - (q - y)^2, from training labels. A ridge regressor predicts that improvement using 15 observed features. The correction is applied only when predicted gain exceeds a selection-set threshold and a source-derived photometric correspondence check passes. Otherwise the original current probability is retained.

The 15 features include current/previous probabilities, their differences and confidence, current/previous grayscale values, photometric change, local current means and simple products. Neither semantic labels, true simulator translation, occlusion annotations, reappearance masks nor future frames enter the predictor. The generic learned control uses exactly the same 15 features, training pixels, standardization and ridge penalty, but regresses the semantic target directly. It is a same-feature, same-linear-parameter comparison; it is not an equal-output-hypothesis-class comparison. The gate restricts outputs to raw or EMA probabilities, whereas generic fusion can produce any clipped probability.

Horizontal translation is estimated by robust residual search using only the previous and current grayscale images. The generator's true translation and occlusion masks are used solely for scoring correspondence and reappearance. This simple motion model does not implement dense optical flow.

## Frozen experiment

The protocol was hashed before the first run. Training uses 48 independent generated sequence roots, selection uses 16, and test uses 48. Each sequence has 12 frames at 48 by 72 pixels. The first frame initializes history, leaving 11 evaluated frame pairs per root. Training samples 1,200 eligible pixels per root, giving 57,600 training pixels for each of model seeds 17, 43 and 97. These model seeds change training-pixel sampling; they are not additional independent scene roots.

Synthetic inputs contain moving-camera observations of static painted lane patterns, texture, a moving opaque foreground, and structured simulated segmentation errors. Source probabilities are generated by a specified corruption process. They are not actual neural-network outputs. Half of the test roots use a prespecified appearance stress with changed contrast, observation noise and source errors. All roots have separate generation seeds and remain in one split.

Candidate alpha is selected from 0.25, 0.5 and 0.75. Gain threshold is selected from 0, 0.005 and 0.02. Candidate selection maximizes sequence-root macro F1 subject to FP rate no more than raw FP rate plus 0.002. EMA chooses its strongest selection-set F1 operating point without that candidate-specific guard. Generic fusion uses the fixed ridge penalty and has no selection hyperparameter. The classifier threshold is always 0.5. Candidate grids and all selection outcomes are retained in selected_models.json. No method, feature, model grid or selection criterion was changed after test scores were observed. A subsequently discovered generator-boundary bug was corrected, and the unchanged protocol was rerun on the same seeds. This rerun is not independent confirmation.

All selected model coefficients and test predictions were frozen and hashed before test annotation scoring. The separation is enforced by the prediction API and execution order within one process. This is not an externally blinded study.

## Corrected run results

These are equal-root macro means, then averaged over three training-sample seeds. F1 and rates are on a 0 to 1 scale.

| Method | F1 | IoU | FN rate | FP rate | Motion-aligned disagreement |
|---|---:|---:|---:|---:|---:|
| Raw simulated source | 0.400354 | 0.253948 | 0.374634 | 0.134021 | 0.248458 |
| Warped previous source | 0.399760 | 0.253526 | 0.377381 | 0.133388 | 0.218840 |
| Selection-chosen EMA | 0.610443 | 0.446610 | 0.315744 | 0.047616 | 0.088884 |
| Same-feature generic ridge fusion | 0.951600 | 0.908544 | 0.040624 | 0.004510 | 0.021282 |
| Failure-conditioned residual gate | 0.565601 | 0.399023 | 0.441160 | 0.035084 | 0.089840 |

Candidate minus raw F1 is +0.165247, with a descriptive paired root-bootstrap interval [0.152601, 0.179755]. Candidate minus EMA is -0.044842, interval [-0.050293, -0.039031]. Candidate minus generic fusion is -0.385999, interval [-0.404229, -0.367298]. The bootstrap first averages training seeds within each root, then resamples 48 roots. Pixels, frame pairs and model seeds are not counted as independent experimental units. The intervals are descriptive and do not establish real-data confirmation or multiplicity-adjusted selection superiority.

The gate's higher F1 than raw is driven by reduced false positives while its FN rate worsens from 0.374634 to 0.441160. It therefore fails the desired lane-recovery objective despite improved aggregate F1. The gate also loses to the simple EMA that lowers both FN and FP. A squared-loss gain objective can select corrections differently from the frozen mask-F1 objective. This is a plausible explanation to test, not a verified causal attribution.

Generic fusion's strong result is conditional on this easy synthetic appearance model. It receives grayscale features correlated with the lane labels, so its result does not isolate the benefit of temporal information. A current-frame-only learned control was not in this first frozen protocol and must be added before any temporal-value claim. No such claim is made here.

Observed shift estimation matched simulator translation on all 528 test frame pairs. This shows the small synthetic camera-motion task is easy; it does not validate real optical flow or robustness to complex motion.

## Verification and retained evidence

There are 20 tests covering annotation-key rejection, future timestamps, nonfinite input rejection, observed-only feature construction, invalid-correspondence fallback, the selective correction decision, split identities, nonwrapping alignment, separate TP-identity accounting frozen-run overwrite rejection, and exact occluder-boundary/integration regression checks. verify_results.py independently reconstructs 720 archived root/method/seed confusion tables from compressed prediction masks and regenerated labels. It checks model/protocol hashes, headline macro arithmetic, and the v0.1 file manifest.

results/root_metrics.json retains counts and metrics for every root and model seed, including reappearance-region counts and recovered/lost TP and added/removed FP. results/test_prediction_masks.npz contains all binary test predictions. results/selected_models.json contains fitted coefficients and every selection-grid result. results/prediction_freeze.json pins the coefficient file, protocol and full-probability prediction digests. Test probabilities are reproducible from saved models and the generator; full probability arrays are not duplicated in the artifact.

## Run

Dependencies used: Python 3.12, NumPy 2.3.5, SciPy 1.17.0, scikit-learn 1.8.0 and threadpoolctl. Training and inference run on CPU. No dataset, model-weight or network download is needed.

```bash
cd mapscale
python -B -m unittest -v test_temporal_method
python -B temporal_method.py --output results_reproduced
python -B verify_results.py
```

The existing results directory is the corrected same-seed bug-fix run. The complete initial defective run is retained under initial_buggy_run/. Use a distinct output directory when reproducing it. verify_results.py checks the original archived result. Successful rerunning is numerical reproduction on the same generated roots, not fresh independent evidence.

## Next frozen study

Retain the original MAPSCALE baseline. Add a current-frame-only learned comparator, a temporal-feature ablation and an observation-matched simple fusion baseline before a new study. Decide the objective and FN/FP/TP-identity acceptance limits on training/selection material. Use untouched sequence roots, and verify actual temporal inputs and annotation scope before transferring to real video. If a revised candidate cannot beat strong simple controls without increasing important errors, keep the baseline and retain the negative result.

## Primary references and limits of reuse

Deep Feature Flow for Video Recognition describes flow-based propagation of deep features in video: https://arxiv.org/abs/1611.07715 . It motivates using registered temporal inputs, but this package does not implement its network or reproduce its experiments.

The Waymo 2023 video panoptic segmentation page describes sequences, tracked instance labels and explicit annotated frame lists: https://waymo.com/open/challenges/2023/2d-video-panoptic-segmentation/ . The present binary synthetic lane task does not implement Waymo panoptic instance tracking, weighted STQ or object permanence.
