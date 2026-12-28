# 小特征分析进度

本页按研究时间记录各阶段。全特征公式及当前所用的论证见 [N222](N222-general-strict-Arthur-formula.md) 第三节，早期未决项应结合后续分篇阅读。

将原工程证明链作为其原适用范围内的假设。不把它在大 \(p\) 下的结论外推至小 \(p\)。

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

- [P093](P093-split-good-prime-generic.md) 将 P092 推广到分裂、中心为环面、所有好素数，结合 P082 的野提升及 P088 的 Hecke 检测。
- [P094](P094-characteristic-two-microstalk.md) 特征二以三次变量和几何单值的非平凡分量补足微茎的 Euler 迹，限于局部计算。

- [P095](P095-cyclic-elliptic-lifts.md) 全部椭圆延拓按中央扭及共轭的带权计数，权为实际中央化群阶乘有效自扭群阶。一般图亦有标架版本。
- [P096](P096-saturated-local-tower.md) 任意野像下可使塔中每步都容纳全部椭圆延拓，含循环次数被 \(p\) 整除的情形。
- [P097](P097-cyclic-reciprocal-identity.md) 若扭椭圆空间、泛读数及普通下界得到验证，则由倒数和同时迫各行范数取等，给出纯 Weil 超尖的计数入口。这条是条件性线性代数命题。

- [P098](P098-cyclic-twisted-characters.md) 任意野循环扩张的扭字符局部可积性、扭 Jacquet 下降和逆推消失。
- [P099](P099-cyclic-twisted-euler.md) 楼分辨上的域实施者和扭椭圆 Euler 等式，允许 \(p\mid d\)。
- [P100](P100-norm-elliptic-isometry.md) 范数轨上扭椭圆内积等于全部有效中央扭的普通内积和，适用一般准分裂图及诱导中心模板。
- [P101](P101-induced-centres-all-graphs.md) 同时具诱导中心和诱导交换商的单连导群模板，含 \(D_4\) 全图。
- [P102](P102-full-image-other-generic.md) 分裂模板全域化超尖时使除目标外每处的实际表均单一且泛。故全局正稳定行在 P093 范围有泛读数一。
- [P103](P103-all-degree-local-cyclic-comparison.md) 分裂模板任意特征任意循环次数的实际扭虚行，逐个可达正则类匹配且保泛读数。
- [P104](P104-fixed-generic-member.md) 全局泛一给局部椭圆标记内一份固定于所有可用中央自扭的泛件。
- [P105](P105-twisted-vanishing-without-minimality.md) 无须最小性，实际超尖母的中心在限制头中央化群上只要有非零权即无扭椭圆贡献。
- **[P106](P106-wild-supercuspidal-obstructions.md)** 分裂任意中心、任意 \(p,q\)，有界实际超尖标记伴随像有限，惯性中央化群无根。若惯性各子像的中央化群分量作用均为内，例如循环惯性，则实际超尖必椭圆。此时任一有界头的实际支撑最小。

- [P107](P107-good-prime-inertia-components.md) 好素数下有限 \(p\) 群在单连对偶中的中央化群由单位分量和整体中心生成，导群仍单连。再加驯商后整惯性中央化群分量模中心交换。
- [P108](P108-tame-elliptic-directed-edge.md) 分裂好素数驯椭圆头的局部直接转移，允许真低中心不连通。
- [P109](P109-one-tame-place-mass.md) 弱类严格唯一且一处驯椭圆，其余处只测泛维数时，辅助处整包重数和是 \(|A/B|\)。其余处允许任意野和单值。
- **[P110](P110-wild-generic-column-rank.md)** 局部泛唯一后，所有野椭圆头的中性谱作用列满秩，泛作用块必有 \(\rho^\vee*g=\pi_\rho[0]\) 且互异。由此覆盖 P097 的范数下界，未预设一般 R241。

- [P111](P111-neutral-Levi-equivariance.md) 上层最小 Levi 的中性谱矩阵等变性，给出实际输送算子。
- [P112](P112-abelian-operator-model.md) 分量模中心交换时，以泛归一化消去标准交织算子乘子的共同标量。
- [P113](P113-twisted-Ext-Fourier.md) 实际扭椭圆 Ext 配对是有限群上带权 Fourier 内积。
- [P114](P114-Jacquet-elliptic-support.md) 逐个中间 Levi 检验扭 Jacquet 消失，推出其 Fourier 函数只支撑椭圆元。
- **[P115](P115-split-good-prime-wild-supercuspidals.md)** 分裂单连导群连通中心模板、任意好素数、任意野有界纯 Weil 头，实际超尖当且仅当椭圆，得唯一泛件、所有支撑最小和椭圆精确数及稳定线。
- **[P116](P116-split-all-centres-inner-elliptic.md)** 分裂任意中心上同样有纯 Weil 支撑和泛唯一。任一实际内型在椭圆纯 Weil 头上有稳定正行与精确平方和，有基本升时可逐项标号。

