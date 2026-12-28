# N176　三次试旋及二次外 $E_6$ 的深标记分离

本条把原 L81–82 的轴分离从大特征改为任意 $p$，包括 $p=d$。使用 L79–80 及其二次版 R3112–3114 的特征零整数根格、旋转或反射、无融合与不动数计算。保持 L82 (222) 为输入，证明 (223)。所用的任意局部头条件不作削弱。

令 $d=2,3$，$K$ 分别为 $E_{7,\rm sc}, E_{6,\rm sc}$，$Z=Z(K)$ 阶 $d$。取分裂对偶补全 $\widehat B_*=(K\times D)/Z$，$D=\mathbf G_m$ 按反对角取商。$E/F$ 为指定可分循环域，$C_d=\langle\rho\rangle=\Gamma/\Gamma^+$，$\Gamma^+=\Gamma_E$。$x$ 是秩 $d-1$ 的合格轴，$M$ 是若干通勤合格轴生成的环面，$L_M=C_K(M)$。记 $\bar M,\bar x$ 为伴随像，余标的循环格
$\Lambda=\mathbf Z[\rho]/(1+\dots+\rho^{d-1})$，$X_*(\bar x)=\Lambda$。固定非空有限点集 $S$，地方条件取全部 Weil 半单头的同时共轭。对实际参数的闭包用算术完全可约约定。

## 一　先吸收全部格指数

在同一极大环面位置，轴从极小权的有限集合产生，故可能的 $M_0,M,x$ 只有有限多组。取 $e$ 使对所有 $M_0x=M$ 的余标映射

$$
            X_*(\bar M_0)\oplus X_*(\bar x)\longrightarrow X_*(\bar M)
$$

其有限余核的 $p$ 部被 $p^e$ 杀死。因此对 $h\ge b+e$，有

$$
                  \bar M_0[p^h]\,\bar x[p^h]\supset\bar M[p^b].
                                                               \tag{176.1}
$$

这是 Smith 标准形。先选择 $b_*$ 足以对所有这些环面及其在伴随商中的像使用 [O002 (O2.1)–(O2.3)](O002-marked-outer-classes.md)，不要求 $p>|W|$。置

$$
        b(k)= b_*+(\operatorname{rk}K-k)e,\qquad
   {\rm Full}(M):\quad
       \bar\beta(P_v\cap\Gamma^+)\supset\bar M[p^{b(\dim M)}]
                                              \quad(v\in S).       \tag{176.2}
$$

故满标记的 $M_0$ 在归纳到严格较大的 $M$ 时有至少 $e$ 级余量。单一循环轴在有理格上为不可约 $C_d$ 模，所以 $M_0$ 与 $x$ 的交要么有限，要么包含 $x$。若 $M_0=M$，无须支付格指数。

## 二　满标记的唯一对齐

沿 L82，$\mathcal W_M(\beta)$ 要求固定 $M$ 上作用，在 $\Gamma^+$ 上逐元按 $L_MD$ 比较，在其余陪集按高群比较，在 $S$ 各处按 $L_MD$ 同时比较局部头，最后模 $L_MD$ 同时共轭。若 (176.2) 成立，则此表恰与满足 $S$ 条件的完整高弱表双射，且

$$
                       C_K(\gamma)=C_{L_M}(\gamma).
                                                               \tag{176.3}
$$

证明用 O002 §三 的单元素对齐。对任意 $h\in\Gamma^+$ 满足 $\bar\beta(h)\in\bar M[p^{b(\dim M)}]$，其值在 $MD$ 内。选一份 $h_0$ 使 $\beta(h_0)=u c$，$u\in M,c\in D$，并且

$$
   C_K(u)=L_M,\qquad {\rm ord}(w(u)u^{-1})>|W(K)|
                            \quad(w\notin W(L_M)).
$$

先在伴随商选，再提起，可由 O002 使所有涉及的阶数界同时成立。两份高弱伴的忠实线性表示同构，所以 $\gamma(h)$ 仍半单，且与 $\gamma(h_0)$ 交换。将 $\gamma(h_0)$ 对齐，便有 $\gamma(h)\in L_MD$。逐个用 $L_M$ 共轭搬到同一环面。比较 $h_0^i h$ 的高半单类，$0\le i\le |W|$。同一 Weyl 元重复出现迫其在 $W(L_M)$。于是 $\gamma(h)=\beta(h)$，因为后者在 $L_MD$ 中为中心。此论证没有将 $D$ 坐标从 $p$ 挠中唯一拆出。

