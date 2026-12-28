# N144　专化像上的几何谱作用与算术 Shtuka 迹

沿 [N143](N143-Beilinson-specialized-image.md)，$C\subset D=\mathrm{Shv}(Y_k)$ 是专化像生成的满子范畴，$Z=\mathrm{LS}^{\rm restr}_{\check G,k}$，$\Phi=(\mathrm{Frob}_{Y_k})_*$，$Z^{\rm ar}=Z^{\mathrm{Frob}}$。假设闭曲线下降到 $\mathbf F_q$。提升曲线不必带 Frobenius 提升。

**命题。** $C$ 有 $\mathcal Q=\mathrm{QCoh}(Z)$ 的作用，$S_0:A\to C$ 为 $\mathcal Q$-线性 Verdier 商且保紧，$\Phi$ 在 $C$ 上是相应半线性自等价。以 [A3 §§3–4](https://arxiv.org/pdf/2102.07906#page=27) 的归一化，有

$$
 \operatorname{Tr}(\Phi,C)\simeq
       C_c(Y_k(\mathbf F_q),\overline{\mathbf Q}_\ell) ,           \tag{144.1}
$$

与球算子、算术局部系统上的函数作用相容。确切地，右侧为增强迹对象
$\mathcal T_C\in\mathrm{QCoh}(Z^{\rm ar})$
的 $\Gamma_!$。下文给出用到的几何条件，避免把 A3 的特殊端幂零支撑假设原样带入。

## 一　谱作用

在泛端 $A$ 上，多腿 Hecke 是由 $Z$ 上的通用局部系统作用给出的。对 $a\in A$，应用 [GR 命题 4.2.5 和 §4.3](https://arxiv.org/pdf/2508.02237v1#page=32)，有

$$
 H_{V,k}(Sa)\simeq\mathrm{Sp}(H_{V,K}(ia))
      \in C\otimes\mathrm{QLisse}(X_k)^{\otimes I},                \tag{144.2}
$$

其中 $V\in\operatorname{Rep}(\check G)^{\otimes I}$。这里取 $Z$ 的理由是通用系数已由闭曲线的局部系统提升，专化在这些系数上取回原局部系统。先在谱有限型测试上用外积及 lisse 系数的交换，再用 GR §4.3 的连续延拓。此识别和融合、逐腿复合作用都相容，见 GR §4.2 的对角方块。

(144.2) 的外积像是全忠实、对余极限封闭的。确 $j:C\to D$ 有连续右伴随，故张量后仍全忠实。再用全层外积的全忠实性以及 $\mathrm{QLisse}$ 的全忠实张入，见 [A1 附录 E.9、F.9](https://arxiv.org/pdf/2010.01906v2#page=310)。这里不从腿方向微分为零反推存在外积分解，无需该处带半维条件的本质满性。由 $C$ 的生成方式，(144.2) 对所有 $C$ 中对象成立，且全部相容性随全忠实性降下。因此 [A1 定理 8.1.4、§14.3](https://arxiv.org/pdf/2010.01906v2#page=162) 的形式论给 $\mathcal Q$-作用，及 $S_0$ 的 $\mathcal Q$-线性。$S_0$ 的右伴随连续，且由 $\mathcal Q$ 半刚性仍为线性，参见 [GR §1.1.8](https://arxiv.org/pdf/2508.02237v1#page=9)。

$P_k=H_{\mathcal R,k}$ 由共用的 Ran 系数、定位及 $\Gamma_!$ 典范地构造。Frobenius 在曲线的 étale 层范畴和 $Z$ 上给相容自等价，保持通用对象、张量单位及 $\Gamma_!$，故同时作用于所有腿使 $\mathcal R$ 保持不变。也可在 [A3 §2.4](https://arxiv.org/pdf/2102.07906#page=25) 的对角代数定义中直接换元。于是 $\Phi$ 和其逆均保持 $P_k$ 的像 $C$，Hecke 等变性给谱半线性。

## 二　给紧支迹的那一份对角核

令

$$
     v_b=(\Delta_{Y_b})_!\mathbf1,\qquad
       b=K,k,\qquad L=P_k^{(2)}v_k .
$$

这里用普通外积和 $!$ 对角，不再用 N143 的精细 $*$ 对角。断言

$$
           L\in C\otimes C,\qquad P_k^{(1)}v_k\simeq L.            \tag{144.3}
$$

在泛端用 [A2 命题 3.1.4](https://arxiv.org/pdf/2012.07665#page=31)。对限制 $Z$ 的版本，在整份单位上再投影到 $Z$。交换两端时所作的 Chevalley 变换保 $Z$，因为它与曲线专化交换。故 $P_K^{(2)}v_K=P_K^{(1)}v_K$ 是 $A\otimes A$ 中的核。再用 GR 推论 5.1.5 的 $\mathrm{Sp}(v_K)=v_k$ 与带参数的投影相容性，即得到 (144.3)。这一步只用泛端的外积定理。

在 $C$ 上取

$$
           (F,F')\longmapsto R\Gamma_c(Y_k,F\otimes^*F').
$$

由 (144.3) 它以 $L$ 为对偶单位。确把 $L$ 写作第一槽的投影，与第二槽的普通张量和紧支推前交换，该收缩为 $P_k$ 作用在 $F$ 上。未投影的 $v_k$ 在此收缩中给恒等，因普通拉回和紧支推前基变。交换投影与另一槽的运算可按 [A2 §1.1、§3.2.6](https://arxiv.org/pdf/2012.07665#page=32) 对任一 Ran 核逐项做。由 N143，$P_k|_C=\mathrm{Id}_C$。交换两槽亦然，给出两个三角恒等式。

## 三　迹与腿

对任意 Ran 输入 $B$，以 §二 自对偶计算 $\mathrm{Tr}(H_B\Phi,C)$。$\Phi$ 的对偶是逆函子，因为在两槽上同时作 Frobenius 拉回不改紧支上同调。因此

$$
 \begin{split}
     \operatorname{Tr}(H_B\Phi,C)
      &=R\Gamma_c(Y_k,\operatorname{Graph}_{\rm Frob}^*
                                  (\mathrm{Id}\boxtimes H_B)L)\\
      &=\mathrm{Sht}(B\star\mathcal R)
        \simeq \mathrm{Sht}(B).                                   \tag{144.4}
 \end{split}
$$

前两式即 [A3 §4.4](https://arxiv.org/pdf/2102.07906#page=33) 的计算。最后一步用 A3 推论 2.4.9 的 $\mathrm{Loc}(\mathcal R)=\mathcal O_Z$ 及定理 3.1.3、推论 3.1.4 的 $\mathrm{Sht}$ 经 $\mathrm{Loc}$ 分解。后者在 A3 §3.2 的证明只用通常 Shtuka 紧支上同调和 Xue 的光滑性，未假定任何特殊端的幂零锥维数。在 $B=\mathbf1$ 即 (144.1)。

最后说明算子相容性。A3 §4.5 的增强迹构造只用 §一 的半线性作用、范畴可对偶性及 (144.4)。在多腿上它给

$$
       \mathrm{Sht}_I(V)=
       (\Gamma_!(Z^{\rm ar},-)\otimes\mathrm{Id})
          \left(\iota^*\mathrm{Ev}_I(V)\otimes \mathcal T_C\right),
                  \qquad \iota:Z^{\rm ar}\to Z .                   \tag{144.5}
$$

保留 [A3 §§4.5.5–7](https://arxiv.org/pdf/2102.07906#page=36) 的部分 Frobenius 匹配。这里的计算在同一个核 $H_{B\star\mathcal R}$ 上进行。把一条腿移过 Frobenius 图，即把这条腿的修改从复合的一端移到另一端，给 A3 所用的部分 Frobenius。辅助的 $\mathcal R$ 在其余腿上，以融合交换，且其定位为带典范结构的单位。于是换成 (144.3) 的对偶单位并不改变该匹配。用表示的余求值产生两腿、在闭点取相应次数的部分 Frobenius、再以求值消去两腿，(144.5) 左侧为通常球算子，右侧为相应 Frobenius 迹函数乘法。方向与 Tate 扭沿原 R176。这里没有另用经典层函数字典的强形式来识别 (144.1)。

**边界。** 尚待在给定算术椭圆点上计算 $\mathcal T_C$。仅从 $S_0$ 为 Verdier 商不能假设它等于全部泛端对象，也不能假设任意选定的泛端等价和 Frobenius 交换。
