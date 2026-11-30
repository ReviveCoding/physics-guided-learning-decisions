# Sources and novelty-review scope

Access date: 2026-11-23. Technical claims use primary papers, official proceedings, or author repositories. The search identifies relevant prior work; it does not certify exhaustive novelty, patentability, or publication readiness. Most comparisons use verified abstracts and metadata, plus official project descriptions where stated. Mathematical identities in the project reports are derived for this prototype and are not presented as new general theorems.

## Physical-Causal

- Yoo and Kweon. Learning Loss for Active Learning, CVPR 2019. Learned acquisition-loss predictions are established prior work. https://openaccess.thecvf.com/content_CVPR_2019/html/Yoo_Learning_Loss_for_Active_Learning_CVPR_2019_paper.html . Primary search metadata was available; root direct open returned403.
- Ash et al. Deep Batch Active Learning by Diverse, Uncertain Gradient Lower Bounds, ICLR2020. Diversity with uncertainty is established. https://arxiv.org/abs/1906.03671
- Geiger et al. Inducing Causal Structure for Interpretable Neural Networks, ICML2022. Interchange-intervention training differs from this fixed-native residual prototype. https://proceedings.mlr.press/v162/geiger22a.html
- Tang, Sloman, Kaski. Representative, Informative, and De-Amplifying: Requirements for Robust Bayesian Active Learning under Model Misspecification, AISTATS2026. Relevant to selection-induced shift and representativeness. Primary proceedings abstract verified. https://proceedings.mlr.press/v300/tang26d.html

## TwinResolve

- Elmachtoub and Grigas. Smart Predict, then Optimize. Downstream decision loss motivates the comparison; this code does not implement SPO+. https://arxiv.org/abs/1710.08005
- Li and Oliva. Active Feature Acquisition with Generative Surrogate Models, ICML2021. https://proceedings.mlr.press/v139/li21p.html
- Valancius, Lennon, Oliva. Acquisition Conditioned Oracle for Nongreedy Active Feature Acquisition, ICML2024. General acquisition and nongreedy behavior are already studied. https://proceedings.mlr.press/v235/valancius24a.html
- Liu et al. Active Learning for Contextual Linear Optimization: A Margin-Based Approach. Version3 dated2026-11-18; training-label acquisition differs from test-time observation acquisition. https://arxiv.org/abs/2305.06584
- Wan et al. Decision-Focused Sequential Experimental Design: A Directional Uncertainty-Guided Approach, 2026 preprint. https://arxiv.org/abs/2602.05340
- Piskorz et al. Active Feature Acquisition for Personalised Treatment Assignment, AISTATS2025. A related action-effect acquisition setting; no medical or observational-causal guarantee is transferred here. https://proceedings.mlr.press/v258/piskorz25a.html

## MAPSCALE

- Maag et al. Improving Video Instance Segmentation by Light-weight Temporal Uncertainty Estimates. Primary abstract verified. https://arxiv.org/abs/2012.07504
- Zhuang et al. Video Semantic Segmentation with Distortion-Aware Feature Correction. Official project and code. https://jfzhuang.github.io/DAVSS.github.io/ ; https://github.com/jfzhuang/DAVSS
- Xu et al. Reliable Propagation-Correction Modulation for Video Object Segmentation. Official research page. https://www.microsoft.com/en-us/research/publication/reliable-propagation-correction-modulation-for-video-object-segmentation/
- Dembczynski et al. Optimizing the F-Measure in Multi-Label Classification: Plug-in Rule Approach versus Structured Loss Minimization, ICML2013. https://proceedings.mlr.press/v28/dembczynski13.html
- Angelopoulos et al. Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control. Primary abstract verified. https://arxiv.org/abs/2110.01052
- Angelopoulos et al. Conformal Risk Control. This pilot does not inherit a CRC guarantee for a nonmonotone correction family. https://arxiv.org/abs/2208.02814
- CARTN is recorded only as an additionally identified close lead. The publisher direct page returned403; issue metadata says March2027 and an author page says accepted September2026. Online-first date is NOT VERIFIED. It is not used as the sole source for a technical conclusion. Details in `mapscale/METHOD_KO.md`.

## PrePlan

- Xu, Jiang, Xie. Conformal prediction for multi-dimensional time series by ellipsoidal sets, ICML2024. Primary abstract verified. https://proceedings.mlr.press/v235/xu24m.html
- Zhou, Lindemann, Sesia. Conformalized Adaptive Forecasting of Heterogeneous Trajectories, ICML2024. Primary abstract verified. https://proceedings.mlr.press/v235/zhou24l.html
- Shin, Ra, Yang. From Prediction Uncertainty to Conformalized Distance Fields for Safe Motion Planning. Official repository README verified; it is closer prior work than generic circular conformal bands. https://github.com/CORE-SNU/FCP-MPC
- Zhu et al. Conformal Risk-Averse Decision Making with Action Conditional Guarantee, ICML2026. Primary proceedings metadata. Our scene-level joint event is not an action-conditional guarantee. https://proceedings.mlr.press/v306/zhu26z.html
- Angelopoulos and Bates. A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification. General split-conformal assumptions and interpretation. https://arxiv.org/abs/2107.07511

## Candidate evidence and role context

The seven original supplied archives and their byte hashes are recorded in `SOURCE_ARCHIVES.json`. The executed v0.2 baseline was read from the preserved local package; its171 non-cache files were checked unchanged at completion. New experiment claims are sourced to each project's saved predictions, results, protocol and model replays, not to the literature.

The World Mechanics Research Scientist (Physical AI/Interpretability) job description provided historical context for the technical responsibilities discussed here. https://jobs.ashbyhq.com/worldmechanics/33eb0e22-7d9d-43fe-8900-bdb8f5952aa6 . This context does not establish the current hiring status.
