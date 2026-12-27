# T256　同一个剩余值的圆分纤维及非零单值的严格下降

沿 T255，设 $\rho$ 算术椭圆、完全可约、有限分歧、交换投影为固定有限像。系数素数取大于下述只依根格及固定交换像的常数。本条的作用是给**所有在新层出现的提升**一个共同选择法，不在依赖 $\ell$ 的新球数据上重新排除素数。

## 1　一个密度断言

设 $c\in\bar\rho(\ker\chi_\ell)$。则
\[
 \overline{\rho\{\gamma:\bar\rho(\gamma)=c,\ \chi_\ell(\gamma)=1\}}
 =
 \overline{\rho\{\gamma:\bar\rho(\gamma)=c,\ \chi_\ell(\gamma)\equiv1\bmod\ell\}} .
                                                               \tag{256.1}
\]
两边横线均为特征零的 Zariski 闭包。$\rho$ 及不同 $\rho$ 的系数域可以任意有限扩张。此处只排除高群的有限常数。

证之。写 $\Gamma=\overline{\rho(\Pi)}$，$H=\Gamma^\circ$。先说明 $H$ 半单。限制到杀分量的有限正规覆盖，投影到 $H_{\rm ab}$ 的每个坐标都是有限分歧的 $\ell$ 进字。其几何像有限，因各处分歧像由地方类域论是有限群（$p\ne\ell$），再杀分歧后用曲线 Picard 群次数零部分有限。故全甲板群对 $H_{\rm ab}$ 的作用平凡，确共轭不改该覆盖的次数字，故交换商内交换子有限，有限个分量代表逐个给出同一结论。由连通中心到交换商的等源知 $Z(H)^\circ$ 中央化 $\Gamma$。它包含于 $K$，由椭圆性为一。


令 $C=C_\Gamma(H)$。这是有限群，因 $C\cap H=Z(H)$，且 $[\Gamma:HC]$ 被半单群外自同构阶的一致界控制。取 $\ell$ 大于此外自同构阶界、$|Z(H)|$ 的一致界、固定交换投影的阶以及一份 $D$ 忠实表维数的 Jordan 常数。半单根型均由 $\dim D$ 有界。由 Jordan 定理，$C$ 有正规阿贝尔子群，指数小于 $\ell$。因此 $C$ 中的 Sylow $\ell$ 群 $A$ 唯一且阿贝尔，在 $\Gamma$ 中正规。它单射于 $\Gamma/H$ 且为后者的 Sylow $\ell$ 群，$\Gamma$ 在 $A$ 上的作用经素于 $\ell$ 阶群。又
\[
                                A^\Gamma=1.
\]
确 $A$ 的交换投影平凡，而 $S=C_K(\Gamma)$ 有限，阶一致有界。后者可在固定忠实矩阵空间中对 $K$ 加线性中央化条件，用交线性子空间所得零维交的次数界；也可由旧剩余中央化群为素于 $\ell$ 阶及同余核无无穷小中央化直接得到。如此 $A$ 及任意 $\Gamma$ 稳定商都没有非平凡的不动元，取不变在这里由平均正合。

令 $L_0,L_1$ 分别为
$\ker\bar\rho\cap\ker\chi_\ell$、
$\ker\bar\rho\cap\ker\bar\chi_\ell$
的 $\rho$ 像的 Zariski 闭包。因 $L_1$ 对应开子群，$H\subset L_1$。后一个子群与全体 $\Pi$ 的交换子在前一个内，故 $L_1/L_0$ 在 $\Gamma/L_0$ 中中央。


于是 $H=[H,H]\subset L_0$，该商为有限群。因在原紧群上此有限商来自 $1+\ell\mathbf Z_\ell$ 中一个闭子群，故为 $\ell$ 群。于是它落在 $A$ 的像中，上一段迫其平凡。两纤维由同一个 $\gamma_0$ 左平移得到，证 (256.1)。

## 2　按幺根重数下降

在 $\mathfrak k=\operatorname{Lie}K$ 上置
\[
 f_g(X)=\det(X-\operatorname{Ad}(g)),\qquad
 d_c(\rho)=\min_{\substack{\bar\rho(\gamma)=c\\\chi_\ell(\gamma)=1}}
                           \operatorname{ord}_{X=1} f_{\rho(\gamma)}(X) .
\]
阶是代数重数，不用不动空间几何维数。按幺多项式长除法写
\[
             f_g(X)=(X-1)^d b_d(g,X)+r_d(g,X),\qquad\deg r_d<d.
\]
它们都是不变整正则系数多项式，许可 $d=0$。若 $d=d_c(\rho)$，可取 $\gamma_*$ 命中最小值，故
\[
                           b_d(\rho(\gamma_*),1)\ne0.             \tag{256.2}
\]
对任意 $m$，可在任意有限旧点集外选 $v$ 及上点使
\[
 \begin{gathered}
    \bar\rho(F_v)=c,\quad Q_v\equiv1\bmod\ell^m,\qquad
       v_\ell b_d(\rho(F_v),Q_v)=v_\ell b_d(\rho(\gamma_*),1).
 \end{gathered}                                                   \tag{256.3}
\]
这是在足够高的有限商用 Chebotarev，先定保证 (256.2) 赋值的精度。按需要再增大圆分商。


在这一 $v$ 允许另一份 $\rho'$，具有同一剩余代表、同一交换投影，新点处惯性为纯幺、对数 $N\ne0$。只要它满足本条算术椭圆等条件，就有
\[
        d_c(\rho')<d
                  \quad\text{或}\quad b_d(\rho'(F_v),Q_v)=0.     \tag{256.4}
\]
确 $d_c(\rho')\ge d$ 时，(256.1) 给 $r_d(\rho'(F_v),X)=0$。同时 $\operatorname{Ad}(\rho'(F_v))N=Q_vN$，故 $f_{\rho'(F_v)}(Q_v)=0$。因 $Q_v\ne1$ 得 (256.4)。这不需要将 $\rho'$ 的数域、分歧集或相对 $\rho$ 的同余精度预先有界。

用 (256.4) 时只对**同一个** $c$ 的 $d$ 归纳。若得到 T255 的正则非幺驯字，则改对下一个尚未处理的 $c$，不必保持其它 $d_{c'}$。T255 所取 $c_i$ 足以用这一过程，因为 T256 只在选点时要求 $\chi_\ell=1$，惟分量群终端再用 (255.1)。