- [P117](P117-all-bounded-intertwiners.md) 用 P105、P116 给 R219–221 所需实际输入，得好素数分裂任意中心全部有界纯 Weil 头精确件数、维数行。
- [P118](P118-wild-bounded-directed-rows.md) 中心为环面的分裂群好素数全部有界头上的分裂直接内窥有序行和混合稳定空间。
- [P119](P119-nonsmooth-bounded-stability.md) 非光滑中心下从整限制和低群椭圆类 Fourier 投影降有界稳定性，不把指数无限子群当成开群。
- **[P120](P120-inner-pure-minimal-support.md)** 由内型向分裂端反向全域化，得分裂群所有实际内型任意野有界超尖必椭圆以及最小支撑。

- [P121](P121-WD-fixed-generic.md) 泛标准模与 Plancherel 外根净极阶，给每份椭圆完整参数一份自扭固定的泛离散件。
- [P122](P122-WD-cyclic-weak-Jacquet.md) 完整温参数的循环比较。在椭圆标记上上端的扭弱 Jacquet 全零。
- [P123](P123-WD-noncentral-bound.md) 只假设真低椭圆包已知，给当前完整椭圆标记非中央内窥行及 Bessel 下界。
- [P124](P124-WD-integral-Euler-matrices.md) 泛坐标投影取等和单侧整数 Euler 矩阵足以推出全部件数及标号。
- [P125](P125-restricted-ordinary-comparison.md) 普通比较只留若干椭圆位置，可以容许其中一处稳定空间未知。
- [P126](P126-tame-probe-third-moment.md) 通过两个和三个辅助驯点的矩阵恒等式，从普通重数恢复相容的类置换。
- [P127](P127-WD-Euler-frequencies.md) 先消去未知平凡频率的 Euler 比较，给实际整矩阵的特征值公式，单位方向单用满导全域化。
- [P128](P128-WD-projective-transport.md) 用开轨的等变解消和 Ext 上的交错行列式从 Euler 重数一恢复射影乘子。
- [P129](P129-WD-nonabelian-model.md) 上域已知椭圆离散支撑时构造任意分量群上的真实诱导和域作用。

- [P130](P130-WD-twisted-Ext-and-weak-Jacquet.md) 大小不受限的非交换分量群上扭 Euler 配对和弱 Jacquet 的方向读数。
- [P131](P131-unipotent-discrete-saturation.md) 用 Solleveld 未歧幺幂对应的固定中央字离散总数作为上界，比较逐头下界。从未预设与 FS 逐件相同。
- **[P132](P132-split-WD-good-prime-elliptic.md)** 分裂模板在任意好素数下，任意野惯性与任意 Deligne 轴的完整温头，得平方可积椭圆判据、椭圆精确标号及一般温表支撑。
- [P133](P133-split-WD-stable-rows.md) 分裂物理中心为环面时，给全部温表普通件数、正整行、平方和、一般分裂有序基和混合稳定直和。
- **[P134](P134-WD-arbitrary-centre-inner-inverse.md)** 分裂任意中心好素数下 O024 的温稳定线结论，及每个实际内型的平方可积椭圆判据。

- [P135](P135-quasisplit-congruence-Whittaker.md) 给准分裂诱导中心、一般野外图和循环扩张的带字同余投影正则模。用绝对高度分次及紧子群上的有限 Fourier 拼接，覆盖非约相对根与特征二。
- [P136](P136-outer-Cartan-flags.md) 用所有移动特殊点的截断球交，证明各简单轨深度只差有界、近墙误差指数小。没有要求 \(\theta\) 固定特殊点。
- [P137](P137-outer-leading-uniqueness.md) 把远墙求和按图轨做拟多项式，靠精确截断和余切单射得一般图的循环扭主项密度唯一。
- [P138](P138-outer-cyclic-generic-test.md) 与整主系共用 P135 的固定点因子，推出一般外图、任意野循环及其交叉处逐轨匹配并读取 Whittaker 迹的正则测试。这里处理循环范数，不假定一般真内窥边的测试自然匹配。

- [P139](P139-outer-central-degree-lattice.md) 用上方中心满次数格的余不变展开扭迹。图对分裂中心秩的改变给 \(\prod d/|O|\) 格指数，恰等于保限制参数的实际中央扭数。
- [P140](P140-outer-full-generic.md) 在准分裂诱导中心模板的几何满导、带 Coxeter 点的严格头上，沿可解拆图塔降下指定 \(S\) 泛一，\(S\) 外球。好素数界只来自 P093 的分裂塔顶。
- [P141](P141-outer-positive-weak-Jacquet.md) 将 P122 的全部比较推广到可解图、任意野及任意 Deligne 轴，包括全测试稳定正行、泛一、扭弱 Jacquet 消失和非椭圆离散项的非零性。额外坏点用正则紧环面 Bernstein 分量。
- [P142](P142-large-residual-globalization.md) 在大剩余商上同时规定任意有限椭圆局部头及辅助 Coxeter 头，用基变清去额外分歧，保证导 Lie 模不动部消失。
- [P143](P143-full-image-prescribed-lifts.md) 用原 R192–193 的系数特征曲线输入，通过直接带局部框的形变环得到完整指定局部限制的几何满导提升。此处 \(r\) 可独立增大。
- [P144](P144-outer-all-tempered-generic-existence.md) 由 P140 和 P142–3 推出任意可解图好素数和任意 \(\ell\) 下每份完整温参数至少有一份指定泛件，椭圆则此件离散。此条不保证所有自扭固定一份泛件。

