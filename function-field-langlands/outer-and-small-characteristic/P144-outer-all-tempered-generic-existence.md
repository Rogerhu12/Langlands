# P144　一般可解图好素数下的纯 Weil 泛存在与完整温泛存在

采用前文所列原链、[P093](P093-split-good-prime-generic.md) 的分裂好素数泛数、[P135](P135-quasisplit-congruence-Whittaker.md) 至 [P143](P143-full-image-prescribed-lifts.md)。令 $G/k$ 准分裂，导群单连，中心及交换商都诱导，图作用可解。任一真标准 Levi 仍有这些性质，见 [P101 §二](P101-induced-centres-all-graphs.md)。取指定 $\ell\ne p$。

**定理。** 每个有界完整温参数 $\Phi=(u,\iota)$ 的严格半单头

$$
         r_\Phi(w)=u(w)\iota({\rm diag}(|w|^{1/2},|w|^{-1/2}))
$$

至少有一个实际泛温件，泛维数一。若 $\Phi$ 椭圆，任一同头的泛件都平方可积模中心。若再有 $\iota=1$，它是超尖。本篇尚不推出泛件唯一或给定中央自扭群固定其中一件。

## 1　纯 Weil 椭圆头

先取 $\iota=1$ 且 $\Phi$ 椭圆。记 $\mathcal G=\widehat G,\ K=\mathcal G_{\rm der}$。一份 Frobenius 的充分大幂消去图、交换全部惯性像，故在 $C_{\mathcal G}(u)$ 内。其再取幂落入 $Z(\mathcal G)^{W_k,\circ}$，这是由椭圆性的维数条件和半单性得到。取相应幺正根作为未歧交换商字，先把 $u$ 扭至有限像。环面情形直接用类域论。

由 [P142](P142-large-residual-globalization.md)–[P143](P143-full-image-prescribed-lifts.md)，有一个辅助大系数素数 $r$ 和全域曲线、全域群及 $r$ 进提升 $b$，使所选地方 $v$ 严格实现给定有限像头，几何像闭含 $K$，另一处 $w$ 是图全裂的 Coxeter 类型。图商 $\Omega$ 可解，按一份循环列取拆域塔，$w$ 处全分解。由 [P140 (140.1)](P140-outer-full-generic.md) 可取该 $b$ 的实际尖点张量，在包含 $v$ 的指定有限集内各处泛维数一。由严格地方整体半单相容，其 $v$ 分量 $g_u$ 有指定头，椭圆性排除任何真 Levi 推高，故为超尖。其余不变取 $\psi$ 或全域归一资料无差，因为 $T(k)\to T_{\rm ad}(k)$ 满，全部非退化字共轭。

将 $g_u$ 经选定的复数比较视为同一光滑复表示，按 [Scholze 定理 1.2](https://arxiv.org/pdf/2501.07944#page=3) 从 excursion 到 Bernstein 中心映射在 $\mathbf Q[\sqrt p]$ 上的系数独立性，得到所给 $\ell$ 上同一严格半单头。这里选两边相容的 $\sqrt p$ 与有限局部标记的代数数嵌入，未用全域 $b$ 本身在所有系数素数有严格同伴。恢复原幺正未歧字，得纯 Weil 椭圆情形。

## 2　完整椭圆头

先说明 [P121 §一](P121-WD-fixed-generic.md) 的极阶判据在此范围成立。其非分裂输入按 [N118](N118-outer-cuspidal-support-and-walls.md) 所列原 54db/R473 (473.1) 完整 Plancherel 除子式，保留实际图作用与根空间标量。把 $d_i=\dim\operatorname{Hom}_{W_k}(|\cdot|^i,-)$ 在整个带图的外根 Lie 模计算。对每个完整温参数 $\Lambda$，由有界 Weil 模与 $SL_2$ 串分解，

$$
              (d_0-d_1)({\rm Ad}\,r_\Lambda)
                      =\dim C_{\mathcal G}(\Lambda).
$$

若一份同头泛不可约非温，由 [del Castillo–Henniart–Lomelí 定理 1.2](https://arxiv.org/pdf/2412.00229#page=4) 它是整个不可约正标准模 $i_P^G(\sigma\chi)$，$P=MN$ 真、$\sigma$ 温、$\chi$ 严格正。取 $\sigma$ 的有界完成 $\Lambda$。在外根模有

$$
 (d_1-d_0)((\operatorname{Lie}\mathcal G/\operatorname{Lie}\widehat M)
                                             \circ r_\Phi)
     =\dim C_{\widehat M}(\Lambda)-\dim C_{\mathcal G}(\Phi)>0,
$$

因为 $Z(\widehat M)^{W_k,\circ}$ 比 $Z(\mathcal G)^{W_k,\circ}$ 维数大，且 $\chi$ 在母内对伴随模平凡。正反根合模自对偶，故沿一般未歧直线这是交织复合逆标量的净极阶。正向未归一交织在该点给 Langlands 商，源不可约故同构，逐紧开层其逆正则。于是反向未归一交织在此点处处为零，与开胞腔紧支截面在幺元给固定非零积分矛盾。故同头泛件温，按 [P017 §二](P017-tempered-positive.md) 及椭圆性必离散。

在 $C_{\mathcal G}(u)^\circ$ 取包含 $\iota$ 对角的极大环面 $T$，令 $\widehat M=C_{\mathcal G}(T)$。可把 $T$ 的一般余标推到闭优势室，因 $u$ 逐点固定它，图作用固定其优势代表，故得有理标准 Levi 和值在该母 $L$ 群内的 $u$。$T$ 在母内中央，且 $u$ 在母内椭圆，由极大性。对角给真实正值未歧字 $z$ 使 $r_\Phi=uz$。按 §一 取 $M$ 的一份泛超尖 $g_u$，则 $i_M^G(g_u z)$ 的带字余不变维数一，因开胞腔遗传。取其一份泛组成，标记按归诱相容性即 $r_\Phi$，按上段是离散件。这里未用任一未证的母泛唯一性。

## 3　一般温头和边界

若 $\Phi$ 非椭圆，在 $C_{\mathcal G}(\Phi)^\circ$ 取极大环面的中央化母。相同优势室论证给有理母，且整个 $SL_2$ 在母内，$\Phi$ 在母内椭圆。用 §二 取得一份泛离散件，归一幺正诱导给同头的温组成，泛维数总和一，故存在一份所需泛件。

**素数依赖。** 本条采用的是 P140 所需分裂泛总数，仅这一输入把结论限制在 A 型任意底特征，BCD 型 $p\ne2$，$G_2,F_4,E_6,E_7$ 型 $p\ge5$，$E_8$ 型 $p\ge7$。形变所需大素数与 $p,\ell$ 可以分开。若实际使用的所有循环限制中央自扭群平凡，则已有 P132 §一 的逐个椭圆头非空及固定泛坐标。非平凡中央自扭的情形还须证明某份泛件被它们同时固定，不能由 (140.1) 对一份几何满导的全域提升直接推出，因为该提升本身没有非平凡全域中央自扭。
