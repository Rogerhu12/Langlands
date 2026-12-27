# 小特征分析进度

遵照用户的更新，将原工程证明链作为其原适用范围内的假设。不把它在大 \(p\) 下的结论外推至小 \(p\)。

## 已成稿的推导

- [P001](P001-moving-iwahori.md) 对归约中心后的商使用一个变动的分裂 Iwahori 处，给出任意特征下的全局迹渐近，允许固定一个超尖处及其余有限多个任意深度的试验。用处是避免辅助变动处导致分量群商出现新的分歧。
- [P002](P002-building-trace.md) 用楼的有限凸子复形和极小抛物子群上的一元小值估计，证明紧模中心开集上判别式小值集中的迹界。只需固定级别的版本即可去除有限多个局部不可约字符的奇异支撑线性关系。
- [P003](P003-dual-frequency.md) 由余伴随表示和 Borel 不动点论证，在正则半单壳层上给出迹稳定化的线性级别界。不用不变双线性型。
- [P004](P004-character-integrability.md) 用 Jacquet 模的有限级别算子和局部共轭坐标延拓。与 P002、P003 合起来给出任意特征 Harish-Chandra 字符局部可积性的候选证明，可望消去 T211 等处所用的这项限制。此项强于仅需的有限线性无关性，正在独立复核各步。

- [P005](P005-general-center.md) 将 P001 的迹估计推到任意中心，并给出有限组局部中央字经未歧扭全域化的证明。全域在 \(J\) 自身作约化，仅用伴随群作上界。
- [P006](P006-coxeter-test.md) 在分裂 Coxeter 处，以第一主同余可见的唯一性代换 R203 的完整纤维唯一性。用 Salmon 的有限型惯性相容时，先在其剩余域上取有理函数域作全域化。借助 N005 兼容一般中心。
- [P007](P007-full-image.md) 结合 N004 的固定旧层上编号界、P005 的移动 Iwahori 及 P006，给任意特征外型的满几何导像全域化。球弱类的抽象严格来源恰由 \(H^1_{\rm cyc}(\Omega,Z(\widehat J))\) 参数化。若中心为诱导环面，此群消失，包括任意因子置换和全 \(S_3\) 试旋。对任意中心，所有来源在 Coxeter 辅助处都相同。几何侧中央化环面不动群为 \(Z(D_{\rm sc})^{\Gamma_F}\)。

- [P008](P008-pseudocoefficients.md) 用固定中央字约化楼分解及 Opdam–Solleveld 的温扩张定理，为所有野分歧外型及内型给出离散伪系数，直接得到 R233 (233.2)，无需近域。
- [P009](P009-jacquet-projective.md) 直接证明上述函数的归一常数项在余中心为零，因而非椭圆正则轨积分消失。证明通过 Jacquet 函子处理有限投射分解。
- [P010](P010-elliptic-pairing.md) 联用 P002–4、P008–9 得任意特征固定中央字的椭圆正交以及分析 \(R\) 群公式。

- [P011](P011-second-place.md) 用有两处相同完整局部分解群的全局化，在第二处插入任意分歧下的正则惯性主系类型，固定该处即消除一般中心的严格歧义。
- [P012](P012-adjoint-average.md) 在辅助处对伴随群共轭作用取平均，使一般中心的普通椭圆几何和仅余稳定项。谱端为同一伴随轨的指标。
- [P013](P013-positive-stable-row.md) 每个外型、内型、任意中心及深度的超尖均在一条同半单参数的非负整数稳定分布中，逐层有限。对全部紧支测试成立。未假设 Fargues–Scholze 参数原像总有限。
- [P014](P014-all-positive.md) 以稳定归诱推到所有不可约。每个半单参数的实际原像还可由同一份逐测试绝对收敛的实正稳定分布同时覆盖。

