# P099　循环扭 Euler 测试与椭圆内积

沿 [P098](P098-cyclic-twisted-characters.md)，取 $G/k$ 准分裂，物理中心 $Z_G$ 为诱导环面，允许为一。写 $H=G(L)$，$Z_L=Z_G(L)$，$J=G/Z_G$。此时 $J(L)=H/Z_L$。令 $\omega$ 为 $Z_G(k)$ 上光滑幺正字，$\omega_L=\omega\circ N_{L/k}$。取 $V,A_V$ 和 $W,A_W$ 如 P098，中央字均为 $\omega_L$。记

$$
 e_\theta(V,W)=\sum_i(-1)^i\operatorname{tr}
       (\theta\mid\operatorname{Ext}^i_{H,\omega_L}(V,W)).
$$

作用约定在 $\operatorname{Hom}$ 为 $a\mapsto A_W a A_V^{-1}$。有限维性及有界性由 [P008 §一](P008-pseudocoefficients.md) 的有限投射分解得出。

## 1　几何内积的定义与结论

对 $\bar y\in J(L)$，要求 $N(\bar y)$ 在 $J$ 强正则半单。记

$$
    I_{\bar y}=\{h\in J(L):h^{-1}\bar y\theta(h)=\bar y\}.
$$

它是一份 $k$ 环面的点群，在可分闭包上按槽消去中间元即可看出。称 $\bar y\theta$ 椭圆若 $I_{\bar y}$ 紧。对椭圆元取该群的概率 Haar。若 $y$ 为 $\bar y$ 任一提升，则

$$
                       \overline{\Theta_{V,A_V}(y)}\,
                                   \Theta_{W,A_W}(y)
$$

不依赖提升。扭共轭亦不改变此值。

按下列约定在椭圆轨空间上积分。每个扭有理轨的方向取 $I_{\bar y}\backslash J(L)$ 的商量，横向取使 $J(L)$ 的 Haar 等于横向与轨上测度乘积的量 $d\nu_\theta$。所取 $J(L)$ Haar 在这一定义中抵消。可按小片构造，见 §四。则

$$
 \boxed{\qquad e_\theta(V,W)=
     \int_{\rm ell/\theta}
          \overline{\Theta_{V,A_V}(y)}
                      \Theta_{W,A_W}(y)\,d\nu_\theta(\bar y).\qquad} \tag{99.1}
$$

右边绝对收敛。扩张到虚行时约定对第一变量共轭线性。不要求 $p\nmid d$，不要求 $Z_L/Z_G(k)$ 紧。

## 2　扭分支的有限投射迹

取 $\widetilde H=H\rtimes\langle\theta\rangle$，有限群取概率 Haar。$Z_L$ 在此群中正规，所取字在全群共轭下不变。故固定字的 Hecke 代数、紧开平均和投射分解仍有意义，所有卷积对 $Z_L$ 商取。实际上这是 $\widetilde H/Z_L$ 上带一份乘子线的卷积。$Z_L$ 对约化楼逐点作用平凡。

取足深的普通楼系，从各维 $\widetilde H$ 胞腔轨各取一代表 $\sigma$，写 $\widetilde H_\sigma$ 为集合稳定子，$\tau_\sigma=V^{U_\sigma^{(e)}}\otimes\epsilon_\sigma$。沿 P008 (P8.3) 的公式取

$$
 f_V(z)=\sum_\sigma
      \frac{(-1)^{\dim\sigma}\mathbf1_{\widetilde H_\sigma}(z)}
       {\operatorname{vol}(\widetilde H_\sigma/Z_L)}
                  \operatorname{tr}\tau_\sigma(z^{-1}).
$$

Meyer–Solleveld 的正合链在 $\widetilde H$ 下仍等变，且每个稳定子模 $Z_L$ 紧。有限商贯入不动向量正合，故该函数在任一 $W$ 上的迹是 $\widetilde H$ 固定字的 Euler 配对。把 $W$ 扭以循环商的所有字，以有限 Fourier 反演分别比较轨积分前的迹和扩张上的群平均，得到

