# P129　上域完整温头的无零墙模型，不限分量群交换性

令 $G/k$ 分裂模板，$L/k$ 可分循环，$\theta$ 为域生成元，$b\in W_k$ 为一次升。$D=\widehat G,\ K=D_{\rm der},\ Z=Z(K)$。给定完整温参数 $\lambda=(u,\iota)$ 于 $L$，为下域一份完整温参数的限制。记 $\xi$ 为该下域**有界 Weil 部分**在 $b$ 的值。置

$$
                       C=C_K(\lambda),\qquad T=C^\circ .
$$

以下明确使用上域的两项假设。

1. 头 $\lambda$ 上的每一实际温件，其平方可积支撑在相应 Levi 中具有椭圆的完整参数。只需对 $G(L)$ 的 $\lambda$ 已知非椭圆时无离散件，以及对各真 Levi 已知同一逆向判据。
2. 当 $T$ 为环面时，令 $\widehat M=C_D(T)$，对 $M(L)$ 的这份椭圆标记已知 [P128](P128-WD-projective-transport.md) 的标号、泛唯一及搬运结论。这里 $T=1$ 时用的是上域本群已经取满的标记。

**结论。** $T$ 有根时，全部实际扭温特征标在扭椭圆开集为零。$T$ 是环面时，令

$$
      S=C/(TZ),\qquad A=C_C(T)/(TZ),\qquad R=S/A,
                       \qquad {\cal S}=S\rtimes\langle\delta\rangle
$$

其中 $\delta$ 为形式无穷循环生成元，以 $\xi$ 的共轭作用。取 $P$ 以 $M$ 为 Levi。存在 ${\cal S}$ 在

$$
              I=\bigoplus_{\alpha\in{\rm Irr} A}
                       H_\alpha\otimes i_P^G\sigma_\alpha          \tag{129.1}
$$

的真正作用，$H_\alpha$ 为 $\alpha$ 空间，$\sigma_\alpha$ 为 P128 的实际离散件。$S$ 与 $G(L)$ 交换，$\delta$ 实施域作用。$A$ 按 $\alpha$ 在左因子作用。并且

$$
             \mathbf C[S]\simeq\operatorname{End}_{G(L)} I,
       \qquad I=\bigoplus_{\rho\in{\rm Irr}S} H_\rho\otimes V_\rho . \tag{129.2}
$$

这些 $V_\rho$ 是互异的全部实际 $\lambda$ 温件，唯一泛件为 $V_{\bf1}$，其泛维数一。没有先假设 $S$ 或 $A$ 交换。

## 1　离散母的零墙与有根情形

先取任一实际平方可积支撑。把其参数及高端对齐，所用唯一性为 [P017 §二](P017-tempered-positive.md)。母端椭圆性说明母对偶中心的连通导方向 $U$ 是 $T$ 的极大环面，因其在 $T$ 内的中央化群单位分量即自身。母对偶群为 $C_D(U)$。故各支撑均可沿 $C^\circ$ 搬动至同一参数最小母。

对任一相邻秩一方向考察 Plancherel 标量。按 [P121 §一](P121-WD-fixed-generic.md) 的真实超尖外根除子及传给母子商的论证，若 $W$ 是对偶相对正方向全部根空间之和，则

$$
        \operatorname{ord}_1\mu=
                     2\dim W^{\,u(W_L)\times\iota(SL_2)} .         \tag{129.3}
$$

