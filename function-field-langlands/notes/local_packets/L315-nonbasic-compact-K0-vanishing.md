# L315　非基本层在紧范畴的 Grothendieck 群上自动退出

这是代替 L309–314 的短路线，后文只用 L306–308 的有限性。下称
[Scholze, Geometrization of local Langlands, motivically](https://people.mpim-bonn.mpg.de/scholze/MotivicGeometrization.pdf)
为 MG，[Fargues–Scholze](https://people.mpim-bonn.mpg.de/scholze/Geometrization.pdf) 为 FS，[Li-Huerta](https://math.mit.edu/~sdlh/papers/hp.pdf) 为 HP。取 HP §5 及 B.4 的系数换底，最后在 \(L=\overline{\mathbf Q}_\ell\) 工作。\(D(J)\) 表局部群 \(J\) 的光滑导出范畴，\(D(J)^\omega\) 表紧对象。记 \(K_0^\omega\) 为**所有紧对象**组成的范畴的 Grothendieck 群，其中允许取非可容的紧对象作关系。

## 1　局部群的消失

设 \(J\) 有一个到离散 \(\mathbf Z\) 的连续满同态 \(\lambda\)，以及中央元 \(z\) 使 \(m=\lambda(z)>0\)。若 \(P\in D(J)^\omega\)，且对每个紧开 \(K\) 有 \(P^K\) 为完美 \(L\) 复形，则
\[
                          [P]=0\quad\text{于 }K_0^\omega(J).          \tag{632}
\]
此命题也适用于有限个局部群的乘积，只要有一个因子满足中央条件。

证明。先由 \(P\) 紧知其属于有限个开紧诱导 \(L[J/K]\) 生成的厚子范畴。由第二个条件，\(\operatorname{RHom}(P,P)\) 完美，故 \(\operatorname{End}^0(P)\) 有限维。因而存在非零 Laurent 多项式 \(p\)，使 \(p(z)=0\) 为 \(P\) 在导出范畴上的自同态。

置 \(J_0=\ker\lambda\)，\(J'=J_0\times\langle z\rangle\)，它在 \(J\) 中为指数 \(m\) 的开子群。限制到 \(J'\) 保紧性，因每个生成元变成有限多个同类开紧诱导。对 \(P|_{J'}\) 取乘 \(p(z)\) 的锥，再限制到 \(J_0\)，所得紧。确这一函子正合，按 \(J'\) 的紧生成元验即可；每个紧开 \(K'\subset J'\) 都包含于 \(J_0\)，且
\[
                 L[J'/K']=L[J_0/K']\otimes L[z^{\pm1}].
\]
锥正是将第二个张量因子换为有限维 \(L[z^{\pm1}]/p\)。另一方面 \(p(z)\) 在 \(P|_{J'}\) 上已为零，故其锥有 \(P|_{J_0}\) 为直和项。因此 \(P|_{J_0}\) 紧。

用 \(t\) 表 \(J/J_0\) 的生成元。现在
\[
               P[t^{\pm1}]=P\otimes L[J/J_0]
                   =\operatorname{c-Ind}_{J_0}^J(P|_{J_0})
\]
在 \(J\) 上紧，因右伴随是限制且保余极限。等式在左边取对角作用。第二因子上乘 \(t-1\) 是 \(J\) 等变的，锥为 \(P\)。因此其类为零，即 (632)。此证明不用无限长度版 EP 配对、非紧对象的 Euler 特征或某个光滑表示的有限长定理。

对任意有正秩分裂中心的约化 \(J\)，条件自动成立。取在该中心上一条非平凡的有理字，复合离散赋值，再将非零像整除到 \(\mathbf Z\)，在中心中取一个非零次数的元，必要时取逆。

## 2　丛叠上读各层

取有限个分裂物理群 \(G_v\) 的局部丛叠之积 \(\mathscr B\)，在每处取一腿或有限多腿的几何 Hecke 作用。用 \(i_{\boldsymbol b}^*\) 表按 Newton 层限制，其值在 \(D(J_{\boldsymbol b})\)，这里暂用 \(J_{\boldsymbol b}=\prod_v J_{b_v}(k_v)\) 的有限积记法。称一个对象可容，若每个 \(i_{\boldsymbol b}^*\) 的每个开紧不变复形都是完美的。我们只用下列事实。

1. \(i_{\boldsymbol b}^*\) 有保紧的左伴随 \(i_{\boldsymbol b,\sharp}\)，基本开层时就是 \(i_{\boldsymbol b,!}\)。各 \(i_{\boldsymbol b,\sharp}L[J_{\boldsymbol b}/K]\) 为紧生成元。其在每层上的 \(*\) 限制紧，且只涉及有限多层。因而可容性等价于从任何紧对象来的 Hom 复形都完美。
2. 对紧对象，\(*\) 限制在紧 \(K_0\) 给单射
\[
       K_0^\omega(\mathscr B)\ \longrightarrow\
                         \bigoplus_{\boldsymbol b}K_0^\omega(J_{\boldsymbol b}).
                                                                     \tag{633}
\]
3. 几何 Hecke 保紧保可容，亦适用于有限直和项。

说明系数及单射。FS 版本由其 VII.7.2–4、VII.7.9、IX.2.2 给出。为直接配合 HP，用 MG Theorem 3.1 (i)–(iii) 及其证明，在其
\(D_{\rm mot}(*)\)-线性范畴上用图册构造的左伴随。先限于有限开子叠即有限个 Newton 层的开并。按 HP B.4 作
\[
               -\otimes_{D_{\rm mot}(*)}D(L).
\]
这是保余极限线性函子的换底。层限制与其左伴随都保余极限，故伴随的单位、余单位和恒等式原样换底。可用切除的分裂半正交分解，具体取一闭层 \(i\)、开补 \(j\)，对任一对象 \(A\) 有自然三角形
\[
                    i_\sharp i^*A\longrightarrow A
                         \longrightarrow j_!j^*
                              \operatorname{cofib}(i_\sharp i^*A\to A).
\]
确余纤维在闭层的 \(*\) 限制为零，所以开延拓至余纤维的自然箭头是同构。这个陈述只涉及保余极限函子，故换底后仍成立。按层数归纳，层上的紧诱导生成元给出换底后的生成元。层上由 MG Theorem 3.1 (ii) 换底即为普通 \(D(J_{\boldsymbol b})\)。限制这些生成元到各层，紧性由动机版 (iii) 后将基点紧系数换成完美 \(L\) 复形。后一性质由 HP B.3 末段、B.4 及基点的实现，亦可先在 \(D(\mathbf Z_\ell)\) 使用基点实现的保紧性再扩标。多点时用 MG Proposition 3.2 或逐个因子重复。全叠用有限开子叠的开延拓作余极限；亦可从头在固定所需紧对象的一份有限开中论证。

单射 (633) 可直接归纳。对 \(K_0\) 中由全部 \(*\) 限制杀掉的类，闭层分量已经为零，减去 \(i_\sharp i^*\) 的类不改变它。剩下就是开补上的紧对象类经 \(j_!\) 延拓，继续归纳即可。这里 \(i_\sharp\) 不要求在较低各层限制为零。开补延拓保紧由右伴随 \(j^*\) 保余极限。几何 Hecke 的左右伴随也是几何 Hecke，经过换底及取几何腿由张量刚性仍保余极限，故保紧；由左伴随保紧再得保可容，见 MG Theorem 6.2 前的构造。

## 3　结论

设各 \(G_v\) 分裂半单，\(A\) 是紧且可容的对象，则
\[
                      [A]=\sum_{\boldsymbol b\ {\rm basic}}
                          [i_{\boldsymbol b,!} i_{\boldsymbol b}^*A]
                       \quad\text{于 } K_0^\omega(\mathscr B).        \tag{634}
\]
事实上，对任一非基本层，其一 \(J_{b_v}\) 为真 Levi 的实际内型，有正秩分裂中心。亦可直接取该处非中央 Newton 方向及某个不平凡的有理字。由 (632) 这一层的 \(*\) 限制类为零。基本层开，故 (633) 立即给出 (634)。基本层中若规定每个中央权，则每处至多一层。

特别 \(A\) 可以是 \(T_W i_{1,!}g\) 的任意直和项，其中 \(g\) 为不可约光滑可容，紧性由通常有限生成投射分解（L304 §2）。对任意可容的 \(Q\)，允许无穷支撑，由 \(\operatorname{RHom}(-,Q)\) 在紧对象上为完美复形，(634) 给出
\[
       \operatorname{EP}_{\mathscr B}(A,Q)
          =\sum_{\boldsymbol b\ {\rm basic}}
                 \operatorname{EP}_{J_{\boldsymbol b}}
                           (i_{\boldsymbol b}^*A,i_{\boldsymbol b}^*Q).
                                                                     \tag{635}
\]
这一步也保留 \(Q\) 上外部作用的交错迹或外部有限投影。可以在完美复形上先取外球代数的广义特征空间，因有限维模上的这项操作正合。此成立于紧范畴中一切关系，**不是**只在两个特定对象的 Hom 有限时就可用。

若高群本身有正维分裂中心，基本层也会被 (632) 消去。在这种情况下不能用 (635) 读普通泛维数。以中心连通模板为目标，可先在物理伴随商应用本条，再按 R240、L287 的正规补全、整限制和参数提升将名字系数搬运；后面另说明局部 Weil 像不落在高导群时所需的中央处理。