- [P145](P145-unitary-selftwist-wall.md) 外酉偶数阶消图循环的非平凡自扭由一份奇维块的行列式和真实零墙强制，任意离散件、任意轴及特征。
- [P146](P146-wall-transport-central-completions.md) 两份诱导中心补全在共同伴随群上取纤维积，搬运极大 Levi 零墙和精确的实施者中央字。
- [P147](P147-even-selftwists-D.md) \(D\) 型向量表示核内的全部自扭在每份实际离散件上固定。二次图消去时若循环次数含四因子，偶数秩也可能出现向量表示上非平凡的自扭。

- [P148](P148-large-orthogonal-detector.md) 给外向量 \(D_n\) 头附加一份维数大于原总维的不可约正交块，落到分裂 \(\operatorname{GSpin}\)。向量负块在自旋覆核的交换差恰为二次图字，伴随 Hecke 特征值只重一。
- [P149](P149-vector-D-auxiliary-spherical.md) 偶奇秩统一的三坐标补全，拆图域惯性 Weyl 自由的主系唯一性和整限制球线。
- [P150](P150-orthogonal-ordered-readback.md) 双图有序边可反读有取向的椭圆稳定低行，非椭圆辅助主系用紧环面字独立性读非零。
- [P151](P151-joint-GSpin-globalization.md) 同时满导全域化保持两槽的共同乘子，严格高筛只留一份非中性资料。
- [P152](P152-vector-D-pure-generic-unique.md) 按 N049 的强正则几何及 P116 的分裂纯 Weil 输入反读，\(p\ne2\) 外向量 \(\operatorname{GSpin}\) 纯椭圆泛唯一。
- [P153](P153-outer-D-all-selftwists.md) 合用 P147 处理商字自扭，得二次外 \(D\) 模板纯 Weil 泛唯一和任意轴的一份全自扭固定泛坐标，含外 \(D_3=A_3\)。

**在这一步尚待处理的最早环节。** 好素数下，P152–153 给指定泛坐标，并不直接给外图的全部椭圆行。把 P132 搬到一般图时，仍须提供 P123 的真边整行及范数下界、P127 的逐频率整矩阵、P129–130 在变图上的模型和每步的周期自扭。坏素数最先需要的额外输入为 P140 的分裂满导泛一和相应分裂纯 Weil 表。特别外向量 \(D\) 的 \(p=2\) 不能由 P147 的自旋覆核计算单独消去这两项。

- [P154](P154-ordinary-outer-Whittaker.md) 真方向 Borel 环面的共同强正则管，两群同步读取泛维数。原本的中心光滑要求由 P160 去掉。
- [P155](P155-partial-diagonal-tensor.md) 只投一个方向的三处张量判据，无须先知道全域非满导高头的泛总数。
- [P156](P156-true-elliptic-low-rows.md) 较少根归纳下低群的归一稳定行与高端椭圆正交。
- [P157](P157-outer-true-joint-probes.md) 三处同时未歧外图探针，含全试旋的三循环探针，控制严格高来源及低满导。
- [P158](P158-filtered-ordinary-tensor.md) 投第一处的一簇有理页频率，只留下满导低端的有序行。
- [P159](P159-outer-ordinary-Euler-tensor.md) 同一严格普通迹由 S056 得 Euler 矩阵对角式。
- [P160](P160-nonsmooth-Whittaker-restriction.md) 非光滑低中心上取小群投影、大群搬运来校准普通迹，限制平方和用 N005，无须假设开中心或有限指数。
- [P161](P161-all-outer-elliptic-true-columns.md) P154–160 给任一完整椭圆头上的全部真方向普通列，非中央范数下界及逐谱 Euler 式。依赖所需分裂 (92.1)、较少根归纳和 S054–056。
- [P162](P162-outer-Euler-centre-products.md) 单槽的中性标号在乘积、限制标量及不同诱导中心间相容，由共同群的双重直积分解避免一般分歧字的几何扭转。

