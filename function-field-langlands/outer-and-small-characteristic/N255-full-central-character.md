# N255　一般中心上的相容条件及其独立性

本篇明确 [N222](N222-general-strict-Arthur-formula.md) 中“中心相容”的检验。它用于 [N237](N237-central-descent-in-order.md) 第一节和 (237.2)。即使 $p$ 整除中心有限部分的阶，也要在整个 $Z(G)(\mathbb A)$ 上检验。仅在最大中央环面上给一份字符不足以指定该条件。

## 一　结论和取法

记 $G$ 为实际群，$Z_G=Z(G)$，$Z_G^t$ 为其中的最大环面。先取投影到 $\widehat G_{\rm ab}=\widehat{Z_G^t}$ 后一次类有限阶的严格算术标记 $b$，未要求已有自守实现。该投影由根数据上与所有根正交的余标格给出。存在确定的有限阶光滑字

$$
                \omega_b:Z_G(F)\backslash Z_G(\mathbb A)
                                      \longrightarrow E^\times,
                \qquad E=\overline{\mathbf Q}_\ell .              \tag{255.1}
$$

它在局部半单头相容的全部表示上就是中心字。规定的中心格 $\Xi_G$ 及中心字 $\omega$ 要求
$\omega_b|_{\Xi_G}=1,\ \omega_b=\omega$。若只固定格则只要求前一条件。带次数相位时按第五节处理。

按 [S021](S021-induced-kernel.md)、[S006 (22)](S006-neutral-fibre.md) 取

$$
 1\to P\to H\xrightarrow{c}G\to1,\qquad S=H_{\rm der},\quad C=Z(S),
 \quad J=(H\times D_0)/C,\quad D=Z(J),\quad Q=J/H=D_0/C ,
$$

$P,D_0,Q$ 均为诱导环面，$S$ 单连。用 $i:H\to J$、$q:J\to Q$。由 [S007 引理 7.1](S007-lifts-and-stabilizers.md) 将 $\alpha=\widehat c b$ 提到 $\beta$ 使其在 $\widehat D_0$ 上有限。这里该引理只使用上同调消障，并不要求该参数出现在实际谱中。令

$$
           \delta:\ \Gamma_F\xrightarrow{\beta}{}^LJ
                                      \longrightarrow {}^LD .
$$

用 [S008 (36)](S008-central-cancellation.md) 的全丛环面字 $\theta_\delta$，在通常页取值。规定

$$
       \omega_b(c(z))=\theta_\delta(i(z)),\qquad z\in Z(H)(\mathbb A).
                                                                  \tag{255.2}
$$


## 二　有限性和下降

首先 $Z(H)=c^{-1}(Z_G)$ 为群概形等式。两群伴随商同构，等式由取核得到。故
$1\to P\to Z(H)\to Z_G\to1$
在 fppf 层上正合。诱导核的 $H^1$ 在全域和各地方为零，几乎处处整点亦然。特别在有理点和阿代尔点上皆满。这个步骤没有使用有限中心等源在域值点满。

环面乘法 $Z(H)^t\times D_0\to D$ 是等源。确核有限，而
$Z(H)^t\to H/S$
满且核有限，因为 $Z(H)/C=H/S$，商是环面。将 $\delta$ 限制到两个因子，分别得到 $b$ 的交换投影沿 $Z(H)^t\to Z_G^t$ 的拉回，以及选取提升时的有限投影。对偶等源有一份等变反向等源使复合为整数次幂，故 $[\delta]$ 有限阶。有限阶一次类有有限值代表，直接在环面幂正合列中取升即可。

沿 $P\to Z(H)\to D$ 再限制，给 $\alpha$ 投到 $\widehat P$ 的类，由 $b$ 的定义为幺。故 (255.2) 对 $P(\mathbb A)$ 平凡。由有理点满射及环面字的自守性，对 $Z_G(F)$ 也平凡。局部点投影是开映射，几乎处处整点满，故下降字光滑。其在 $Z_G^t$ 上就是 $b$ 的交换投影的通常环面字，因 $Z(H)^t\to Z_G^t$ 的核为诱导环面 $P$。这条核断言可从乘法型群的字群正合列验证，商格 $X^*(P)$ 无挠，从而原两字群的挠子群同构。

## 三　所有选择都能消去

同一 $J$ 上两份提升共轭调齐后相差 $\widehat Q$ 值余圈，故中心环面字相差沿 $q_D:D\to Q$ 的乘字。因 $q_D i(Z(H))=1$，(255.2) 不变。

若 $H$ 固定而用了两份 $C\hookrightarrow D_{0,j}$，作共同群

$$
 J_{12}=(H\times D_{0,1}\times D_{0,2})/
            \{(c_1c_2,c_1^{-1},c_2^{-1}):c_j\in C\}.
