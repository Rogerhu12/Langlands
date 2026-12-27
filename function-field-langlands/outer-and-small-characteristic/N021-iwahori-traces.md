# N021　所有特征与外型的分裂处新增 Iwahori 迹公式

沿用 [N020](N020-actual-frame.md)。\(\Sigma\) 是一组完全分裂好点，满足 N016 §1 的连通切片条件，且避开固定的 \(y\) 和另一无限检测集。设 \(T\subset\Sigma\) 有限。所用任意给定 \(\ell\ne p\)，次数无须与 \(\ell\) 互素。在 \(T\) 外固定任意层，允许野分歧。定义
\[
  t_v=c_v h(\sqrt{q_v}),\quad
  c_v=\tau(F_v)_{\rm ss},\quad a_v=\tau(F_v)_{\rm unip},\quad
  \mathcal P_v^\vee=
          HH_0\{B:t_v\in B,\ e_0\in\mathfrak n_B\}^\vee .
\]
这里严格沿原链 SG294–303、SG348 的分裂当地旗对象、实际 Iwahori Hecke 作用及球线归一。\(HH_0\) 为所用旗对象的零次 Hochschild 同调。令 \(\Omega\) 为任意同时保持层、中心格、严格标号和所用标号规范的有限保钉搬运群，考虑逐点不移动底曲线的情形。拆域群 \(\Delta\) 仍在 \(D=L\rtimes\Delta\) 的参数内。以 \(\mathcal S\) 记 \(\Omega\) 及 \(L\) 的联合增强稳定子，核为 \(S\)。可令 \(\Omega=1\)。

**定理，按所列输入。** 存在一个有限维原层模 \(B_\psi\)，与 \(\mathcal S/S^\circ\) 有相容作用，\(Z_0=Z(L)^\Delta\) 作用平凡。对所有 \(T\subset\Sigma\) 同时有
\[
 \boxed{\quad
   [\mathscr H_{T,\rm disc}[\sigma]]
       =\left[\left(B_\psi\otimes
                   \bigotimes_{v\in T}\mathcal P_v^\vee
                            \right)^{A_\psi}\right],
        \qquad A_\psi=\pi_0 S .\quad}                             \tag{21.1}
\]
保留原层和所有新增 Hecke 及 \(\Omega\) 作用的 Grothendieck 类。若固定一个 \(T\) 以外的有限组旧测试，它们可同时保留。无需把 \(S^\circ\) 假为中心。特别即使增强还未证为椭圆，也可以在实际谱上同时插入任意多个此类检测点。\(B_\psi\) 目前由原层几何空间构造，尚不等于已计算的坏处张量。

## 1　统一的有限阶底

\(g=\sigma(F_y)\in L\)，\(d=\deg y>0\)。设 \(R_0=k[S^\circ]^{S^\circ}\)。有环同态
\[
             k[L]^L\longrightarrow R_0,\quad
             f\longmapsto[z\mapsto f(gz^d)] .                   \tag{21.2}
\]
它为有限同态。确限制到 \(S^\circ\) 的极大环面 \(T_0\) 是单射 \(R_0\hookrightarrow k[T_0]\)。取 \(L\) 忠实表示和对偶的直和，\(g\) 保持 \(T_0\) 的每一个权空间。给出现的权 \(\lambda\)，取该空间上任一 \(g\) 的特征值 \(\mu_\lambda\ne0\)。则 \(\mu_\lambda\lambda(z)^d\) 满足一首一多项式，即 \(gz^d\) 的特征多项式，系数来自 (21.2)。故 \(\lambda\) 整，全部这些权生成环面坐标环。因此 \(k[T_0]\) 及其子模 \(R_0\) 有限。这个论证不要求 \(g\) 半单。

取 \(R_0/\mathfrak m_y R_0\) 在 \(1\) 对应点的 Artin 局部直因子 \(R_1\)，记极大理想为 \(\mathfrak n\)。令
\[
           Z=\operatorname{Spec}(k[S^\circ]\otimes_{R_0}R_1).
\]
N020 (20.3) 中每一 \(Z_M\) 都**概形地**闭嵌入 \(Z\)。因为 \(y\) 的全部标量在 \(M\) 上精确为 \(\chi_y\)，而 \(z\) 的几何点全幺幂，所以其它 Artin 直因子的幂等元为零。\(\mathcal S\) 作用保持该直因子。\(Z\) 上的 \(S^\circ\) 不变函数恰为 \(R_1\)，因 Reynolds 投影与平凡系数的换底通勤。\(Z\) 的每个闭点都是幺幂元，任一非空 \(S^\circ\) 稳定闭子集均含 \(1\)，由 Jacobson–Morozov 收缩即可。整个 \(Z\) 可以有正维，只有其共轭不变量环断言为 Artin。这个固定底与 \(M,T\) 均无关。

## 2　新增旗丛

在 \(Z\) 上采用
\[
              u_v(z)=a_v z^{\deg v}\in J_v=Z_L(c_v,\varphi).
\]
其两个因子通勤，且 \(a_v\) 中央化 \(\mathcal S\)，故点值幺幂，映射等变。SG296 的切片开包含单位及所有幺幂点，所以箭头概形地落在该开。按 N020 (20.3) 和 N017，用 \(e_0\) 及 \(t_vu_v(z)\) 拉回旗丛，得 \(\mathscr E_v\) 在 \(Z\) 上。若球、旗坐标间需作等变变换，沿原链 SG04 §四、T87 §四作同一对齐。这里仅用分裂当地的坐标校准。所有次数用 \(\mathbf d\) 校正，局部丛次数零，见 N017 (17.3) 后的重标。

