# N237　从有符号单槽式到一般中心的逐严格公式

本篇给 [N222](N222-general-strict-Arthur-formula.md) 第三节第四、五步所需的合成证明。采用 [S006](S006-neutral-fibre.md)–[S022](S022-conditional-multiplicity-theorem.md) 的中心和限制引理，紧支拉回取 [N232](N232-compatible-deep-models.md)–[N234](N234-proper-excursion-pullback.md)。记 $J_{\rm tar}$ 为实际目标内型，以免同中间群 $J$ 混淆。下文的 $B$ 是正规补全，页字群写作 $\mathcal K$。

**所需单槽结论分为两种。**

1. 对正规补全的每个绝对简单槽，在该槽的稳定子域上需要实际严格支持皆椭圆。
2. 对每个槽及按当前头的指定自扭构造的辅助群，只需椭圆头的普通严格离散等式。可以保留原先有符号的地方行。对这些头，真母孤立返回因多一个正维分裂中央方向而不存在。

这一区分同样用于真母归纳。一般中心的自扭辅助群上不必单独重做非椭圆轨的有限群估计。两项还使用各自的局部行、中心相容和自守函数空间输入。并不把“严格支持”理解成每个可能参数必出现。

## 一　先用实际空间定位严格头

用 [S021](S021-induced-kernel.md) 的 $z$-扩张 $H\to J_{\rm tar}$ 使导群单连。辅助诱导环面核在有理点、阿代尔点给满射，保纯内页及页字。在 $H$ 上引入

$$
        H\hookrightarrow J\xrightarrow{q} Q,\qquad
        J=B D,\qquad B=\prod_i B_i,\quad D=Z(J),\quad B\cap D=D_0.
$$

$D_0,Q$ 是诱导环面，$B_i$ 是在 $F$ 上取限制标量的单槽正规补全。 $q$ 在 $B,D$ 上分别记为 $q_B,q_D$。$B\times D\to J$ 核为反对角 $D_0$。这些映射的核或商按所用箭头为诱导环面。

上述映射的空腿拉回在紧支撑上与整个 excursion 作用相容。确 N232 在野处同时选共尾深层，N233 把固定有序界的 shtuka 拉回化成有限映射，N234 (234.1) 利用单位得到普通函数的拉回。再用该篇 §四 的离散饱和及 [S006 §三](S006-neutral-fibre.md) 的一处球判别。这一步保留剩余谱。分拆绝对槽用 [S011 (53)](S011-one-simple-slot.md) 的限制标量，不能只按好点的单个 Satake 类认定严格同构。

设有非零实际离散严格块，升至 $H$ 的标记为 $\alpha$。[S007 (32)](S007-lifts-and-stabilizers.md) 给 $J$ 上实际离散提升 $\beta$，[S008 (38)](S008-central-cancellation.md) 再给各 $B_i$ 上的实际提升及 $D$ 的一条自守线。由第一种单槽结论，各槽的增强椭圆。公共中心字相合，沿 (37) 拼到 $J$，再降至目标。正维导方向的不动空间沿中心变换不变，在限制标量时是各稳定子域上相应不动空间的直和。因此目标也椭圆。只用同一分级上开轨的唯一性识别所得轴，不需先对所有辅助自扭群断言一般消失。

以下反向固定一个椭圆头。把它提升到 $H,J$，次数字按 S007 引理 7.1 及 N068 处理。对偶标记经 $B\times D$ 写作 $(\beta_B,\delta_D)$。记相应环面字为 $\theta_{\delta_D}$。所求 $\pi$ 也先拉回到 $H$，中央扇不合按零。由 $B$ 到 $H$ 的作用在 $h=b_hd_h$ 上为 $\theta_{\delta_D}(d_h)R_B(b_h)$，沿公共中心与选择无关。
完整中心条件见 [N255](N255-full-central-character.md)。特别 (255.3) 保证在原格相容时 (38) 的全丛环面线确实存在，且该步没有再加一项对非连通中心的假设。

## 二　先截取真正可提升的支撑

取有限群

$$
 X_B=\{\nu:\nu\beta_B\simeq\beta_B\},\quad
 Y=\{\nu\in X_B:\nu(q_D D(\mathbb A))=1\},\qquad
 X_\beta=\ker\big(Y\xrightarrow{\nu\mapsto\kappa_\nu}
                               \mathcal K_\alpha\big).
