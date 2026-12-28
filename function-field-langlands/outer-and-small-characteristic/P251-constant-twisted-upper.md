# P251　常数域图扭的上界，无须单处有限定理

用 [P244](P244-specialization-transpose.md) 至 [P250](P250-spherical-upper-review.md) 的几何输入，另取任意有限阶钉扎图自同构。记 $G_0/\mathbf F_q$ 为相应常数域形式，$G=G_{0,k}$ 为几何分裂群，$D=\check G$，$\theta$ 为几何 Frobenius 在 $D$ 上的钉扎作用，阶为 $m$。$G_0$ 允许一般中心和多因子置换。准分裂模板 $G_0\times_{\mathbf F_q}F$ 的**处处未歧**算术椭圆、交换投影有限严格参数的完整弱类记为 $\mathscr E$。中心格 $\Xi$ 自由、离散、余紧。取 $E=\overline{\mathbf Q}_\ell$。

**命题。** 对任意 $p$ 和指定 $\ell\ne p$，

$$
             \dim C_{\rm cusp}
                  (G_0(F)\Xi\backslash G_0(\mathbb A)/K^0,E)_{\mathscr E}
                    \le |\mathscr E|.
 \tag{251.1}
$$

这是 P250 分裂球上界在图扭仅经次数时的延伸。没有假设 $p\nmid m$ 或 $p\nmid|W|$。本文不把随几何基本群变化的外型当作常数域形式。

## 一　几何计算容许钉扎扭

令 $Y=\operatorname{Bun}_G(X_k)$，$f$ 为该形式的 Frobenius，即分裂 Frobenius 后复合相应丛的钉扎变换。记 $\Phi=f_!$。几何范畴 $C\subset\operatorname{Shv}(Y)$ 仍取 P244 的专化像生成范畴。由 $j(C)=\operatorname{Im}H_{\mathcal R}$，它在 $\Phi$ 及逆下稳定，因为钉扎变换保持 $\operatorname{Loc}$、通用系数和 $\Gamma_!$ 的构造。谱作用半线性，底自同构为

$$
 \varphi=\theta_*\operatorname{Frob}_X^*
      \quad\text{于 } Z=\operatorname{LS}^{\rm restr}_{D,k}.
$$


在 [P249](P249-rotation-central-sign.md) 中以该 $f$ 作图，仍有

$$
      \operatorname{Tr}(\Phi,C)=C_c(Y_0(\mathbf F_q),E).
 \tag{251.2}
$$

逐一列出改动。

