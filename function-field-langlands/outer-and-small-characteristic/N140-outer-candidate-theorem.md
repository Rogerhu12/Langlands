# N140　一般外型的逐严格 Arthur 重数式及其条件

[PDF](N140.pdf) · [TeX](N140.tex) · [分篇索引](README.md) · [四卷正文](../)

本稿由 AI 生成，尚待独立核验。

## 一　范围

这是**外型主线**的合并证明稿。原项目的结果只按其原量词采用。本稿把 [N110](N110-elliptic-ordinary-assembly.md)、[N117](N117-tempered-labels-and-transport.md)–[119](N119-outer-IC-and-Morse.md) 所列谱论、整迹和局部输入以及原分裂返回所需的分裂输入作为前提。在这些输入的充分大底特征共同范围内，以下推演包括全部外图。若不加充分大底特征，则此处是条件定理。新写的各环节仍需逐条审读。尤其不能只把原来的分裂大特征最终公式作为一个黑箱，就声称已推出以下结论。

设 $F$ 为全局函数域，$G$ 为任意准分裂连通约化群，$J$ 为给定相干内型，指定自由中心次数格和相容的中央字。取任意给定的 $\ell\ne p$，全程用特征零系数。对总离散空间即尖点加剩余，按 [S001](S001-discrete-excursions.md)–[003](S003-integral-Satake.md) 的严格 excursion 广义标记取 $b$。无须假设全域图为循环，地方层任意，可有野分歧。中心不要求连通，辅助群和内型必须按相同刚性资料计算。

每个出现的标记有 [N018](N018-global-strict-enhancement.md) 的增强
$\psi=(\tau,\phi)$，其中纯零部分为 $\tau$，
$b=\tau h_\phi(\sqrt{q}^{\,\deg})$，按同一互反方向。增强唯一到共轭，且

$$
            \dim Z_{\widehat G}(\psi)=
                                  \dim Z(\widehat G)^\Gamma .       \tag{140.1}
$$

对任一相容的椭圆增强以及普通张量 $\pi$，按 [S013](S013-refined-centralizers.md) 的共同精细群和 [S022](S022-conditional-multiplicity-theorem.md) 的页约定，写
$S_0=\mathcal S_{\rm st}^+$，$S=\mathcal S_{\rm ord}^+$，
$\kappa:S\to(\mathcal K_J)_b$，$W_\pi=\bigotimes_v\mathcal M_{\psi_v,\pi_v}$，取 [N119](N119-outer-IC-and-Morse.md) 的正规模。则

$$
 \begin{aligned}
 m^{\rm full}_{b,\ell}(\pi)
       &=\dim\operatorname{Hom}_{S_0}(\epsilon_\psi,W_\pi),\\
 \operatorname{tr}(U_k\mid\mathscr H_b(\pi))
       &=\frac1{|S_0|}\sum_{\kappa(s)=k}
                         \epsilon_\psi(s)\operatorname{tr}(s^{-1}\mid W_\pi),\\
 m_{a,[b],\ell}(\pi)
       &=\dim\operatorname{Hom}_{S}
             \bigl(\epsilon_\psi(\lambda_a\circ\kappa)^{-1},W_\pi\bigr).
 \end{aligned}\tag{140.2}
$$

全丛逐严格，普通页逐严格轨道。特别中性页取第三式的 $\lambda_a=1$。若 $\mathcal K_J$ 搬动 $b$，单个普通页上不能无条件写第一式。无相容提升、相应中心字或局部标签时按 [S022](S022-conditional-multiplicity-theorem.md) 的零规则读取。

## 二　归纳证明

固定最初输入的根数据及所经有限辅助根数据，按绝对半单秩递增。严格返回恒等式 (101.1) 及椭圆时 (110.2) 只用 [N110](N110-elliptic-ordinary-assembly.md) 的前两组输入，未用任一非椭圆头的待证消失。按 [N112](N112-local-Gram-by-one-frequency.md)–[119](N119-outer-IC-and-Morse.md) 得到温标签与正规模后，(110.2) 中 $t_A$ 及整体符号由 [N110](N110-elliptic-ordinary-assembly.md) §三 消去，得 (140.2)。所以关键只余 (140.1)。若在所给范围内同时对真母使用公式，其椭圆部分也已由同一个证明取得。

由 [N110](N110-elliptic-ordinary-assembly.md) §四 的实际升降及 Weil 限制，只须对一个绝对简单返回槽的正规补全排除非椭圆实际来源。该步剥去被动环面及不同返回槽，不把一般中心的自扭搬运默认为恒等。真母涉及的槽都严格降秩。故可用 [N111](N111-positive-root-and-toral-reduction.md)，记 $T$ 为完整头中央化群模中心的极大环面。若极小母不相关，预测与实际均消失；若连通中央化群有根，用连通反射 (111.4)。剩下 $T=J_\psi^\circ\ne1$ 为纯环面，且 $Q$ 有椭圆元。对每份普通张量的真实离散系数有非负整数式 (111.5)。

