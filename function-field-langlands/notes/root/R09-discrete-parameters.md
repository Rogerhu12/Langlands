# R09　离散谱的代数性、严格 Arthur 增强和坏处相容性

本稿统一说明在分裂半单群任意有限层，哪些参数结论可从前几稿得到。代数性只依赖 R03–05 的解析比较及球谱假设。严格增强还用 R06–08 和 SG01–03 的几何输入。结果不以完整重数公式为假设。

## 1　一个有理的代数商

固定好点 \(x\)，写 \(Q=q_x\)，\(p:T\to T/W\)，\(\mathcal H\) 为 Iwahori 代数，\(R=\mathbb C[T]^W\)，\(\epsilon\) 为超特殊投影。对任意幂零轨道 \(\mathcal O\)，记
\[
 Z_{\mathcal O}=p(\mathcal D_{\mathcal O}),\qquad
 \mathcal K_{\mathcal O}=\{r\in\epsilon\mathcal H:
                    r\mathcal H\epsilon\subset I(Z_{\mathcal O})\epsilon\},\qquad
 M_{\mathcal O}=C/\mathcal K_{\mathcal O}C_I .
                                                                                \tag{9.1}
\]
这里 \(\mathcal D_{\mathcal O}\) 为 R03 引理 1 中的闭集。所有模型在 \(\overline{\mathbb Q}\) 上有定义。事实上选择分裂钉扎，幂零轨道由加权 Dynkin 图给出，其根坐标支撑条件为代数条件。Hecke 代数及作用只用卷积、有限和与 \(\sqrt Q\)。球角模对中心有限，(9.1) 的核可在有限个生成元上检验，故与域扩张相容。\(C_I\) 无需对 \(R\) 有限，\(M_{\mathcal O}\) 对 \(R\) 有限已由 \(C\) 的有限性得到。

**引理 1。** \(Z_{\mathcal O}=\overline{B_{\mathcal O}}^{\rm Zar}\)。

已知包含 \(B_{\mathcal O}\) 及闭性。反过来，若 \(e\in\mathcal O\) 且 \(\operatorname{Ad}(t)e=Qe\)，其中 \(t\) 半单，则可选相容三元组使 \(t=h(\sqrt Q)c\) 且 \(c\) 中央化三元组。具体地，\(t\) 的共轭和升、降元的反向缩放复合后作用于给定升元的三元组簇。该簇为 \(Z_L(e)\) 的幺根群的主齐性空间。\(t\) 生成的对角化群在升元直线上的字符给出所需缩放。约化群在幺根群值的一阶代数上同调平凡，由中心列和取不变量正合可知，故有固定点。此亦为通常的相容三元组定理。\(c\) 所在的三元组中央化子为复约化群，其极大紧子群在每一分支 Zariski 稠密。将 \(c\) 送到 \([h(\sqrt Q)c]\) 的代数映射给出所需包含。