- [P163](P163-semi-linear-outer-multipliers.md) 在域及根图同时搬运时，按真正 Weil 余圈等式和中心不动部得到相干射影乘子。
- [P164](P164-changing-graph-cyclic-model.md) 上下域图不同的实际幺正交织、带权扭 Euler 配对及弱 Jacquet 频率消失。
- [P165](P165-one-step-outer-discrete.md) 一步循环限制下降的离散判据与椭圆整表，输入分裂 (92.1)、较少根表、上域表、有效自扭固定的泛件及形式周期。
- [P166](P166-split-discrete-from-generic-all-p.md) 接入 N145 和 P083、N141，分裂全经典型含 \(p=2\)、\(G_2\) 含 \(p=3\) 的完整离散表。绕开 P107 的好素数分量群检验。
- [P167](P167-unitary-quadratic-saturation.md) 外酉群直接用二次定义域，成对交换给不动向量，逐块反演使全部形式周期自动成立。
- [P168](P168-outer-D-triality-E6-discrete.md) 二次外 \(D\)、真试旋及外 \(E_6\) 的完整椭圆地方表和非椭圆温件的诱导穷尽。前两类含任意野分歧与特征二三，外 \(E_6\) 坏素数只待相应分裂 (92.1)。依赖本目录 N145、S054–056、N049 及列明原链输入。

- [P169](P169-outer-tempered-count.md) 任意图模板的全部完整温头，给普通件数、正整诱导行、逐件支撑及泛唯一。
- [P170](P170-elliptic-low-high-tempered.md) 低资料和低头椭圆时用两处驯椭圆投影取有序列，高头可非椭圆。
- [P171](P171-template-tempered-ordered-columns.md) 模板所有温头的有序列基及强正则有限混合稳定性。
- [P172](P172-centre-tempered-restriction.md) 任意中心的普通温表、参数最小母支撑、整限制及平方和，允许非光滑中心。
- [P173](P173-arbitrary-centre-mixed-stability.md) 一般中心、任意图 O024 混合稳定直和及真正固定的方向上的有序转移，依赖 P166–168 的局部分裂输入。

- [P174](P174-regular-frame-positivity.md) 在未取得普通谱转移前用强正则有理框比较准裂正性、内型零项与相位。
- [P175](P175-elliptic-torus-maximal-graph.md) 椭圆环面边在最大仿射图上唯一交换差方向，任意 \(p\) 得准裂严格温支撑。
- [P176](P176-toral-column-any-centre.md) 用闭群整限制退到任意中心，推广到低端整份幺正主系。
- [P177](P177-replicated-inner-principal-auxiliary.md) 复制实际内荷，另留完整图主系点，以任意深满惯性区分球弱类中的严格头。
- [P178](P178-nonneutral-filtered-tensor.md) 在该点用主系转移取普通坐标，椭圆副本只留同低群满导主项。
- [P179](P179-actual-inner-tempered-transfer.md) 同框相位按全部副本相消，得 N053 所需任意实际内型和非平凡交换差首边的强正则温转移与严格支撑。
- [P180](P180-actual-all-graph-discrete.md) 任意图实际内型上实际温件平方可积当且仅当完整头椭圆，实际表非空当且仅当参数最小母相关。

- [P181](P181-all-centre-formal-degrees.md) 移动 Iwahori 在同一层读全表形式度，按紧商概率处理不开的中心限制。
- [P182](P182-whittaker-one-way-divisor.md) 由全域泛实现与三阶酉群的局部计算确定单向 Whittaker 除子。
- [P183](P183-all-diagrams-extreme-Jacquet.md) 完整 Deligne 头的极端 Jacquet 归一和泛次模。
- [P184](P184-stable-detection-plancherel.md) 超尖支撑按正权平均检出稳定温行，实际秩一 Plancherel 权与对偶根比较。
- [P185](P185-outer-stable-Jacquet.md) 全有理旗的稳定 Jacquet 公式，包括非约化根与非光滑中心。
- [P186](P186-ordinary-elliptic-density.md) 由 Solleveld 命题 2.9、实际交织与 P010 给任意局部域普通温迹密度、椭圆谱稠密与普通尖迹的有限表。
- [P187](P187-stable-elliptic-projection.md) 在椭圆 Hilbert 空间按有理页投影，得到稳定离散行的完备性与指定系数处单位核查。
- [P188](P188-actual-tempered-basis.md) 以椭圆伴随算子替代奇异光滑等分，任意外图及实际内型温列基、正交与件数。
- [P189](P189-steinberg-paired-mass.md) 用第二处逆内荷 Steinberg 和两次同群体积比恢复实际幺列的正号与形式度公式。

- [P190](P190-ordinary-Jacquet-separation.md) 真归诱和全真旗 Jacquet 核交零，证明 N073 迹分离无需预设增强。
- [P191](P191-real-Plancherel-walls.md) 完整除子、幺正相位及多倍根，给 N083 与 N118 的实际零墙。
- [P192](P192-actual-graded-corner.md) 在温标号之前同时构造实际实扭切片及所有中间母的嵌入。
- [P193](P193-split-D4-triality-absence.md) 分裂 PGSO8 中三维块加对偶加两份平凡的离散消失，归于该头及其母上的纯温返回式。
- [P194](P194-split-classical-direct-regular.md) 分裂经典正规补全及其各母的强正则端直接入口，避免引进任意附加自扭环面。

