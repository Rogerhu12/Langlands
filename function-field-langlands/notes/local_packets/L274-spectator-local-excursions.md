# L274　已有腿上的局部游程张满交织代数

沿 L271–273，\(e\) 已取，\(Z\) 外球作用已限制到 \(\mathscr E\)。若谈及分次，用 \(T_W\) 的**实际平移**记录，不取交错和。

## 1　插入

对 \(v\in Y\)，令 \(D=\widehat G\)，\(W_v\) 为基腿表示。另设 \(J\) 若干腿，\(U\) 为 \(D^J\) 表示，
\[
   a:W_v\to W_v\otimes U|_\Delta,\qquad
   b:W_v\otimes U|_\Delta\to W_v
\]
为 \(D\)-映射。取 \(\gamma\in W_{F_v}^J\)。在全球端先用 \(a\) 和融合展开，再让 \(\gamma\) 只作用于新增腿，最后融合并施 \(b\)。所有基腿保留。HP 5.11 将这个复合对应到对 \(T_W\) 的同一组局部操作。具体，HP 5.11 证明开头先把同处诸腿限制到对角，作 proper 基变换及 Satake 核比较，最后用分腿 Weil 作用。前一比较由同一核的拉回给出，对 \(D\)-交织和融合自然，后一比较正给中间的 \(\gamma\)。这是 HP Corollary 5.12 证明使用的同一自然性，允许有已有腿。此处 \(W_v\otimes U|_\Delta\) 只需取对角中心权零的直和项，因为 \(a,b\) 只经过它，且分腿 Weil 作用保留它。因此 L272 的比较仍适用，虽然单个辅助腿未必过伴随商。

在 LZ 的 \(\sigma\)-项，算子是在 \(W_v\) 上作
\[
           f(\sigma_v(\gamma)),\qquad
       f(x)= b(1\otimes U(x))a,
\]
再在全部张量中取 \(B_\sigma\) 不变量。这里用 [LZ 1.2](https://arxiv.org/abs/1811.07976) 的融合与分腿 Galois 相容。在 (542) 右端，一旦真空输入局部头为 \(\varphi_v\)，同一算子由
\[
                     f(\varphi_v(\gamma))\in
                 \operatorname{End}_{C_D(\varphi_v)}(W_v)
\]
在精确纤维的谱作用给出。确 [HJ §2 及式 (3)](https://arxiv.org/abs/2404.04083v2) 中 \(T\) 的因子是把表示限制到对角中央化群，并在各腿作普适 Weil 作用。这里用的是 \(i_1^* T_W\) 本身，没有在 Hom 中把 \(W\) 换成对偶。两边的左右作用方向由 HP 5.12 的真空约定固定。

上述 \(f\) 线性张满全部 \(D\)-等变正则函数 \(D^J\to\operatorname{End}(W_v)\)，其中 \(D\) 同时共轭。证法是代数 Peter–Weyl 分解，各个 \(U\) 的项取 \(a\) 为 \(U^\vee\otimes U\) 余评价，\(b\) 为其矩阵系数与 \(W_v\) 的等变收缩，此时把额外一个恒等 Weil 元的锚腿加到 \(J\)，在它上面放 \(U^\vee|_\Delta\)。

## 2　头筛与矩阵单位

指定地方所有可能的头有限且有限像。取一组 \(\gamma\) 满射到它们在共同有限商中的全部元素。元组的 \(D\)-轨闭，因为所生有限子群在特征零约化。两个头不共轭当且仅当这两个轨不同。取标量不变正则函数即能把 \(r_v\) 的轨孤立。因此上一步在两侧同时筛出指定的头，全球端恰余 \(\Omega\)。在这个轨 \(D/C_D(r_v)\) 上，任一
\[
                       C\in\operatorname{End}_{A_v}(W_v)
\]
给等变正则函数 \(h r_v(\gamma) h^{-1}\mapsto h C h^{-1}\)。闭轨上正则函数自环境提升，张 \(\operatorname{End}(W_v)\) 再取 \(D\)-不变量仍满射。由 §1 得到全部所需算子。故任取 \(W\)，上述比较为
\(\operatorname{End}_A(W)\)-等变，因为此代数正是各 \(\operatorname{End}_{A_v}(W_v)\) 的张量积。

选定各 \(\sigma\) 至 \(r_v\) 的地方框。改变框会共轭 \(j_v:B_\sigma\to A_v\)，但 §1 的 \(C\) 与共轭元交换，因此不影响取不变量后的算子。由 LZ 的等变性及 HP 5.11，所有这些算子也与球筛、\(Y\) 处的 Hecke 读数、\(Y\) 外 \(P\) 交换。

## 3　读泛件

取 \(Y\) 外 L273 的 \(P\)，\(Y\) 上取**输出**泛件 \(g\) 的重数。全球端所得的是
\[
       \bigoplus_{\sigma\in\Omega}
                (M_\sigma(g)\otimes W)^{B_\sigma}.
\]
(542) 右端真空先给 \(\bigoplus_i m_i\pi_i\)，其中 \(\pi_i=\boxtimes_{v\in Y}\pi_{i_v}\)。R218、L268 给
\[
               \pi_i[h_i]=\rho_i*g,\qquad h_i=\sum_v h_{i_v},
                      \quad h_g=0 .
\]
因此 \(T_W\) 后取 \(g\) 的重数是
\[
       \bigoplus_i m_i\,\operatorname{Hom}_A(\rho_i^\vee,W)[-h_i].
\]
两式在每次分次和每个 \(\operatorname{End}_A(W)\) 均相同。取所需 \(W\) 使其含全部 \(A\) 不可约，如每处取有限多个伴随张幂之和后外积。张幂足够因伴随表在 \(A_v\) 上忠实。逐个不可约的矩阵秩一幂等给
\[
       \sum_{\sigma\in\Omega}
            \operatorname{Ind}_{B_\sigma}^{A}
                    (M_\sigma(g)^\vee_{\rm ungr})
           =\sum_i m_i\rho_i^\vee .                                  \tag{535}
\]
其中 \({\rm ungr}\) 是对全部上同调次数取直和。左边的对偶源于 \((M\otimes W)^B=\operatorname{Hom}_B(M^\vee,W)\)。这就证明 L271 所需式，故在 R198、T221、R218 诸输入下得到 (537)。

## 4　指定系数下原分次无平移

L271 的维数论证还说明每份 \(M_\sigma(g)\) 完全集中于零次：其总维一且真空的不变量贡献已经在零次。故 §3 的分次等式强迫任何 \(m_i>0\) 的元组满足 \(h_i=0\)。

现在固定任一许可的 \(\ell\)、有限像椭圆地方头及成员 \(\pi\)，标为 \(\rho\in\operatorname{Irr}(A_v)\)。取 \(n\ge1\) 使 \((\rho^{\otimes n})^{A_v}\ne0\)，例如 \(\dim\rho\) 乘 \(\det\rho\) 的阶，因最高外幂嵌入张幂。T221 §4 在 \(n\) 个相同标记点实现同一地方满像。以指定地方同构认同 \(n\) 份数据，取全为 \(\pi\) 的成员元组。此时 \(\Omega\) 单元，\(B_\sigma=A_v\) 对角嵌入，(537) 给 \(m_i>0\)。因此
\[
                            n h_\pi=0,\qquad h_\pi=0.               \tag{543}
\]
这是 L268 §2 的加强，不要求改变 \(\ell\)。对椭圆头的任意未歧中央扭，R218 §4 的几何扭相容同样保留分次，故在可以如此扭到有限像时亦无平移。
