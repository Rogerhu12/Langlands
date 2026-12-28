# N245　常数域外型空级的逐严格上界

取 [N243](N243-twisted-fixed-stack-and-retraction.md) 的几何输入和 [N244](N244-twisted-excursion-before-center.md) 的算子比较。记 $Z_c=(Z(D)^\theta)^\circ$，$\Xi$ 为 (244.1) 后所取的格。

**命题。** 设 $\beta:W(X_0)\to L$ 为连续的算术 Weil 参数，投影为指定的常数作用，像的 Zariski 闭包约化，

$$
                 Z_D(\beta)^\circ=Z_c,\qquad
                    \operatorname{Ad}\beta\ \text{纯零}.
$$

给定 $\Xi$ 上的特征 $\eta:\Xi\to E^\times$。在
$M_\eta=M\otimes_{E[\Xi]}E_\eta$
上，(244.4) 的全部算子在 $\beta$ 所指定的联合广义特征空间的维数至多一。这一维若存在则所有这些算子均以所指定的标量作用。不相容于 $\eta$ 时空间为零。特别对算术 Galois 参数与相容中心格，尖点严格 excursion 广义特征空间有同一上界。对 $p$ 和外作用阶之间没有互素假设。

## 一　有限元组同时检测非半单点

取 $L$ 的忠实闭线性表示 $J$，选择 $u_1,\ldots,u_r$ 使 $J(\beta(u_j))$ 张成 $J(\beta(W(X_0)))$ 的线性包，再加一次生成元 $w$ 亦可。记这一元组的像为 $b$。它有两个性质。

