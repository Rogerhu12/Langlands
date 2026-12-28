# P126　三处驯椭圆比较给出一致的共轭类置换

这里给原第十章 (10.13)–(10.14) 的一个中性替代。不预先识别驯辅助点的有序行是否为群字。只要二阶、三阶乘积的平均，便可获得 [P124](P124-WD-integral-Euler-matrices.md) 所需的类置换。

用 [P125](P125-restricted-ordinary-comparison.md) 的分裂模板及较少根归纳假设。固定 $K'=C_K(s)$ 满秩半单，置 $B=Z(K')$，$\bar B=B/Z$。令 $\tau$ 是取值于 $D'=Z(D)K'$ 的驯椭圆纯 Weil 头，在 $K$ 中惯性正则且 Weyl 自由，余域为 $\mathbf F_{q^n}$。只使用 $n$ 充分大的辅助点。记 $A_\tau=C_K(\tau)$，它交换，$B\subset A_\tau$。令

$$
       j_\nu=\nu^\vee*g_\tau,\qquad
       \nu\in\widehat{A_\tau/Z},\qquad
       c^\tau_\nu(t)=X_{\tau,t}(j_\nu),\quad t\in\bar B ,
$$

其中 $X_{\tau,1}=L_\tau$。中性作用给零移位双射，由 [P110](P110-wild-generic-column-rank.md) 和 [P056](P056-tame-stable-all-q.md)。标记先使有限像。以上各数和标号不受未歧中央字的同步扭影响，谱端用原 L441 §四 的秩一 Hecke 比较，普通端由匹配环面上的字相同。

