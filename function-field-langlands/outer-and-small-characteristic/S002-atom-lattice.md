# S002　有限矩与有理周期积分的原子引理

本条给一个与群和特征无关的证明。用途是读出剩余离散谱的球值整性，避免提前假设存在 Arthur 轴。关键是让所有分母的阶数在一个方向上同时不增加，再用 Noether 性。

## 一　陈述

令 \(T\) 为复代数环面，\(W\) 有限，以群自同构作用。记 \(X=T/W,\ p:T\to X,\ R=\mathbf C[X]\)。取一组有限代数生成元 \(h_1,\ldots,h_n\) 嵌入 \(X\hookrightarrow\mathbf C^n\)。设 \(\mu\) 是支撑在 \(X\cap\mathbf R^n\) 某紧集上的有限复测度，对所有 \(f\in R\) 有
\[
       \int_X f\,d\mu=
       \sum_{j=1}^b\int_{C_j} f(p\rho_j(z))\,
                   \frac{a_j(z)}{d_j(z)}\,d^\times z .
       \tag{4}
\]
这里 \(Z_j\) 为复代数环面，\(C_j\) 是其最大紧环面的某个平移，\(d^\times z\) 是对数体积形式，\(\rho_j:Z_j\to T\) 是核有限的环面同态再平移，\(a_j,d_j\in\mathbf C[Z_j]\)。假定 \(d_j\) 不在 \(C_j\) 上取零，且其不可约因子均给余维一子环面的平移。允许 \(Z_j\) 维数为零。

记 \(\mathscr D_j\) 为 \(d_j\) 的不可约零除子之集。把 \(\rho_j(Z_j)\) 和所有 \(\rho_j(E)\)（\(E\in\mathscr D_j\)）及其 \(W\) 平移汇成有限表 \(\mathscr F\)。表中每项都是闭的子环面平移。把切空间用群平移识别为 \(\mathfrak t\)。

**定理 2。** 若 \(\mu\{p(t)\}\ne0\)，则
\[
     \mathfrak t^{W_t}\cap
       \bigcap_{\substack{D\in\mathscr F\\ t\in D}}\operatorname{Lie}(t^{-1}D)=0 .
       \tag{5}
\]
特别地，取任一可除子群 \(B\subset\mathbf C^\times\)，且包含全部单位根。若每个 \(\rho_j(1)\) 的所有字符值属于 \(B\)，且各分母为常数、单项式和 \(z^m-c\)（\(c\in B\)）的乘积，则每个原子的一切提升都满足 \(t^\lambda\in B\)，\(\lambda\in X^*(T)\)。

## 二　证明

设有非零切向 \(v\) 属于 (5) 左边。记 \(D_v\) 是环面上的相应不变导子。取 Laurent 多项式 \(g\) 在 \(t\) 值一，在 \(Wt-\{t\}\) 及表中所有不含 \(t\) 的项上为零。存在性由这些闭集的有限并与该点不交。令
\[
                    D=\frac1{|W_t|}\sum_{w\in W} w_*(gD_v).
\]
则 \(D\) 为 \(W\)-等变正则向量场，处处沿每个表项相切，且 \(D(t)=v\)。它诱导 \(R\) 的导子 \(\partial\)，在 \(p(t)\) 不为零。确取 \(\lambda\) 与 \(v\) 配对非零，将 \(g^2(\lambda-\lambda(t))\) 作同样的 \(W\) 平均。在 \(t\) 处沿 \(v\) 求导，非稳定子的项因二重零消失，稳定子的项相同非零。这里 \(\lambda\) 视作 \(T\) 上的正则函数。

将 \(D|_{\rho_j(Z_j)}\) 沿有限 étale 映射 \(\rho_j\) 抬成正则向量场 \(D_j\)。它与每个 \(E\in\mathscr D_j\) 相切，因为 \(\rho_j\) 在切空间上是到像的同构。故 \(D_j(d_j)/d_j\) 正则，连同任意分母重数都成立。

