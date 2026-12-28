# N222　任意图作用及任意底特征的严格 Arthur 重数公式

[PDF](N222.pdf) · [TeX](N222.tex) · [证明导读](README.md) · [四卷正文](../) · [大特征外型](N140.pdf)

**研究稿的性质。** 这是依指定原链和下列新增论证得到的全范围候选推导。分裂例外型的坏素数输入采用 Jihao Liu 稿中逐项指明的命题。新增几何专化、全域计数、地方谱比较和返回消失还须独立复核。下文先精确陈述结论，再给合成证明及其前提。若仅采纳原链的原有范围，不能单凭该前提声称已经得到无条件的任意特征定理。

## 一　参数、稳定子和局部模

设 $F=\mathbf F_q(X)$ 为全局函数域，$p=\mathrm{char}(F)>0$。令 $G/F$ 为任意准分裂连通约化群，$J$ 为一份相干内型，允许 $J=G$。取中心自由次数格 $\Xi$、相容的中心字，固定任意 $\ell\ne p$、$\overline{\mathbf Q}_\ell\simeq\mathbf C$ 和相容的 $q^{1/2}$，用几何 Frobenius 约定。次数相位先按 N068 剥离，最终扭回。地方允许野图、野惯性及任意深度。
本文的中心条件按 [N255 (255.1)–(255.3)](N255-full-central-character.md) 执行。在指定格上要求参数中心字平凡，若给定全中心字则要求二者相等。中心不连通时先沿诱导核扩张及正规嵌入取完整的字，再下降到整个 $Z(J)(\mathbb A)$。该字与辅助群无关，在同一严格轨道上相同。

令 $\mathscr H_{\rm disc}^{\rm full}$ 为全丛上所有局部平凡纯内页的离散直和。严格 $b$ 指整个 excursion 代数的一份广义特征标对应的算术半单参数，按 $\widehat G$ 共轭取商。记 $\mathscr H_b(\pi)$ 为其内的不可约 $\pi=\bigotimes'_v\pi_v$ 的重数空间。只读几乎处处球值可能合并不同的 $b$。

令 $\psi=(\tau,\phi)$ 为纯权零的算术半单 $\tau$ 与同它交换的代数 Arthur 轴 $\phi:\mathrm{SL}_2\to\widehat G$，置

$$
 b_\psi(w)=\tau(w)\phi\!\begin{pmatrix}
       q^{\deg w/2}&0\\0&q^{-\deg w/2}
       \end{pmatrix}.
$$

称 $\psi$ 椭圆，当
$C_{\widehat G}(\psi)/Z(\widehat G)^{\Gamma_F}$ 有限。取

$$
 A=\ker^1(F,J),\qquad B=\ker^1(\Gamma_F,Z(\widehat G)),\qquad
 B_b=\operatorname{Stab}_B(b).
$$

沿 [S004](S004-sha-orbits.md) 的页字配对 $\lambda_a(k)=\langle a,k\rangle$，$U_k$ 在 $a$ 页乘 $\lambda_a(k)$，把严格块 $b$ 搬到 $kb$。中性页 $a=0$ 是通常的 $J(F)\backslash J(\mathbb A)/\Xi$。以下 $b=b_\psi$。

用导群单连盖 $K\to\widehat G_{\rm der}$，取 $\operatorname{Ad}\psi$ 中央化群在 $K$ 的逆像。即保留那些 $s\in K$，其在 $\widehat G$ 的像 $\bar s$ 同全域 Arthur 轴交换，且

$$
          c_s(w)=\bar s\,\tau(w)\bar s^{-1}\tau(w)^{-1}
                                             \in Z(\widehat G).
$$

此余圈在导中心有限像内。令

$$
 S_0=\{s:[c_s]=1\},\qquad S=\{s:[c_s]\in B\},\quad
 \kappa(s)=[c_s],\qquad
 1\to S_0\to S\xrightarrow{\kappa} B_b\to1 .                       \tag{222.1}
$$

这些群取精细形式，保留 $K$ 的中心。由 [S013 §§一二](S013-refined-centralizers.md)，这是 (64)–(65) 的内在表述。确可在 $z$-扩张上取代表，中心上局全核由 S004 (13) 不变。某个稳定元若只在严格 $b$ 上给共轭，S013 的同分级开轨唯一性使共轭可以选成保持整个增强，从而给末箭头的满射。椭圆时群均有限。

记 $\mathfrak g^\vee_{-1}$ 为 Arthur 对角权 $-1$ 的伴随 Lie 空间，带 $\tau$ 和图作用。沿原 R23 及 N059，令

$$
 \epsilon_\psi(s)=\det\!\left(s\mid
     H^1(\bar X,j_*\mathfrak g^\vee_{-1})_{F_{\rm ss}=\sqrt q}\right),
