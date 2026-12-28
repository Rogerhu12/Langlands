# 全局函数域上的外型与小特征 Arthur 重数公式

本目录为独立研究稿。原项目的论证可在原有量词下直接用作前提。原编号 R、L、T、SG 见[四卷分篇索引](../notes/)。下文的证明是在这个约定下给出的数学论证，新增步骤仍需审读。没有把原链在分裂大特征的结论直接当作外型或小特征定理。

## 当前主结论及边界

**建议先读 [N222](N222-general-strict-Arthur-formula.md)。** 这是全范围候选推导及输入说明。式 (222.2) 给全丛严格重数、稳定子迹和普通页轨道重数，式 (222.3) 用 [N221](N221-cuspidal-socle-and-residual-rank.md) 分尖点与剩余。新增证明仍须复核，尤其全未歧球上界、普通转移和例外型换旗。下方各项按得到结果的先后列出，较早条目的未决断言须结合后续替代论证阅读。


令 \(J/F\) 为任意连通约化群，按相干内型取局部框，令 \(D=L\rtimes\Delta\) 是对偶群的有限拆域模型。取全丛及自由中心格。任意底特征 \(p\) 及指定 \(\ell\ne p\)，任意坏处层。

1. [S001](S001-discrete-excursions.md)–[S003](S003-integral-Satake.md) 在真实离散谱上定义严格参数作用及算术延拓。它包括剩余离散谱。
2. [N018](N018-global-strict-enhancement.md) 给每份实际严格标号 \(\sigma\) 构造唯一的增强 \(\psi=(\tau,\varphi)\)，\(\tau\) 纯零，且 \(\sigma=\tau h_\varphi(\sqrt q^{\,\deg})\)。给出椭圆性的数值判据
\[
  \dim\bigl(Z_L(\psi)/Z(L)^\Delta\bigr)
       =[\operatorname{Ad}\sigma:1]-[\operatorname{Ad}\sigma:q^{\deg}]
                                                -\dim Z(L)^\Delta .
\]
3. [N019](N019-outer-analytic-atoms.md) 将实际离散谱识别为分裂处开轨商的幂挠子，识别与严格算子通勤。
4. [N020](N020-actual-frame.md) 和 [N021](N021-iwahori-traces.md) 进一步给出新增分裂处 Iwahori 迹的共同张量式，保留有限保钉搬运作用。原层模 \(B_\psi\) 还没有从坏处参数算出。
5. [S004](S004-sha-orbits.md)–[S015](S015-wild-outer-residual-example.md) 处理普通纯内页的额外稳定子问题。一般不能把全丛严格块的维数直接放在中性页。详见 [严格参数组](STRICT.md)，含特征二真实例子。
6. [N025](N025-split-geometric-identity.md) 和 [N026](N026-cyclic-obstruction.md) 给出分裂模板强正则椭圆几何公式和任意循环次数的强正则局部伙伴，允许 \(p\) 同时整除 Weyl 群阶和扩张次数。
7. [N035](N035-all-prime-local-finiteness.md) 给出任意局部函数域、任意连通约化群、任意指定 \(\ell\ne p\) 的半单参数有限纤维证明稿。新关键在 [N034](N034-building-unipotent-identity.md) 的逐层 Euler 余不变量恒等式。由此用固定辅助测试精确读出形式度，无须假设坏素数只有有限多条幺幂有理轨。精确深度和包总数仍需另证。
8. [N036](N036-very-cuspidal-Euler.md)–[N037](N037-two-place-trace.md) 将形式度公式中的第二个超尖点去掉。用有限根扇上的外角权同时构造第零层和全部正整层的非常尖测试。所得逐超尖两点公式与 [P033](P033-two-point-euler.md) 的多项式格方法可独立比较。
9. [N040](N040-unramified-and-tame.md) 给出分裂群在任意 \(p,q\) 上的有界未歧主系判别，并允许与 Weyl 群阶互素、由 Frobenius 逐点固定的有限驯惯性。中心为环面时该主系唯一且不可约。已涵盖 R176 地方项和 R188 的变字反向判别。R188 幺幂侧的无界半单头仍需处理。
10. [N041](N041-outer-rational-frame.md) 与 [N045](N045-inner-pages-and-obstruction.md) 证明任意图作用的准裂环面标架与相干内型的全丛轨道拼合。即使逐处有页而没有全域页，也可在固定交换余圈内相消。
11. [N042](N042-elliptic-outer-fibre.md)–[N044](N044-generic-block-without-count.md) 处理实际外型中央化群的闭轨、带中心的两处伴随、免预设计数的泛件作用块。N043 给出 \(\mathrm U_2\) 的导槽分解反例。N044 对作用块的识别仍以泛件矩阵的列满秩为前提。
12. [N046](N046-induced-kernel-accounting.md)–[N049](N049-outer-strong-regular-identity.md) 给一般图及任意 \(p\) 的强正则椭圆几何公式，权为 \(d_D/(|Z^\Gamma|d_L)\)。按实际交换差取首边，包括相干内型，所有准裂后继按真方向递归。
13. [N053](N053-outer-arithmetic-elliptic-ordinary.md) 合并 O016、O024–028、O038 及 N045–052，给原大特征输入范围内一般外型和相干内型的算术椭圆普通重数式 (53.2)。小特征时以该稿 §一 的三项局部及全域输入为条件。任意特征下，有限提升轨求和不再要求有界阶字在固定坏集有界导子。