- [P015](P015-outer-minors.md) 将 R173 的几何小式改到内作用的开 Weil 子群，以绝对根的外轨道最高权和及全部图共轭表示控制局部 Langlands 指数。由任意整数次有理字扭转校正度数和公共标量。
- [P016](P016-temperedness.md) 借助上述小式和 N015 的有限覆盖处理 R172–174，推导任意特征下算术椭圆尖点的各处温性。只需在杀掉外作用的分裂扩域上应用 R173 的几何输入。
- [P017](P017-tempered-positive.md) 以 P016 和固定中央字伪系数实施全局化。任何离散系列都可逐一指定。每个温表示都在逐级有限且只含同一纯 Weil–Deligne 补全的非负整数稳定行中。
- [P018](P018-uniform-whittaker.md) 对任意特征、任意准分裂群给出同时对所有表示成立的 Whittaker 秩上界和逐表示最终等式。将原主幂零微分的单位小式改成余伴随轨的同余稳定子，用唯一 Borel 排除几何点稳定子，可直接覆盖坏特征。
- [P019](P019-tame-cyclic-whittaker.md) 对次数素于 \(p\) 的局部循环扩张，用紧开 pro-\(p\) 群中的补群共轭，逐个有理强正则轨比较两端的泛投影，包括模诱导中心版本。
- [P020](P020-wild-coprime-weyl.md) 在 R181 的 \((m,|W|)=1\) 范围，若 \(p\mid m\) 则 \(p\nmid|W|\)。用经典群的矩阵迹型或例外群的伴随型和形式等变坐标直接证明主幂零中央化群光滑。与 P018–19 合并，撤销分裂 R178 所有底特征界。
- [P021](P021-elliptic-neutral-trace.md) HJ 真纤维和原链 L264–267 的中性椭圆几何迹推至野分歧外图及内型。由单个矩阵系数构造所需有限域模型及可容格，省去 Fintzen 穷尽。
- [P022](P022-finite-elliptic-blocks.md) 椭圆半单 Weil 标记的全部成员分成有限大小的块 \(B\)，各块有互素正整数 \(d_i\)，\(c_B\sum_{i\in B}d_i^2=|A_\phi|\)，\(c_B\) 为正整数。正则谱作用无奇移位。每份逐层稳定分布在各块内都为 \(d_i\) 的倍数。尚未得块数为一及 \(c_B=1\)。
- [P023](P023-finite-whittaker-all-q.md) 逐次取漏掉简单根上的字等型，将 R183 的有限群支撑障碍推广到任意 \(q\)。
- [P024](P024-finite-bessel-support.md)、[P025](P025-unramified-compact-generic.md) 由有限 Steinberg 在一组 Weyl 胞腔的非消失，证明任意特征和任意 \(q\) 的紧诱导泛超尖都无未歧半单标记。只需有紧诱导模型，无需 Yu 数据。
- [P026](P026-single-series-degree.md)、[P027](P027-tame-compact-generic.md) 有限域上由单系列限制和正则环面 Fourier 稀疏性恢复次数。任意 \(p\) 且 \(q\) 足大时，排除紧诱导泛超尖的全部驯分裂标记。可用于 R188 的 \(q_v\equiv1\bmod\ell\) 大辅助素数情形及 R196 的自由新点。
- [P028](P028-principal-character-test.md)、[P029](P029-split-very-regular-trace.md) 任意特征下按实际非零的 Chevalley 交换子设根群层，用有限 Heisenberg 和秩一两种过墙同构，完成环面主单位字的 Jacquet 检验。每个紧分裂极正则元在各层的真实迹等于相应层的 Jacquet 迹。无需紧诱导。
- [P030](P030-polynomial-coinvariants.md)、[P031](P031-two-point-obstruction.md) 通过挪动楼系的无穷端消去尾部链，计算全部超尖在 \(\mathbf P^1\) 两点模型的分裂有限正则迹。若半单标签驯分裂，\(q\) 充分大则两点模型在另一端的有限泛周期消失。目前需要从通常泛性推出两点周期非零才能排除所有这类超尖。

- [P032](P032-closed-depth-euler.md) 以闭深度格的相对楼链证明幺元提取，独立于 N034 的权格方法。可在 N032 直接用截在幺幂约化上的零深度 Euler 测试。结合 N029–035，撤销 FS 纤维有限性的所有底特征界，P013–17 的稳定行均有限长，P022 的块数有限。
- [P033](P033-two-point-euler.md) 分裂半单单连群上，任意超尖都能在 \(\mathbf P^1\) 零处指定，另一处只用深度零。谱迹在无穷处紧元素集上只支于有界有限阶元。以两个公寓的共同高度保证无穷处任意面稳定子下的等变 Euler 截断，结合 P032 给出形式度精确公式。
- [P034](P034-elliptic-two-point-trace.md) 无穷处任意顶点有限约化的椭圆极正则迹等于零处相反顶点的局部特征标，平均绝对值至多 \(|W|\)。
- [P035](P035-regular-trace-divisibility.md) 正深超尖有上述非零迹则深度至少一。深度至少一时形式度的 \(p\) 部至少为 \(q\)，特征二取 \(q/4\)。仅用 pro-\(p\) Iwahori 的秩一换序。
- [P036](P036-elliptic-mass.md) 全部超尖形式度由另一端有限约化的椭圆 Deligne–Lusztig 次数给出。非椭圆仿射元按其不动公寓的平移格取商，Euler 数为零。
- **[P037](P037-regular-inertia-depth-zero.md) 反向深度突破。** 任意 \(p\)，\(q\) 足大，分裂半单单连群上，正则驯惯性的全部超尖均为深度零，特别包括全部驯椭圆半单 Weil 头。一般驯惯性也排除深度严格在零和一之间。输入还用 Eteve 学位论文定理 4.1.6 的任意面正向相容。未用先验紧诱导或正深度穷尽。


