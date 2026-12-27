# T247　用紧源在 HP 定理中直接读内型真空，不要求边界头椭圆

承 T228–229、T239–245，另用 L272 §2、L273 §1、L274 §1、L284 §1 的几何输入。[Li-Huerta，HP Theorem 5.11](https://math.mit.edu/~sdlh/papers/hp.pdf) 的引用只到普通上同调与核的自然性。关键是把改层的 Hecke 经伴随移到**源上**，使 T242 的实际反标准对象直接出现；无须把一般 $Q$ 投影到基本层或断言一般 $i_!=i_*$。本条不使用 HP Conjecture 6.10。

## 1　准备

取分裂中心连通模板 $G$，$D=\widehat G$，$K=D_{\rm der}$ 单连，$Z=Z(K)$，有限非空 $Y$ 含全部坏处，$J$ 为在 $Y$ 外平凡的实际全域内型。取一批 $b_v\in B(G_{F_v})_{\rm bas}$ 实现 $J$ 的各实际内类，满足 $\sum b_v=0$。存在及可补偿性见 L284。另取 $z_0\notin Y$ 放中心格，取 $Z_0=Y\cup\{z_0\}$，$Z_0-Y$ 为球层，允许进一步加球点。弱类 $\mathscr E$ 如 T228，真实交换投影有限，外侧取其球字。用 $J_Y=\prod_{v\in Y}J(F_v)$，$G_Y$ 类同。按 L273 用中心次数格 $\Xi$ 后工作。


以 $Q=\operatorname{loc}_{Z_0,!} L$ 表 HP 的全域输入，先在 $Z_0-Y$ 取基本中性开限制及固定球层。同记 $Q$ 为作了 $\Xi$ 导出余不变后的对象，中心格作用沿 $Z_0-Y$ 实现，若需要可对每份读取单独作有限 Koszul 锥。对任一有限生成投射 $P$ 在 $G_Y$ 上及 $P'$ 在 $J_Y$ 上，分解为有限个紧诱导之和的直和项。由 HP 5.11、5.7、5.13 及 L273–274、L284 得
\[
 \begin{aligned}
  \operatorname{Hom}(T_{W^\vee} i_{1!} P,Q[j])
   &= \operatorname{Hom}_{G_Y}
                      (P,H^j_{I,W}),\\
  \operatorname{Hom}( i_{b!} P',Q[j])
   &= \operatorname{Hom}_{J_Y}
                      (P',C_c^\infty([J]/K^Y\Xi))\,\delta_{j0}.
 \end{aligned}                                                    \tag{247.1}
\]
所选 $I$ 在每处取一条基腿，$W=\boxtimes W_v$。各边仍保留外侧球 Hecke 的作用。式中 $[J]=J(F)\backslash J(\mathbb A)$，$K^Y$ 表外侧整群。右上是分裂 shtuka 紧支上同调的全 $Y$ 层。第二式与 [HP §6.12 证明前四行](https://math.mit.edu/~sdlh/papers/hp.pdf#page=45) 用法完全一致，该段到引用 Conjecture 6.10 之前只使用 Proposition 2.9 与 Theorem 5.11。取格合法因为每次上同调在取格前按交换次数是自由格模。全 $\mathbf Q_\ell$ 层取 pro-$p$ 不变量并以特征零幂等投影到所需层。


## 2　有限球分量

在任意 (247.1) 空间只取 $Z_0$ 外球 Hecke 作用的有限维子模中对应 $\mathscr E$ 的广义部分。这个操作不需正合，因对箭头只用函子性和保有限直和。对有限生成源 $P$，如此取后与把 $H^j$ 或 $C_c^\infty$ 换成相应有限球分量再作普通 Hom 相同。确取有限个模生成元，球作用与主动处作用交换。一个箭头若生成有限维球子模，则其像的每个向量也如此。反过来箭头由有限个像确定，球作用下由这有限个向量的子模直和控制。下文闭点源亦有限生成，故始终可用同一比较。

在右上只需 $j=0$。有限球子模在尖点上同调内，见 [Xue, §6.3，尤其 Lemma 6.3.3 的证明](https://arxiv.org/pdf/1802.01362)。该处对一处球有限性即排除真常数项。反向有限层尖点上同调有限维。于是可用 [Lafforgue–Zhu，Proposition 1.2](https://arxiv.org/pdf/1811.07976) 的精确广义来源分解。必须保留其对各层次及 $W$ 的函子性，无须把 $A_\sigma$ 先半单化。

在右下 $J$ 可不分裂。有限球向量必尖，直接证明如下。对任何真有理旗 $P_0=M_0N_0$，紧支函数取常数项，在给定所有处的层后，对每个最大紧子代表 $k$ 得母上函数 $c(f)(m k)$。在任一好球处 $u$，选 $k_u=1$，对应母球 Hecke 经 Satake 作用。因为


\[
              L[X_*]^{W_J}\longrightarrow L[X_*]^{W_{M_0}}
\]
有限，母球 Hecke 轨亦有限。任一 $M_0$ 的有理中央余标 $a$ 在 $u$ 的平移之轨有限，故真常数项非零时，沿该余标在任一侧的次数不能有界。这里的次数可以用 $P_0$ 上 $\chi=\det(\operatorname{Ad}|_{\mathfrak n_0})$ 测量，取 $a$ 使 $\langle\chi,a\rangle\ne0$。

但 $f$ 紧支迫一侧有界。取 $\wedge^{\dim\mathfrak n_0}\mathfrak j$ 中的有理线向量 $v=\wedge^{\rm top}\mathfrak n_0$。若 $n m k=\gamma c z$，$\gamma\in J(F)$，$c$ 在固定紧集，$z\in\Xi$，则
\[
   \|(n m k)^{-1}v\|_{\mathbb A}
          =|\chi(m)|_{\mathbb A}^{-1}\|k^{-1}v\|_{\mathbb A}
          =\|c^{-1}\gamma^{-1}v\|_{\mathbb A}\gg1.
\]
范数是各处坐标最大值的积，用有理基，最后由积公式及紧性。故 $|\chi(m)|$ 有上界。沿单处 $\pm a$ 平移到任意一侧，以可逆平移在有限空间上的非零常数项递推即知函数零。变 $k$ 即得尖性。反向仍由有限层尖点有限维。于是真空有限球分量就是所问真实普通尖谱。

## 3　紧箭头传送


给定 T228 的 $r_v=\lambda_v\nu^{x_v}$ 和 $\alpha_v\in\operatorname{Irr}(A_v,h_v)$，$h_v$ 是 $b_v$ 相应内荷。按 T239 §2 选 $D$ 表 $W_v^\vee$ 具有从 $1$ 送 $b_v$ 的中央权，及完备矩阵 $p_v$，其像为 $C_v=C_D(r_v)$ 的表 $\widetilde\alpha_v$。各 $W_v$ 在对角 $Z(D)$ 上总权零，故容许用于分裂 shtuka。记 $p=\boxtimes p_v$，
\[
      I_0=\boxtimes_v I_v^-(\mathbf1),\quad
      I_\alpha=\boxtimes_v I_v^-(\alpha_v),\quad
      n=\sum_v n_{\alpha_v}.
\]
令 $\mathscr H_{\mathscr E}(J)$ 表上节的普通尖点真空。以下在 (247.1) 预合成所给投影，用 $\operatorname{im} p$ 表这项读数，无须先在全部 $H^j_{I,W}$ 上延拓幂等。则
\[
 \boxed{\quad
    \operatorname{im}p\bigm|
      \operatorname{Hom}_{G_Y}(I_0,H^0_{I,W,\mathscr E})
       \ \simeq\
    \begin{cases}
       \operatorname{Hom}_{J_Y}(I_\alpha,\mathscr H_{\mathscr E}(J)),
                                                        & n=0,\\
       0,                                               & n\ne0 .
    \end{cases} \quad}                                             \tag{247.2}
\]
在左端的确切插入规则是 $p$ 在 $T_{W^\vee}$ 上，按伴随在 $T_W$ 上取对偶矩阵。先不说这两个球分量的同构保持全域严格来源。


验证时在各处取 T244 的极小母普遍紧投射 $P_1,P_\beta$，母旗选反标准，$\Lambda$ 的原点对应所需实扭。$T_{W^\vee}i_{1!}P_1$ 与各 $i_{b!}P_\beta[s]$ 在全部 (247.1) 的读取中均有定义。先在 FS 的有限厚化上计算全部幂等。按 (239.3) 及 (244.1)，$p$ 切下的直和是相应 $i_{b!}P_\beta[n_\beta]$ 的若干份。T239 所用幂等为同一组有理代数张量矩阵沿粗点完备后的相容列，故其在 $\mathfrak m$ 零化子上的作用可用模该粗点的任一正则矩阵。具体，取有限元组的粗商 $R_0^D$。由 T239 §2，一个完备矩阵可写成有限多个等变正则矩阵乘粗完备系数之和。对 $P_1$，粗环按 T239 §3 的普遍参数作用，故系数给 $\Lambda$ 元素，(244.1) 与逐阶取值一致。在 \(\mathfrak m\) 零化子上只取这些系数的点值。将每个正则矩阵经 Satake 张量、Weil 元及交织写出，其 FS 与动机的紧箭头比较逐项由 T245 保留。于是得到与预合成完全一致的有限插入。

再用 T244 §§2–3 的实部母泛交织平均 $e$。$e$ 的各项允许半线性，故在两边的共同零化子上取平均，使 (247.1) 上边变为 $I_0$ 的普通 Hom。将 $F_{\widetilde\alpha}e$ 搬过直和后取像，T244 已证明在普通坐标各次均是真实闭点搬运，因而 T242 的 (242.1) 使下边变为 $I_\alpha[n]$ 的读取。


右端只在 $n=0$ 有值，得 (247.2)。因 T245 的传送取反变 Hom，两个方向的相互逆恒等均保留。无需对闭点 $I_0,I_\alpha$ 先作导出 Hom 再取普通 Hom，这两种操作对一般目标并不等价。

**后用的一点。** 当 $n=0$ 时，从真空右端到左端的箭头，可在各共同零化子和普通直和项上写成有限个实际动机紧箭头
\[
           T_{W^\vee}i_{1!}P_1\ \longrightarrow\ i_{b!}P_\beta
                                                                  \tag{247.3}
\]
预合成及普通 Hecke 作用的有限线性组合。确 T245 §3 在零化子上用系数点值。对 $P_\beta[s]$ 若总位移 $s\ne0$，(247.1) 下边读取恒为零。这允许先在积上取总位移，尚无须把各处位移分开。再按基本层紧投射的直和项改为紧开紧诱导，经张量伴随，(247.3) 变为
\[
       w:\ i_{1!}P_{J_1}\ \longrightarrow\ T_W i_{b!}P_{J_0}
\]
的零次向量。$J_1\subset G_Y$，$J_0\subset J_Y$ 为 pro-$p$ 紧开。每个这样的向量可先清分母取整，因有理 Hom 是整 Hom 有理化，见 T245 §2。只有**这个方向**的箭头要和全域游程比较。