14. [N054](N054-outer-Levi-relevance.md)–[N057](N057-pages-and-finite-return.md) 区分母中心的局部不动单位部和全图不动单位部，给出全部相干内型的母相关性、共同刚性覆盖、椭圆返回分组和有理页比较。外 \(A_3\) 中给出不能商去全部母中心的例子。
15. [N058](N058-unramified-outer-scattering.md) 直接积分验证含特征二的准分裂 \(SU_3\) 球散射因子，[N059](N059-duality-and-oriented-divisors.md) 把有理射线上的全局阶数改写成对偶上同调与局部项。
16. [N066](N066-regular-absence-all-diagrams.md)–[N067](N067-high-order-regular-inertia.md) 在原分裂盘比较下，证明任意底特征外型和相干内型的正则非椭圆消失。对给定 \(\ell\ne p\)，一处足够高阶的预选 \(\ell\) 幂惯性已足够，幂次损失只看根数据。核心的新地方命题为 [N065](N065-positive-unramified-detection.md)，对正系数稳定行无需知道温和增强的总表。

17. [N068](N068-outer-determinant-normalization.md)–[N071](N071-outer-derived-bound.md) 给出带图交换余圈、整换框、算术支撑与相对交的一致零化子。给定局部系数类后，按原整迹引理可对全部 \(\ell^n\) 阶字同时取群环指标。
18. [N072](N072-outer-arithmetic-slice.md)–[N075](N075-outer-old-integral-classes.md) 在指定交换投影的纤维上给出旧点切片及精细系数，包含非平凡惯性图和未歧扭的有限核。[N074](N074-outer-refined-Jacquet.md) 的精细 Jacquet 和环面限制依赖当地准裂稳定温公式及正则有序转移。小特征仍须核实这些输入。

19. [N076](N076-integral-parameter-index.md)–[N080](N080-outer-raising-and-localization.md) 给固定交换投影的参数群环指标、稳定算术头的实权、带图正规形及逐锥消去。对一个严格头和给定标记，至多一条全域升元轨有贡献。
20. [N081](N081-self-adjoint-Euler-Fourier.md) 给任意实分级上的自伴 Euler–Fourier 恒等式。[N082](N082-outer-Aubert-Fourier.md) 直接由它及精细旗等式推出有序 Aubert 公式。[N083](N083-outer-clean-old-row.md) 另用温列基、Euler 配对和实际秩一 Plancherel 除子得到干净提升。[N084](N084-outer-hyperbolic-flags.md) 给旧点的虚切权及实际有理位置。
21. [N085 (85.5)](N085-outer-parameter-expansion.md) 汇总为固定有限严格表上的参数侧逐母展开，保留正维中央化群的椭圆返回。[N086](N086-low-rank-localization-checks.md) 给两项独立有限检验。N085 的小特征范围仍以 N074、N083 的地方输入为条件。

22. [N087](N087-integral-outer-words.md)–[N090](N090-integral-rational-fan.md) 证明任意 \(\ell\) 的整字分离、实际有理母支撑、剩余有限阶常数项同构及整增广复形完美性。
23. [N091](N091-unitary-jets-and-real-CT.md)–[N094](N094-outer-fixed-directions.md) 恢复全部幺正导数和严格标签，证明外型实际增长、散射及截取不动子空间后的水平有限性。得到含真母孤立返回的 (94.4)。
24. [N095](N095-old-graded-walls.md)、[N096](N096-actual-outer-index.md) 给出实际旧点的分次及整迹的特征零展开 (96.7)，与 (85.5) 使用相同射线系数。[N097](N097-total-head-finiteness.md) 证明非零项的总母参数有限且算术。

25. [N098](N098-joint-outer-index.md) 将两份整迹配在同一个严格剩余块，[N099](N099-denominators-and-Frobenius.md) 和 [N100](N100-outer-return-interpolation.md) 证明统一估值、Frobenius 筛选和两次插值。[N101](N101-high-inertia-to-Arthur-returns.md) 由一个指定几何惯性的纯零端及所列地方输入推出完整返回公式 (101.1)，对椭圆头给 (101.2)。

