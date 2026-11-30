# MAPSCALE directional correction v0.3

Method, equations, literature comparison, executed results, limitations, and next untested utility-contrast design: `METHOD_KO.md`.

Executed pilot: 48 training, 24 development, 24 guard, and 64 test synthetic sequence roots. Three model seeds. No real video or original MAPSCALE model execution.

Status: temporal information has a small observed gain over the current-only baseline. The proposed correspondence-margin component did not improve over the simpler no-margin ablation and is not adopted. Nontrivial risk certification was not established. Existing source code remains unchanged.

Run tests:

```bash
python3 -m unittest -v test_directional_method.py test_utility_contrast_component.py
```

Replay frozen mask predictions and rebuild metrics:

```bash
python3 verify_results.py
```

Reproduce in a separate directory:

```bash
python3 directional_method.py --output reproduction
```

The same-seed reproduction is not new independent confirmation. Do not overwrite `results/` or retune from its test outcomes.

`utility_contrast_component.py` is a subsequent training-target component, not the fitted method used in `results/`. Its target identities are tested; prediction quality is NOT VERIFIED.
