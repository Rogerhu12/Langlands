# P130　扭 Euler 与弱 Jacquet 在非交换模型中的精确读数

沿 [P129](P129-WD-nonabelian-model.md) 的假设及真实模型，取 $T$ 为环面、$J_\delta^d=1$，令

$$
     E=X_*(T)\otimes\mathbf C,\qquad
            h(s\delta)=|\det(1-s\delta\mid E)|.
$$

对每一份 $\delta$ 不动 $\rho\in{\rm Irr}S$，在 $H_\rho\otimes V_\rho$ 上将 $J_\delta$ 写为 $D_\rho\otimes A_\rho$，使 $D_\rho$ 酉且 $D_\rho^d=1$，故 $A_\rho^d=1$。在平凡表示处取 $D_{\bf1}=1$。写 $\Theta_\rho$ 为 $A_\rho$ 的扭特征标。则对应

$$
        \Theta_\rho\longmapsto
                f_\rho(s\delta)=\overline{{\rm tr}(\rho(s)D_\rho)}
                                                                    \tag{130.1}
$$

给出整份扭虚行表到陪集上 $S$ 共轭类函数的同构。以 $e_\theta$ 为第一变量共轭线性的扭椭圆配对，$W_\theta$ 为扭泛读数，则

$$
 \begin{split}
        e_\theta(F,F')&=|S|^{-1}
                \sum_{s\in S} h(s\delta)\overline{f(s\delta)} f'(s\delta),\\
        W_\theta(F)&=|S|^{-1}\sum_{s\in S} f(s\delta).
 \end{split}                                                       \tag{130.2}
$$

且若 $r_Q^{\,w}F=0$ 对每个真标准抛物成立，则

$$
                         f(s\delta)=0\qquad (h(s\delta)=0).        \tag{130.3}
$$

不假定普通整 Jacquet 消失。

## 1　弱部半单及母扩张

所有 Ext 固定 $G(L)$ 的环境中央字 $\omega$。对于 $M(L)$ 上用到的两份幺正离散件 $\sigma,\sigma'$，有

$$
  \operatorname{Ext}_{M,\omega}^i(\sigma,\sigma')
              =\operatorname{Hom}_M(\sigma,\sigma')\otimes\bigwedge^i E.
                                                                    \tag{130.4}
$$

先按 $Z(M)$ 的紧部分分字。在次数格模环境中央格的有限指数自由补格上用 [P008 §§二三](P008-pseudocoefficients.md) 的外代数分解，固定全部母中央字后的离散件高次 Ext 为零。不同完整母中央字由某一中央元分开。于是得到 (130.4)，补格的对偶切空间经未歧字识别为 $E$。Yoneda 乘法为外积，一次类即沿一阶未歧字扭动的扩张，这在 Laurent 环 Koszul 复形上直接验证。有限商取不动与上述运算相容。

本模型中对任一中间 Levi $Y$，$r_Q^w I$ 为半单。给出原 R254 §一 的适用理由。在 $i_P^G\sigma$ 的几何引理中，若出现母内真 Jacquet，则沿 $Y$ 相应严格收缩中央方向取平方可积判据，该胞腔全无幺正指数。确把这个方向沿胞腔 Weyl 代表搬回，按交抛物定位，母内未被 $Y$ 包住的根方向严格收缩，归一几何引理保留相应中心指数。故弱部只有将整个 $M$ 搬进 $Y$ 的胞腔，分次均为搬运的平方可积件的幺正归诱。

固定一个所见的母支撑在 $Y$ 内的轨。以 $W_G(\sigma),W_Y(\sigma')$ 表高、母实际相对支撑稳定子，用任选的一份搬运对齐。该轨的胞腔数为 $|W_G(\sigma)|/|W_Y(\sigma')|$，因温支撑唯一性恰辨认对应的双陪集。记 $m_\beta$ 为 $Y$ 中该支撑的幺正诱导中不可约 $\beta$ 的重数。其弱 Jacquet 总重数故为 $m_\beta|W_G(\sigma)|/|W_Y(\sigma')|$。第一伴随给出的到 $\beta$ 的 Hom 维数至多为此数。按 $m_\beta$ 加权求和，Hom 一侧由诱导传递为 $|W_G(\sigma)|$，上界一侧因 $\sum m_\beta^2=|W_Y(\sigma')|$ 也是此数。两处都用 P129 的无零墙交织维数。故所有 Hom 取满，弱部为半单。对 $I$ 及其直和因子均成立，因而弱部中的普通重数就是第一伴随给的维数。

## 2　带域作用的交织扩张

将 $e\in\bigwedge^i E$ 的母自扩张在 (129.1) 各项上同时归诱，记为 $i(e)$。有线性同构

$$
 \begin{split}
       \bigwedge^i E\otimes\mathbf C[S]&\longrightarrow
                             \operatorname{Ext}_{G,\omega}^i(I,I),\\
                       e\otimes[s]&\longmapsto i(e)J_s .
 \end{split}                                                       \tag{130.5}
$$

确第一伴随把右边化为从 $r_P I$ 到
$\bigoplus H_\alpha\otimes\sigma_\alpha$ 的母 Ext。非弱部由中心分开，对弱部用 §一 的半单性和 (130.4)。经伴随 $i(e)J_s$ 正是一次普通伴随映射后复合母扩张 $e$，因为伴随对诱导靶自然，故由 (129.2) 得同构。

并且 $J_\gamma i(e)J_\gamma^{-1}=i(\gamma e)$，$\gamma\in{\cal S}$，左端包含相应域搬运。一次类沿未歧形变用 P129 §二 的秩一正则性把标准交织延到双数点，归一化因子用原点的常标量即可。该同构在子、商均给同一个 $J_\gamma$，参数按 $\gamma$ 作用。高次由外积得到。于是 (130.5) 中右 $S$ 只作用在群代数右端，左 $S$ 同时作用外幂及群代数左端，$\delta$ 按外幂作用与群代数共轭对角作用。

将群代数写成 $\bigoplus_\rho H_\rho\otimes H_\rho^\vee$。在 (130.5) 分别读来源 $\rho$、靶 $\rho'$，得到带域作用的同构

$$
         \operatorname{Ext}_{G,\omega}^i(V_\rho,V_{\rho'})
                    \simeq \operatorname{Hom}_S
                          (H_{\rho'},\bigwedge^i E\otimes H_\rho).
$$

域在右边用 $D_{\rho'}^{-1}$ 预合成、以 $\bigwedge^i\delta\otimes D_\rho$ 后合成。按 $S$ 平均得其迹

$$
      |S|^{-1}\sum_{s\in S}
         {\rm tr}(s\delta\mid\bigwedge^i E)
               {\rm tr}(\rho(s)D_\rho)
                   \overline{{\rm tr}(\rho'(s)D_{\rho'})}.
$$

取交错和，实正交作用给 $\det(1-s\delta)=h(s\delta)\ge0$，由 [P099](P099-cyclic-twisted-euler.md) 得 (130.2) 第一式。陪集函数中各 (130.1) 为通常概率内积的正交规范基，可在矩阵系数分解中逐块作扭共轭不动，恰留 $\operatorname{Hom}_S(\rho,{}^\delta\rho)$ 这一维或零维空间。普通扭迹独立由共同层矩阵单位。泛读数只在 $\rho={\bf1}$ 为一，由 P129 的泛归一化，故为 (130.2) 第二式。

## 3　消去所有非椭圆频率

若 $h(s\delta)=0$，取非零有理 $v\in X_*(T)_{\mathbf Q}$ 被 $s\delta$ 固定。用 P129 §四 的真母 $Y$、抛物 $Q$ 及 $S_v$。该抛物可取在 $k$ 上定义，故假设适用。$s\delta$ 在 $I_Y$ 上实施 $\theta$。对 $s\delta$ 不动的 $\eta\in{\rm Irr}S_v$ 将其在相应项上写成 $D_\eta^Y\otimes B_\eta$，取 $D_\eta^Y$ 酉。这里仅需要 $s\delta$ 正规化 $S_v$。

对域不动的 $\rho$，记

$$
  L_{\eta,\rho}=\operatorname{Hom}_{S_v}(H_\eta,H_\rho),\qquad
           T_{\eta,\rho}(\ell)=
                    \rho(s)D_\rho\,\ell\,(D_\eta^Y)^{-1}.
$$

P129 §四 的实际归诱分解给

$$
    \operatorname{Hom}_G(V_\rho,i_Q^G V_\eta^Y)=L_{\eta,\rho},
$$

在左边以 $A_\rho^{-1}$ 预合成、以诱上 $B_\eta$ 后合成恰为右边 $T_{\eta,\rho}$。第一伴随与域实施相容。故在 $r_Q^w V_\rho$ 中 $V_\eta^Y$ 的重数空间为 $L_{\eta,\rho}^\vee$，实施者为 $T_{\eta,\rho}^{\vee}$，由 §一 弱半单性知没有额外组成。于是 $F=\sum b_\rho\Theta_\rho$ 的弱扭 Jacquet 在 $B_\eta$ 坐标为

$$
                   \sum_\rho b_\rho
                              \overline{{\rm tr}(T_{\eta,\rho})}.
$$

该数为零，因为 $r_Q^w F=0$ 且实际扭迹独立。$B_\eta$ 的周期若只差非零标量，可同步调实施者和坐标，不改消失结论。以 $\overline{{\rm tr}(D_\eta^Y)}$ 乘此式并对 $\eta$ 求和。非不动块本来贡献零，故按 $H_\rho|_{S_v}$ 的分解恰得 (130.3)。

**后果。** 扭椭圆限制空间的维数为 $S\delta$ 的椭圆 $S$ 共轭类数。对于 [P122](P122-WD-cyclic-weak-Jacquet.md) 从下域椭圆完整标记来的每一行，(130.3) 成立，故 (130.2) 的泛泛函可在椭圆集上按同一概率量读取。这正是 [P097](P097-cyclic-reciprocal-identity.md) 的带权模型。
