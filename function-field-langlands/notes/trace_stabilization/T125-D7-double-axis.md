# T125　有权二根时，两个秩一环境的全域校准

沿 T123 §4。$R$ 是 $\beta=e_8+e_7$ 的根轴及 $A_2$ 内的主轴 $R'$ 之积，后者中性元 $2\theta^\vee,\ \theta=e_8-e_7$。$T_\beta,T_\theta$ 表两根的余权方向，$T\subset T_\beta T_\theta$。取
\[
 D_0=Z_L(AT_\beta T_\theta),\qquad
 E_\beta=Z_L(AT_\theta),\qquad E_\theta=Z_L(AT_\beta).
\]
在 $L_{*},L_\diamond$ 中也取相同方向，必要时先在 $\operatorname{Spin}_{16}$ 中用 $\beta,\theta$，再映到各个商。为免混淆，本文 $D_0$ 表小母，不表有限地方集。$D_0\subset M_A\subset L_A$。两反射 $q_\beta,q_\theta$ 在共同平面上各取逆对应轴并保另一轴，代表分别取 $n_\beta\in\operatorname{SL}_2^\beta,\ n_\theta\in R'$。其积 $n^0$ 符合 T123 所需。

## 1　母和中心

$Y_A$ 是 $\operatorname{SL}_6\rtimes C_2$ 中中央化 $A$ 的带图母。六维自然模在 $A$ 上为
\[
             X_0+\sum_{i=1}^r (X_i^++X_i^-).
\]
$X_i^\pm$ 对应正负一对权，个数相等；各正权有理独立。确该 Levi 在 $\operatorname{SL}_6$ 中为保若干等量首尾块的母，$A$ 等于其中心上图作用的连通不动部。令 $m_0=\dim X_0$，为偶数。


$V$ 中余下两个专门坐标 $e_7$ 的互逆对给 $W$ 中 $\mathbf1+\chi_v$，在 $D_0$ 里单独分开。其余十二维在 $Y_A^\circ$ 上为 $6+6^\vee$。若 $m_0=0$，$M_A$ 剩余特殊正交槽只有二维，故其导群全 A 型，$H_A=1$。此时 T124 §2 的传递仍成立，因该段只用 $A$ 固定、反射保持该母旗，并不要求相对中心仅一维。在小群的单位式 (124.1) 此时仅有 $\beta=1$，由泛归一成立。小群 $\chi_v\ne1$ 时仍有 $S_{\diamond,A}=H_A\times C_2$，因 T121 的互异字线原样保留。所以这一情形已处理。

以下 $m_0\ge2$。残余十二维中 $A$ 零槽维数 $2m_0\ge4$，故
\[
 Z(M_A)=AT,\quad Z(D_0)=AT_\beta T_\theta,\quad
 Z(E_\beta)=AT_\theta,\quad Z(E_\theta)=AT_\beta .
\]
确 $D_0$ 的导根系是该剩余 $D_{m_0}$ 及非零 $A$ 各互逆权对的特殊线性根系，$Z(D_0)$ 由此计算；$M_A$ 同理，两个环境用其反射取不动方向。各群为 $E_8$ Levi，中心连通。


## 2　全域母参数

在 $Y_A$ 取外图字为 $\chi$ 的全域化，使用 T118、SG128 的 $v,w,w'$。$w,w'$ 均全裂。$w$ 令惯性在 $6+6^\vee$ 上所有权值互异非平凡。这只需在 $SL_6$ 全环面避免有限真超平面。$w'$ 令各块上主轴不可约。于是对二次域上的限制，在十二维内的全部块彼此不同且不可约，包括 $X_0$ 和 $X_0^\vee$，即使 $m_0=2$ 时也因 $w$ 的中心槽区分。$W$ 的 $1+\chi$ 则在二次域上平凡。取辅助全域参数为 $\psi'$。