**引理 2。** 对每个 \(t\in B_{\mathcal O}\)，
\[
              \widehat{M_{\mathcal O}}_t\simeq\widehat{A_{\mathcal O}}_t .         \tag{9.2}
\]
一向由 R07 式 (7.4) 的球模测试。它只用 R03 的直积分论证。另一向则对每个有序点 \(a\notin\mathcal D_{\mathcal O}\) 取 R03 引理 2 的 Laurent 多项式 \(P_a\)。由 R05 式 (5.6) 及广义权空间的维数界，在所有中心值属于 \(B_{\mathcal O}\) 的球简单模上 \(P_a^{|W|}\) 为零。所以对任意 \(h,h'\in\mathcal H\)，
\(\epsilon h P_a^{|W|}h'\epsilon\) 在 \(B_{\mathcal O}\) 上为零，按引理 1 在 \(Z_{\mathcal O}\) 上为零。故 \(\epsilon h P_a^{|W|}\in\mathcal K_{\mathcal O}\)。这是右 \(\mathcal H\)-子模，完成后可在 \(a\) 分支乘逆，得 \(\epsilon\widehat{\mathcal H}p_a\subseteq\widehat{\mathcal K_{\mathcal O}}\)。用 R04 的负权像等式即得 (9.2)。

**推论 3。** 实际离散谱中每个好处的 Satake 类都在 \(\overline{\mathbb Q}\) 上有定义。这里包括剩余谱。

事实上，若 \(t\) 为实际离散谱点，R03 定理 A 和 (9.2) 给完成后的非零 \(\mathfrak m_t\)-零化子，平坦性将它取回 \(M_{\mathcal O}\)。于是 \(\mathfrak m_t\in\operatorname{Ass}_R M_{\mathcal O}\)。该集合有限且被 \(\operatorname{Aut}(\mathbb C/\overline{\mathbb Q})\) 保持，所以每个这样点都是代数点。更准确地，固定 \(K,x\)，全部该处球值的集合为
\[
           \bigcup_{\mathcal O}\bigl(B_{\mathcal O}
                  \cap\{\text{属于 }\operatorname{Ass}_R M_{\mathcal O}
                                  \text{ 的闭点}\}\bigr).
\]
该表述不预言每个代数伴随素理想都落在幺正谱上。也未假定任意域自同构保持复绝对值。

**推论 4。** 固定层的整个离散谱作为该层 Hecke 模有一个数域模型。可取同一数域使所有好点的联合球特征都取值于其中。

固定一个 \(x\)。\(R\)、卷积和 (9.1) 的核只须一个数域，选取有限生成元即可。把推论 3 中有限多个 \(t\) 的坐标加入。各 \(M_{\mathcal O}[\mathfrak m_t]\) 在此数域上都有定义，同时保留 \(x\) 外的全部 Hecke 作用。(9.2)、R03 定理 A 及完备化保持零化子，给实际离散空间与这些有限维模之和的 Hecke 同构。\(x\) 处球代数本身也被保留。交换好点代数的像有限维，取其有限个生成元及分裂域就足够对角化。任意坏处作用也在同一个数域模型上。由此不推出谱投影在紧支撑基下逐项有理。

另取一个素数 \(\ell\ne p\)。若固定上述 \(x\) 后，所有 \(t\) 在某个忠实表示上的特征值均为 \(\ell\)-进单位，则任一配套的 Xue 参数可延拓为算术基本群参数。理由是几何像紧且一个正次数 Frobenius 的所有正负幂有界，它们生成的次数子群指数有限，见 R06 §2。推论 3 表明固定层只需排除有限多个 \(\ell\) 就有此结论。选用一般 \(\ell\) 时，Weil 版本仍然适用。

## 2　联合谱点的严格增强

取 \(U\) 上全部好点球特征 \(\chi\)，假定在 Hilbert 联合谱上，写 \(\mathcal O=\mathcal O_\chi\)。有
\[
                        \mathscr T_\chi\ne0 .                                    \tag{9.3}
\]
事实上若右侧在 R07 的比较中为零，有限模 \(A_{\mathcal O}\) 的局部化也为零。因此有一个好点多项式在 \(\chi\) 非零但杀掉 \(A_{\mathcal O}\)。R03 给其在相应 Hilbert 子空间中稠密，由有界性该多项式也杀掉此子空间。由于 \(B_{\mathcal O}\) 在整个单点谱中开闭，\(\chi\) 属于该子空间的联合谱，矛盾。

按 SG01–03 保留全部 \(L\) 矩阵的元组不变量。开轨商上的作用是从紧支撑空腿作用传下的。具体地，升元与所有旁观腿矩阵通勤，故有限标签上的每一个元组不变量保持自然开限制的核。中心中性的正则腿足以承载这些算子，因为计算完整矩阵条目时保留 \(V\boxtimes W\) 中第一腿的独立 Weil 作用，而 \(V\otimes W\) 可以在对角中心上平凡。见 SG01 命题 6。也可由 Xue 的空腿 Hecke 等变性和 (9.1) 的右模描述直接验证下降，所需加深 \(x\) 层时取原 Weil 元组在删去 \(x\) 后的提升，层间比较保证球项上的作用不变。

固定 \(\mathscr T_\chi\) 中的一个非零严格局部因子 \(T_\nu\)。它对一个不动好点的完备局部代数有限。其模好点极大理想的商非零，且严格标签来自 [Xue 定理 3.6.7](https://arxiv.org/pdf/1811.09513)。记相应半单 Weil 参数为 \(\sigma_\nu\)。SG03 第一节开集的仿射性、取不变量正合和 Artin–Rees 连续性论证（R08 §2、3）不需要先知道增强。取该商中非零的截面，由有限子模和开集计算，必有一闭点给出
\[
       b:\Gamma\to L(k)\text{ 连续},\qquad
       b^{\rm ss}\sim\sigma_\nu,\qquad
       e\in\mathcal O,\qquad \operatorname{Ad}b(w)e=q^{\deg w}e .
\]
所有元组不变量在闭点为 \(\nu\)，这给出上式的整体半单化。此处单纯比较各个好点并不够。

共轭 \(e\) 至标准升元，按 R08 §1.1 先除去 \(Z_L(e)\) 的严格正权幺根群，再在三元组中央化子内半单化，给
\[
             \sigma_\nu(w)\sim\tau(w)\varphi(\operatorname{diag}
                                      (a^{\deg w},a^{-\deg w})).
\]
这里可用同一全局共轭元，\(a^2=q\)，且 \(\varphi\) 的轴为 \(\mathcal O\)。由于每个好点的优势实部都是 \(h/2\) 的优势代表，正交范数比较迫使 \(\tau\) 在所有好点纯权零。取 [GAE 命题 3.4](https://github.com/openai/math/blob/main/preprints/Global-Arthur-Enhancements-of-Cuspidal-Excursion-Parameters-October-5-2026/manuscript.pdf) 的同一相容三元组论证或 R08 的开轨唯一性，所得 \(\psi_\nu=(\tau,\varphi)\) 按整体 \(L\)-共轭唯一。此后可应用 R08 的全部结论。

特别地，若 \(\chi\) 为离散谱点，每个非零离散严格因子都给出同一轨道型的增强。这包括尖点和剩余部分。严格因子指经 R07 和原空腿作用传递的联合广义因子，尚未用本结论断言其自动椭圆。

## 3　每个地方的局部参数相容

固定一个实际离散不可约自守表示 \(\pi\) 和 \(\pi^K\) 重数空间内一个非零严格因子 \(\nu\)。则同一个 \(\psi_\nu\) 满足每个地方的等式
\[
       {\rm LL}_{\rm GLaf}^{\rm ss}(\pi_v)
              \ \sim\ \big(\sigma_\nu|_{W_{F_v}}\big)^{\rm ss}.                   \tag{9.4}
\]
左端是 Genestier–Lafforgue 的半单参数。各处按相同的 Satake 及几何 Frobenius 约定比较，必要时同步作中心符号校正。

在好处已有 Satake 相容。对坏点 \(v\)，取全等层，再按原层的平均幂等元返回。按 [Li-Huerta，定理 6.14、6.15 及 6.17](https://math.mit.edu/~sdlh/papers/gl_fs.pdf)，局部 excursion 经 Bernstein 中心的作用，和把同一元组嵌入全局后在整个紧支撑函数空间上的作用相等。这里直接使用的是算子方块。定理 6.15 的右下角是 \(C_c\) 的全局 Hecke 等变自同态。该文取中心格的版本也可同样使用。

坏处中心作用与所有试验点的层变换和商相容。全局元组不变量按上一节下降。因此这个算子等式逐项下降到 \(\mathscr T_\chi\)，再到 (7.1) 的零化子。其在 \(\pi^K\) 的等型上按局部中心特征作用为标量，而在非零严格因子上按 \(\nu\) 的值加幂零量作用。两者相等迫使该标量为 \(\nu\) 在局部元组上的值。对全部局部元组用半单参数判据，得 (9.4)。如要同时比较所有有限层，可在固定坏集内按层取直极限，原坏处的全部有限层算子都被保留。新增坏处时，空腿在原层上的作用按 Weil 群满射拉回，故同一原层等型的比较不变。

(9.4) 只给出局部半单相容。由它不能读出 WD 单值算子、局部增强、包的稳定性或全局符号。

## 4　弱等价类内的椭圆性与孤立性

把 \(w\mapsto q^{\deg w}\) 记为 \(\eta\)。令方括号表示相应一维表示在半单表示中的重数。置
\[
        \delta(\chi)=[\mathbf 1:\operatorname{Ad}\sigma_\nu]
                          -[\eta:\operatorname{Ad}\sigma_\nu].
\]
它只由几乎处处球值决定，由 R06 事实二对伴随表示可知。若
\(\mathfrak l=\bigoplus_{j\ge0}V_j\otimes\operatorname{Sym}^j\)
为 \(\psi_\nu\) 下的分解，则 \(V_j\) 都纯权零。奇数 \(j\) 对两项都没有贡献。正偶数 \(j\) 中，权零和权二各贡献一次 \(V_j\) 中的平凡重数，彼此消去。因此
\[
                         \delta(\chi)=\dim\operatorname{Lie} Z_L(\psi_\nu).
                                                                                \tag{9.5}
\]
所以同一个弱类中不可能既有椭圆又有非椭圆的严格增强。

若 \(\delta(\chi)=0\)，R08 给每个 \(T_\nu\) 都被极大理想消去，全部元组算子为标量。有限模 \(\mathscr T_\chi\) 完备处只有有限个局部因子。由 (7.1)，整个 \(\mathscr T_\chi\) 便是实际离散联合特征空间。并且 \(\chi\) 在好点联合 Hilbert 谱内孤立。事实上由有限性，\(A_{\mathcal O}\) 在 \(\chi\) 的某个 Zariski 邻域中的支撑只有该点。稠密性表明相应的 Hilbert 谱也只有该点，别的轨道由单点紧谱分离。若 \(\chi\) 不孤立，则 \(\delta(\chi)>0\)。反向从正维推出离散重数为零需要排除嵌入连续谱的原子，R08 §4 给出一个充分条件。

**范围。** 这些结论区分三个问题。一个实际不可约的局部半单参数可以同时来自同一个严格增强。椭圆弱类没有连续贡献。要把该类的有限维重数空间写成内在局部包与整体字符的配对，仍有额外的计算要做。
