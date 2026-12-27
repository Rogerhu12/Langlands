# T317　把不同系数的局部几何 Hecke 放到一个共同的迹计算里

本条至 T319 用在 L390 的**基本层**一侧。允许非零 Deligne 算子。只比较 Euler 迹，不要求上同调的每个次数独立于 \(\ell\)。所用局部范畴必须是 [Li-Huerta，HP §5.1、B.4](https://math.mit.edu/~sdlh/papers/hp.pdf) 定义的未完备换底范畴。主要输入是 [Scholze，MG，Theorems 3.1、4.2、5.7、6.1–2](https://arxiv.org/pdf/2501.07944) 和 [同作者，Berkovich Motives，Theorem 11.1](https://arxiv.org/pdf/2412.03382#page=57)。所需强度超出单独的 MG Corollary 6.3 所谈的半单参数。共同基及相关引用的复核见 T329。

## 一　基点与 Tate 平凡化

设 \(k=\overline{\mathbf F}_p\)，\(E\) 为剩余域 \(\mathbf F_Q\) 的等特征局部域。固定 \(k^\times\simeq\mathbf Q/\mathbf Z[1/p]\)、一致化元和所有素于 \(p\) 的相容根，取保持所选根的 Frobenius 升。固定共用的复数域 \(L\)，每次实现取同构 \(\iota_\ell:\overline{\mathbf Q}_\ell\to L\)，\(Q^{1/2}\) 在 \(L\) 中统一取正。换底均按保持余极限的一类张量积。写
\[
 \mathcal M=D_{\rm mot}(k),\qquad
 \mathcal B=\mathcal M\otimes_{D_{\rm qc}({\rm MG}_k)}D(L),
 \qquad
 \mathcal B(X)=D_{\rm mot}(X)\otimes_{\mathcal M}\mathcal B .
 \tag{317.1}
\]
从 \(D_{\rm qc}({\rm MG}_k)\) 至 \(D(L)\) 用 MG §4.1 的平凡化及标量扩张。

\(\mathcal B\) 紧生成，紧对象刚，且
\[
                    {\rm RHom}_{\mathcal B}(\mathbf1,\mathbf1)=L[0].
 \tag{317.2}
\]
详证如下。可先将 \(\mathcal M\) 有理化，再扩标为 \(L\)，记结果 \(\mathcal M_L\)。起始 \(\mathcal M\) 由 Berkovich Motives Theorem 11.1 紧生成，紧对象可对偶，单位紧。扩标为 \(L\) 时取标量模，其自由函子保紧，遗忘保守且保余极限，故这些结论保持。按 MG §4 的
\(D_{\rm qc}({\rm MG}_k)\simeq D_{\rm MT}(k)\subset\mathcal M\)，有理化后左端是 \({\rm QCoh}(B\mathbf G_m)_{\mathbb Q}\)，Tate 幂对应纯权线。于是
\[
 {\rm RHom}_{\mathcal M_L}(\mathbf1,\mathbf1(n))=
 \begin{cases}L[0],&n=0,\\0,&n\ne 0.\end{cases}
\]
这里对映射复形扩标可用首变量紧及 \(L\) 是有理向量空间。最后一步 Tate 平凡化等于在 \(\mathcal M_L\) 内取交换代数
\(B=\bigoplus_{n\in\mathbf Z}\mathbf1(n)\)
的模，即沿 \({\rm Spec}\,L\to B\mathbf G_{m,L}\) 作换底。确该箭头仿射，推前结构层是各整权一次的正则代数，乘法是权相加；模块描述也可由自由及遗忘伴随得出。遗忘仍保余极限且保守，故紧对象由自由模的紧生成元取厚闭包，均可对偶。在单位处用自由伴随并将上述各权的复形直和即得 (317.2)。这一计算不能用换底前只有 \({\rm End}(\mathbf1)=\mathbf Q\) 一事实代替。

HP B.10 证明中的交换方块说明每个 \(\ell\ne p\) 的 \(r_{\ell,*}\) 延至 \(\overline{\mathbf Q}_\ell\) 后再沿 \(\iota_\ell\) 认到 \(L\)，均给 \(L\)-线性对称幺半实现
\[
 r_\ell:\mathcal B\longrightarrow D(L),\qquad
 \mathcal B(X)\otimes_{\mathcal B,r_\ell}D(L)
       \simeq D_{\rm HP,\ell}(X,L).
 \tag{317.3}
\]
用无限系数时右项按 HP B.4 的 \(\mathbf Z_\ell\)-代数版本，或从有限扩张的版本再扩标。此处没有以普通概形的混合 Tate 生成所有动机为假设。

## 二　各腿同时保留

对分裂 \(G/E\) 及 \(\widehat G=D\)，以 \(\mathcal B({\rm Bun}_G)\) 为几何范畴。由 MG Theorems 3.1、6.1–2，在 (317.1) 上已有几何腿的 Hecke 算子 \(T_W\)，支持有限张量与并腿，对任意 \(D\)-同态自然。对分开的腿，还可在它们上面分别插入
\[
                         \gamma_i\in {\rm WD}^{\rm disc}_E.
\]
确 MG Theorem 4.2 给 \({\rm Div}^1\) 上的范畴，沿同一平凡化后，系数于 \(\mathcal B\) 的因子是 \(B{\rm WD}_E\) 的表示范畴。多腿用 MG Theorem 6.2 前的单腿外张量像。拉回单位点时，每个 \({\rm WD}_E(L)\) 元给纤维函子的自同构，特别可用上述离散子群。

按 MG §4.1、Proposition 4.4 和 HP §§5.9–10、B.10，这些算子经 (317.3) 后正是各自的普通几何腿和独立 Weil 插入。未扭钉扎时的归一在各个实现均用同一个 \(Q^{1/2}\)。具体也可将每个最高权模按根的高度作 Tate 分次，保留每个最高权所需的半整数公共平移为所选未歧标量扭，再按 L300 §4 把各腿对角交织写成分次交织和常数矩阵。有限惯性像及给定有限组扭字的生成元可都选自离散惯性，因为该子群含全野惯性，在驯商中稠密。对真正的几何对象插入的是完整离散 Weil 元，未令单值算子为零。只在确定矩阵应在哪个闭轨取何值时才用有限惯性半单项。

因此，若 \(f:D^I\to{\rm End}(W)\) 是 \(D\) 对角等变正则函数，选 L301 §2 的一次有限表达，创生、分腿插入 \((\gamma_i)\)、收缩均已在共同基定义，给出
\[
                \mathcal F_{W,f,\gamma}\in{\rm End}(T_W).
 \tag{317.4}
\]
本条只要求不同实现用同一个表达，不从标量中心比较推断 (317.4) 一致。由 MG Theorem 3.1、Theorem 6.2 前的伴随论证，基本开层 \(i_{1,!}\)、几何腿 \(T_W\)、任一层 \(i_b^*\) 都将紧对象送至紧对象。经 (317.1) 换底仍如此，可在标量扩张的紧生成元上检验。

## 三　中心、扭字和实层

在 \(Z(G)(E)\) 取自由满次数格 \(\Xi\)，可为平凡。基本层的群记 \(J_b=J_b(E)\)。按 L316 §1 的群作用取中心格商，则有相容的
\[
    \mathcal B({\rm Bun}_G)_\Xi
       \xrightarrow{\ i_b^*\ }
                    \mathcal B\otimes_{D(L)}D_{\rm sm}(J_b/\Xi,L).
 \tag{317.5}
\]
事实上 Hecke 对应两端同时作中央变换不会改变 Satake 核，故是群代数 \(L[\Xi]\) 线性的。层范畴换底直接用 MG Theorem 3.1(ii) 和 L316 §2 的自由生成元计算，再张 \(\mathcal B\)。自由增广 \(q_\Xi\) 保紧，且 \(q_\Xi\) 作用紧生成元所得仍生成，所以以上保紧性对格商仍成立。一个原本在商群上的表示须直接在 (317.5) 取常系数对象，不对它的膨胀再作一次 \(q_\Xi\)。

设 \(y\) 是给定有限阶自扭，沿交换商的实际字 \(\chi_y\) 在 \(\Xi\) 上平凡。在 \({\rm Bun}_{G^{\rm ab}}\) 每个基本分支放常系数组成的光滑线 \(\chi_y\)，按 L368 §2 选相乘的代表和单位刚化。该构造用 MG Theorem 3.1(ii) 的环面情形，已经在 \(\mathcal B\) 上。扭字与 \(T_W\) 的几何腿交换同构也在 \(\mathcal B\) 上：在修改对应上应用交换商，输入和输出相差由腿及 \(W\) 的中心权决定的除子线丛，沿乘法线分解并用投影公式。
在 \({\rm Spa}\,\widehat{\overline E}\) 上先选取 \(\mathcal O(-x)\) 与一致化元代表间的同构，再对各余标乘用同一刚化。有限字可先对其有限值挠子作此操作，所得腿线拉到这点是带指定框的常数线。HP B.11 的动机函子 \(\Psi\) 是沿增广扩标，对从基点拉回的线及其标量取原线及原标量，故在共同基上也有此刚化，(317.3) 后正为 L368、T315 的局部同构。这里没有由各个实现后皆为一维推断动机可平凡化。对分开的腿按 (317.4) 作用时，多出的字值是 \(\omega_i(y(\gamma_i))\)，同 L368 (741)。

综上 (317.5) 左端的 Hecke、矩阵、扭字及其合成皆来自一份共同构造。下条只在其**右端**对紧源及可容的普通表示取富化 Hom。
