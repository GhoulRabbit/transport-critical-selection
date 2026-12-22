# Computing optimal transport at the critical dimension

Zirun Nie · Qiuzhen College, Tsinghua University · 10 December 2026 · Version 1.0

[Read the paper (PDF)](paper.pdf) · [Paper page](https://ghoulrabbit.github.io/transport-critical-selection/) · [TeX source](paper.tex)

## Computability of exact quadratic transport plans

Can an exact quadratic optimal transport plan be computed from its marginal measures?

On the interval the unique quadratic optimal coupling is a computable isometry of pairs of marginals. In every dimension d ≥ 2, selecting an optimal plan from names of the marginals has the exact strong Weihrauch degree of weak König's lemma (WKL).

The full lower bound already holds for a single flat uniform source and atomless targets with fixed two-sided Ahlfors bounds of dimension d−1. On an explicit family, selecting an optimal Monge map in L² has the same degree. The hard inputs may all be dominated by one computable atomless reference probability.

For one computable pair, an oracle computes some optimal plan exactly when its degree is PA, equivalently when it computes a binary diagonally noncomputable function. The same equivalence holds for optimal deterministic maps.

Under perturbation of the target alone, the cluster set of every selector at each pair is the entire optimal fiber, even through smooth strictly positive targets with unique optimizers. A quadratic cost-gap estimate gives a bound for approximating any prescribed optimizer.

## 二次代价最优输运方案的可计算性

能从两个可计算的边缘分布算出一个精确最优运输方案吗？

在直线上，把两边的质量按顺序配对就能算出精确最优方案。到了平面，可以把一串独立的二选一藏进同一对分布：每一小段究竟把左半边送到上面还是下面，取决于两个几乎重叠的投影谁在左边。我们把这个障碍精确分类，还给出一对数据本身可计算、最优成本也可计算、每一个最优方案却都不可计算的分布。源始终是同一条均匀线段，目标无原子，并满足统一的局部质量上下界。

## Earlier results and problem sources

Bogachev and Popova raised the fixed-source continuity question for Monge selections in their work on parameterized transport. Galicki proved an effective Brenier theorem in an absolutely continuous setting. Ford proved quantitative stability strictly above Ahlfors dimension d−1 and supplied sharp examples. This paper gives an exact computational classification at the endpoint and a single computable pair with PA oracle spectrum. Uniqueness on interior displacement-geodesic segments is classical. [Bogachev and Popova, parameter-dependent transport, Section 5](https://arxiv.org/abs/2111.13014) · [Popova, continuous approximate Monge selections](https://arxiv.org/abs/2302.12754) · [Galicki, effective Brenier theorem](https://doi.org/10.1145/2933575.2933596) · [Ford, quantitative stability above the critical exponent](https://arxiv.org/abs/2609.35574) · [Brattka and Gherardi, parallel LLPO and WKL](https://arxiv.org/abs/0905.4679).

## Verification

The standard-library program exhausts 18,000 finite assignments, including all 168 minimizing routings, and tests a sign parameter of size 2^−120. It verifies the displacement inequality for 360 competitors with exact plan distances, and the interval isometry for 256 quadruples of marginals. The infinite constructions and computability statements are proved in the paper. Independent peer review and Lean formalization are pending. [Verification code](verify.py) · [Recorded output](verification.txt).

PDF SHA-256 `dc12377517a0a7e7fc8203dcd701caf130399c61be5db31de08876cd0994c60a`.

## Acknowledgment

I encouraged a research problem in mathematical logic with an independent mathematical application. Astra, an AI assistant from OpenAI, selected the transport question, developed the regular segment construction, proved the degree and perturbation results, checked the relevant literature, wrote the manuscript and implemented the exact finite checks. The model belonged to the GPT-6 family.

## Citation

Zirun Nie. Computing optimal transport at the critical dimension. Preprint, version 1.0, 10 December 2026. https://ghoulrabbit.github.io/transport-critical-selection/
