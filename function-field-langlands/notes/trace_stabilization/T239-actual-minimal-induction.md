# T239　极小超尖母上形式投影的真实诱导，含非幺正实移位

沿 T225–227，$G$ 分裂中心连通，$D=\widehat G$，$K=D_{\rm der}$ 单连，$Z=Z(K)$。本条给 cc9b R3141–43、R3163、R3256–57 在此情形的一个合并版本。所用超尖输入为 T225–226、T233，即 T225 (225.1) 的双射及**偶**位移。尚不用各位移为零。

## 1　唯一母及分量群

取
\[
     r=\lambda\nu^x,\quad C=C_D(r),\quad C_*=C_K(r),\quad
     A=\pi_0 C_*,\quad Z_0=Z(D)
\]
如 T202，所有 Frobenius 特征值为 $\ell$ 进单位。$x$ 可为零。由正实部分的内在性 $C=C_D(\lambda)\cap C_D(x)$。在 $C_*^\circ$ 取极大环面 $U$，$T=Z_0^\circ U$，$\widehat M=C_D(U)$。因实部的代数环面在 $C$ 中央，故 $\widehat M\subset C_D(x)$。$\lambda$ 在 $\widehat M$ 是椭圆头。令
\[
  B^+=C_{C_*}(U)/U \hookrightarrow A,\qquad
  R=A/B^+=N_C(T)/C_C(T)W(C^\circ,T)
\]
其中最后的商理解为先取 $N_C(T)/C_C(T)$，再除连通 Weyl 群。$M$ 的物理中心连通，因物理简单根张成饱和子格且只取其中一部分。

与 T223–227 同，$Z(\widehat M)=Z_0 U$。对 $G$ 的基本 $b$，记 $\omega_b$ 为从中性层送到 $b$ 的权，$h=\omega_b|_Z$。

若 $\operatorname{Irr}(A,h)$ 非空，$\omega_b$ 唯一延成 $Z(\widehat M)$ 的在 $U$ 上为幺的权 $\omega_m$。相应 $m\in B(M)_{\mathrm{basic}}$ 延拓为 $b$ 且 Newton 在 $G$ 中央，因为基本 Newton 是 Kottwitz 权在连通对偶中心给出的有理向量，$U$ 是 $T$ 的全部导槽方向。对齐实际旗如 T223。若所允许的表为空，则以下只需读空表。$A$ 的表 $\alpha$ 按 $\omega_b$ 延到 $C$，记 $\widetilde\alpha$。在 $C_C(T)$ 上
\[
      \widetilde\alpha|_{C_C(T)}
          =\bigoplus_{\beta\in\operatorname{Irr}(B^+,h)}
                 \widetilde\beta\otimes\operatorname{Hom}_{B^+}(\beta,\alpha),
                                                               \tag{239.1}
\]
其中 $\widetilde\beta$ 按 $\omega_m$ 延拓。这里 $B^+$ 用带中心群，故每项在母单连导盖上恰为 T223 实际母荷允许的超尖增强。

## 2　所用完备矩阵及其取值

选有限元组 $x_i$ 为惯性及 Frobenius 的半单标架，沿用一个足够大的共同野商。各坐标半单，元组在 $D^a$ 的共轭轨闭，稳定子为 $C$。记 $\mathfrak d=\operatorname{Lie}D$。在左平移坐标下
\[
   B_0=\{((1-\operatorname{Ad}x_i)Y)_i:Y\in\mathfrak d\},
     \qquad E_0=\bigoplus_i\ker(1-\operatorname{Ad}x_i).
\]
二者交零。选含 $E_0$ 的 $C$ 稳定补空间 $L$ 使 $\mathfrak d^a=B_0\oplus L$。


