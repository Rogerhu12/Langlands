# T183　普通与循环扭强正则椭圆项的同一个有理轨判据

以下四条重新证明 cc9b 固定稿 R1974、1990、1999–2000、2003–2005、2011 所需的几何部分。只对 T185–186 列出的测试作比较，不采用一般扭内窥稳定化。全域判据用 R2003 的分裂核技巧，不要求循环字有更高阶提升。T185 的未歧单位改用格点固定集。

## 1　记号与实际轨

设 $F$ 为全局函数域，$J/F$ 分裂半单，$W$ 为 Weyl 群，$p\nmid |W|$。取 $E/F$ 循环，次数 $d$，$P=\operatorname{Res}_{E/F}J_E$，域生成元 $\theta$。按 $d$ 个几何槽取标号，使 Galois 对这些槽的轮换是 $\theta^{i_\sigma}$，其中 $0\le i_\sigma<d$，$\lambda(\sigma)=i_\sigma\bmod d$。取
\[
       a_{\sigma,\tau}=(i_\sigma+i_\tau-i_{\sigma\tau})/d.
\]
本条的普通情形就是 $d=1$。局部应用时允许 $E$ 分解为若干支。

强正则指有序积半单且几何中央化群为极大环面。给定有理的强正则不变量，即分裂极大环面上一份 Galois 稳定的自由 Weyl 轨道，它有代表 $\gamma\in J(F)$。确取一点 $x$，把 $\sigma x$ 搬回 $x$ 的唯一 $w_\sigma$ 给出到 $W$ 的同态。用此同态扭单连覆盖的极大环面格。所得环面有理点稠密，因从一个有限分裂域的限制标量取范数在几何上满射，源为有理开集且 $F$ 无限。
取该环面一份 Weyl 自由有理点，按分裂单连群的 Steinberg 截面得到有理代表。几何搬到这一点时格作用恰为 $w_\sigma$，因该点 Weyl 自由。故经单连覆盖投下来的环面具有所需标架，其中 $x$ 就给 $\gamma$。同证适用于完备域。记 $I=Z_J(\gamma)$，格作用像 $\Omega\subset W$。以下假定 $I$ 椭圆。

写 $u=(\gamma,1,\ldots,1)$，$b_\sigma=\prod_{h=0}^{i_\sigma-1}\theta^h u$。用 $g\cdot u=g u\theta(g)^{-1}$。对有序积在给定不变量内的任一几何扭元，逐槽搬运给出此形式。稳定子为对角 $I$，且
\[
      b_\sigma\cdot\sigma u=u,\qquad
      b_\sigma\,\sigma b_\tau=\gamma^{a_{\sigma,\tau}} b_{\sigma\tau}.
\]
因而有理扭轨与下列连续上链的类一一对应
\[
        \partial c=\gamma^{-a},\qquad
     [c b]=1\ \text{于 }H^1(F,P),\qquad c\sim c\,\partial z,\ z\in I(F^s).
                                                          \tag{183.1}
\]
这里 $c$ 取 $I(F^s)$ 值，$g^{-1}\sigma g=c_\sigma b_\sigma$。第二条件不可略。中央化环面就是 $I$，因 $b,c$ 对对角 $I$ 共轭平凡。局部完全相同。称满足第二条件的类为实际轨。

