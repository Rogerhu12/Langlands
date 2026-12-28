# P307　常数域形式空级上界的其余接口

核 [N243](N243-twisted-fixed-stack-and-retraction.md)、[N245](N245-strict-unramified-upper-twisted.md)、[N247](N247-weak-spherical-all-centers.md)、[N248](N248-strict-unramified-equality.md) 与 [N249](N249-elliptic-geometric-neighborhood.md)。先取 [P304](P304-nonsmooth-center-diagonal-check.md)–[P306](P306-twisted-Weil-rotation-audit.md) 的几何比较。以下给几个容易改变命题范围的核对。

## 一　带框固定叠

在几何系统的一个 $\sigma$ 稳定分支 $[R/D]$ 上取 $m=\operatorname{ord}\theta$。按 [AGKRRV I 定理 24.1.4 及 §§25.1.1–3](https://arxiv.org/pdf/2010.01906v2#page=260) 对 $\sigma^m$ 的结论，可能的几何分支只有有限多个。经典带框固定点满足

$$
      g\sigma_r(r)=r,\qquad
      c=g\theta(g)\cdots\theta^{m-1}(g).
$$

第一式迭代已给 $(r,c)\in B_m$，反向只需该式保留第一次的实施。形式仿射概形对角闭，因在通常仿射完成的满子函子上两点的相等就是在原仿射上的相等。故这是 $(B_m)_{\rm cl}\times D$ 中的闭子概形。导出计算仅在 $R\times D$ 上施第一式。余切纤维是两份连通完美余切之差的余纤维，仍连通完美，同伦拉回又保收敛和无穷小黏合，以上引文 §25.1.3 的判据仍适用。**不在导出层次添加 $m$ 次方方程**，否则在固定实施方向可能增加额外负次函数。

这给各开闭补集上有限张有限型经典仿射图。若任意多全局函数在某个补集上无公共 $E$ 点，则其经典公共零点为空。在每张仿射图上，即使方程无限，所生理想真就有极大理想，余域仍为 $E$。因此可抽出有限个不为零开集覆盖。N245 §四 的 Koszul 复形只在此后取，格基算子可同时改为 $z_j-\eta(\xi_j)$。$M$ 为 $E[\Xi]$ 上自由模，开闭分解与格平移相容，故补项平坦。这保证取格商后仍能用最左端核排除任意给定广义特征向量，无须假设它们有统一幂次。

## 二　中心扭是怎样的商

写 $H=Z_D(\beta|_P)$，$T=H^\circ$，$\alpha=\operatorname{Ad}\beta(w)$。按 [N227 §三](N227-koszul-spherical-bound.md)，椭圆性迫 $T$ 为环面且 $(T^\alpha)^\circ=Z_c$，并有 $\alpha|_T$ 阶有限。令 $C=(H/T)^\alpha$，$H_1$ 为其原像。$T$ 作用的轨空间 $A_0=T/(1-\alpha)T$ 是环面，$Z_c\to A_0$ 为等源。每个 $H_1$ 元按 $t\mapsto ht\alpha(h)^{-1}$ 作用。它在 $A_0$ 上同 $Z_c$ 平移交换，因 $Z_c$ 在 $D$ 中中央。故诱导的 $C$ 作用按有限平移，允许有核。取这些平移的像 $\overline C$，$A_\beta=A_0/\overline C$。不应将 $C$ 本身的阶直接当作等源的次数。

更具体地，

$$
 Z_c\times BZ_D(\beta)
       \longrightarrow Z_c\times_{A_\beta}[T/H_1]
 \tag{307.1}
$$

由 $z\mapsto z\in T$ 及其稳定子给出。稳定子是 $H^\alpha$，对所有 $z$ 恒定。映射

$$
 (z,h)\longmapsto (z,hz\alpha(h)^{-1})
    \quad\text{从}\quad Z_c\times H_1
                  \quad\text{到}\quad Z_c\times_{A_\beta} T
$$

光滑满射。确逐个余类固定 $h_0T$，去掉平移常数后就是 $1-\alpha:T\to(1-\alpha)T$，在特征零光滑满射，全部余类覆满目标。因此 (307.1) 是叠等价，并未要求稳定子分裂为中心与有限群的直积。纯零伴随系统给 $H^1,H^2$ 中无特征值一，切复形比较于是只剩 $H^0$，这正是 N245 §二 的实施方向。经典闭嵌入连同相对余切消失和收敛性给出导出开闭。

特别在该部分，(243.3) 的线若有非零截面，沿 (307.1) 取 $Z_D(\beta)$ 不变量后仍是一条线，移位为零。余下格方程为平移等源的纤维，在特征零约化。若指定严格空间非零，则 $R\Phi U(\mathbf1)$ 在 $BH$ 上非零，结合幂等对象 $B=RU(\mathbf1)$ 也在那里非零；闭轨道上的字由 $\chi^2=\chi$ 必为一。这是 N249–250 所需的初始点条件。

## 三　有限系数、纯性和非半单点

若连续 Galois 标记一开始只写为取值于 $\overline{\mathbf Q}_\ell$，它仍在某一有限扩张上有定义。固定忠实闭线性表示，$\overline{\mathbf Q}_\ell$ 为可数多有限扩域之并。也可由 $\mathbf Q_\ell$ 有可数稠密子域，逐个极小多项式用 Krasner 引理逼近，看出这些嵌入子域可数。各有限系数子群闭，Baire 给一个逆像有内点，因而为开子群，其指数有限。再加入有限多个陪集代表的坐标即可。仅有 Weil 标记时把这一步用于几何像，再加入 $w$ 的坐标。

N247 的紧像延拓只需忠实线性表示的一处单位谱。在有限系数域中单个 Jordan 块的全部整数次幂由整二项式系数、有界个固定分母和单位的幂组合而成，正负两向同样有界。于是该元素生成的群闭包为紧群，反元同样有界。再合并几何紧像及有限个次数代表得到相对紧像。选 $w$ 后
$\pi_1(X_0)\simeq P\rtimes\widehat{\mathbf Z}$，因为 $w$ 给出的整次幂连续延拓且回投为恒等。任一紧像的共轭关系遂按稠密性延拓。

N247 §一 的纯性论证在有限交换投影下成立。$N^\circ=(J^\circ)_{\rm der}$ 由真曲线无分歧类域论和 $J/N$ 交换得到，$Z(J^\circ)^\circ$ 模有限交与 $N$ 分离，因而在全 $J$ 共轭下逐点固定。椭圆性和有限交换投影使之平凡。至此才对任一不可约线性成分使用行列式有限的纯性定理。若候选 $\gamma$ 非完全可约，张满有限元组的失稳余标 $\lambda$ 在伴随权零分级中的 $d\lambda$ 非中央，给多余平凡组成因子。确次数一元素的极限若对中央 $\lambda$ 存在，所带中央因子 $\lambda(t)\theta(\lambda(t))^{-1}$ 在环面中有极限，必恒一。这一检验没有要求非分裂群的失稳抛物先在 $F$ 上定义。

下界按 [Liu 第 6–7 页](README.md#liu) 的逐标签输入及 [定理 4.2–3，第 24–28 页](README.md#liu) 取。后者明确允许 $U=X_0$，有给定层次上的自扭不变量限制同构。N248 的表内编号和这里的使用方向相合。这是对适用范围的检验，不是独立验证 Liu 全稿中的下界证明。

## 四　保紧的接合

[N251](N251-pointwise-compact-specialization.md) 所需的正斜率消失确可按 [Drinfeld–Gaitsgory 命题 10.4.5(a)](https://arxiv.org/pdf/1112.2402#page=61) 在正特征取依赖 $X$ 和根表示的常数。它不要求把 $2g-2$ 用于所有表示。对固定的 $M_i$ 丛，$\mathfrak n_i$ 按 $M_i$ 中心余标的正次数直和分解，因此总 $H^1$ 消失就给每个向量商所需的 $H^1$ 消失。相反提升的光滑性只在选定特殊点使用，整个仿射图仍可作收缩。

[GR §2.2.3](https://arxiv.org/pdf/2508.02237v1#page=18) 确实给特征零 étale 幂零子范畴的嵌入保紧。按 [N252 §一](N252-whole-arithmetic-elliptic-component.md) 的有限型标架判据及上段支撑界，复合 $j^+U$ 在全层范畴保紧即够，因为 $j^+$ 全忠实且连续。于是可用 [P303](P303-unit-propagation-by-completion.md) 的伴随单位传播，替换 N250 §三。形式仿射图有界项所需的准光滑呈示由 [AGKRRV I (21.1)](https://arxiv.org/pdf/2010.01906v2#page=225) 给出；再加有限个方程的幂的导出零点仍准光滑。该过程在 N248 下界或其他严格球非零输入之后使用，独立上界未用全分支等价。