- [P038](P038-affine-height-divisibility.md) pro-\(p\) Iwahori 的最高仿射层与对称层交换配对，在 \(E_6,E_7,E_8\) 将深度至少一时的形式度整除下界提高至 \(q^{11},q^{17},q^{29}\)，任意底特征。
- [P039](P039-palindromic-degrees.md) 椭圆质量公式回文次数表在 \(A_n\) 直接完成一般驯惯性反向，例外群只须排除有正则特征向量的环面。
- [P040](P040-Tate-exact-vanishing.md) 将 Feng 的模函子性和 Cotner–Feng II 的未歧扭 Levi 惯性公式用在有限环面的不同大素阶元上。由 Tate 上同调中央字平凡推出某些层在循环 Sylow 群上整自由，从而得到特征零的精确零迹。
- **[P041](P041-tame-high-constant-degree.md)** 任意 \(p\) 和任意固定 \(q\)，对每个充分大的素数 \(R\)，所有分裂半单单连群在 \(\mathbf F_{q^R}((t))\) 上的驯半单标记超尖均为深度零，群固定后门槛与表示无关。下一步以 BKV 楼公式、Feng 9.3.2 的循环基变中心同态及 N004 野惯性截断下降至 \(q\) 本身。


- [P042](P042-depth-zero-descent.md) 用 BKV 楼公式证明深度零投影沿 Feng 的循环模基变中心同态下传。在上方用 N004 取野核，用全部外幂迹构成整 excursion 多项式切出驯支撑。无需上方特征零精确基变的存在性。
- **[P043](P043-split-tame-depth-zero.md) 分裂群全部深度零反向。** 任意 \(q,p,\ell\ne p\)，任意分裂连通约化群的任意不可约特征零表示，FS 半单标记驯当且仅当深度零。正向及几何系列相容用 Eteve 4.1.6–7。反向 P033–042 尚属本项目新证明，未把它当作已发表结果。P042 和 P043 §1 可用于未歧准分裂外型。


- [P044](P044-outer-two-point-traces.md)、[P045](P045-twisted-affine-mass.md) 以 Lang 下降和有理尾部同伦处理未歧外图，绝对仿射面与扭元成对计算，非椭圆项按其不动胞腔的相对维数相消。
- [P046](P046-outer-inertia-estimates.md) 将强整除按半线性图下降，并处理外 \(E_6\) 与三试旋 \(D_4\) 的回文次数。
- **[P047](P047-unramified-outer-depth-zero.md)** 未歧准分裂群全部深度零反向，无 \(p,q,\ell\) 额外限制，含图阶等于底特征。尚未处理分裂域本身野分歧的外图和一般相干内型。


- **[P048](P048-tame-elliptic-count.md)** 未歧准分裂、中心为环面时，驯椭圆半单 Weil 标记的实际包由 \(L/(1-u)X_\delta=X^*(C/Z^\delta)\) 逐头计数。这里保留真实 \(C\)，不作 N043 排除的错误中央分解。
- [P049](P049-tame-generic-label.md)、[P050](P050-generic-tame-implies-elliptic.md) 每个上述包在每份 Whittaker 数据下恰一泛件，反之每个驯标记泛超尖都在这些包中。故原分裂一般中心连通模板下，已无条件排除所有 \(s^q=s\) 的泛超尖，无 \(q,p\) 界。

- [P051](P051-tame-generic-all-centres.md) 推到未歧准分裂任意中心，驯标记的椭圆性在正则嵌入升降中保持，每个椭圆头对每份 Whittaker 数据恰一泛件。
- **[P052](P052-inner-tame-capacity.md)** 任意实际内型、未歧准分裂模板且中心为环面时，驯椭圆的正确荷扇区有 \(|C/Z^\delta|\) 件。利用可逆谱线换基本层，再由有限正则字显式识别全体深度零件，无 \(q,p\) 界。
- [P053](P053-regular-stable-line.md) 同一包各内型的常值正则迹 Fourier 系数矩阵是带公共符号的单位阵。故 \(q\) 足够大时稳定线唯一，给原 R242 所需辅助处。

