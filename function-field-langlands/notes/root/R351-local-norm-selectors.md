# R351　两个只用范数的地方选择

本篇与 R352–353 给 R235 §二、SG122 及 L206 §§二三 的另一条证明。它也解释 cc9b R3532 §三 的三个指定位置为什么可同时取。与 54db R5994 同样，取右正则作用。目标分为指定一个普通离散件和只指定参数两种。

令 \(G=G(k)\) 为非阿基米德局部函数域上连通约化群的有理点。\(A\) 为一个分裂中央子环面，允许为一。固定 \(A(k)\) 光滑幺正字 \(\chi\)。写 \(\mathcal H_\chi\) 为模 \(A(k)\) 紧支、沿 \(A(k)\) 按 \(\chi^{-1}\) 变换的光滑 Hecke 代数。\(R_\chi\) 在满足 \(f(ag)=\chi(a)f(g)\) 的 \(L^2(A(k)\backslash G,\chi)\) 上右卷积，使用商测度，范数均指算子范数。

## 一、固定中心下的范数

若 \(\pi\) 为实际不可约温表示，\(\pi|_{A(k)}=\chi\)，则
\[
                     \|\pi(h)\|\le\|R_\chi(h)\|,
                  \qquad h\in\mathcal H_\chi.                    \tag{351.1}
\]
无中心版本是温性给出的正则弱包含。也可用 [Waldspurger VII.2.5、VIII.1.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FF540ECB59B31AFC0A7874C87F54EE0A/S1474748003000082a.pdf/la-formule-de-plancherel-pour-les-groupes-p-adiques-d-apres-harish-chandra.pdf#page=86) 的 Plancherel 分解。完整幺正归诱族在固定层连续，正则参数稠密且测度满支撑，故在奇异幺正点的子商上也成立。

取紧支原像 \(h_0\)，按 \(\int_{A(k)}h_0(ag)\chi(a)\,da\) 得 \(h\)。可在有限个小片选取，因为 \(A\) 分裂且 \(G\to G/A\) 局部有连续截面。沿 \(A(k)\) 作普通 Fourier 分解，\(R(h_0)\) 的各纤维记为 \(R_\eta(h_0)\)。其范数在 \(\eta=\chi\) 连续。确在 \(\chi\) 的邻域，\(\eta\chi^{-1}\) 未歧，可连续延拓为趋于幺的 \(G\) 上幺正未歧字 \(\lambda_\eta\)。有理特征到分裂中央子环面的限制格满有理秩，故在单位附近对次数取对数解一次线性方程即可。乘 \(\lambda_\eta\) 识别两 Hilbert 空间，算子之差的范数至多
\(\|(\lambda_\eta-1)h_0\|_{L^1(G)}\)。

取 \(A(k)\) 上紧支概率加权测度 \(\mu_n\)，其 Fourier 值在 \(\chi\) 为一，在任一邻域外一致趋零，且绝对值不超过一。可在中央整点上以 \(\chi^{-1}\) 乘 Haar 概率，再在自由次数格的大盒上以同一字的逆乘均匀概率。对 \(\mu_n*h_0\) 用无中心不等式。左端恒为所求，右端等于纤维算子范数乘 Fourier 值绝对值的本性上确界。由刚才的连续性及 \(\|h_0\|_1\) 上界，得到 (351.1)。这补足从整群到一个预定中央字的取纤维问题。

## 二、选择 Bernstein 支撑的邻域

给实际温件 \(\pi_0\)，令 \(V\) 为其超尖支撑在 Bernstein 簇的复拓扑中的任意开邻域。对任意 \(\varepsilon>0\)，有 \(h\in\mathcal H_\chi\) 使
\[
 \|R_\chi(h)\|\ge1,\qquad
 \|\pi(h)\|\le1,\qquad
 \|\pi(h)\|<\varepsilon\quad(\operatorname{sc}(\pi)\notin V) .           \tag{351.2}
\]
后两式对**所有**具有该中央字的幺正不可约成立。

取小紧开 \(U\) 使 \(\pi_0^U\ne0\)，记 \(e\) 为其概率单位的中央周期化。\(U\) 只见有限个惰性块。在这些块的有限并上取有限个正则坐标 \(z_i\) 给闭嵌入复仿射空间，差项
\[
                P_i=(z_i-z_i(\operatorname{sc}\pi_0))e
\]
先在整群对概率单位作 Bernstein 中心卷积，再周期化。各 \(P_i\) 为紧支模中心测试。取 \(C>1+\sum_i\|P_i\|_1^2\)，并令
\[
                   h=\left(e-C^{-1}\sum_i P_i^*\star P_i\right)^{*n}.
\]
在任一幺正表示的 \(U\) 不变量上，括号内作用为 \([0,1]\) 中实数，正交补上为零。目标处该数为一。在邻域外坐标平方距离有正下界，故 \(n\) 充分大时得到后两式，首式由 (351.1)。这里对实际被选到的普通件没有预设温性。若只想逼近超尖支撑，这一步足够。

## 三、在已知温的实际谱中精确选择一个离散件

若 \(A\) 是极大分裂中央环面，\(\pi_0\) 模中心平方可积，给 \(\varepsilon>0\)，有 \(h\in\mathcal H_\chi\) 满足
\[
 \|R_\chi(h)\|>1-\varepsilon,\quad
 \|\pi(h)\|\le1+\varepsilon,\quad
 \|\pi(h)\|<\varepsilon\quad(\pi\not\simeq\pi_0) .                 \tag{351.3}
\]
后两式只用于该中央字的温表示。

取 \(\pi_0\) 的光滑单位向量 \(v\)，以形式度乘 \(g\mapsto\overline{\langle\pi_0(g)v,v\rangle}\) 得 \(b\)，线性变量在前，按 \(G/A(k)\) 的量归一。\(b\) 在 \(R_\chi\) 范数下可由紧支模中心的截断逼近。确由 [Waldspurger II.1、III.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FF540ECB59B31AFC0A7874C87F54EE0A/S1474748003000082a.pdf/la-formule-de-plancherel-pour-les-groupes-p-adiques-d-apres-harish-chandra.pdf#page=30) 的 Cartan 估计，在模中心双陪集 \(KaK\) 上
\[
  |b|\le C_j\Xi(a)(1+\sigma(a))^{-j}\quad(\forall j),
  \qquad\operatorname{vol}(\overline{KaK})\Xi(a)^2
                         \le C(1+\sigma(a))^c .
\]
\(\sigma\) 用模分裂中心的长度。以 \(\Xi\) 为正权作 Schur 估计，双陪集示性卷积范数至多 \(\operatorname{vol}(\overline{KaK})\Xi(a)\)，因对特殊极大紧群的平均有 \(\int_K\Xi(xka)\,dk=\Xi(x)\Xi(a)\)，逆陪集同理。任意中央相位可逐点取绝对值后用相同上界。每层陪集数至多多项式，故求和尾部趋零。

平方可积正交关系给 \(b^*=b,\ b*b=b\)，并对每个 \(f\in\mathcal H_\chi\) 给
\(b*f*b=\langle\pi_0(f)v,v\rangle b\)。该计算在完备化仍成立，因截断也在 \(L^2\) 收敛，两侧系数的卷积逐点由 Cauchy–Schwarz 控制，先对紧支 \(f\) 作中间积分，再与紧支向量配对。且 \(\pi_0(b)v=v\)。若另一不可约温件 \(\pi\) 上 \(\pi(b)\ne0\)，在其像中取单位向量，给 \(\mathcal H_\chi\) 的向量状态恰为上式状态。不可约性使两向量都循环，按内积延拓给 \(\pi\simeq\pi_0\)。故其它温件上为零。取截断在约化范数距 \(b\) 小于 \(\varepsilon\)，用 (351.1) 得 (351.3)。

用第三节时必须有独立的温性输入。第二节不需这一点，可先只把全域标记的局部化认出来。两节都不要求能把一个非温普通件从其标准模中用正函数单独投射出来。
