# MAPSCALE temporal evaluation extension

## Delivered and verified

This is an additive NumPy evaluation module for externally produced current and motion-aligned previous masks or probabilities. It includes temporal provenance checks, shared correspondence support, false-negative recovery and false-positive accounting, lineage-root aggregation, source metric parity verification, and a software integration fixture.

No video model has been trained, no optical flow has been estimated, and no new Waymo video result is established by this package. The software fixture is hand-constructed array data. Its numerical output must not be used as a demonstrated research result.

## Original contracts preserved

The reviewed source is the recovered MAPSCALE_Current_Results snapshot. Exact content hashes and read scope are in source_audit.json.

- data.py keeps source access separate from target joins and pins approved source hashes. Its existing FIT_RESIDUAL and DEV_BASE roles each contain 16 upstream FIT frames. This extension does not reassign those frames or call them held-out video test data.
- adapters.py maps Waymo camera semantic label 21 to lane marker and label 0 to unknown. Unknown labels must remain invalid, not background.
- metrics.py reports valid-pixel TP, FP, FN, TN and tracks lost true-positive identity separately from recovered true positives. New recovery cannot cancel identity loss.
- evaluate_development.py freezes requested source predictions before target joins. This extension verifies every pinned prediction file before loading annotation files.
- Existing regional coverage, source-component definitions, boundary metrics, frozen thresholds, and STRICT_R2/RECOVERY_A0 selection profiles remain in the original evaluator. This module does not replace them or claim equivalent region-level evaluation.

The extension's pixel and TP-identity accounting was checked against the actual reviewed metrics.py on 32 artificial array cases. See source_contract_check.json. This checks interface compatibility, not original experimental results.

## Run

Dependencies: Python 3.10 or later and NumPy. No Torch, GPU, model downloads, network connection, or dataset download is required for the software checks.

```bash
cd mapscale
python -B -m unittest -v test_temporal_eval
python -B make_software_fixture.py software_fixture
python -B temporal_eval.py software_fixture/manifest.json --output software_fixture/evaluation.json --bootstrap-draws 0
```

To recheck source compatibility against the same recovered source:

```bash
python -B verify_source_contract.py /absolute/path/to/MAPSCALE_Current_Results --output source_contract_check.json
```

For actual new predictions, create a separate directory and manifest using the documented schema, then run temporal_eval.py on that manifest. Do not overwrite the artificial fixture with real results or relabel its source_type.

## Required inputs

Each frame pair uses a prediction NPZ and optional separate annotation NPZ. File pins contain a relative path and lowercase SHA-256. The paths must remain within the manifest directory.

| Prediction key | Meaning |
|---|---|
| original | Binary frozen backbone/source mask in current-frame coordinates |
| baseline | Frozen existing MAPSCALE correction output, mask or probability |
| candidate | New temporal candidate output, mask or probability |
| warped_previous_baseline | Previous baseline output already registered into current coordinates |
| warped_previous_candidate | Previous candidate output registered by the same alignment method |
| correspondence_valid | Shared support where the same visible surface is registered and the warp is in bounds |

All arrays share a nonempty two-dimensional shape. Current predictions must be finite probabilities in [0,1]. Warped probabilities need to be finite only on correspondence_valid pixels. Unknown warped values can be NaN outside support. They are never imputed as zero for evaluation.

Occluded, disoccluded, out-of-bounds, unmatched, and untrustworthy correspondence pixels must be false in correspondence_valid. This requirement is an input contract; the evaluator cannot certify flow correctness.

The annotation file contains target and valid. target must be binary only where valid is true. It may contain an unknown sentinel elsewhere. An optional reappearance_region defines a predeclared evaluation stratum; it is intersected with annotation-valid pixels. It must never be used as a prediction input when derived from ground truth.

Use the already frozen baseline operating point. Set candidate threshold using selection/calibration data before final evaluation. The 0.5 thresholds in software_fixture are artificial, not replacements for MAPSCALE's original model-specific thresholds.

