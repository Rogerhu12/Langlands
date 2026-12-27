# 全局函数域上的外型与小特征 Arthur 重数公式

本目录为独立研究稿。按最新指示，原项目的论证可在原有量词下直接用作前提。原编号 R、L、T、SG 均指该只读项目。下文的证明是在这个约定下给出的数学论证，新增步骤仍需审读。没有把原链在分裂大特征的结论直接当作外型或小特征定理。

## 当前主结论及边界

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

**全范围重数等式尚未证明。** 仍要与实际整迹和散射展开对齐，处理不满足 N067 正则幂条件的非椭圆实际标号，并将温表、双轴局部系数及实际全域返回接入逐严格公式。另须区分一般中心的全丛和普通页。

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
| 一般外图 | [外型组索引](OUTER.md) | 含全 \(S_3\) 试旋的辅助树、局部乘子及三次迹 |
| 小特征局部与全局化 | [小特征组索引](SMALL.md) | 固定层的实际迹、稳定行、温性与椭圆配对 |
| 全丛与普通纯内页 | [严格参数组索引](STRICT.md) | 全丛上离散严格作用，正规补全、稳定子迹及环面恢复 |

起点为 [Hexagon 原问题](https://hexagonmath.org/2611.00398v1)。原文中已有的存在性结果与这里要求的逐严格重数公式范围不同。具体输入和引用逐条列在各稿内。

