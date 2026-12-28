# P137　一般外图远墙换元和半线性主项的唯一性

沿 [P136](P136-outer-Cartan-flags.md)。令 $S=\bigoplus_{O\in I} E_O$ 为 $k$ 简单层，其中 $E_O/k$ 是简单轨 $O$ 的根定义域。$S_L=S\otimes_k L$。在 $S$ 取 $\psi\circ\sum\operatorname{Tr}_{E_O/k}$ 给出的 Fourier 配对，$S_L$ 上再合成 $\operatorname{Tr}_{L/k}$，记后者亦表示 $L$ 基变的各空间到 $k$ 空间的迹。以任意分层乘积 Haar 和其对偶量计算。

**定理。** 有一常数 $C(V,A)$ 使

$$
 \lim_{m\to\infty} q^{-md}\operatorname{tr}(\pi(f'_m)A)
        = C(V,A)\int_{T^*((G/B^-)(k))}
                   \widehat F_0(\rho(x))\,d\Omega(x).               \tag{137.1}
$$

其中 $d\Omega$ 为底与对偶纤维相乘的余切量，$\rho([h,Y])=\operatorname{Ad}^*(h)Y$，纤维为 $(\mathfrak b^-)^\perp$。常数的实际校准在下篇。此处证明只有这一种密度，不用任何幺幂轨的有限性或可分性。

## 1　横向管

由 P136 §3 的必要条件，远墙区有贡献的旗一致趋向 $\theta$ 固定旗。确 $n(y)^{-1}\theta(n(y))\to1$，极限在 $(J/B^-)(k)$。在这份紧集上取有限不交小紧开片，每片用 $h_0 n(y_0)$ 表示，$h_0\in J(k),\ y_0\in\mathfrak n(k)$。相应 $L$ 旗的邻域用

$$
       h=h_* n(\varpi^m Z)b^-,\qquad h_*=h_0 n(y_0),
          \quad Z\in\mathfrak n(L)_0 ,
$$

其中 $\mathfrak n(L)_0$ 是 $\mathfrak n(k)$ 的 $k$ 线性补空间。先取 $\varpi^m Z$ 为小参数，由 P135 的分次坐标和逆函数定理给局部图，片可取互不相交。只需 $h\in K$，故 $b^-\in B^-(L)$ 可限于固定紧集。将 $h_0,b^-,k'$ 用有界局部截面升至 $G$，$h_0$ 可用有理升。所有球心逆像、$K$ 的指标及坐标的 Haar 密度在紧片上局部常值，可按 $y_0,b^-,k'$ 作有限矩形分片。只要 $\varpi^m Z$ 充分小，便可在这些因子中置零。旗横向体积给 $q^{-(n-1)md}dZ$，其余局部固定密度并入各片常数。

事实上有贡献时

$$
         Z\in\varpi^{-\lceil\kappa m\rceil}\,\mathcal D
                                                                 \tag{137.2}
$$

对一个固定紧格 $\mathcal D$ 成立。确可在上述 $h_0$ 坐标重做 P136 §3，因 $h_*$ 有理且有界，所有根方向的必要深度至少 $(1-\kappa)m-O(1)$。对 $\varpi^m Z$ 的 $n(-)^{-1}\theta n(-)$ 坐标逐高度用 $\theta-1$ 在补空间的有界逆。严格低高度非线性项深度至少 $2(1-\kappa)m-O(1)$，即得 (137.2)。

## 2　每片得到有限多个固定函数

在每个 $\sigma,\tau$ 和所取小片上记

$$
 H_{h_*}(x)=\int_{\mathfrak b^-(k)}
               F_0(\operatorname{Ad}(h_*)(Y^-+x))\,dY^- ,
                    \qquad x\in S .
$$

记 $d_\tau\in S_L^\times$ 为 $t_\tau$ 的各简单值。对任一 $\nu_O\ge-\kappa m$，相应正规化项，除去半径指标，等于

$$
  \int_{\text{底片}}dy_0\int_{S_L}
       H_{h_*}\bigl(\operatorname{Tr}_{L/k}
                     ((\varpi^{\nu_O}d_{\tau,O} u_O)_O)\bigr)
                                 E(u)\,du .                         \tag{137.3}
$$

这里只需有限多个 $E\in C_c^\infty(S_L)$，可含固定常数，完全独立于 $m,\nu,F$。在足够大的 $m$ 下式子在给定区间逐项精确。

证明时令 $X\mapsto Y$ 由下式给出

$$
 z(\varpi^m Y)=n(\varpi^m Z)^{-1}h_*^{-1}
                   z(\varpi^m X)h_*\theta(n(\varpi^m Z)).
$$

在 (137.2) 和 $F$ 的支撑上，$Y$ 也在同样放大量的固定格中，Jacobian 绝对值为一，且

$$
       F(X)=F(\operatorname{Ad}(h_*)(Y+(1-\theta)Z)).
$$

确误差在 $\varpi^{m-2\lceil\kappa m\rceil}$ 倍固定格中，导数误差亦趋零。作正根换元

$$
                  Y_+=\varpi^{-m}\operatorname{Ad}(a_\lambda)u^+,
                              \qquad u^+\in\mathfrak n(L) .
$$

把右侧 $b^-$ 按 $a_\lambda^{-1}$ 共轭，负幺部一致趋幺，环面部分 $b_T$ 留下，允许它不在紧单位群内。系数 $c_\sigma$ 最终只须在

$$
        k'^{-1} b_T^{-1}\, n(u^+)\,
                t_\tau^{-1}\theta(t_\tau)\theta(b_T)\theta(k')
$$

上取值，因其余收缩因子由局部常值性消去。确原支撑上 $u^+$ 已在固定紧集，由正幺根到伴随群闭嵌入和其余各有界因子得之。反向该系数的支撑也控制全部 $u^+$。对每个高度至少二的根，$Y_+$ 的对应深度至少 $(1-2\kappa)m-O(1)$，可在 $F$ 中取零。简单坐标留下 $\varpi^{\nu_O}d_{\tau,O}u_O$。非正部 $Y^-$ 有界。反向由 $u^+$ 有界和 $F$ 支撑，简单项在 (137.2) 同样放大量内，故 $(1-\theta)Z$ 及 $Z$ 也满足该界，所用换元合法。

按 P136 (136.2)，相依的体积为

$$
       q^{-md}q^{n s(\lambda)}q^{-(n-1)md}q^{nmd-ns(\lambda)}=1.
$$

先积掉系数中的高根方向和 $b^-,k'$，得固定紧支局部常值函数 $E$。对 $F$ 部分，$1-\theta$ 在补空间到迹核是同构，$Z$ 积分即正根的迹纤维积分。再把 $Y^-$ 先沿迹核积分，后取 $k$ 坐标。所有 Haar 的固定比值可并入 $E$，得 (137.3)。

## 3　轨变量的拟多项式

取共同半径族 $R_j=m h_j+D l$，$D$ 为待定正整数，$l$ 在 $[C_3m,2C_3m]$ 中取整，$C_3$ 足大。将 P136 (136.6) 中 $\lambda$ 依 (136.4) 展开。若两个 $L$ 分支在同一 $\theta$ 轨，其 $\beta_j$ 限制到轨常变量 $\nu\in\mathbf Z^I$ 上相同。故每个分支轨 $a$ 只须一条不等式

$$
              B_a(\nu)\le D l-c_a ,
$$

常数 $c_a$ 取同轨诸偏移的最大值后向上取整。这里 $B_a=\sum_{O\in I_a}b_{aO}\nu_O$ 的每个 $b_{aO}$ 为正整数，$I_a$ 分拆 $I$。

在 (137.3) 做 Fourier 反演，忽略任一简单频率为零的零测集。令 $z_O=\varpi^{j_O}\zeta_O\in E_O^\times$，$j_O\in\mathbf Z,\ 0\le v_k(\zeta_O)<1$。反演后需乘 $\widehat H_{h_*}(z)$ 的系数为

$$
       C_\zeta(\nu+j)
         =\widehat E\left( (-d_{\tau,O}\varpi^{\nu_O+j_O}
                                       \zeta_O)_O\right).
$$

$\zeta$ 在固定紧开集，故有一个 $M$ 使 $C_\zeta(\mu)$ 对任一 $\mu_O<-M$ 为零，对任一 $\mu_O>M$ 再增加该坐标不变。全体 $\zeta$ 可按固定有限紧开分片使这些函数相同。这一步避免要求 $E$ 有完整的紧环面不变性。

固定 $F$ 时 $\widehat H_{h_*}$ 仅取有限多值，故在支撑内 $j_O\ge-B$。求和条件改为

$$
              \mu_O\ge-\kappa m+j_O,\qquad
              B_a(\mu)\le D l-c_a+B_a(j).
$$

第一组下界可全部删除，总代价 $o(1)$，对允许的 $l$ 一致。确新加入的非零项必有一个 $j_O>\kappa m-M$，而 $\mu_O\ge-M$ 和第二组条件使项数至多按 $1+m+\|j\|$ 多项式增长。加性体积按 $q^{-\sum_O [E_O:k]j_O}$ 衰减。

按各 $\mu_O$ 在 $[-M,M]$ 逐值固定或为 $M+1+r_O,\ r_O\ge0$ 分盒。盒内 $C_\zeta$ 固定，每一支轨的不等式给普通计数生成函数，除一个单项式外为

$$
                  \frac1{1-x}\prod_{O\ {\rm 取尾部}}
                                           \frac1{1-x^{b_{aO}}}.
$$

故取 $D$ 为所有 $b_{aO}$ 的公倍数，每片的和在所选区间最终是 $l$ 的多项式，系数至多按 $1+\|j\|$ 多项式增长。所需门槛对 $j_O\ge-B$ 一致，因各右端有共同趋向无穷的下界。分片有限，可按 $z,y_0$ 逐系数绝对积分。这样 (136.1) 归一化后成为 $P_F(l)+o(1)$，误差还包括 (136.5)。原迹完全不依赖 $l$，取 $l=C_3m,2C_3m$ 之差即迫 $P_F$ 为常数。只保留每片多项式常数项后得极限

$$
        \sum_{\text{底片}}\int dy_0
                 \int_{\prod E_O^\times}
                            \widehat H_{h_*}(z)\,D_{h_*}(z)\,dz .
                                                                 \tag{137.4}
$$

$D_{h_*}$ 在底片及非零频率上局部常值，在频率有界区按各赋值至多多项式增长，不依赖 $F$。以上只令完整和的正次消去，没有逐片消去的要求。

## 4　余切密度唯一

对 (137.4) 的高根方向作 Fourier 反演，如 [P072 §1](P072-twisted-character-leading-term.md)。在 $h_*=h_0n(y_0)$ 的旗图上，

$$
 \widehat H_{h_*}(z)=
 \int_{Y\in(\mathfrak b^-)^\perp,\;Y_{\rm sim}=z}
                \widehat F_0(\operatorname{Ad}^*h_*Y)\,dY_{\rm high}.
$$

余切量在此图是 $dy_0\,dz\,dY_{\rm high}$，因为 $n^{-1}dn$ 按绝对高度三角且对角为一，固定量的比值仍可吸收入 $D_{h_*}$。故 (137.4) 是 (137.1) 右侧将常数换为 $D(x)$，其中 $D$ 在全部简单频率非零的余切开集上局部常值，每根纤维只读简单层，且对 $\rho^{-1}$ 下的紧集原像绝对可积。简单非零条件的补集为零测集。

对 $G(k)$ 共轭，原扭迹不变，缩放后共轭换元最终给 Lie 上的线性换元。确固定紧支上两图及导数一致趋同，Jacobian 绝对值最终一致。迹推前 $F\mapsto F_0$ 满，由迹的线性截面及核上的概率密度即可。故 $\rho_*(D\,d\Omega)$ 在对偶 Lie 空间上不变。上述开集上 $\rho$ 单射，因在绝对分裂后每个简单层坐标的各共轭均非零，P135 §2 的唯一负 Borel 论证照用。对紧集及其像比较测度，推得开集上 $D\,d\Omega$ 不变，因余切量本来不变且密度局部常值，$D$ 逐点不变。由 $T(k)$ 可独立缩放 $\prod E_O^\times$，而 $D$ 不读高根，故在基旗纤维上为常数。$G(k)$ 对有理旗传递，即得 (137.1)。