$$
            e_\theta(V,W)
              =\int_{J(L)} f_V(y\theta)\Theta_{W,A_W}(y)\,d\bar y .
                                                                    \tag{99.2}
$$

确 $\widetilde H$ 上的扩张等于 $H$ 上扩张的有限群不动部，因有限指数限制保投射。每个分支的 $1/d$ 和群平均中的 $1/d$ 正好相同。被积函数沿 $Z_L$ 不变，在商上局部绝对可积由 P098 及光滑环面核的局部截面得到。支撑模中心紧。

## 3　非椭圆扭轨的消失

取强正则的 $\bar y\theta$。对任一提升 $y$，函数

$$
              h\longmapsto f_V(h^{-1}y\theta(h)\theta)
$$

经 $J(L)$ 下降。若 $\bar h\in I_{\bar y}$，则提升作用只添 $z\in Z_L$，且 $N(z)=1$。确有序积的原像和 $N(z)$ 倍共轭，而在伴随商上的共轭者中央化强正则元，只能在其极大环面中，提升后仍在环面。因此 $\omega_L(z)=1$。于是可以在 $I_{\bar y}\backslash J(L)$ 积分，提升 $y$ 的改变只添逆中央字。轨积分绝对收敛，因为在 $J$ 的限制标量上，几何轨闭且稳定子是光滑环面。几何上先把有序积以外的各槽消去，闭性归于普通半单轨。光滑轨映射使各个有理轨在有理点中开闭。故紧支撑只遇轨的紧部分。

非椭圆时，在 $I_{\bar y}$ 取非零分裂余标，乘一个整数后可在 $G_{\rm der}$ 的相应环面上提升为余标。这可在各绝对槽上经有限等源取有理余标的唯一升，故保持扭作用。取其抛物及 Levi，按 P098 §三 化为 $\theta$ 稳定的标准对，扭元移到 $m\theta\in M(L)\theta$。记

$$
                 \widetilde M=M(L)\rtimes\langle\theta\rangle,\quad
                 \widetilde P=\widetilde M N(L).
$$

在 $M(L)$ 的有理字赋值格上可沿此余标取非零的 $\theta$ 不变线性函数，杀 $Z_L$，在中心非零。具体用 $P$ 幺根的模字取赋值后除以像的正生成元，得到

$$
              l:\widetilde M\longrightarrow\mathbf Z
$$

满，$l(\theta)=0$。

将 [P009](P009-jacquet-projective.md) 用于 $\widetilde H,\widetilde P$。说明两个修改。首先取普通特殊极大紧开 $K\subset H$，则 $\widetilde H=\widetilde P K$，无需 $K$ 受 $\theta$ 保持。对一项投射幂等，右正则诱导的矩阵 (P9.4) 仍按 $K/U$ 写，唯一变化是 $m$ 现在跑 $\widetilde M$，模字取 $\widetilde P$ 的模字。左协变用的 $\widetilde P\cap K=P(L)\cap K$ 不变。故常数项的迹类仍是 Jacquet 后的交替投射类。此处 Hecke 双模只要求 $\omega_L$ 在共轭下不变。

其次，$M$ 的分裂中心在 $L$ 上可能增加不止一维。故对 $\widetilde M_0=\ker l$，P009 §二 的限制分解按如下修正。记 $E$ 为 $M(L)$ 的赋值像格张实数后模去 $Z_L$ 方向，再取 $l$ 的核。用 $\theta$ 不变内积取等变投影到 $E$。群 $\widetilde M_0$ 在 $E$ 以赋值平移及有限线性作用，在 $M(L)$ 约化楼上按通常作用。中心在前者有满格平移，因为 $Z(M)(L)$ 的赋值像在全格指数有限，和 $\ker l$ 相交再模去 $Z_L$ 的满秩像仍为满格。取兼容中心平移、全赋值平移及有限线性作用的局部有限多胞剖分，可用一份格基坐标的整超平面及其有限旋转的共同细分。

