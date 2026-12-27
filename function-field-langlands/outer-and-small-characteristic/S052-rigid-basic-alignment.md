# S052　任意图下基本层与刚性内扭的逐处对齐

这里解决把外型几何真空同普通有序转移比较时的框架问题。给定局部同一实际内型，两份同构可以差实际**伴随群**的元素，未必可由实际群的有理元素提升，因而不可仅据同一内型类辨认两张局部重数表。下述构造给出可对任意平衡的地方表同时使用的同构，歧义只有实际群的有理内共轭。它允许任意图和任意特征，包括非光滑的导群中心。

## 一　设定与结论

\(G/F\) 为任意准分裂群，满足 \(G_{\rm der}=G_{\rm sc}\) 及 \(Z=Z(G)\) 是环面。记 \(T=G/G_{\rm der}\)，\(C=Z(G_{\rm der})\)，故 \(1\to C\to Z\to T\to1\) 是 fppf 正合列。取 \(D=\widehat G,\ K=D_{\rm der},\ E=Z(K)\)。固定与全域刚性带相容的延拓处 \(\dot v\)。用加法记字，令
\[
 L_0=X_*(Z)=X^*(D/K),\quad L=X_*(T)=\pi_1(G)=X^*(Z(D)),\qquad
 L/L_0=X^*(E).
\]
给定有限支撑的 \(\lambda_v\in L\)，令 \(h_v=\lambda_v|_E\)。假设
\[
                 \sum_v\lambda_v=0\quad\text{于 }L.               \tag{199}
\]
这蕴含 \(\sum h_v=0\)，反之每组满足后一式的 \(h_v\) 都能取 (199) 的提升。只要先任意提升再在一处减去总和。

记 \(b_{v,\lambda}\in B(F_v,G)_{\rm bas}\) 为 \(\lambda_v\) 在 \(L_{\Gamma_v}\) 的像，\(z_{v,h}\) 为 [O039 §一](O039-outer-components-rigid-charges.md) 中导单连刚性 \(h_v\) 推到 \(G\) 的扭。两个约定均用从中性到目标的 Kottwitz 方向。若选相反的几何 Hecke 方向，所有 \(\lambda,h\) 一起取负。

**命题。** 有只依赖 \(\lambda_v\) 和当地框架的同构
\[
     \iota_{\lambda_v}:J_{b_{v,\lambda}}\simeq J_{z_{v,h}}
          \pmod{\operatorname{Int} J_{z_{v,h}}(F_v)}.               \tag{200}
\]
在满足 (199) 时，可同时来自一份全域基本扭 \(b\)、一份导单连全域刚性扭 \(z\) 和一份 \(F\)-同构 \(J_b\simeq J_z\)。更改 \(\lambda_v\) 保持 \(h_v\)，同构 (200) 按相应的中央基本修改搬运。全域不要求 \(\ker^1(F,G)\) 平凡。若不满足 (199) 只作当地比较，(200) 仍定义。

## 二　用中心环面作校正