比较 $ghg^{-1}$ 则得 $\gamma(g)\beta(g)^{-1}\in L_M$，两份高头在 $M$ 作用相同。对 $g\in\Gamma^+$，分别在 $L_MD$ 内将半单值搬到同一环面，再比较 $h_0^i g$ 就给 $L_MD$ 共轭。在任一 $v\in S$ 重取当地 $h_0$。保持野惯性值的 Weil 半单化可在 $N_K(M)D$ 内作，因为驯幺幂修正及 Frobenius 幺幂部均在 $L_M$，后者保持有限惯性值。于是两个半单地方头的任一同时共轭者在 $L_MD$ 内。全域同时共轭者也只能在其中，得双射及 (176.3)。

## 三　任意深度的独立扭转及保留旧标记

取 $\mathbb T=\Lambda\otimes\mathbf G_m$，$\mathscr X=H^1(\Gamma,\mathbb T)_{\rm fin}$ 为有限值代表类。由 $1-\rho$ 在 $\mathbb T$ 上为等源，限制到 $\Gamma^+$ 单射，有限局部惯性及有限分歧的反变环面字有限阶，见 L81 §一。任何 $\bar M$ 的有限值一余圈都可在 $MD$ 内取有限值一余圈升。先沿中心等源取集合升，再在 $D$ 扭点用 [N001](N001-wild-lifting.md) 消障。

给定有限的 $\Lambda$ 子模 $A_0\subset\mathscr X$，无需 L81 (221)。固定 $M=M_0x$，假设 ${\rm Full}(M_0)$。选 $h\ge b(\dim M_0)$ 且 $p^h$ 杀尽 $A_0$ 的 $p$ 部。对每个 $v\in S$ 取 $P'_v\subset P_v\cap\Gamma^+$ 开，令 $\bar\beta,A_0$ 在其上全幺。给任意正整数 $N$，用 N001 定理 2 于模 $\mathbb T[p^h]^N$，得

$$
                \nu_1,\ldots,\nu_N\in\mathscr X[p^h],\qquad
          P'_v\twoheadrightarrow\mathbb T[p^h]^N\quad(v\in S).
                                                               \tag{176.4}
$$

具体先取作用平凡的开惯性群 $I'_v\subset\Gamma^+$，使 $I'_v\cap P_v\subset P'_v$。在 $I'_v$ 上所得满同态在其野部仍满，因为驯商没有非平凡有限 $p$ 商。至 $\mathbb T$ 值一次类的余边界在 $\Gamma^+$ 上平凡，故各值不变。此处连 $p=d$ 时的野分歧循环扩张也可用，未取模 $p$ 的群平均。

令

$$
            A_N=A_0\oplus\bigoplus_{j=1}^N
                                  (\Lambda/p^h)\nu_j.
$$

由 (176.4) 和 $\mathbb T[p^h]$ 为自由秩一的 $\Lambda/p^h$ 模，确为直和。给定含 $x$ 的任一方向集 $I$，各方向独立均匀抽取 $c_y\in A_N$。其 $N$ 个新系数列独立均匀于 $(\Lambda/p^h)^I$。每个标准基列都出现的概率至少为

$$
          1-|I|\,(1-|\Lambda/p^h|^{-|I|})^N .
$$

在该事件下，$P'_v$ 的新像包含 $\prod_{y\in I}\bar y[p^h]$，且旧值平凡。对于任一原标记 $g\in P_v\cap\Gamma^+$ 给出的 $\bar M_0[p^{b(\dim M_0)}]$ 元，全部 $A_0$ 字在此处取 $p$ 幂阶值，故总改变量也在该乘积中，利用 $P'_v$ 可完全调去。于是旧子群保留，新增 $\bar x[p^h]$，由 (176.1) 得 ${\rm Full}(M)$。当 $M_0=M$ 时只用保留旧子群。所有 $v$ 同时有效。

## 四　带权平均

把 L82 的命题写为

$$
 \sum_{[\gamma]\sim_{\rm w,S}\beta}\frac{1}{|C_K(\gamma)|}
                       \sum_{y\ {\rm 合格}} h(\gamma,y)=0
 \quad\Longrightarrow\quad
 \sum_{\gamma\in\mathcal W_x(\beta)}
               \frac{h(\gamma,x)}{|C_{L_x}(\gamma)|}=0 ,           \tag{176.5}
