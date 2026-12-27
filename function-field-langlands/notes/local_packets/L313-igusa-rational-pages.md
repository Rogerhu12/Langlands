# L313　Igusa 强正则有理页的全域判据

沿 L311，写 \(D_0=Z(G)\) 连通，\(G_0=G/D_0\) 伴随，\(K=\widehat{G_0}\)。假定
\[
                       \sum_v\kappa_G(b_v)=0\quad\text{于 }\pi_1G .
\]
使用 [Hamacher–Kim, On G-isoshtukas over function fields，简称 HKI](https://arxiv.org/abs/2003.07389) 的算术 \(\sigma\) 约定，及 T183、T222 的搬运方向。若局部同构类改以逆 Frobenius 描述，先同时作 \(b\sigma\mapsto(b\sigma)^{-1}\)。这将局部 \(\kappa\) 一律取负，在 \(\sigma\) 共轭类的识别下不改 \(J_b\)。

令 \(\gamma\in G(F)\) 为给定强正则有理不变量的一份有理基页，要求其在 \(G_0\) 的像 \(\gamma_0\) 亦强正则。写 \(I=Z_G(\gamma)\)，\(I_0=I/D_0\)。所涉不变量由 L311 的 \(w\) 确保 \(I_0\) 各向异性。任一实际点的不变量总有这种有理代表，见 T183 §1 和中心 Hilbert 90。

## 1　分类

有下列没有附加除群的参数化。

* 在给定不变量上，(624) 的全域对由 \(\alpha\in B(F,I)\) 编号，只须其局部像满足 \(\alpha_v\mapsto b_v\in B(F_v,G)\)。
* 同一不变量上的 \(J_{b_v}(F_v)\) 有理共轭轨恰由
\[
       {\cal P}_v=\{\alpha_v\in B(F_v,I):\alpha_v\mapsto b_v\}
\]
编号。中央化子经搬运即 \(I\)，全域中央化群为 \(I(F)\)，局部中央化群为 \(I(F_v)\)。

确若 \(a\in J_\beta(F)\)，则 \(a\) 的稳定不变量由 \(\sigma\) 固定，因 \(a=\beta\sigma(a)\beta^{-1}\)，故为有理。过 \(\breve F=\bar{\mathbf F}_q F\)，有 \(a=g\gamma g^{-1}\) 对某 \(g\in G(\breve F)\)，因 \(H^1(\breve F,I)=0\)（HKI §2.2；亦见其 Theorem 6.7 的证明）。于是
\[
                             \alpha=g^{-1}\beta\sigma(g)\in I(\breve F).
                                                                     \tag{626}
\]
改变右侧搬运 \(g\mapsto gi\)，恰给 \(I\) 中的 \(\sigma\) 共轭。改变左侧同源标架或用 \(J_\beta(F)\) 共轭则不变。反之取 \(\beta=\alpha,\ a=\gamma\) 即得原对。局部同证，使用完备最大未歧域上 \(H^1(\breve F_v,I)=0\)，此处又可用该域绝对 Galois 群在素于 \(p\) 部分上上同调维数一，因分裂域可取度数整除 \(|W|\) 且 \(p\nmid |W|\)。具体先由分裂域和 Hilbert 90 知 \(H^1\) 被该度数所杀，再用 Kummer 正合列。中央化子经 (626) 由 \(I\) 本身共轭下降，故不改。

个别 \(\beta\) 过不同处有不同 Newton，未必从某一全域基本类得到。上述参数化没有把 \(\beta\) 本身预先等同于固定的全域同源类。

## 2　全域拼合

一列几乎处处为零的 \(\alpha_v\) 能从全域拼合，当且仅当
\[
       \sum_v\kappa_I(\alpha_v)=0\quad\text{于 } X_*(I)_{\Gamma_F}.    \tag{627}
\]
可拼时原像数为 \(|\Sha^1(F,I)|\)。确取 \(E/F\) 有限 Galois 分裂域，HKI §2.5、Proposition 3.1、Lemma 3.4 将局部化识别为
\[
 \bigl(\operatorname{Div}(E)_0\otimes X_*(I)\bigr)_{\Gamma}
   \longrightarrow
 \bigl(\operatorname{Div}(E)\otimes X_*(I)\bigr)_{\Gamma}
   =\bigoplus_v X_*(I)_{\Gamma_v},
 \qquad \Gamma=\operatorname{Gal}(E/F).
\]
这里 \(\operatorname{Div}(E)_0\) 用不乘次数的增广核。取余不变右正合即得 (627)，亦见 [Kottwitz (15.12)、Proposition 15.6](https://arxiv.org/abs/1401.5728)。核为 \(\Sha^1\)，因局部 Newton 均零迫全域 Newton 为零，此时类来自 \(H^1(F,I)\)，由 HKI Lemmas 4.5–7 及其局部版本，且这些一次类注入相应的 \(B\)。也可直接在上列取有理系数，核为挠群，对环面 \(B\) 的挠部正是一次类。

在所定 \(\kappa_G\) 总和为零时，(627) 只须在 \(X_*(I_0)_{\Gamma_F}\) 核对。确余下差来自 \(X_*(D_0)\)，而它射入 \(\pi_1G\) 为单，因复合到交换商的余标格为有限指标嵌入。局部 \({\cal P}_v\to{\cal P}_{0,v}\) 亦为双射。任取伴随页及其向 \(B(F_v,I)\) 的一份升，两份 \(G\) 类在伴随 \(B\) 中相符，故只差 \(B(F_v,D_0)\) 的作用。可在 \(\breve F_v\) 上用 Hilbert 90 提升 \(\sigma\) 搬运直接看出。调整这份中心作用，得到具有指定 \(b_v\) 的唯一升。同理 \(\Sha^1(F,I)=\Sha^1(F,I_0)\)，因 \(D_0\) 分裂，Hilbert 90 和 Brauer 互反给一次局部核的同构。

## 3　局部页有限及几何展开

虽然 \(B(F_v,I)\) 可能无限，\({\cal P}_v\) 有限。确 \(\alpha_v\) 的 Newton 只能取 \(\nu_{b_v}\) 在几何环面中的有限多个搬运，取有理系数后 Newton 决定 \(\kappa_I\)。几乎处处 \(b_v=1\)，基页剩余强正则且整，\(I\) 未歧，整页只有基页，见 T183 §2。故一个给定不变量上只需有限个本地选项，且仅有限处有非零选择。

按 T183 §4 在分裂中心上作有限级中心字 \(\chi\) 投影，轨道量用伴随商。具体在 \(D_0(F)\backslash D_0(\mathbb A)/\Xi\) 用总量一，先对测试作逆 \(\chi\) 等变投影。固定一份有理升 \(\gamma\) 后，所有其它有理升由 \(D_0(F)\) 给出，逐项积分时须在取这个紧商平均之前展开全域有理中心的和。等价地，在 \(D_0(\mathbb A)/\Xi\) 对原紧支测试乘 \(\chi\) 积分为逆字等变测试。由于 \(\chi\) 在有理点平凡，两种计算相同。各地的有理搬运均提升，中央化子的有理点亦提升。于是伴随轨道量按 T183 的约定只留中心字权，体积因子用 \(I_0\)。

记 \(A=\widehat I_0^{\Gamma_F}\) 有限。固定一个伴随不变量，在 (624) 的贡献为
\[
             C_{I_0}\sum_{t\in A}
                \prod_v\sum_{\alpha_v\in{\cal P}_v}
                 \langle\kappa_{I_0}(\alpha_{0,v}),t\rangle^{-1}
                 O_{v,\alpha_v}(f^{(s)}_v),                          \tag{628}
\]
其中 \(C_{I_0}\) 与 T183 (183.3) 完全相同。确 (627) 按此有限群 Fourier 求和给出，每一非空原像的重数和体积已在 §2 及本节核定。换向时配对可同时取逆，本文选与 T222 在基本类相同的方向，局部 Kottwitz 的符号据此固定。局部非基本元投影在 \(X_*(I_0)_{\Gamma_v}\) 未必是挠元，故**不能**预先把 \(t\) 只读到 \(\pi_0\widehat I_0^{\Gamma_v}\)。所余连通权将在 L314 单独计算。