$$

其中 $j$ 为未歧开嵌入，取全广义本征空间。这是 $\{\pm1\}$ 字。因中心交换差在伴随表示上平凡，定义通于 $S$。

地方按 S013 (67) 同时作 Weil–Deligne 化及相容的 Deligne 轴选择，保留 Arthur 轴。由 [N191 §二](N191-elliptic-dimension-all-p.md) 取带实际内型荷的地方真模。具体令 $X_v=e_{D,v},Y_v=f_{A,v}$，用 $j_{X_v}$ 表示过 $X_v$ 的分次 Slodowy 片，$C_v$ 为分次作用群，$\ell_{Y_v}$ 为与 $Y_v$ 配对的线性函数。置

$$
 \mathcal M_{\psi_v,\pi_v}=
     H^0\!\left((R\Phi_{\ell_{Y_v}}[-1]\,
       j_{X_v}^*\mathrm{IC}_{\pi_v}[-\dim C_vX_v])_0\right),\qquad
 W_\pi=\bigotimes_v\mathcal M_{\psi_v,\pi_v}.
$$

零函数取原茎。未在相应地方表中的项按零，几乎处处的球位是平凡线。地方化后 $W_\pi$ 为 $S$ 的真模。相干性使导盖中心上的全域荷相消。

## 二　合成命题

在第三节所列输入下，实际离散谱的每个非零严格 $b$ 都有唯一到共轭的椭圆增强 $\psi$，且各处
$\mathrm{LL}^{\rm ss}(\pi_v)\sim(b|_{W_{F_v}})^{\rm ss}$。
若无此增强、无指定中心相容性或地方条件不符，则重数零。其余情形有

$$
 \boxed{\begin{aligned}
 m^{\rm full}_{b,\ell}(\pi)
    &=\dim\operatorname{Hom}_{S_0}(\epsilon_\psi,W_\pi),\\
 \operatorname{tr}(U_k\mid\mathscr H_b(\pi))
    &=\frac1{|S_0|}\sum_{\substack{s\in S\\\kappa(s)=k}}
            \epsilon_\psi(s)\operatorname{tr}(s^{-1}\mid W_\pi)
                                      &&(k\in B_b),\\
 m_{a,[b],\ell}(\pi)
    &=\dim\operatorname{Hom}_S
           \left(\epsilon_\psi(\lambda_a\circ\kappa)^{-1},W_\pi\right).
 \end{aligned}}                                                     \tag{222.2}
$$

这里 $[b]=B b$。$a=0$ 时第三式是 $\dim\operatorname{Hom}_S(\epsilon_\psi,W_\pi)$。普通总离散重数按中心和地方条件相容的不同严格轨道求和，每轨一次。取固定 $\pi$ 时非零项有限。该陈述对每一个预先指定的 $\ell\ne p$ 成立，不另断言跨 $\ell$ 的逐标记典范同构。

若还需区分尖点与剩余，在一处分裂好点 $x$ 取 $\pi_x$ 球值 $t$、任一有 $\pi^K\ne0$ 的相应球层。记 $D_K$ 为全丛紧支球模，$I_t$ 为该处球极大理想。相应的两个尖点重数为

$$
 \boxed{\begin{aligned}
 m^{\rm full,cusp}_{b,\ell}(\pi)&=
    \dim\operatorname{Hom}_{\mathcal H_K}(\pi^K,(D_K[I_t])_b),\\
 m^{\rm cusp}_{a,[b],\ell}(\pi)&=
    \dim\operatorname{Hom}_{\mathcal H_K}
          (\pi^K,\operatorname{pr}_a(D_K[I_t])_{[b]}),\\
 m^{\rm res}&=m^{\rm disc}-m^{\rm cusp}.
 \end{aligned}}                                                     \tag{222.3}
$$

最后一式分别在两套标号上取。由 [N221](N221-cuspidal-socle-and-residual-rank.md) 第三节也可用连接同态像直接计算剩余。在 Arthur 轴平凡时剩余为零。非温时 (222.3) 多用紧支球模，尚没有只凭局部分量群抽象维数区分两部分的断言。
按 [P261](P261-finite-spherical-cusp-kernels.md)，已知固定层的 Siegel 支撑界时，只需在有限支撑集上列出球矩阵，保留一步可达的全部外部行，便可计算 $D_K[I_t]$。后续的严格投影及表示等型仍使用相应算子。

## 三　推导及其前提

下面区分三类材料。原项目 R、L、SG、T 及其整理卷只在原有量词内采用。取自 Jihao Liu《Global Langlands functoriality over function fields》（liuxiv-2612.0205v1）的命题逐项列于 [N205](N205-liu-positive-vertices.md)。其余跨特征或跨图推广由本项目新稿承担。合成命题需要这些引理的数学结论，不能仅以目录有文件为由假定它们已通过审查。

