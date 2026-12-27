# R61　正维稳定子下的相对 Euler 指标

本节给出 SG70 中行列式因子在算术图上的来源。即使母开轨稳定子的连通部分不是中心，也无需把它替换成有限群。关键是在惯性栈的每一份上作维数检验，然后仅对维数合适的部分用 R51 的自由除子定理。

## 1　几何情形

在特征零，取连通约化群 \(M\)，其中心连通部分为 \(R\)，有三元组 \(\phi\) 和对角 \(h\)。置
\[
       H=Z_M(h),\quad V=\mathfrak m(-2,h),\quad
       f=d\phi(E_{21}),\quad \mathcal O=Hf,\quad J=Z_M(\phi).
\]
取 \(Z\) 为光滑拟射影空间，带 \(A\times H\) 作用，\(A\) 约化，并有光滑等变映射 \(p:Z\to V\)，\(A\) 在 \(V\) 上平凡。设
\[
       \mathcal X=[Z/(A\times H)]
\]
为真光滑 Deligne–Mumford 栈，取
\[
    \mathcal L^\vee=(T_{Z/V})/(\mathfrak a\oplus\mathfrak r)
\]
并下降到 \(\mathcal X\)。因为点稳定子有限，分母确为子丛。可将 \(A,H\) 换成带有限分量的原群内的子群，只要连通部分有相同的 Lie 代数、作用来自原群，此种扩展用于固定点的中央化子；\(R\) 仍由全群逐点中央化。也可对多处取直积。

在 \(p^{-1}\mathcal O\) 上，给每点 \(z\) 的有限稳定子 \(\Gamma_z\) 和其中的 \(s\)，将 \(p(z)\) 搬到 \(f\)，于是在 \(H\) 中的投影变成 \(s_M\in J\)，确定至 \(J\) 共轭。定义
\[
                     d(z,s)=\det(1-\operatorname{Ad}s_M
                                                 \mid\mathfrak j/\mathfrak r).
\]
断言
\[
 \boxed{\displaystyle
 \chi(\mathcal X,\lambda_{-1}\mathcal L)=
     \int_{|\,\mathcal X_{\mathcal O}\,|}
          \frac{1}{|\Gamma_z|}\sum_{s\in\Gamma_z}d(z,s)\,d\chi_c .}           \tag{61.1}
\]
右端沿粗空间作构造函数积分。若 \(J^\circ=S\) 为环面，正是 SG70 (70.2) 的 \(D_R\) 的稳定子平均。在本公式中没有要求 \(J^\circ=S\)。

## 2　惯性分量的比较

在 \(\mathcal X\) 的惯性栈中固定一份连通分量 \(\mathcal Y\)，以有限阶元 \(s=(s_A,s_H)\) 表示。它是 \([Z^s/Z_{A\times H}(s)]\) 的一个分量；同一共轭类内的等价以整个中央化子计。\(Z^s\to V^{s_H}\) 光滑，因为原微分满且有限阶元取不动正合。以下写 \(V^s,H^s\)。由切正合列
\[
    \operatorname{rk}\mathcal L^s-\dim\mathcal Y
                        =\dim H^s-\dim R-\dim V^s\ge0 .                     \tag{61.2}
\]
为证不等式，在 \(M_s=Z_M(s_H)^\circ\) 的 \(h\) 分级中，\((H^s)^\circ\) 在 \(V^s\) 有开轨，理由为 R51 §1 的有限轨论证，其中分级余权只需整。开轨稳定子含 \(R\)。

若等号成立，取这条开轨的 \(v\) 和 \(M_s\) 中相容的三元组对角 \(h_v\)。则 \(h-h_v\) 在开轨稳定子中，故属于 \(\mathfrak r\)，而 \(h,h_v\) 都在 \(\mathfrak m_{\rm der}\) 中，故 \(h=h_v\)。因此 \(v\in\mathcal O\)。\(Z(M_s)^\circ=R\) 也由稳定子维数得到，三元组在 \(M_s\) 模中心 distinguished。反之，\(\mathcal O\cap V^s\) 的任一点都属固定分级的开轨，由轨微分取有限不变量得证。这个交若非空但 (61.2) 严格，则 \(d(z,s)=0\)，因为 \((\mathfrak j/\mathfrak r)^{s_M}\) 维数就是 (61.2) 右边。在等号时右边的开轨在每一非空的固定分量内稠密，因光滑映射是开的。

