# S007　严格提升的单轨性及真实稳定子迹

承 [S006](S006-neutral-fibre.md) 记号。\(k=\overline{\mathbf Q}_\ell\)。谱种类 \(\star\) 可取全离散、尖点或剩余。本文先给出全离散和分种类同样成立的恒等式，将 \(H\) 上的稳定子迹化成 \(J\) 上的有限组真实乘字迹。下一条消去 \(J\) 的非诱导中央部分。

## 一　支持在同一严格头上的提升

在对偶群上有
\[
 \begin{gathered}
  1\to\widehat Q\xrightarrow{\widehat q}\widehat J
                  \xrightarrow{\rho}\widehat H\to1,\qquad
  d:\widehat J\to\widehat D_0,\\
  \widehat J_{\rm ab}=\widehat D,\quad
  Z(\widehat J)=\widehat T\times\widehat Q,\quad
  d|_{\widehat Q}=\widehat{q|_{D_0}},
 \qquad E=\ker(\widehat Q\longrightarrow\widehat D_0).
 \end{gathered}                                                    \tag{29}
\]
此处 \(\widehat J_{\rm ab}=\widehat D\) 用 \(Z(J)=D\) 连通，\(E\) 有限。箭头与图作用相容。把 \(X\) 由 Shapiro 和类域论当作 \(H^1(\Gamma_F,\widehat Q)\) 的子群，方向为乘自守字对应乘参数。

称 \(\beta\) 为 \(\alpha:\Gamma_F\to{}^LH\) 的可用提升，如果它在投影后共轭于 \(\alpha\)，且 \(d\beta\) 是有限像类，在 \(D_0\) 的自守字平凡于 \(\Xi_0\)。这里与下文环面值参数均按连续一次类计。参数均指严格半单、在某一好开上未歧者。暂不要求 \(\alpha\) 在给定 \(\Xi_H\) 的实际谱中出现。

**引理 7.1。** 每个 \(\alpha\) 有可用提升。全部可用提升构成一个 \(X\) 轨。每一份 \(J\) 上实际出现且投到 \(\alpha\) 的严格标记都是可用提升。

**证明。** \(d\) 的核的单位分支经 \(\rho\) 等源到 \(\widehat H\)，因为 \(d|_{\widehat Q}\) 等源。取此分支中的连续集合提升。具体在有限次局部系数域上，等源在每一点邻域有定义于某个有限次扩域的解析局部截面。参数在紧 Galois 群上的像紧，故可有限个开闭片分别用截面；图作用只在陪集标号上。若原参数经 \(\Gamma_U\)，先在 \(\Gamma_U\) 作这一步。乘法差为 \(E\) 中的连续二余圈。沿 \(\widehat Q_{\rm tors}\) 用 [S004](S004-sha-orbits.md) 的 (14) 或 [N001](N001-wild-lifting.md) 的 (3) 消去，所用上链有限像，故仅须再删有限多个地方。所得提升的 \(d\) 分量有限像。核为中心等源的这部分及有限扭转保持半单性，亦可由投影闭包的幺根性根基为零且核为环面见之。

若 \(d\) 分量在 \(\Xi_0\) 的字非一，将其逆传到 \(q\Xi_0\)，再延拓成 \(Q\) 的有限阶自守字。确 \(q\Xi_0\) 的次数为满秩格且单射，对有限生成次数群用 \(\mu_\infty\) 的可除性延拓即可。乘这份修正使提升可用。

给两份提升，在共轭后可令投影相同，故相差唯一的 \(\widehat Q\) 值余圈。其 \(d\) 像的类有限阶，且在 \(\Xi_0\) 上平凡。沿等源 \(\widehat Q\to\widehat D_0\) 这迫使原类有限阶，例如用一个图等变的逆等源至整数倍。更具体，取 \(d\) 像的有限值余圈代表，将共轭元从 \(\widehat D_0\) 提到 \(\widehat Q\) 后，原余圈亦有限值。对应有限阶字在 \(q\Xi_0\) 平凡，故在 \(X\) 内。反向乘 \(X\) 保持可用性。

最后，实际的 \(J\) 标记投到 \(D_0\) 等于其右中央字。可只在几乎处处用 Satake 中的中心平移判定，因 \(D_0\) 为诱导环面。固定一不可约份，中央字在 \(\Xi_0\) 平凡，故为紧全不连通幺类商的光滑字而有有限像。对各诱导因子，该字的 Shapiro 参数与 \(d\beta\) 在所有好点的每个上方 Frobenius 值相同，推得全域相同，理由同 S004 §三。证毕。

## 二　两个稳定子

固定一份可用提升 \(\beta\)。记
\[
 X_\beta=\{\xi\in X:\xi\beta\simeq\beta\},\qquad
 Y_\beta=\{(\xi,\kappa)\in X\times\mathcal K_J:
                           \xi\kappa\beta\simeq\beta\}.
\]
经 \(\mathcal K_J=\mathcal K_H\) 有正合列
\[
           1\longrightarrow X_\beta\longrightarrow Y_\beta
              \longrightarrow(\mathcal K_H)_\alpha
                \longrightarrow1 .                              \tag{30}
\]
末项满射因为若 \(\kappa\alpha\simeq\alpha\)，则 \(\kappa\beta\) 仍是可用提升。确 \(\kappa\) 沿 \(d\) 为零，亦可直接由其来自 \(\widehat T\) 看出。于是用引理 7.1。