$$

左式须在每个高椭圆表及下文所用的扭转表成立，右式只假设 $C_{L_x}(\beta)$ 有限。$h=m(a-1)$，按 L82 §一 只依赖导伴随作用，略去被动中心，$a\ge0$，且高椭圆时 $0<m\le |C_K(\gamma)|$。

给 $M=M_0x$，$C_{L_M}(\beta)$ 有限，${\rm Full}(M_0)$。取 $M$ 内各方向的字之和 $c$，以固定共同升同时扭表。该操作双射至新 $\mathcal W_M$，因核上为 $L_MD$ 中心字，其余陪集的 $M$ 因子由 $1-\rho^i$ 满射而可共轭消去，整头同时共轭在 $L_MD$ 下保持。故 $C_{L_M}$ 不变。先作一次满标记，(176.3) 及高表有限说明原表亦有限。写

$$
              F_y(c)=\sum_{\gamma\in\mathcal W_M(\beta)}
                    |C_{L_M}(\gamma)|^{-1}h(\gamma^c,y),\qquad
              G(c)=\sum_{y\subset M}F_y(c).
$$

此处仅列合格轴。$F_y$ 沿 $\bar y$ 平移不变。对每对不同方向，L79 (216) 或 R3113 反射给
$F_y(c)=F_z(rc+c_{yz})$，且 $r-1$ 的像按整数 $\Lambda$ 系数落在 $y,z$ 两方向，平移项也按两方向有限字给出。这一步是系数域上的整格恒等式，各表使用同一项的理由为 L82 §三 的根值比较。取全部这些平移坐标生成 $A_0$。按 §三 取 $A_N$，$P_y$ 为平移 $\bar y A_N$ 的平均。于是

$$
                       P_y F_y=F_y,\qquad
                  P_yP_z F_y=P_yP_z F_z.                          \tag{176.6}
$$

确仿射变换在两方向和的每个陪集上给置换，无需对格指数取逆。

对 $\dim M$ 作降归纳证明 $F_x(0)=0$。在 ${\rm Full}(M)$ 处，高式的外轴 $y$ 与 $M$ 同在环面。确 $C_K(\gamma|_{\Gamma^+})^\circ$ 为环面，否则有限阶生成元保持一份 Borel 对，非空简单余根和为高不动 Lie 方向，矛盾。将每个外轴取 $d$ 种有序起点，各重 $1/d$，在 $L_M$ 中对齐该轴及作用。其框稳定子恰为 $L_{M'}$，其中 $M'=My$。轨长公式把分母换成 $|C_{L_{M'}}(\gamma)|$。按核上 $L_{M'}D$ 逐元、其余陪集高逐元、$S$ 上 $L_{M'}D$ 同时共轭再分组，得到完整的 $\mathcal W_{M'}$，因反向这些条件蕴含原表条件，旧 $M$ 的满标记在每组保持。故外轴之和由归纳为零。最大维处无外轴。于是 $G(c)=0$ 于全部满标记处。

在满标记处，$F_y$ 逐项下界为 $-|\mathcal W_M|$，因 (176.3) 和 $m$ 的界。$G=0$ 又给统一上界。在超过两界及 $|F_x(0)|$ 的固定区间对全部 $F_y$ 用同一截断。仍有逐点的仿射比较，故 (176.6) 保持，满标记处不改值。对含 $x$ 的任一 $I$，§三 的概率界给 $(\prod_{y\in I}P_y)G(0)=o(1)$。记

$$
                   Q_I=\prod_{y\in I}P_y\prod_{z\notin I}(1-P_z).
$$

各平均可交换。展开即得 $Q_I G(0)=o(1)$。由 (176.6)，对 $x\in I$ 有
$|I| Q_I F_x(0)=Q_I G(0)$，否则 $Q_I F_x=0$。由于 $\sum_I Q_I=1$ 且方向数固定，得 $F_x(0)=0$。取 $M_0=1,M=x$ 完成 (176.5)。

**实质变化。** 小特征下不需要有限 $p$ 群在系数群中同时环面化。只校准一份足够高阶元，并让独立的野字同时有更高阶。后者吸收了所有格指数及原来 (221) 的有限误差。
