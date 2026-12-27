# T341　固定中央字与次数格上的全迹公式

沿用 T340。关键区别是 LL 本身的全迹在 \(A=A_G\) 的全体酉自守字上积分。要将它用在某一指定中央字，不能仅以该字等于某个参数的投影为由删除这次积分。以下用所有中央平移的 Fourier 唯一性推导**逐字**等式。

## 一　强正则椭圆支撑下的 LL 等式

设 \(f\in C_c^\infty(\widetilde G(\mathbb A))\)。本条只要求如下支撑条件，T342 将对两筛所用的每一份有限测试同时验证。

* 所有使 \(f(x^{-1}\delta x)\ne0\) 的 \(\delta\in\widetilde G(F)\) 均为 [LL §3.3](https://arxiv.org/pdf/2102.02517v7#page=57) 的原始元，即不在任何真有理扭抛物内。
* 对每一真有理扭抛物 \(\widetilde P\) 及其幺根 \(U\)，所有 \(\delta\in\widetilde P(F)\)、\(n\in U(\mathbb A)\)、\(x\in G(\mathbb A)\) 有 \(f(x^{-1}\delta n x)=0\)。
* 上两条在用任意 \(a\in A(\mathbb A)\) 的中央平移 \(f_a(y)=f(a^{-1}y)\) 替换 \(f\) 后仍成立。


令 \([A]=A(F)\backslash A(\mathbb A)\)，\(Y_A=A(\mathbb A)G(F)\backslash G(\mathbb A)\)。用 LL §§6.1、9.1–2、定理 11.3.1、命题 14.4.3，有
\[
 \begin{aligned}
   J_f(a)&=\int_{Y_A}\sum_{\delta\in\widetilde G(F)}
                    f(a^{-1}x^{-1}\delta x)\,dx\\
         &=J_{\rm spec}^{\widetilde G}(f_a,1).
 \end{aligned}                                                   \tag{341.1}
\]
确 LL §9.1 的各真抛物核全零，余下只有 §9.2 的原始项。该核不依赖截断参数，故取极限多项式的常数不改值。绝对收敛及贡献的有理轨有限性见同节。这里不借助一般奇异轨的细分，也不涉及有限阶自同构在底域是否半单。

函数 \(J_f\) 在 \([A]\) 光滑且紧支。确 \(\theta\) 在 \(\mathfrak a_G\) 上平凡，任何 \(x^{-1}\delta x\in G(\mathbb A)\theta\) 的次数为零；即使加上 \(n\) 也如此。于是有贡献的 \(H_G(a)\) 只能落在一个有限集。核在 \(A(F)\) 平移下不变，而 \([A]^1\) 即次数零部分紧，故得紧支。光滑性来自 \(f\) 的中央开紧不变性。

## 二　逐字 Fourier 等式

按 LL §1.3、§8.1 的约定，\([A]^1\) 取体积一，\(\Xi(A)=[A]^\vee\) 的每个连通片即 \(\widehat{\mathcal B}_G\) 的陪集也取体积一。两测度 Fourier 对偶。给定光滑酉自守字 \(\xi\)，置


\[
 \begin{aligned}
  J^\xi(f)&=\int_{[A]}\xi(a)^{-1}J_f(a)\,da\\
 &=\int_{Y_A}\sum_{\delta\in A(F)\backslash\widetilde G(F)}
      \int_{A(\mathbb A)}
         \xi(a)^{-1}f(a^{-1}x^{-1}\delta x)\,da\,dx .
 \end{aligned}                                                   \tag{341.2}
\]
绝对收敛从第一节对 \(|f|\) 取同样窗口即得。在紧窗口上，\(a\) 只给出有限多个测试模 \(A(F)\) 重排。取逆字是因为 \(f_a\) 在中央字为 \(\xi\) 的右作用上贡献 \(\xi(a)\)。相应中央周期化函数按逆字变换。

对 T340 (340.3) 的每一个片 \(Y\)，令
\[
       r_Y:Y\longrightarrow\Xi(A),\qquad
           \lambda\longmapsto \omega_{\sigma\star\lambda}|_{[A]} .
\]
因 \(A\) 中央，模函数在它上面平凡，故这也是当前诱导的中央字。在 \(f_a\) 上 (340.3) 的被积函数恰乘 \(r_Y(\lambda)(a)\)。映射 \(r_Y\) 满到一整个连通片。确 \(\mu_G\) 的限制沿 \(\mu_M\) 保持 (340.1)，其作用连续，故保持 \(Y\)，而限制到 \([A]\) 满到 \(\widehat{\mathcal B}_G\)。后一项由 \(\mathcal B_G\) 在 \(\mathcal A_G\) 中有限指数给出。


因此 \(Y_\xi=r_Y^{-1}(\xi)\) 若非空，为有限并的紧仿射环面，实维数
\[
                   \dim\mathfrak a_M^{\tilde u}-\dim\mathfrak a_G.
                                                               \tag{341.3}
\]
把 \(d\lambda\) 沿 \(r_Y\) 对 \(d\xi\) 分解，各纤维取平移不变的条件测度，自动包含有限核各支的等权及 LL 原体积。加权迹是连续函数，沿此映射的积分仍连续，由光滑环面满射的局部截面即可。所有片只有有限个。于是 (341.1) 右边作为 \(a\) 的函数，是一份 \(\Xi(A)\) 上连续紧支密度的逆 Fourier 变换。由唯一性，
\[
  J^\xi(f)=\sum_Y c_Y
     \int_{Y_\xi} \operatorname{tr}\left(
              B_Y(\lambda)\rho_{P,\sigma,\lambda}(\tilde u,f,1)
                                   \right)\,d_\xi\lambda .           \tag{341.4}
\]
连续性保证在每个 \(\xi\) 都成立，包括有附加自扭的字。直接把 LL 公式限制到连续参数的一份零测纤维，若无这一步，不能推出本等式。

## 三　零维项的归一

(341.3) 等于零，恰指
\[
          \det(1-\tilde u\mid\mathfrak a_M/\mathfrak a_G)\ne0 .
\]
按 [LL §14.5，特别是命题 14.5.3](https://ems.press/content/book-files/50450#page=205)，这些项原来就是下式在 \(\Xi(A)\) 的积分。对各次平移再作上述 Fourier 唯一性，零维项逐字为


\[
 \sum_{[M]}\frac1{|W^G(M)|}
   \sum_{\tilde u\in W^{\widetilde G}(M)_{\rm reg}}
   \frac{\displaystyle
      \sum_{\sigma\in\Pi_{\rm disc}(M,\tilde u;\xi)}
       \operatorname{tr}\left[
          M_{P\mid\tilde uP}(0)\,
                \rho_{P,\sigma,0}(\tilde u,f,1)\right]}
        {|\det(1-\tilde u\mid\mathfrak a_M/\mathfrak a_G)|}.
                                                                  \tag{341.5}
\]
\([M]\) 取每个普通 Weyl 共轭类的代表，\(W^G(M)=N_{W_G}(M)/W_M\)。内和取实际 \(M\) 模中心离散表示，限制到 \(A\) 为 \(\xi\) 且 \(\tilde u\sigma\simeq\sigma\)，取同构类，不再除次数扭。迹空间用整个等型。\(M_{P\mid\tilde uP}(0)\) 是 LL §5.2 全域原交织，两个抛物有同一 Levi，搬运部分已在 \(\rho\) 中。

此处按 \(\xi\) 的连续性亦可直接核对。在同一连通片的局部，\(\xi'/\xi\) 由 \(\mu_G\) 的一个连续局部截面给出。用该字同时扭所有 \(\sigma\)，得到两实际有限表的双射，保持层及 \(\tilde u\) 固定性。次数格函数的乘法搬运使以上交织对应，测试读数连续变动。故引 LL 的积分式时也不留任何例外字。


在 \(M=G\) 时，唯一返回，分母、Weyl 除数及交织均为一，式子就是
\[
                    \operatorname{tr}
      \big(R(f,1)\mid L^2_{\rm disc}([G])_\xi\big) .
\]
非固定等型之间的非对角块迹为零。特别，取普通式时这是全部实际离散迹，包括剩余谱。若 \(G_0\) 为半单单连且取循环域扭，\(A=1\)，式 (341.4) 即原 LL 公式，(341.5) 给出所有孤立返回。

## 四　固定分裂中心格与扇

在普通群情形，取 \(\Xi\subset A(\mathbb A)\) 为光滑自守空间所用次数格，即到次数格的映射单射且像满秩。\([A]/\Xi\) 紧，其等型 \(\xi\) 仅当 \(\xi|_\Xi=1\) 时出现。实际 \(\Xi\) 商上的 \(\xi\) 等型与上面的 \(A\) 字模型是同一个函数空间，内积相差常数体积。后者不改迹。几何核上，先按 \(\Xi\) 周期化再按紧群 \([A]/\Xi\) 作概率等型投影，展开时积分的分母正抵消 \(Y_A\) 上方的紧纤维体积，给 (341.2)。因此不加格指数。固定层仅保留 \(\Xi\) 条件而未固定完整中央字时，对紧商模公共开层的有限个字求和即可，所有纤维仍有 (341.3) 的维数。

若同时有两个分裂中心核，按它们在 \(A\) 中的实际像取字。若该像次数满秩但有有限余项，另固定层后按全部相容字有限相加。若把扇理解为有限分量中心也有指定字，则用下段同一紧平均。


## 五　额外紧中心投影

更一般地，令 \(D\subset Z(G)\) 为包含 \(A\) 的 \(\theta\)-稳定中央子群，且
\(C=D(F)A(\mathbb A)\backslash D(\mathbb A)\)
紧，\(\chi\) 为 \(\theta\) 不变酉自守字，限制到 \([A]\) 为 \(\xi\)。例如上域若保留一个分裂中心，\(A\) 是对角，\(D\) 是其限制标量，紧性由次数格像有限指数及次数零类群紧给出。假定几何支撑条件在所有中央平移下保持。

用 \(\chi(z)^{-1} J^\xi(f_z)\) 在 \(C\) 上取概率平均。此函数定义良好，且是有限求和，因为 \(C\) 紧而 \(f\) 及 \(\chi\) 光滑。谱侧只对实际中央字等于 \(\chi\) 的项取迹，实施者保持这个等型。对每个 \(Y_\xi\) 连通分量，\(D\) 上的字恒定。确连续次数扭的差在 \([A]\) 上平凡，故其在 \(D\) 上的限制因子化到紧 \(C\) 的离散对偶，连续片上只能常值。于是 (341.3) 不变。


几何侧先将 (341.2) 的中央积分和 \(C\) 的平均合并，得到 \(D(\mathbb A)\) 上 \(\chi^{-1}\) 的积分、\(D(F)\backslash\widetilde G(F)\) 上求和及 \(\operatorname{vol}(C)^{-1}\)。因 \(\theta\) 保持 \(\chi\)，内核在 \(x\) 沿 \(D(\mathbb A)\) 平移下不变，确只在积分变量中引入 \(z^{-1}\theta(z)\)，其字值为一。将 \(Y_A\) 商到 \(Y_D=D(\mathbb A)G(F)\backslash G(\mathbb A)\) 刚好给出 \(\operatorname{vol}(C)\) 抵消。故几何侧恰为 \(D\) 上的中央协变商积分。若从一份已按逆字变换的模 \(D\) 紧支测试出发，先取任一紧支周期原像即可。这样的原像可由有限紧开覆盖上的特征函数逐片延拓，除以相应中央交群体积。全式与原像选择无关。

本条把固定字、中心格、额外有限核和 LL 带 \(\omega\) 的扭迹区分开了。实际几何应用中 \(\omega\) 始终为一。

