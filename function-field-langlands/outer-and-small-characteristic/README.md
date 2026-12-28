# Outer forms in sufficiently large characteristic

[Arthur volumes](../) · [N140 in Chinese](N140-outer-candidate-theorem.md) · [PDF](N140.pdf) · [TeX](N140.tex)

**N140** assembles the proof of the discrete multiplicity formula for every quasi-split connected reductive group over a global function field and its coherent inner forms. It covers noncyclic diagram actions, including full triality. The base characteristic must lie in the common range of the inputs in §3, including those used for the auxiliary groups. The coefficient field has characteristic zero, with a prescribed prime $\ell\ne p$.

On the full space the formula counts a single strict parameter. On an ordinary component it counts a **strict orbit**. Equation (140.2) also gives the intervening stabilizer trace. The proof uses the local, spectral and integral comparisons from the four volumes in their stated ranges. The split multiplicity formula alone does not supply these inputs.

## Proof guide

| Step | Read | Role |
| --- | --- | --- |
| Parameters and components | [S001](S001-discrete-excursions.md)–[S003](S003-integral-Satake.md), [S013](S013-refined-centralizers.md), [S022](S022-conditional-multiplicity-theorem.md), [N018](N018-global-strict-enhancement.md) | Define the strict blocks, their enhancements and the passage to ordinary components. |
| Local inputs | [O016](O016-full-triality-generic-count.md), [O024](O024-general-tempered-stable-lines.md)–[O028](O028-general-tempered-ordinary-weak-sum.md), [O038](O038-nonelliptic-strict-support.md), [O046](O046-general-tempered-column-basis.md), [N053](N053-outer-arithmetic-elliptic-ordinary.md), [N074](N074-outer-refined-Jacquet.md), [N083](N083-outer-clean-old-row.md) | Compare tempered packets, ordered transfer and elliptic multiplicities. |
| Traces | [N076](N076-integral-parameter-index.md)–[N101](N101-high-inertia-to-Arthur-returns.md), [N102](N102-basic-tower-with-regular-disk.md)–[N110](N110-elliptic-ordinary-assembly.md) | Match the ordered traces at the prescribed coefficient prime. |
| Labels and multiplicity spaces | [N111](N111-positive-root-and-toral-reduction.md), [N112](N112-local-Gram-by-one-frequency.md)–[N119](N119-outer-IC-and-Morse.md), [N122](N122-all-graph-local-unitarity.md) | Identify the local labels and recover the elliptic term. |
| Outer types A and D | [N120](N120-outer-A-and-vector-D.md)–[N125](N125-outer-D-paired-phases.md) | Eliminate the nonelliptic contributions, including the spin cases. |
| Triality | [N126](N126-permuted-A-mother.md)–[N127](N127-triality-nonelliptic.md) | Treat the cyclic and full diagram actions on D₄. |
| Outer E₆ | [N128](N128-small-rank-calibration.md)–[N132](N132-E6-three-Levis.md), [N133](N133-E6-common-D5.md)–[N139](N139-E6-scalar-return.md) | Separate the remaining branches and settle the scalar case. |
| Assembly | [N140](N140-outer-candidate-theorem.md) | Combine the induction with the three comparisons in §3. |

The PDF is a two-page synthesis. Its numbered links lead to the arguments used in the proof. The four-volume PDF covers the split case and coherent inner forms. Read N140 separately for the outer forms.

本篇在各项输入共同适用的充分大底特征范围内，处理任意准分裂连通约化群及其相干内型。全丛按单个严格标号计数，普通页按严格轨道计数。小特征不在本篇的一般结论内。本文及所用证明稿由 AI 生成，尚待独立核验。

The [O089 calculation](checks/e6_three_relative.py) and [N116 determinant filters](checks/check_outer_E6_frequency.py) concern outer E₆. Run the scripts with Python, NumPy and SymPy from the [checks directory](checks/).

## Numbered papers

| Series | Topic | Notes |
| --- | --- | ---: |
| [N](../outer-and-small-characteristic/Index-N.md) | Global comparisons and extensions · 整体比较与推广 | 140 |
| [O](../outer-and-small-characteristic/Index-O.md) | Outer forms · 外型 | 89 |
| [P](../outer-and-small-characteristic/Index-P.md) | Small characteristic · 小特征 | 93 |
| [S](../outer-and-small-characteristic/Index-S.md) | Strict parameters · 严格参数 | 82 |

Earlier working guides are preserved for existing references. [Main results](MAIN.md), [outer forms](OUTER.md), [small characteristic](SMALL.md) and [strict parameters](STRICT.md) predate this synthesis. The P series records separate investigations and supplies some intermediate arguments. It makes no general claim here for unrestricted characteristic.