**结论。** 存在集合双射 $F_{K'}:\bar B\to\bar B$，与辅助点无关，使

$$
                      c^\tau_\nu(t)=\nu(F_{K'}(t)).                \tag{126.1}
$$

它保持单位元，和共同共轭及相关中心包含相容。因而在每个椭圆完整标记的 $A=C_K(\Phi)/Z$ 上，

$$
                   F(\bar s)=F_{C_K(s)}(\bar s)                   \tag{126.2}
$$

是保持中央化群阶的共轭等变双射。不主张它在 $A$ 上是群同态。

## 1　同时布置若干处

给至多三份这样的辅助点 $\tau_i$，皆落在同一 $D'$ 中。取 $\mathbf F_q(t)$ 上相应次数的互异点，次数充分大便允许同一个地方域的三个副本。按 [P108](P108-tame-elliptic-directed-edge.md) 正规补全 $H\subset B^+$，此处 $\widehat H=D'$。各 $\tau_i$ 取驯提升，由 [P048](P048-tame-elliptic-count.md) 取实际超尖。按 [P005 §三](P005-general-center.md) 同时指定它们，允许未歧有限阶扭。这些扭经 $B^+$ 的有理字赋值格，故对偶值在 $Z(\widehat{B^+})^\circ$，投到 $D'$ 后在 $Z(D')^\circ=Z(D)^\circ$，并不修改上文的普通数表及谱标号。按 [P007](P007-full-image.md) 再取一处 Coxeter，主处以外只测泛维数。满导像给

$$
                      C_K(\sigma)=Z(K')=B .
$$

推高球弱类严格唯一，由 P108 §二。高端各保留处标记可在 $D'$ 内分别对齐，搬运不改 $B$ 的各元素。这一构造也适用于两组不同次数、不同惯性值的混合比较。

按 P125 两式，高端在这些位置实际取 $j_{\nu_i}$，其余全读泛维数的尖点重数为

$$
               m(\boldsymbol\nu)=
                   \frac1{|\bar B|}\sum_{t\in\bar B}
                                  \prod_i c^{\tau_i}_{\nu_i}(t).   \tag{126.3}
$$

这些位置全为驯椭圆，已知低群和当前高群的稳定线及多头直和。这里 $t=1$ 时用了 $L_\tau$ 在每一坐标均为一。

## 2　同一重数的中性腿计算

按 P110 §§二三 使用 [HP 定理 5.11](https://math.mit.edu/~sdlh/papers/hp.pdf#page=38)、[Lafforgue–Zhu 命题 1.2](https://arxiv.org/pdf/1811.07976#page=3) 及原 L273–274、L284、L303 的基本层、格与矩阵相容。中央满次数格在这些保留处之外，在保留处仅作中性腿，按各驯椭圆分量投影。任一处给常数项消失。每个 $\bar B$ 字延至任一 $A_{\tau_i}/Z$，故单处返回谱线的计算已证明重数模的所有字空间均零次且普通半单。外点泛数用 P110 §三 的有限张量矩阵单位读取。

在保留各处的 $g_{\tau_i}$ 上，取外点泛读数后的普通重数模为 $M_g$。任取一处 $i$ 施返回谱线，得

$$
      \dim(M_g\otimes\nu)^{\bar B}
             =m(1,\ldots,1,\nu,1,\ldots,1).
$$

平凡字处维数一由 P093。对全部 $\nu$ 求和，[P109 (109.1)](P109-one-tame-place-mass.md) 给总数 $|A_{\tau_i}/B|$，恰好等于限制到 $\bar B$ 平凡的 $\nu$ 个数。因此 $M_g=\mathbf1$。对全部保留位置同时施返回谱线，依张量和融合的相容性得

$$
       m(\boldsymbol\nu)=
             \mathbf1_{\prod_i\nu_i|_{\bar B}=1}
          =\frac1{|\bar B|}\sum_{t\in\bar B}\prod_i\nu_i(t).         \tag{126.4}
$$

只用了中性荷。特别 $j_1=g_\tau$，因为单位谱线恒为恒等。

## 3　二、三阶矩阵

固定 $\tau$，令 $C=(c^\tau_\nu(t))_{\nu,t}$，$V=(\nu(t))_{\nu,t}$，分别以 $C_t,V_t$ 记列。由 (126.3)–(126.4) 在两个及三个同一副本有

$$
       CC^\mathsf t=VV^\mathsf t,\qquad
                  \sum_t C_t^{\otimes3}=\sum_t V_t^{\otimes3}.
$$

$V$ 满列秩，因为全部字都能限制得到。$V^\mathsf t$ 满射，故 $VV^\mathsf t$ 的像正是 $V$ 的像。于是 $C$ 也满列秩且 $C=VP$，$P P^\mathsf t=1$。取左逆后第二式说明 $P$ 保持对角三阶张量。标准对称双线性型非退化，对角三线性型是逐坐标乘法和此双线性型的配对。因此 $P$ 是 $\mathbf C^{\bar B}$ 作为逐坐标乘法代数的自同构，必置换原始幂等元。即得 (126.1)，而且由 $c^\tau_\nu(1)=1$ 有 $F_{K'}(1)=1$。

对另一个 $\tau'$ 同样有 $C'=V'P'$。混合两处给 $C(C')^\mathsf t=V(V')^\mathsf t$，满列秩迫 $P(P')^\mathsf t=1$，故 $P=P'$。于是比较不依赖选用的辅助点。无需假定 $C$ 的项先已为单位根。

## 4　从各中心到整个分量群

对任一 $t\in B$，置 $H_t=C_K(t)$。有 $K'\subset H_t$，且 $Z(H_t)\subset B$，后一包含由 $Z(H_t)\subset C_K(K')=B$。同一辅助点也落在 $Z(D)H_t$，仍椭圆、惯性 Weyl 自由。故 (126.1) 在 $Z(H_t)/Z$ 上的限制就是 $F_{H_t}$。共轭相容则用同时搬动辅助点标架并注意 $j_\nu$、$X_{\tau,t}$ 的定义均按此搬运。

现在取任一 $\bar s\in A$。因 $\Phi$ 椭圆，$H_s=C_K(s)$ 满秩半单，且 $Z(H_s)\subset C_K(\Phi)$。故 (126.2) 落在 $A$ 中。若 $\bar t=F_{H_s}(\bar s)$，取 $t\in Z(H_s)$ 提升，则 $H_s\subset H_t$。刚才的限制相容给 $F_{H_s}$ 在 $Z(H_t)/Z$ 上为一份双射。由单射性，$\bar s$ 也在该子集中，故 $H_t\subset H_s$。于是 $H_t=H_s$。沿同一中心的逆置换给出 (126.2) 的逆。共轭等变双射保持每一点的整个作用稳定子，特别保持 $C_A(\bar s)$。这对多简单因子也成立，不需要先求各因子的幂次。
