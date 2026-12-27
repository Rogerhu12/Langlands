# 从 Arthur 过滤到真正的离散谱

## 一个解析比较定理及其在函数域重数问题中的应用

**研究稿，待独立核查。** 本文将一个分析论证与几何输入分开。分析论证适用于任意有限层。它以一个非分歧处的 Hilbert 谱落在局部 Arthur 集为假设。处处超特殊情形的应用依赖 [OpenAI 关于典范过滤有理性的预印本](https://github.com/openai/math/blob/main/preprints/Rationality-of-the-Canonical-Unramified-Arthur-Filtration-September-24-2026/paper.pdf) 定理 6.1（下称 RAT）以及 [Gaitsgory–V. Lafforgue–Raskin 2026 年 12 月 17 日的预印本](https://arxiv.org/pdf/2612.29494)（下称 GLR）。应用包括剩余谱。分歧情形的局部包和全局乘积公式须另外计算。

### 1　问题与结论

设 \(G\) 为有限域上的分裂连通半单群，\(F\) 为光滑射影几何连通曲线的函数域，固定 \(K=\prod K_v\) 及 \(K_x=G(\mathcal O_x)\) 的一处 \(x\)。记
\[
 C=C_c(G(F)\backslash G(\mathbb A)/K,\mathbb C)
 \subset \mathscr H=L^2(G(F)\backslash G(\mathbb A))^K,\qquad
 R=\mathcal H(G(F_x),K_x).
\]
记 \(Q=q_x\)，\(L=\widehat G(\mathbb C)\)，取正平方根的 Satake 同构 \(R=\mathbb C[\widehat T]^W\)。对 \(L\) 的幂零轨道 \(\mathcal O\)，固定 \(\phi:\mathrm{SL}_2\to L\) 及其对角余权 \(h\)，使标准升算子的像属于 \(\mathcal O\)。令
\[
 B_{\mathcal O}=
 \{[h(\sqrt Q)c]\mid c\in Z_L(\phi)_{\rm cpt}\}
 \subset\widehat T/W,\qquad B=\bigcup_{\mathcal O}B_{\mathcal O}.
\]
紧形包括各个连通分支。取对数绝对值并移到优势室，得到 \(h/2\) 的优势代表。幂零轨道由加权 Dynkin 图分类，故这些紧集两两不交。写 \(\mathcal O'\le\mathcal O\) 表示轨道闭包序。

先只假设 \(R\) 在 \(\mathscr H\) 上的联合谱落在 \(B\)。令 \(E_{\mathcal O}\) 是相应的正交谱投影，\(E_Y=\sum_{\mathcal O\subset Y} E_{\mathcal O}\)。取
\[
 C_Y=C\cap E_Y\mathscr H,\qquad
 A_{\mathcal O}=C_{\le\mathcal O}/C_{<\mathcal O}.
\]
这里下标 \(<\mathcal O\) 表示整个真边界。对于一个 \(R\)-模 \(A\)，\(A_{\mathrm{lf}}\) 表示 \(R\) 作用局部有限的部分。

**定理 A（解析比较）。** 有自然稠密嵌入 \(A_{\mathcal O}\hookrightarrow E_{\mathcal O}\mathscr H\)，它由 \(E_{\mathcal O}\) 给出。并且
\[
             (A_{\mathcal O})_{\mathrm{lf}}
       \ \xrightarrow{\;\sim\;}\
          E_{\mathcal O} L^2_{\mathrm{disc}}(G(F)\backslash G(\mathbb A))^K .       \tag{1}
\]
这个同构保留所有其他地方固定层 Hecke 作用。

在处处超特殊层，若采用 RAT 定理 6.1 和 GLR 的输入，则 (1) 实现[原 GLR 论文](https://arxiv.org/pdf/2603.26925) 猜想 3.3.3 和 3.3.9 所需的比较。特别地，每个处处球不可约表示 \(\pi\) 满足
\[
 m_{\rm disc}(\pi)
   =\#\big\{[\psi]\ \big|\ 
       \psi\text{ 处处非分歧且椭圆，}
       \ [\sigma_\psi(\mathrm{Fr}_v)]=s(\pi_v)\ \forall v
       \big\}.                                                                \tag{2}
\]
计数按整体对偶群共轭进行。不同的严格参数可能给相同的逐处球值。式 (2) 以所有连通分量的几何 Langlands 等价为输入。若只用约化到部分连通分量的版本，右侧也限在保留的连通分量。公式的参数、平方根与迹的归一化同 GLR，详见第 7 节。

### 2　轨道之间的代数分离

记 \(T=\widehat T\)，\(p:T\to T/W\)。固定 \(t\in B_{\mathcal O}\)，以下 \(t\) 表示无序点，其有序提升记为 \(a\)。

**引理 1。** 若 \(t\in\overline{B_{\mathcal O'}}^{\,\mathrm{Zar}}\)，则 \(\mathcal O'\le\mathcal O\)。因此存在 \(P_0\in R\)，满足 \(P_0(t)\ne0\)，且在所有 \(\mathcal O'\not\le\mathcal O\) 的 \(B_{\mathcal O'}\) 上为零。

**证明。** 对每个轨道定义
\[
 \mathcal D_{\mathcal O'}=\{a\in T:
   \mathfrak n_{\widehat B}\cap\mathfrak l(\operatorname{Ad}(a)=Q)\cap\mathcal O'
                         \ne\varnothing\}.
\]
这是 Zariski 闭集。按一个向量的非零正根坐标集合 \(J\) 分类，若这个支撑能在 \(\mathcal O'\) 中实现，则相应条件正是所有 \(\alpha(a)=Q\ (\alpha\in J)\)。这样的 \(J\) 只有有限个，且 \(p\) 有限，所以 \(p(\mathcal D_{\mathcal O'})\) 也闭。它包含 \(B_{\mathcal O'}\)，因为可以选择使三元组的对角优势的正室，此时升算子属于正幺根李代数。故 \(t\) 的一个提升使 \(E_a=\mathfrak l(\operatorname{Ad}(a)=Q)\) 含有 \(\mathcal O'\) 中的元素。

另一方面 \(a=h(\sqrt Q)c\) 的紧因子给出 \(E_a=\mathfrak l(2,h)^{c}\)，\(\mathfrak z_{\mathfrak l}(a)=\mathfrak l(0,h)^c\)。升算子 \(e\in\mathcal O\) 的括号从后者满射到前者，由每个 \(\mathfrak{sl}_2\) 串上权零到权二的满射及 \(c\) 半单得出。因此 \(Z_L(a)^\circ e\) 在 \(E_a\) 中开稠密，整个 \(E_a\) 在 \(\overline{\mathcal O}\) 内。得第一断言。第二断言由仿射分离及轨道有限性得出。证毕。

**引理 2。** 对 \(a\in T\)，令 \(\nu(a)\) 满足 \(\langle\lambda,\nu(a)\rangle=\log_Q|a^\lambda|\)。令 \(\mathcal P\) 为所有优势 \(\lambda\in X^*(T)\) 取非负值的闭锥。若 \(p(a)=t\in B_{\mathcal O}\) 而 \(a\notin\mathcal D_{\mathcal O}\)，则有 Laurent 多项式 \(P_a\in\mathbb C[T]\) 在 \(a\) 非零并在 \(\mathcal D_{\mathcal O}\) 上为零。特别当 \(\nu(a)\notin\mathcal P\) 时可如此选取。

**证明。** 第一条由引理 1 证明中的闭性可知。第二条用 [R05](R05-spherical-weight-formula.md) 第 4 节的行列式论证，见下节。证毕。

### 3　球表示的有序指数

取与极小标准抛物 \(B_0\) 相容的 Iwahori \(I\) 和正 Bernstein 子代数 \(\mathbb C[T]\subset H_I\)。归一方式为
\[
 \theta_\lambda=Q^{-\ell(t^\lambda)/2}1_{I\lambda(\varpi_x)I}
 \quad(\lambda\text{ 优势}), \qquad \mathrm{vol}(I)=1.
\]
平凡表示在优势方向上的值是 \(Q^{\langle\rho,\lambda\rangle}\)。

**引理 3。** 若不可约球表示 \(\pi_x\) 的 Satake 参数在 \(B_{\mathcal O}\)，则 \(\pi_x^I\) 上所有 Bernstein 广义权 \(a\) 满足 \(\nu(a)\in\mathcal P\)。

**证明。** [R05](R05-spherical-weight-formula.md) 式 (5.6)、(5.7) 给出更精确的判据
\[
                  a\text{ 出现}\quad\Longleftrightarrow\quad
                  a\in\mathcal D_{\mathcal O}
              \quad\Longrightarrow\quad \nu(a)\in\mathcal P
              \qquad(p(a)=t).
\]
简言之，球向量上的 Macdonald 配对在有序点 \(a\) 的根基由一个旗簇商丛的最高陈类决定。该类非零当且仅当升算子落在相应正旗内。升算子在各 \(\mathfrak{sl}_2\) 权串的两端之间给出同构，取行列式的一个非零单项式，所用正根的权和即给出所需的锥不等式。独立证明见所引附录。证毕。

### 4　把局部谱支撑转成有限阶增长界

令 \(M=C/C_{<\mathcal O}\)，\(\mathfrak m_t\subset R\) 为点理想。
\(M\) 对 \(R\) 有限生成，由 [Xue 的有限性定理](https://arxiv.org/pdf/1811.09513) 的空腿情形得出。层 \(K\) 可由全等规层取有限群不变得到。更换系数到复数不影响这个有限性断言。

**引理 4。** 任取 \(j\ge1\)，将 \(M/\mathfrak m_t^jM\) 上的线性泛函写成
\[
                     f\longmapsto\int f(g)u(g)\,dg,\quad f\in C .
\]
则 \(u\) 在 \(G(F_x)\) 下生成的表示，在每个标准抛物的任意中心正射线 \(\lambda(\varpi_x^{-1})\) 上，归一化 Jacquet 指数的模都至多一。

**证明。** 记 \(C_I\) 为将 \(x\) 处改成 \(I\) 后的紧支撑空间。在固定无序点 \(t\) 之上取任何 \(a\notin\mathcal D_{\mathcal O}\)（特别包括每个不满足引理 3 不等式的有序点），取引理 2 的 \(P_a\) 和引理 1 的 \(P_0\)。置 \(N=|W|\)。对任意 \(b\in H_I\)，有
\[
             e_K\, P_a(\theta)^N\, b\, P_0\, C_I\ \subset\ C_{<\mathcal O},          \tag{3}
\]
其中 \(e_K=e_{K_x}\)，\(P_0\) 用 Bernstein 中心作用。事实上在 \(K_x\)-球的谱上，\(P_0\) 消去所有不在闭包中的轨道。对 \(B_{\mathcal O}\)，引理 3 以及 \(\dim\pi_x^I\le |W|\) 给出 \(P_a(\theta)^N=0\)。无球向量的表示被左端 \(e_K\) 抹去。可在整个 \(G(F_x)\) 的幺正直积分上逐纤维应用，既涵盖离散也涵盖连续。所有算子保紧支撑，故得 (3)。

令 \(U\) 为 \(u\) 在 \(G(F_x)\) 下生成的光滑表示。它是球紧诱导对球中心取有限阶特征的商，属于未歧环面主系列块，且 \(U^I=H_Iu\) 有限维。将式 (3) 在配对中转置。反自同构 \(b^\vee(g)=b(g^{-1})\) 把 \(e_K\) 保持不变。为使所有平移也被检测，可在 (3) 左侧 \(e_K\) 与 \(P_a^N\) 之间任插 \(b'\in H_I\)，证明仍相同。因为 \(P_0(t)\ne0\)，转置后 \(P_0^\vee\) 在 \(U^I\) 上可逆。故 \((P_a(\theta)^\vee)^N\) 杀掉 \(U^I\)。反自同构把正 Bernstein 元送到负室的 \(-\lambda\) 元，同时共轭到正室后指标为 \(-w_0\lambda\)。这保持优势室。因此 \(U^I\) 上的正 Bernstein 权全部满足引理 3 的不等式。该推论只用每个坏有序点都有一个不在其上消失的 \(P_a\)。

极小 Jacquet 的归一化给出 \(\lambda(\varpi_x^{-1})\) 上相反的不等式，即模至多一。一般标准抛物用 Jacquet 传递性。Levi 中各成分仍在未歧主系列块，其极小 Jacquet 不为零，故上一步没有遗漏中心指数。证毕。

### 5　离散向量的截断极限

**引理 5。** 若 \(d\) 属于固定层离散谱，则对引理 4 的 \(u\) 有
\[
                       \int |d(g)u(g)|\,dg<\infty .                              \tag{4}
\]

**证明。** 在函数域的 Siegel 覆盖中用 \(nac\) 表示点，其中 \(n\) 取极小幺商的紧代表，\(c\) 取紧集，
\[
              a=\prod_i\lambda_i(\varpi_x^{-1})^{m_i},\quad m_i\ge0,
\]
\(\lambda_i\) 为各基本余权的正整倍。约化理论及常数项判据见 [Morris I](https://doi.org/10.4153/CJM-1982-009-2) 及 [Morris II](https://doi.org/10.4153/CJM-1982-080-6)。次数零环面类群紧，故可以固定 \(x\) 给出全部射线，将有限个余类吸收入紧集。覆盖积分的 Iwasawa 因子为 \(\delta_{B_0}(a)^{-1}\)。

固定一个大的阈值 \(J\)，按 \(I'=\{i:m_i\ge J\}\) 分区。沿相应标准抛物 \(P_{I'}\)，右 \(K\)-不变函数的值等于未正规常数项。为见一致性，可用分裂幺群的强逼近将幺商紧代表在 \(x\) 以外取入给定小开集，在 \(x\) 处仍有界。经 \(n\) 共轭后，各幺根在 \(x\) 由 \(a^{-1}\) 收缩至少相当于一个大坐标，再经 \(c\) 共轭可使其落在 \(K\)。标准抛物仅有限个，故 \(J\) 可统一。幺商体积取一。

于是 \(\delta_{B_0}(a)^{-1/2}u(nac)\) 在大坐标上是至多多项式增长的有限指数多项式。其系数由有限个初值插值，故在剩余紧参数上有统一界。对离散向量 \(d\) 的对应表达式，各实际出现的指数严格衰减。下面直接由平方可积性验证。

取 \(g=nac\)，记其双陪集为 \(y\)，质量为 \(\mu(y)\)。有
\[
 \mu(y)=\frac{\operatorname{vol}K}{|G(F)\cap gKg^{-1}|}
 \ \gg\ \delta_{B_0}(a)^{-1}.
\]
事实上当 \(c\) 跑遍固定紧集时，\(c K c^{-1}\) 含在有限个标准超特殊乘积 \(K^0\) 的左陪集中。\(aK^0a^{-1}\) 被 \(O(\delta_{B_0}(a))\) 个 \(K^0\) 的左陪集覆盖，由基本 Cartan 体积公式，或把 \(K_x^0\) 换成有限指数的 Iwahori 并用 \(\ell(t^\lambda)=\langle2\rho,\lambda\rangle\) 即得。最后 \(n\) 在紧集里，因此 \(gKg^{-1}\) 被同数量的一个固定紧集的左平移覆盖。每个平移中有理点数一致有界，因为两个有理点的比值落在固定紧集中且 \(G(F)\) 离散。

当大坐标之和趋于无穷，\(\delta_{B_0}(a)^{-1/2}|d(nac)|\to0\)。确实在有限多个双陪集上函数值有界，在其余双陪集上 \(\sqrt{\mu(y)}|d(y)|\) 可由平方可积性一致任意小。固定其余坐标时，趋于零的单变量有限指数多项式消去零系数后只含模严格小于一的指数。这可先除以最大模的幂和相应最高次幂，再对相异的单位复数幂用 Cesàro 正交性验证。逐坐标应用即可。由固定层离散谱有限维及有限种分区可统一多项式乘严格衰减的估计。将两者相乘恰好用掉 Iwasawa 因子，因此绝对可积。证毕。

### 6　定理 A 的证明

\(E_{\mathcal O}\) 在 \(C_{\le\mathcal O}\) 上的核恰是 \(C_{<\mathcal O}\)，故给出所述嵌入。对 \(t\in B_{\mathcal O}\)，引理 1 给 \(P_0 C\subset C_{\le\mathcal O}\)。用紧性取有限个 \(P_0\) 使其不在 \(B_{\mathcal O}\) 上同时为零。它们的像投到 \(E_{\mathcal O}\mathscr H\) 后张成稠密子空间。这也证明对任意闭 \(Y\) 有 \(\overline{C_Y}=E_Y\mathscr H\)，按轨道闭包归纳即可。

有限 \(R\)-轨道的 Hilbert 向量都在离散谱。由通常的 Langlands 谱分解，任何真 Levi 来源的连续谱用正维紧扭曲环面上的绝对连续测度积分。单处 Satake 参数固定时，该扭曲环面只有有限多个可能值，因为 \(x\) 处的次数映射为非零整倍，且环面取 Weyl 商为有限映射。故连续谱没有单处球特征向量。反过来固定层离散谱有限维，所以只剩证明每个 \(t\in B_{\mathcal O}\) 的实际离散特征向量都在代数分次的像中。

固定这样的 \(d\)。沿有限支集截断它。由引理 5，截断在每个有限维商 \(M/\mathfrak m_t^jM\) 上收敛，极限对线性泛函 \(u\) 取值为 \(\int d u\)，与截断顺序无关。相容极限给 \(w\in\widehat M_{\mathfrak m_t}\)。平移与积分可交换，因为有限个平移后仍有引理 5 的估计，允许同时把层缩小。故 \(\mathfrak m_t w=0\)。由有限生成和完备化平坦，
\[
                 M[\mathfrak m_t]\ \simeq\
                 \widehat M_{\mathfrak m_t}[\mathfrak m_t].                      \tag{5}
\]
具体地 \(\mathfrak m_t\) 由有限个元素生成，先取它们同时作用的核，再平坦基变换。原核是剩余域上的向量空间，变换后不变。

由 (5) 将 \(w\) 取回 \(M\)。以 \(P_0/P_0(t)\) 作用于任一紧支撑代表，不改变其在 \(M\) 中的类，且使代表属于 \(C_{\le\mathcal O}\)。这就给出 \(A_{\mathcal O}\) 中的一个 \(t\)-特征向量。其投影恰为 \(d\)。事实上投到 \(\mathscr H[t]\) 杀掉 \(C_{<\mathcal O}\) 和 \(\mathfrak m_t C\)，所以只读第一阶商，另一方面原截断在 Hilbert 空间中收敛到 \(d\)。\(E_{\mathcal O}\) 上的像本身已是 \(t\)-特征向量。证毕。

### 7　代入非分歧几何输入

取 \(K=\prod_vG(\mathcal O_v)\)。这里可用 \(\operatorname{Bun}_G(\mathbb F_q)\) 的同构类表示双陪集。每个丛在各整数环上由 Lang 定理和光滑提升局部平凡。分裂半单群的 Hasse 原理可由单连覆盖及 Brauer 群局部整体单射得到。事实上覆盖的核是若干 \(\mu_n\) 的乘积，故平坦上同调的二次阻碍由全部局部值检测。阻碍消失后用函数域上单连半单群的一次上同调消失。栈的点质量与商 Haar 测度仅差统一常数，取 \(\operatorname{vol}(K)=1\) 即相同。

固定一个系数域同构 \(\overline{\mathbb Q}_\ell\simeq\mathbb C\)。在 RAT 假设 1.1 和所引用的几何定理适用时，RAT 定理 6.1 给出所有 \(f,g\in C\) 的有限复测度 \(\nu_{f,g}\)，支撑在 \(B\)，其球矩就是双线性矩阵系数。还给出紧支撑函数属于几何过滤 \(F_Y\) 当且仅当其与所有测试函数的测度支撑在 \(B_Y\)。

这个断言确实给出实际 Hilbert 空间的谱支撑。因为 \(R\) 的球算子是有界且互相交换的正规算子，Hilbert 谱定理给出另一个紧支撑测度。将第二个函数取复共轭以匹配双线性约定。两个紧支撑的并集上，Satake 字符代数分离点且对复共轭封闭。后一个性质在 Hilbert 谱由伴随成立，在 \(B\) 上由 \(\phi(\mathrm{SL}_2)\) 的最长元使 \(h\) 反向且保持 \(c\) 不动而成立。Stone–Weierstrass 定理表明两测度相同。对角测度和 \(C\) 的稠密性给完整联合谱支撑。此后 RAT 的双线性检测恰给
\[
                             F_Y=C\cap E_Y\mathscr H .
\]
归一化中的反演和有限中心符号不改变任何 \(B_{\mathcal O}\)。

定理 A 适用。GLR 推论 1.4.8 与 2.5.5 以及 §2.4 表明，对于每个 \(\mathcal O\) 的代数分次，局部有限部分逐个严格椭圆参数是一条线，各处 Hecke 值由对角参数给出。更明确地，令 \(H_{\mathcal O}=Z_L(\phi)\)，一个标签是一个半单 Weil 局部系 \(\tau:W_F\to H_{\mathcal O}\)，处处非分歧且中央化子有限。令 \(\psi(w,a)=\tau(w)\phi(a)\)，取
\[
 \sigma_\psi(w)=\psi\!\left(w,\operatorname{diag}(|w|^{1/2},|w|^{-1/2})\right).
\]
改用相反的对角幂由单个全局 \(\mathrm{SL}_2\) 的 Weyl 元共轭。按 \(H_{\mathcal O}\) 共轭的标签和具有给定轴轨道的严格 \(L\) 共轭参数一致。GLR 定理 1.4.3 给出此处全局 Arthur 符号平凡。使用其备注 1.1.2 说明的[全支撑输入](https://github.com/openai/math/blob/main/preprints/The-Restricted-Geometric-Langlands-Equivalence-in-Positive-Characteristic-September-24-2026/paper.pdf) 可保留所有分量。定理 A 对所有好处作用相容，而不可约球表示的球线一维，故将全部 Hecke 值相同的线相加即得式 (2)。

**边界。** 这里算出了球不可约的实际重数，但从多条球值相同的线得到严格 excursion 在实际剩余谱上的独立先验作用，还需要指定剩余谱上该作用的含义。由比较同构可以传递几何分次上的作用。对非球地方如何内在地分解有限层空间，本稿没有作出此结论。
