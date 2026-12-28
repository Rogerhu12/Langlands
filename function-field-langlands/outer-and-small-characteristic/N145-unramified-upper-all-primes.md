# N145　任意底特征的分裂全未歧球上界

**定理（沿原链和 N142–144 的推导）。** 沿原 R176，令 $G/F$ 为分裂连通约化群，$X/\mathbf F_q$ 为光滑射影几何连通曲线，$F=\mathbf F_q(X)$。取处处未歧、算术椭圆、交换投影有限的严格参数，$\mathscr E$ 为其完整球弱类。令 $\Xi$ 是相容的自由中心格，$K^0=\prod_v G(\mathcal O_v)$。则对任意 $p$ 及任意指定 $\ell\ne p$，

$$
       \boxed{\displaystyle
       \dim C_{\rm cusp}(G(F)\Xi\backslash G(\mathbb A)/K^0)_{\mathscr E}
                            \le |\mathscr E|.}                     \tag{145.1}
$$

这里用全丛的迹作上界。输入有特征零限制几何 Langlands、[N142](N142-specialization-compactness.md) 的专化保紧、[N143](N143-Beilinson-specialized-image.md) 的专化像 Verdier 商、[N144](N144-trace-on-specialized-image.md) 的算术迹及下文标出的谱侧事实。没有调用坏特征特殊端的整个限制几何 Langlands 等价。

## 一　几何点可能可约

令 $\beta$ 为任一处处未歧半单 Weil 系统，球值给定，$D=\check G$。先按 R176 §一 延到 Galois。的确几何像紧，一处 Frobenius 在忠实表示中的全部特征值都是 $\ell$ 进单位，其整次幂相对紧，次数子群指数有限。故 Weil 像相对紧而可延拓。Chebotarev 在忠实表示、伴随表示和交换投影上给相应的线性同构，特别 $\beta$ 椭圆且 $\mathrm{Ad}\,\beta$ 纯零。用 $b$ 记几何限制，几何像的 Zariski 闭包为正规约化子群，故 $b$ 半单。

置 $H=Z_D(b)$，$\alpha=\mathrm{Ad}\,\beta(\mathrm{Fr})|_H$，$Z_c=Z(D)^\circ$。有

$$
                    H^\circ=T\text{ 为环面},\qquad
                             T^{\alpha,\circ}=Z_c.                 \tag{145.2}
$$

若 $H^\circ$ 的导群非平凡，半单自同构 $\alpha$ 在其中保持一 Borel 对，简单协根的一个轨道和给非零不变方向，与算术椭圆性矛盾。可取半单实施元，理由同 R176 §二。环面自同构 $\alpha$ 为有限阶。

令 $Z_b$ 为 $Z=\mathrm{LS}^{\rm restr}_{D,k}$ 的该几何连通分支。由特征零等价与奇支撑，

$$
       A_b=\operatorname{IndCoh}_{\rm Nilp}(Z_b)
            =\operatorname{QCoh}(Z_b)=:\mathcal Q_b .               \tag{145.3}
$$