- [P054](P054-integral-tame-support.md) 在辅助大素数 \(R\) 上整参数分支为扭共轭环面的商叠，平凡基本层紧对象由各正则类型的 \(\operatorname{Perf}(\mathcal O[L_Z])\) 给出。可逆线使下层特征零 Hecke 支撑不在约化时增加。
- [P055](P055-Hecke-Smith.md) 固定输入和输出两个有限尖类型作循环 Smith 比较，上层几何范数单个直和项的 Euler 数模 \(R\) 非零检出下层特征零的非零 Hecke 作用。
- **[P056](P056-tame-stable-all-q.md)** 未歧准分裂、中心为环面及全部实际内型，驯椭圆在任意 \(q,p,\ell\ne p\) 的谱线作用自由传递，椭圆稳定线唯一，等重和在全测试稳定。新论证用 Feng 的局部几何过滤和 P053 的大域输入。

- [P057](P057-stable-central-descent.md) 沿正则嵌入用 \(DN_B=N_GD\) 下降椭圆稳定线，适用有提升的任意椭圆头。未歧模板的任意中心、所有实际内型驯椭圆稳定线唯一。
- [P058](P058-central-squares.md) 真限制行平方和等于下层 \(|A|\)。准分裂唯一泛件给所有基本升的谱作用标号。未把任意非基本内扭的增强个数视作已证。
- [P059](P059-Smith-audit.md) 核查 P054–056 的整紧性、局部化对右标架的相容性，并给中央格特化的第二个论证。
- [P060](P060-wild-quadratic-transfer.md) 有等变坐标时，特征二野二次扩张的二次误差经有限 Fourier 展开和有理共轭消去，给原 R1873 逐有理轨匹配。

- [P061](P061-twisted-Whittaker-trace.md)、[P062](P062-Cartan-bound.md)、[P063](P063-twisted-supercuspidal-leading-term.md) 分裂且中心为环面，任意循环扩张的扭超尖在近幺缩放后的迹主项是推前密度 \(\mathcal P_k\) 乘 Whittaker 空间上的实施者迹。允许 \(p\) 整除不同指数或扩张次数，不用准对数。
- [P064](P064-square-integrable-estimates.md)、[P065](P065-square-integrable-Whittaker.md) 平方可积的幺根积分及非退化正定型。 [P066](P066-induction-frequency-averages.md)、[P067](P067-tempered-leading-term.md) 经开胞腔正定 Fourier 积分，推至任意普通温表示。
- **[P068](P068-regular-congruence-module.md)** 对任意有限长表示，正则余切同余字的等型空间最终精确为幺根同余商的正则模乘 Whittaker 余不变，维数 \(q_L^{(s-1)d}\dim Q\)。
- **[P069](P069-twisted-congruence-calibration.md)** 计算扭实施者在此空间的迹。用 \(s=em-\delta-1\) 时恒为 \(q^{(m-2)d}w_A\)，不同理想的修正与野固定点数恰好相消。