26. [N102](N102-basic-tower-with-regular-disk.md)–[N106](N106-ordered-tempered-transform.md) 由实际塔和一处分裂盘推出所有荷的整矩阵恒等式 \(n^tX=F\)，用于逐严格分布，不预设普通正交。
27. [N107](N107-central-companions-strict-ordinary.md)–[N109](N109-preseparated-all-slots.md) 证明高阶惯性归纳所需的全部预分离纯零端。[N110](N110-elliptic-ordinary-assembly.md) 得 (101.1) 及一般中心椭圆严格块的有序公式 (110.2)，分开真模符号和实际消失所需的范围。

28. [N111](N111-positive-root-and-toral-reduction.md) 消去非椭圆中央化群的连通有根情形，并将余项化为有限群迹的非负整数 (111.5)。
29. [N112](N112-local-Gram-by-one-frequency.md)–[N117](N117-tempered-labels-and-transport.md) 逐频率证明温标号所需的 Gram 等式，含非分裂 \(E_6\)、试旋和真旋量中心荷。[N118](N118-outer-cuspidal-support-and-walls.md)–[N119](N119-outer-IC-and-Morse.md) 接上超尖支撑、实墙和逐件 IC，给出 (119.3) 与 S022 的椭圆严格重数式。

30. [N120](N120-outer-A-and-vector-D.md) 对外 \(A\) 全内型和二次外 \(D\) 的向量荷证明局部正规维数界。[N121](N121-natural-orthogonal-return.md) 将返回转到天然 \(\mathrm{GSpin}\) 模型。[N122](N122-all-graph-local-unitarity.md) 给所有图的局部幺化，含特征二、三的单点算术轴。
31. [N123](N123-outer-D-simultaneous-flips.md)–[N125](N125-outer-D-paired-phases.md) 用同时反转、二维余部、保留外二次域的温逼近和实管相位完成二次外 \(D\) 真旋量荷的归约。在 N110 前两组输入、地方分级及所列原链输入下，这两类外图的非椭圆消失闭合。

32. [N126](N126-permuted-A-mother.md)–[N127](N127-triality-nonelliptic.md) 完成置换 \(A\) 型母的检测及试旋非椭圆消失。[N128](N128-small-rank-calibration.md)–[N129](N129-E6-nonneutral-permuted-mothers.md) 用小秩特征标和真正三次荷处理外 \(E_6\) 的置换母。
33. [N130](N130-E6-inert-zero-orbits.md)–[N132](N132-E6-three-Levis.md) 用惰性点的零轨标签与全域有限迹值完成外 \(E_6\) 两个酉母和正交母的反固定分支。传回法允许特征二新增野二次惯性。

34. [N133](N133-E6-common-D5.md)–[N139](N139-E6-scalar-return.md) 对外 \(E_6\) 正交母标量分支构造有两个附加中心的 \(D_5\) 比较群。保留共同母实施，经温原点定相及两轴迹比较，用非负性消去最后一项。其辅助全域化 [N135](N135-pinned-dense-globalization.md) 以普通温输入为条件，另行去掉了对数映射和大特征深字的限制。

**[N140 一般外型合并稿](N140-outer-candidate-theorem.md)** 在原链相应量词及 N110、N117–119 所列输入下，给出涵盖一般外型和相干内型的候选证明。全丛逐严格标号，普通页逐严格轨道。小特征仍要落实该稿 §三 的输入及分裂原链相应步骤。新增论证正在复核。

35. [N141](N141-principal-coadjoint-integral.md) 给适用主点法的整数判据及特征三 \(G_2\) 的逐严格泛下界。[N142](N142-specialization-compactness.md)–[N145](N145-unramified-upper-all-primes.md) 在泛端形成对角核并专化到特殊端，以像范畴作算术迹，在所列输入下给任意特征全未歧算术椭圆球上界 (145.1)。[N146](N146-oversized-coadjoint-cones.md) 证明坏特征下整个余伴随幂零锥可超半维，且在特征二 \(G_2\) 的主点处加光滑变量仍不能使相位交集孤立。
36. [P166](P166-split-discrete-from-generic-all-p.md)–[P168](P168-outer-D-triality-E6-discrete.md) 在分裂逐严格泛质量一等输入下给地方离散计数，含特征二的二次外 \(D\) 与全试旋。外 \(E_6\) 在特征二、三尚缺分裂 \(E_6\) 的全泛下界。地方总数和刚性标号的定序仍分开使用。
37. [N147](N147-G2-meromorphic-Whittaker.md)–[N149](N149-G2-opposite-flags.md) 将 \(G_2\) 特征二带零点字的专化误差限制在两组高根主部的加权射影空间，算出反向旗及平方根变换。[N150](N150-G2-relative-Hessian.md)、[N151](N151-G2-singular-curve-correction.md) 分别算出相对 Hessian 与粘合曲线在特征二的额外方向。尚未证明误差消失。
38. [P169](P169-outer-tempered-count.md)–[P179](P179-actual-inner-tempered-transfer.md) 把分裂泛质量等所列输入推进到任意中心及实际内型的温转移。[P180](P180-actual-all-graph-discrete.md)–[P188](P188-actual-tempered-basis.md) 处理离散支撑、形式度、Plancherel 比较、Jacquet 及稳定列基。须结合各稿的条件读取。

