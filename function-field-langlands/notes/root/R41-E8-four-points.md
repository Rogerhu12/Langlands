# R41　四个坏点的 \(E_8\) 非温重数一算例

这里给出一族实际全局参数，完整计算 (40.1) 对一个指定表示的右端。参数构造、严格类唯一性和符号计算不需要 R40 的候选比较。**左端重数一仍以 R40 的输入为条件**。取足够大的奇素数 \(p\)，在 \(\mathbb F_{p^2}(u)\) 上取分裂 \(E_8\)，对偶群记 \(L\)。

## 1　算术部分与两个 \(\mathrm{SL}_2\)

先在 \(\mathbb F_p\) 上取椭圆曲线族
\[
                         y^2=x(x-1)(x-u^2).
\]
\(U=\mathbb P^1-\{0,1,-1,\infty\}\)。规范化其一次上同调，令 \(R\) 是每次几何 Frobenius 除以 \(\sqrt p\) 所得的行列式一局部系。它纯权零，几何单值群为 \(\mathrm{SL}_2\)，由 \(j\) 非常数和 [Deligne《Weil II》引理 3.5.5](https://publications.ias.edu/sites/default/files/Number40.pdf#page=75)。四个坏点均为乘法约化。有限点由两根相撞且 \(c_4=16(1-u^2+u^4)\) 为单位看出，无穷处换 \(x=u^2 X,\ y=u^3Y\) 即回到参数 \(1/u\)。故坏点全有非零幺幂单值，Deligne 三元组是原来的二维标准三元组。常数二次扩张后乘法约化全分裂，紧部分的二次号也消失。

用 \(E_8\) 根系的正交坐标 \(\varepsilon_1,\ldots,\varepsilon_8\)。整数根 \(\pm\varepsilon_i\pm\varepsilon_j\) 组成 \(D_8\)，另有偶数个负号的半整根。由整数根构成的子群接收 \(\mathrm{Spin}_{16}\) 的映射。在十六维正交空间上取正交分解
\[
             V_{16}=\operatorname{Sym}^2(\mathbb C^2_A)
                        \ \oplus\ \operatorname{Sym}^{12}(\mathbb C^2_D).
\]
两表示均正交，两个单连 \(\mathrm{SL}_2\) 的同态提升到 \(\mathrm{Spin}_{16}\)，再入 \(L\)，记为 \(\phi_A,\phi_D\)。选择两个零权向量构成第二个双曲平面，两个对角为
\[
                 h_A=(2,0,0,0,0,0,0,0),\qquad
                 h_D=(0,0,12,10,8,6,4,2).
\]
取 \(\tau=\phi_D R\)，\(\phi=\phi_A\)，并限制到 \(\mathbb F_{p^2}\)。这里 \(D\) 所指的同态在全局属于 \(\tau\)，它在坏点才同时给出局部 Deligne 轴。\(h_A\) 是 \(\varepsilon_1+\varepsilon_2,\varepsilon_1-\varepsilon_2\) 两个正交余根的和，范数平方四。单根的范数平方二，因此本例不在 R35 内。

## 2　中央化子、好点和整体分量群

在伴随表示中，整数根和 Cartan 部分形成 \(\bigwedge^2 V_{16}\)。它的 \(D\) 不变部分正是 \(\bigwedge^2\operatorname{Sym}^2(\mathbb C^2_A)\)，即 \(\mathfrak{sl}_{2,A}\)。这是因为 \(\operatorname{Sym}^{12}\) 的不变双线性型对称，混合项无不变量。半整根在 \(h_D\) 上的权是
\(\pm6\pm5\pm4\pm3\pm2\pm1\)，
必为奇数。因此 \(Z_L(\tau)^\circ\) 的 Lie 代数正是 \(\mathfrak{sl}_{2,A}\)，\(Z_L(\sigma)^\circ=h_A(\mathbb G_m)\)，且全局 Arthur 参数椭圆。

在 \(h_D\) 上为零的根只有 \(\pm\varepsilon_1\pm\varepsilon_2\)，它们在 \(h_A\) 上的值为 \(\pm2\)。在 \(D\) 环面取一般值，平方也只有这些固定根。由几何稠密和 Chebotarev 可选取满足 R36 条件的好点 \(x\)，包括任意预指定的次数整除条件。此时 \(J\) 正好是上述两条正交根，\(m=2\)。

\(S_\psi=Z_L(\tau,\phi_A)\) 中的元中央化正则的 \(s_x\)，所以属于坐标环面。它必须在升元的各个非零根分量上取一。\(A\) 提供 \(\varepsilon_1\pm\varepsilon_2\)，\(D\) 提供 \(\varepsilon_3-\varepsilon_4,\ldots,\varepsilon_7-\varepsilon_8\) 及 \(\varepsilon_8\pm\varepsilon_2\)。最后两项源于十三维串中间的非各向同性零权向量，它在第二个双曲平面的两条各向同性线上投影都非零。上述根生成整个 \(D_8\) 根格，因为可沿连通坐标图得到所有差，并有一对和根。其在 \(E_8\) 根格中的指数二，故
\[
                          S_\psi=\langle h_A(-1)\rangle\simeq\mu_2 .
\]
确实 \(h_A(-1)\) 在半整根上取负一，且中央化两轴。

## 3　严格弱类只有一份

\(R\) 与 \(a^{\deg}\) 的联合 Zariski 闭包为 \(\mathrm{SL}_2\times\mathbb G_m\)，因几何群在前者稠密而次数在后者稠密。在另一份同弱类的半单来源上，伴随表示的线性局部系由所有好点的特征多项式唯一确定。固定一份线性同构后，原来的 \(\mathrm{SL}_2\times\mathbb G_m\) 表示即取值于另一份 \(L\) 内，因取值于该闭子群的条件在稠密的算术点成立；伴随表示忠实。于是另一份来源也由这同一乘积的代数同态给出。

取各个 \(L\) 字符，好点的等式由稠密性延拓至整个乘积。两同态在标准二维环面上的值逐点 Weyl 共轭，故经同一个 Weyl 元对齐：不可约环面不可能是有限个真闭集的并。于是两个对角同时相同。在 \(M_{h_A}\) 中，同一 \(h_D\) 的 \(\mathrm{SL}_2\) 升元在权二空间的同一个开轨道，由逐串满射得出，对齐升元后降元也唯一。因而两份 \(\sigma\) 共轭。给定此对角，真实权分解恢复 \(h_A\)，且整体 \(q^{\deg}\) 线唯一，非零选择由 \(h_A(\mathbb G_m)\) 共轭。得 \(\#\mathcal E_\chi=1\)。

## 4　整体符号

先在 \(\mathbb F_p\) 上计算。设 \(\mathcal L=\mathfrak l_{-1}^{\tau}\)，维数 \(64\)，由半整根首坐标为负者组成。各符号 \((\pm6,\ldots,\pm1)\) 组合等重一次，第二个坐标由总负号奇偶确定。由权 \(j\) 重数减去权 \(j+2\) 重数得
\[
                 \mathcal L=\bigoplus_{j\in\{21,15,11,9,3\}}
                                            \operatorname{Sym}^j R .
\]
因此坏处每个惯性不变空间维数五，野导子零。没有整体几何不变量，亦无对偶不变量。由曲线 Euler 特征公式，
\[
                   \dim H^1(\overline{\mathbb P}^1,j_*\mathcal L)
                                 =2\cdot64-4\cdot5=108 .
\]
这里 \(j\) 也用作开嵌入的记号。R23 配对说明规范化的 Frobenius \(F/\sqrt p\) 为正交变换。所有不为 \(\pm1\) 的特征值成互逆对，按广义特征空间计。常数二次扩张后，特征值 \(+1\) 的重数就是原来的 \(+1\) 和 \(-1\) 的重数和，因此为偶数。由 R23 (23.2)
\[
                         \epsilon_\psi(h_A(-1))=+1 ,
                             \qquad \epsilon_\psi=\mathbf1.
\]
该计算不要求规范化 Frobenius 在中心特征值上半单。根系、分解和维数的独立整数检查见 [R41-check.py](R41-check.py)。

## 5　指定一个实际的表示

在每个坏点 \(v\)，记 \(t_v=(h_D+h_A)(\sqrt{q_v})\)，\(H=Z_L(t_v)\)，\(W=\mathfrak l^{\operatorname{Ad} t_v=q_v^{-1}}\)，\(N=d\phi_D(E_{21})\)。以 [SG38](../spectral_geometry/SG38.md) 的几何 Hecke 标号，选取
\[
                      \pi_v\ \longleftrightarrow\
                         {\rm IC}(\overline{HN},\mathbf1).
\]
好处取指定 \(\sigma\) 的球成员。坏处的这个标号确实出现于普通 Springer 系列。为验证，对 \(H\) 取 \(h_A\) 的非负抛物 \(P\)。在 \(W\) 中取 \(h_A\) 权非负子空间 \(W_{\ge0}\)。用 \(h_A-\delta(h_D+h_A)\) 再加充分小的一般扰动选择正室，其中 \(0<\delta\ll1\)。其正幺根与 \(W\) 的交恰为 \(W_{\ge0}\)，诱导的 \(H\) Borel 包含于 \(P\)。沿 \(D\) 的权串，
\[
       [\operatorname{Lie}P,N]=W_{\ge0},\qquad
                        \mathfrak h_N\subset\operatorname{Lie}P .
\]
第一式因目标的 \(D\) 权为 \(-2-j\) 且 \(j\ge0\)，是下降映射的像。第二式因下降核只能出现在 \(D\) 的非正权，且在 \(\mathfrak h\) 上两轴权互为相反数。故 \(H\times^P W_{\ge0}\to W\) 的像恰为 \(\overline{HN}\)：它真且包含该轨道，源维数为 \(\dim HN\)。换回 Borel 不改像。在开轨上的非空真纤维，其零次上同调含常值线，由分解定理该 IC 作为直和项出现。

在点 \(N\) 的正规片上，该 IC 的正规化限制就是原点上的平凡线。因而对 Arthur 升元的正规 Morse 模也是平凡线，分量作用平凡，见 [SG19 (1)](../spectral_geometry/SG19.md)。四处相乘仍是平凡线。结合第二至四节，
\[
               \boxed{\displaystyle
                       \sum_{\psi'\in\mathcal E_\chi}
                      \dim\operatorname{Hom}_{S_{\psi'}}
                       (\epsilon_{\psi'},\textstyle\bigotimes_v
                                     \mathcal M_{v,\psi',\pi_v})=1.}         \tag{41.1}
\]
故 [R40](R40-rank-one-formula.md) **若成立**，该指定的 \(E_8\) 表示在离散谱中恰好出现一次。这个例子同时具有非根的 Arthur 轴、非平凡整体分量群、四个非零 Deligne 单值及奇异的坏点半单中心。没有由此判定它落在尖点还是剩余部分。