记 \(P_v^0=(\mathscr E_v)_1\)。作为 \(\mathcal S\) 等变丛有
\[
                         \mathscr E_v\simeq\mathcal O_Z\otimes P_v^0.
\]
取全局截面到单位纤维的满射，按线性约化取等变线性分裂，将它张量结构层。所得丛映射在单位点同构，非同构闭集若非空则含单位点，矛盾。可沿实际球投影保留指定球线截面，余角另取分裂。每个 \(v\) 只作一次选择，不随 \(T,M\) 改变。此处未声称新增 Hecke 作用也已为常矩阵。

比较 \(P_v^0\) 和 \(\mathcal P_v^\vee\)。\(a_v\) 是 \(Z_{J_v}(\mathcal S)^\circ\) 中的幺幂元，该群约化，因 \(\mathcal S\) 为线性约化群且在 \(J_v\) 上代数作用。取中央化 \(\mathcal S\) 的余标将 \(a_v\) 收缩到一。沿该曲线，局部 Hecke 元与任一 \(\mathcal S\) 元之积的迹在穿孔直线上常值，至零点仍同值，因丛及其作用代数延拓。零点即上述分裂当地的 \(\mathcal P_v^\vee\)。由 SG334 §三，在后者上 \(S^\circ\) 平凡。取 Hecke 单位比较特征标，得 \(P_v^0\) 的 \(S^\circ\) 作用也平凡。再取合并的有限维作用像，用特征标判据，得二者对新增 Hecke 及 \(\mathcal S/S^\circ\) 的相同半单化。因此在任一上述平凡化中，新增 Hecke 元的矩阵各项均为 \(S^\circ\) 不变函数，即在 \(R_1\) 内。

## 3　只保留可被检测的有限部分

令 \(B_*=\mathscr B^{S^\circ}\)，沿用 N020 §5。对 (20.1) 作框架下降并代入 §2，有
\[
            \mathscr H_{T,\rm disc}[\sigma]\simeq
                     (B_*\otimes\bigotimes_{v\in T}P_v^0)^{A_\psi} .
                                                                    \tag{21.3}
\]
右端的新增 Hecke 作用以 \(R_1\) 为矩阵系数，系数通过 \(B_*\) 上的乘法实施。原层作用只在 \(B_*\)，额外搬运同时作用。\(R_1\) 的乘法与原层 Hecke 通勤，与 \(\mathcal S\) 共轭相容。这些描述在每个有限 \(M\) 上由 (20.3) 得到，再取滤过并。

遍取 \(T\) 时在 \(\bigotimes P_v^0\) 中出现的 \(A_\psi\) 不可约的对偶组成有限集 \(\mathcal E\)，因 \(A_\psi\) 有限。按 \(\mathcal S/S^\circ\) 取闭包。每一份在 \(B_*\) 中的重数有限，取一个见证 \(T\)，由 (21.3) 和固定层离散有限维即得，搬运不改重数。记相应完整等型之和为 \(B_{\mathcal E}\)。设
\[
                              B_\psi=R_1 B_{\mathcal E}.
\]
这个空间有限维，有原层及搬运、标量作用。由于它包含全部被检测等型，用它代替 \(B_*\) 不改变 (21.3) 的任何一项。用 \(\mathfrak n^j B_\psi\) 作有限过滤，张量及取有限群不变量正合，新增矩阵的各项在分次上只留模 \(\mathfrak n\) 的值。这是单位纤维的 Hecke 作用。然后可去掉 \(B_\psi\) 的过滤，在 Grothendieck 群内逐个将 \(P_v^0\) 换成 \(\mathcal P_v^\vee\)。这给 (21.1)。

由此对 \(\delta\in\Omega\)，取提升 \(\widetilde\delta\in\mathcal S\)，对各 \(a\in A_\psi\) 取提升 \(\dot a\in S\)，有
\[
 \operatorname{tr}(f_0\prod_{v\in T} f_v\cdot\delta
                            \mid\mathscr H_{T,\rm disc}[\sigma])
   =\frac1{|A_\psi|}\sum_{a\in A_\psi}
       \operatorname{tr}(f_0\widetilde\delta\dot a\mid B_\psi)
       \prod_{v\in T}\operatorname{tr}
             (f_v\widetilde\delta\dot a\mid\mathcal P_v^\vee).     \tag{21.4}
\]
\(f_0\) 为原层在新增点外的 Hecke 元。在处理多批测试时，可先在全部新增点的共同层计算，其余点取球投影，局部规范使这些因子为一。此式没有把普通迹的星号、转置或重数正负代入未核准的局部包规范。

## 4　椭圆时严格作用已半单

若 \(S^\circ=Z_0^\circ\)，则 \(Z\) 事实上为单个约化点。因 \(z\) 中央，对每个代数字 \(\gamma\in X^*(L)\)，(21.2) 给出 \(\gamma(z)^d=1\)。\(Z_0^\circ\to L/L_{\rm der}\) 核有限，所以这些关系切出的子群有限且在特征零约化，单位局部直因子只剩单位。由 (20.3)，全部元组不变量在此严格实际空间上为 \(\sigma\) 的**标量**值，包括剩余离散部分。

对非椭圆 \(S\)，只知 \(z\) 的像在 \(L/L_{\rm der}\) 为一，未据此推出 \(z=1\) 或该离散空间为零。公式 (21.1) 没有把 \(B_\psi\) 的不可见等型识别为任何指定局部张量。