**第一步，实际空间和候选增强。** [S001](S001-discrete-excursions.md) 由闭图给离散等型上的严格作用及逐处相容。[S003](S003-integral-Satake.md) 用任意指定系数的整性恢复算术连续性。[N018](N018-global-strict-enhancement.md) 以 N012、N014、N017、N019 的实际离散原子比较为输入，由同一严格开轨给纯零部分及唯一轴。此时不预设椭圆性。一般中心涉及的紧支映射取 [N232](N232-compatible-deep-models.md)–[N234 (234.1)](N234-proper-excursion-pullback.md) 的共尾深层、有序有限性及直接拉回。

**第二步，先做分裂全域泛数。** [N206](N206-split-AW-every-root.md) 的关键输入如下。

* 严格下界来自经典 P083、例外良素数 P093、$G_2/3$ 的 N141 及 [N204](N204-framed-whittaker-criterion.md)–[N205](N205-liu-positive-vertices.md) 的十对坏素数。后者使用指定顶点、正则开集和非零算术迹，再用有理框 Fourier 判别。没有调用 Liu 稿中带 Weyl 群阶限制的整份几何等价。
* 全未歧球上界 $U$ 是 [N227 (227.3)](N227-koszul-spherical-bound.md)。现采用 [N223](N223-universal-spectral-projector.md) 的通用谱投影、[N224](N224-diagonal-for-toral-center.md) 的普通对角、[N225](N225-balanced-trace-arithmetic-action.md) 的平衡迹和 [N226](N226-spherical-rotation-before-lattice.md) 的旋转，最后用有限个球方程的 Koszul 复形。所需特征零几何等价和带参 Hecke 交换见 N223。此论证替代 N145 的保紧、精细对角和 Verdier 商路线，并保留 [P244](P244-specialization-transpose.md)–[P250](P250-spherical-upper-review.md) 中的整模型及闭纤维计算。复核后的精确核及配对取 [P280](P280-spherical-upper-audit.md) 所列 P273–279 的加强形式。
* 关于 $U$ 的另一验证见 [N243](N243-twisted-fixed-stack-and-retraction.md)–[N247](N247-weak-spherical-all-centers.md)，含任意中心及常数域扭曲。[N248](N248-strict-unramified-equality.md) 的空级重数与 [N252](N252-whole-arithmetic-elliptic-component.md) 的整支几何等价是另循该文指定标签输入得到的推论，不作为本步前提。
* 野层下降用 [P272](P272-all-p-wild-descent-summary.md) 及 P262–271，补足 N206 §三。先在全部根系上作惯性幺幂端点，再在保总像的单素幂循环塔下降。第二中心的素于该素数部分用代数字，非素于部分由指数排除。每层非负差只须提取恒等项。所得 (206.2) 包含全域泛副本存在及逐严格泛数一。次序避免分裂 $E_7$ 的起点依赖外 $E_6$ 的待证公式。

**第三步，普通比较和整迹。** [N179](N179-outer-ordinary-all-p-inputs.md) 接 P166–179 的普通计数、主稳定式与低群转移，包含 $S_3$ 试旋。对两种试旋采用 [N242](N242-triality-return-without-variable-level.md) 及 [P289](P289-ordinary-to-local-audit.md) 的次序，先在分离条件下用 (178.5)，再将一般试旋的逐严格泛数用于二次外 $E_6$ 的全部非中性首边。N185–188 的实际整迹、共轭频率及地方比较先给有定值的普通式。N189 使用指定分裂点的辅助惯性和整迹插值回到严格参数，N190–191 给地方真表和上述正规模。所需地方分级归诱及算子输入含 N118–122、N211。由 [N207 §一](N207-elliptic-Liu-all-types.md) 得 (207.1)，这是实际离散加孤立返回的严格等式。

**第四步，非椭圆消失。** 按 [N110 §四](N110-elliptic-ordinary-assembly.md) 及 [N237 §一](N237-central-descent-in-order.md)，非椭圆消失只须在正规补全的简单槽上对真母作秩归纳。用于自扭反演的辅助群只需它们在椭圆头上的普通严格式。[N111](N111-positive-root-and-toral-reduction.md) 消去不相关母、有连通根、无椭圆返回三类。余下连通环面 $T\ne1$，要对每个普通坐标消去

$$
 d_\pi=\frac1{|Q|}\sum_{(\operatorname{Lie}T)^q=0}
       \frac{\operatorname{tr}P(q)-\operatorname{tr}\rho(q)}
            {\det(1-q\mid\operatorname{Lie}T)}\in\mathbf Z_{\ge0}.
$$

两真模同维。单凭同维与非负整数性不足以推出为零。按绝对简单槽的稳定子定义域，使用下表。

