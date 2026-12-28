# P127　带轴的中性 Euler 矩阵，先提取非中央频率

沿 [P123](P123-WD-noncentral-bound.md) 的分裂模板、好素数及较少根的归纳假设。固定当前椭圆完整温标记 $\Phi=(u,\iota)$，先扭至 $u$ 有限像。记 $A=C_K(\Phi)/Z$，$\Pi$ 为此标记的一切实际温件，皆平方可积模中心。

**命题。** 对每个 $\rho\in{\rm Irr}A$ 有同一整矩阵 $M_\rho$，行、列均以 $\Pi$ 编号，使

$$
 \begin{split}
     M_\rho^\mathsf t X_s&=\chi_\rho(F(\bar s))X_s
                                  &&(\bar s\ne1),\\
     M_\rho^\mathsf t U_\delta&=(\dim\rho)U_\delta
                                  &&(\delta\in\Pi).
 \end{split}                                                       \tag{127.1}
$$

第二式亦对 [P122](P122-WD-cyclic-weak-Jacquet.md) 的每份 $U_\delta$ 乘保标记的有限阶交换商字成立。$F$ 是 [P126](P126-tame-probe-third-moment.md) 的共轭类置换。这里不要求当前 $\Pi$ 已取满，也不要求它的泛件唯一。

## 1　与方向无关的局部矩阵

复用原稿第十二章 (12.2)–(12.13) 的构造，取中性荷。为标明此处用的范围，写出具体输入。令

$$
       R=Z_D(r),\quad V=\mathfrak d(r=|\cdot|),\quad
       N=d\iota(e),\quad R_N=Z_D(\Phi), \qquad
       r(w)=u(w)\iota(d(|w|^{1/2})).
$$

$V$ 指伴随表示中按绝对值变化的子空间，$e$ 为升元。$R\cdot N\subset V$ 开，稳定子确为 $R_N$，因为固定对角与升元就固定降元。按原引理 12.4，在开轨用齐性丛、向仿射空间延拓和用负对角分次的有限等变自由解消，得

$$
                  [\rho^\vee]=\sum_j a_j[E_j|_{R_N}]
$$

于中性表示环中。将 $E_j$ 嵌入中央权零的 $D$ 表 $W_j$。取一份 Weil 元组使其 $r$ 值生成像，按同一闭轨延拓投影至 $D$ 等变矩阵 $f_j$。取 $Z(G)(k)$ 内满次数格 $\Xi$，先定其在给定中央字核中。以 $i$ 为中性开层，$\alpha\in\Pi$ 直接取在 $G(k)/\Xi$ 上，记

$$
 \begin{split}
    A_j(\alpha)&=\operatorname{im}
         \big(p_j(\mathcal F_j): T_{W_j}i_!\alpha\to T_{W_j}i_!\alpha\big),\\
     M_\rho(\pi,\alpha)&=
            \sum_j a_j\,\operatorname{EP}_{G(k)/\Xi}(i^*A_j(\alpha),\pi).
 \end{split}                                                       \tag{127.2}
$$

$\mathcal F_j$ 是矩阵游程，$p_j$ 为广义特征值一投影多项式。原 (12.12) 的 Cayley–Hamilton 只需在普通输入 $\alpha$ 上标量游程取 $r$ 值。紧性、可容性和取格的相容性用原 (12.2)–(12.7)，它们只用中心格平移、非基本 Newton 母额外次数、层生成元和 [HP 附录 B](https://math.mit.edu/~sdlh/papers/hp.pdf)。特别 (127.2) 为整数。这里以及下面采用原证明链的几何比较输入，没有把 $A_j(\alpha)$ 假定为普通表示。

## 2　一处未知的普通重数

固定 $s\in C_K(\Phi)-Z$，令 $K'=C_K(s),\ B=Z(K'),\ \bar B=B/Z$。在低群补全按 P123 §二 布置 $v$，另取驯椭圆位置 $x$，其高端惯性 Weyl 自由。最后取满导所需的 $w$ 为低 Coxeter，其高端惯性也 Weyl 自由。$x,w$ 余域均充分大。可用 P126 §一 的中央字调整。为使 **$v$ 处固定为同一 $\Phi$**，在 $\mathbf F_q(t)$ 上把 $v$ 取有理点，在按 P005 §三 规定各单位字之后，利用 $v$ 的素元作全域中心次数截面，使其中央值准确。补全中心是分裂环面，故每个坐标均可这样取。若实际指定件另需一次未歧扭来配合，可保持 $v$ 处原件不变，只扭其它处。所得严格高来源 $\sigma$ 在其球弱类唯一，$C_K(\sigma)=B$。完整的 $v$ 处标架在 $D'$ 内对齐，故 $\bar B\subset A$ 按当前包含读。

