# T340　Labesse–Lemaire 全谱中真正出现的返回与球乘子

T340–344 替换 cc9b/R1807、R1866 §二、R3628 §三 中从实际扭全迹到零维返回的步骤，含真 Levi 项。外部输入为 [Labesse–Lemaire，*La formule des traces tordue pour un corps global de caractéristique \(p>0\)*，刊本](https://ems.press/content/book-files/50450)，亦见 [arXiv v7](https://arxiv.org/pdf/2102.02517v7)，下称 LL。引用按章节编号。采用其真实的全域交织算子，无须引用与局部正规化相容的假设。

## 一　情形与固定层

\(F\) 为全局函数域。允许下列两种 LL 群 \(G\) 与扭空间 \(\widetilde G=G\theta\)。

1. \(G/F\) 为分裂连通约化群或其实际内形式，\(\theta=1\)。
2. \(E/F\) 为可分循环扩张，\(\theta\) 为生成元，\(G=\operatorname{Res}_{E/F}G_{0,E}\)，其中 \(G_0/F\) 分裂连通约化，\(\theta\) 仅作用于域。主应用 \(G_0\) 半单单连。

取 LL §6.1 的 \(\omega=1\)。本文固定的中央字是测试所在的等型，不能填入该 \(\omega\)。Haar 取 LL §§1.3、5.1、6.1 的商相容规范，测试可一直按测度使用。对 \(\widetilde G\) 中 \(y=g\theta\)，右作用为
\[
        R(y)\phi(x)=\phi(\theta^{-1}(xg))
                   =\big(R(g)U_\theta\phi\big)(x).
\]


在两种情形，最大 \(F\) 分裂中央环面 \(A=A_G\) 上 \(\theta\) 恒等。第二种中 \(A\) 是对角分裂环面。对每个标准 Levi \(M\)，记 \(A_M\) 为其最大 \(F\) 分裂中央环面，\(\mathfrak a_M\) 为有理字的实对偶，\(\mathcal A_M=H_M(M(\mathbb A))\) 为实际次数格，\(\mathcal B_M=H_M(A_M(\mathbb A))\) 为有限指数子格，\(\mu_M=\mathcal A_M^\vee\) 为紧酉次数扭环面。这里 \(\vee\) 取 Pontryagin 对偶。LL §2.1 的假设
\(\mathfrak a_G^\theta\to\mathfrak a_G/(1-\theta)\mathfrak a_G\)
为同构已满足。LL 的扭空间是连通群的双侧挠子，不要求 \(\theta\) 的阶在底域可逆。所以此步包括 \([E:F]=p\)。

固定任一紧开层 \(K\)，可先取更小的乘积型、\(\theta\) 不变层，几乎处处为超特殊层。取左右 \(K\) 不变的 \(\widetilde G(\mathbb A)\) 紧支光滑测试 \(f\)。以下所有可能的离散数据可**在改变测试支撑之前**选成有限表。


确对 \(P=MU\)，从其幺正离散母 \(\sigma\) 的完整等型归一诱导。若 \(K\) 固定空间非零，用 \(P(\mathbb A)\backslash G(\mathbb A)/K\) 的有限代表可知 \(\sigma\) 有来自此有限表之一的 Levi 开紧层。取更小的共同层 \(K_M\)。在 \(A_M\) 上的中心字限制于次数零类群时，只能有有限种，因为该类群紧，且须在 \(K_M\cap A_M(\mathbb A)\) 的次数零部分平凡。在同一限制下任二字之差皆由 \(\mu_M\) 给出，因 \(\mathcal B_M\subset\mathcal A_M\) 有限指数，任一酉字可延拓。可按次数格的一组基选择有限阶代表。由 [LL 定理 7.1.1](https://arxiv.org/pdf/2102.02517v7#page=87)，每个这种 \(A_M\) 字、每个固定层的实际模中心离散空间有限维。因此所需 \(\sigma\) 模 \(\mu_M\) 有限，各等型的重数有限，且经诱导后的共同 \(K\) 层维数有限。次数扭的稳定子在 \((\mathcal A_M/\mathcal B_M)^\vee\) 内，因而有限。

标准 Levi 只有有限个，扭 Weyl 元也只有有限个。若 \(f\) 已取过有限伴随平均，先将平均前后各代表的左右层一并取交。凡新球处均不在这些有限支持的代表内，在所有这些处全程只用双超特殊不变测试。


## 二　由 LL 取出的精确形式

用 [LL 引理 14.4.1、命题 14.4.2–3](https://ems.press/content/book-files/50450#page=201)，或在其证明内保留未按最小扭 Levi 重排的求和。令 \(\tilde u\in W^{\widetilde G}(M)\) 为一个正规化 \(M\) 的扭 Weyl 元，以 \(w\theta\) 为代表。对各 \(\sigma\) 模 \(\mu_M\)，只需保留
\[
   Y_{\sigma,\tilde u}=\{\lambda\in\mu_M:
      \tilde u(\sigma\star\lambda)\simeq\sigma\star\lambda\}.       \tag{340.1}
\]
这里是实际自守表示的同构，\(\sigma\) 可带重数。若集合非空，平移到一个解后等式等价于
\((\tilde u-1)\lambda\in{\rm Stab}_{\mu_M}(\sigma)\)。
故为有限并的紧仿射环面，各连通分量实维数
\[
                         \dim\mathfrak a_M^{\tilde u}.              \tag{340.2}
\]
取掉有限自扭或改用 LL 的有限覆盖不会改变这个维数。LL §14.4 中 \(\mu_{\widetilde L}\) 的实切空间正是此固定空间的对偶，\(\widetilde L\) 为与 \(\tilde u\) 相应的最小扭 Levi。

对每个连通片 \(Y\)，LL 所给项可以记为
\[
       c_Y\int_Y \operatorname{tr}\left(
                B_Y(\lambda)\,\rho_{P,\sigma,\lambda}(\tilde u,f,1)
                                      \right)\,d\lambda.          \tag{340.3}
\]


这不是另定权重。具体地，\(c_Y\) 与 \(d\lambda\) 合起来取 LL 命题 14.4.2 的
\[
 v_{\widetilde L}^{-1}\widehat c_{\widetilde L}(\sigma)
       |\det(\tilde u-1\mid\mathfrak a_M^{\widetilde L})|^{-1}d\mu
\]
再乘命题 14.4.3 的 \(1/w^G(M)\)，以其所选代表与有限覆盖求和。这里 \(\mathfrak a_M^{\widetilde L}\) 是不动空间的正交补。\(B_Y\) 代表 (14.4.2) 所写谱 \((G,M)\)-族的权及返回交织算子，\(\rho\) 为定义 7.2.2 后的测试算子。也可直接采用定义 14.3.3 和引理 14.4.1 之前的 \(A(\sigma\star\lambda,\tilde u,0)\)，将次数变量吸收到实际母表示，避免以任意方式在两个诱导模型之间识别。两写法仅差 LL 引理 7.2.3 的 \(D_\lambda\) 搬运。这些权均不依赖测试，\(M=G\) 的归一另见 T341。

有两点会影响球筛，须明确证明。


* 权在每一有限层的矩阵元于酉参数上光滑。确 LL §5.2 的有理交织族在酉轴取等距算子，§5.3 引理 5.3.1 及其后的光滑性结论处理组成式的墙上延拓，§14.3 取 \((G,M)\)-族的零值。直接在一条与所有墙横截的辅助直线上求零值，就是对有限阶有极点分母的和取 Laurent 常数项，分子有限阶导数只取在交织族上，未引入 \(\lambda\) 的新极点。固定层上各向量空间由紧图识别为固定有限维空间。故 (340.3) 的权及对任何固定 \(f\) 的被积函数在紧参数片上有界、可积。
* 测试算子不被求导。具体从 LL 引理 14.1.2(i) 到定义 14.3.3 最后一个公式，取零值或微分的谱族在前，\(\rho_{P,\sigma,\mu}(\tilde u,f,1)\) 始终在右。定义 14.3.3 中的 \(D_\nu\) 是 §5.2 定义 5.2.1 的乘字搬运，不是求导。最后的重排没有再对测试作极限。按 §7.2.2，即使扭 Weyl 搬运依 \(\lambda\) 变化，代入的仍是当前那一个 \(\lambda\) 的实际诱导测试。


## 三　球线上的确切乘法

在一个新好处 \(v\)，普通群全分裂，或在 \(E/F\) 中全分解。\(K_v\) 取超特殊群，后者为各支超特殊群的积。把原球单位换成任一球函数 \(P_v\)，扭群只在一支替换。对 (340.3) 每一个 \(\lambda\)，若原有不变量，测试算子精确乘
\[
             \operatorname{Sat}(P_v)\big(t_v(\sigma\star\lambda)\big)
                                                                  \tag{340.4}
\]
其中 \(t_v\) 为归一诱导后的高群 Satake 类，涉及低节点的进一步推高见 T342。若某支没有球不变量，换前后均为零。这里没有断言整个诱导表示不可约。

证明如下。把 \(y\) 写成 \(\theta g\)，依 LL (7.2.2)(2)，先在源上作 \(g\) 的归一诱导作用，再作固定扭搬运。每一普通地方的 \(K_v\) 不变量由 Iwasawa 分解等于母层的超特殊不变量。对不可约 \(\sigma_v\) 这空间至多一维，球代数通过归一 Satake 限制作用为所示标量。实际全域重数空间不受影响。若测试原来写作 \(g\theta\)，改为 \(\theta\theta^{-1}(g)\) 只换到相邻支。因 (340.1)，\(\theta\) 在各支上的循环平移与一次 Weyl 作用给相同母表示，故高球类在所有支上相同。卷积幂给同一标量的幂。由于 (340.3) 中没有测试导数，(340.4) 也正是整个被积函数的乘数。

