# L300　几何归诱的 Hecke 过滤，只记总母次数

本条给等特征、分裂任意抛物的局部比较。前提是 [Scholze 的动机六函子与 Satake，以下简称 MG](https://people.mpim-bonn.mpg.de/scholze/MotivicGeometrization.pdf)，[FS VI，IX](https://people.mpim-bonn.mpg.de/scholze/Geometrization.pdf)，[HHS，arXiv:2409.07363](https://arxiv.org/abs/2409.07363) 的归诱几何。参照 [Hamann，arXiv:2209.08175，Theorem 6.1](https://arxiv.org/abs/2209.08175) 的 Borel 版本。下述任意 Levi 的论证不是直接引用该定理。

令 \(P\subset G\) 抛物，母 \(N\)，\(D_N=\widehat N\subset D\)，\(T_N=N^{\rm ab}\)，\(q:\operatorname{Bun}_P\to\operatorname{Bun}_N\)，\(p:\operatorname{Bun}_P\to\operatorname{Bun}_G\)。先用
\[
                      {\cal E}^0(A)=p_!q^*A
\]
不含 IC 的版本。所用 \(p_!\) 按连通分支作，\(p\) 是 HHS §4、5 的相对紧化中开子映射，在各次数上可紧化，若用次数有限的额外中心覆盖则按下降定义，同 HHS Definition 2.1.7。对 \(I\) 腿的 Satake 核 \({\cal S}\)，写 \(T^G_{\cal S}\) 为从源到靶的 Hecke。核均有界，取到目标与 \({\rm Div}^I\) 的 \(!\)-推前，等于通常 proper 推前。记 \({\rm sw}\) 为换脚，\(\xi_P=\det\operatorname{Lie}({\rm rad}_u P)\)。

## 1　命题

\(T^G_{\cal S}{\cal E}^0(A)\) 有按 \(\nu\in X_*(T_N)\) 的有限过滤。本条将 \(\nu\) 定义为**在靶的盘框中，源相对靶的母次数**，与 FS VI.7.13 局部 CT 的用法一致。其分次自然同构于
\[
 \begin{split}
    {\rm gr}_\nu&={\cal E}^0\bigl(T^N_{{\cal S}_{N,\nu}}(A)\bigr)
                                 [-\langle\xi_P,\nu\rangle],\\
    {\cal S}_{N,\nu}
        &={\rm sw}_N^*\bigl(
          ({\rm CT}^{\rm loc}_P[{\rm deg}_P])({\rm sw}_G^*{\cal S})
                                      \big|_\nu\bigr).
 \end{split}                                                        \tag{599}
\]
右边 \({\cal E}^0\) 不动腿。若把起始 Satake 核就定义在靶框，删去两处 \({\rm sw}\)，同一证明给出该式。若以源的母次数方向作指标则整体换号。本工作只使用平移为零的分次。过滤、分次识别均对核的映射和腿的并合自然。特别它们允许把分腿 Weil 自同态作为已有腿上的矩阵值游程插入，详见 §4。

## 2　按源框分层

由 \(!\)-基变换，左端由下列资料向靶 \(G\) 丛和腿推前。给源 \(P\) 丛 \(E_{P,1}\)，及它的 \(G\) 丛到 \(E_{G,2}\) 的修改。所积对象为 \({\cal S}\) 乘 \(A(E_{N,1})\)。

在腿的形式盘上给 \(E_{P,1}\) 取 \(P\) 框，修改变成 \({\rm Gr}_G^I\) 的点。按 FS VI.3.1 用 \({\rm Gr}_P^I\) 的各个总 \(T_N\) 次数切开。它们逐个为局部闭浸入，几何点上互斥且穷尽，某一方向的下集闭。此处在源框的次数与本条 \(\nu\) 反号。有关结论由该命题在 \({\rm Div}_Y\) 上的版本给出，在 \({\rm Div}_X\) 上只须先提升各点，按相交关系在各互不相交的盘簇内同用该命题。等价地，在每个极大抛物的整倍基本字下，所要检测的是一条线格相对位置，FS VI.3.2 的长度证明逐盘相加。取有界核后只有有限种次数，因在这些有限个线表示及其对偶上均有统一的极限位置界，亦可由各最高权线嵌入有限维表示看出。取一次相容的线性排序作开闭切除。对有限组核同时用共同排序和界限。

这里的总次数是 FS (VI.3.1) 前一段写的 \(\sum_i\mu_i\)。若两个腿合并，取的是乘积修改所得线格的长度，已相加过的长度不再乘腿重数。可直接由 FS VI.3.2 证明中离散赋值环的长度或由 \(\prod_i \xi_i^{\mu_i}\) 看出。FS 在 (VI.3.1) 后描述几何纤维时的 weighted sum 若对合并后单格长度再加权，会与该引理和并合不符，本文仅用引理的实际长度。

每片就是 \(P\) 丛之间的修改，并要求诱出的 \(G\) 修改落入原支撑界、\(T_N\) 次数为给定值。确在盘中取 \({\rm Gr}_P^I\) 的修改，再和盘外原 \(P\) 丛沿给定同构粘起，即得靶 \(P\) 丛。这与从 \(P\) 修改取盘数据互逆，改变源框按 \(L^+P\) 作用，故同样成立于族。只在指定局部闭片用此同构，未声称对整个族有一份连续的饱和归约。

## 3　按靶框积分

设 \({\cal H}_N\) 为 \(N\) 修改叠，第二脚到 \(\operatorname{Bun}_N\)，作
\[
       {\cal H}_{N;P}={\cal H}_N
             \mathop{\times}_{\operatorname{Bun}_N}
                 \operatorname{Bun}_P .
\]
上一节的 \({\cal H}_{P,\nu}\) 向 \({\cal H}_{N;P}\) 遗忘源的幺根资料，记为 \(d_\nu\)。在 \({\cal H}_{N;P}\) 上 \(E_{N,1}\) 已定。取靶 \(P\) 盘框后，\(d_\nu\) 就是
\[
               {\rm Gr}_{P}^{I,\nu}\longrightarrow
                              {\rm Gr}_{N}^{I,\nu}
\]
的拉回。因给定靶盘外同构后，源 \(P\) 丛由这个盘格唯一粘出。被积 Satake 核此时是 \({\rm sw}_G^*{\cal S}\) 在 \({\rm Gr}_{P}^{I,\nu}\to{\rm Gr}_{G}^I\) 下的普通拉回。所以 \(d_{\nu,!}\) 的核正是 FS VI.3.5 的局部 \(p_!q^*\) 常数项。换回 \(N\) 源框后，再对目标的 \(P\) 丛作 \(p_!\)。由投影公式和 \(!\)-基变换，得 (599)，所标出的负平移正是还原 FS VI.7.13 的 \([{\rm deg}_P]\)。

下降时，\(L^+P\) 在 \({\rm Gr}_N\) 通过 \(L^+N\) 作用，幺根核对局部常数项的等变资料唯一。可用 [FS VI.7.2、VI.7.13](https://people.mpim-bonn.mpg.de/scholze/Geometrization.pdf) 的盘框证明。具体在有界支撑上过充分正的截断，核的有限层为逐次仿射向量群的扩张，拉到其分类叠全忠实，由仿射同伦不变性在神经逐次作 \(*\)-推前即可。深层作逆限或直接用同一线性收缩，限制到单位截面的等变同构必为恒等。故这份核下降恰为从 \(L^+N\) 的拉回，不多出任何幺根的积分或维数平移。上述一切 \(!\)-推前均可在有界修改支撑作，局部图中是相对 Schubert 界内局部闭片到有界母修改的映射，见 FS VI.3 和 MG §5。

## 4　分腿作用和并合

整个构造在 \({\rm Div}^I\) 上进行，分层只按总次数，因此沿任意并合对角拉回仍是同一过滤。局部 CT 与该基变换及 Satake 融合相容，见 FS VI.3.5、VI.9.6 和 MG Theorem 5.7。各脚交换显然也相容。此处**未取**单腿相对位置的逐项细过滤。

为使独立 Weil 作用在过滤上有意义，可在 MG 的换底前进行。MG Proposition 3.2 及 Theorem 6.2 前构造给全忠实稳定子范畴
\[
 D_{\rm mot}(\operatorname{Bun}_G)
   \otimes_{D_{\rm mot}(*)}
       D_{\rm mot}({\rm Div}^1)^{\otimes I}
       \subset D_{\rm mot}(\operatorname{Bun}_G\times{\rm Div}^I).
\]
这里用 MG 原来给 Hecke 作用分腿的同一嵌入，参见该文 Theorem 2.8 证明。每个 (599) 的右项在其中，因 \(N\) 腿本来在相应子范畴，且 \({\cal E}^0\) 按首变量作，外积的 \(!\)-推前及 \(*\)-拉回正与此相容。全忠实稳定像对有限扩张封闭，故整个过滤在其中，且并合与核映射的兼容同在其中。随后对这份**已提升**的过滤作 HHS §Notation 及 [HP B.4、B.10](https://math.mit.edu/~sdlh/papers/hp.pdf) 的系数换底，即得各腿独立 Weil 作用。这样不以换底后任意外积仍全忠实为前提。

为说明核和交织在这种作法下足够，在分裂群上取最高权 \(\lambda\) 的整 Weyl 模，用权 \(\mu\) 的相对高度 \(\langle\rho_G,\mu-\lambda\rangle\in\mathbf Z\) 给它 Tate 分次，正负按 MG 的根空间 Tate 约定选取。这给 MG §5 的带旋转作用核。换底后用所选 \(\sqrt q\) 补一个公共半 Tate 扭，得到通常的 \(V_\lambda\)。同一中心权内各最高权相差根格，半 Tate 差为整 Tate。每个对角交织在分次高度对齐后是带分次交织，因它保持全部权。清分母即在整核层面存在，最后在特征零用有限线性组合和直和项。故任一有限组腿、并合、所需的对角交织都可使用以上过滤，分腿自同态则在提升后作用。特别，在从一腿展开、作独立 Weil 操作、再并为一腿的复合中，所保留的是一腿的总母次数过滤。
