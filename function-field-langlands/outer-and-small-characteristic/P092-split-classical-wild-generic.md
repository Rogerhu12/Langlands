# P092　分裂经典型一般野标记的逐严格泛一

**定理及范围。** 在题设授权的原链范围内采用其结论，其余输入为 [P016](P016-temperedness.md)、[P043](P043-split-tame-depth-zero.md)、[P050](P050-generic-tame-implies-elliptic.md)、[P072](P072-twisted-character-leading-term.md)–[P079](P079-wild-cyclic-generic-inequality.md)、[P083](P083-classical-generic-lower-bound.md)、[P089](P089-very-good-unramified-bound.md) 及 [P090](P090-coprime-cyclic-monotonicity.md)–[P091](P091-unipotent-generic-count.md) 中的新证明和所列文献步骤。取分裂连通约化群 \(G\)，物理中心为环面。导根系为经典型的积。A 型因子允许任意 \(p\)，有非 A 经典因子时取 \(p\ne2\)。任意 \(\ell\ne p\)，设 \(\sigma:\Gamma_F\to\widehat G\) 连续、有限系数、有限分歧、算术完全可约、算术椭圆且交换投影有限。则
\[
           \boxed{\ \sum_{\pi\ {\rm cusp}}m_\sigma(\pi)
                       \prod_v \dim(\pi_v)_{U_v,\xi_v}=1.\ }        \tag{92.1}
\]
这里 \(m_\sigma\) 为尖点空间中指定严格 excursion 广义分量的实际重数。左端唯一的逐处泛副本有非零全局 Whittaker 系数。允许任意野分歧、单值和 \(p\mid |W_G|\)。这是原 R198 这一行的推广，非泛成分及剩余离散谱并未由 (92.1) 决定。

## 1　把任意 A 型因子分离，允许特征整除矩阵阶数

设更一般地
\[
                G_{\rm ad}=\prod_{i\in I}\mathrm{PGL}_{n_i}
                                          \times H_{\rm ad}.
\]
令 \(H\) 是 \(H_{\rm ad}\) 在 \(G\) 内的逆像，\(Z=Z(G)\)。它是分裂连通约化群，中心 \(Z\)。确 \(G\to G_{\rm ad}\) 是分裂环面为核的光滑满射，基变后得 \(H\) 的光滑连通性及约化性，中心的等式由 \(H_{\rm ad}\) 伴随立即得到。单连覆盖给出各映射 \(j_i:\mathrm{SL}_{n_i}\to G\)。其中心 \(\mu_{n_i}\) 送入 \(Z\)，由于
\[
         X_*(Z)=\operatorname{Hom}(X^*(Z),\mathbf Z)
                     \longrightarrow
                   \operatorname{Hom}(X^*(Z),\mathbf Z/n_i)
\]
满，可延成 \(\lambda_i:\mathbf G_m\to Z\)。这里用群概形，允许 \(\mu_{n_i}\) 不光滑。于是
\[
                (s,z)\longmapsto j_i(s)\lambda_i(z)
\]
沿 \(\mathrm{SL}_{n_i}\times\mathbf G_m\to\mathrm{GL}_{n_i}\) 下降为 \(J_i\)，因为它杀掉反对角的 \(\mu_{n_i}\)。各个像与 \(H\) 以及彼此交换，可在共同的单连覆盖乘中心上检验。因此有
\[
       v:\widetilde G=\prod_i\mathrm{GL}_{n_i}\times H\longrightarrow G,
           \quad ((g_i),h)\longmapsto\left(\prod_i J_i(g_i)\right)h .
\]
其在伴随群上为恒等，在中心上为 \(((z_i),z)\mapsto z\prod_i\lambda_i(z_i)\)。故它是分裂中心环面 \(\mathbf G_m^{I}\) 为核的商映射。