这两个群均有限。记 \(C_\alpha=C_{\widehat H}(\alpha)\)，稳定包括图作用。每个 \(s\in C_\alpha\) 在 \(\widehat J\) 取一份提升 \(\widetilde s\)，可乘 \(\widehat Q\) 使 \(d(\widetilde s)=1\)。则
\[
        \gamma\longmapsto
            \widetilde s\,\beta(\gamma)\,\widetilde s^{-1}
                              \beta(\gamma)^{-1}\in E
\]
为连续余圈，其在 \(\widehat Q\) 的类与提升选择无关，落在 \(X_\beta\)。反过来每个 \(\xi\in X_\beta\) 按定义都由这种交换差给出。这里交换差与原余圈相差 \(\widehat Q\) 余边界时，乘 \(\widehat Q\) 改变提升即可得到原余圈。取 \(\rho^{-1}(C_\alpha)\cap\ker d\) 的有限个连通分量。每个固定 \(\gamma\) 的交换差在其上为到有限群的代数映射，故在每个分量恒定，全部余圈只可能有有限多个。由 (30) 得 \(Y_\beta\) 亦有限。

更精确地，记 \(C_\beta=C_{\widehat J}(\beta)\)，有
\[
 1\to C_\beta/Z(\widehat J)^\Gamma
      \longrightarrow C_\alpha/Z(\widehat H)^\Gamma
      \longrightarrow X_\beta\to1 .                              \tag{31}
\]
确交换差类平凡时可修正提升使其在 \(C_\beta\) 中，且 \(\rho:Z(\widehat J)^\Gamma\to Z(\widehat H)^\Gamma\) 按 (29) 为有截面的满射。逆像中投到中心的元素自身中央。正合列在分支群上也成立，因为余商有限，连通分支相同。未要求这两个中央化群本身有限。

## 三　全丛严格重数及其页字

由上条 (26)–(28) 和引理 7.1，
\[
 \boxed{\quad
       V_{J,\star}[\beta]^{X_\beta}
             \xrightarrow[\ \mathrm{res}\ ]{\ \sim\ }
                       V_{H,\star}[\alpha].\quad}                 \tag{32}
\]
均指光滑向量。确所有空间是各严格广义空间的代数直和，由固定层离散有限维可逐向量验证。一个提升轨道的直和取 \(X\) 余不变商，就是一份代表空间取 \(X_\beta\) 余不变商。用有限群平均把后者与不动部等同，再用 (27) 识别严格广义标记。不同轨道在商后不能混到同一严格标记，由引理 7.1。式 (32) 交织 \(H(\mathbb A)\)。

特别，是否有非零实际来源的判别在 (32) 两端等价，右边非零当且仅当左边不取不动部之前非零。确 \(q:J(\mathbb A)\to Q(\mathbb A)\) 满，故每个 \(X_\beta\) 字均由 \(q(j)\) 取值得到。右平移 \(R(j)\) 在 \(V_{J,\star}[\beta]\) 上将这些字的等型彼此传递。此句只论整份参数，固定 \(H\) 的某个 \(\pi\) 时不作此推断。

\(\kappa\in(\mathcal K_H)_\alpha\) 在 (32) 左端由任意 \((\xi,\kappa)\in Y_\beta\) 的
\[
                        M_\xi U_\kappa                            \tag{33}
\]
实现。确 \(M_\xi\) 在中性纤维为一，\(U_\kappa\) 逐页相符；两个选择只差 \(X_\beta\) 的作用。每个 (33) 与 \(H(\mathbb A)\) 交换。令
\[
           \mathcal M_\beta(\pi)
          =\operatorname{Hom}_{H(\mathbb A)}
                 \bigl(\pi,V_{J,\star}[\beta]\bigr).
\]
其有限维性见下节。由此得每个真实稳定子迹及普通页的读数
\[
 \begin{aligned}
  \operatorname{tr}\bigl(U_\kappa\mid
    \operatorname{Hom}_H(\pi,V_{H,\star}[\alpha])\bigr)
    &=
   \frac1{|X_\beta|}
      \sum_{\xi:(\xi,\kappa)\in Y_\beta}
        \operatorname{tr}\bigl(M_\xi U_\kappa\mid\mathcal M_\beta(\pi)\bigr),
                                                           \tag{34}\\
  m_{a,[\alpha]}(\pi)&=
    \frac1{|Y_\beta|}
      \sum_{(\xi,\kappa)\in Y_\beta}
          \langle a,\kappa\rangle^{-1}
        \operatorname{tr}\bigl(M_\xi U_\kappa\mid\mathcal M_\beta(\pi)\bigr).
                                                           \tag{35}
 \end{aligned}
\]
其中 \([\alpha]\) 是 \(\mathcal K_H\) 轨，普通中性页 \(a=0\) 时无配对因子。这里 (34) 的求和是某个陪集，(35) 使用 S004 的 (16)。广义空间可能有幂零算子，不影响平均。

## 四　无需局部层界的有限性

上面有一个直接的整体有限性证明。分解
\[
       V_{J,\star}[\beta]=
        \bigoplus_{\lambda\in X_\beta^\vee}
                  V_{J,\star}[\beta][\lambda].
\]
每个等型由一次右平移与不动等型相互同构，\(H(\mathbb A)\) 作用只差该元素的共轭，因为 \(H\) 正规。于是作为 \(H(\mathbb A)\) 的模，它是 \(V_{H,\star}[\alpha]\) 的有限个共轭的直和。各 \(H\) 紧开层的固定空间有限维，故 \(\mathcal M_\beta(\pi)\) 有限维，(34)–(35) 亦可逐测试取有限秩迹。这与 [N005](N005-local-restriction.md) 从地方参数统一层的办法独立，且在非分裂的好处不需要另证局部层比较。

**下一步。** 式 (33) 表面仍含一个 \(J\) 上的页字。经 (22) 最后一行的诱导中央核拉回，该页字与 \(D\) 上的乘字逐点相消，从而 (34) 化为若干绝对简单槽的真实自扭迹。这一步要求在全丛环面的特征线上相消，仅在普通层上验证不足。
