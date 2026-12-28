# N247　常数域群的完整球弱类，双重上界

本篇与 [N245](N245-strict-unramified-upper-twisted.md) 互为检验。逐严格上界用元组，整个球弱类可只用单点球算子。后一证明不需要先识别多腿创生与湮灭。取 [N246](N246-diagonal-for-all-centers.md) 的一般中心版本，保留几何收缩及闭点旋转的输入。所有球系数采用同一归一。

## 一　纯性与完整弱类

令 $\beta:\pi_1(X_0)\to L=D\rtimes\langle\theta\rangle$ 为连续、完全可约、算术椭圆的参数。下文先取有限交换投影，即在 $D_{\rm ab}\rtimes\langle\theta\rangle$ 上像有限。任意这样的标签在每个代数表示中半单、纯零。以下是原 R172 的论证在此的细化，亦可直接用 [Liu 定理 3.4](README.md#liu)。

记像闭包为 $J$，几何像闭包为 $N$。取对应于 $J^\circ$ 的有限连通 étale 覆盖，几何像闭包的单位分量仍为 $N^\circ$。$J^\circ$ 的任一代数字在该覆盖上给秩一字，其几何限制有限，因为真曲线的有理零次 Picard 群有限，按非分歧类域论即可。因此 $N^\circ\subset(J^\circ)_{\rm der}$。反向由算术像模几何像为交换群给出。又 $J/N$ 交换，故 $J$ 对 $S=Z(J^\circ)^\circ$ 的共轭在模 $S\cap N$ 后平凡。此交有限，连通性迫共轭恒等。于是 $S\subset Z_c=(Z(D)^\theta)^\circ$。因交换投影有限且 $Z(D)^\circ\to D_{\rm ab}$ 为等源，$S=1$。因此每个不可约线性分量行列式有限，纯性由原 R172 使用的 $\mathrm{GL}_n$ 定理给出。

取任一余有限的闭点集 $\Omega$，令 $\mathscr E$ 为在这些点上有同一半单球系统、按 $D$ 共轭的完全可约 Galois 标记集。允许所有地方的未歧球代数在其余闭点也作用。下面证明

$$
 \dim (M_\eta)_{\mathrm{sph}(\beta,\Omega)}
      \ \le\ |\mathscr E_\eta|,\qquad
      \mathscr E_\eta=\{\gamma\in\mathscr E:
                              \gamma\text{ 的格作用为 }\eta\}.       \tag{247.1}
$$

左端取联合广义特征空间，整份作用在该空间上半单。右边的标记即使先允许在 $\Omega$ 外分歧，也会处处未歧。

## 二　只用伴随表示排除非半单点

取 [N243](N243-twisted-fixed-stack-and-retraction.md) 的 $W=Z^\sigma$ 中的任一 $E$-点 $\gamma$，具有指定球值。其先验只是 Weil 系统。给 $L$ 的忠实表示 $J_0$，限制到地方半直积的所有外幂都可用于 [N244 §四](N244-twisted-excursion-before-center.md) 的球测试。一处 Frobenius 的全部特征值因而是 $\ell$ 进单位。即使有 Jordan 块，其正负整数次幂都相对紧。几何像紧且次数子群指数有限，故像相对紧。于是按有限商延拓到 $\pi_1(X_0)$。具体地，次数一提升的幂连续延拓到 $\widehat{\mathbf Z}$，在几何群上满足的共轭关系也按稠密性延拓。Chebotarev 和迹特征给

$$
            (\operatorname{Ad}\gamma)^{\rm ss}
                        \simeq\operatorname{Ad}\beta.             \tag{247.2}
$$

同理任一线性表示在半单化后相同。

若 $\gamma$ 像闭包非约化，按 [V. Lafforgue 引理 11.9](https://arxiv.org/pdf/1209.5352#page=144) 及其证明，对张成 $J_0$ 中像线性包的有限元组取失稳余标 $\lambda:\mathbf G_m\to D$。元组的闭包若约化则 $J_0$ 的共同不变子空间均有共同补，与像闭包非约化矛盾。极限存在性通过线性组合传到全部像，因为行列式保持非零且 $J_0$ 为闭嵌入。若 $\lambda$ 在 $D$ 中中央，次数一元素的极限存在迫 $\theta\lambda=\lambda$，此时极限不改变任何元素。故 $\lambda$ 非中央。

$\operatorname{Lie}D$ 上的 $\lambda$ 过滤被 $\operatorname{Ad}\gamma$ 保持。在零次分级上，作用经极限像给出，故固定

$$
              \operatorname{Lie}Z_c\ \oplus\ E\,d\lambda .
$$

直和性来自 $\lambda$ 非中央。这使半单化中平凡表示的重数大于 $\dim Z_c$，违反 (247.2) 和椭圆性。故 $\gamma$ 已完全可约。再用 (247.2) 得它椭圆、伴随纯零。交换投影在忠实的交换半直积表示中也与原投影半单化相同，且约化像的表示已完全可约，故确为有限。若先取可能分歧的完全可约 Galois 标记，上述 $J_0$ 的全局线性同构使各惯性都作用平凡，所以该标记同样来自 $W$。

## 三　限制到光滑开闭部分

每个公共点都有 [N245 §二](N245-strict-unramified-upper-twisted.md) 的 $W_\gamma$。这些开闭部分连同球方程不为零的开集覆盖 $W$，因任一遗漏可在有限型图上找到遗漏的 $E$-点。由拟紧只需有限个。每一部分的粗空间上，取 $\Omega$ 内一个点的所有 $a$ 不变中央余标。它们是地方允许的余标，在 $Z_c$ 上的字为相应余标限制的 $\deg v$ 次幂，生成有限指数格。故固定这一处的中央球值在每个粗空间上只余有限多个点。于是 $\mathscr E$ 有限。

补集上的联合广义特征向量由 [N227 §一](N227-koszul-spherical-bound.md) 的 Koszul 论证排除，格字取 $\eta$。其余部分由 [N245 §三](N245-strict-unramified-upper-twisted.md) 的线和有限 étale 纤维计算，每个相容严格点至多贡献一维。此处线及有限性只用闭点旋转和 (243.3)，没有用 N245 §一 的元组分离。得 (247.1) 且全部球算子同时半单。

**两项说明。** 其一，地方球测试在余有限处按给定地方钉住标架作，推得 (247.2) 只用全 $L$ 表示的限制。反向没有从这一个伴随同构断言任意地方标签均已匹配。其二，左端先取模格的全部紧支函数，取一处分裂闭点时由 [N221](N221-cuspidal-socle-and-residual-rank.md) 的常数项论证还可知所留空间均尖。任意曲线上此类点无穷。亏格零时直接用 N245 末段及环面中央球平移，若只给余有限处的值，取 $\Omega$ 内有限多个次数最大公因数为一的点即已给全部不变余标的平移值。
