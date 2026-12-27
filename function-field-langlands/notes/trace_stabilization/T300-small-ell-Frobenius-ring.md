# T300　任意系数素位的局部 Frobenius 中心

以下 \(k\) 是非阿基米德局部域，剩余特征 \(p\)，剩余域大小 \(Q\)，\(G/k\) 分裂连通约化。取任意 \(\ell\ne p\)，\(\mathcal O\) 为含 \(\sqrt Q\) 的有限系数扩张的整数环。对偶环面 \(T^\vee\) 按物理统一元读数，\(\theta_\lambda\) 为对应物理余权 \(\lambda\) 的单项式。记
\[
 A_M=\mathcal O[T^\vee]^{W_M}
\]
为任一分裂 Levi \(M\subset G\) 的 Frobenius 多项式环。判别函数均按非零代数数固定后才进本系数处，不预设其剩余值也非零。

**引理 300。** 有自然的环作用
\[
              A_M\longrightarrow Z(\operatorname{Rep}_{\mathcal O}M(k)).
                                                                  \tag{300.1}
\]
特征零上按半单参数的 Frobenius 类求值。含环面 Levi 的包含对应 \(A_G\hookrightarrow A_M\)，在归一化抛物诱导与归一化 Jacquet 上，大群中心作用**作为自然变换**等于这个限制的作用。只要 \(\lambda\) 是 \(M\) 的中央余权，\(\theta_\lambda\) 的作用就是 \(\lambda(\varpi_k)\) 的中央作用，若互反约定相反则处处同时取逆。各式也允许中心不连通和 \(\ell\mid |W_G|\)。

## 1　只有一条 Frobenius 所需的整性

[Fargues–Scholze VIII.4.1 及 IX.5 第 328 页](https://people.mpim-bonn.mpg.de/scholze/Geometrization.pdf#page=328) 对每份几何紧对象，在杀掉相应的野开群后给整 excursion 作用。固定一条 Frobenius 提升，所用的离散 Weil 群能取为含该元。

对单条 Frobenius 读每个整代数表示的迹，按形成过程显然与更深的野核和系数变换相容。取包含分裂对偶群每个最高权的整 Weyl 模。其特征标在环面上按优势序对各 Weyl 轨和为三角矩阵，首项均一。故 (300.1) 中的每个元都有一个整的迹多项式实现。无需把整个积分参数概形的坐标环解释成 excursion 环。特别不调用该文 VIII.5.1、IX.5.2 在 \(\ell\mid |\pi_0 Z(M)|\) 的延伸。

具体在物理平凡束开层，取全部
\(\operatorname{c-Ind}_{U}^{M(k)}\mathcal O\)
为生成元，\(U\) 跑紧开 pro-\(p\) 群。它们是投射，向开层的 \(j_!\) 在 \(D_{\rm lis}(\operatorname{Bun}_M)\) 中紧。任两个对象和任一态射能同时在同一份足小的野核上计算。故上述作用给这些投射及全部态射的中心变换，按投射呈示延及全部光滑模。等价地可用 IX.5 在平凡束层的全忠实嵌入。环关系和不同整迹多项式给相同作用可在上述生成元上倒置 \(\ell\) 检验，因像在没有 \(\mathcal O\) 挠的自由模中。特征零正是通常谱中心的 Frobenius 作用。

## 2　沿归诱和 Jacquet 的严格恒等

在特征零，[同文推论 IX.7.3](https://people.mpim-bonn.mpg.de/scholze/Geometrization.pdf#page=337) 第一部分对任意输入而非仅有不可约输入给中心作用交换图。把其非归一化诱导改为归一化，分圆扭被模函数半幂抵消，余下即对偶 Levi 包含。

在 \(\mathcal O\) 上只需在上述投射上证。其诱导是无挠函数空间，所以特征零恒等给整恒等。归诱右正合且保持直和，故对所有输入成立。用第一伴随
\(\operatorname{Hom}_G(V,i_P U)=\operatorname{Hom}_M(r_PV,U)\)
及自然性，对每个 \(U\) 取 Hom 后得 Jacquet 的同一恒等。归诱正合可在紧旗的局部截面逐点取局部常值提升，亦可用紧开 pro-\(p\) 不变量与 Iwasawa 分解。归一化只涉及 \(Q\) 的半整数幂。物理 Levi 之间的内共轭也按对偶的 Weyl 搬运相容。

中央余权的说法在特征零不可约上由同文定理 I.9.6 的中央相容给出。它在一般特征零表示上成立，因为通常 Bernstein 中心由全部不可约的值检测。可直接在投射上说明后一句。\(e_U\mathcal H e_U\) 的复卷积代数 Jacobson 根为零，确若 \(a\) 在根内，则 \(a^*a\) 在根内，左正则表示中为谱仅含零的正自伴有界算子，故 \(a=0\)。每个此角的简单模均来自光滑不可约的 \(U\) 不变量，取 \(\mathcal H e_U\) 张量后除去所有 \(U\) 不变量为零的子模之和即可。故中心元素若杀全部普通不可约，则杀每个投射。回到整情形再按无挠性即得。证毕。

最后记 (300.1) 允许任意 \(\mathcal O\) 代数换底，因为中心变换与所有标量及一切光滑模态射交换。涉及次数和扇的应用只用这些单元多项式，未假定剩余 excursion 完全参数化或剩余局部相容。