- [P195](P195-split-regular-integral-shortcut.md) 对固定分裂正规补全及其所有实际母，按几何卷 §98.3–11 以 \(Z_0=1\) 做满秩分量归纳，直接得逐严格预分离端，不先用 N102–106。
- [P196](P196-parameter-primes.md) 任意指定 \(\ell\) 参数整迹，核对几何卷 §60、定理 82.2 (DJ) 的原范围，以及外图切向、旧行和实际 Plancherel 顺序。
- [P197](P197-actual-primes.md) 按几何卷 §89–94、全迹卷 Y1–12 的具体构造及 N007–008、N087–096 补实际整迹的底特征处理。

- [P198](P198-residual-common-quotient.md) 单一剩余闭轨上所有算术提升在固定开核为 pro-\(\ell\)。用该核有限驯商直接替代 Q7.2–3，免 \(p\nmid|W|\) 及此处导子假设，兼得统一野核。
- [P199](P199-spherical-intertwiners-all-p.md) 核对全迹卷 Q1–9 的归一，直接补非光滑中心的闭拓扑嵌入。P195 的分裂正规补全 (101.1) 接定任意 \(p,\ell\ne p\)，用于 P193。

- [P200](P200-E8-one-node.md) 用单连 \(E_7\) 的秩三抛物障碍、圆分表及 63 对根模二，证明 \(E_8\) 单节点母四倍界，覆盖任意野性。
- [P201](P201-E8-two-nodes.md) 处理 \(E_8\) 双节点母的三维二元群例外，消去主卷第 13 章 \(p>7\)，范围为非平凡 Deligne 轴和真方向。
- [P202](P202-unimodular-Euler.md) 用真母的实际与有限扭群代数搬运对齐，接通原主卷 (9.15) 的幺模性，免把可逆整矩阵当作幺模。

- [P203](P203-deep-common-Whittaker.md)　全坏素数的共同深零点，逐根半阶界和不可分负旗的全域排除。
- [P204](P204-critical-principal-parts.md)　任意根系可动深相位的光滑图、奇点局部环和加权射影支撑方程。
- [P205](P205-parity-Cartan-drop.md)　把独立集上单根重数取奇数、其余多一，使临界主部相对零挠子的 Cartan 严格下降。

- [P206](P206-opposite-effective-defects.md)　反向 Iwasawa 给有效剩余除子，统一的不稳定性增长和真抛物分裂。
- [P207](P207-attractor-top-comparison.md)　权一相位的吸引集专化误差恒等式及最高次满射，负权侧无需孤立。

- [P208](P208-positive-principal-excess.md)　有限主字稳定子的分次给出额外正权维数，排除直接用全幂零锥满足 P207 的尝试。
- [P209](P209-affine-principal-unit.md)　不可分主旗与局部修改有界性，最高根一阶非零时的单位格子判据。

- [P210](P210-exceptional-positive-table.md)　全部例外坏素数的正主字稳定子、额外维数及最高根方向的精确计算。

- [P211](P211-rational-Levi-strata.md)　不可分主旗在真 Levi 中的分层估计。
- [P212](P212-triality-extension-fibres.md)　三次域拆分时已有椭圆延拓的严格唯一性，拆域弱类的两个可能取向。
- [P213](P213-triality-normal-form.md)　两取向不同必经 \(\mathrm{PGL}_3\) 三维射影正规形，对正维中央化同样成立。
- [P214](P214-triality-torus-orientation.md)　两取向的正维中央化谱，唯一可能非椭圆反取向来自准裂极小环面。
- [P215](P215-triality-finite-weights.md)　有限中央化上的交换差、严格纤维，权数不等时由三循环陪集的伴随迹分离。

- [P216](P216-diagonal-cubic-line-sums.md)　两个对角子域的条件性取向比较与辅助三次字的直线和，分出两种迹输入。
- [P217](P217-triality-plane-sums.md)　射影九元群的局部取向、三维辅助字空间与平面反演。
- [P218](P218-parahoric-generic-descent.md)　非正则 Frobenius 辅助处以抛物层自由模、细化 Hecke 投影把泛存在传回旧球层。
- [P219](P219-one-prime-torus-deformation.md)　指定 Frobenius 与旧处条件的单点有限环面变形。
- [P220](P220-triality-generic-deformation.md)　单取向存在与正权式推出正维或含正规九元群时的逐头子表总数。
- [P221](P221-triality-A6-local-orientations.md)　三维射影像的余下取向，有限单项及 \(A_6\) 的局部判别。
- [P222](P222-cyclic-local-head-filter.md)　规范温稳定行的域扭主伙伴及逐个上方地方完整头的投影。

- [P223](P223-cubic-domain-geometry.md)、[P224](P224-cubic-trivial-centralizer.md)、[P225](P225-cubic-coprime-cancellation.md) 给出三次域的几何归一、无伴随稳定子时的第一比较和互素带核项的逐轨消去。
- [P226](P226-cubic-Levi-absence.md)、[P227](P227-permuted-centre-LL.md)、[P228](P228-cubic-Eisenstein-generic-value.md)、[P229](P229-cubic-order-three-and-positivity.md) 分类三次图拆域的正维中央化，计算中心置换、连续谱泛值和三阶带核项。
- [P230](P230-cubic-triality-arithmetic-all-p.md) 汇合分裂经典链、两取向变形、低群和非椭圆误差夹逼，给出任意底特征三次试旋的 (51.2) 内部相对定理。奇异点降球还可用 N196。

