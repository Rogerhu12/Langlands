# P304　中心格不饱和时再验对角比较

复核 [N246](N246-diagonal-for-all-centers.md)。[P279](P279-integral-diagonal-audit.md) 中心为环面的校验之外，此处须单独检验大胞腔、拟分裂的商呈示和不分离的根覆盖。分裂 $G/W(k)$ 的底不变，$\ell\ne p$，系数 $\overline{\mathbf Q}_\ell$。**未找到反例。** 下面给一个把边界的有限系数一起提升到标准幂覆盖的核验，不要求先有 $T_{\rm ad}\to T$ 的整截面。

## 一　不可从伴随环面中逐因子开根

[Nath 定理 2.1.4、命题 2.2.1–2、推论 2.2.4](https://ayan7744.github.io/assets/preprints/group-compactification.pdf#page=7) 的整群是分裂连通约化群，未要求中心光滑，开浸入是整概形的结论，对每个正则优势整权都给同一大胞腔。特别 $V^\circ$ 上群概形稳定子的交可用**整权格**，正则优势整权的差恰好生成此格。若只用根格权，$\operatorname{SL}_2$ 的外部缩放就在特征二留下 $\mu_2$。

取 $I\subset\Delta$，在 $M=M_I$ 的伴随环面上以 $\bar b=(b_i)_{i\in I}$ 作内自同构。按 [P245](P245-integral-Vinberg-diagonal.md) 的记号，在 $A_I$ 上有

$$
 s(b)v=\operatorname{Ad}_{\bar b^{-1}}(v)s(b).
$$

等式可由 $M\times A_I$ 的稠密可逆部延拓，因两边是整态射，源在 $W(k)$ 上平坦且泛纤维整。由此若
$
 \bar m\bar b^{-1}=\bar u\, t_0\,\bar v
$
有 N246 §一 的分解，则

$$
 h=u^{-1}m\operatorname{Ad}_{\bar b^{-1}}(v^{-1}),\qquad
 \bar h=t_0\bar b,\qquad u h s(b)v=m s(b).
$$

这里 $h$ 是实际的 $M(L)$ 元。$T$ 是 $M$ 中伴随环面的概形逆像，可由 $T\to T_{M,\mathrm{ad}}$ 的 fppf 满性及核 $Z_M\subset T$ 消去。故反优势赋值不等式已在 $T(L)$ 上成立。分解中整伴随因子的处理只用两边幺根的同构提升，因为模极大理想可先用 $M$ 的点把该因子移入大胞腔，再把中间的整环面元共轭搬至靠近 $t_0$ 的一侧。不要求剩余域完美。

## 二　商叠上的标架和幂映射

保留源丛 $E_1$ 及 $b$ 后，靶丛连同 $s(b)$ 所指定的扭同构构成可缩群胚。此构造自然地把外部 $T$ 作用化为 $T\to T_{\rm ad}$ 平移。给定平凡中心标架
$d:Y\to Y\times BZ_G$
沿 $Y\times T_{\rm ad}$ 的拉回为 $1_Y\times\pi$，因为一个同平凡标架相容的提升正是 $\pi(t)=b$ 的解。故从这个正方形得到的是 $\pi_!$，并未把 $d$ 当光滑图。商图来自 $T$ 挠子，仍光滑。

对开部 $\pi_!$ 作 Smith 分解，忘去正维核后是有限幂映射。前者给 $\Gamma_c(\mathbf G_m^{\dim Z_G},\mathbf1)$，用 $\mathbf P^1$ 的两个截面和定位三角证常复形的标准专化。后者真推前同专化交换，所以开部的**标准箭头**成立。作极端检验，取 $G=\operatorname{SL}_2$ 与 $p=2$。按 [Nath 例 2.2.5](https://ayan7744.github.io/assets/preprints/group-compactification.pdf#page=10)，$V=\operatorname{Mat}_2,\ a=\det,\ s(b)=\operatorname{diag}(1,b)$ 且 $\pi(x)=x^2$。泛端两条 Kummer 线中符号线的专化在整个目标环面上为零。确平方推前的专化是一维，常线的专化已为一维。先把符号线限制在 $b=1$ 再专化却得到一维。后一顺序不能用于对角比较。

## 三　把所有边界有限系数一起拉开

设 $r=|\Delta|$。在几何泛端，取正整数 $D$ 消去 Smith 有限核。有限幂推前的全部特征通过

$$
   [D]:\mathbf G_m^r\longrightarrow\mathbf G_m^r
$$

平凡化，因在任意 Smith 基下 $[D]$ 都逐坐标乘 $D$。故 $\pi_!\mathbf1$ 是 $[D]_!\mathbf1$ 与一个有界有限维常复形之积的直和项。这里在特征零系数上取项，$p\mid D$ 与 $\ell\mid D$ 都允许。逐坐标幂在**原来简单根基**下延拓到有限映射 $[D]:A\to A$，不必将带负指数的 Smith 换基延拓到 $A$。

在 [P247 §三](P247-affine-attracting-chart.md) 的仿射图 $W$ 上取有限映射

$$
    r_D:\widetilde W=W\times_{A,[D]} A\longrightarrow W,\qquad
                t_i^D=b_i.
$$

令 $J\subset\widetilde W$ 为各个 $t_i\ne0$ 的交。泛端 (246.2) 在 $W$ 上是 $r_{D,!}j_{J,!}\mathbf1$ 张量同一常复形的直和项，由紧支基变及两种延零都在开部外消失可知。

把 (247.2) 的缩放参数换为 $z^D$，给 $t_i$ 权 $2\langle\alpha_i,\nu\rangle$，定义 $\widetilde W$ 上的非负分次。设 $Z\subset W$ 为原零作用像，则 $r_D^{-1} Z$ 的全部几何点都在新零作用像上。确正权的 $t_i$ 在这些点必为零，零权的 $t_i$ 固定。若 $I\ne\Delta$，新零作用像不交 $J$，故 $j_{J,!}\mathbf1$ 在该像上消失且对缩放等变。由 [P247 (247.3)](P247-affine-attracting-chart.md) 其泛端专化也在那里消失。有限真基变以及直和项给出 (246.2) 在 $Z_k$ 上的结论。这里未在特殊端使用根群自由性，也未用 $\pi_!$ 在特殊端局部常秩。

因此由 [P279 §§二、三](P279-integral-diagonal-audit.md) 在 $A$ 上的共同邻域，比较从收缩点传至原退化点，再由光滑下降及真基变给出 (246.1)。该判断针对普通丛对角，并未把根覆盖特征线的专化与非光滑映射的逐茎拉回交换。