确正反两向合起来自对偶，$d_0-d_1$ 只留有界 Weil 部分平凡且 $SL_2$ 串长度零的部分，正反方向的这些维数相等。右边正是 $\operatorname{Lie}T$ 中沿该射线的根空间数的两倍。故零墙反射群为 $W(T,U)$，按实际相对方向的正交反射识别。此处和以下用 [Solleveld §三 (3.18)、定理 4.3](https://arxiv.org/pdf/2512.18685#page=12) 的幺正平方可积情形。该文 §二 的底域假设为非阿基米德局部域。零墙反射属于实际支撑稳定子，完整自交织代数维数是实际稳定子阶除以零墙群阶。

若 $T$ 有根，对一份域不动温件，取把其平方可积支撑的域搬运送回的 Weyl 元，存在性由温支撑唯一性。该元和全部实际稳定子正规化非平凡零墙群，故可逐个乘零墙反射调到保持一份开室。对这些保室元作有限群平均，得在开室内的非零有理导方向 $v$。依 [P105 §二](P105-twisted-vanishing-without-minimality.md)，在真 Levi $C_D(v)$ 上交织维数与高端完全相同，故该温件由一个域不动的真母温件不可约诱上，在扭椭圆集无固定旗而迹为零。此推导只用平方可积母的上述维数和唯一性，未要求母超尖。

## 2　相干作用

现设 $T$ 为环面，故无零墙。$Z(\widehat M)=Z(D)T$，且 $A$ 为母椭圆头的中央化群模中心。[P111 §一](P111-neutral-Levi-equivariance.md) 的有理代表 $n_w$ 与对偶钉扎搬运适用，式 (111.2) 改用完整 $\lambda$ 和有界 Weil 值 $\xi$。商 $\Gamma={\cal S}/A$ 以钉扎与域搬运作用于 $M$。对每一份截面升 $a_\gamma\in{\cal S}$，在 $\widehat M/Z(\widehat M)$ 中得到 P128 的 $m_\gamma$，且

$$
       a_\gamma a_{\eta}a_{\gamma\eta}^{-1}
                    \longleftrightarrow m_\gamma
                                 \omega_\gamma(m_\eta)m_{\gamma\eta}^{-1}
                                  \quad\text{在 } A.
$$

确对偶实施者 $\dot s\,\xi^j$ 在 $\widehat M$ 上等于 ${\rm Ad}(m_\gamma)\omega_\gamma$，对 $A$ 自身其内作用为给定的嵌入。可让截面经有限商取 $S$ 部分，因为 $\xi^d$ 中央化 $C$，$d=[L:k]$，并在 $\widehat M$ 中，且 ${\rm Ad}(\xi^d)$ 在 $C$ 上为一。若需更大周期，可取使 $\xi^{dN}$ 落在 $Z(\widehat M)$ 的 $N$，因它是上域有界 Weil 值的幂，同时中央化惯性、轴和母内完整像，落在母中央化群，模母中心有限。

固定一份 $\alpha$。在 $H_\alpha\otimes\sigma_\alpha$ 上用 $A$ 的第一因子作用及 $\Gamma_\alpha$ 的截面作用 $D_\gamma\otimes U_\gamma$。P128 (128.2) 恰消去两个乘子，余下 $\alpha(k_{\gamma,\eta})$ 是截面差的规定作用。因此这给 $\alpha$ 的稳定子原像在该空间上的真作用。对每一条轨选一次代表，再沿有限指标诱到全群，便得到全部直和的相干搬运。对 $\alpha=\mathbf1$ 固定保持泛函的实施者。

此后按 [P112 §§一二](P112-abelian-operator-model.md) 作抛物间交织。下面补足离散母的可逆性。在秩一未歧变量上，未归一交织在幺轴非奇点的 Hilbert 范数平方为双向复合标量，由标准邻接交织的伴随关系。无零墙时 (129.3) 及除子公式使该标量在所用点有限且非零。故在各固定紧开层该一变量有理矩阵沿穿过此点的幺轴有界，极点可去，双向复合给可逆。对任意多维母扭，秩一交织除去从邻接较大母来的共同未歧扭只余这一个方向，因此在该点正则可逆。逐墙以双向标量的正平方根归一，得 (112.2) 的传递、换元、在中间母内与诱上相合。参见 [Waldspurger §IV.3](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FF540ECB59B31AFC0A7874C87F54EE0A/S1474748003000082a.pdf/la-formule-de-plancherel-pour-les-groupes-p-adiques-dapres-harish-chandra.pdf#page=52)。

按 P112 §二 在 (129.1) 上合成左移、域搬运、上述母端真作用和归一交织。所余乘子只来自 $n_wn_{w'}n_{ww'}^{-1}\in Z(M)(k)$，在所有 $\sigma_\alpha$ 上相同，由中央字相容。整个 $I$ 的指定泛余不变恰一维，因为只有 $\sigma_{\bf1}$ 泛，且 $\dim H_{\bf1}=1$。除去各实施者在这条线的标量便得真作用 $J_\gamma$，而 $A$ 原作用保持。还可使 $J_\delta^d=1$。确此算子在每个 $H_\alpha\otimes i_P^G\sigma_\alpha$ 上来自无 Weyl 搬运的母标量并与 $A$ 交换，故为标量，沿 ${\cal S}$ 轨相同。按轨乘相应 $d$ 次根，泛轨道不改。中间母一律用同一份标量。

## 3　实际端代数

由对齐完整标记，保母头的实际相对 Weyl 群为 $R$，其在 $\{\sigma_\alpha\}$ 上的置换为 $\operatorname{Irr}A$ 的共轭搬运。若两份 $\alpha,\beta$ 不在同一轨，实际诱导没有共同组成，由平方可积支撑唯一性。若在同一轨，按 §一 的交织代数定理及无零墙，$\operatorname{Hom}_G(i_P\sigma_\alpha,i_P\sigma_\beta)$ 有一组基，正由所有把 $\alpha$ 送到 $\beta$ 的 $w\in R$ 的标准交织给出。确先固定一份可逆交织，这就化为自交织的基命题。

每份 $s\in S$ 的算子在相应块中为左因子间的可逆映射乘上述一份交织。右乘 $\mathbf C[A]$ 中 $\alpha$ 的整块矩阵，即可得到该输入块到目标块间的所有左因子矩阵，且在其它输入块为零。故 $\mathbf C[S]\to\operatorname{End}_G I$ 满。维数为

$$
      \sum_{\alpha}\sum_{w\in R}\dim H_\alpha\dim H_{w\alpha}
                  =|R|\sum_\alpha(\dim H_\alpha)^2=|S|.
$$

因此为同构。幺正完全可约及最小支撑对齐给 (129.2) 和穷尽性。泛线为 $S$ 平凡线，故 $V_{\bf1}$ 为唯一泛件。

## 4　中间母

对 $v\in X_*(T)_{\mathbf Q}$ 置 $\widehat Y=C_D(v)$，$S_v=\{s\in S:s v=v\}$。若 $s\delta$ 固定 $v$，则正规化 $S_v$。在 $Y$ 中同时有 $S_v$ 和 $s\delta$ 的实施者。确所有涉及的 Weyl 元都固定 $v$，代表可取在 $Y$，归一交织在 $Y$ 内作，与诱上相容。使用 §二 的同一公共标量即可得群律。对 $Y$ 重复 §三，取 $Q$ 为相应抛物、$P\subset Q$ 后有

$$
       I_Y=\bigoplus_{\eta\in{\rm Irr}S_v} H_\eta\otimes V_\eta^Y,
             \qquad i_Q^G I_Y=I
$$

且相等保持 $S_v$ 和 $s\delta$ 的作用。从而 $i_Q^G V_\eta^Y$ 在 $V_\rho$ 的重数空间就是
$\operatorname{Hom}_{S_v}(H_\eta,H_\rho)$。原始 $P$ 不在该位置时先用 §二 的相干交织搬运。无需 $S_v$ 受 $\delta$ 单独保持。
