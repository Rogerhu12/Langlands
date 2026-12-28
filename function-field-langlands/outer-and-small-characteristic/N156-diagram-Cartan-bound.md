# N156　纯图扭下的楼截断和固定旗横向体积

在分裂伴随 $D_4$ 取保钉三循环 $\delta$，或在分裂伴随 $E_6$ 取保钉对合。群记 $J$，局部函数域 $k$，整数环 $\mathcal O$，素元 $\varpi$，剩余域阶 $q$。本条及随后两条允许 $p\mid\operatorname{ord}\delta$。要讨论的是**群本身的图自同构**，作用在一个分裂群上，不能直接当作一份域扩张。

## 一　全旗的有限个固定横截片

用 $(T,B^+,B^-,N^+,N^-)$ 的整钉扎，记 $K=J(\mathcal O)$，$H=J^\delta,\ K_H=H(\mathcal O)$。由 [Achar、Lourenço、Richarz、Riche 定理 1.1 及 §3–5](https://arxiv.org/pdf/2212.10182)，这里 $H$ 光滑连通，为 $G_2,F_4$。简单根轨道中的不同根正交，所有正根轨道亦然，根坐标可使图作用纯置换。具体地每条根的限制是 $H$ 的根，每轨给一根。可按高度选根坐标，同轨因交换可以放在一起。固定根上的符号也可用保持二部着色的 ADE 格余圈

$$
       (-1)^{\sum_i v_iw_i+
           \sum_{i\to j}v_iw_j}
$$

检查，边从一色指向另一色，$\delta$ 保这一定向。记 $d_J=|\Phi^+|$，$d=|\Phi^+/\delta|$，两例分别为 $(12,6),(36,24)$。按 $\delta$ 轨道在 $\mathfrak j$ 的各根线和简单根对偶环面坐标取和，得到

$$
               P:\mathfrak j(k)\to
               \mathfrak c=\mathfrak j(k)/(\delta-1)\mathfrak j(k).
                                                                  \tag{156.1}
$$

这给余不变的整基。对偶为不变泛函。没有将 $\mathfrak c$ 强行等同于 $\mathfrak h$。

每个 $J/B^-$ 的几何点在某个被 $H$ 搬运的正大胞腔中。确若这些开集的并的补集非空，就是 $H$ 保持的非空射影闭集，含 $B_H^-$ 不动点。$T^\delta$ 在 $J$ 中的中央化群是 $T$，因无根限制为零。因而该旗是 $T$ 旗。负简单轨道的同时根向量在其 Borel 中，每一根线都在该 Borel 中，因它是 $T$ 不变子空间且各权不同。故它就是 $B^-$，已在开集中，矛盾。对 $k$ 点，搬运者可在 Zariski 稠密的 $K_H$ 内取。因此可取有限多个相对紧片

$$
                    h=h_0 n(y)b,\qquad
       h_0\in K_H,\quad b\in B^-(k)
$$

覆盖 $K$，$y,b$ 均在固定紧集，旗量由 $dy$ 的常数倍控制。该步不能用 $K_H$ 在 $J$ 内稠密。

不动旗恰为 $H/B_H^-$ 的旗。确在上述任一开片内，不动等价于每轨的 $y$ 坐标相等。此论证在几何点上也适用，故对剩余域点可由射影旗的同构标架读取，亦可逐 Bruhat 胞腔用固定 Weyl 元的整升及根坐标。于是邻近不动旗的全部点可在互不交的残余胞腔中表示为

$$
        h=h_0 n(y)b,\quad h_0\in K_H\text{ 提升各份 }
             (H/B_H^-)(\mathbf F_q),\quad
      y\in\mathfrak p^{d_J},\quad b\in B^-(\mathcal O).
$$

其中 $\mathfrak p=\varpi\mathcal O$。旗概率在每片为 $c_J^{-1}dy$，
$c_J=q^{-d_J}|(J/B^-)(\mathbf F_q)|$。

## 二　有限长表示的精确截断

对有限长容许光滑表示 $\pi$ 及 $A\pi(g)=\pi(\delta g)A$，取

$$
 f_m(x)\,dx=(X\mapsto z(\varpi^m X))_*(F(X)dX),
                   \qquad F\in C_c^\infty(\mathfrak j(k)).
$$

$z$ 是 P062 的正根、环面、负根图，各加性坐标 $\mathcal O$ 量一，$K$ 量一。任一幺元坐标若原点微分为恒等，固定 $F$ 的充分深推前密度都相同。取以标准点为心、最大根范数半径 $R$ 的楼球 $\Sigma_R$。用 [P002 §一](P002-building-trace.md)、[P070 §一](P070-truncated-twisted-character.md) 的有效凸截断，$C_1 m\le R\le C_2 m$，$C_1$ 可任取足够大整数，$C_2>C_1$。球和系数系为图不变，因为图只置换整仿射根层。在标准公寓取每个 $J(k)$ 胞腔轨的一份代表 $\sigma$，记 $J_\sigma$ 为保集稳定子。置

$$
 c_\sigma(y)=
   \frac{(-1)^{\dim\sigma}\mathbf1_{\{y\delta\sigma=\sigma\}}}
        {\operatorname{vol}(J_\sigma)}
       \epsilon_\sigma(y\delta)\,
          \operatorname{tr}(\pi(y)A\mid \pi^{U_\sigma}).
$$

支撑外约定为零，$\epsilon$ 是定向符号。若 $\delta\sigma$ 不在同轨，整项为零，若在同轨，所用支撑为紧开陪集，未要求图逐点固定代表。P070 的定向链迹因而成为

$$
 \operatorname{tr}(\pi(f_m)A)=
       \sum_\sigma\int_{J(k)}\mathbf1_{g\sigma\subset\Sigma_R}
         \int F(X)c_\sigma(g^{-1}z(\varpi^mX)\delta(g))\,dX\,dg.     \tag{156.2}
$$

系数有统一紧支和上界，截断半径内仅有限项。

## 三　有贡献的次数及近墙估计

写 $g=h a_\lambda k'$，$h,k'\in K$，
$\alpha_i(a_\lambda)=\varpi^{\lambda_i}$，$\lambda_i\ge0$。Cartan 量为 $O(q^{s_\lambda})$，其中 $s_\lambda=\sum_{\alpha>0}\alpha(\lambda)$，严格内室时恰为 $c_J q^{s_\lambda}$。有贡献必满足

$$
              \lambda_i=O(m),\qquad
                   \lambda-\delta\lambda=O(1).                    \tag{156.3}
$$

第一条由截断。第二条因 $x=z(\varpi^m X)\in K$，且 $g^{-1}x\delta(g)$ 有界，故 $g$ 与 $x\delta(g)$ 的 Cartan 射影相差有界。可在各个足够可除的基本最高权表示上，用右乘有界矩阵和其逆比较算子范数。特别 $a_\lambda^{-1}\delta(a_\lambda)$ 只取有限多个值。

对正根轨道 $o$，记 $b_o=\min(m,\min_{\alpha\in o}\alpha(\lambda))$。在 (156.2) 中固定 $\lambda$，取绝对值，乘 $q^{-md}$ 后，其总贡献至多

$$
                              C q^{-\sum_o(m-b_o)}.                 \tag{156.4}
$$

确用 §一 的有限片，先忽略截断。$b$ 在 $a_\lambda^{-1}(-)a_\lambda$ 下有界，其图搬运同样。记

$$
          n(y)^{-1}h_0^{-1}x h_0\,\delta(n(y))
$$

的正根坐标为 $Y_\alpha$。该元在大胞腔中，有界，负根和环面近幺。由 (156.3) 和系数的紧支，必有 $v(Y_\alpha)\ge\alpha(\lambda)-O(1)$。固定 $y$ 时 $X$ 的体积因而至多

$$
                           C q^{-\sum_\alpha(\alpha(\lambda)-m)_+},
$$

因为以上全坐标变换在有限片上 Jacobian 有界且逆有界，$X$ 的缩放已单独计入。另对每个 $o$ 有

$$
            v\big((n(y)^{-1}\delta(n(y)))_\alpha\big)
                                   \ge b_o-O(1)\quad(\alpha\in o).
$$

左边所取坐标为 $(\delta-1)y_o$ 加只含较低根高的多项式。差分矩阵在去掉一个常值方向后有单位子式，故每轨给至多 $C q^{-(|o|-1)b_o}$ 的体积因子，逐根高相乘。乘上 Cartan 量，用同一轨的各 $\alpha(\lambda)$ 相差有界即得 (156.4)。

所以固定 $0<\kappa<1/4$ 后，略去某个 $\lambda_i<m-\kappa m$ 的全部项，归一误差为 $O((1+m)^{\operatorname{rk}J}q^{-\kappa m})$。这给 P070 中域扭估计的纯图版本，尚须在剩余区域算主项。
