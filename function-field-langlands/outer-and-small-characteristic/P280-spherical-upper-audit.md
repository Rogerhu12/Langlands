# P280　N223–227 的独立复核结论与可替换证明

## 结论

按本项目接受原链原范围命题的约定，并取下列外部几何输入，[N206 §二](N206-split-AW-every-root.md) 的 $U$ 可采用以下证明。复核未发现独立反例。特别对 $p\mid |W_G|$ 和 $p=2,3$ 没有使用特殊纤维上的幂零支撑等价、Whittaker 识别或中心光滑化的错误逆向。本结论属于对内部证明的数学核查，未对所引外部几何定理逐篇重证。

设 $X/\mathbf F_q$ 光滑、射影、几何连通，$F=\mathbf F_q(X)$，$G/F$ 分裂连通约化且中心为环面，$\ell\ne p$ 任意，$E=\overline{\mathbf Q}_\ell$。取处处未歧、连续、完全可约、算术椭圆且交换投影有限的参数的完整球弱类 $\mathscr E$，取相容的满秩中央格 $\Xi$。则

$$
 \dim_E C_{\mathrm{cusp}}\bigl(
   G(F)\Xi\backslash G(\mathbb A)/\prod_v G(\mathcal O_v),E
                         \bigr)_{\mathscr E}
              \le |\mathscr E| .                                 \tag{280.1}
$$

左边可取余有限处全部球算子的联合广义特征空间。右端按相应的严格同构类计数。下述计算先在全丛且不商中心格的空间上进行，然后取中央余不变和中性页尖点子空间。

## 一　必须使用的范围

* [GR 引理 1.3.7、定理 1.3.9(ii)](https://arxiv.org/pdf/2508.02237v1#page=11) 给特征零泛端的谱线性几何等价。[GR §§3.1.1–4、4.1–3](https://arxiv.org/pdf/2508.02237v1#page=21) 给 Witt 提升、参数开闭部分、专化、Satake 以及具体 Beilinson 投影的交换。特殊端只用 Ran 作用与该具体核，不使用其像等于特殊端奇支撑定义的幂零层。
* [AGKRRV I §§7、12–13、21、24](https://arxiv.org/pdf/2010.01906v2) 提供形式叠对偶、Ran 到谱的泛性质、零截面及算术叠。[AGKRRV II 命题 3.1.4、定理 3.2.2](https://arxiv.org/pdf/2012.07665v2#page=32) 的幂零自对偶只在特征零泛端使用。III 仅需带参 Hecke 作用、局部化全忠实和 $\mathrm{QLisse}$ 判据。
* [HS 定理 1.7、1.10](https://arxiv.org/pdf/2109.06766#page=5) 的两项限制定理见 P278。N224 所用整 Vinberg、Cartan、圆盘及近似条件见 P279。球作用只调用 [Xue 定理 4.2.3](https://arxiv.org/pdf/2012.12833#page=32) 和 [V. Lafforgue 命题 3.3–4、6.2](https://arxiv.org/pdf/1209.5352#page=63) 等原范围命题。
* 算术幂零消失用原链的伴随纯零和曲线权定理。几何分支描述用 [GLR §3.3](https://arxiv.org/pdf/2602.11343v2#page=38)。不需要同文关于整个 excursion 环的强化结论。

## 二　具体次序

1. [N224](N224-diagonal-for-toral-center.md) 和 [P279](P279-integral-diagonal-audit.md) 给普通 $!$ 对角的专化。以 [P278](P278-ordered-Hecke-specialization.md) 处理带腿有序核，先在赋值环延拓可构造对象，然后才在特殊端积分任意位置测试。亏格零且非环面时无目标参数，环面情形按类域论。
2. [P277](P277-two-sided-spectral-retraction.md) 可替代 [N223](N223-universal-spectral-projector.md) 的自对偶分支论证。取原始作用及交换两份丛的反序作用，分别构造 $C^+,C^-$。泛端只取 $A$ 和抽象对偶 $A^\vee$，由两种带腿比较得到

$$
                 C^-=(C^+)^\vee,\qquad
              U:A\to C^+,\quad R:C^+\to A,\qquad UR\simeq1
$$

为谱模收缩。余评价在普通核上是 $K_{\mathcal R}$。这一替换避开单核 Chevalley 同构是否已给定整套反序相容的疑问。
3. [N225](N225-balanced-trace-arithmetic-action.md) 和 [P274](P274-balanced-graph-audit.md) 构造算术固定叠 $W$ 上的平衡泛函，收缩保持**泛函本身**。在几何正则模分支上其值为 $\Gamma_!(W,N\otimes i^*L)$。$L=R\Phi U(\mathbf1)$ 的几何纤维为零或分次线，按 N223 §四的结合且乘法为同构的计算。
4. [P275](P275-kernel-normalization-audit.md) 用 $\mathrm{Loc}(\mathcal R)=\mathbf1$ 指定余评价同构，故三角收缩与双投影的乘法一致。[P276](P276-frobenius-sign-audit.md) 在有界 Hecke 叠用相对 Frobenius 核对 [N226](N226-spherical-rotation-before-lattice.md) 的方向与修正符号。得到 $M=C_c(\mathrm{Bun}_G(\mathbf F_q),E)$ 上全部球算子的识别。保留未修正线性化也只改变一个全域中央次数扭。
5. [N227](N227-koszul-spherical-bound.md) 及 [P273](P273-arithmetic-ideal-audit.md) 的 Levi 限制说明目标几何分支的幂零奇方向只有零。[AGKRRV I §21.1.9](https://arxiv.org/pdf/2010.01906v2#page=226) 给该分支正则模。算术分支经几何闭半单子叠的分解在导出意义上成立。每支的粗空间为环面，沿有限 étale 等源后稳定子取不变给分次线或零。中央余不变取另一有限 étale 等源的一条纤维，每点至多贡献一次。余分量上球方程无共同零点，由 AGKRRV I 定理 24.1.4 的 mock-affine 性质和 [P273 (273.1)](P273-arithmetic-ideal-audit.md) 直接给出单位理想，余不变后也没有联合广义特征向量。由此得 (280.1)。

**边界。** 这次核验只供应处处未歧的完整弱类上界 $U$。各严格点的全域泛实现来自 N206 §一，任意野分歧下降另按 [P272](P272-all-p-wild-descent-summary.md)。本篇不将平衡迹的球环识别提升为全部 Lafforgue 严格 excursion 算子的逐一识别。