- [P231](P231-sextic-first-edge.md)、[P232](P232-arithmetic-triality-component-groups.md)、[P233](P233-sextic-implementer-count.md) 处理六次试旋的二次域首边、全域中央化群及实施者，有限表须含 \(C_2^3\)。
- [P234](P234-sextic-finite-comparison.md)、[P235](P235-cubic-strict-generic-and-Eisenstein.md) 核对带核低项的泛极限，把 P230 接至 N189，得三次试旋逐严格逐处泛一以及正维环面时的离散泛迹消失。
- [P236](P236-sextic-nonelliptic-low-terms.md)、[P237](P237-sextic-positive-implementers.md)、[P238](P238-sextic-quadratic-comparison.md) 消去 A1 低群非椭圆真母，计算两种中央选择、全部正维返回和六次试旋的总差式。尚欠上端负号、下端非椭圆泛数及不同延拓间分离。

- [P239](P239-visible-components-lower.md) 给出地方可见的整体分量所强制的泛下界。
- [P240](P240-sextic-neutral-terminal.md)、[P241](P241-sextic-extra-constant-quadratic.md)、[P242](P242-sextic-dense-A1-four.md)、[P243](P243-sextic-independent-summary.md) 将六次试旋独立方法的中性预分离条件化为四个 A1 射影槽同时稠密时的下界；其它终端有泛一。此路线暂停，仍可由 N177–178 并行的高群方法替代。

- [P244](P244-specialization-transpose.md) 以 \(!\) 对角和紧支配对定义转置 \(R\)，从 \(SR_D=P\) 与 \(\operatorname{Loc}(\mathcal R)=1\) 推出 \(UR=1\)。结合的同构 \(B^{\otimes2}\to B\) 不需幺，故 N145 的线界可绕过 N142–143 的保紧和 Verdier 商。保留 GR 普通对角及迹比较输入。

- [P245](P245-integral-Vinberg-diagonal.md)、[P246](P246-disc-formal-comparison.md)、[P247](P247-affine-attracting-chart.md)、[P248](P248-diagonal-specialization.md) 对 P244 所需 \(!\) 对角专化给出任意特征、任意中心的独立证明。由整 Vinberg 大胞腔、共同圆盘变形、规范除子标架和零截面消失，直接把未分裂退化对象换成形式局部同构的 Levi 分裂对象。

- [P249](P249-rotation-central-sign.md) 参照 Liu 第 99–102 页对 P244 的范畴核验逐球旋转，补正 Satake 交换的中心符号。任意中心时先由次数分解从 Xue 格商恢复全丛。采用未修正的线性化也只差 \((2\rho)(-1)^{\deg}\) 的参数重标。

- [P250](P250-spherical-upper-review.md) 汇总 N145 的独立上界核验与 N206 (206.1) 接口，含任意中心、几何可约、无界复形和任意 \(\ell\ne p\)。主要新步骤 P244–249。

- [P251](P251-constant-twisted-upper.md) 将球上界推进到任意常数域钉扎外扭及任意中心，含 \(p\mid\operatorname{ord}\theta\)。用全部好点球方程、伴随平凡重数和不变理想排除非闭轨，不用扭单处有限定理。

- [P252](P252-framed-values-and-central-transfer.md) 核查 N204 和 N206 §一的全框非零值、严格转置及有限非光滑中心的传递，明确中央格与有限交换投影。
- [P253](P253-liu-ten-positions-and-E8-origin.md) 核查 N205 的十个刘文位置。补 F₄/2 页码，E₈/2 用正轨幂坐标省去最小抛物类型并复证单轨截断正合性。接受列明的 Liu 几何中间结论。

- [P254](P254-classical-generic-scope.md) 原文逐条核查 P083 的半单经典下界，给 A 型详细取字与 C 型有不变量分支的严格性。
- [P255](P255-equivariant-arcs-and-constant-diagrams.md) 由等变弧直接得正约化和指定环面丛，再作常数图逐根轨 Fourier 展开。
- [P256](P256-constant-graph-generic-very-good.md) 在 Liu 9.1 几何中间结论下给 P093 另一通路及常数钉扎准分裂单连群的奇非常好特征逐严格泛下界，允许图阶和 Weyl 阶被底特征整除。

- [P257](P257-G2-three-and-wild-scope.md) 补 \(G_2/3\) 独立读取 Liu 8.2 的泛下界，核验 N141 的整系数、P082 的非交换野像量词。

- [P258](P258-regular-embedding-full-generic.md) 固定一个正规提升后逐严格尖空间满射。只以有限处张量取带字商，从 N206 的环面中心结论得全部分裂中心、每个有理非退化字的泛一。