| 根系和返回图 | 所用证明 |
|---|---|
| 经典型，含二次外 $A,D$，以及 $G_2$ | [N195](N195-classical-and-G2-all-p.md) |
| 分裂 $F_4,E_6,E_7,E_8$ 和相干内型 | [N218](N218-split-exceptional-nonelliptic.md)，含 N208–217 的替代论证 |
| 三次、六次试旋 $D_4$ | [N219](N219-rank-three-character-and-triality.md) |
| 二次外 $E_6$ | [N220](N220-quadratic-E6-all-p.md)，标量分支见 [N228](N228-orthogonal-cuspidal-gap.md)–[N231](N231-geometric-lift-by-mother.md) |

这穷尽不可约根系和图作用。置换不同绝对槽由稳定子及限制标量处理，不限制整个拆群可解。环面无待消去的真母。由 [S022 §五](S022-conditional-multiplicity-theorem.md)，若一般中心实际离散项非零则可提升为各槽实际离散来源，环面项给相合的中心头。所有这些来源已椭圆，而在共同中心变换及下降中椭圆性保持。这也排除了一般中心上可能另有的非椭圆离散标签。

**第五步，椭圆等式和页字。** 椭圆头不可能有真母的孤立返回，因为其增强会中央化额外中心方向。于是 (207.1) 只留实际离散。取 [N237](N237-central-descent-in-order.md) 的有符号版本。先用 S011 逐槽截取真正可提升的支撑，再按每个自扭补全的普通式及字符正交得到全部陪集迹。补全次数与分母由 (237.2) 抵消。限制标量时用 [N238](N238-torus-with-prescribed-cocycle.md) 的辅助环面（取 [P290](P290-preserving-global-class.md) 的常数扩张证明）、[N239](N239-rigid-pairing-by-ordinary-tori.md) 的刚性修正和 [N240](N240-Shapiro-for-ordered-rows.md) 的有序行乘积，分别检查精细群阶、内型荷和行列式字。N207 §二 说明局部有符号行可替成真模。确 $t_A=\phi(-1)$ 的单连轴提升在 $S_0$ 中且中央于 $S$。先投影到

$$
             W=\operatorname{Hom}_{S_0}(\epsilon_\psi,W_\pi).
$$

若 $W=0$，每一陪集平均都为零。否则单位陪集的非负性迫总号乘 $\epsilon_\psi(t_A)$ 为一。于是得到 (222.2) 前两式。

为核对第三式的逆号，令 $k$ 在 $W$ 上由任意升 $s$ 作用成 $\epsilon_\psi(s)^{-1}s$。第二式恰为 $W^\vee$ 在 $k$ 上的迹，故实际重数空间的稳定子表示为 $W^\vee$。轨道和的投影在 $a$ 页取 $\lambda_a$ 等型，即在 $W$ 上取 $\lambda_a^{-1}$，给第三式。特别

$$
   \sum_{a\in A}m_{a,[b],\ell}(\pi)
      =[B:B_b]\,m^{\rm full}_{b,\ell}(\pi).
$$

这与全丛严格轨道上的总维数相合。参见 [N235](N235-odd-wild-page-stabilizer.md)–[N236](N236-whittaker-check-of-odd-page.md)，在奇阶稳定子的野分歧剩余谱上两端逐页重算。最后 (222.3) 由 N221 证明，与此处中心和页字取法相容。

## 四　复核的优先级

1. $U$ 的专化像、紧支转置、对角核和 Frobenius 迹比较。即使接受分裂大特征原链，仍须检验这些论证能否去掉底特征限制。
2. 非中性普通行到严格整迹的转换，特别是野层的普通泛数、公共因子与严格同伴插值。
3. 例外型换旗和外 $E_6$ 同母比较。N228 补足纯图旗无其余外墙的推理，N229 重算相对符号，N230 由全域标量收缩校准原点，N231 只对实际离散母张量使用幺正性。仍须复核所用实管分级模型及 N135 的全域化输入。N217 的格核验仅承担根表穷尽。
   另见 [P302](P302-E6-comparison-audit.md) 的第二轮核验和仍用到的上游输入。P296–301 中单独处理了有限商全域化、纯图上的指数二换群以及实际低件的交叉乘法。

4. 一般中心换域使用新增的 N238–240，须复核整格、全域内型提升及局部正规行的刚性配对。N235–236 检查的是准裂情形的非实页字，不承担这一项内型比较。
   取 [P290](P290-preserving-global-class.md)–[P295](P295-Shapiro-checkpoint.md) 的同一环面证明，覆盖全部 $c_s$ 及两轴上的群角色。

这些核验与独立专家审稿并不等同。本文给出的全范围结论以第三节所列证明输入为条件。
