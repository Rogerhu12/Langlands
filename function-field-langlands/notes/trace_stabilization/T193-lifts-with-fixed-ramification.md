# T193　普通低群到中心连通补全的全局提升及其确切个数

本条与 T194–195 代替 cc9b R2190、R2535 §§二五 及 R3302 (U7) 的普通低层读数。采用主稿建议的次数格，不固定新增环面的整个字。这样有限个类的代表在原始自守函数上直接给分支图。所需严格标记的作用仅在中心连通群上，向下不需要任何 excursion 相容性。

设 $H$ 为分裂约化群，$C=Z(H)$，$D=C^\circ$，$p\nmid |\pi_0 C|$。设 $F$ 为全局函数域，$S$ 是非空有限处集。令
\[
  C=D\times C_0\ \hookrightarrow\ A=D\times A_0,\qquad
  B=(H\times A)/C,\qquad P=B/H=A_0/C_0,\qquad q:B\to P.
\]
取 $C_0$ 为有限分裂乘法型群，$A_0$ 分裂环面，反对角取商。此分解由字格的自由部和扭部取得。$A=Z(B)$，$\widehat B_{\rm der}$ 为 $K=\widehat{H/D}$ 的单连盖。记 $q_0:A_0\to P$ 为限制，它是素于 $p$ 阶的等源。选满次数格 $\Xi_0\subset A_0(\mathbb A)$，在次数空间中单射且像满秩。置
\[
 V=\prod_{v\in S}P(\mathcal O_v)^1\prod_{v\notin S} P(\mathcal O_v),
 \qquad R=P(\mathbb A)/(P(F)q_0(\Xi_0)V).
                                                               \tag{193.1}
\]

上标 $1$ 表主单位。$R$ 有限，因次数零类群紧、$V$ 开、$q_0(\Xi_0)$ 次数满秩。分母三个因子的积为内部直积，因次数杀另两项，$P(F)$ 中处处整且在 $S$ 一处为主单位的点只能为幺。

取 $\gamma:\Gamma_F\to\widehat H$，连续、有限系数、$S$ 外未歧、像闭包约化、在 $\widehat D$ 上投影为给定有限阶字 $\chi$，且 $S_\gamma=C_K(\gamma)$ 有限。记
\[
 \mathcal S_\gamma=S_\gamma/Z(K),\qquad
 L_\gamma=\operatorname{im}(\mathcal S_\beta\to\mathcal S_\gamma),
 \quad Y_\gamma=\mathcal S_\gamma/L_\gamma .
\]
$\beta$ 表任一提升到 $\widehat B$ 的标记，其中 $\mathcal S_\beta$ 同样按导部中央化群模导中心取。下证这样的提升存在，且 $L_\gamma$、$Y_\gamma$ 不依选择。

**结论。** 对每个 $\gamma$，要求提升 $\beta$ 满足

* $\beta$ 在 $S$ 外未歧；
* 由 $\beta$ 的 $\widehat A_0$ 投影所得的自守字在 $\Xi_0$ 和 $\prod_{v\in S}A_0(\mathcal O_v)^1$ 上平凡。

这些提升按 $\widehat B$ 共轭恰有
\[
                          |R|/|Y_\gamma|                           \tag{193.2}
\]
份。全部保持有限系数、椭圆、有限中心投影及原 $\chi$。若原伴随好处纯零，提升后相同。任一 $x\in S_\gamma$ 满足 $xZ(K)\in L_\gamma$ 当且仅当
\[
                \gamma(\Gamma_F)\subset
                   C_K(x)^\circ\,Z(\widehat H)^\circ .             \tag{193.3}
\]


## 1　有限中央障碍