在楼与 $E$ 的积上取链，楼上用 $r_P V$ 的普通系数系，实向量空间方向用常系数。取总复形仍为正合分解，因额外空间可缩。胞腔稳定子模 $Z_L$ 紧，确楼稳定子模 $Z(M)(L)$ 紧，额外平移被胞腔稳定及 $l=0$ 约束，剩余中央赋值模 $Z_L$ 有限。胞腔轨数有限，因约化楼上的 $M(L)$ 轨有限，降到 $\ker l$ 后仍有限，可由中心的 $l$ 像有限指数看出，再用中心在 $E$ 上的满格。故这给出 $(r_PV)|_{\widetilde M_0}$ 的有限生成投射有限分解。按 P009 §二 的平移短正合列，$r_P V$ 的交替投射类为零。

综上 $f_V^{\widetilde P}$ 为交换子之和。对 $m\theta$ 的扭轨积分取在 $\widetilde M$ 上且在其它分支取零，是一个迹泛函。确它在 $M(L)$ 下共轭不变，也在 $\theta$ 下不变，因 $m\theta$ 与 $\theta(m)\theta$ 经 $m$ 搬运。稳定子 Haar 不添模量，可用搬运在稳定子上的合成等于 $m\theta$ 对自身中央化群的恒等作用验证。卷积交换子消失由 P009 §三 的同一变量替换得到，沿正规群 $Z_L$ 的因子在乘积中抵消。因此常数项的扭轨积分为零。原群到常数项的扭轨下降只多一个非零因子，沿幺根的三角式线性部改为 $1-\operatorname{Ad}((m\theta)^{-1})$，由有序积正则可逆。于是 $f_V$ 的每个非椭圆强正则扭轨积分全零。

## 4　椭圆扭轨和测度

椭圆 $\bar y\theta$ 稳定的胞腔有界，且在小邻域内统一有界。否则按 [P010 §一](P010-elliptic-pairing.md) 取极限射线，会有扭稳定的真有理抛物。把它搬成 $\theta$ 稳定的标准型，有序积正则使扭元的幺根方向可逐次共轭消掉，此时稳定子含 Levi 的非中央 $\theta$ 不变分裂余标，矛盾。故 P010 (P10.2) 的证明给

$$
      \Theta_{V,A_V}(y)=
        \sum_{y\theta\,\sigma=\sigma}
                 (-1)^{\dim\sigma}
                 \operatorname{tr}(y\theta\mid\tau_\sigma).
$$

确扭元在楼上的幂有界，可在固定点取 §二 的有限截断再用 P098 的局部常值。对 $f_V(y\theta)$ 积分时，$\widetilde H$ 的胞腔轨中若有贡献，其稳定子已映满循环商，故此轨是单个 $H$ 轨且稳定子体积等于普通稳定子体积。以 $I_{\bar y}$ 质量一，先在 $J(L)$ 积分即可。逐胞腔体积消去，得到

$$
                         TO_{y,\theta}(f_V)
                              =\overline{\Theta_{V,A_V}(y)} .       \tag{99.3}
$$

这里有限维系数沿紧模中心的稳定子可幺正化。

最后，强正则开集上的轨横截可按有序积的不变量取。可分闭包上逐槽消去其它变量后，普通共轭图在强正则部分为光滑商，Weyl 群作用自由。由光滑性下降，实际 $k$ 点附近有局部分析截面。每份小片只跟踪一个有理轨的开分支，实现在中心化环面不变的小邻域内。用不变 Haar 和横向 Jacobian 给出 §一 的 $d\nu_\theta$。两截面若给同一分支，轨映射的光滑性给局部解析搬运者，故横量相容。可数个这样的饱和开片覆盖强正则集，按先后去掉已覆盖部分成为可测分拆，不需假设有理环面只有有限类。非椭圆轨可任取相容 Haar，因其积分全零。由 (99.2) 的绝对可积性逐片作 Fubini，再代入 (99.3) 及 §三 即得 (99.1)，同时得绝对收敛。

**边界。** 成立的是 $Z_L$ 固定字范畴中的扭 Euler 配对。把 $Z_L$ 改为 $Z_G(k)$ 会多出分裂格方向。本篇尚未用 $R$ 群或有限参数群重写右端。