在 $F$ 及 $E$ 上，$H^1(J)$ 的处处中性类中性。事实上单连覆盖核为分裂乘法型，边界落入若干二次群 $H^2(\mu_n)$，局部化单射由 Brauer 互反。
边界中性后用 [Harder 的全域单连群定理](https://www.ariel.ac.il/wp/yuval-flicker/wp-content/uploads/sites/316/2026/03/HarderChevalleyGpsFunFields1974.pdf)。由 Shapiro 得 $P$ 同样的结论。

## 2　全域字及有向权

记 $L=X^*(I)$，$\widehat I=L\otimes\mathbb C/L$，$e(t)=\exp(2\pi i t)$。由指数列及椭圆性，
\[
                  A=\widehat I^\Omega\simeq H^1(F,L).
\]
在一处 $v$ 同理用 $\pi_0(\widehat I^{\Gamma_v})$。取 $s\in A$ 的指数连接类 $\eta$，令
\[
          1\longrightarrow\mathbb G_m\longrightarrow I_s
                \longrightarrow I\longrightarrow1
\]
为其格扩张，即 $X^*(I_s)=L+\mathbb Z r$，$\sigma r-r$ 表示 $\eta$，$r$ 在核上为恒等字。此扩张作为带标记扩张仅依赖 $\eta$。由 Hilbert 90 取有理提升 $\gamma_s\in I_s(F)$。在局部对 (183.1) 中的 $c_v$ 逐值提升为 $c_{s,v}$，定义
\[
       Q_v(s,c_v)=\big[\gamma_s^a\,\partial c_{s,v}\big]\in\operatorname{Br}(F_v),
       \qquad P_v(s,c_v)=e(-\operatorname{inv}_v Q_v(s,c_v)).       \tag{183.2}
\]
括号里的二余圈投影为一。变动局部提升或上链代表只添余边界。取相对有理轨时的定向为 $\gamma'=h\gamma h^{-1}$ 对应 $h^{-1}\sigma h$，局部 Tate 配对取 $\langle c,\eta\rangle=e(\operatorname{inv}(c\smile\eta))$。
若 $c_v$ 乘一次余圈 $z$，则 $P_v$ 乘 $\langle z,\eta\rangle^{-1}$。确取 $r$ 值一的逐值提升，连接二余圈在 $(\sigma,\tau)$ 取 $(\sigma r-r)(\sigma z_\tau)^{-1}$，代表 $-\eta\smile z=z\smile\eta$。因此普通情形恰取逆配对。若所用 Tate–Nakayama 与此杯积方向相反，统一对 (183.2) 取逆，连同后面的辅助中心字也取逆，普通与扭两侧始终同向。

在几乎所有处 $I,I_s$ 未歧，$\gamma,\gamma_s$ 整，剩余强正则，$E$ 未歧。整扭轨唯一且 (183.2) 取一。此处可直接用 T185 §1，亦可用未歧整环面一次上同调为零。具体将整 $\gamma$ 写成交换的素于 $p$ 有限部和 pro-$p$ 部 $\gamma_0\gamma_1$，设 $p\nmid d$，在未歧商上取 $\lambda_v$ 的提升 $\ell:\Gamma_v\to\widehat{\mathbb Z}$，用
\[
                    c_v=\gamma_0^{(\ell-i)/d}\gamma_1^{-i/d}.
\]
同式用于 $\gamma_s$ 即给 $Q_v=0$。此 $c_v b$ 为未歧整余圈，可由 Lang 逐层求解。下文扭式总假定 $p\nmid d$。

对几乎处处整的局部实际轨列，$\prod_v P_v(s,c_v)$ 是 $A$ 上的一个字。换有理提升由 Brauer 互反保持乘积，扩张的 Baer 和对应两个核相乘，故字性成立。

## 3　有理轨判据

**命题。** 该列来自实际全域有理轨，当且仅当上一节的字平凡。若可拼合，则其原像恰有 $|\Sha^1(F,I)|$ 个。

必要性由全域逐值提升和 Brauer 互反。反向取 $A$ 的有限生成元，将相应扩张取纤维积 $I_*\to I$，核记为 $D_*=\mathbb G_m^b$，则 $H^1(F,X^*(I_*))=0$，因格连接满且 $H^1(F,\mathbb Z^b)=0$。用 [Demarche–Harari，Theorem 5.7 (41)](https://www.numdam.org/item/JEP_2020__7__831_0.pdf#page=36) 于 $[0\to I_*]$，对偶复形为 $X^*(I_*)[1]$，得到
\[
        H^1(F,I_*)\twoheadrightarrow\bigoplus_v H^1(F_v,I_*),
                   \qquad \Sha^2(F,I_*)=0 .
\]
依次投各坐标，Brauer 互反给 $Q\in Z^2(F,D_*)$，使其限制与 $\gamma_*^a\,\partial c_{*,v}$ 同类。于是 $\gamma_*^a Q^{-1}$ 处处局部为余边界，从而全域也是。取全域 $h$ 满足 $\partial h=Q\gamma_*^{-a}$。以 $D_*$ 值上链修改各 $c_{*,v}$ 使微分恰等于右边。它们与 $h|_v$ 的比给出局部一次类，几乎处处投到 $H^1(F_v,I)$ 后为零，因两者投影之比此时是未歧整余圈。由 $H^1(F_v,D_*)=0$，这些一次类自身有限支。上列满射给全域一次余圈修正 $h$，投下得到所求 $c$。各可能全域 $c$ 的类组成 $\Sha^1(F,I)$ 挠集。每份 $c b$ 处处局部中性，故由 §1 全域中性。证毕。

## 4　普通及扭几何项与指定中心

以一致的环面 Haar 分解取商。每一处母群取超特殊体积一，扭侧取所有上支的乘积。记普通或扭轨积分为 $O_v(c_v)$。固定该椭圆不变量的贡献是
\[
    C_I\sum_{s\in A}\prod_v\left(\sum_{c_v\ \mathrm{实际}}P_v(s,c_v)\,O_v(c_v)\right),
  \quad C_I=\frac{|\Sha^1(F,I)|\,\operatorname{vol}(I(F)\backslash I(\mathbb A))}
                   {|A|}.                                          \tag{183.3}
\]
这是把 §3 的指标作有限 Fourier 平均，未假设扭侧有全域基点。局部轨数有限由环面对偶，几乎处处唯一整轨积分为一，由剩余强正则及整共轭的 Lang 提升，扭端亦由 T185 §1。故本式只重排有限和。普通情形 $Z(\widehat J)$ 的每个元在实际轨差上取一，因为该差在 $H^1(F_v,J)$ 中性。直接将几何搬运元在单连覆盖上提升，其一次余圈取值于上环面，配对只读投到对偶伴随群的元。故定义普通主稳定项 $ST_J$ 为逐类取
\[
                    |Z(\widehat J)| C_I\prod_v SO_{\gamma,v}.
                                                               \tag{183.4}
\]
此定义中 $SO$ 为全部普通实际有理轨的和。

允许 $1\to D\to J^+\to J\to1$ 为分裂中心环面扩张，在 $D(\mathbb A)$ 上固定自守字 $\chi$，上域取 $\chi\circ N$。测试按逆字变换，积分仍在商群取。$J$、$I$ 及其上域群的有理点和局部点均可提升，因核分裂。对每份 $\gamma$ 预选有理提升 $\gamma^+$。
在每份局部实际普通轨取与 $\gamma^+$ 稳定共轭的提升，它是有理元，因稳定搬运的 Galois 差在提升环面内。对局部实际扭轨 $\delta$ 任取有理提升 $\delta^+$。将其几何有序积搬到 $\gamma$ 上方，必为 $z\gamma^+$，其中 $z\in D(F_v)$。的确，Galois 只改变积的起点并作共轭，积的稳定不变量有理，且商点 Weyl 自由，故在规定 $\gamma$ 上方的提升唯一。用
\[
             O_v(c_v)=\chi_v(z)\,TO_{\delta^+}(f'_v).
                                                               \tag{183.5}
\]
右侧改变提升时两因子反向变化，且商群搬运元的提升改变只添范数一的核元。商群中扭稳定子是 $I$，提升后按首槽定元再逐槽延拓，给 $I^+$，仍满到 $I$。因此没有额外稳定子字。全域轨取有理提升时 $z\in D(F)$，乘积不变。故 (183.3)–(183.4) 在指定中心下原样成立。所有体积取自商，核展开直接在 $J(F)\backslash J(\mathbb A)$ 上沿各有理元取一份提升即可。