39. [P189](P189-steinberg-paired-mass.md)–[P192](P192-actual-graded-corner.md) 给内型幺列、实际 Jacquet 与实扭比较。[P193](P193-split-D4-triality-absence.md)–[P199](P199-spherical-intertwiners-all-p.md) 对分裂经典型给直接预分离和严格返回，在特征二的试旋比较中用于分裂上端的非椭圆消失。
40. [N152](N152-G2-triality-parameter-table.md)–[N155](N155-triality-spherical-filter.md) 计算试旋三份八维模的来源、有限传播的谱对角及球筛。[N156](N156-diagram-Cartan-bound.md)–[N159](N159-triality-translation.md) 给图扭泛迹、正则管、大平移及紧支。[N160](N160-finite-tate-pairing-wild-close-fields.md)–[N163](N163-triality-transfer-and-product.md) 处理有限 KS 配对、试旋有理轨与测度、近域球比较及全域乘积。[N164](N164-G2-generic-via-triality-char-two.md) 在所列分裂经典群输入下得特征二 \(G_2\) 的逐严格逐处泛重数一，未推全局 Whittaker 非消失。
41. [N165](N165-equivariant-leading-cotangent.md)–[N168](N168-regular-embedding-one-direction.md) 处理有非中性交换差的普通方向的 Whittaker 读数，含一般中心。[N169](N169-unitary-sign-isolation.md)–[N173](N173-unitary-arithmetic-generic-all-p.md) 用二次扭迹、真实 Eisenstein 回返和符号排除得到二次外 \(A\) 的逐严格泛总数，允许特征二。
42. [N174](N174-nonneutral-generic-Fourier-all-p.md)–[N175](N175-quadratic-D-arithmetic-generic-all-p.md) 给任意特征的指定非中性频率及二次外 \(D\) 泛计数。[N176](N176-cyclic-deep-axis-separation.md)–[N178](N178-full-triality-arithmetic-all-p.md) 消去循环外图野标记、全试旋三次迹步骤本身的底特征限制，保留所用分裂 \(E_6,E_7\) 泛输入。
43. [N179](N179-outer-ordinary-all-p-inputs.md) 逐槽汇总算术椭圆普通公式。经典分裂及二次外型、\(G_2\) 的内部论证覆盖全部特征。三次、六次试旋和二次外 \(E_6\) 在 \(p=2,3\) 仍有表列分裂输入。这里没有从普通式直接拆开逐处相同的严格标记。
44. [P200](P200-E8-one-node.md)–[P211](P211-rational-Levi-strata.md) 检查坏素数的相位、正权稳定子、主旗和修改空间。局部最高根方向和正权表不能直接推出全局 Whittaker 系数非消失。
45. [N180](N180-E8-determinants-arbitrary-wild.md)–[N184](N184-split-E6-E7-cyclic-frequencies.md) 在取得 N106 及文中高阶严格比较后，给出分裂例外群任意野惯性的温表标号，含 \(E_6,E_7\) 的循环自扭频率。有限检验及独立复算见[计算文件](checks/)。
46. [N185](N185-open-cusp-integral-trace.md) 在算术椭圆开集给实际整群环迹的直接证明。新增未分裂点、部分旗和剩余非椭圆特化均允许。
47. [P212](P212-triality-extension-fibres.md)–[P217](P217-triality-plane-sums.md) 研究三次拆域的椭圆延拓和取向歧义。目标是在坏特征独立处理试旋，暂未以此撤销 N179 表中的条件。
48. [N186](N186-finite-Weil-reduction-for-tempered-tables.md) 将任意幺正相位的温表变成有限 Weil 部的母表。[N187](N187-uncalibrated-regular-disk.md) 用满导来源约去正则盘标定的未知稳定系数。[N188](N188-local-interfaces-before-enhancements.md) 汇合有序、Euler 和单个整矩阵。
49. [N189](N189-strict-return-all-p.md) 给逐严格有序返回及条件表。[N190](N190-tempered-characters-without-outer-global-count.md) 将全部地方温标号的全域输入缩到分裂泛质量。[N191](N191-elliptic-dimension-all-p.md) 给一般中心和实际页的逐严格椭圆维数式。非椭圆消失需要再分离实际的孤立返回。
50. [N192](N192-tempered-approximation-fixed-similitude-all-p.md) 保相似字同时逼近，[N193](N193-fixed-curve-single-flip-phase-all-p.md) 固定曲线校准单反转，[N194](N194-unitarity-input-and-complete-graph.md) 补幺化与完整图。[N195](N195-classical-and-G2-all-p.md) 在本项目假设下合成任意特征非试旋经典群及 \(G_2\) 的全离散公式。
51. [N196](N196-direct-singular-parahoric-descent.md) 直接从奇异抛物层回到固定球层。[N197](N197-cubic-twisted-coefficient-audit.md) 核对 [P230](P230-cubic-triality-arithmetic-all-p.md) 的三次拆域系数和两个取向。[N198](N198-cubic-triality-discrete-all-p.md) 将上一条的任意特征公式扩至三次试旋，并将 N189 的 \(W(E_6)\) 降为 \(A(E_6)\)。
52. [N199](N199-quadratic-E6-norm-fibres.md)–[N203](N203-outer-E6-from-split-mass.md) 从分裂泛质量给二次外 \(E_6\) 及六次试旋一般返回的方法。另一条只经试旋的路径 [P231](P231-sextic-first-edge.md)–[P243](P243-sextic-independent-summary.md) 在四槽稠密情形还有未定符号，主推导不调用它的未证终点。
53. [N204](N204-framed-whittaker-criterion.md)、[N205](N205-liu-positive-vertices.md) 将 Liu 原文十个例外坏素数位置的迹结论接到有标架的全域泛函数。[N206](N206-split-AW-every-root.md) 合并球上界与分歧下界。[N207](N207-elliptic-Liu-all-types.md) 给出各外型、各特征椭圆公式和剩余的非椭圆等式。
54. 分裂球上界 \(U\) 的第二份论证 [P244](P244-specialization-transpose.md)–[P250](P250-spherical-upper-review.md) 用紧支转置、普通对角专化和带中心修正的迹。[P251](P251-constant-twisted-upper.md) 处理常数域图扭。适用的几何比较须另核，不能将大特征等价直接套到坏素数。
55. [N208](N208-one-place-p-power-and-dihedral.md)–[N210](N210-char-two-ternary-replacement.md) 给单点高阶野字、二面体比较及特征二三维替换，[N211](N211-global-probes-and-absolute-intertwiners.md)–[N212](N212-wild-selftwist-matrix-probe.md) 给辅助全域化与自扭重数矩阵。[N213](N213-E8-D5A2-char-two.md) 修补 \(E_8:D_5+A_2\) 在特征二时 X10.3 失效的问题。
56. [N214](N214-global-calibration-X-and-G.md)–[N216](N216-linear-blocks-and-low-support.md) 核对秩一校准、特征二内 \(E_7\) 和一般线性块。[N217](N217-exceptional-return-lattice-check.md) 核对例外型的根表，[N218](N218-split-exceptional-nonelliptic.md) 合成分裂例外槽消失。
57. [N219](N219-rank-three-character-and-triality.md) 给三维字引理、四维反例和两种试旋的非椭圆消失。[N220](N220-quadratic-E6-all-p.md) 给外 \(E_6\) 十五个掩码的逐项论证。
58. [P252](P252-framed-values-and-central-transfer.md)–[P254](P254-classical-generic-scope.md) 核对刘稿顶点、单轨和经典来源。[P255](P255-equivariant-arcs-and-constant-diagrams.md)–[P257](P257-G2-three-and-wild-scope.md) 核对常图及 \(G_2\)，[P258](P258-regular-embedding-full-generic.md)–[P259](P259-simultaneous-spherical-generic.md) 处理正规嵌入和未歧处球线。
59. [N221](N221-cuspidal-socle-and-residual-rank.md) 给尖点球核与剩余连接同态，[N222](N222-general-strict-Arthur-formula.md) 合成各素数、各图、一般中心及相干内型的候选公式。
60. 新的 \(U\) 论证从 [N223](N223-universal-spectral-projector.md) 的通用谱投影和 [N224](N224-diagonal-for-toral-center.md) 的普通对角专化出发。[N225](N225-balanced-trace-arithmetic-action.md) 由迹的平衡关系构造算术作用，[N226](N226-spherical-rotation-before-lattice.md) 对齐球算子，[N227](N227-koszul-spherical-bound.md) 用 Koszul 复形排除其余分支并得 (227.3)。
61. [P260](P260-unipotent-endpoint-scope.md)–[P264](P264-fixed-lifts-and-intersection.md) 审查幺幂端、算术同伴和系数整性，其中 [P261](P261-finite-spherical-cusp-kernels.md) 使 N221 的单处球核可用固定有限边界矩阵求出。
62. [P272](P272-all-p-wild-descent-summary.md) 汇总 P262–271，在幺幂端点以后用单素幂循环塔下降，说明怎样接入 N206，不更换指定的系数位。
63. 外 \(E_6\) 的 \(D_5\) 比较补证为 [N228](N228-orthogonal-cuspidal-gap.md) 的迷向线抛物计算、[N229](N229-relative-spin-sign.md) 的十六维相对符号、[N230](N230-tempered-scalar-reflection.md) 的全域标量收缩及 [N231](N231-geometric-lift-by-mother.md) 的逐低件转移。
64. 非光滑中心及野层的直接几何拉回见 [N232](N232-compatible-deep-models.md)–[N234](N234-proper-excursion-pullback.md)。先在共尾层构造相容光滑模型，再证明有序 shtuka 的有限性，最后用单位比较全紧支撑的严格作用。
65. [N235](N235-odd-wild-page-stabilizer.md)–[N236](N236-whittaker-check-of-odd-page.md) 给出每个奇特征的实际剩余谱算例，独立比较稳定子及普通页的逆字符。[N237](N237-central-descent-in-order.md) 用有符号地方行汇合一般中心，区分真正需要排除非椭圆头的正规补全和只须椭圆式的自扭辅助群。
66. [N238](N238-torus-with-prescribed-cocycle.md)–[N240](N240-Shapiro-for-ordered-rows.md) 用一份带给定交换差的辅助环面，使相干内型在换域时的刚性配对归于普通环面配对。其余核算包括中心升的次数、常数域的广义本征空间和各局部双轴行。
67. 全未歧上界依 [P280](P280-spherical-upper-audit.md) 及 P273–279 的补充检验读 N223–227，特别区分两种转置核。
68. [N241](N241-tests-of-auxiliary-torus.md) 检验 N238 的整格和额外相位。特征二上的两处内型给出一个必须在此呈示内加入新点的例子。
69. [N242](N242-triality-return-without-variable-level.md)、[P281](P281-sextic-dense-strict.md)–[P289](P289-ordinary-to-local-audit.md) 将 N178 的全试旋算术步骤缩到预分离表，并按 P285–287 的固定层次序先对试旋做 N189。由此替代 (178.5) 之后依赖 O014–016 的推导。
70. [P290](P290-preserving-global-class.md)–[P295](P295-Shapiro-checkpoint.md) 取同一常数扩张与同一辅助环面，保持原全域相干类，检查全部精细元、局部配对和双轴表示线的乘法。两套 Shapiro 公式在全域上无额外相位。
71. [N243](N243-twisted-fixed-stack-and-retraction.md)–[N248](N248-strict-unramified-equality.md) 用扭曲平衡迹及刘文的指定标签出现性得到常数域群的空级精确重数。含任意中心、单点球上界和逐严格上界。下界另列前提，未取用一般重数公式。
72. [N249](N249-elliptic-geometric-neighborhood.md)–[N252](N252-whole-arithmetic-elliptic-component.md) 由同一条非零球线反推整个算术椭圆几何分支的专化等价。关键补证为 [N250](N250-retract-rigidity-over-closed-orbit.md) 的收缩引理及 [N251](N251-pointwise-compact-specialization.md) 的相反抛物单点保紧。均非球上界的前提。
73. [P296](P296-orthogonal-odd-blocks.md)–[P302](P302-E6-comparison-audit.md) 复核外 \(E_6\) 的正交分拆、全域化、实参数图元、Deligne 单值和根表，采用 N230–231 的替代论证。
74. [N253](N253-explicit-excursion-moving-pages.md) 在每个 \(p\) 给出全域算子实际循环置换页的例子。按普通页压缩算子会丢掉乘法，严格轨道不能省。
75. [P303](P303-unit-propagation-by-completion.md)–[P307](P307-twisted-spherical-bound-check.md) 检查一般中心的几何对角、完整 Weil 元组和闭轨传播，其中整分支等价无需用于球上界。
76. [N255](N255-full-central-character.md) 对整个中心给出参数字符，证明独立于所选辅助群，核对中心格和相消过程中的全丛环面线。