在 $x$ 记驯标签 $j_\nu$，$\nu\in\widehat{A_x/Z}$。在 $w$ 取一份含超特殊约化群有限尖型的实际件 $\gamma$。由 [P048](P048-tame-elliptic-count.md) 的顶点构造，可取超特殊标架，椭圆正则约化环面给 Deligne–Lusztig 尖型。先取该尖型的一枚幂等 $e$，再在实际有限表共同深层上以 $eP_we$ 读 $\gamma$ 的一份，按原 R377。由 P126，

$$
                \zeta(t)=X_{\tau_w,t}(\gamma)\ne0
                          \quad(t\in\bar B),\qquad \zeta(1)=1 .
$$

在 $v,x,w$ 外读全部泛维数，借有限表上的矩阵单位实现。按 [P125 (125.1)、(125.3)](P125-restricted-ordinary-comparison.md)，普通重数有

$$
      m(\pi,\nu)=R_v(\pi)+
             \frac1{|\bar B|}\sum_{1\ne t\in\bar B}
                  X_t(\pi)\,\zeta(t)\nu(F_{K'}(t)).                \tag{127.3}
$$

此处 $R_v$ 未知。右边先按 $t$ 的实际元素求和，不把它们在 $A$ 中可能的重复类合并。

## 3　两侧的 Euler 数

置

$$
          Y_t=X_t\zeta(t)\ (t\ne1),\qquad Y_1=|\bar B|R_v .
$$

把中心格取在 $v$，用 §一 的同一 $\Xi$。在 [HP 定理 5.11](https://math.mit.edu/~sdlh/papers/hp.pdf#page=38)、[Lafforgue–Zhu 命题 1.2](https://arxiv.org/pdf/1811.07976#page=3) 的比较中，采用原第十二章命题 12.3 的 $Q_e$。该命题的高 Harder–Narasimhan 层消失在这里仍适用。盘上的线性迭代只用可分加性 Lang 方程，幺根高次商的 lifting 只用 $H^1$ 消失，有限幺根取不变在特征零系数正合。$e$ 来自上述真有限尖型，故全部层上的可容性成立。其后再对 $w$ 作 $eP_we$ 和其余普通读数。$x$ 的椭圆分量消去常数项。

以 $M_\pi^{\rm glob}$ 记有腿重数模在 $\pi\boxtimes g_x$ 及这些外点读数上的普通重数空间。它只在零次，因为单独在 $x$ 用任一限制到 $\bar B$ 的字，返回中性层的谱线已无移位，普通真空零次且半单，见 P126 §二。每个 $\bar B$ 字都可这样检验。由单处返回线的比较，

$$
      \dim (M_\pi^{\rm glob}\otimes\nu)^{\bar B}=m(\pi,\nu),
       \qquad {\rm tr}\big(F_{K'}(t)\mid M_\pi^{\rm glob}\big)=Y_t(\pi).
                                                                    \tag{127.4}
$$

末式为 (127.3) 的有限 Fourier 反演。只要求 $F_{K'}$ 是双射，换元处无需它是同态。

现在照原 (12.17)–(12.21)，在 $x$ 用返回投影及读 $g_x$ 一份的矩阵单位。对 (127.2) 取 $v$ 处局部 Euler 配对，普通端读到

$$
                         \sum_\pi M_\rho(\pi,\alpha)m(\pi,\nu).
$$

这里用的是 (12.7) 在**全部**紧源的类等式。$x$ 处只读一层的矩阵迹，不取中心未除格的 Euler 数。另一面先把 $T_{W_j}$ 搬到靶端，得 $p_j(\mathcal F_j)^t$ 的交错迹。全域标记在 $v$ 处未必半单，但局部实际元组的 $D'$ 轨闭包包含选定的 $r$ 元组的一份 $D'$ 共轭。该变形全程固定 $B$，故每个 $t\in B$ 的转置迹仍为 ${\rm tr}(t^{-1}\mid E_j)$，按 $a_j$ 求和给 $\chi_\rho(\bar t)$。这一步只用轨闭包上正规不变函数恒定，见原 (12.20)。普通重数模只有零次，其余 Euler 数为 ${\rm EP}_{G,\omega}(\alpha,\pi)=\mathbf1_{\alpha=\pi}$，由 [P008](P008-pseudocoefficients.md)。因此比较给

$$
       \sum_\pi M_\rho(\pi,\alpha)m(\pi,\nu)=
          \frac1{|\bar B|}\sum_{t\in\bar B}
                Y_t(\alpha)\chi_\rho(F_{K'}(t))\nu(F_{K'}(t)).
                                                                    \tag{127.5}
$$

把 (127.3) 代入，比较每个频率。对 $t\ne1$ 消去非零的 $\zeta(t)$，取 $t=\bar s$ 即得 (127.1) 第一式。未知的 $R_v$ 只占平凡频率。

## 4　单位方向

用 P122 的 $U_\delta$ 自己的全域化，保留 $w$ 的 Coxeter 位置。此时满导给 $B=Z,\ \bar B=1$。无须另选 $x$。仍在 $w$ 取超特殊约化群有限尖型 $e$，有限层读唯一实际件的一份。消去有腿常数项可直接用这个 $e$，在 $w$ 的真抛物归诱取第一主同余后为有限真抛物归诱，由 Iwasawa 和幺根不变得出。也可再投到 $w$ 的椭圆分量。普通及有腿两侧只有 $\bar B=1$ 的一份重数模，零腿即全部，故仍零次半单。原命题 12.3 去掉 $x$ 仍成立，(127.5) 成为

$$
                 \sum_\pi M_\rho(\pi,\alpha)U_\delta(\pi)
                                     =(\dim\rho) U_\delta(\alpha).
$$

这里 $U_\delta(\pi)$ 表坐标。除 $v$ 外全部普通件唯一且泛，由 P102。

最后，取保当前头的有限阶交换商字 $\eta$。在 $G/G_{\rm der}$ 的分裂环面上按 P005 §三 延拓到有限阶自守字，指定 $v$ 的单位值并使 $w$ 未歧，再利用 $v$ 次数一调准其素元值。把原全域化整体乘此字，球弱类、严格来源及实际普通重数按扭一一对应，满导像不变。$w$ 处有限尖型仍可用，$v$ 处的标记和中央字不变，仍用同一 $\Xi$ 和 (127.2)。故同式对 $\eta U_\delta$ 也成立。证毕。

**推论。** 若 P097 的倒数和已给 $V>0$、泛唯一和 $\|V\|^2=|A|$，其中 $V$ 为上述行的自扭平均，则取 $X_1=V$。P123 和 [P124](P124-WD-integral-Euler-matrices.md) 立刻给

$$
           M_\rho e_g=e_{\pi_\rho},\qquad
                 X_s(\pi_\rho)=\chi_\rho(F(\bar s)).
$$

确先用 $M_{\rho^\vee}^\mathsf t$ 套 P124，再由取满后正交基上的特征值转回 $M_\rho$。故整数矩阵与等变开轨提升选择无关，椭圆稳定线也已唯一。推论的倒数和前提仍需在每份上域标记处验证。