$$

这里 $\nu$ 是 $Q$ 的自守字，$\kappa_\nu=(\widehat q_D\nu)^{-1}$，按 S008 (39) 末箭头满。记 $T_\nu(f)$ 为 $B$ 实际空间上乘 $\nu\circ q_B$ 后对上述 $H$ 作用取的迹。由 S008 (42)，全丛严格重数、指定 $k$ 的稳定子迹、普通 $a$ 页重数依次为

$$
 \frac{\sum_{\nu\in X_\beta}T_\nu(\pi)}{|X_\beta|},\quad
 \frac{\sum_{\kappa_\nu=k}T_\nu(\pi)}{|X_\beta|},\quad
 \frac{\sum_{\nu\in Y}\lambda_a(\kappa_\nu)^{-1}T_\nu(\pi)}{|Y|}.
                                                               \tag{237.1}
$$

此处仅用了真实函数空间和字符分解。

固定 $\nu=(\nu_i)\in Y$。每一地方所有槽的字符乘积为一并不保证各槽各自为一。实际需要

$$
 H_\nu^0=\{h=b_hd_h:\nu_{i,w}(q_i b_{h,i,w})=1
                                   \text{ 对每个 }i,w\},
$$

其中 $w$ 在该槽的稳定子域上取。记 $f_0=\mathbf1_{H_\nu^0} f$，则 $T_\nu(f)=T_\nu(f_0)$。证明在 [S011 §三](S011-one-simple-slot.md)。具体由局部字 $\lambda$ 将 $B$ 测试分片，局部一侧的紧开平均同其余位置的算子合起来已是有限秩。循环移位使每片的迹乘 $\lambda^{-1}$，非一片消失。原 $H$ 测试上提到 $B$ 是测度，先在其有限维像上左乘更小的紧开平均，保持该片而成为普通测试。这样只需在真正能逐槽提升的 $H_\nu^0$ 上展开。

## 三　逐槽普通分布恢复带符号的陪集迹

在第 $i$ 槽用 [S009](S009-torus-for-one-twist.md) 的局部依赖饱和 $\Lambda_{\nu_i}$ 造 $B_i'=B_{i,\nu_i}$。令 $P_i$ 为导盖上使交换差落在中心的群，$b_i$ 为交换差的类，记

$$
 D_i^+=\ker b_i,\qquad Z_i=\Lambda_{\nu_i}\cap X_{B_i},\qquad
 S'_i=b_i^{-1}(Z_i).
$$

这些均为全域群。由 [S013 (63)](S013-refined-centralizers.md) 及 S022 (98)，

$$
 |S'_i|=|D_i^+|\,|Z_i|,\qquad
  S_0=b^{-1}(X_\beta),\quad S=b^{-1}(Y),
                \quad b=\prod b_i.
$$

$B_i'$ 只有一页，$\nu_i\in Z_i$。这里必须保留全 $Z_i$，[S012 (61)](S012-size-of-the-auxiliary-graph.md) 已列出其可能多出一份二次字的情形。

对 $\chi_i\in Z_i^\vee$ 选 $g_{i,\chi_i}$ 使
$\lambda(q_i g_{i,\chi_i})=\chi_i(\lambda)^{-1}$ 对一切 $\lambda\in Z_i$ 成立，可在有限多处外取幺。按 [S010 (52)](S010-recovery-by-connected-centre.md) 和 S011 (59)，在 $f_0$ 上求所有 $\boldsymbol\chi$ 的普通迹，权为 $\prod_i\chi_i(\nu_i)$。每项把 $b_{h,i}$ 共轭成 $g_{i,\chi_i}^{-1} b_{h,i}g_{i,\chi_i}$，再提升至 $B_i'$，乘同一 $\theta_{\delta_D}(d_h)$。

此时才使用第二种单槽结论。对每个 $S'_i$ 按 $|S'_i|^{-1}$ 平均，保留有符号行 $X_{i,s_i}$ 及 $\epsilon_i(s_i)$。对 $s_i\in S'_i$，[S020 (89)](S020-local-common-group.md) 使共轭后的读数多出

$$
 b_i(s_i)(q_i g_{i,\chi_i})=\chi_i(b_i(s_i))^{-1}.
