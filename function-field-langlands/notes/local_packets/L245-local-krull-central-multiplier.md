# L245　先在局部消去所有模层，R174 只在特征零比较一次

## 1　所避免的输入

在 work/root 内，Xue.txt 为 [1811.09513](https://arxiv.org/abs/1811.09513)，不是 Li-Huerta 的 [51]。LH.txt 3703–3741、4432–4434 引的是 Xue [2012.12833](https://arxiv.org/abs/2012.12833) 的 Proposition 6.0.10、Theorem 6.0.12。该公开稿 §6 允许非分裂，取 \(E\) 系数并模中央格；引言在 §1 前将整数版留待续写。Xue [2001.05805](https://arxiv.org/abs/2001.05805) 又以分裂为基本假设。LH §6.8 本身对 \(\mathcal O\) 有所断言。下面将 R174 的局部至全域比较降至只需特征零的一次比较，因而无需扩大 Xue 已展示的证明范围。

关键只用 [FS](https://people.mpim-bonn.mpg.de/scholze/Geometrization.pdf) VII.7.4、IX.2.2 和 [Dat–Helm–Kurinczuk–Moss](https://arxiv.org/abs/2203.04929) Theorem 1.1。甚至无需通过 FS IX.5.2 或 DHKM Corollary 3.5 搬运带系数的谱中心。

## 2　消去引理

取 \(\mathcal O\) 如 R174，\(K\) 为紧开 pro-\(p\) 群，\(R_K=C_c(G/K,\mathcal O)\) 取左平移，\(\mathscr H_K=\operatorname{End}_G(R_K)^{\rm op}\) 按 \(\operatorname{vol}(K)=1\)。任取 \(D(G,\mathcal O)\) 的紧对象 \(A\)。有

1. \(W=\operatorname{Hom}_{D(G,\mathcal O)}(R_K,A)=H^0(A)^K\) 是对 \(\mathscr H_K\) 中心的有限模，中心为 Noether 环，作用由预合给出。
2. 若有限族 \(u_i\in W\) 约化到 \(D(G,\mathcal O/\varpi^n)\) 对一切 \(n\) 都为零，则存在**同一个**
\[
              z=1+\varpi z_1,\qquad z_1\in Z(\mathscr H_K)
\]
使 \(u_i d_z=0\) 在 \(D(G,\mathcal O)\) 成立。这里 \(d_z(1_K)=z\)。

证明如下。紧性表明 \(A\) 在有限多个 \(R_{K_a}\) 的厚子范畴中，可选各 \(K_a\) 为紧开 pro-\(p\) 群。取一个 \(J\subset K\cap\bigcap K_a\) 紧开 pro-\(p\)，用有限平均将每个 \(R_{K_a}\) 写为 \(R_J\) 的直和项。DHKM Theorem 1.1 给 \(\mathscr H_J\) 对自身中心为有限模，中心为有限型 \(\mathcal O\)-代数。由 \(R_J\) 投射和长正合列，\(\operatorname{Hom}(R_J,A[i])\) 对该中心为有限模。

沿平均幂等 \(e=e_K\in\mathscr H_J\)，有 \(W=eH^0(A)^J\) 及 \(\mathscr H_K=e\mathscr H_J e\)，所取中心作用经 \(z'\mapsto ez'e\in Z(\mathscr H_K)\)。故 \(W\) 对后一个中心有限，再用一次 DHKM Theorem 1.1 即得 1。实际上 \(eZ(\mathscr H_J)e\) 已够。

对余纤维 \(A\xrightarrow{\varpi^n}A\to A\otimes^L\mathcal O/\varpi^n\) 作 \(\operatorname{Hom}(R_K,-)\)，用自由换系数的伴随，得 \(u_i\in\bigcap_n\varpi^n W\)。写 \(N=\bigcap_n\varpi^n W\)，在 Noether 环 \(Z(\mathscr H_K)\) 上由 Artin–Rees 有 \(N=\varpi N\)。对一份有限生成元写等式 \(n=\varpi Bn\)，以 \(\det(1-\varpi B)\) 湮灭 \(N\)。此即 2，要点是中心作用本来就按**预合**定义，故没有任何引入取逆或协变差异的搬运动作。

## 3　应用于 (174.2)

取
\[
                   A=j^*T_Uj_!R_K .
\]
FS.txt 14014–14026、16552–16554 的两项结论给 \(A\) 紧。确 \(j_!R_K\) 是有限支撑、各层紧的对象，Hecke 作用保紧，紧对象的每个留数层紧。这里 \(j\) 是平凡束层，\(j^*\) 的值域正是普通 \(D(G,\mathcal O)\)。FS 的紧性只需在**固定的** \(\mathcal O\) 与固定的 \(U\) 上使用。

令
\[
        u_{ij}=\varpi^d\sum_s j^*[A_s]_{\gamma,R_K}\ d_{k_{s,ij}}
          \in \operatorname{Hom}_{D(G,\mathcal O)}(R_K,A).
\]
这里 \(d\) 含 R173 的整体分母及 (174.2) 的次幂。按 R174 §1 的换系数，(174.2) 说明所有 \(u_{ij}\) 满足 2。于是用同一个 \(z\) 有
\[
                \sum_s j^*[A_s]_{\gamma,R_K}\ d_{k_{s,ij}} d_z=0
                         \quad\text{在 }D(G,E),                    \tag{501}
\]
其中 \(E=\operatorname{Frac}\mathcal O\)。式中每个 \(k_{s,ij}\) 可用 \(k_{s,ij}*z\) 代替，因 \(z\) 中央。这里清除 \(\varpi^d\) 后再作任何局部与全域比较，完全没有随 \(n\) 改变的输入、截断、真空、稳定子重数或远处层。

按 R174 §§2–4 的特征零比较，对每个固定 \(x\) 只需用一次 (501)，将 \(d_{k_{s,ij}}d_z(1_{xK})\) 作为输入。真空推前后如原文闭合，得到 (174.4) 中的 \(R(\check k_s)\) 统一再乘 \(R(\check z)\)。在 \(\pi^\vee\) 的选定尖点上此额外因子可逆。理由是固定有限层尖点空间有限维且有 \(\mathcal O\)-格，即取有限个共同支撑点上的整值函数同尖点空间相交，再按需要作有限扩张。\(R(\check z_1)\) 的卷积系数整，按右 \(K\) 陪集求和，保持这份格。

因此 \(1+\varpi R(\check z_1)\) 模素元为恒等，在尖点层可逆。亦可先取消共同因子再限制到共同行为空间，或在 (174.5) 双线性转置后消去 \(\pi_v(z)\)。这里 \(\pi^\vee\) 及其正规化中心字取固定中央格上平凡的模型，如 R174。即使只取有限维的给定 Hecke 稳定尖点子空间，也可由有限个点值给出同样格。于是后面的普通第二伴随和闭轨论证完全不变。

## 4　适用边界

(501) 独立于 LH 关于截断的估计，也独立于带输出局部比较是否已证。所需的局部输入只有 (174.2) 及其确为整数表达式的逐次导出约化。它不宣称 \(H^0(A)\) 的每个模层可分离，也不宣称 \(1+\varpi z_1\) 对所有特征零光滑表示都可逆。只在有限层、固定中央格的实际尖点上使用其逆。R174 §§2–4 仍需核验特征零带输出比较、两个框的方向、Hecke 作用及闭合与游程的相容。
