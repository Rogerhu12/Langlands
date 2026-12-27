# Hasse–Weil L-functions of abelian varieties

[Repository home](../) · [Reduction XII](HW-Reduction.pdf) · [Real multiplication](RM-Probes.pdf) · [Order bound (M)](supplements/HW-Order-Bound.pdf)

These research drafts examine analytic continuation and the location of zeros for the L-functions of abelian varieties over number fields, including twists by finite-image representations.

**Start with [XII](HW-Reduction.pdf).** Section 1 states the proposed reduction and assumptions (I)–(IV). The inequality (M) concerns the order of vanishing of a twofold tensor for each real embedding separately. Its [companion draft](supplements/HW-Order-Bound.pdf) develops a proposed proof using arithmetic comparison results. The reduction and these inputs still need independent review. The identification of the standard conductor and the expected root number is a separate question.

## Main series

| Draft | Topic | PDF | Source |
| --- | --- | ---: | --- |
| I | Prime criteria, cycle intersections and analytic continuation | [13 pp.](HW-Cycles.pdf) | [TeX](HW-Cycles.tex) |
| II | Local spectral density and large gaps | [6 pp.](HW-Gaps.pdf) | [TeX](HW-Gaps.tex) |
| III | The critical line, joint positive measures and finite twists | [32 pp.](HW-Frontier.pdf) | [TeX](HW-Frontier.tex) |
| IV | Differences in zero multiplicities and recovery on short intervals | [8 pp.](HW-Signs.pdf) | [TeX](HW-Signs.tex) |
| V | Continuation across $\Re s=1/2$ | [41 pp.](HW-Beyond.pdf) | [TeX](HW-Beyond.tex) |
| VI | Wild inertia and highly ramified twists | [13 pp.](HW-Wild.pdf) | [TeX](HW-Wild.tex) |
| VII | Local factors and reflection for mixed tensors | [11 pp.](HW-Tensors.pdf) | [TeX](HW-Tensors.tex) |
| VIII | Mixed tensors in higher dimensions and Hecke twists | [22 pp.](HW-Extensions.pdf) | [TeX](HW-Extensions.tex) |
| IX | Functional equations over extensions and descent | [10 pp.](HW-Descent.pdf) | [TeX](HW-Descent.tex) |
| X | A finite boundary criterion for low-degree products | [14 pp.](HW-Boundary.pdf) | [TeX](HW-Boundary.tex) |
| XI | Ramified embeddings and potential good reduction | [13 pp.](HW-Potential.pdf) | [TeX](HW-Potential.tex) |
| XII | From vanishing orders of twofold tensors to Hasse–Weil continuation | [10 pp.](HW-Reduction.pdf) | [TeX](HW-Reduction.tex) |

## Related manuscripts

| Draft | Topic | PDF | Source |
| --- | --- | ---: | --- |
| RM | Real multiplication and inverse images of Frobenius data | [8 pp.](RM-Probes.pdf) | [TeX](RM-Probes.tex) |
| QM | Potential automorphy of quaternionic abelian fourfolds | [22 pp.](QM-Fourfolds.pdf) | [TeX](QM-Fourfolds.tex) |
| CM | Which powers admit CM lifts over a fixed local field? (English) | [12 pp.](CM-Powers.pdf) | [TeX](CM-Powers.tex) |

## Working supplements

The first supplement addresses the inequality used in XII. The other texts collect related arguments. Some sections also appear in the main series. The labels in this table are for navigation.

| Draft | Topic | PDF | Source |
| --- | --- | ---: | --- |
| (M) | A proposed bound for each real embedding in XII | [30 pp.](supplements/HW-Order-Bound.pdf) | [TeX](supplements/HW-Order-Bound.tex) |
| Local | Archimedean and local comparisons, CM models and divisors | [50 pp.](supplements/Local-CM.pdf) | [TeX](supplements/Local-CM.tex) |
| Tensors | Further comparisons for mixed tensors, overlapping VII and VIII | [79 pp.](supplements/Tensor-Comparisons.pdf) | [TeX](supplements/Tensor-Comparisons.tex) |
| Cubic | Triple tensor products of abelian surfaces and symmetric cubes | [35 pp.](supplements/Cubic-Tensors.pdf) | [TeX](supplements/Cubic-Tensors.tex) |
| Stability | Stability of local coefficients and arithmetic local factors for exceptional groups | [21 pp.](supplements/Local-Coefficients.pdf) | [TeX](supplements/Local-Coefficients.tex) |

## Background and files

The main series uses [OpenAI's work on synthetic arithmetic cohomology and BSD](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/preprints) and Wenxuan Chen's manuscripts on [Tate classes](https://hexagonmath.org/2612.09165v1), [central orders](https://hexagonmath.org/2612.09168v1) and [joint Frobenius spectra](https://hexagonmath.org/2612.09214v1). See the individual manuscripts for precise dependencies.

Each PDF has a matching TeX source. Compile with XeLaTeX twice from its directory. The [Python scripts](checks/) check selected finite examples.

建议从第十二稿第一节读起，先看共同输入与归约，再对照实乘构造及消失阶下界 (M) 的在研证明。各篇保留原文，主稿及其前提尚待独立核查。
