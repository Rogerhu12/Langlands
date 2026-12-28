# P245　整 Vinberg 模型上丛对角的相对紧化

为 [P244](P244-specialization-transpose.md) §一 的第三条补底特征。原 [GR §§6.4–5](https://arxiv.org/pdf/2508.02237v1#page=49) 用 [Schieder](https://arxiv.org/pdf/1607.00586#page=8) 的局部模型。Schieder §2.1.1 为简化假定导群单连通，且在域上陈述。下面用整模型重证所需的相对紧化，保留中心的非光滑有限部分。本文和下两篇共用以下记号。

令 $S=\operatorname{Spec}W(k)$，$k=\overline{\mathbf F}_q$，$X/S$ 光滑射影几何连通曲线，$G/S$ 是有分裂钉扎的连通约化群。记 $Y=\operatorname{Bun}_G(X/S)$，$T$ 为钉扎环面，$\Delta$ 为简单根，$A=\mathbb A_S^\Delta$，$A^\times=T_{\rm ad}$。

## 一　整幺半群及其大胞腔

用 [Nath，定理 2.1.4、命题 2.2.1–2、推论 2.2.4](https://ayan7744.github.io/assets/preprints/group-compactification.pdf#page=7) 的整 Vinberg 半群 $a:V\to A$。它是仿射平坦有限表示，单位部分

$$
      G^+=(T\times G)/\{(z,z^{-1}):z\in Z_G\}
               =a^{-1}(A^\times).
$$

作用记为 $(c,h_2,h_1)[t,g]=[ct,h_2gh_1^{-1}]$。截面 $s:A\to V$ 在可逆部分是 $\bar t\mapsto[t,t^{-1}]$。下式是开浸入，

$$
       U^-\times T\times A\times U^+\longrightarrow V,\qquad
        (u,h,b,w)\longmapsto uh s(b) w .
 \tag{245.1}
$$

其 $G\times G$ 饱和为 $V^\circ$，在 $A$ 上光滑。更具体地，对任一正则优势权 $\lambda\in X^*(T)$，(245.1) 的像由 $F_\lambda=e^\lambda\otimes\Delta_\lambda\ne0$ 定义，其中 $\Delta_\lambda$ 是主小行列式。每个 $F_\lambda$ 对外部 $T$ 为权 $\lambda$。正则优势权生成整个 $X^*(T)$，因为任一权加上充分高倍的 $2\rho$ 后正则优势。因此外部 $T$ 在 $V^\circ$ 上按群概形意义自由。根集为空时直接用全部权。

若 $I$ 为 $b_i\ne0$ 的指标集，记 $M=M_I,\ P=P_I,\ P^-=P_I^-$。由单位部分上的计算再取整延拓，对正根 $\gamma$ 有

$$
 x_\gamma(r)s(b)=s(b)x_\gamma(b^\gamma r),\qquad
 s(b)x_{-\gamma}(r)=x_{-\gamma}(b^\gamma r)s(b).
$$

特别 $N_P$ 从左、$N_{P^-}$ 从右固定 $s(b)$。记 $\bar b_I\in T_{M,\rm ad}$ 为由 $(b_i)_{i\in I}$ 给出的点，则

$$
                    s(b)m=\operatorname{Ad}_{\bar b_I^{-1}}(m)s(b)
                    \quad(m\in M).                               \tag{245.2}
$$

无需在 $T$ 中取 $\bar b_I$ 的根。由 (245.1) 可知 $G^2\to V_b^\circ$ 的轨映射光滑满射。其在单位处的微分已由左 $U^-T$、右 $U^+$ 覆满，且可用 (245.1) 写出局部截面。一般点由平移得到。

## 二　丛的模型

取相对 $Y^2=Y\times_S Y$ 的叠 $\mathcal V$，纤维是

$$
 f\in\Gamma(X,(E_2\times E_1)\times^{G^2}V)
$$

的空间，要求在每条几何曲线的一般点 $f$ 落于 $V^\circ$。由于 $a(f)$ 在曲线上为常，得到 $\mathcal V\to A$。该叠相对 $Y^2$ 可表、有限型。确取有限多个权齐次函数生成元，连同其左右平移包在有限自由表示内。可直接用 Nath 引理 2.1.1–3 的有限自由滤过片。由此将 $V$ 闭嵌到向量丛表示中，其截面函子在基底有界开上由相对完美复形的零次核表出，关系给闭条件，泛落在开集是开条件。

令 $\overline Y=[\mathcal V/T]$，$T$ 在此是从基底作用的环面。由 §一，$\overline Y\to Y^2$ 可表。确若有稳定子，在曲线某点进入 $V^\circ$ 后由所有正则权的方程已为平凡，这也排除了无穷小稳定子。记其结构映射为 $\bar\delta$。

**命题。** $\bar\delta$ 为真态射。

**证明。** 对 DVR 作赋值判据。基底上的 $T$ 挠子平凡。令 $E_1,E_2$ 在该 DVR 的曲线上给定，$f$ 在一般纤维给定。只需沿特殊曲线的一般点作整性检验。事实上曲面光滑于 DVR，故正规，$V$ 仿射，逐余维一延拓足够。设特殊曲线一般点局部 DVR 为 $O$，可转到其完备严格 Hensel 化，仍记作 $O$，分式域为 $L$。原 DVR 的一致化元 $\pi$ 仍为一致化元，两个丛在此平凡。

将 $b=a(f)\in A(L)$ 的非零指标记为 $I$。在 $L$ 上写
$f=g_2s(b)g_1^{-1}$。确 $L$ 无限且分裂群有稠密有理点，可将 $f$ 移入 (245.1)。由 $G/P$ 和 $G/P^-$ 的真性及旗的整提升，
$G(L)=G(O)P(L)=G(O)P^-(L)$。
用上述两个固定子及 (245.2)，经整的左右平移可化为 $m s(b)$，$m\in M(L)$。

对 $\bar m\bar b_I^{-1}\in M_{\rm ad}(L)$ 作 Cartan 分解，取反优势方向。这里可用 [Alper–Halpern-Leistner–Heinloth 定理 1.3](https://sites.math.washington.edu/~jarod/papers/iwahori.pdf#page=1)，它容许完备 DVR 的剩余域不完美。整余标可整共轭到分裂环面，因为严格 Hensel 局部底上可提升包含该余标的分裂极大环面及其共轭。整的左右因子均能写为 $M(O)$ 的像乘一整环面元，亦可取相反次序。这由模极大理想移入大胞腔并提升左右幺根元看出。将整环面元吸进中间因子，再按 (245.2) 把左右平移移回 $M$，得到 $h s(b)$，$h\in T(L)$，满足

$$
                   v(\alpha_i(h))\le v(b_i)\qquad(i\in I).
$$

因为 $M\to M_{\rm ad}$ 下环面的逆像为环面，这一步不用整点上的中央等源满射。

取原 DVR 分式域的 $c=(-v(h))(\pi)\in T$。则

$$
                    c\cdot(hs(b))=(ch)s(\bar c b)
$$

中 $ch\in T(O)$，$\bar c b\in A(O)$。由 (245.1)，所得整点的特殊化仍在 $V^\circ$。经整的左右平移回去，再用忠实平坦下降整性，得到原曲面上的延拓，且满足所要求的泛非退化条件。

若两个延拓相差外部环面元 $c$，对任一正则权 $\lambda$ 用整的 $G^2$ 平移将第一个延拓的余点移入 (245.1)。$F_\lambda$ 在此为单位，第二个延拓的整性使 $v(\lambda(c))\ge0$。交换两者同理，得 $v(\lambda(c))=0$。所有这些权生成整格，故 $c$ 为整环面元。赋值判据给出命题。证毕。

## 三　开部的系数

设 $j:\overline Y^\times\hookrightarrow\overline Y$ 对应所有 $b_i\ne0$。由 $G^+=G\rtimes T_{\rm ad}$ 的截面描述，有

$$
 \overline Y^\times\simeq Y\times BZ_G,\qquad
 \Delta_Y=\bar\delta\circ j\circ d,\qquad
 d:Y\longrightarrow Y\times BZ_G .
$$

$d$ 取平凡中心挠子。此可在 $T\to T_{\rm ad}$ 的 fppf 覆盖下直接消去 $b$，剩余稳定子为 $Z_G$ 在同构上作中央乘法，消去靶丛即得所写分解。特别把 $j_!d_!\mathbf1$ 拉回光滑满射 $\mathcal V\to\overline Y$，得

$$
                  \mathcal F=a^*j_{A,!}\pi_!\mathbf1_T,
        \qquad \pi:T\to T_{\rm ad},\quad j_A:T_{\rm ad}\hookrightarrow A .
 \tag{245.3}
$$

这里 $a$ 也表示 $\mathcal V\to A$。由普通拉回和紧支推前基变即可，$\pi$ 允许不光滑。

$\pi_!\mathbf1_T$ 在 $T_{\rm ad}$ 上相对 $S$ 为 ULA。对分裂环面格作 Smith 分解，$\pi$ 是分裂环面投影和有限幂映射的复合。投影取紧支上同调给常复形，有限态射真，保持相对 ULA。由 (245.1) 及光滑性，$\mathcal V^\times\to A^\times$ 光滑。故 $\mathcal F$ 在这个开部上为 ULA。若 $p\mid|\pi_0 Z_G|$，不应将 $\pi_!\mathbf1$ 简化为跨特征局部常秩的有限正则表示。

**化归。** 下两篇证明 (245.3) 的对角专化比较在整个 $\mathcal V$ 上为同构。由光滑下降和 $\bar\delta$ 真，即推出 $v_k\simeq\operatorname{Sp}(v_K)$。此路线没有要求 $G_{\rm der}$ 单连通，也未除 $p\mid |W|$。
