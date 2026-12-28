# N225　从迹的平衡关系直接构造算术作用

本篇不预设增强迹比较定理。[GKRV 引理 4.5.4](https://arxiv.org/pdf/1908.05420#page=77) 的循环识别同刚性版本连用，而本题几何参数叠含形式方向，不能直接把 $\Gamma_!$ 换为普通 $\Gamma$。我们构造以算术固定叠的拟凝聚层范畴为源的连续泛函，并保留指定方向的循环箭头。

## 一　平衡的两个函子

令 $\mathcal Q=\mathrm{QCoh}(Z)$，$F^*=\sigma^*$ 为对称幺半自等价。设 $C$ 为可对偶的可呈示稳定 $E$-线性 DG 范畴，带连续 $\mathcal Q$ 作用 $H$ 及半线性函子 $\Phi$，即 $\Phi H_b\simeq H_{F^*b}\Phi$ 连同相容约束。令 $\mathcal A=\mathcal Q\otimes\mathcal Q$，$\mathcal Q_\Delta,\mathcal Q_\sigma$ 分别用
$a\boxtimes b\mapsto a\otimes b,\ a\boxtimes b\mapsto a\otimes F^*b$ 作右、左模。记 $\mathscr E=\operatorname{End}_{\mathrm{cont}}(C)=C^\vee\otimes C$，赋予 $\mathcal A$ 左作用

$$
               (a\boxtimes b)\cdot T=H_a T H_b .
$$

前、后合成相交换，右因子的乘法用对称性反序。定义

$$
 \begin{array}{ll}
 l:\mathcal Q_\sigma\longrightarrow\mathscr E,
       &l(v)=H_v\Phi,\\
 r:\mathcal Q_\Delta\longrightarrow\mathscr E^\vee,
       &r(u)(T)=\operatorname{Tr}_C(H_u T).
 \end{array}
$$

$l$ 是左模函子，由半线性可知。$r$ 是右模函子。确对秩一函子 $T=\lambda\boxtimes w$，即 $T(c)=\lambda(c)\otimes w$，

$$
     r(u)(H_a T H_b)
        =(\lambda H_b)(H_u H_a w)
        \simeq\lambda(H_{u\otimes a\otimes b} w).
$$

平衡约束就是 $\mathcal Q$ 的结合、交换及其在 $C$ 上的作用约束。任意长的乘积也由同一排列给出。按张量积的泛性质，这些在 $C^\vee\times C$ 上分别连续的同构及其相容同伦给整个 $\mathscr E$ 上的模约束。$\mathscr E^\vee$ 在此取连续泛函范畴，右作用是预合成。

由评价的平衡性得到连续函子

$$
 \mathfrak T_{C,\Phi}:
      \mathcal Q_\Delta\otimes_{\mathcal A}\mathcal Q_\sigma
                             \longrightarrow\mathrm{Vect},
 \qquad u\boxtimes v\longmapsto
                   \operatorname{Tr}_C(H_{u\otimes v}\Phi).        \tag{225.1}
$$

在单位上得 $\operatorname{Tr}_C(\Phi)$。将 $b$ 从图的第二坐标移到对角，所得平衡同构为

$$
 \operatorname{Tr}_C(H_u H_{F^*b}\Phi)
       \ \xrightarrow{\sim}\ \operatorname{Tr}_C(H_u\Phi H_b)
       \ \xrightarrow{\rm cyc}\ \operatorname{Tr}_C(H_b H_u\Phi).
                                                                    \tag{225.2}
$$

第一箭头用半线性约束的逆，第二箭头等于上面的右模约束。

取 [N223](N223-universal-spectral-projector.md) 的 $Z$。沿 [AGKRRV I §7.10.4](https://arxiv.org/pdf/2010.01906v2#page=96)，源范畴等于

$$
       \mathrm{QCoh}(W),\qquad W=Z^\sigma
       = Z\times_{\Delta,Z\times Z,(1,\sigma)}Z ,
$$

纤维积取导出意义，记 $i:W\to Z$。在几何基点选路径以在带框空间上实现与 $\check G$ 作用交换的 $\sigma$。所用乘积等价通于分支的无交并。其泛性质把 (225.2) 识别为固定叠上 $i^*F^*b\simeq i^*b$ 的同构。具体地，在给定 $z$ 及实施 $\sigma z\to z$ 上，第二个坐标把 $\sigma z$ 上的值运到 $z$。因此

$$
 \Gamma(W,\mathcal O)=\operatorname{End}_{\mathrm{QCoh}(W)}(\mathbf1)
              \longrightarrow\operatorname{End}\operatorname{Tr}_C(\Phi).
                                                                    \tag{225.3}
$$

取零次即通常环作用。这里只用连续泛函对自同态保复合，无须它保张量积。

## 二　收缩与平衡相容

若 $U:A\to C,\ R:C\to A$ 是 $\mathcal Q$-线性连续函子，$UR\simeq1_C$ 为模同构，且 $A$ 也可对偶，则有**整个泛函的等价**

$$
                  \mathfrak T_{C,\Phi}\simeq
                       \mathfrak T_{A,R\Phi U}.                  \tag{225.4}
$$

证明。映射 $\mathscr E_C\to\mathscr E_A,\ T\mapsto R T U$ 是 $\mathcal A$-线性的，和 $l$ 的相容就是 $R H_v=H_v R$。对右模约束，取 $T=\lambda\boxtimes w$，则

$$
     r_A(u)(R T U)=(\lambda U)(H_u Rw)
               \simeq\lambda(H_u URw)\simeq\lambda(H_u w).
$$

右端是 $r_C(u)(T)$。再代 $H_a T H_b$ 时，两个交换经 $UR\to1$ 相合，正是该箭头的模线性。故得平衡泛函的同构。这里 $R$ 无须是 $U$ 的右伴随。

若 $Z_1$ 为 $\sigma$-稳定的开闭分支，则单位的对应开闭幂等元将 $C$ 分成两份，$\Phi$ 保分解。取 $W_1=Z_1^\sigma$ 上的泛函就是对 $C_1$ 作 (225.1)。确 $H_{\mathbf1_{Z_1}}$ 在补项为零，两项的相容约束及迹各自限制。此论证可在任意给定分支及其补集的二项直和上进行。

## 三　几何正则模上的值

当 $A=\mathcal Q$ 是正则模，令 $L=R\Phi U(\mathbf1)$，则 $R\Phi U=L\otimes F^*(-)$。本节也适用于第二节逐分支限制后的正则模。断言

$$
                 \mathfrak T_{A,R\Phi U}(N)
                       \simeq\Gamma_!(W,N\otimes i^*L).
                                                                    \tag{225.5}
$$

取 [AGKRRV I 命题 7.5.4、7.6.4](https://arxiv.org/pdf/2010.01906v2#page=90) 的 $\mathcal Q$ 自对偶，余评价为 $\Delta_*\mathcal O_Z$，评价为 $\Gamma_!(Z,-)\circ\Delta^*$。$u\boxtimes v$ 处迹是

$$
     \Gamma_!\left(Z,(u\otimes v\otimes L)
                       \otimes\Delta^*(1\times\sigma)^*\Delta_*\mathcal O_Z\right)
       =\Gamma_!\left(Z,i_*(i^*(u\otimes v\otimes L))\right).
$$

最后用 $(1,\sigma)$ 同对角的导出基变。等式在 $\mathcal A$ 上平衡，因 $(a,b)$ 在对角侧限制为 $a\otimes b$，在图侧限制为 $a\otimes F^*b$。具体在余评价上把第二个作用从图换到对角就是投影公式将同一外积限制到纤维积的两种写法，二者之间的箭头为定义纤维积的同伦。在纯张量核上它把评价 $\lambda(H_bH_u w)$ 换成同一项的合成，正是 (225.2)。故在相对张量积上识别了函子及其所有平衡约束。

再证上式为 (225.5)。$i$ 是对角的基变，故可表且具备连续推前和投影公式。按 AGKRRV I 引理 7.5.5 的图证明，在这里 $i^*$ 的对偶是 $i_*$。确两份余评价在 $W\times Z$ 中满足

$$
        (i\times1)^*(\Delta_Z)_*\mathbf1_Z
                     \simeq(1\times i)_*(\Delta_W)_*\mathbf1_W ,
$$

均为图推前。两侧范畴的外积公式由同文 §§7.4、7.8–10 给出，故这正是对偶条件。把 $i^*\mathbf1_Z=\mathbf1_W$ 取对偶，得
$\Gamma_!(Z,i_*(-))=\Gamma_!(W,-)$。这一步没有把几何形式叠上的普通全局截面当连续函子。

## 四　只用闭点的一个标签

取曲线上次数 $n$ 的闭点，选几何点 $x$ 及表示 $V$，令 $b_x=\mathrm{Ev}_x(V)\in\mathcal Q$，$F^*b_x=b_{f x}$，其中 $f$ 为曲线上 $q$ 次幂态射。取一对同点标签 $V,V^\vee$，由余求值创生，再移动第一腿 $n$ 次，最后求值。每一步从 $b_{f x}$ 到 $b_x$ 用 (225.2)，其余腿 $u$ 保持不变，重复时依次取 $f^{-1}x,\ldots,f^{-n}x$。在固定叠上该态射就是

$$
 \mathbf1 \xrightarrow{\mathrm{coev}}
       i^*b_x\otimes i^*b_x^\vee
     \xrightarrow{\alpha^{(n)}\otimes1}
       i^*b_x\otimes i^*b_x^\vee
     \xrightarrow{\mathrm{ev}}\mathbf1 .
$$

这里 $\alpha^{(n)}$ 为一圈实施的乘积。故其值为普适算术局部系统在几何 Frobenius 上的 $V$ 迹。这就在 (225.3) 中给出乘该函数的作用。未假设所有迹对象有限维，亦未先识别所有点的分量。

在使用 [N223 (223.3)](N223-universal-spectral-projector.md) 和几何椭圆分支的正则模计算后，(225.4)–(225.5) 可直接替换 [P250](P250-spherical-upper-review.md) (250.2) 所需的增强迹。仍需在自守侧验证 (225.2) 给出的转动与通常的修改对应相容。此比较应在同一 Satake 对称约束和半 Tate 扭下进行，不能从底层向量空间维数推出。