记 \(\mathscr E=\mathrm{Kott}_F\times_F\mathrm{Kal}_F\)，地方同记 \(\mathscr E_v\)。只使用 [Dillery，《Moduli of G-bundles on rigid gerbes over affine curves》，定理 3.6 及命题 3.9](https://arxiv.org/pdf/2602.19382#page=19) 的**环面**情形。对任一环面 \(A\)，在一份足够大分裂域上，允许在 \(\dot v\) 上有分母，其它点系数整的 \(X_*(A)_{\mathbf Q}\) 值和零除子，给一份 \(B^e(F,A)=H^1(\mathscr E,A)\) 的类。若只在 \(\dot v\) 上有支撑，逐处的像正是该点的系数，模 \(I_{\Gamma_v}X_*(A)\)。这里 \(I_{\Gamma_v}\) 是增广理想。限制到刚性带读该系数模 \(X_*(A)\)，整系数除子则来自 \(B(F,A)\)。这些规则对环面映射函子。


由 [Kottwitz，命题 15.6 及式 (15.12)](https://arxiv.org/pdf/1401.5728#page=83) 的基本类参数化，取由
\[
              d=\sum_v\lambda_v[\dot v]\in L[V_{F^s}]_0
\]
给出的全域 \(b\)。同时以 \(L_\mathbf Q=(L_0)_\mathbf Q\)，将同一个除子作为 \(Z\) 的有理余标除子，取 \(c\in B^e(F,Z)\)。在 \(B^e(F,T)\) 内有
\[
                          b_T=c_T.                               \tag{201}
\]
确 \(\pi_1(G)\to X_*(T)\) 是同构，且 (201) 两端都由整系数 \(d\) 给出。注意 \(c\) 虽为中央，它在 \(\mathrm{Kal}\) 上一般非平凡。

取一份 \(b\otimes c^{-1}\) 的代表，固定其 \(T\)-商的整体平凡化，得到 \(G_{\rm der}\)-挠子。两带的作用在 \(G_{\rm der}\cap Z=C\)。其中 Kottwitz 带为原环面，任一到有限乘法型 \(C\) 的映射平凡，因对偶为挠群到无挠群的映射。故按挠子下降，此挠子来自 \(\mathrm{Kal}_F\) 上的 \(G_{\rm der}\)-挠子 \(z\)，带作用落在 \(C\)。经导群包含推回 \(G\) 后有一份 \(\mathscr E\) 上的同构
\[
                             b\simeq z\otimes c.                   \tag{202}
\]
中央张量并不改变自同构群。取 (202) 两端自同构群给所需 \(F\)-同构。


## 三　地方字、唯一性和提升的变动

在 \(v\) 处用 \(c_{v,\lambda}\in B^e(F_v,Z)\) 表示
\(\lambda_v\in (L_0)_\mathbf Q/I_{\Gamma_v}L_0\)。上节在地方的构造直接给一份 (202)，不必选择同伴处。其 \(z_v\) 在刚性带上的映射，经 \(C\hookrightarrow Z\) 后的余标是
\(-\lambda_v\bmod L_0\)。核对其在导群侧的字。取几何极大环面 \(T_G\supset Z\)，选 \(\tilde\lambda\in X_*(T_G)\) 提升 \(\lambda_v\)，唯一分解为
\[
 \tilde\lambda=\lambda^Z+\lambda^{\rm ss},\qquad
 \lambda^Z\in X_*(Z)_\mathbf Q,\qquad
 \lambda^{\rm ss}\in X_*(T_G\cap G_{\rm der})_\mathbf Q .
\]
前项正是 \(\lambda_v\) 在 \((L_0)_\mathbf Q\) 的读数。后项是伴随余标，模导单连余标为 \(h_v\)。两者在 \(X_*(T_G)_\mathbf Q/X_*(T_G)\) 内互为负数。这一计算正是有限带的两份嵌入 \(C\to Z\) 与 \(C\to T_G\cap G_{\rm der}\) 的相容，故按 [Dillery，地方刚性对偶第 7 节](https://arxiv.org/pdf/2008.04472#page=71) 所得 \(z_v\) 是 \(h_v\) 的导单连刚性扭。也可直接用带映射确定该类，因同一带的两个扭相差一份导单连内型的普通一次类，后者平凡。此处用的是 fppf 带映射，不取 \(C(\bar F_v)\)。


既然 \(c_{v,\lambda}\) 的类已指定，改选该类的代表之间任一同构对自同构群作用恒等。任意两份 (202) 的差属 \(J_{b_{v,\lambda}}(F_v)\)，其作用为有理内共轭。故 (200) 只依赖所给的局部数据。全域 (202) 的局部化正是这份比较。对于 \(\mu\in L_0\)，有
\[
       c_{v,\lambda+\mu}=c_{v,\lambda}\otimes b_{v,\mu}^{Z},\qquad
       b_{v,\lambda+\mu}=b_{v,\lambda}\otimes b_{v,\mu}^{Z},
\]
其中 \(b_{v,\mu}^{Z}\) 是原 Kottwitz 环面基本层。两式相消，给出相同的 \(z_v\) 和相同的 (200)。几何上这是 \(D/K\) 一维字的中央 Hecke，修改图为点，无根方向，未产生移位。因而同一 \(h_v\) 下所有基本升可以采用同一普通行和几何名字的比较。证毕。

**边界。** 若仅给出 \(b_v\in L_{\Gamma_v}\)，同一 \(b_v\) 可由两个不同 \(h_v\) 实现。此时不可省略 (200) 的标记。本命题先在有环面中心且导单连的比较群使用，包含 [S009](S009-torus-for-one-twist.md) 所构造的各群；其它群经后续中央映射处理。未使用 Dillery 关于重数公式的猜想。