对常模 $\mathbb Z/n$，$p\nmid n$，每个 $H^2(F,\mathbb Z/n)$ 类在某个素于 $p$ 的有限倍数 $N$ 下推入 $H^2(F,\mathbb Z/N)$ 为零。这里注入送 $1$ 到 $N/n$。确局部化只在有限处可能非零，因为该类经一个有限 Galois 商胀出，未歧局部经剩余域绝对 Galois 群，后者上同调维一。取 $N/n$ 被所有例外处的 $q_v-1$ 整除。局部对偶下的映射 $\mu_N(F_v)\to\mu_n(F_v)$ 为 $N/n$ 次幂，故在这些处为平凡映射。全域局部核 $\Sha^2(F,\mathbb Z/N)$ 与 $\Sha^1(F,\mu_N)$ 对偶，见 [Milne, Arithmetic Duality Theorems, I.4.10](https://jmilne.org/math/Books/ADTnot.pdf#page=69)。后者为零。确扩到常数域含 $\mu_N$ 后，由 Chebotarev 知局部平凡 Kummer 类为零；原类遂从常数域循环商的一次上同调胀出。取 Frobenius 生成该商的一处，分解群满到该商，局部胀出仍单射，故原类即零。

考虑
\[
 \widehat B\longrightarrow
                 \widehat H\times_{\widehat D}\widehat A .
\]
这是有限中央等源，核为 $\ker(\widehat q_0:\widehat P\to\widehat A_0)$，其阶等于 $|C_0|$。由 $\widehat B\to\widehat H$ 核为 $\widehat P$ 及 $\widehat q_0$ 为等源即知。以 $(\gamma,\chi,1)$ 取逆像，得一份连续集合提升，令其在幺处取幺。确在每一个已选系数点可用 étale 逆函数定理取局部截面，在紧像上以有限互不交开闭片拼合即可，系数只需有限扩张。

乘法缺陷落在上述有限核，是一个连续二余圈。在 $\widehat P$ 的扭点中逐坐标应用上段，故能用有限值连续一上链修正为真正同态 $\beta_0$。它是有限分歧的，因为原集合提升在 $S$ 外惯性上为幺，有限连续上链经有限商。它的 $\widehat A$ 投影仍有限，且 $D$ 投影不变。其像闭包与 $\gamma$ 相差有限中央核，故仍约化、椭圆。两份导伴随表示相同。

## 2　一次全域扭同时消掉额外分歧、主单位和格

$S$ 外 $\beta_0|_{I_v}$ 落于 $\widehat P$。该有限同态在 Frobenius 下不变，故经当地互反成为 $P(\mathcal O_v)$ 的有限字。确可在局部 Galois 群中选 Frobenius 的提升，由 $\widehat{\mathbb Z}$ 的自由性给分裂，令该提升字值为幺。其有限性也可直接由 $\widehat A_0$ 投影有限及 $\widehat q_0$ 等源看出。取此整单位字的逆。

在 $v\in S$，用 $q_0$ 诱导的主单位同构，将 $\widehat A_0$ 所给当地字在 $A_0(\mathcal O_v)^1$ 上的逆送至 $P(\mathcal O_v)^1$。在 $q_0(\Xi_0)$ 用同一中央字在 $\Xi_0$ 的逆。由 (193.1) 后的直积性，所得各字和 $P(F)$ 上平凡字组成开有限指数子群上的连续有限字。此字可延至整个 $P(\mathbb A)$ 的连续有限字。确商去它的开核只剩有限交换群，有限子群字可延拓。按类域论以此扭 $\beta_0$，便达全部规定条件。此法无需增加 $S$，也无需假定 $\gamma$ 的任一预选提升已在 $S$ 外未歧。


## 3　同态轨道与提升交换差

两份满足条件的提升，校准为投影逐点相同后，其差为连续 $\widehat P$ 同态，按各单位和格的条件对应恰为 $R^\vee$ 中的字。若未先假定中心投影有限，$A_0$ 上主单位、格及 $S$ 外单位的条件已强迫中心投影经有限商。故差仍有限，反向任一 $R^\vee$ 均可用。

若 $\beta$ 经此字扭后与自身共轭，取共轭元在 $\widehat B_{\rm der}$ 中，投影为某 $x\in S_\gamma$。对应的字恰为
\[
              \delta(x)(\tau)=\widetilde x\,\beta(\tau)
                         \widetilde x^{-1}\beta(\tau)^{-1}.
\]
它与所有提升选择无关，因不同提升之差均在中央。反向对任一 $x$ 如此所得的字属于 $R^\vee$，因共轭不改变任何所定条件。$\delta$ 是同态，在 $Z(K)$ 上平凡。其核模 $Z(K)$ 即 $L_\gamma$，因为真正交换的导部提升就是 $\beta$ 的导部中央化元。于是 $Y_\gamma$ 正是 $R^\vee$ 的稳定子，得 (193.2)。最后，单连导部内 $\widetilde x$ 的中央化群连通，在 $K$ 中的像为 $C_K(x)^\circ$，由共同最大环面及根即知。加上连通中心后是 (193.3) 右端，向上取逆像仍全与 $\widetilde x$ 交换，因核中央。故 (193.3) 成立。此论证不要求 $\gamma$ 的像有限，也不要求每个地方的单值为零。