- [Xue 定理 6.0.12](https://arxiv.org/pdf/2012.12833#page=36) 适用于全曲线的常数分裂扩张。几何标签先由 $D$ 诱导到 $D\rtimes\langle\theta\rangle$，再在几何底上取恒等陪集直和项。中心格可取一处支撑、由全局 $\theta$ 不变中心余标组成的格。它在初始丛的几何次数上自由平移，因其到交换商次数的映射为等源乘正整数。P249 由商后恢复商前的论证只需自由，不需覆盖几何次数的有限指数子格。该格确为算术中心次数的余紧格，因不变格与余不变格相差有限核余核。
- [V. Lafforgue 定理 12.16、§12.3.3 (12.15)–(12.16)](https://arxiv.org/pdf/1209.5352v10#page=161) 给扭 Satake 的下降和局部表示上的逐球公式。移动几何标签 $V$ 时换成 $V\circ\theta$，对已延拓的标签先用 $V(1,\theta)$ 作交织。对任意标签，可在诱导标签中按循环陪集分解，Frobenius 置换各直和项，指定一项即得同一规则。次数 $n$ 的地方迭代 $n$ 次，允许表示只延拓到 $D\rtimes\langle\theta^n\rangle$。P249 的核循环和系数换位适用，因为图自同构保持 $2\rho$。所得球函数为

$$
                    (r,u)\longmapsto
                          \operatorname{Tr}_V(\beta_{r,u}(\mathrm{Fr}_v)).
 \tag{251.3}
$$

  这里 $(r,u)$ 为一份几何系及其扭 Weil 结构，约定见下节。这也是 [Liu 第 99–102、107 页](README.md#liu) 的运输方向。在取中心格前核对算子时，一次修改只给有限多个可能的次数差，选足够稀的中心格分离它们即可。
- 不须假设 A1 §7.10.4 里带标架的提升与 $D$ 作用严格交换。直接以 A1 推论 7.8.12、§7.9.1 作用于 $Z$ 的对角和 $\varphi$ 的图，得

$$
   \operatorname{HH}_\bullet(\varphi^*,\mathcal Q)
    =\mathcal Q\otimes_{\mathcal Q\otimes\mathcal Q}\mathcal Q_\varphi
    =\operatorname{QCoh}(Z^\varphi),\qquad \mathcal Q=\operatorname{QCoh}(Z).
$$

  输入只要求 $Z^2$ 的一仿射性和一个张量因子可对偶。由 [A1 推论 C.7.8](https://arxiv.org/pdf/2010.01906v2#page=289)，(251.2) 通过增强迹的 $\Gamma_!$ 实现。交换通用腿时的映射就是固定叠上通用箭头 $\varphi r\to r$，由 Hochschild 最后一个面的扭约束可读出。在带标架的点上，一次箭头 $u$ 同上段的 $V(1,\theta)$ 复合为 $V(u,\theta)$。故 (251.3) 的方向与迹函数一致。对正则模分支，也可直接用 [Liu 第 107 页](README.md#liu) 的对角核和图核交算此式。

## 二　扭固定叠足够有限

写 $B=Z^\varphi$。其映射 $B\to Z$ 仿射，因为形式仿射叠的对角由环境仿射对角诱导；再除 $D$ 时加入 $D$ 中改变标架的元素并施加同一等式，仍为仿射。给定 $m$ 次迭代的固定叠 $B_m=Z^{\varphi^m}$，遗忘映射 $B\to B_m$ 也是仿射。确双方在 $Z$ 上仿射，基变到 $Z$ 上的仿射测试后是仿射概形间的态射。由 $\varphi^m=(\operatorname{Frob}_X^m)^*$，$B_m$ 是常数域 $\mathbf F_{q^m}$ 的分裂算术叠，适用 A1 定理 24.1.4。因此 $B$ 是拟紧代数叠。

更明确地，在 $\varphi$ 稳定的几何分支上选标架及一份路径，记带标架提升为 $\varphi_r$，满足
$\varphi_r(gr)=\theta(g)\varphi_r(r)$。
在 $B_m$ 的带标架经典方案上再加 $u\in D$，施加

$$
           u\varphi_r(r)=r,\qquad
             u\theta(u)\cdots\theta^{m-1}(u)=u_m .
$$

右边的 $u_m$ 是已有的 $m$ 次标架结构。两个条件均闭，前者按形式仿射叠的经典闭对角。由 [A1 §§25.1–3](https://arxiv.org/pdf/2010.01906v2#page=260) 和 [Liu 第 105 页](README.md#liu)，记其带标架的有限型经典仿射方案为 $B_r$。需考虑的几何分支只有有限多个，因为 $B_m$ 拟紧。故 $B^{\rm cl}$ 是有限个 $[B_r/D]$ 的并。相应导出叠也为仿射方案按 $D$ 取商，用的是前面的仿射遗忘映射。特别 $D$ 线性约化给

$$
   H^0\Gamma(B,\mathcal O)=\Gamma(B^{\rm cl},\mathcal O),\qquad
                           \Gamma_!=\Gamma .
$$

后一式由拟紧代数叠的通常自对偶公式，亦可在仿射商上用取不变元直接验证。

## 三　只用球方程排除其余点

设 $\chi$ 是给定弱类的球系统。把 (251.3) 减去 $\chi$ 给定的值，遍取所用好点及当地 $L$-表示。下面证明在一个 $E$-点上若它们全为零，则对应的 Weil 系统 $\beta$ 已是 $\mathscr E$ 中的一份严格标记。这里不预先假设该点在仿射图中为闭轨。

首先，所有扭 Satake 的表示迹检出当地半单类。可直接把 $E[D\theta^n]^D$ 按矩阵系数分解，各项是不变最高权表示上的交织直线，存在时由该表示延拓到 $D\rtimes\langle\theta^n\rangle$ 的迹生成。固定 $D\rtimes\langle\theta\rangle$ 的忠实表示。取一个好点，由上述方程可知全部 Frobenius 特征值为 $\ell$ 进单位。Jordan 形及几何像紧给 Weil 像相对紧，故延拓为连续 Galois 系统。按 Chebotarev，$\operatorname{Ad}\beta$ 的线性半单化与给定参数的伴随表示同构。故平凡组成重数是

$$
                              \dim Z_a,\qquad Z_a=(Z(D)^\theta)^\circ .
 \tag{251.4}
$$

若 $\beta$ 的像闭包 $J$ 有非平凡幺根根基，将 $\mathfrak u=\operatorname{Lie}R_u(J)$ 作为 $D\rtimes\langle\theta\rangle$ 作用的 $\mathfrak d$ 中的子集。它可由一余标同时收缩到零，因为该幺根群包含在一个 Borel 的幺根根基内。[Bate–Martin–Röhrle–Tange 定理 4.5(i),(iv)](https://arxiv.org/pdf/0904.4853#page=14) 给收缩余标 $\lambda$，使 $\mathfrak u$ 的正规化群包含于 $P_\lambda$。于是 $J\subset P_\lambda$。$\lambda$ 不在 $Z(D)$，否则不收缩任何非零李代数向量。取

$$
          \beta_0(g)=\lim_{t\to0}\lambda(t)\beta(g)\lambda(t)^{-1} .
$$

其伴随表示与原表示有相同特征多项式，故有相同的半单化，却固定 $\operatorname{Lie}Z_a$ 以及独立的 $d\lambda$。这与 (251.4) 矛盾。由此 $J$ 约化，点本身半单，按伴随和交换投影再次比较即知椭圆、伴随纯零，且为指定弱类中的严格标记。特别无须以扭转版的单处有限定理排除非闭轨。

## 四　逐分支长度

在上述点记 $b=\beta|_{\pi_1(X_k)}$，$H=Z_D(b)$，$\alpha=\operatorname{Ad}(u)\theta$ 作用于 $H$。由 P250 §二 同一证明，

$$
                      H^\circ=T,\qquad(T^\alpha)^\circ=Z_a
$$

且 $T$ 是环面。此处 $\alpha|_T$ 有限阶，因为它由有限扩张 $D\rtimes\langle\theta\rangle$ 内正规化 $T$ 的元素诱导。故几何分支上依然有 $A_b=\operatorname{QCoh}(Z_b)$ 和 P244 的线界。

固定 $b$ 的半单闭子叠加扭 Weil 结构，含 $\beta$ 的分支为
$W_0=[T/\operatorname{Ad}_\alpha H_1]$，其中 $H_1$ 为 $H/T$ 的 $\alpha$ 不动子群的原像。其粗空间 $A_0$ 由中心次数扭 $Z_a$ 有限 étale 覆盖。由 P250 §三 的伴随纯性，$R\Gamma(X_k,\operatorname{Ad}\beta)$ 的 $H^1,H^2$ 无 Frobenius 不动向量，故 $W_0\to B$ 切复形同构。切复形公式也可直接由扭固定叠是对角和扭图之交、几何局部系统的变形公式得到。此处 $B$ 的局部几乎有限型和余切复形的条件可由形成扭固定点保留。更具体地，在带标架的形式分支上，几何余切为完美复形，等化子的余切由其两份和光滑标架群的余切作有限锥构成；经典截断有限型已在 §二 验证。由导出 Nakayama 和无穷小唯一提升，$W_0$ 是开闭部分。故该部分的增强迹推到 $A_0$ 至多一条分次线。

中心格的元素在每处记当地中心余标为 $\lambda_v\in X_*(Z(G))^{\theta^{\deg v}}$。其在 $z\in Z_a$ 的中心次数扭上的相对标量为
$\prod_v\chi_{\lambda_v}(z)^{\deg v}$。
确中心余标是 $D$ 的一维表示，对 $\theta^{\deg v}$ 不变时可取局部图生成元作用为一。该 Satake 字与通常中心平移相符，归一化无半模因子。把总次数投到 $\theta$ 余不变格，$\Xi$ 生成满秩自由子格。这也由 $\Xi$ 的余紧性和中心次数在一个完全分裂处已给出满秩像看出。限制到 $Z_a$ 后仍满秩，因不变、余不变格在有理系数上由平均同构，中心到交换商等源。故 $A_0\to\operatorname{Hom}(\Xi,\mathbf G_m)$ 为平移后的等源。在 $E$ 上有限 étale，置所有格平移为一后，每个严格点的长度至多一。

最后将所有含指定弱类点的 $W_0$ 取并。它们作为互异开闭连通分支只有有限多个，由 $B^{\rm cl}$ 有限型。补集上没有满足 §三 球方程的 $E$-点，所以在其带标架经典仿射图中，有限多个球差函数 $g_j$ 已生成单位理想。将等式 $\sum h_jg_j=1$ 的系数取 Reynolds 投影，得到不变环中的同一等式。由 §二，该等式也在导出函数的零次中成立。对任一逐算子广义特征向量，各 $g_j$ 的某次幂都杀掉它，取上述单位等式的充分高次幂即可知它为零。这个论证在取中心格的普通余不变后同样适用，因为球差和不变函数均与中心平移交换。

因此给定球系统在全丛紧支函数的普通格商后至多 $|\mathscr E|$ 维，再限制到指定有理页及尖点即得 (251.1)。**取 $\theta=1$ 时，上述消去补集的论证也可替换 P250 的单处有限性引文。**

**边界。** 这里没有证明非恒定几何外扭的任荷迹比较，也没有单凭此上界给出任一严格来源的非零性。推广之处是任意特征的常数域图扭、一般中心与椭圆球上界。