对任意这样的中心环面商，由原文 [I](https://hexagonmath.org/2611.00398v1) 的 “Pullback along a central map” 和 “Descent along a quotient by a central torus”，
\[
                       a_G(\sigma)=a_{\widetilde G}(\widehat v\sigma).
                                                                  \tag{92.2}
\]
确 \(\widehat v\) 为闭嵌入，像含上方对偶导群。像内两份参数的共轭可在像中实现，因为上方每个元是像内元乘中央元。严格 excursion 成分由不变量环的满射识别。提升参数给出的中心字在核上平凡，故其整份上方尖点空间都可下降。Hilbert 90 给全域及地方有理点的满射，各地方不可约按膨胀对应，幺根和 Whittaker 余不变逐项相同。对实际乘积群，固定各自的完整中心字取相容的乘积中心格。尖点函数为各因子的张量积，按 I “Products” 的 excursion 张量公式，并可取其它因子单位函数读出每个因子的广义成分，由此
\[
           a_G(\sigma)=\left(\prod_i a_{\mathrm{GL}_{n_i}}(\sigma_i)\right)
                                       a_H(\sigma_H).             \tag{92.3}
\]
各分量交换投影仍有限，因 \(\widehat v\) 保持导群，椭圆性由伴随作用相同逐项继承。

## 2　球上界及更一般的根系范围

当 \(\sigma\) 处处未歧，沿 \(v\) 得完整弱类的双射。事实上上方任一弱同类标记至 \(\widehat{\widetilde G}/\widehat G\) 的投影在几乎所有 Frobenius 为一，该商是环面，故投影平凡。其像在 \(\widehat G\) 内，共轭和弱同类均在这个子群内判断，由 §一 的同一理由。对乘积群，弱类是各弱类的积，尖点球函数的相应维数亦相乘。

对 \(H\) 的非 A 导因子，只要 \(p\) 非常好，P089 给出球上界。对各 \(\mathrm{GL}_{n_i}\)，P089 的同一证明对所有 \(p\) 成立。确 P089 §一 末段的迹型对任意阶矩阵代数均非退化，幂零元的核旗在任意域有理，Levi 为矩阵群乘积。P089 §二 的探测器用 [P087](P087-Hecke-lisse-nilpotent-any-p.md)，该文无 \(p\) 条件。其余 §二–三 步骤只取这两项输入。这给 \(\widetilde G\) 的球上界，故由拉回单射给 \(G\) 的球上界。从 (92.2) 也可直接对全泛数比较，因为未歧时每处都是相同的幺正整主系。这里保留了 \(p\mid n_i\) 的可能性，不对 \(\mathfrak{sl}_{n_i}\) 使用迹型。

## 3　强归纳及循环塔

在本条的经典根系范围，所有导因子除 A 型外均为非常好特征。任一满秩半单中央化子的根系仍为经典型，可在各经典矩阵群中按特征值对与自反特征值空间逐块看出。取中心商及补全不改变该根系。于是 P079 的每个真低节点均在相同范围内，且根数严格更小。对所有这些根系的分裂环面中心群，以绝对根数作强归纳，基项环面用类域论。

取当前 \(G\)，先由 §二、P083 和 P091 得纯幺惯性的 (92.1)。该步未调用任何真低群归纳。对给定的一般 \(\sigma\)，取 [P076](P076-solvable-inertia-tower.md) 的保完整像循环塔。每步在新未歧处惯性满且次数被 \(M=|W_G|\) 整除。塔顶所有严格同弱类标记均仅有幺幂惯性，故其 \(A=N\)，其中 \(N\) 是各层指定完整弱类的共同严格数。

沿塔下降。假设上层 \(A=N\)。一个下层来源 \(\rho\) 给出额外延拓 \(\rho c^\lambda\)，采用 P079 的记号。它仍为算术椭圆，因限制到上层后已椭圆。其交换投影不变，故由 P083 各个
\(a(\rho c^\lambda)-1\)
均非负。P079 所需的真低群逐严格泛一已由更小根数的归纳给出。故 (79.1) 化为
\[
       zN\le zN+\sum_{\rho,[c]}(a(\rho c^\lambda)-1)\le zN.
\]
取 \(c=1\) 得下层每份严格类 \(a(\rho)=1\)，不需选择某个严格标签的提升实施者。逐步下降到原域即得 (92.1)。P083 提供一份全局泛积分非零的严格副本，因 (92.1) 它就是该唯一的逐处泛副本。证毕。

**可复用的条件结论。** §一–二 的球上界还适用于任意非 A 因子均为非常好特征的群。若其真低树始终满足同一条件，并能在整棵树的物理环面中心模板上提供同 P083 的泛下界，则 §三 的证明直接给出 (92.1)。对 \(p=2\) 的非 A 经典型，本篇未证明所需的球上界。