使用 [Edidin 定理 5.1](https://arxiv.org/pdf/1205.4742#page=21) 的惯性 Riemann–Roch 公式，取粗空间上的次数。每一份的分子有
\[
                {\rm ch}(\lambda_{-1}\mathcal L^s),
\]
其最低余维不小于 \(\operatorname{rk}\mathcal L^s\)，故 (61.2) 严格时该份为零。等号时只有最高次数的计算，Todd 因子和移动丛的比值只取常数项。移动丛之比是
\[
     \frac{\det(1-s\mid\mathcal L^{\rm mov})}
          {\det(1-s\mid(\Omega_{\mathcal X}^1)^{\rm mov})}
            =d(z,s) .                                                       \tag{61.3}
\]
可在稠密开轨核验，因该比值在连通分量上恒定。那里有正合列
\[
       0\to\mathfrak h_{p(z)}/\mathfrak r\to
                    \mathcal L^\vee_z\to T_{\mathcal X,z}\to0 .
\]
\(\mathfrak j/\mathfrak r\) 的作用自对偶：三元组中央化子是约化群，取原不变型的非退化限制，中心因子另取有理型。故 Riemann–Roch 采用逆元或对偶不改行列式。等号时无固定向量，得到 (61.3)。

最后，对等号的这一份，R51 §2 直接给
\[
          \mathcal L^s=\Omega^1_{\mathcal Y}(\log\mathcal D_s),\qquad
        \mathcal D_s=\mathcal Y\smallsetminus\mathcal Y_{\mathcal O}.
\]
这里先除 \((A^s)^\circ\) 和 \(R\) 的无穷小方向，再对 \((H^s)^\circ/R\) 用无穷小作用的自由标架。离散的其余变换保留这份自然同构。因此该份的 Riemann–Roch 贡献为
\[
                 d(z,s)\int_{\mathcal Y}c_{\rm top}
                       \big(T_{\mathcal Y}(-\log\mathcal D_s)\big).          \tag{61.4}
\]
须区别栈的次数积分和粗空间 Euler 数，下一节给出确切桥梁。

## 3　对数最高陈类的带权次数

对于第二节等号时所得的模型，以及第 1 节中 \(J^\circ=R\) 的模型，记其开部为 \(\mathcal U\)。证明
\[
       \int_{\mathcal X} c_{\rm top}T_{\mathcal X}(-\log\mathcal D)
                  =\int_{|\mathcal U|}\frac{1}{|\Gamma_z|}\,d\chi_c .        \tag{61.5}
\]
还允许用前一节所得的中央化群及其重复固定子。若后续出现不在前一连通分量中的有限阶元，在前一约化群上用其共轭自同构取不动单位分量。它仍保持 \(h\)、不变型并逐点固定 \(R\)。固定 Lie 代数仍约化，且新的 \(h_v\) 仍在前一导代数中。因此第 2 节的维数、等号和自由标架论证逐字适用。等号时新的 \(h\) 又是新群内的三元组对角。中央化群在旗模型上也允许有限分量，只需在 Lie 代数上除其不动部分。这样不需要逐次假定所有固定群都连通。

对连通的 \(\mathcal X\) 按维数归纳。其 \(\mathcal L\) 就是对数余切丛，故 [R51 §3](R51-free-discriminant.md) 的对数比较定理与真性给
\[
                  \chi(\mathcal X,\lambda_{-1}\mathcal L)
                         =\chi_c(|\mathcal U|).
\]
这里 \(\mathcal D\) 局部拟齐次自由，并在有限 étale 商片上作同一比较。另一方面对左侧按第二节展开。遇开部的每份都是等号情形，因为 \(J^\circ=R\)，且 \(d=1\)。不遇开部的份不可能为等号，无贡献。对维数严格小的等号份，按归纳代入 (61.5)。

所有同维惯性分量到 \(\mathcal X\) 合起来是一份有限 étale 覆盖，设次数为 \(b\ge1\)。事实上惯性投影有限无分歧，固定子光滑，同维分量上微分同构，故 étale。其开部和对数切丛均为原来的拉回。因此这些项合为 \(b\) 倍的 (61.5) 左端。同时，对每个开点的有限群有
\[
                            \sum_{[s]\subset\Gamma_z}
                            \frac{1}{|Z_{\Gamma_z}(s)|}=1 .
\]
故 \(\chi_c(|\mathcal U|)\) 是所有惯性分量开部的带权积分之和。其中同维分量的带权和为 \(b\) 倍的 (61.5) 右端，逐点可由有限 étale 覆盖在残余 gerbe 上计算，也可将 \(b\) 个自同构按共轭轨分组。消去低维项，除以 \(b\) 得证。零维时同一证明没有低维项。

## 4　结论

回到任意 \(J\)。把 (61.5) 代入每个非零的 (61.4)，再对每一点的自同构按共轭轨相加。严格不等号的项在两边均为零，于是得到 (61.1)。对左侧的层外张任一有限秩向量丛，右边只需将 \(d(z,s)\) 乘其纤维迹，因为非零项已用尽最高次数。乘积群情形各非负维数差相加，等号要求每处等号，因而行列式按处相乘。

该论证的价值在于，\(S/R\) 的方向无需在整模型上逐一配上对数方程。稳定子出现移动方向时给非平凡行列式，出现固定方向时该惯性分量贡献自动为零。
