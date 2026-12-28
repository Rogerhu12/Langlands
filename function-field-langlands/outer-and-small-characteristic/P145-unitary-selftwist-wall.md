# P145　外酉槽的二次自扭由一面真实 Plancherel 零墙强制

设 $E/k$ 是有二次图的可分二次域，$\kappa=\kappa_{E/k}$。取 $n$ 偶，$G$ 为 [P101 §一](P101-induced-centres-all-graphs.md) 的 $SU_n$ 补全，中心和交换商均诱导。$n=2$ 导型分裂，可独立按分裂结论处理。令 $L/k$ 是任一循环扩张且 $E\subset L$。取完整椭圆温参数 $\Phi$。本篇采用原链 54db/R473 的任意实际图 Plancherel 除子和 R6029 的平方可积支撑零墙判据，按 [N118](N118-outer-cuspidal-support-and-walls.md)、[O024 §二](O024-general-tempered-stable-lines.md) 所列范围，只用这两个交织输入，不用它们所在篇的待证增强结论。

**定理。** [P095 §三](P095-cyclic-elliptic-lifts.md) 的有效中央自扭群 $B_\Phi$ 在这里至多二阶。若它有非幺元，则任一 $\Phi$ 上的模中心平方可积实际件都被此扭固定。结合 [P144](P144-outer-all-tempered-generic-existence.md)，便有一份自扭固定的泛件。证法直接取更大酉相似群中的真实极大 Levi，不要求其地方包已知，允许 $p=2$ 及任意野二次域。

## 1　转到酉相似群

P101 中 $\mu_n$ 到中心
$\operatorname{Res}_{E/k}\mathbf G_m\times\mathbf G_m$
在两份几何坐标和固定坐标中取
$(\zeta,\zeta^{-1},\zeta^{n/2})$。忘掉最后一份给

$$
             1\to\mathbf G_m\to G\xrightarrow{p_0} GU_n\to1.
$$

确 $SU_n$ 乘标量限制环面的中央推送即 $GU_n$，可在可分闭包按根数据验证。核在 $G/G_{\rm der}$ 中仍为闭嵌入。任一实际件可先用交换商的光滑幺正字使其在核上平凡，因闭子环面点上的幺正字可延拓至整个局部环面。于是它降至 $GU_n(k)$ 的同类离散件 $\pi$，有理点满射由 Hilbert 90。这一步与所有所考察的自扭交换。按中央相容，扭后参数来自 ${}^LGU_n$，在 $K=SL_n$ 上的作用不变。

在几何坐标中

$$
 \widehat{GU_n}=GL_n\times\mathbf G_m,\qquad
 \theta(g,c)=(J_n\,{}^tg^{-1}J_n^{-1},c\det g),\qquad
                           {}^tJ_n=(-1)^{n-1}J_n .
$$

第二对偶因子给实际相似字 ${\rm sim}$。因 $Z(K)=\mu_n$，图反演，[P100 §四](P100-norm-elliptic-isometry.md) 给

$$
       X=H^1(\operatorname{Gal}(L/k),\mu_n)
                               =\mu_n/\mu_n^2 .
$$

范数恒幺，因循环生成元在图上非幺。非平凡类取本原 $\zeta$ 在奇元，投到 $GU_n$ 对偶中的值为 $(\zeta I_n,1)$。取 $a^2=\zeta$，则

$$
       (a I_n,1)\theta(a I_n,1)^{-1}
                   =(\zeta I_n,a^{-n})=(\zeta I_n,-1).
$$

故该类在模板中就是 $(\kappa\circ{\rm sim})\circ p_0$ 的参数。交换商字扭的相容性见 P100。这里只使用此特定群上从商来的字。

## 2　非平凡自扭迫使有奇维块

写 $V$ 为 $GU_n$ 头在 $W_E\times SL_2$ 上的标准 $n$ 维模。由椭圆性，$V=\bigoplus_i V_i$，各项不可约互异、共轭自对偶且配对号统一为 $(-1)^{n-1}$，见 [O044 §一](O044-unitary-elliptic-signs.md) 的线性代数。确成对非自对偶块、错误号重数和正确号多重数都会在 $SL_n$ 中给正维中央化群。

