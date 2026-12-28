# P148　给外 $D$ 纯 Weil 头附加一份大正交块

设 $k$ 为局部函数域，$E/k$ 可分二次，$\kappa$ 为相应二次字。以下构造不限制 $p$。令 $J_m$ 为向量端固定的二次型准分裂 $\operatorname{GSpin}_{2m}$，对偶连通部为 $GSO_{2m}$，Weil 的奇元用 $O_{2m}$ 中一份反射实施。以全 Weil 群为底，在标准模上就是相似正交矩阵 $V$，乘子为 $\nu$，满足

$$
                   \det V=\kappa\nu^m .
$$

严格共轭只允许 $GSO$。这里实际群的中心可能不连通。

## 1　任意大的不可约块

**命题。** 给定有限阶 $\nu:W_k\to\mathbf C^\times$ 和任意奇数 $d>1$，存在一份有限像不可约 $2d$ 维相似正交模 $W$，其乘子为 $\nu$，行列式为 $\kappa\nu^d$。

取 $K/k$ 未歧次数 $d$，$U=KE$。则 ${\rm Gal}(U/k)=C_d\times C_2$，后一个生成元记 $c$。取 $U^\times$ 上一份有限阶字 $\beta$，限制到 $K^\times$ 是 $\nu_K=\nu\circ N_{K/k}$，并使它的 $2d$ 份共轭互异。为说明可选性，先延拓一份。在紧开单位上可先取足小的共同开核到有限商上延拓，素元值取相应有限次根。再用

$$
       T=(\operatorname{Res}_{U/k}\mathbf G_m)/
                        (\operatorname{Res}_{K/k}\mathbf G_m)
$$

的字变化。Hilbert 90 给 $T(k)=U^\times/K^\times$ 为紧群。任一 $1\ne g\in{\rm Gal}(U/k)$ 在 $T$ 上的 $1-g$ 非零，因有理格为 $C_d$ 的正则模乘 $c$ 的负号。于是其在 $T(k)$ 的像无限，由光滑环面有理点的 Zariski 稠密性。对 $T(k)$ 的有限商字群取升穷尽，要求 $g\beta=\beta$ 的坏比例趋零，避开有限并即可。

以局部类域论看作 Weil 字。令

$$
       I=\operatorname{Ind}_{W_U}^{W_K}\beta,\qquad
       W=\operatorname{Ind}_{W_K}^{W_k}I.
$$

由正规子群的互异共轭判据，$W$ 不可约。$I$ 的两条线以交叉配对给一份乘子 $\nu_K$ 的对称型。确在 $W_U$ 上 $\beta\beta^c=\nu_K|_{W_U}$，任一奇元 $b\in W_K$ 在两条线上互换，两处系数的积为 $\beta(b^2)=\nu_K(b)$，最后一步是指数二的转移公式。因此 $\det I=\kappa|_{W_K}\nu_K$。

把这份配对诱上，在各陪集正交直和，并把 $gI$ 上的型乘 $\nu(g)$，得 $W$ 的乘子 $\nu$。诱导行列式中的置换符号为二次幂，故

$$
             \det W={\rm Ver}_{k/K}^*(\det I)
                          =(\kappa\nu)^d=\kappa\nu^d.
$$

这证明命题。无需 $E$ 驯，无需 $p\nmid d$。由于 $W$ 不可约且偶维，$O(W)$ 中与其交换的元素只有 $\pm1$，两者都定向。故它的两份取向给 $J_d$ 的两份互异严格头。

## 2　分裂高端与带图低端

给 $J_n$ 的椭圆纯 Weil 头 $V$。扭一个幺正未歧字后可以取 $\nu$ 有限阶，$V$ 也是有限像。确惯性有限，Frobenius 的某幂中央化全像且在图核，因椭圆性其模中心有有限阶。下文的相同操作也可按幺正字还原。取 $d>n$ 为奇数，取上述 $W$。则

$$
      \Lambda=V\perp W,\qquad G=\operatorname{GSpin}_{2(n+d)}
                                         \text{ 分裂}
$$

给出 $G$ 的椭圆纯 Weil 头。两个判别字相消，且 $V$ 为正交互异不可约块之和，$W$ 更大，故总头仍椭圆。固定

$$
        s=(-1_V,1_W)\in SO_{2(n+d)},\qquad
        \widehat H=C_{\widehat G}(s)^\circ
                     =GSO_{2n}\times_{\nu}GSO_{2d}.
$$

取双图同时翻转的作用，用两份正交反射之和作奇元截面，即给实在的 $L$ 嵌入。$H$ 的物理群为

$$
                 H=(J_n\times J_d)/\{(z,z^{-1}):z\in\mathbf G_m\},
                                                                    \tag{148.1}
$$

其中用两群的标准中央标量。它们的对偶商字都是乘子，故为 (148.1)。有理点由 Hilbert 90 满射。特别两边中央字在标量上相同的张量可逐一降下，所得到的等价关系仍能分辨两份张量。这里不是在两份物理群上限制相似值相等。

提升 $s$ 至 $t\in K=\operatorname{Spin}_{2(n+d)}$，可取第一正交空间的 Clifford 体积元。这里 $K$ 是 $(\widehat G_{\rm der})_{\rm sc}$，$\widehat G_{\rm der}=SO_{2(n+d)}$。双图的实施元在第一空间反定向，故在自旋群上

$$
                       {}^\gamma t=\kappa(\gamma)t .
$$

此处负号为自旋覆核的负一。在 $\widehat G=GSO$ 中它消失，所以 [N049 (49.2)](N049-outer-strong-regular-identity.md) 的交换差正是图二次字。只用交换差为零的边会漏掉这份低群。

## 3　伴随特征值仅一次

令 $A=C_{\widehat G}(\Lambda)/Z(\widehat G)$，为初等二群。确由 Schur 引理，去掉一份共同标量后，中央化元为每个不可约块给一份符号，并满足总负维数为偶，最后模整体反号。对符号的负维数记 $u$，$D=2(n+d)$。则

$$
                    {\rm tr}\,{\rm Ad}(a)
                       =\frac{(D-2u)^2-D}{2}.
$$

由于 $2d>2n$，迹与 $s$ 相同当且仅当负空间恰为 $V$ 或 $W$。确总维数 $2n$ 的子集不能含 $W$，只能是所有原块，总维数 $2d$ 的子集则只能是 $W$。两者在 $A$ 中为同一元。若 $p\ne2$，[P116 §§一三](P116-split-all-centres-inner-elliptic.md) 给 $G(k)$ 在此头的中性谱作用为 ${\rm Irr}A$ 的张量正则表，按 [P022](P022-finite-elliptic-blocks.md) 无奇移位。故伴随表示的 Euler 矩阵在此表上以

$$
                  \lambda_s={\rm tr}\,{\rm Ad}(s)
$$

为特征值的空间恰一维。这个结论只需高端分裂纯 Weil 的 P116。$p=2$ 时上一段的有限群计算仍成立，尚须给分裂高端取得同一谱表。

设 $Y$ 是该高头上一份普通行，在每个椭圆强正则稳定类的有理页上，其有限 Fourier 变换只在 $\widehat G$ 中与 $s$ 模中心共轭的字非零。则 $Y$ 在上述一维空间中。确由 [P021 (21.3)](P021-elliptic-neutral-trace.md)，每个这样的有理页字对几何伴随矩阵的特征值为 $\lambda_s$。各处均成立，椭圆正交给出实际表上的特征等式。特别从 (148.1) 这条有向边得到的任何高端同头普通行都在同一直线中。尚须构造这种行并证明在低端的读取不丢失指定的泛件。