- [P259](P259-simultaneous-spherical-generic.md) 只用全域泛下界及地方未歧结论，通过偶阶微分与正规提升后局部扭，恢复指定严格标记在所有未歧位的球线。

- [P260](P260-unipotent-endpoint-scope.md) 核查 N206 原卷第六章与 D7–D9 的小特征接口，有限群只须幺元系列，区分两次塔与换系数量词。

- [P261](P261-finite-spherical-cusp-kernels.md) 用 N014 (14.8) 的固定支撑界和单球矩阵的有限下降计算全尖点，补 N221 (221.2) 及模素数维数跳跃。

- [P262](P262-arithmetic-companions-and-coefficients.md) 逐严格 Galois 类的系数变换可兼容外图和野惯性。分裂幺幂端点只另需传回整份弱类的 Steinberg 型总维数。

- [P263](P263-integral-retraction-at-tower.md) R187、R190 的剩余排除只在原曲线上做，给出塔顶目标同余块整回缩和全部模尖点的提升 (263.3)，无需辅助层或变曲线统一分母。

- [P264](P264-fixed-lifts-and-intersection.md) 核对 R189–193 及原书 (6.5)–(6.8) 的固定提升、共同方程与交数。有限像输入只用于大系数特征，取剩余中央化群平均在逐元不动数之后。

- [P265](P265-calibration-with-wild-different.md) 复核 P068–069 的深同余正则模。超尖诱导的正性只需紧群平均，野循环固定点的不同理想因子由 Tate 核抵消。

- [P266](P266-uniform-twisted-trace-error.md) 对 P070–072 的有限链和正则余切积分复算，得到普通及可分循环扭迹的误差界 \(O((1+m)^r q^{-m/8})\)，常数对固定有限表统一。

- [P267](P267-coprime-secondary-character.md) 第二中心有理代数字在核上为 \(n\) 次幂。若 \((n,d)=1\)，全域扭字直接把低伙伴还原为普通拉回，逐项稳定和相等。

- [P268](P268-partial-prime-cyclic-descent.md) 证明统一下降式 (268.1)。只需 \(d\) 含 \(e_K\) 在所见素数上的完整幂次，保留低项按有限群中互素两部分的唯一分解合计恰为一。

- [P269](P269-centralizer-exponents-and-prime-towers.md) 由仿射室顶点算各型 \(e_K\)，给单素幂次数 \(d_r=r^{\max(1,v_r(e_K))}\) 的保像可解惯性塔，逐条核对 P076 在 \(r=p\) 的拓扑和局部实现。

- [P270](P270-one-strict-lift-per-node.md) 用 Hu I 乘字和正常像拉回证明分裂任意导群的中性纤维公式 (270.2)、伴随平均 (270.5)。每个低标记只取一个与层无关的严格提升，不需无穷提升表换极限。

- [P271](P271-variable-level-trace-control.md) 每个测试层先平均后球筛最后平移，给普通、扭迹统一误差及 (271.2) 的逐层相等。变动提升的个数精确抵消。

- [P272](P272-all-p-wild-descent-summary.md) 可替换 N206 §三 的整理证明。以 \(U,W\) 及所列局部、几何输入为条件，先全部分裂根系幺幂端点，再按根数及单素幂扩张下降到任意野分歧和给定系数。

- [P273](P273-arithmetic-ideal-audit.md) 复核 N227。AGKRRV I 定理 24.1.4 的全局截面正合性给余分量单位理想，省去中心格平坦性。GLR 的 Levi 限制直接排除同一几何分支其他点的幂零方向。
- [P274](P274-balanced-graph-audit.md) 复核 N225。按输入在前的核约定，条分解、图核、实施 \(\sigma s\to s\) 三者相容，保留 \(\Gamma_!\)。
- [P275](P275-kernel-normalization-audit.md) 补足 N226 余评价的规范选择。核到函子全忠实后，按 \(\mathrm{Loc}(\mathcal R)=\mathbf1\) 规范化三角箭头，双投影的循环恰是原交换。
- [P276](P276-frobenius-sign-audit.md) 用有界 Hecke 叠的相对 Frobenius 核对偏 Frobenius、V. Lafforgue 第 3、6 章的次序及中心符号。兼核 Xue 格商和 \(\mathbf G_m\) 右平移。仍以上游 N223–224 为输入。

- [P277](P277-two-sided-spectral-retraction.md) 用原始核和反序核构造两个谱范畴 \(C^\pm\)。只需 \(A,A^\vee\) 的配对，消去单核 Chevalley 同构的全套反序选择。
- [P278](P278-ordered-Hecke-specialization.md) 用 HS 定理 1.7 的赋值环 ULA 延拓和 1.10 的相对 perverse 层全忠实，补足有序卷积与腿融合约束。
- [P279](P279-integral-diagonal-audit.md) 核 N224 的混合特征 Cartan、圆盘平坦胶合、有界图收缩和普通对角专化。
- [P280](P280-spherical-upper-audit.md) 汇总 N223–227 的独立复核。在所列原范围几何输入下得 N206 §二 全 \(p\) 完整弱类球上界 \(U\)，未据此认定全套严格算子相同。