* 返回图平凡，按原分裂证明的非椭圆消失与任意指定系数位返回。被动中心只进入共同中心字及自由格，分裂模板的实际内类保留。若局部几何所需的中心含额外环面，则先按 [S006](S006-neutral-fibre.md) 的槽和直接乘积处理。
* 二次外 $A$，由 [N120](N120-outer-A-and-vector-D.md) 在任一局部荷下的正规维数界及 (111.6)。二次外 $D$ 可重标保持向量节点，含 $D_4$ 的二阶图。向量荷用 [N120](N120-outer-A-and-vector-D.md)，旋量荷用 [N121](N121-natural-orthogonal-return.md)–[125](N125-outer-D-paired-phases.md) 的共同母反转与实管比较。
* $D_4$ 全图含三阶元，按 [N126](N126-permuted-A-mother.md)–[127](N127-triality-nonelliptic.md)。真正试旋没有保留全图向量节点的假设。高端普通乘数只需在非负测试上校准。
* 外 $E_6$ 用 [N128](N128-small-rank-calibration.md) 的掩码。置换 $A$ 母在准裂幺荷用 [N126](N126-permuted-A-mother.md)、[N128](N128-small-rank-calibration.md)。实际非中性仅 $12,13,14$ 可相关；$12,14$ 按 [N129](N129-E6-nonneutral-permuted-mothers.md)。$5,13$ 及 $7$ 的非标量旋转平面按 [N130](N130-E6-inert-zero-orbits.md)–[132](N132-E6-three-Levis.md)。最后 $7$ 的标量旋转平面按 [N133](N133-E6-common-D5.md)–[139](N139-E6-scalar-return.md)。校准时的原端反射先用 (111.4) 的证明，故没有回用待证的同秩纯环面消失。

绝对简单保钉图除以上类型均平凡。于是每个槽的全部非椭圆实际离散为零，归纳完成。任意图置换的槽分解是在其稳定子所定的域上作，故也包括底特征整除置换次数的情形，只受已列输入自身的特征范围限制。

## 三　证明的相对性质与小特征

为核查上段的范围，列出在外型归纳之前使用的三个接口。每项要对出现的母、刚性覆盖、后继及辅助群一起满足。

1. [N053](N053-outer-arithmetic-elliptic-ordinary.md) §一 的准裂温稳定、真实首边及真后继转移、泛件的有限提升饱和，连同 [N074](N074-outer-refined-Jacquet.md)、[N083](N083-outer-clean-old-row.md) 所列的精细 Jacquet、温列基、Euler 配对与普通 Plancherel 除子。大特征内具体依赖是 [O016](O016-full-triality-generic-count.md)、[O019](O019-full-triality-local-existence.md)–[028](O028-general-tempered-ordinary-weak-sum.md)、[O029](O029-twisted-branch-rigidity.md)–[046](O046-general-tempered-column-basis.md) 及相应原链输入。[N102](N102-basic-tower-with-regular-disk.md)–[107](N107-central-companions-strict-ordinary.md) 使用实际全稳定子和指定泛件基准。
2. [N076](N076-integral-parameter-index.md)–[101](N101-high-inertia-to-Arthur-returns.md) 的参数与真实整迹、[N108](N108-one-diamond-elliptic-integral.md) 的椭圆版本及 [N109](N109-preseparated-all-slots.md) 的预分离。需要的是同一严格剩余块上的全部有向值。只知逐几乎处处同球谱或一个总迹，均不能在 (140.2) 中指定 $b$。
3. [N112](N112-local-Gram-by-one-frequency.md)–[119](N119-outer-IC-and-Morse.md) 对实际温增强、实分级和 IC 的比较，连同 [N122](N122-all-graph-local-unitarity.md) 的幺化以及原连通几何旗计算。[N135](N135-pinned-dense-globalization.md) 已将本次辅助温头全域化的额外底特征下界化为普通温输入及伪系数。[N136](N136-outer-Whittaker-flags.md)–[139](N139-E6-scalar-return.md) 所用的旗比较没有借某个固定 $\ell$ 的同伴来定义其它 $\ell$ 上的严格块。

故 (140.2) 是上述前提下的完整公式。删除所有大底特征条件还要在分裂原链及本节的接口逐项处理相应的地方和全域输入。某个图的最后一步不除以 $p$，不足以解决此前各步对 $p$ 的限制。