若上述非平凡类稳定 $\Phi$，有 $x\in SL_n$ 交换 $V$ 并满足

$$
                       x\theta_\Phi(x)^{-1}=\zeta I_n ,
$$

其中 $\theta_\Phi$ 为头的一份奇元在导群上的作用，允许将 $\zeta$ 改为同类代表。确共轭者可取在 $K$，由 P095 §四 的标架满性。故 $x|_{V_i}=a\epsilon_i$ 且 $\epsilon_i=\pm1$，因为 $\theta_\Phi$ 在每块标量上反演。由
$1=\det x=-\prod_i\epsilon_i^{\dim V_i}$
必有一份 $V_i$ 的维数 $d$ 奇。

对于该块，其行列式字经 $E$ 的类域论限制在 $k^\times$ 正是 $\kappa$。确共轭自对偶使它在 $N E^\times$ 上平凡。取一奇元 $c\in W_k$，转移到 $W_E^{\rm ab}$ 后为 $c^2$。在每个块上共轭自对偶配对矩阵 $B_i$ 满足

$$
        V_i(c^2)=(-1)^{n-1} B_i\,{}^t B_i^{-1}
$$

至取逆或共轭。可直接把奇元写成 $g\theta$，用 $B=gJ_n$ 和上述图公式求平方，再按各互异块分解。故 $\det V_i(c^2)=(-1)^{(n-1)d}=-1$。$SL_2$ 在行列式上平凡，允许任意轴。

## 3　零墙产生要求的真实等价

以 $V_i$ 对应的 $GL_d(E)$ 离散件记为 $\tau$。只需一般线性群对应的中央字、共轭对偶和离散判据，亦可用分裂 [P132](P132-split-WD-good-prime-elliptic.md) 在 A 型的唯一件。考虑准分裂 $GU_{n+2d}$ 的真实极大 Levi

$$
              M(k)=GL_d(E)\times GU_n(k),\qquad
                         \sigma=\tau\boxtimes\pi .
$$

在超曲两端及余部的分块中，它按

$$
              (a,g)\longmapsto
      {\rm diag}\bigl(a,g,{\rm sim}(g)J_d\,{}^t\bar a^{-1}J_d^{-1}\bigr)
$$

嵌入。因 $J_d$ 的选择只差换框，实际反射交换两端、在余部为恒等至内共轭。因此

$$
         w\sigma\simeq(\tau^c)^\vee
                      \boxtimes\bigl(\pi\otimes
                       (\omega_\tau|_{k^\times})\circ{\rm sim}\bigr).
                                                                  \tag{145.1}
$$


此秩一墙必为 Plancherel 零墙。确在对偶幺根 Lie 代数的第一相对权，限制到 $W_E\times SL_2$ 为

$$
          {\rm Hom}(V,V_i)\ \oplus\
                        {\rm Hom}((V_i^c)^\vee,V)
$$

或同时取对偶。由几何 Levi 嵌入的首末一般线性块互为逆转置，酉相似群的额外对偶标量只在总中心，故没有漏掉相似扭。奇元交换这两个空间，平方由 $W_E$ 给出。第一空间有一维不动线，故连同其交换像给出整个 $W_k\times SL_2$ 的一维不动方向。此处即使根空间约定另有负号，交换的平方在不动线上仍为一。按 R473 或 P144 §二 的 $d_0-d_1$ 计算，正反根的两份贡献使 Plancherel 标量在幺正点有正零阶；第二相对权只能再作非负贡献。

平方可积母的秩一零墙判据遂给 $\sigma\simeq w\sigma$。这是原 R6029 的实际交织结论，亦可从双向交织有极、沿开胞和闭胞的 Jacquet 过滤只在实际反射保持母时才可能有极得到。由 (145.1) 和 §二 的行列式，得

$$
                          \pi\simeq\pi\otimes\kappa\circ{\rm sim}.
$$

拉回并消去先前的共同扭，证毕。此推导没有在更大酉群上预先使用待证的局部分类。