$$

因此总的有限字符因子恰为

$$
 \prod_i\frac{1}{|S'_i|}
       \sum_{\chi_i\in Z_i^\vee}\chi_i(\nu_i b_i(s_i)^{-1})
   =\prod_i\frac{\mathbf1_{b_i(s_i)=\nu_i}}{|D_i^+|}.
$$

这个次序保证留下的 $s$ 在 $H$ 的每处都有效。才可在 [S020 (92)–(93)](S020-local-common-group.md) 的共同群上比较两端的虚行限制。由 (91) 再从 $f_0$ 回到 $f$。这里用的限制等式可保留轨维数符号和 $t_A$ 插入，因为两个嵌入有同一对偶导 Lie 代数、同一幂零轨和同一 Arthur 轴。增强比较以 N119 的逐茎式为准。整体 $\epsilon$ 用 $F$ 上伴随局部系的直和，中央 Lie 项不贡献。遂得

$$
 T_\nu(\pi)=\frac{1}{|\ker b|}
       \sum_{b(s)=\nu}\epsilon_\psi(s)\prod_v X_v(s_v;\pi_v).
                                                                 \tag{237.2}
$$


**有限性。** 先在一个固定 $H$ 紧开层作以上计算。坏处取 $\widetilde H$ 的一个紧开映进此层。[N005 定理 3](N005-local-restriction.md) 对上层 $B'\times D$ 的同一局部半单头给一份更小固定紧开，包含所有所需不变向量于其固定空间。好处的商为诱导环面 $Q$。若上方整层在下方不动向量上出现商字，延拓后逆扭即为球；原头及扭后头皆未歧，由 $\widehat Q$ 嵌入知该字在惯性平凡，因此在整层平凡。可同时让有限个共轭元在这些好处为幺。于是上下两个全域列表在所用层都有限，先压缩再取迹与先读虚行所得一致。最后可用有限个不同简单 Hecke 模的矩阵单位提取指定 $\pi$，无须假定给定头在无穷层上的普通组成总数有限。

## 四　恢复真模的对偶

把 (237.2) 代回 (237.1)。因 $|\ker b|\,|X_\beta|=|S_0|$ 及 $|\ker b|\,|Y|=|S|$，分母全部确定。置 $W_\pi=\bigotimes_v\mathcal M_{\psi_v,\pi_v}$，$t=\phi(-1)$ 取导盖提升，$d_\pi=\prod_v(-1)^{\dim C_v y_{\pi_v}-\dim C_v X_v}$。按 [N191 §二](N191-elliptic-dimension-all-p.md)，每一地方积及全域字给

$$
 \epsilon_\psi(s)\prod_v X_v(s_v;\pi_v)
       =d_\pi\,\epsilon_\psi(s)
                          \operatorname{tr}(s^{-1}t\mid W_\pi).
$$

$t\in S_0$ 且与 $S$ 交换。令 $V=\operatorname{Hom}_{S_0}(\epsilon_\psi,W_\pi)$，商 $S/S_0$ 在 $V$ 上由 $\epsilon_\psi(s)^{-1}s$ 作用。固定 $k\in\mathcal K_\alpha$，先在其逆像取 $S_0$ 平均，即得

$$
    \operatorname{tr}(U_k\mid\mathscr H_\alpha(\pi))
         =d_\pi\epsilon_\psi(t)\operatorname{tr}(k^{-1}\mid V).
$$

若 $V=0$，所有迹均零。否则取 $k=1$，由左端为非负实际维数知 $d_\pi\epsilon_\psi(t)=1$。这使实际重数空间同构于 $V^\vee$。普通轨道页投影遂取 $V$ 的 $\lambda_a^{-1}$ 等型，正是 (222.2)。整个过程未将局部 $t_{A,v}$ 在非零模上强行取成一个标量。由 (237.1) 读的是离散合计，分别取尖点与剩余则另接 [N221](N221-cuspidal-socle-and-residual-rank.md)。

[N235](N235-odd-wild-page-stabilizer.md)–[N236](N236-whittaker-check-of-odd-page.md) 在实际奇阶例上从两个方向检验了最后一式。限制标量时关于域次数、群阶以及相干中心荷的换算另列于 N238。
