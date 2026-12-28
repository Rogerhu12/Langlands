# P121　带任意 Deligne 轴的椭圆完整参数有一份自扭固定泛离散件

令 $G/k$ 分裂且中心为环面，$D=\widehat G$，指定 Whittaker 数据。先取任意特征。称

$$
     \Phi=(u,\iota),\qquad u:W_k\to D\ \text{有界},\quad
       \iota:SL_2\to C_D(u),\qquad
     r(w)=u(w)\iota({\rm diag}(|w|^{1/2},|w|^{-1/2}))
$$

为温完整参数及其半单化。取 $\Phi$ 椭圆，即
$\dim C_D(\Phi)=\dim Z(D)$。下文第一条不要求好素数。

**命题。** 若不可约普通件 $\pi$ 泛且 $\phi_\pi=r$，则必为平方可积模中心。若再取 [P115](P115-split-good-prime-wild-supercuspidals.md) 的好素数，则存在这样的 $\pi=g_\Phi$，且它固定于保存 $\Phi$ 的每一份交换商字扭。此处不先断言同头泛件唯一。

## 1　不可约标准模与外根的净极阶

用 [del Castillo–Henniart–Lomelí 定理 1.2](https://arxiv.org/pdf/2412.00229#page=4)，正特征中泛的 Langlands 商就是整个标准模。假定 $\pi$ 非温，则

$$
             \pi=i_P^G(\sigma\chi),\qquad P=MN\ne G,
$$

其中 $\sigma$ 温、$\chi$ 是严格正的未歧实字，右边不可约。由 [P017 §二](P017-tempered-positive.md)，$\sigma$ 给温完整参数 $\Psi$。$r$ 是 $\Psi$ 的半单化在 $\widehat M$ 乘 $\chi$ 再推高，按标架共轭后逐点成立。

对任何群上的一份温完整参数 $\Lambda$，置 $r_\Lambda$ 为其半单化，写

$$
           d_i(W)=\dim{\rm Hom}_{W_k}(|\cdot|^i,W).
$$

把该参数代入对偶 Lie 代数，按有界 Weil 不可约与 $SL_2$ 串分解，有

$$
          (d_0-d_1)({\rm Ad}\,r_\Lambda)=\dim C(\Lambda).
$$

确仅平凡 Weil 因子的偶串能贡献，正长度偶串中零权与负二权同时出现而抵消，长度零留下不动方向。在 ${\rm Lie}\widehat M$ 上 $\chi$ 不改伴随作用，故对
$W=({\rm Lie}\,D/{\rm Lie}\widehat M)\circ r$ 有

$$
 (d_1-d_0)(W)=\dim C_{\widehat M}(\Psi)-\dim C_D(\Phi)
       \ \ge\ \dim Z(\widehat M)-\dim Z(D)>0 .                    \tag{121.1}
$$


沿从 $\chi$ 出发的一条一般未歧一维直线考察未归一交织的双向逆标量 $\mu_P$。由原 T216 (216.1)，在该点的净极阶恰为 (121.1)。说明所需输入。分裂超尖版见 [P105 §一](P105-twisted-vanishing-without-minimality.md)、[Gan–Lomelí §6](https://pure.mpg.de/rest/items/item_3185258/component/file_3451109/content#page=26) 和 [Li–Huerta](https://arxiv.org/abs/2301.09711)。一般 $\sigma$ 先在其超尖母的全未歧环面作交织分解，去掉 $M$ 内根，只余外根两方向，再限制到 $M$ 的未歧方向，每条外根仍为非零权。整诱导的交织在逐方向收敛域对输入自然，传给子商，再取延拓。$L(1)$ 与 $L(0)$ 的两个方向合起来分别读外根的 $d_{-1}=d_1$ 与 $d_0$，因为正反外根之和自对偶。任一穿过该点的线性因子沿一般直线各记一阶。未取内侧奇异量的点值之商。

严格正室中正向未归一交织
$J_{\bar P|P}(\sigma\chi)$ 存在，像即 Langlands 商，见[同文 §2](https://arxiv.org/pdf/2412.00229#page=6) 所引 Waldspurger VII.4。因为源不可约，该映射单，且两端每个开紧不变量维数相同，由幺正一般点的同构及紧模型即见，故为同构。于任一固定开紧层，沿上述直线其逆在所给点正则。因此

$$
             J_{P|\bar P}=\mu_P^{-1}J_{\bar P|P}^{-1}
$$

在每个这样的层上均应正则且该点取零。但可取反向积分的开胞内紧支截面，在幺元读其积分为固定非零向量。具体在 $\bar P N$ 上按紧开 $N_0\subset N$ 的指标与一非零母向量延拓，外部取零。可选对全部邻域未歧扭共同的右开紧层，因支撑模 $\bar P$ 紧且未歧扭在紧子群平凡。该反向积分本来紧支，延拓也非零。矛盾。

这证明 $\pi$ 温。由 P017 之有界完成唯一性和椭圆性，它必平方可积模中心。

## 2　由纯 Weil 母取得规范的一件

现在假定好素数。取 $C_D(u)^\circ$ 中含 $\iota$ 对角的一份极大环面 $T$，令 $\widehat M=C_D(T)$。则 $u$ 在 $M$ 内椭圆，且 $r=u z$，$z$ 是 $M$ 的正实未歧字。由 [P116](P116-split-all-centres-inner-elliptic.md) 取 $u$ 在 $M$ 上的唯一泛超尖 $g_u$。归诱

$$
                              i_M^G(g_u z)
$$

的泛维数为一，由开胞遗传和带字余不变正合性，其中恰有一份泛组成，重数一。标记是 $r$，由 §一 它是平方可积模中心，记为 $g_\Phi$。不用预知任何一般 WD 包大小。

若两份 $T$ 均含对角，它们都在 $C_D(u,\iota_{\rm diag})^\circ$ 内极大，故由其有理意义下的对偶复群共轭对齐。相应分裂母有有理 Weyl 搬运。母中心连通使指定泛资料的搬动与原资料共轭。幺正与非幺正指数下有同一抛物无关的归诱半单化，由一般点交织同构、每层迹 Laurent 延拓得到。于是这份泛件不依选择。对任一交换商字 $\eta$，若 $\eta\Phi$ 与 $\Phi$ 共轭，其对偶值中央，扭与上述纯母构造相容。相应参数不变时 $g_\Phi\eta\simeq g_\Phi$。这给 [P097](P097-cyclic-reciprocal-identity.md) 所需的固定泛坐标，允许 $\iota\ne1$。

**逻辑地位。** §一 的标准模定理有独立正特征文献输入。§二 以 P115–116 作为已经推导的纯 Weil 头结论。尚未用一般分歧 WD 超尖计数。
