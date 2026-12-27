# L267　中心为正维时用 HJ 的精确纤维，避免 \(i_\varphi\) 的自交

本条起系数 \(L=\overline{\mathbf Q}_\ell\)。\(G\) 分裂，\(D=\widehat G\)，\(K=D_{\rm der}\)，\(Z=Z(D)\)，\(Y=Z^\circ\)，\(B=D/K\)。\(\varphi\) 椭圆半单，\(S_\varphi=C_D(\varphi)\)，\(A=S_\varphi/Z\)。引用 [Hansen–Johansson, arXiv:2404.04083v2](https://arxiv.org/abs/2404.04083v2)，下称 HJ。引言以 \(\mathbf Q_p\) 为例，**§2 第一段起明取任意剩余特征为 \(p\) 的局部域 \(E\)**。本条只用 §§2–3，特别 Proposition 2.8、Corollary 2.9、(3)、(4) 和 Lemma 3.10。没有使用其 §4 的条件性 Langlands 输入。

## 1　中心开闭性的补证

用粗的模参数空间 \(X\) 和细的模参数叠 \(\mathcal X\)，取包含本点的有限野层。对连通中心的未歧扭映射
\[
          Y\longrightarrow X,\qquad y\longmapsto[\varphi y],
\]
其后复合 Frobenius 在 \(B\) 中取值 \(X\to B\)，得到平移后的等源。因此原映射有限。确在仿射块上 \(\mathcal O(Y)\) 的有限个 \(\mathcal O(B)\)-生成元也是 \(\mathcal O(X)\)-生成元；或用 \(X/B\) 分离和图闭。于是像闭。这一小步补 HJ Lemma 3.10 脚注 6 的疑问，特别不能单由切空间声称闭。

开性及几何纤维亦可直接核实。先除中央未歧扭，\({\rm Ad}\,\varphi\) 有限像，因惯性像有限，足大 Frobenius 幂中央化惯性及 Frobenius 自身，遂模中心有限阶。对 \(M=\operatorname{Lie}D\) 的此作用，按惯性和 Frobenius 的上同调，
\[
              H^2(W_k,M)=0,\qquad H^1(W_k,M)=\operatorname{Lie}Y .
\]
确惯性 \(H^1\) 只来自驯 \(\mathbf Z_\ell(1)\)，Frobenius 特征值为根单位乘 \(q^{\pm1}\)，无不变量和余不变量。余下项是 \(M^I\) 的 Frobenius 余不变，即 \(M^{W_k}\)。这就是 FS X.2.1 后的脚注 3 的变形计算。因 \(S_\varphi^\circ=Y\)，从 \(D/S_\varphi\times Y\) 到带框参数的共轭扭映射在该族上切映射同构且靶光滑，所以像开，取商仍开。每个粗点只有这一份几何轨，因闭轨维度已是 \(\dim D-\dim Y\) 的最大值，不能再是另一轨的真退化。又 \(Y\) 中自扭群有限，平移作用自由，由上述光滑图可读出该粗分量为 \(Y\) 模有限平移，带框空间至粗分量光滑，几何纤维 \(D/S_\varphi\)。故到 \([\varphi]\) 取**导出**纤维恰是 \(BS_\varphi\)。

## 2　精确纤维上的作用

HJ Definition 2.3 取
\[
  \mathcal D^\varphi=\operatorname{Mod}_{k(\varphi)}
              \bigl(D_{\rm lis}(\operatorname{Bun}_G,L)\bigr)
\]
作为 **粗空间点的模对象范畴**，\(k(\varphi)\) 在 \(\operatorname{QCoh}(X)\) 中。按 HJ Corollary 2.6，它是 \(\operatorname{QCoh}(BS_\varphi)\) 的模，单位对象作用恒等。这是精确纤维，不是先把 \(W\in\operatorname{Rep}(S_\varphi)\) 沿细叠点 \(i_\varphi\) 推前再对原对象作用。后一运算即使只在环面上也会出现 \(k(\varphi)\otimes^L_{\mathcal O(X)}k(\varphi)\) 的高次 Tor；前者没有这种额外自交。

按 HJ (4)，只有基本层保留。确非基本层所见参数须经真 Levi，和本分量不相容。这也可直接用分量的开闭幂等元及 FS IX.7.2 在各层检查。基本层开，按同一幂等元两延拓 \(i_!\pi,i_*\pi\) 在其余层均零。开层上相同，故
\[
                              i_!\pi\simeq i_*\pi.                     \tag{527}
\]
这里可先对 \(i_*\pi\) 用 HJ Corollary 2.9 及 (4) 得支撑，再由开延拓的自然箭头和逐层保守性得 (527)，无需另证一般 \(i_!\) 的精确纤维相容。

在平凡层，每个超尖 Bernstein 块的中心也是 \(Y\) 模有限平移，到上述粗分量的态射由扭相容给出，故有限 étale。按 HJ Proposition 2.8 与 Lemma 3.10，该块由中心上的 Azumaya 代数描述，精确纤维代数即有限个矩阵代数之积，无高次 Tor。于是本层紧对象范畴为
\[
                 \bigoplus_{\pi\in\Pi_\varphi}
                           \operatorname{Perf}(L)\otimes \pi .          \tag{528}
\]
\(\Pi_\varphi\) 是全部实际 FS 半单反像，按 R199 有限，按 Li-Huerta 即 GLa 反像。这一步没有先假设任何增强。

\(V=\operatorname{Lie}K\) 过 \(D_{\rm ad}\)，故在 \(A\) 上忠实。因而 \(\operatorname{Rep}(A)\) 中每个不可约都是某个 \(V^{\otimes n}\) 的直和项。确其矩阵系数分离 \(A\) 的点，乘积代数张满全部函数，又 \(V\) 自对偶。HJ (3) 忘掉 Weil 后识别 \({\rm Act}_{V|S_\varphi}\) 与几何 \(T_V\)，所有上述张幂保平凡基本层，因 Kottwitz 位移为零且只余基本层。保紧性由刚性给出，故任一 \(W\in\operatorname{Rep}(A)\) 的作用也保 (528)。这给真正的张量行动及自然结合约束，正是抽取 Clifford 乘子时所需的结构。

于是用 L266 得分次重数的交错矩阵
\[
  N_V(-1)_{ji}=\sum_m (-1)^m
          [\,{\rm Act}_{V}(\pi_i):\pi_j[m]\,],\qquad
  \sum_j N_V(-1)_{ji}\Theta_{\pi_j}(x_d)
        =\sum_\lambda\dim V[\lambda]\Theta_{\pi_i}(x_{d+[\lambda]}).
                                                                        \tag{529}
\]
伴随情形的两组权对称，故 (529) 不依赖将哪一脚视为源。特别 \(N_V(-1)\) 的特征值 \(\dim V\) 的特征行向量空间，按超尖椭圆独立性和 L265 的连通图上的最大值原理，正是椭圆稳定的行空间。由 R212 其维数一。若采用列向量约定，则因 \(V\) 自对偶，两者等价。
