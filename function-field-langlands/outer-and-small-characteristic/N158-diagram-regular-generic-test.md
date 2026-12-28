# N158　纯图扭的分裂正则泛测试

沿 [N156](N156-diagram-Cartan-bound.md)–[N157](N157-diagram-Whittaker-leading-term.md)，$J$ 为伴随 $D_4,E_6$，$\delta$ 为三循环或对合。置

$$
    I=T^\delta,\qquad T'=T/(1-\delta)T,\qquad
    W'=W(J)^\delta,\qquad
    \beta_o=\prod_{\alpha\in o}\alpha\in X^*(T').
$$

$o$ 走根轨道，$\Phi'=\{\beta_o\}$ 为与 $H=J^\delta$ 对偶的根系。各个简单 $\beta_o$ 给 $X^*(T')$ 的整基，因为 $J$ 伴随。每根 $\beta_o$ 本原。以 $dt'$ 及 $di$ 分别给两个环面整数点体积一。判别式取

$$
                     D'(t')=\prod_{o}(1-\beta_o(t')).
$$

这里及下一条使用**横向** Jacobian 归一。对 $D_4,p=2$ 它与零特征三循环的通常判别式绝对值在剩余特征二相同，因为 $|3|=1$。本条地方积分亦允许 $p\mid\operatorname{ord}\delta$，并不预设相应情形的全域基本引理。

## 一　正则轨及体积

在每个简单轨中指定一个坐标，令 $r:T'\to T$ 把该轨值放在此坐标，其余置一。对 $t'\in T'(k)$ 要求 $W'$ 自由且所有 $\beta_o(t')\ne1$。也可要求 $N r(t')=\prod_{j=0}^{e-1}\delta^j r(t')$ 在 $J$ 中 Weyl 自由，$e=\operatorname{ord}\delta$。后一要求下，$r(t')\delta$ 在 $J$ 中的中央化群恰为 $I$。确任一中央化元先中央化 $N r(t')$，再用环面上固定方程。两个这种元共轭等价于 $t'$ 在一个 $W'$ 轨内。确共轭元先在 $N_J(T)$，Weyl 像与 $\delta$ 交换；反之取固定的整 Tits 代表，环面差由 $1-\delta$ 消去。每个稳定类只有一个有理页，因 $I$ 分裂。

在图

$$
          (t',Ig)\longmapsto g^{-1}r(t')\delta(g)
$$

上，Jacobian 为 $|D'(t')|$。根轨矩阵给 $1-\beta_o(t')$，环面矩阵为 $dr$ 与
$(\delta-1):\mathfrak t/\operatorname{Lie}I\to\ker(d(T\to T'))$
的联合矩阵，在上述格上为单位。这也解释了为何在图阶不可逆时仍能作图换元。以实际 Haar 商量计算时，$J$ 的坐标常数在输入的 $I\backslash J$ 和输出消去。

## 二　概率管

沿 [P074 §一](P074-split-regular-generic-test.md) 取 $\operatorname{Lie}(T')$ 上小紧开球及光滑概率 $\mu$，令

$$
           t_m(Y)=1+\varpi^m Y,\qquad
           \rho_m(t')dt'=\mu_m=\frac1{|W'|}\sum_{w\in W'}(w t_m)_*\mu .
$$

避开各 $d\beta_o=0$ 的方向，且按 P074 的除去 $p$ 幂方法避开各非幺 Weyl 元的不动集。对 $N r(t_m)$ 的 Weyl 自由要求亦可如此实现。确 $T'\to I$ 的范数为等源，$I$ 含有 $J$ 的正则元，故每一个要避开的集合都在某个非零整字取一的集合内。于球上及其有限多个搬运，非零线性式的绝对值可取恒定。

取 $I\backslash H$ 幺陪集附近小片的光滑概率 $d\eta(u)$，代表用 $u^{-1}$。取 $\mathfrak j=\mathfrak h\oplus L$ 的整格补空间，在其上取小紧开概率 $d\zeta(Z)$。记 $v_m(Z)=z(\varpi^m Z)$。在 $J(k)$ 上取测试密度

$$
 f'_{m}(x)dx=
  \left((t',u,Z)\mapsto
     v_m(Z)^{-1}u r(t') u^{-1}\delta(v_m(Z))\right)_*
          \left(\frac{|D'(t')|^{1/2}}{|W'|}
                   \,d\mu_m(t')\,d\eta(u)d\zeta(Z)\right).         \tag{158.1}
$$

对 $m$ 足大，$(u,Z)\mapsto I u^{-1}v_m(Z)$ 局部可逆，故为紧支光滑密度。由 §一 和环面覆盖次数，

$$
         |D'(t')|^{1/2}TO_{r(t'),\delta}(f'_m)=\rho_m(t') ,          \tag{158.2}
$$

其它轨为零。任何分裂低群若其根系包含于 $\Phi'$，其 Weyl 群为 $W'$ 的子群，且共用 $T'$，则 P074 (74.2) 对该 $\mu_m$ 给相同的归一轨积分。这里直接断言的是轨积分，转移因子的有理页归一另见后面。

## 三　泛读数

有

$$
             \lim_{m\to\infty}\operatorname{tr}(\pi(f'_m)A)
                        =\operatorname{tr}(A\mid\pi_{N^+,\Psi}).      \tag{158.3}
$$

确将 $w$ 的一项除以 $q^{-md}$，缩放回 $\mathfrak j$，得到的推前图及其一阶导数一致趋于

$$
               (Y,u,Z)\longmapsto
                \operatorname{Ad}(u)dr(wY)+(\delta-1)Z.            \tag{158.4}
$$

投到 $\mathfrak c$ 后，$Y$ 给全部环面方向。在 $u=1$，第 $o$ 个不动根方向给 $-d\beta_o(wY)$ 乘该轨的余不变基向量。确该方向是逐轨的根向量和，括号后再投取和，恰为轨道乘积的微分。即使 $p\mid |o|$ 也无抵消，因为 $dr$ 用的是截面。共轭给 $u$ 处的同一可逆性。余下 $\delta-1$ 在 $L$ 上同构到核。因此图处处微分可逆，且 $|D'|^{1/2}/q^{-md}$ 在每份上恒定。用 P074 §三 的有限紧开片逆函数论证，可知缩放后的密度对充分大 $m$ **精确**为一份固定 Lie 密度。应用 N157，极限为只依测试的常数乘所需泛迹。

求常数时取归一的平凡字整主系，图算子用旗函数上的自然搬运。开大胞腔的泛积分给泛维数一且图作用为一。每个 $r(t')\delta$ 的固定旗先被 $N r(t')$ 固定，故有且只有 $W'$ 标号的固定旗。根轨在旗切空间上的 $1-\operatorname{Ad}(r(t'))\delta$ 行列式取相应半系的 $1-\beta_o(t')$ 之积，绝对值为 $|D'(t')|^{1/2}$，因 $t'$ 紧。旗核对角积分因而给

$$
                             |W'|\, |D'(t')|^{-1/2}.
$$

具体用各个不动旗附近的差映射求逆 Jacobian 如 P074，别处无固定旗，旗线上的模字为一。代入 (158.1) 得迹恒为一，证毕。

所有论证只需作用保持所用钉扎。若以 $\delta^{-1}$ 搬运，令全部扭轨的方向同步改变，式 (158.3) 仍按对应实施者读取。
