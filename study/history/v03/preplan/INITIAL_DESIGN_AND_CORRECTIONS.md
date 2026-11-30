# Initial design and substantive correction

The initial idea was to form lower action-margin bounds, estimate pairwise margins as differences of the same corrected node means, and propagate lower bounds through action-pair constraints. No pilot was run with this design.

A mathematical review found that this closure can be exactly redundant. If node centers are c_a, edge centers are c_b-c_a, and positive scales obey s_b <= s_a + s_ab for every edge, every path bound c_b-q(s_start+sum(edge scales)) is <= c_b-q s_b. The direct node bound is already the maximum. Residual standard deviations of coherent common errors satisfy the relevant triangle inequality by Minkowski. A new name would not turn this into a new algorithm.

The corrected candidate learns paired clearance-error contrasts directly from the relationship between the critical predicted collision witnesses. Node and pair learners are distinct functions, and their scales come from scene-level out-of-fold errors. The single joint calibration score includes all node errors and all absolute paired contrast errors. Finite simple-path closure then has a precise bound-preservation property. It is classic difference-constraint propagation applied to a new candidate error model, not a claim that graph closure itself is new.

The pilot includes absolute-only calibration, joint calibration without closure, closure using geometric-only differences, and no-witness contrast ablation. Multiplicity inflation may outweigh any benefit from the additional constraints. This is an explicit failure criterion.

No original v0.2 source, result, publication claim, metric, or dataset was edited.
