# Sources and evidence scope

Accessed on 2026-11-23. Candidate reports are treated as the project's established evidence record. Reading a report does not independently reproduce every underlying experiment. Source archives were inspected selectively for the interfaces used here, not fully audited line by line.

## Candidate sources

1. Physical-Causal Interpretability audited report, pp. 12-16. Round 5 compares learned shared state with matched physics; Round 6 distinguishes probe readout, causal intervention tests and generic repair. The original matched-control limitations remain binding.
2. TwinResolve final report, pp. 1-3 and source archive protocol. Field forecasting and simulated charging-control outcomes are separate.
3. MAPSCALE interim report, pp. 1-4. Headline results are model-specific maxima on 16 development images. The report explicitly records no independent confirmation in that snapshot.
4. PrePlan interim report. Independent v0.3 foundation and original P77 evidence are separate lineages.

The exact recovered archive versions and hashes were recorded in the original SOURCE_MANIFEST.json and each project's source audit.

## External primary sources

1. [World Mechanics Research Scientist JD](https://jobs.ashbyhq.com/worldmechanics/33eb0e22-7d9d-43fe-8900-bdb8f5952aa6). This historical role description informed the focus on internal physical representations, white-box evaluation and interpretability-informed training. Physical time-series is relevant; video is not the only route.
2. [Inducing Causal Structure for Interpretable Neural Networks](https://arxiv.org/abs/2112.00826). Interchange Intervention Training is prior work, not a new method invented by this development package.
3. [Finding Alignments Between Interpretable Causal Variables and Distributed Neural Representations](https://arxiv.org/abs/2303.02536). Distributed Alignment Search is prior work. Its use does not eliminate the need for null, specificity, intervention-support and independent-rescue checks.
4. [pyvene official repository](https://github.com/stanfordnlp/pyvene). Potential future PyTorch intervention integration. It was not installed or executed here.
5. [Waymo 2D Video Panoptic Segmentation](https://waymo.com/open/challenges/2023/2d-video-panoptic-segmentation/). Official temporal annotation lists and tracked-instance context can inform a future temporal dataset; current MAPSCALE labels do not automatically become tracked-object evidence.
6. [Kubric MOVi official dataset documentation](https://github.com/google-research/kubric/blob/main/challenges/movi/README.md). Provides synthetic-video annotations including positions, velocities, masks and camera metadata. A metadata label alone does not establish identifiability from an allowed RGB history.
7. [Torchvision S3D official documentation](https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.video.s3d.html). An optional pretrained video comparison. The documented checkpoint is action-recognition pretrained; a short frozen-feature pilot is not reproduction of its reported full evaluation recipe.
8. [Waymax official repository](https://github.com/waymo-research/waymax) and [bicycle-model API](https://waymo-research.github.io/waymax/docs/autoapi/waymax/dynamics/bicycle_model/index.html). A future state-based simulation integration route. The present NumPy bicycle uses its own explicit steering-angle convention and is not an API-equivalent Waymax implementation.