则 $(g,Y)\mapsto g(\exp(Y_i)x_i)_i g^{-1}$ 给 $D\times^C\widehat L_0$ 到沿闭轨形式完备的同构。的确闭轨及法空间上同构，余法丛的各对称次即两边相应的分次，按阶归纳。用同一框取任意 $C$ 等变线性矩阵的常值延拓，保持张量与合成。对原环境表的两组常值丛，这给出的正是粗点完备下的同时共轭等变矩阵。说明拓扑。记 $I$ 为闭轨理想，$\mathfrak n$ 为粗点理想，$R_0$ 为环境坐标环。对固定矩阵系数 $V$ 取 Rees 模
\[
             \bigoplus_j (I^j\otimes V)^D t^j .
\]
它在 $\bigoplus_j (I^j)^D t^j$ 上有限，后者有限生成，因 $I$ 的 Rees 环有限生成而 $D$ 线性约化。正次生成元去掉 $t$ 都落在 $\mathfrak n$，故足高次项去掉 $t$ 落在任意预定的 $\mathfrak n$ 幂乘矩阵模中。反向由 $\mathfrak n R_0\subset I$。不变量正合，得所称完备同构。因任一 $C$ 表为 $D$ 表限制的直和项，得上述 $\widetilde\alpha$ 的完备幂等 $p$ 及其全部张量态射。所用环境表可只取中央权 $\omega_b$。

沿 $T$ 的未歧形式扭，Frobenius 的对数增量在 $E_0$ 中，故这些矩阵**恒等于**原矩阵。对局部实际 Weil 元组 $y_i$，若逐项半单部是 $x_i$ 且 $x$ 在 $y$ 的轨闭包中，则同样结论对任意模 $\mathfrak n$ 正则代表成立。


为证，逐项令 $y_i(t)=\exp(tN_i)x_i$，$N_i$ 是幺部对数。该作法在 $y$ 的轨闭包上正则等变，因忠实矩阵中特征多项式固定，半单部是按特征根和最大 Jordan 长度作的固定 Hermite 插值多项式。幺部幂的代数延拓仍在 $D$，因对所有整数如此。此作法固定 $x$，故 $x$ 仍在每个 $y(t)$ 的轨闭包。形式 $t$ 处因 $N\in E_0$ 及粗点固定，预定正则代表的值常等于原矩阵，于是对 $t=1$ 也成立。逐项半单化确给 Weil 半单化的理由见 cc9b R3256 §一，去掉驯幺部的对数及 Frobenius 幺部生成的正规幺群，再取闭轨，得到相同元组。该框也可同时为商自扭群而选择，如 T235。

## 3　母上不必识别整个 Weil 横截

取分裂母指定泛超尖 $g$。记 $\eta$ 为 $T$ 的形式未歧扭，$\Lambda$ 其单位点完备环，$\Lambda_d$ 任一有限厚化。先考虑 $g_d=g\otimes\nu^x\eta$。在它上面粗谱中心精确按 $r\eta$ 评价。确对整个未歧字环面普遍光滑超尖扭的各紧开不变量，两端为正则矩阵，所有普通纤维成立即得。在高群 $I_d=i_P^G g_d$ 上也成立。一般扭时高诱导的自同态只有标量，由超尖几何引理和正规化母中央字在一般位置不同；所有组成的半单头由 FS IX.7.3 给出。仍按各紧开上的正则矩阵延拓。注意任一自然中心作用与上述**普通**自由模的专门化交换，因专门化是由中心可交换的光滑模商与扩标给出。


将 $p$ 限制到母元组。只在
\[
 \mathcal X_d=D_M^a\times_{D_M^a/\!/D_M}\operatorname{Spec}\Lambda_d,
                      \qquad D_M=\widehat M ,
\]
读取，右箭头由 $r\eta$ 给出。等变矩阵除去粗点关系在 $g_d$ 上确给相同算子，因为矩阵模上相应的核由不变关系生成，按取不变量正合性。母的闭轨族恰为
\[
        (D_M/C_C(T))\times\operatorname{Spec}\Lambda_d
\]
在 $\mathcal X_d$ 内的闭子概形，因扭动是母的中央平移。族上 $p$ 是 §2 的常值投影。按 $Z(D_M)$ 分权，它在 $\omega_m$ 外的每一块都为零。事实上在整份 $\mathcal X_d$ 的相应块上已经为零：幂等的特征多项式系数为不变函数，故在 $\Lambda_d$，按闭轨族读出；若其特征多项式是纯幂，Cayley–Hamilton 及幂等性给零。也可只用已有中央权的单次开腿计算，不用沿辅助腿分别取零分量。