附记　[N254](N254-saturated-Eisenstein-family.md) 比较一般自守子商时，在诱导奇点用一份自守子空间同时恢复各层的半单化。它不参与 N222 的证明。


## 证明入口

| 专题 | 新稿 | 主要论证 |
|---|---|---|
| 任意野分歧的辅助构造 | [N001](N001-wild-lifting.md)、[N002](N002-companion-pruning.md)、[N003](N003-wild-matrix-probes.md) | 扭 Artin–Schreier 逼近及深惯性满射，筛去不需要的例外辅助类型，构造矩阵检测字 |
| 任意指定的 \(\ell\) 与一般中心 | [N004](N004-bounded-wild-interpolation.md)、[N005](N005-local-restriction.md)、[N006](N006-central-test-transfer.md) | 有界野性插值，非开正规子群限制，厚化测试 |
| 野外型的旗与常数项 | [N007](N007-wild-parabolic-geometry.md)、[N008](N008-outer-constant-term.md) | 单连盖旗线及有限阶盘条件，按丛的实际次数归一 |
| 分裂好处的球支撑 | [N009](N009-wild-cover-dimension.md)、[N010](N010-outer-return-bounds.md)、[N011](N011-outer-rotation.md)、[N012](N012-outer-spherical-support.md) | 拆域拉回的切向核界、返回高度、正则环面旋转及谱归纳 |
| 外型正则腿 | [N013](N013-cyclic-Weil-finiteness.md)、[N014](N014-integral-empty-Hecke.md)、[N015](N015-outer-regular-legs.md) | 只对有限循环模要求协变有限，全空腿另证单处整有限生成，保留整份带图矩阵 |
| 开轨道、严格增强及离散谱 | [N016](N016-split-detection-and-weights.md)、[N017](N017-outer-open-quotient.md)、[N018](N018-global-strict-enhancement.md)、[N019](N019-outer-analytic-atoms.md) | 多处分裂检测，真实严格商抽几何点，在保留三元组的条件下作半单化，幂挠子比较 |
| 离散谱分裂好处因子 | [N020](N020-actual-frame.md)、[N021](N021-iwahori-traces.md) | 精确球核上的相对参数和有限阶不变量底 |
| 循环单位、平移与伴随平均 | [N022](N022-unramified-cyclic-origins.md)、[N023](N023-wild-translations.md)、[N024](N024-adjoint-elimination.md)、[N025](N025-split-geometric-identity.md) | 未歧原点的有限上链，野扩张范数盒及第一条内型边 |
| 单连回程及野中心 | [N026](N026-cyclic-obstruction.md)、[N027](N027-fixed-average-and-central-extension.md)、[N028](N028-central-wild-finite-table.md) | 二次障碍、与层无关的平均点和任意导子中央扭的非负测试 |
| 地方总有限性 | [N029](N029-uniform-elliptic-characters.md)、[N030](N030-formal-degree-finiteness.md)、[N031](N031-uniform-global-multiplicities.md) | 椭圆环面上的代数整数 Fourier 系数，形式度整除性及全域固定层以外的重数界 |
| 形式度和固定测试 | [N032](N032-unipotent-probe.md)、[N033](N033-good-prime-local-finiteness.md)、[N034](N034-building-unipotent-identity.md)、[N035](N035-all-prime-local-finiteness.md) | 逐表示的尖点极限，幺幂凸集双计数，全特征半单标记总有限性。另一份链同伦见 [P032](P032-closed-depth-euler.md) |
| 两点公式与纯标记 | [N036](N036-very-cuspidal-Euler.md)、[N037](N037-two-place-trace.md)、[N038](N038-pure-unramified.md)、[N039](N039-elliptic-cyclic-test.md)、[N040](N040-unramified-and-tame.md) | 顶点法角分配，同时指定全部非零有理点，循环扩张的扭椭圆必要条件 |
| 外型局部标架与作用块 | [N041](N041-outer-rational-frame.md)、[N042](N042-elliptic-outer-fibre.md)、[N043](N043-signs-and-outer-centres.md)、[N044](N044-generic-block-without-count.md) | 准裂有理标架、带图半单点、内积及泛件作用 |
| 普通椭圆几何 | [N045](N045-inner-pages-and-obstruction.md)、[N046](N046-induced-kernel-accounting.md)、[N047](N047-outer-elliptic-translation.md)、[N048](N048-nonsplit-spherical-projector.md)、[N049](N049-outer-strong-regular-identity.md) | 实际内页、核字、共用平移、全好处有限球投影及几何公式 |
| 外型算术椭圆普通谱 | [N050](N050-adjoint-averaged-vacuum.md)、[N051](N051-finite-lift-saturation.md)、[N052](N052-auxiliary-and-shifted-spherical.md)、[N053](N053-outer-arithmetic-elliptic-ordinary.md) | 整限制、有限提升轨求和、截面分歧及全丛普通公式 |
| 有理 Levi 与散射 | [N054](N054-outer-Levi-relevance.md)、[N055](N055-ambient-rigid-Levis.md)、[N056](N056-outer-elliptic-Levi-grouping.md)、[N057](N057-pages-and-finite-return.md)、[N058](N058-unramified-outer-scattering.md)、[N059](N059-duality-and-oriented-divisors.md) | 刚性荷、散射除子及椭圆 Weyl 分组 |
| 保像塔及域扭比较 | [N060](N060-unramified-outer-absence.md)、[N061](N061-split-ramification-tower.md)、[N062](N062-outer-regular-return.md)、[N063](N063-outer-cyclic-geometry.md) | 全曲线未歧外图、指定新分歧处、真母与低端、第二核的标记和体积 |
| 高阶正则惯性 | [N064](N064-unipotent-cuspidal-obstruction.md)、[N065](N065-positive-unramified-detection.md)、[N066](N066-regular-absence-all-diagrams.md)、[N067](N067-high-order-regular-inertia.md) | 例外型全部 28 个有限尖幺幂次数，稳定正行降层，全野回程及正则幂界 |
| 整参数图 | [N068](N068-outer-determinant-normalization.md)、[N069](N069-fixed-abelian-frames.md)、[N070](N070-outer-integral-support.md)、[N071](N071-outer-derived-bound.md) | 交换余圈、有限分量、几何边界及导出交 |
| 旧点精细算术类 | [N072](N072-outer-arithmetic-slice.md)、[N073](N073-outer-unramified-tests.md)、[N074](N074-outer-refined-Jacquet.md)、[N075](N075-outer-old-integral-classes.md) | 算术切片、精确支撑、带图 Jacquet、同带整格 |
| 闭轨与权定位 | [N076](N076-integral-parameter-index.md)、[N077](N077-stable-arithmetic-weights.md)、[N078](N078-outer-Frobenius-normal-form.md)、[N079](N079-outer-stable-Euler-index.md)、[N080](N080-outer-raising-and-localization.md) | 环面标记、有限权、正规形、幺幂变形与有向基 |
| 外图的局部与全域系数 | [N081](N081-self-adjoint-Euler-Fourier.md)、[N082](N082-outer-Aubert-Fourier.md)、[N083](N083-outer-clean-old-row.md)、[N084](N084-outer-hyperbolic-flags.md)、[N085](N085-outer-parameter-expansion.md)、[N086](N086-low-rank-localization-checks.md) | 自伴积分、交替号、干净提升、实际母旗及参数总式 |
| 实际整格及剩余有理旗 | [N087](N087-integral-outer-words.md)、[N088](N088-rational-Laurent-support.md)、[N089](N089-leading-constant-term.md)、[N090](N090-integral-rational-fan.md) | 有限槽数分离、中央自由次数、共同赋值和逐面收缩 |
| 真实增长与返回 | [N091](N091-unitary-jets-and-real-CT.md)、[N092](N092-real-marked-positions.md)、[N093](N093-outer-horizontal-scattering.md)、[N094](N094-outer-fixed-directions.md) | 完整导数、横向挠、相对散射和不动方向 |
| 实际群环指标 | [N095](N095-old-graded-walls.md)、[N096](N096-actual-outer-index.md)、[N097](N097-total-head-finiteness.md) | 旧处分次、整外插及总母参数 |
| 整批筛选和返回公式 | [N098](N098-joint-outer-index.md)、[N099](N099-denominators-and-Frobenius.md)、[N100](N100-outer-return-interpolation.md)、[N101](N101-high-inertia-to-Arthur-returns.md) | 共同指标、判别式、真实有序返回和纯零端归约 |
| 几何整矩阵 | [N102](N102-basic-tower-with-regular-disk.md)、[N103](N103-calibration-of-elliptic-directions.md)、[N104](N104-regular-disk-local-Euler.md)、[N105](N105-all-Levi-weights-and-charges.md)、[N106](N106-ordered-tempered-transform.md) | 任意椭圆方向、表示源权、全部母权和各荷读数 |
| 预分离和椭圆严格块 | [N107](N107-central-companions-strict-ordinary.md)、[N108](N108-one-diamond-elliptic-integral.md)、[N109](N109-preseparated-all-slots.md)、[N110](N110-elliptic-ordinary-assembly.md) | 中央同伴、单点部分旗、全图预分离端、一般中心椭圆公式 |
| 非椭圆消失归约 | [N111](N111-positive-root-and-toral-reduction.md) | 连通反射与保持正室的陪集平均，孤立返回的整数障碍 |
| 地方温表 | [N112](N112-local-Gram-by-one-frequency.md)、[N113](N113-split-cyclic-companion.md)、[N114](N114-classical-and-cyclic-Gram.md)、[N115](N115-integral-Gram-ratio-and-triality.md)、[N116](N116-outer-E6-all-frequencies.md)、[N117](N117-tempered-labels-and-transport.md) | 单频率还原、循环同伴、Euler 行列式、整格及全部图的温表 |
| 双轴真模 | [N118](N118-outer-cuspidal-support-and-walls.md)、[N119](N119-outer-IC-and-Morse.md) | 同超尖支撑、实归诱墙、逐 IC 与正规模 |
| 经典外型消失 | [N120](N120-outer-A-and-vector-D.md)、[N121](N121-natural-orthogonal-return.md)、[N122](N122-all-graph-local-unitarity.md)、[N123](N123-outer-D-simultaneous-flips.md)、[N124](N124-orthogonal-temperature-on-fixed-curve.md)、[N125](N125-outer-D-paired-phases.md) | 正规模一维界、自然模型、局部幺化、二维余部、固定曲线温逼近和相对相位 |
| 一般外图 | [外型组索引](OUTER.md) | 含全 \(S_3\) 试旋的辅助树、局部乘子及三次迹 |
| 小特征局部与全局化 | [小特征组索引](SMALL.md) | 固定层的实际迹、稳定行、温性与椭圆配对 |
| 全丛与普通纯内页 | [严格参数组索引](STRICT.md) | 全丛上离散严格作用，正规补全、稳定子迹及环面恢复 |

起点为 [Hexagon 原问题](https://hexagonmath.org/2611.00398v1)。原文中已有的存在性结果与这里要求的逐严格重数公式范围不同。具体输入和引用逐条列在各稿内。