$$

每个 $J_j$ 通过把另一坐标置一闭嵌入。商 $J_{12}/H=Q_1\times Q_2$，其中心 $D_{12}$ 为环面，确 $D_{12}$ 是 $Z(H)/C$ 被 $D_{0,1}\times D_{0,2}$ 扩张。$D_{0,1}\times D_{0,2}\to Q_1\times Q_2$ 为等源。故 S007 引理 7.1 的集合提升和有限值消障逐字适用。所取共同 $\beta_{12}$ 限制到两份 $J_j$ 均是可用的有限投影提升，并在 $Z(H)$ 上给同一个字。这里没有假定 $D_{12}$ 的所有子环面都是诱导环面。

若 $H_1,H_2$ 不同，取 $H_*=H_1\times_G H_2$。它是 $G$ 被 $P_1\times P_2$ 的中央扩张。它到 $H_j$ 的核是另一个诱导环面，导群在两边都同构于 $G_{\rm der,sc}$。确导映射是到单连半单群的中央等源。于是可用同一 $C,D_0$，把两份 $J_j$ 上的标记分别沿 $J_*\to J_j$ 拉回。二者都提升 $\alpha_*$，由第一段在 $Z(H_*)$ 相同。再用 $Z(H_*)(\mathbb A)\to Z_G(\mathbb A)$ 满射即得独立性。内扭不改变此构造中的对偶映射和中心。

## 四　与地方表及实际空间的核对

设 $\pi_v$ 在 $G(F_v)$ 上的半单头为 $(b|_{W_v})^{\rm ss}$。拉回到 $H$，按 [N005 定理 2](N005-local-restriction.md) 取一份 $J(F_v)$ 上的不可约 $\Pi_v$ 使其限制含该拉回。由 [Fargues–Scholze，定理 IX.0.5 (i)–(iii)、(v)](https://arxiv.org/pdf/2102.13459#page=319)，其半单头投到 ${}^LH$ 是指定的地方头。对齐之后与 $(\beta|_{W_v})^{\rm ss}$ 只差 $\widehat Q$ 值一次类。可用 $Q(F_v)$ 字扭到相同；在 $H$ 上限制不变。这里半单化与中央环面投影相容，因投影杀掉幺幂根基。现在只在**中心为环面**的 $J$ 上用中心相容，得到 $\Pi_v$ 在 $D(F_v)$ 上的作用是 $\theta_{\delta,v}$。限制及诱导核下降正给 (255.2)。特别没有擅自把有限非光滑中心当作环面使用局部互反。

在自守端取 $\Xi_H$ 满到 $\Xi_G$ 且在 $P$ 上有满秩核格。由 S006、S008 取 $\Xi_J=\Xi_H\Xi_0$ 及上述对 $\Xi_0$ 平凡的提升。于是

$$
                 \theta_\delta|_{\Xi_J}=1
                     \quad\Longleftrightarrow\quad
                 \omega_b|_{\Xi_G}=1 .                             \tag{255.3}
$$

这检验了 [S008 (38)](S008-central-cancellation.md) 反向使用的环面线没有额外消失条件。若 $\kappa\in\ker^1(\Gamma_F,Z(\widehat G))$，在每个地方可用中心余边界调齐 $\kappa b,b$，故二者按地方版 (255.2) 给同一字。这个论证也适用于两份参数均无实际成员时。尽管 $\theta_\delta$ 在全丛上能看出页字，(255.2) 在通常阿代尔点上的值对页字不敏感，故不替代 (237.1) 的稳定子平均。

## 五　次数扭

对一般中心按 [N068 §1](N068-outer-determinant-normalization.md) 的次数办法先剥离交换投影。具体在拆域上，各一维投影由类域论在度零紧群上只有有限像，故只余常数次数。固定全域作用，交换投影的某个次数幂在图不动单位部；取根后可用 $(Z(\widehat G)^\Delta)^\circ$ 中的一个元素除掉。确该环面到 $(\widehat G_{\rm ab}^\Delta)^\circ$ 是等源，取等变 Lie 空间不动部在特征零正合。算术连续的头取到的根仍为 $\ell$ 进单位。剩余交换投影有限阶，即回到第一节。最后把对应的 $G(\mathbb A)$ 次数字限制到中心乘回。换一份剥离仅差有限阶次数字，沿 (255.2) 的环面函子性相消。在给定 $\Xi_G$ 上是否相合仍按最终字符检验。

因此 [N222 (222.2)](N222-general-strict-Arthur-formula.md) 可将中央字的相容性完全写成 (255.1)–(255.3)。即使所问是某一个 $\pi$ 的重数，也无需先知该 $\pi$ 是否自守来判断这一条件。