在 $D_0$ 中计算 $\psi'$ 的中央化群。$X_i^+$ 与 $(X_i^-)^\vee$ 在二次域上可分别取标量，$X_i^-,(X_i^+)^\vee$ 上必须逆配，经过全域图作用又要求前两者同标量。它们由 $A$ 满射覆盖。零槽 $X_0$ 与 $X_0^\vee$ 上只能取互逆标量且图作用将二者互换，故只能是相同符号。$e_7$ 的互逆对自由给一份一维环面，在 $D_0$ 内不能交换这两条线。残余总负号可以同时用全局 $V$ 的总负号、$e_7$ 环面及 $A$ 调整，spin 核也在 $T$ 内。以上只是特殊正交投影给出的上界；反向 $AT_\beta T_\theta$ 确实中央化参数。故
\[
                            Z_{D_0}(\psi')=Z(D_0).
\]


## 3　两份比较

$D_{0,\diamond}$ 仍为 $D_0\times GL_2$，因在 $M_\diamond$ 的坐标中 $A,T_\beta,T_\theta$ 至多给 $GL_2$ 中心方向。母参数为 $(\psi',\tau)$，$U_1=1$。各反射在这些坐标中对 $GL_2$ 的剪切字，分别为 $-\beta,-\theta$ 的根字（用加法写字符）。确 $t^2$ 为 $e_8$ 的权，反射将其分别送到 $-e_7,e_7$，差为所述两根。$\beta$ 轴被全域固定，故 $\beta(\psi')=1$；$\theta$ 根线上作用为 $\chi$，故 $\theta(\psi')=\chi$。这里的两根限制在 $D_0$ 为母字，因为相应根线被该母保持。

两边都在给定处用 $GL_2$ 不可约探针、唯一非幺自扭 $\chi_v$。$E_\beta$ 及 $E_{\beta,\diamond}$ 内的 $q_\beta$ 均连通，后一群中 $\beta$ 轴直接提升且无剪切扭。$E_\theta$ 内 $q_\theta$ 连通，$E_{\theta,\diamond}$ 内它有非幺交换差，故不连通。实际反射中 $\beta$ 一侧探针实施取恒等，$\theta$ 一侧取固定泛实施。


给定处有 $H_{D_0}=H_A$。事实上 $V_0$ 内外部所配对的两条字线各重数一，因为 T123 §2 已排除第二个相同的 $A$ 零权位，故母中央化者必须保持它们。在 $L_{\diamond,A}$ 中，连通中央化群模环境中心附加方向为 $T'$ 连同根 $\pm\beta$，因为 $D_8$ 只有偶 $u$ 权。故 $T_\theta$ 在此连通群中为中心，$n_\theta$ 在其上取逆，$n_\beta$ 在其上平凡。于是按 $S_{\diamond,A}=H_A\times\langle n\rangle$ 及分量单射，
\[
 S_{E_{\beta,\diamond}}=H_A,\qquad
 S_{E_{\theta,\diamond}}=H_A\times\langle n\rangle,\quad
                         n=[(n_\theta,\xi)] .
\]
第二式的代表可取 $n_\theta$ 因为它固定 $T_\beta$。这些公式亦可先在上方 $L_*\times GL_2$ 取第一陪集：$\beta$ 轴在三群内出现时连通，$\theta$ 轴无连通根，第一陪集均为 $H_A$。T121 的限制计算和 L130 因而照用，$\beta$ 归诱不可约、$\theta$ 归诱恰有一对反对称组成。

对 $\delta_0\in\operatorname{Irr} H_{D_0}$，取实际母实施 $I_{\delta_0,\beta},I_{\delta_0,\theta}$，在两比较群相同。以 $a_j,a_{\diamond,j}$ 记其在相应环境的酉换旗相位，按 T121 在 $\theta$ 比较侧取 $+$ 位置。


$\beta$ 一侧按 T118 §2 在两个环境均用 T89 单步连通反射；母模中心椭圆且相对秩一，不另需真母非椭圆输入。$\theta$ 一侧按 T122 §3。于是存在与 $\delta_0$ 无关的酉常数 $c_\beta,c_\theta$，使
\[
   \frac{a_{\diamond,\beta}(\delta_0)}{a_\beta(\delta_0)}=c_\beta,\qquad
   \frac{a_{\diamond,\theta}(\delta_0)}{a_\theta(\delta_0)}
                               =c_\theta b_\theta(1,\delta_0).             \tag{125.1}
\]
这里 $b_\theta$ 表 $E_{\theta,\diamond}$ 的反对称行。$E_{\theta,\diamond}$ 与 T121 整个 $L_\diamond$ 的另一共同点是，在投影去探针后的连通环境，$q_\theta$ 仍有非幺交换差。比较环境的物理母作用与 $E_\theta$ 中的原作用之比为探针的自扭，因剪切字恰在本头取值 $\chi$。下稿将 (125.1) 传回 $L_A$ 的整份 $q$。