对线性泛函定义 \((\partial^*L)(f)=L(\partial f)\)。取 (4) 各积分允许分子任意变动所得的子空间 \(\mathcal L\subset R^\vee\)。这是有限生成的 \(R\)-模。事实上每个 \(p\rho_j\) 有限，故 \(\mathbf C[Z_j]\) 对 \(R\) 有限，而积分映射是 \(R\)-线性的。并且
\[
                  \partial^*\mathcal L\subseteq\mathcal L .
\]
确在第 \(j\) 项，沿 \(D_j\) 分部积分把分子 \(a\) 换为
\[
       -D_j(a)-a\,\operatorname{div}(D_j)+a\,D_j(d_j)/d_j .
\]
这是 Laurent 多项式。分部积分只须对标准对数偏导使用闭圈上的全微分积分为零，故 \(D_j\) 无须切于实积分环面。没有移动积分轮廓。

由 \(R\) Noether，有整数 \(N\ge1,\ f_i\in R\) 使得在多项式测试上
\[
                 (\partial^*)^N\mu=\sum_{i<N} f_i(\partial^*)^i\mu .
                 \tag{6}
\]
注意 \(\mathcal L\) 中的其他元素不必是测度。式 (6) 的两端只涉及原来有限测度 \(\mu\) 和它的有限次导数。

选取多项式 \(b_i\in\mathbf C[u_1,\dots,u_n]\) 代表 \(\partial h_i\)。在 \(\mathbf R^n\) 上用复系数向量场 \(B_0=\sum b_i\partial_{u_i}\)。对任意多项式 \(P\)，\((B_0 P)|_X=\partial(P|_X)\) 用相同多项式解释。于是 (6) 给支撑紧的分布恒等式
\[
       \int B_0^N P\,d\mu=\sum_{i<N}\int B_0^i(f_iP)\,d\mu
       \tag{7}
\]
对所有 \(P\in C_c^\infty(\mathbf R^n)\) 成立。确两边之差为紧支撑分布，已消去所有多项式；将指数函数在支撑的邻域内逐项展开到任意有限导数，得 Fourier 变换恒零。这里 \(f_i\) 也任选多项式提升。

记 \(u_0=p(t)\)。因 \(\partial\) 在 \(u_0\) 非零，\(B_0(u_0)\ne0\)。选紧支光滑函数 \(P\) 使 \((B_0(u_0)\cdot\nabla)^NP(0)\ne0\)，例如在零附近取一个相应坐标的 \(N\) 次幂。在 (7) 代入 \(P((u-u_0)/\varepsilon)\)，乘以 \(\varepsilon^N\) 并令 \(\varepsilon\downarrow0\)。右边和左边低阶项都趋零。左边最高项由支撑收缩与有界收敛趋于
\[
         \mu\{u_0\}\,(B_0(u_0)\cdot\nabla)^NP(0),
\]
矛盾。故 (5) 成立。

若 \(t^\lambda\notin B\)，\(\mathbf C^\times/B\) 为无挠可除群，即 \(\mathbf Q\)-向量空间，存在同态 \(\alpha:\mathbf C^\times\to(\mathbf C,+)\) 消去 \(B\) 而在此值非零。令 \(v\in\mathfrak t\) 由
\(\langle\lambda,v\rangle=\alpha(t^\lambda)\)
定义。它被 \(W_t\) 固定。每个含 \(t\) 的表项可由若干方程 \(\chi(x)=c,\ c\in B\) 定义，因单项式方程可作 Smith 分解并在 \(B\) 中开根。故 \(v\) 沿所有这些项相切，违反 (5)。证毕。

## 三　形式的使用范围

1. 取 \(B\) 为固定 \(\ell\) 进赋值的单位群，可直接取 \(\alpha=v_\ell\)。不要求解析延拓 \(\iota\) 随变量连续。在 (4) 的积分中已固定复系数，赋值只作用于有限表的常数和给定点的坐标。
2. 取 \(B\) 为某一数域中有限个非零数生成群在 \(\mathbf C^\times\) 中的可除闭包，得更强的代数限制。若只知所有常数是代数数，可取 \(B=\overline{\mathbf Q}^{\times}\)。
3. 不能把 (5) 换成“每个原子必为某一单个分式的满秩极点”。上述向量场同时保持有限表各项，不排除不同项相交产生的候选点。也未对原子权重作出断言。
4. \(X\cap\mathbf R^n\) 的实支撑条件是实质性的。例如在单位圆上仅知道全纯多项式的矩，未必能作 (7) 的分布推理。在球代数应用中选择对合自伴生成元，故使用的是充分的实多项式矩。
