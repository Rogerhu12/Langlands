# P104　任意分裂良素数的椭圆半单泛件与全部自扭

本条将原 cc9/R2929 的个别严格泛实现改用 [P093](P093-split-good-prime-generic.md)，给 [P097](P097-cyclic-reciprocal-identity.md) §二 第 1 项。令 $G$ 分裂、物理中心为环面，$D=\widehat G$，$A=G/G_{\rm der}$。本条不要求物理导群单连。对任一椭圆半单 Weil 标记 $\mu$ 有一份超尖 $g_\mu$ 满足

$$
 \phi_{g_\mu}\simeq\mu,\qquad \dim\operatorname{Wh}(g_\mu)=1,\qquad
   g_\mu\otimes\chi\simeq g_\mu
       \quad(\chi:W_k\to\widehat A,\ \chi\mu\sim_D\mu).            \tag{104.1}
$$

假设仅为当前群的全域有限像、算术椭圆、分解群已满的一类严格标记有全泛一。P093 的范围给各因子通常良素数，纯 A 型任意特征。

**证明。** 有限惯性和半单 Frobenius 使 Frobenius 某一幂落在中央化群中，再取幂即落在 $Z(D)^\circ=\widehat A$。在该环面取根后用未歧字扭成有限像，所有自扭保持不变。记有限像为 $\Gamma$，对应 $L/k$。有限 Weil 商延至 Galois 商，因为惯性核开且 Frobenius 幂有限。

用原 R200 §二 的固定域构造。具体在 $\mathbf F_q(t)$ 的零处逼近生成 $L/k$ 的可分多项式，在另外三个好点取约化分解型 $(n),(n-1,1),(2,1^{n-2})$，$n=[L:k]$。$n\le2$ 按通常方式只保留必要条件。弱逼近与 Krasner 使全域分裂域的零点分解群为所给 $\Gamma$ 的正则置换，完整群由这些分解型为 $S_n$。取 $\Gamma$ 固定域 $F$，所得地方 $F_v=k$，全域商 $\rho:\Gamma_F\to\Gamma\subset D$ 在 $v$ 已满，椭圆且有指定严格局部类。按题设全泛一，严格块有唯一的逐处泛实际副本 $\Pi$，且各地方泛维数均一。由严格地方整体相容，$\Pi_v$ 的标记为 $\mu$，因椭圆而超尖。

任一自扭 $\chi$ 必经 $\Gamma$，确核中元素在共轭前后皆为一。取全域字 $\chi_F=\bar\chi\circ\rho$，用同一个共轭元即有 $\chi_F\rho\sim_D\rho$。这个字经 $A$ 拉回后在物理中心平凡，因为投到 $\widehat{Z(G)}$ 的共轭不变量不变。实际乘字保持**严格**块。按胡伯阳 [I](https://hexagonmath.org/2611.00398v1) 的 “Products” 和 “Pullback along a central map”，在 $G\times A$ 先取 $\rho\boxtimes\chi_F$，再沿

$$
                      G\to G\times A,\quad x\mapsto(x,x_A)
$$

拉回。此同态的像正规，为 $(x,a)\mapsto ax_A^{-1}$ 的核，核平凡。对偶映射沿第二因子乘入中央环面。可取前后一致的中央次数格，因为字有限阶。逆字同理，故各严格块间为双射。此处不从球弱同类直接推断严格块相同。乘字不改 Whittaker 余不变，逐处泛的唯一性给 $\Pi\otimes\chi_F\simeq\Pi$。取 $v$ 并还原原未歧扭，得 (104.1)。

**结论的强度。** 只选出一个对全部中央自扭固定的泛件。单凭此条不能排除其它泛件。在循环比较中它使平均行在这一坐标上的值仍是整数，这是 P097 用来排除其它泛件的关键。
