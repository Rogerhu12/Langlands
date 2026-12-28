# N201　由拆域总数钉住 $E_7$ 二次自扭的正号

在 [N177](N177-cyclic-D4-E6-arithmetic-all-p.md) 的二次分支，取消 $W(E_7)$ 中对**全域** Whittaker 泛系数的要求。此处只处理下列标记类。记

$$
 K=E_{7,\mathrm{sc}},\quad D_*=\mathbf G_m,\quad
      \mathcal K=(K\times D_*)/\mu_2,\quad \Pi=\Gamma_E.
$$

$E/F$ 任意可分二次，$\delta$ 为其二次字。取高端算术椭圆严格头 $\gamma$，交换投影有限，至少一条合格轴 $x$。写 $r=\gamma|_\Pi$。选极大环面 $\mathcal T$，假设以下两点。

1. $r$ 像在 $\mathcal T$ 有一枚满足 [S023](S023-outer-cyclic-descent.md) 的权分离元，同时包括 $\mathcal K$ 和相对任一合格轴的 $L_yD_*$ 在拆域上的权表，$L_y=C_K(y)$。其根值还满足 N067 对这些群的幂条件。只要求像中有这一枚元。
2. $H^+=\overline{\langle\mathcal T,r(\Pi)\rangle}$ 的分量群循环。

分裂输入取 N179 的 $A(E_6),A(E_7)$。其余按 N174、N177 与 [N200](N200-quadratic-E6-split-domain-sum.md) 的条件。对 $y$ 合格，用原 R3114 的奇截面取低端正规补全，记泛数为 $a(\gamma,y)$。

## 一　符号的精确方程

取 $\mathscr C$ 为 $\gamma$ 在 $\mathcal K$ 的完整球弱表，不加地方条件。因 $H^+$ 分量循环，按 S023 逐循环核消失，$r$ 的完整拆域球类严格唯一。因此可把表中所有限制先对齐到 $r$。令

$$
 A_*=C_K(r),\qquad T_*=A_*^\circ,\qquad u=\dim T_*.
$$

由分离元，$A_*$ 在 $\mathcal T$ 内。奇元作用为对合，在 $T_*$ 上因高端椭圆性为取逆。所有延拓相差 $D_*A_*$ 中的元，故对 $A_*$ 的作用都相同，且每一份都椭圆。全部合格轴恰为 $T_*$ 中的 minuscule 线，记此有限集合为 $\mathcal Y$。确任一合格轴在 $C_K(r)^\circ$，反向由取逆即得。各延拓的 $C_K$ 相同，它在 $\mathcal T$ 中，从而逐点中央化每一条 $y$。

在每一高弱表使用 N177 §§一二 的 $GL_2$ 辅助槽，取 $(\delta,\delta^{-1})$ 频率。每一高延拓都被 $\delta$ 固定，因轴上实施者存在。记实际乘字在相应一维泛空间上的值为 $\epsilon_{\gamma'}$，由 $A(E_7)$ 和矩阵重一，$\epsilon_{\gamma'}\in\{1,-1\}$。允许不同高弱表各取自己的辅助槽。由 N174 (174.1) 及 N177，得

$$
 \boxed{\qquad
  \sum_{\gamma'\in\mathscr C}(\epsilon_{\gamma'}-1)
      =\sum_{\gamma'\in\mathscr C}\ \sum_{y\in\mathcal Y}
                             (a(\gamma',y)-1). \qquad}             \tag{201.1}
$$

核对倍数。指定频率的 $X$ 阶二，分母 $|\mathcal S|=|C_K(\gamma')|$，故左迹为 $\epsilon_{\gamma'}/2$，右常数为 $1/2$。每个无向轴对应一个例外方向，模板低权

$$
 m(\gamma',y)=|C_{L_y}(\gamma')|/2=|C_K(\gamma')|/2 .
$$

故每轴的误差系数也是 $1/2$。非例外误差由 N177 §三 的经典型结论消去。乘二得 (201.1)。尤其当弱表单一、合格轴恰两条时，负号形式上允许两个泛数都为零。稳定子阶数大不能排除这一点。

## 二　在所有延拓上相加

令 $\mathscr B_*(r)$ 为 $r$ 到 $\Gamma_F$ 的全部严格延拓。有限性可由有限分量及对合的一次上同调，或下述与 N199 的双射得到。固定任何 $y\in\mathcal Y$，以
$\mathcal D_y=L_yD_*$
为低端连通对偶。反除奇截面后，$r$ 本身就是低端拆域头，记为 $\alpha_y$。有双射

$$
          \mathscr B_*(r)\ \longleftrightarrow\
                                \mathscr B(\alpha_y).             \tag{201.2}
$$

确任一高延拓的奇元都作用于 $y$ 为取逆，与给定的奇截面相差 $\mathcal D_y$ 元，因 $C_{\mathcal K}(y)=\mathcal D_y$。截面平方为一，故恰给低端延拓，反向显然。对齐 $r$ 后可再共轭的群为 $D_* A_*\subset\mathcal D_y$，所以两边严格等价完全相同。这里没有把低端的两种图标号再合并一次。

$H^+\subset\mathcal D_y$，在低端加全环面仍得同一个 $H^+$。因此 S023 同样给 $\alpha_y$ 的拆域严格唯一。又

$$
 C_{\mathcal D_y}(\alpha_y)=D_* A_*,
 \qquad \dim C_{(\mathcal D_y)_{\rm der}}(\alpha_y)^\circ=u-1 ,
$$

因两端的连通中心维数分别为二和一，且 $\mathcal D_y=Z(\mathcal D_y)^\circ(\mathcal D_y)_{\rm der}$ 为等源积。于是只要 $u>1$，N200 对每一个 $y$ 都适用。从 (201.2) 得

$$
       \sum_{\gamma'\in\mathscr B_*(r)}(a(\gamma',y)-1)=0 .
$$

$\mathscr B_*(r)$ 是完整高弱表的不交并，这里用到高端拆域弱类严格唯一。把这些表的 (201.1) 相加，遂得

$$
     0=\sum_{\gamma'\in\mathscr B_*(r)}(\epsilon_{\gamma'}-1),
            \qquad \epsilon_{\gamma'}=1\quad\text{逐份成立}.       \tag{201.3}
$$

最后一步只用每项非正。此推导允许 $A_*/T_*$ 非幺，亦允许拆域二次延拓不唯一。对 $u>1$，若只有所有高泛维数的和不超过 $|\mathscr B_*(r)|$，同样可由迹不超过维数推出每个弱表的误差和在这些表合计为零；若要再断言每个弱表误差为零，这种总上界须加强至各表的上界。

## 三　低端严格唯一时

若某一条 $x$ 上的低端**原域**完整弱表严格唯一，则 $\mathscr C$ 也是单点。确先对齐偶部；奇元半单值的高共轭按 R3114 §一 在 $L_xD_*$ 内无额外融合，故低端同球。再由低端严格唯一即得。此时 $u=1$ 意味着只有 $x$ 一轴，(201.1) 化为

$$
                         \epsilon_\gamma=a(\gamma,x)\ge0 .
$$

故 $\epsilon_\gamma=1$。连同 (201.3)，两种维数都给

$$
                      \sum_{y\in\mathcal Y}(a(\gamma,y)-1)=0.       \tag{201.4}
$$

多条轴时还须分开各项。以下仅在 N109 的中性频率终端作这一步，从而不必将整个高弱表的多参数误差预先逐份拆开。