- [P070](P070-truncated-twisted-character.md)、[P071](P071-truncation-polynomials.md) 对有限长扭迹以楼的可变凸截断换掉超尖消失，远端贡献为拟多项式，按精确截断独立性只留常数。
- **[P072](P072-twisted-character-leading-term.md)** 用余切丛的唯一 Borel 和 P069 校准，得到任意有限长表示的循环扭缩放极限，\(q^{-md}\operatorname{tr}(\pi(f'_m)A)\to w_A\mathcal P_k(\operatorname{Tr}_*F)\)。群在底域分裂、中心为环面，扩张可任意野。

- [P073](P073-restriction-leading-term.md) 分裂正规嵌入 \(H\subset B\)，固定上方有限长表示最终在同一深度 \(j\) 有 \(V^{K_{H,j}}=V^{K_{B,j}}\)，由 Cartan 分解直接证明。扭主项公式因此给出整限制的精确归一。
- [P074](P074-split-regular-generic-test.md)、[P075](P075-wild-cyclic-generic-test.md) 用分裂强正则管替代原 T187–192 的深测试。普通伙伴在所有节点读整补全的泛维数，循环扭伙伴在任意野分歧下读 Whittaker 空间实施者迹。
- [P076](P076-solvable-inertia-tower.md) 以次数 \(|W|r\) 的可分循环步处理任意非交换野惯性。保完整参数像，塔顶 Weil 部惯性平凡。
- [P077](P077-variable-branch-average.md)、[P078](P078-uniform-wild-lift-cutoff.md) 可变商环面层的普通分支平均，含非光滑有限中心、无界导子。利用 P073 精确截取全部有贡献的提升，未用严格扭相容。
- **[P079](P079-wild-cyclic-generic-inequality.md)** 任意野循环的泛超额比较，假设真低群已知逐严格泛一。此处不假设母群泛下界。若另有母群泛下界及纯幺惯性端点，则 P076+P079 推至全部野头，移除原 R182 §三、R196–197 的底特征界。

- [P080](P080-Brauer-horizontal-killing.md) 在混合特征圆盘上以 \(z\mapsto\lambda z^{p^a}\) 保持垂直剩余域 Galois 同态，选共同 Kummer 主单位使所有非零水平分歧逆像具有未歧 \(p\) 倍次数，从而消去垂直平凡的有限组 Brauer 障碍。
- [P081](P081-tame-module-lifting.md)、**[P082](P082-nonabelian-marked-lifting.md)** 将初等 \(p\) 模的驯作用按字符线诱导分解，逐个消障提升任意非交换有限野像，给原 II 同一除子的带标记提升，不需 \(p\nmid|W|\)。尚须另证 II 的其它小特征步骤。

- [P083](P083-classical-generic-lower-bound.md) 按原文 III 的中间命题，把分裂经典群所有 \(p\) 的全局泛下界落实到指定严格分量，包括辛群标准参数有不变向量的分支。
- [P084](P084-individual-line-Smith.md) 第二次核查 Feng 比较。给惯性增加两腿以逐根投影，得到按有限范数字提升精确匹配每一条中性谱线的置换，覆盖未歧外图。
- **[P085](P085-localized-adjunction-index.md)** 用光滑对应的伴随单位、余单位和对角法锥变形，在固有开闭临界分支上检出非零消失圈，无需原临界点孤立或横截。
- [P086](P086-quasiminuscule-detector.md) 分裂群所有特征的余伴随检测。用准极小余标时非零腿坐标自动避开单位边界，转到单连盖上作正则环面微扰。极小余标时取整旗簇自交。
- **[P087](P087-Hecke-lisse-nilpotent-any-p.md)** 几何纤维上由移动 Hecke 腿零微分推出余伴随幂零支撑，含 AGKRRV1 的 ind 系数约定。附录 D 的半维性须另证。
- **[P088](P088-relative-Hecke-any-p.md)** 一次射影二次紧化算出自交数 \((-1)^d\)，在混合特征比较所需的秩一赋值基上同样检出非零专化锥，给原 II 的相对 Hecke 检测无底特征界版本。

- [P089](P089-very-good-unramified-bound.md) 以 P087 替换几何文献的 Hecke 检测，按 GR 的第二证明、GLR 取迹及原 R176，得到非常好特征的未歧球上界。保留几何文献的其它输入。
- [P090](P090-coprime-cyclic-monotonicity.md) 循环次数与 Weyl 阶互素时 \(A_F\le A_E\)，无底特征界。使用 P074–075、N035 的有限表，几何侧直接逐有理轨比较。
- [P091](P091-unipotent-generic-count.md) 原 R194 纯幺惯性端点在任意 \(p\) 只需逐严格泛下界及未歧球上界。以 P050 排除分裂驯泛超尖，完整换系数只发生在原曲线的弱类上。
- **[P092](P092-split-classical-wild-generic.md)** 分裂、物理中心为环面的经典型，任意奇特征，纯 A 型允许全部特征，任意野标记及严格 \(\ell\ne p\) 的算术椭圆全泛一。用中心环面商分离所有 A 型因子，允许 \(p\mid n\)。非泛组成及其它谱行尚待处理。

P008、P010 中楼的 Euler 测试和固定中央字扩张在原 R244、R245 已有分裂模板版本。P009 的 Jacquet 投射类证明绕开原 R244 对 R233 温迹密度的依赖，P010 给出任意特征实际椭圆积分等式。

## 尚未消去的输入

一般野标记的完整参数计数、稳定线唯一性、任意分歧的外型及内型需要继续处理。其余局部转移与全局谱的步骤见总稿。