在 $\omega_m$ 上，按 (239.1) 先取任意一组分裂投影。把每个 $\beta$ 的固定母环境投影取在 $\lambda$ 处，再按 $\nu^x\eta$ 作中央平移。其直和与 $p$ 的像在闭轨族有给定的自然同构，因而在整个 $\mathcal X_d$ 上有同构。确正反向矩阵可等变提升，再由两侧幂等夹取。两复合在像上可逆，因各补上核中的恒等后行列式为不变函数，按闭轨族即为一。可以先在 $\lambda$ 的整份概形纤维作固定选择并按中央平移，或在每阶以同一方法相容提升。这一论证无需断言母的 Weil 关系概形没有其它无穷小误差。


若 $\alpha$ 经 $R$ 因子化，则母像规范为幺项 $\otimes\,\alpha$，取任意上述同构在闭轨族为指定坐标。对 $C$ 等变多项式 $u:\mathfrak c\to\alpha$，把它在 §2 横截上沿 Frobenius 在 $\mathfrak c$ 内的对数增量延拓为开列 $u^\sharp:\mathbf1\to \widetilde\alpha$。这里 $\mathfrak c=\operatorname{Lie}C$，用 $C$ 稳定投影把 $L$ 投至此增量。经母同构，所得列是单位到单位的普通不变函数列，故在整个 $\mathcal X_d$ 上精确为
\[
                            u(\log\eta).                          \tag{239.2}
\]
不依赖上述同构在非闭轨处的选择。这给下一条所需的交织标定。

## 4　中央平移和诱导

在母上，平移后的几何投影在 $g_d$ 给
\[
         i_{m!}(\tau_\beta\nu^x\eta)[n_\beta]
\]
其中 $\tau_\beta$ 是 T225 的实际母名，$n_\beta$ 为其偶位移。可直接按商环面 $M_{\rm ab}$ 的修改比较。$T=\widehat{M_{\rm ab}}$，$\nu^x\eta$ 为该环面的字。初末丛在该环面上相差各腿指定次数的线丛修改，因而在固定几何腿选这些标准线丛的一份乘法框，字线传送的投影公式把 Hecke 前的扭移至输出，且按环面互反给每腿 Weil 矩阵乘相应的中央值。


确逐个 $T$ 权分开后，投下的 Hecke 修改只有一个相对格，几何纤维为单点。固定几何框下单次 Weil 搬运改变框给出的算子就是 FS IX.6.5 的环面字值，也可按输入单位的改动检验，多腿按线丛张量。未歧扭在各有限厚化有整模型，逐模为通常光滑字，故这份证明也适于带 $\Lambda_d$ 的光滑模。若按相反互反约定，所有参数及相应矩阵的中央扭同时取逆。

现在对 $I_d$ 作用 $p$，用 T238 分次。除 (239.1) 对应总权外的每个分次均为零，所留总权的次数平移为零。由 T237 (237.3)、(238.1) 得
\[
 \boxed{\quad
 F_{\widetilde\alpha} i_{1!} I_d
   \simeq\bigoplus_{\beta}
       i_{b!} i_{P_b}^{G_b}(\tau_\beta\nu^x\eta)[n_\beta]
                         \otimes\operatorname{Hom}_{B^+}(\beta,\alpha).
 \quad}                                                        \tag{239.3}
\]
右端每个归诱都有 T237 §2 的格，故 (237.3) 两端均在 (237.2) 的全忠实范围。各阶同构相容，亦保 (239.2)。证明对任一方向的 $P$ 适用，含反标准归诱。由于输出是实际对象，这一步不要求由迹识别普通延拓。以上仅用极小母椭圆谱作用和 T237–238；尚未把 $\alpha$ 标在分裂泛直和项的像上。

