# P273　复核 N227。算术叠上的单位理想和几何分支的 Levi 限制

本篇只假定 [N225](N225-balanced-trace-arithmetic-action.md)–[N226](N226-spherical-rotation-before-lattice.md) 提供所述球环作用。核查 [N227](N227-koszul-spherical-bound.md) 的余分量消失与分支计算，给两个较短的独立证明。

## 一　原典实际给出的栈条件

设 $Z=\mathrm{LS}^{\mathrm{restr}}_{D}(X_k)$，$W=Z^\sigma$，系数 $E=\overline{\mathbf Q}_\ell$。此处基曲线光滑、射影、几何连通，作用取 $q$ 次 Frobenius 的拉回。[AGKRRV I 定理 24.1.4](https://arxiv.org/pdf/2010.01906v2#page=250) **直接断言整个 $W$ 拟紧、mock-affine、局部几乎有限型且为代数叠**。同文 [§25.1.1–2](https://arxiv.org/pdf/2010.01906v2#page=260) 将拟紧性中的有限分支问题明确列为 (a)。[GLR §3.3.7](https://arxiv.org/pdf/2602.11343v2#page=39) 只复述为拟紧代数叠的无交并，此处用 AGKRRV 原定理。以下论证也可对有无限多开闭分支的情形逐支使用，条件是泛函保直和。

设 $W'\subset W$ 开闭。按 [AGKRRV I §§5.3.1、5.3.5](https://arxiv.org/pdf/2010.01906v2#page=70)，

$$
 H^0\Gamma(W',\mathcal O)=
 \Gamma({}^{\mathrm{cl}}W',\mathcal O),\qquad
 \Gamma({}^{\mathrm{cl}}W',-)\ \text{在拟凝聚层上正合}.
$$

这是全局截面函子的 $t$-正合性，允许 $\mathcal O_{W'}$ 自身有负次上同调。开闭直和分解保持这个条件。若 $g_i\in H^0\Gamma(W,\mathcal O)$ 在 $W'$ 上无公共零点，取有限子族 $g_1,\ldots,g_r$ 给开覆盖。按经典截断上的拟凝聚层有满射

$$
       \mathcal O^{\oplus r}\ \xrightarrow{(g_1,\ldots,g_r)}\ \mathcal O .
$$

取截面得到 $h_j\in H^0\Gamma(W',\mathcal O)$ 满足

$$
                       \sum_j h_jg_j=1_{W'} .                     \tag{273.1}
$$

于是对任意带此通常环作用的模及其任何子商，假如子商承受此环作用，就没有这些 $g_i$ 的联合零特征向量。每个 $g_i$ 单独换成任意正幂也一样。中心格余不变承受作用，只需格作用与该环交换。这里甚至不需要中心格平坦性或谱环上有限生成性。

若只用 N227 §一的较弱栈假设，其 Koszul 论证也成立。连续正合函子作用于有限立方体，按权重过滤后第一张表位于一行，高阶相容同伦不影响结论。通常 Laurent 多项式变量 $z_j-1$ 给平凡模的自由分解，在该处需用其中的平坦假设。故 (273.1) 是备用简化。

## 二　几何幂零方向的直接排除

设 $b$ 为算术半单椭圆 $\beta$ 的几何限制，$H=Z_D(b)$。几何像闭包是约化群的正规子群，故约化。令 $\alpha$ 为 Frobenius 在 $H$ 上的共轭。若 $H^\circ_{\mathrm{der}}\ne1$，其 Lie 代数上的 $\alpha$ 有不动向量。这里是特征零的普通代数群命题。固定保钉自同构 $\delta$，映射

$$
     (g,t)\mapsto g t\delta(g)^{-1}
$$

从连通导群乘钉住的极大环面到导群为支配态射。确对根轨道，$1-\mathrm{Ad}(t)\delta$ 在一般 $t$ 处可逆，因为轨道和是同号正根或同号负根的非零和，余下环面方向由变化 $t$ 补齐。每个 $\mathrm{Ad}(t)\delta$ 在环面方向都固定简单余根的总和。由闭性，此不动向量存在性扩展到全外分支。与 $\operatorname{Lie}Z_D(\beta)=\operatorname{Lie}Z(D)$ 及导 Lie 代数和中心交零矛盾。故 $H^\circ=T$ 是环面。

取同一几何分支上任意几何点 $c$。按 [GLR §§3.3.2–6](https://arxiv.org/pdf/2602.11343v2#page=38) 的经典截断描述，选择一次源端 Levi 分裂

$$
        s:\mathrm{Gal}^{\mathrm{red}}(X)\longrightarrow
                        \mathrm{Gal}^{\mathrm{alg}}(X).
$$

$c$ 表示为 $\rho:\mathrm{Gal}^{\mathrm{alg}}\to D$，其半单化由 $\rho s$ 给出，延拓到源群时再复合约化商。它与 $b$ 共轭。于是

$$
        Z_D(\rho)\subset Z_D(\rho s)\simeq H.
$$

这对任意代数闭系数扩张也成立。因此几何分支上每条水平伴随截面都在某个环面 Lie 代数内，没有非零幂零元。此论证省去非闭轨道及其幂零直线作极限的步骤。此处幂零锥对约化 Lie 代数取到伴随商零纤维的通常定义，中心非零向量不在其中。由 [AGKRRV I §§21.1–2](https://arxiv.org/pdf/2010.01906v2#page=224) 的奇方向描述，幂零支撑即零截面。采用 N223 的特征零泛端等价时，可在这个分支改用正则模 $\mathrm{QCoh}(Z_b)$。

## 三　算术分支无形式余项

[GLR §3.6.5，式 (3.16)](https://arxiv.org/pdf/2602.11343v2#page=42) 从几何半单子叠直接得到实施挠子被 $H$ 共轭的商。取实施 $\beta$ 作基点，记 $H_1\subset H$ 为 $(H/T)^\alpha$ 的原像。由单位分量在 $H/T$ 的扭共轭轨道开闭且稳定子是这个固定子群，所取算术子叠为

$$
         W_\beta=[T/H_1],\qquad h(t)=ht\alpha(h)^{-1}.
$$

在经典截断上这是闭子叠。理由是几何半单子叠为满的闭子叠，固定点中的基点一旦落在它上面，实施同构就在其中。这里不把导出闭嵌入当作导出点上的单态射。

[AGKRRV I §24.5.1](https://arxiv.org/pdf/2010.01906v2#page=255) 对整个 $W$ 给出完美余切和不动点切复形。[同文 §§25.2.3–4](https://arxiv.org/pdf/2010.01906v2#page=262) 对 $\mathrm{GL}_n$ 已计算纯点的形式同构。一般 $D$ 只须 $\operatorname{Ad}\beta$ 纯零。此时 $\operatorname{Lie}T=H^0(X_k,\operatorname{Ad}\beta)$，将之映入总上同调，取 $F-1$ 的同纤维再移位 $1$，余锥因 $H^1,H^2$ 的权分别为 $1,2$ 消失。$T/(1-\alpha)T$ 由 $Z(D)^\circ$ 等源覆盖，因为 $\alpha$ 在 $T$ 上有限阶且 $(T^\alpha)^\circ=Z(D)^\circ$。故这项切空间计算对 $W_\beta$ 所有几何点都成立。相对余切完美且零，经典闭嵌入遂为形式 étale 的开闭嵌入。导出纤维积逐次按截断提升给出同构到整个导出开闭部分。因此 $i|_{W_\beta}$ 经 $BH$ 分解。

再按 $H_1/T$ 取商，其作用与 $Z(D)^\circ$ 的传递平移作用交换，故为有限平移群。粗轨空间 $A_\beta$ 是环面，原点由基准实施给出。沿有限 étale 等源 $Z(D)^\circ\to A_\beta$ 有截面，稳定子恒为 $Z_D(\beta)$。对任意两条提升，对应同构层光滑满射，因为轨映射为平移的环面同态并加上有限多个分支。故得平凡化 $Z(D)^\circ\times BZ_D(\beta)$。对零或分次线的截面由线性约化稳定子取不变量，贡献至多一条分次线。中心格字符的次数满秩，给等源的平移，取平凡字纤维后每个相容点至多一维。

**结论。** N227 的末段没有发现独立缺口。可用第一节的单位理想直接排除全部余分量，第二节的 Levi 限制直接排除几何非闭点的幂零方向。仍须逐项核验 N223–226 的上游比较及所用纯性，尤其球作用的确切归一。