说明第二个等号。谱幂零奇方向在一点上是与几何局部系统交换的幂零元。闭点 $b$ 上只余零，因 $\operatorname{Lie}H$ 是环面李代数。整个分支也如此。可将非零幂零元射影化，其像为闭且对共轭稳定，若非空，必含半单化闭点 $b$。等价地，在任一约化连续几何像的抛物半单化过程中，要是有一条非零幂零直线与原像逐点交换，则该直线在射影空间有极限，仍由半单化逐点固定，且仍幂零。这里“逐点固定”包括向量上的作用为一，可用每个矩阵的 $1$-特征子空间的闭方程。几何分支按半单化区分见 [Gaitsgory–Lin–Reeves 引理 3.3.6](https://arxiv.org/pdf/2602.11343#page=38)。于是谱奇支撑的集合只有零截面，使用零截面对应 $\mathrm{QCoh}$ 的通常等式。这一论证容许 $T$ 严格大于 $Z_c$。

## 二　Verdier 商的半线性迹

将 N144 在 $Z_b$ 上限制。写 $U:\mathcal Q_b\to C_b$，$R=U^R$。它们连续且 $\mathcal Q_b$-线性，有 $UR=1$。用 $F^*$ 表示与 $\Phi$ 相应的谱自等价。置

$$
       B=RU(\mathcal O),\qquad L=R\Phi U(\mathcal O),\qquad
       L'=R\Phi^{-1}U(\mathcal O).
$$

所以 $RU=B\otimes-$，$R\Phi U=L\otimes F^*(-)$。利用 $UR=1$ 逐次复合，得

$$
 B\otimes B=B,\qquad B\otimes L=L,\qquad
                   L\otimes F^*L'=B .                             \tag{145.4}
$$

第一式为幺代数的乘法同构。

在几何闭点 $b$ 取导出纤维。若 $B_b\ne0$，则 $B_b=\overline{\mathbf Q}_\ell$。确以 $1$ 张 $B_b$ 的箭头是乘法的逆，故幺箭头的锥张 $B_b$ 为零。域上非零复形的张量保守。故由 (145.4)，$L_b$ 或为零，或为一条分次线。忘掉 $H$ 作用的函子保守且张量，故在剩余 gerbe $BH$ 上同样成立，线可带非平凡角色。此处没有断言一个无界对象仅由闭点纤维便能在整个 $Z_b$ 上判零。

对 $\iota:Z_b^F\to Z_b$，增强迹是

$$
                     \mathcal T_C|_{Z_b^F}=\iota^* L .             \tag{145.5}
$$

确把 $\Phi$ 写成 $\Phi U R$，迹的循环性将它换成正则模范畴上的 $R\Phi U$。在增强迹中这是把线性箭头 $R$ 移过一次迹，半线性留在 $\Phi$ 上。也可对所有腿同时用 N144 (144.5)，相同的循环交换与腿上通用系数相容。在正则模范畴上，半线性函子 $L\otimes F^*(-)$ 的 Hochschild 类为 $L$ 沿对角和 $F$ 的图的导出交的拉回。这由 [A1 §7.10.4、定理 7.10.6](https://arxiv.org/pdf/2010.01906v2#page=96) 的相对张量积公式立即给出。这里使用的是模范畴的迹，故随后取 $\Gamma_!$。特别没有假设特征零等价自带所需的 Frobenius 归一化。

## 三　算术分支上没有额外的导出厚化

在 $Z_b^F$ 中取含 $\beta$ 的连通分支 $W$。几何半单子叠的相应分支为

$$
                      W_0=[T/\operatorname{Ad}_\alpha H^1],
$$

其中 $H^1$ 是 $\alpha$ 保持的连通分支之并。见 [GLR §1.3.2](https://arxiv.org/pdf/2612.29494#page=21)。先取 $T$ 的扭共轭商，得 $T/(1-\alpha)T$。由 (145.2)，$Z_c\to T/(1-\alpha)T$ 是等源。余下有限分支群的作用是平移，因为它与 $Z_c$ 的传递平移作用交换。特别 $W_0$ 中的几何点都由 $\beta$ 的中心次数扭给出。

断言 $W_0=W$，包括导出结构。按 [A1 §24.5.1](https://arxiv.org/pdf/2010.01906v2#page=255)，在 $\beta$ 的切复形为

$$
    \operatorname{Fib}\left(
       R\Gamma(X_k,\operatorname{Ad}\beta)
          \xrightarrow{\mathrm{Fr}-1}R\Gamma(X_k,\operatorname{Ad}\beta)
                       \right)[1] .
$$

由纯性，$H^1,H^2$ 的特征值无一为一，参照 [A1 §§25.4.3–6](https://arxiv.org/pdf/2010.01906v2#page=266)。故只剩 $H^0=\operatorname{Lie}T$ 的同一纤维，正是 $W_0$ 的切复形，且由自然包含诱导。中心扭不改此计算。几何半单子叠的经典闭嵌入见 [Gaitsgory–Lin–Reeves §3.3.3](https://arxiv.org/pdf/2602.11343#page=38)，加 Weil 结构后仍为经典闭嵌入。两端是局部几乎有限型、余切复形完美的算术叠。因此此闭嵌入在每一点均形式 étale，从而也为开嵌入。具体可拉到光滑仿射图，由相对余切复形各几何纤维为零及 Nakayama 得其消失，由无穷小提升判据得同构到开闭部分。由连通性得断言。

于是 $\iota|_W$ 经 $BH$ 分解。N144 的迹在 $W$ 上由 (145.5) 给零或一条带作用的分次线。取整体截面时因 $H^1$ 线性约化且 $T$ 仿射，$\Gamma_!=\Gamma$，取不变正合。其粗商为环面挠子 $A_0$。在 $A_0$ 上推下此线或为零，或为可逆模差一个移位。确 $Z_c$ 的中心次数扭给有限 étale 覆盖 $Z_c\to A_0$。沿此覆盖拉回，$W$ 即 $Z_c\times B Z_D(\beta)$，因中心扭提供截面并恒等识别稳定子，各扭轨均闭。等价地，$H^1$ 在上述粗商的一条几何纤维上传递，核稳定子为 $Z_D(\beta)$。取稳定子不变即得结论，沿平坦覆盖下降。因 (144.1) 集中在次数零，有非零整体截面时移位也为零。

## 四　取中心格及弱类

沿原 R176 §一–二 与 [GLR §2.4](https://arxiv.org/pdf/2612.29494)，算术粗环对任一单处球代数有限，整个紧支函数空间的球作用由 N144 通过此环。每个给定球系统上方至多有 $|\mathscr E|$ 个极大点。按 §一，每个都可使用 §三。中心格 $\Xi$ 的基在闭点扭 $z^{\deg}$ 上乘以相应中心次数角色。这些角色在 $Z_c$ 上生成有限指数子格，故

$$
                    A_0\longrightarrow
                           \operatorname{Hom}(\Xi,\mathbf G_m)
$$

是平移后的等源，在系数特征零有限 étale。于是各点处的模格商长度至多一。中心平移均是球代数的元素。

对紧支函数先取普通 $\Xi$-余不变，得中心模格后的紧支函数。按球系统局部化后是有限半局部环上的模，各极大点局部长度之和给上界。再取指定页的尖点球函数子空间即得 (145.1)。整个推导没有在取余不变后要求尖点函子正合。

**推论。** 分裂经典群的逐严格全泛下界已由 [P083](P083-classical-generic-lower-bound.md) 给出。$G_2,\ p=3$ 的下界见 [N141](N141-principal-coadjoint-integral.md)。在这些范围，(145.1) 可替换 [P092](P092-split-classical-wild-generic.md) 与 [P093](P093-split-good-prime-generic.md) 中的全未歧球上界。其余坏素数的例外型还需解决下界。本篇的上界本身无需泛实现。