1. $b$ 的同时 $D$ 共轭轨闭。确元组所生群与全像在 $J$ 上有同样的不变子空间，故表示完全可约。元组所生群的闭包亦约化，因其幺幂根基在每个简单分量上有非零不动向量，正规性使之作用平凡，而 $J$ 忠实。应用 [V. Lafforgue 引理 11.9](https://arxiv.org/pdf/1209.5352#page=144)。给元组再添任何有限个元素的像，论证不变。
2. $Z_D(b)=Z_D(\beta)$，因为交换关系在 $J$ 中为线性方程。其轨维数为 $\dim D-\dim Z_c$，在整个 $L^r$ 上最大，因为 $Z_c$ 在 $L$ 中为中央。添腿后亦然。

令 $\gamma$ 是任一 $W(E)$ 点，不预设半单。若它和 $\beta$ 在所有 (244.4) 上等值，则对上述元组及每个添一腿的元组，所有同时共轭不变量相同。确由不变量 $h$ 作双不变量

$$
                  (g_0,\ldots,g_s)\longmapsto
                  h(g_0^{-1}g_1,\ldots,g_0^{-1}g_s)
$$

并令第零字为一。每个正则双不变量由有限平移张成的表示写成矩阵系数，再对左右两份 $\Delta D$ 作 Reynolds 投影即得所需的 $x,\xi$。这一步同 [Liu 第 103 页](README.md#liu)。

故 $\gamma$ 的相应元组轨闭包包含指定的闭轨。轨的边界只有较小维数的轨，由最大维数知两轨相同。先用一个共轭使 $\gamma$ 在初始元组上等于 $b$。此后对任意 $u$，匹配添腿元组的元素必在 $Z_D(b)$ 中，它也固定 $\beta(u)$。故 $\gamma(u)=\beta(u)$。这样只需初始元组及逐次增加的一条腿，无须同时选择无限多个共轭元，也不需先把 $\gamma$ 延拓至 Galois 群。

## 二　中心扭组成的开闭部分

记 $b_0=\beta|_P,\ H=Z_D(b_0)$，$\alpha$ 为 $\beta(w)$ 在 $H$ 上的共轭。因几何像的闭包为算术闭包的正规代数子群，故约化。于是 $H$ 也约化，且

$$
               H^\circ=T\text{ 为环面},\qquad
                 (T^\alpha)^\circ=Z_c.                          \tag{245.1}
$$

确若 $H^\circ$ 的导部非平凡，$\alpha$ 在导部 Lie 代数中有非零不动向量，见 [N227 §三](N227-koszul-spherical-bound.md) 的保钉扭证明。它不能落在 $\operatorname{Lie}Z_c$，因 $Z_c$ 中心化 $H$。后式即椭圆性。$\alpha|_T$ 阶有限，因 $\beta(w)^m$ 在 $D$ 中正规化 $T$，而环面正规化子除以中心化群有限。

设 $Z_1$ 为 $b_0$ 所在的几何分支，故稳定于 $\sigma$。唯一闭半单轨道为 $BH$。由 (245.1) 及 [N227 §三](N227-koszul-spherical-bound.md) 的射影化论证，几何分支的幂零奇方向全为零。用于收缩的特征零泛端分支遂为 $\mathrm{QCoh}(Z_1)$ 正则模。取

$$
       H_1/T=(H/T)^\alpha,\qquad
       W_\beta=[T/\operatorname{Ad}_\alpha H_1],
       \qquad h:t\longmapsto ht\alpha(h)^{-1}.
$$

从 $BH$ 的固定叠到 $W$ 的自然态射在经典截断上是闭嵌入，因底点在满闭子叠的条件是闭的，实施不增加条件。在 $BH$ 的固定叠中，上式是包含指定实施的开闭部分，故经典上仍闭。先按 $T$ 取商得粗空间 $T/(1-\alpha)T$，由有限阶给出的有理直和分解，$Z_c$ 到此为等源。剩余有限群同传递的 $Z_c$ 平移交换，故只按平移作用。于是最终粗空间 $A_\beta$ 是环面挠子，点全为 $z^{\deg}\beta$，其中 $z\in Z_c$。

在任意这些点上，固定叠的切复形映射为

$$
 \operatorname{fib}\big(\alpha-1:\operatorname{Lie}T\to\operatorname{Lie}T\big)[1]
 \longrightarrow
 \operatorname{fib}\big(F_\beta-1:R\Gamma(X,\operatorname{Ad}b_0)
                          \to R\Gamma(X,\operatorname{Ad}b_0)\big)[1].
$$

此处 $F_\beta$ 包含 $d\theta$，按 (243.2) 再取 $\operatorname{Ad}(g)$，即伴随 Weil 系统的几何 Frobenius。两端在未移位的 $H^0(X,-)$ 上相同，$H^1,H^2$ 由纯性和权定理没有特征值一。中心扭不变伴随系数。故该映射为等价。由 [N243 §二](N243-twisted-fixed-stack-and-retraction.md) 的代数性及完美余切，得到相对余切为零。经典有限型闭嵌入是 étale 的，逐阶无穷小提升又给导出开闭。因此 $W_\beta$ 是 $W$ 的光滑开闭部分，且 $i:W_\beta\to Z_1$ 经过 $BH$ 分解。

## 三　单位自同态的作用和秩

在 $W_\beta$ 上用 (243.3)。$i^*\mathcal L_1$ 为零或由 $BH$ 拉回的一条分次表示线。以 $Z_c\to A_\beta$ 的有限 étale 覆盖作基变，叠成为 $Z_c\times BZ_D(\beta)$。因为有显式中心扭截面，稳定子恒定，几何粗纤维为单一光滑齐性轨。稳定子在特征零为线性约化群，故取不变量正合。由此该开闭部分上的 $M$ 为零或 $A_\beta$ 上一条线丛的截面，非零时移位为零，因 $A_\beta$ 仿射且 (244.3) 集中在零次。这里全体 (244.4) 是作用在这条线上的通常函数乘法。

若 $\xi_0\in\Xi$ 由各处的 $\lambda_v\in X_*(Z_G)^{a^{\deg v}}$ 给出，按 N244 §四，其在 $z^{\deg}\beta$ 上的值为固定非零常数乘

$$
                   \prod_v\lambda_v(z)^{\deg v}.                  \tag{245.2}
$$

这里对 $z\in Z_c$ 只取限制。几何次数对应于
$\sum_v\sum_{j=0}^{\deg v-1}a^j\lambda_v$，限制后正是 (245.2) 的指数。该格在 $X^*(Z_c)$ 中满秩。确余标有理化后有

$$
   X_*(Z_G)_{\mathbf Q}\simeq\Lambda_{\mathbf Q}
          \simeq X^*(Z(D))_{\mathbf Q},
       \qquad (\Lambda_{\mathbf Q})^a
             \simeq (\Lambda_{\mathbf Q})_a
             \simeq X^*(Z_c)_{\mathbf Q}.
$$

不变到余不变在有理系数下同构。于是 $A_\beta\to\operatorname{Hom}(\Xi,\mathbf G_m)$ 是平移后的等源。特征零下取 $\eta$ 的纤维为有限约化集，$M_\eta$ 的该直和项在每点至多一维。由第一节，符合全部严格测试的点至多一个。

## 四　排除算术补集

在其余开闭部分，所有 (244.4) 减去 $\beta$ 处值的方程没有公共几何点。确在有限型仿射图上，任一非空闭交集都有闭点，和第一节矛盾。故拟紧性给出有限个方程已足够。$M$ 在 $E[\Xi]$ 上自由，因为 $\Xi$ 自由平移次数。开闭分解同所有中心平移相容，补项仍平坦。按 [N227 §一](N227-koszul-spherical-bound.md) 的有限 Koszul 复形论证，将格基的 $z_j-1$ 换成 $z_j-\eta(\xi_j)$ 即排除补集上任何联合广义特征向量。命题得证。

若 $X_0$ 亏格为零，则几何像平凡，(245.1) 迫 $D$ 为环面。该情形可单独用环面对应及有理丛的群代数计算。具体 $X_0\simeq\mathbf P^1$，$G_0$ 环面，每个有理丛由 $X_*(G)^a$ 中的次数唯一确定，因几何上由次数分类且 Lang 定理给唯一下降。在固定有理点的全部余标平移给该格的正则表示，模格后各联合特征至多一维。扭共轭粗空间 $D/(1-\theta)D$ 的字格恰为 $X_*(G)^a$，故也给逐严格式。

**逻辑范围。** 这是在 N223–226、P277–279 所列几何输入上导出的空级上界。它对常数型群允许任意形式阶与 $p$ 的交叉，仍须中心为环面。一般中心及任意分歧群在 [N222](N222-general-strict-Arthur-formula.md) 中走辅助群、全域化与下降。这里没有把该下降隐藏在上界内，也未由上界推出严格参数一定出现。
