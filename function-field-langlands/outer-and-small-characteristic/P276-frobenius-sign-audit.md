# P276　复核 N226。用有界 Hecke 叠上的相对 Frobenius 固定方向和符号

本篇在 [P275](P275-kernel-normalization-audit.md) 的核比较下，给出偏 Frobenius 与几何交换的局部证明。分裂情形使用 [V. Lafforgue 第 1、3、6 章](https://arxiv.org/pdf/1209.5352#page=42) 的约定，所有系数取 $E=\overline{\mathbf Q}_\ell,\ \ell\ne p$。

## 一　统一标号与位置测试

在修改 $c\to b$ 中，按 V. Lafforgue 定义 1.2、注 1.3 标号，取 $c$ 相对于 $b$ 的相对位置。按实际的约化 Schubert 闭包取界，不把注 1.3 提醒的弱包容条件当成定义。核的输入为 $b$，输出为 $c$，与 [GR §4.2.4](https://arxiv.org/pdf/2508.02237v1#page=31) 的推拉顺序一致。采用相对位置基底的 Satake 归一，零标号的丛修改是恒等函子。若引用的几何等价用交换两丛的标号，将该等价及谱作用同时经对偶群 Chevalley 自同构传送。该传送把 $\lambda$ 换成 $-w_0\lambda$，保持形式分支、幂零锥、泛端正则模性质和实施。只改其中一端将把 $h_{V,v}$ 错换成 $h_{V^\vee,v}$。

对腿层用星拉的 $H_l$ 约定。[AGKRRV III §§1.2.2–3、1.3.6–9](https://arxiv.org/pdf/2102.07906v2#page=15) 区分腿上 $!$ 和 $*$ 两种张量。带任意位置测试时按其 (1.3) 两式是同一对象。特别取闭几何点的 skyscraper 得的是星纤维。采用 $H_l$ 后，不另把对偶化复形的移位或 Tate 因子乘到点标签上。因 $d$ 对位置作 $f_!$，投影公式给

$$
          \mathrm{Loc}(dA)(\mathcal E)
                 =\mathrm{Loc}(A)(f^*\mathcal E),
$$

故点标签 $x$ 变为 $f x$，与 [P274](P274-balanced-graph-audit.md) 的方向一致。

## 二　用相对 Frobenius 写出半线性箭头

暂取点标签或一组固定腿，所用有限表示先分解为齐次有限块。记 $\mathcal H_A$ 为相应有界 Hecke 叠，$i,o$ 为输入、输出丛投影，$\mathcal S_A$ 为 Satake 核层。记 $Y=\mathrm{Bun}_G$。考虑

$$
       g_A:\mathcal H_A\longrightarrow
           Y\times_{f,Y,i}\mathcal H_{dA},\qquad
                     h\longmapsto (i(h),f(h)).
$$

目标以第一项为输入，以第二项的 $o$ 为输出，因此目标算子正是 $K_{dA}T$，源上输出 $fo$ 给 $T K_A$。该映射是输入丛基底上的相对 Frobenius。平滑局部平凡化固定丛的有限阶喷射后，它就是有界仿射 Grassmann 簇上的相对 $q$ 次 Frobenius。尤其是可表的有限万有同胚。也可由输入上有界修改投影的可表真性和几何点逐纤维的纯不可分性验证。若有多步修改，取有界卷积簇同样成立。

由此 $K_{dA}T\to T K_A$ 对应于目标上如下箭头

$$
    \operatorname{pr}_2^*\mathcal S_{dA}
    \xrightarrow{\mathrm{unit}}(g_A)_*g_A^*\operatorname{pr}_2^*\mathcal S_{dA}
    \xrightarrow{\mathrm{Weil}}(g_A)_!\mathcal S_A .
$$

它是同构，使用 $(g_A)_*=(g_A)_!$。其逆即按 Satake 的自然 Weil 结构传送 $T K_A\to K_{dA}T$。这给出半线性约束的一种明确选择，依靠相对 Frobenius，故无须把丛叠 $f$ 本身称为可表态射。$T=f_!$ 是等价，因为在 $\mathbf F_q$ 上取丛叠的平滑图和单纯形，$f^!$ 在以 ! 拉为过渡的图上逐项给等价，继而其左伴随是逆。图中可用丛叠仿射对角保证各 Čech 项为概形，取任意多仿射图的无交并即可。

把上式与 $K_B$ 卷积再取对角紧支积分。所得基变先把路径

$$
          y\xrightarrow{A}y'\xrightarrow{B}f(y)
$$

送到

$$
          y'\xrightarrow{B}f(y)\xrightarrow{dA}f(y').
$$

在这两个路径叠之间的映射是 $g_A$ 的基变，因固定剩余 $B$ 的输入输出后恰须给 $A$ 的输出及其 Frobenius 像。紧支上同调箭头反向，从后一路径的上同调拉回前一路径。系数顺序由 $B,dA$ 经 $g_A$ 变为 $B,A$，再在对角积分的循环中换成 $A,B$。最后一次交换是普通复形的 Koszul 交换。与 [V. Lafforgue §3、命题 3.3–4](https://arxiv.org/pdf/1209.5352#page=62) 的底映射完全一致，且其规定的 $q^{-\dim/2}$ 已由 Satake 层的 Weil 结构计入。这里使用的是点标签。对任意位置测试，将上述相对 Frobenius 先在随腿变化的有界 Hecke 叠上作，再沿位置积分，所得半线性箭头就限制到这些点标签。对卷积和融合的相容来自相对 Frobenius 的复合基变以及同一组归一 Satake 层的 Weil 结构。

## 三　两种交换必须分开

写 $e(A)=\sum_i\langle2\rho_G,\lambda_i\rangle\bmod2$。按 [V. Lafforgue 注 1.19](https://arxiv.org/pdf/1209.5352#page=50)，Satake 对称在 Koszul 交换之外另含 $(-1)^{e(A)e(B)}$。这对分块交换成立，单腿多次交换时取所有交叉对之积。空水平 shtuka 非空时两块总修改在 $\pi_1(G)$ 中为零。因 $2\rho_G$ 对简单余根取值 $2$，得 $e(A)=e(B)$。取 $f$ 作用不改变标号。于是从第二节的普通核交换到命题 3.3 规定的交换，只差

$$
                   (-1)^{e(A)e(B)}=(-1)^{e(A)} .
$$

命题 3.4 的下排固定原来外积次序，因而在那里没有再次交换。若先固定 $V,V^\vee$ 的次序，再为循环把所动腿放到末位，预先作的这个交换在两边同为**修正**的 Satake 交换。它不改变上述差值。换言之，在固定次序下，几何偏 Frobenius 不额外换序，而核表达式使用一次修正的 Satake 交换和一次普通的循环交换，恰相差一次修正。

对 $T K_A\simeq K_{dA}T$ 的模约束乘以 $z_\rho=(2\rho_G)(-1)\in Z(\check G)$ 的作用，即可消去这个差。因 $z_\rho^2=1$，取逆同样。此为整套张量自同构，兼容融合。它在 $\mathrm{Loc}(\mathcal R)$ 上恒等，故不影响 P275 §二。另一种核对是保持未修正约束，则单腿绕次数 $n$ 的点得到 $(-1)^{ne(V)}h_{V,v}$。这是算术参数统一乘 $z_\rho$ 的次数扭，伴随表示不变，且 $e$ 在中央余标上为零，故 N227 的上界本身对两种选择相同。

## 四　Xue 所需的格与求和

对每个 $r\ge1$，取一处固定点的中央余标格的 $r$ 倍 $\Xi_r$，把初始丛的次数取在 $\pi_1(G)$ 中。中心为分裂环面时，中央余标在 $\pi_1(G)$ 中单射且像有限指数，乘该点次数仍然如此。每条次数轨道的商叠就是任一固定次数的原叠，理由是对离散格的变换群胚，各分支代表间的平移唯一。按伴随丛作的 Harder–Narasimhan 截断保持此识别。

[Xue §1.3.1、定理 4.2.3](https://arxiv.org/pdf/2012.12833#page=32) 的对象是**先在格商上按每次截断作 $R^j p_!$，再取归纳极限**，每个 $j$ 均成立。对任一初始次数，它给出该次数的相应对象为 ind-lisse，因为这是格商对象按次数轨道的直和项。取所有次数直和，按 [AGKRRV I 定义 1.2.6](https://arxiv.org/pdf/2010.01906v2#page=25) 得 $\mathrm{QLisse}$。[AGKRRV III 推论 2.3.3(b)、§3.2.4](https://arxiv.org/pdf/2102.07906v2#page=27) 随即给 P275 所需的局部化输入。无需先令某一次截断本身光滑。

[V. Lafforgue 注 6.1、式 (6.2)–(6.5)、命题 6.2](https://arxiv.org/pdf/1209.5352#page=74) 取空余腿，所得映射按同一 $V,V^\vee$ 顺序创生、迭代第一腿、湮灭。上述符号选择下这给 $h_{V,v}$。在源有界截断下可选较大的目标截断，所有中央平移同映射交换。对有限多个源次数，按 $\Xi_r$ 轨道求和与上述复合相容，偏 Frobenius 可改变初始次数但逐齐次块的增量固定。故每个格商的等式都由商前的算子诱导。商前空腿函数支撑仅占有限多个次数，用 $r$ 充分大可保持这些次数互异，所有求和映射联合单射。得到格商前的 (226.4)。

最后取 $G=\mathbf G_m$ 验证方向。权 $m$ 的修改是 $\mathcal L\to\mathcal L(-mx)$，经一圈偏 Frobenius 得函数

$$
                   h(\mathcal L)\longmapsto h(\mathcal L(-mv)).
$$

阿代尔上正是 $h(g)\mapsto h(g\varpi_v^m)$，同原项目 $\mathrm{work/I/sections/normalizations.tex}$ 的右平移及几何 Frobenius 一致。若用原项目的 $\deg_F$ 记号，中心扭 $z^{\deg_F}$ 的几何 Frobenius 值为 $z^{-\deg v}$。[N227 §四](N227-koszul-spherical-bound.md) 写成正号时 $z$ 参数化的是几何 Frobenius 的实施，二者相差环面取逆，等源及次数不变。

**结论。** 在 Satake 作用与 N223 的收缩输入成立时，本篇及 P275 支持 N226 的球作用识别。其适用范围是对分裂群处处未歧球环作比较，未证明全部严格 excursion 算子在该迹上逐一相等。