- [P281](P281-sextic-dense-strict.md) 证明 P243 剩下的四槽稠密弱表本身严格唯一，引入 N178 的三次迹即可排除原零和零解。
- [P282](P282-triality-central-all-ell.md) 在任意指定 \(\ell\ne p\) 的高阶预分离惯性下，三次、六次试旋同时只有中央扭同伴，正则点可兼顾全部自扭补全。
- [P283](P283-triality-ordinary-bootstrap.md) 先用 (178.5) 和二群轨得预分离逐严格泛一，再开 N107、N189，最后回收任意试旋弱表。可避 O014–016 和该槽的 S068 包含归纳，保留 N177 的分裂高槽和两份整构造。
- [P284](P284-saturated-central-ordinary.md) 辨明 \(B_\nu\) 的上方补全、稳定子加权与有效严格类数的先后，精确处理检测频率切换。
- [P285](P285-integral-return-order.md) 检验固定剩余核、逐层和逐轮有限性、消新增分歧及两次插值的次序。

- [P286](P286-single-diamond-audit.md) 核实 N185 的整模和 S073 闭群包含归纳，固定旧表与变层分开。 [P287](P287-regular-disk-coefficients.md) 说明 N187 未标定系数在有限插值表和不同荷上共用，局部计算不反用 N179。 [P288](P288-real-walls-and-stabilizers.md) 补实际实根判据及中间母的有限群比较。 [P289](P289-ordinary-to-local-audit.md) 汇总 P281–288 复核的精确范围和保留输入。

- [P290](P290-preserving-global-class.md)–[P291](P291-pairing-and-Shapiro.md) 保持完整全域内型的辅助整格、刚性配对与普通环面逐轨比较。
- [P292](P292-quasisplit-Shapiro-factors.md)–[P293](P293-Shapiro-two-axis-Euler.md) 准裂转移、双轴返回、逆迹及正规片 Euler 乘法。
- [P294](P294-local-character-and-Morse.md)–[P295](P295-Shapiro-checkpoint.md) 全体实施元的地方相位角色、Morse 模及常数分支。N238–240 核查结论见 P295。

- [P296](P296-orthogonal-odd-blocks.md)–[P297](P297-finite-globalization-and-purity.md) 正交互异奇块的迷向线公式，有限商延拓及不借 Arthur 轴的辅助全域纯性。
- [P298](P298-comparison-and-calibration.md)–[P299](P299-diagram-and-real-slice.md) Tits 升、剪切、共同温定标、纯图指数二换群及实管中心单位。
- [P300](P300-low-label-cross-products.md)–[P301](P301-double-axis-monodromy-signs.md) 逐低件支撑与交叉乘法，局部单值及相对全域符号。[P302](P302-E6-comparison-audit.md) 汇总外 \(E_6\) 正交母核查与有限根计算。

- [P303](P303-unit-propagation-by-completion.md) 以局部环完备化传播伴随单位，含不保紧时的反例。[P304](P304-nonsmooth-center-diagonal-check.md) 核非光滑中心对角并以整幂覆盖再验边界。
- [P305](P305-faithful-diagram-and-lisse.md) 用循环辅助群使常数作用在根图上忠实，处理中心独立作用。[P306](P306-twisted-Weil-rotation-audit.md) 按 Xue (1.9) 及 (306.1) 比对全 Weil 旋转。[P307](P307-twisted-spherical-bound-check.md) 核 N243–252 余项及下界范围。

- [P308](P308-spherical-fibre-actual-operators.md)–[P309](P309-finite-L2-ray-criterion.md) 从紧支点函数的实际矩阵重构离散等型，含球商的平方可积判别。
- [P310](P310-neutral-matrix-twist.md) 带框诱导环面与中性几何腿的全矩阵乘字。[P311](P311-neutral-corner-and-balanced-legs.md) 绝对中央权平衡与中性角的满性，核 N107 所需 S081 (281) 的范围。

P008、P010 中楼的 Euler 测试和固定中央字扩张在原 R244、R245 已有分裂模板版本。P009 的 Jacquet 投射类证明绕开原 R244 对 R233 温迹密度的依赖，P010 给出任意特征实际椭圆积分等式。

## 尚未消去的输入

P166–173 在列明的内部前提下给出任意中心及外图的 O024，底特征要求归约到有关分裂槽的 (92.1)。P174–180 用同一输入进一步给出 N053 §一 的前两项和实际内型最小支撑。P181–189 给出稳定 Jacquet、实际幺列及 O046 的全图版本，均未使用 O040 的非退化型与 O045 的奇异等分。此处早期所留分裂例外坏素数泛一现由 N204–206 及 P252–272、P280 的条件链处理。N051 (51.2) 在非满导头的用量和外图回接，按后续各型稿件及 N222 当前依赖审计分别核对。本系列的核验只对所列引理和输入负责，不能将这些结果单独当成一般重数公式的完整独立复核。