warp_interpolation records either bilinear_probability or nearest_mask. Apply the same declared alignment method and interpolation to baseline and candidate. Do not silently compare nearest-neighbor masks with differently interpolated probability maps.

## Manifest and temporal contract

software_fixture/manifest.json is a complete executable example. Required top-level fields identify the experiment, dataset/version, source type, model seed, baseline/candidate, alignment method, interpolation, frozen thresholds, and prediction-freeze declaration.

Every pair identifies root, lineage root, scene, camera, current/previous frame, split, and integer timestamps. root_id identifies a world or recording; lineage_root_id identifies the independent physical scene from which counterfactual or appearance variants derive. All variants remain in one split and one statistical cluster. scene_id must identify the actual scene uniquely, including a variant suffix when a new rendering is generated.

Current input and alignment cutoffs cannot exceed the current timestamp. Previous-prediction input cannot exceed the previous timestamp. The previous timestamp must be strictly earlier. Duplicate current frames, contradictory frame timestamps, changing root identities, and root/lineage split overlap are rejected.

Correspondence provenance is source_only_estimate, simulator_oracle_evaluation_only, or fixture_known_alignment. Oracle correspondence may evaluate a synthetic system but cannot be declared a predictor input. Fixture alignment is permitted only for software_test_fixture. Real-log data cannot be labelled as having simulator oracle correspondence.

The declared prediction barrier is checked structurally and all prediction files are hash-verified before annotation loading. This does not prove that an upstream model was trained without labels or that a user-supplied manifest is truthful. The output explicitly keeps upstream process leakage proof as NOT_VERIFIED.

## Metric interpretation

Temporal disagreement compares the current prediction with the warped previous prediction on shared valid correspondence. It does not compare arbitrary same-position pixels in moving frames. Reports include numerator, denominator, coverage, thresholded disagreement and probability absolute change.

Pixel accuracy reports original, frozen baseline and candidate on exactly the same valid labels. Transition accounting separately reports recovered FN, lost baseline TP, added FP and removed baseline FP. Undefined denominators produce JSON null, not a perfect score.

Reappearance results use only labelled pixels within the registered stratum. They measure observed-mask quality after reappearance. They do not measure hidden-state tracking or prove object permanence.

Within each lineage root, frame counts are pooled for pixel ratios. Overall differences give equal weight to independent lineage roots. Counterfactual worlds, cameras and adjacent frames do not become new independent samples. A descriptive paired root bootstrap is available separately for each split, with no interval for fewer than two defined roots. One model seed is allowed per manifest. Cross-seed generalization and acceptance criteria are not established by this single-seed aggregation.

The evaluator always records performance_claim as NOT_VERIFIED. It does not automatically promote a candidate based on a positive point estimate. Use the original feasibility profiles plus a preregistered temporal protocol and independent test evidence.

## Next real experiment

Preserve the existing frame-correction baseline. Export predictions for a new, registered video subset with actual scene IDs, timestamps and available annotations. Compare baseline, simple temporal fusion, a capacity-matched generic temporal adapter and the proposed failure-conditioned adapter. Use the same temporal information, data and compute budgets for matched arms.

Only after valid temporal data and model interfaces exist should internal-state intervention or an optional pretrained video encoder be added. Lane-mask recovery by itself is insufficient evidence for object permanence or native causal representation discovery.

## Primary external references

- Waymo video label scope and tracked identities: https://waymo.com/open/about/
- Annotation frame lists and official video panoptic evaluation: https://waymo.com/open/challenges/2023/2d-video-panoptic-segmentation/
- Optional controlled visual diagnostics with Kubric MOVi: https://github.com/google-research/kubric/blob/main/challenges/movi/README.md
- Optional small video baseline, torchvision S3D: https://docs.pytorch.org/vision/main/models/generated/torchvision.models.video.s3d.html

MOVi provides state/visibility metadata, but paired counterfactual worlds still require registered re-simulation. A frozen S3D feature baseline can be an optional comparison; using an action-recognition pretrained encoder does not establish physical foundation-model training.
