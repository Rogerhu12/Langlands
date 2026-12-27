# T251　同导补全的恒等分支，直接在带腿空间比较严格限制

承 T230。改记正规补全 $G\hookrightarrow B$，商环面 $q:B\to Q$，$A=Z(B)$，$C=Z(G)$，相应实际群为 $J\hookrightarrow J^+$。$p$ 不整除 $\pi_0 C$ 的阶。下文只需要上严格块的一条**单射**，故不调用 cc9b R948 的完整全离散结论。取任一相容有限阶上中央扇及次数格。设 $\beta:\Gamma_F\to\widehat B$ 为算术椭圆，$\sigma=\widehat j\beta:\Gamma_F\to\widehat G$，其中 $j:G\hookrightarrow B$。写
\[
  \mathcal A=\kappa^{-1} C_{\widehat G}(\sigma),\quad
  S=C_K(\beta),\quad Y_\sigma=\mathcal A/S,\quad
  K=\widehat B_{\rm der},\quad\kappa:K\to\widehat G .
\]
则 $Y_\sigma$ 是全部自扭字群，字经 $q$ 读出，见 T193、T232。记 $m_\chi f(g)=\chi(qg)f(g)$。实际函数限制 $r f(j')=f(j')$ 给
\[
    r:\mathscr H_{\mathrm{cusp},\beta}(J^+)^{m(Y_\sigma)}
                                \ \hookrightarrow\
                        \mathscr H_{\mathrm{cusp},\sigma}(J).
                                                               \tag{251.1}
\]
对合适的完整中央扇该箭头还是满的，但不在本证明中需要。

## 1　曲线模型和恒等开闭片

选定任一有限批坏点，用下端的连通 parahoric 模型 $\mathcal J$，好处取分裂整模型。取
\[
        \mathcal B=(\mathcal J\times A_X)/C_X,\qquad
             1\to\mathcal J\to\mathcal B\to Q_X\to1 .
\]


上述式子在曲线上确为光滑仿射群的正合列。局部未歧扩张后内型分裂，连通 parahoric 由极大整环面和各根赋值子群给出，故 $C_X$ 在每个整模型内闭嵌且中央，下降后相同。$\mathcal B$ 沿 $A_X\to Q_X$ 成为 $\mathcal J\times A_X$，由仿射及光滑下降得所称模型。也可在分裂扩张上按同一仿射根子群及补全后的极大整环面得到对应的连通 parahoric：大胞的乘法图相同，连通特殊纤维由大胞平移覆盖。下文只须平滑仿射及上述正合列，非分裂处可任意加深层。

取非空有限层除子 $N$，含坏处。对 $\widehat G^I$ 表 $V$，经 $\widehat j^I$ 视为 $\widehat B^I$ 表，每一腿的 $\widehat Q$ 权为零。在相应 $\mathcal B$-shtuka 的有界支撑上，投向 $Q$ 的修改全为零。因此得到一份无腿带层 $Q$-shtuka，即
\[
                     C_N=Q(F)\backslash Q(\mathbb A)/K_N^Q
\]
中的点。此处及下文均可在约化基底作此断言。分裂环面在每条腿的无相对次数的有界 Schubert 支撑约化后只有单位，零修改的延拓唯一。用光滑曲线的分步修改，碰撞时修改相加。无腿的描述亦可从带层 Picard 群 Lang 核看出，$N\ne0$ 消去各线丛的自同构。


类为幺的开闭片恰是下 $\mathcal J$-shtuka。确存在且只有一份保层保 Frobenius 的商丛平凡化，沿它作核约化给下丛，修改的商为幺故同时约化所有中间丛；反向为扩结构群。它保持普通层、分腿 Frobenius 与融合。Hecke 核也完全一致。确在好处各图的正环框局部，$\mathrm{Gr}_J$ 经扩结构群同构到 $\mathrm{Gr}_{J^+}$ 的商次数零部分的约化。给一份商格零的修改，其前后 $Q$ 格有规定的唯一识别，固定出发框即给下修改。反向相同，碰撞用分步版本。主余标为商次数零的正是由下群来的余标，同一根系及同一 $2\rho$ 维数。因而等变 IC 核、卷积和融合一致；在任意表示态射上，用同一针定的 Satake 等价，最高权线和权函子都由同一幺根轨给出。扭系数层不见约化的差别。全域 Satake 层是由这些相对位置图拉回的核，故没有分支系数。取 HN 截断时在幺片只取两种界的共同加细，因任一拟紧截断均含在另一侧足大截断之内。

在空腿，上下实际函数空间的这个开闭片限制就是 $f\mapsto rf$。确 $J^+(F)$ 至 $Q(F)$ 满，主同余层至 $K_N^Q$ 满，分别由 T230 和光滑整提升。幺片任一点可先左乘有理点、右乘层元素落入 $J(\mathbb A)$。下端两个代表相等时商坐标满足 $Q(F)\cap K_N^Q=1$，所以原左、右因子均可取在核中。$\ker^1$ 在各群都为一，见 L284。


上格可取 $\Xi_D\times\Xi_0$，下格取 $\Xi_D$，按 T230 §3。$q(\Xi_0)$ 在 $C_N$ 中按次数自由平移，模格后取其幺轨仍是同一对应。故无腿真实限制与一切下游程交织，上端使用经 $\widehat j$ 拉回的同一游程。这里游程是在空腿与带腿的普通紧支上同调上按创生、分腿 Weil 作用及收缩计算，兼容性由带腿开闭片的同一操作给出。只需以 Weil 元组分离严格来源，见 T250 §3。限制保尖，确所有有理抛物的幺根群相同，相应紧支或实际尖函数的分支计算如 T230 §2。因此
\[
                         r\mathscr H_\beta\subset\mathscr H_\sigma .
                                                               \tag{251.2}
\]

## 2　有限 Fourier 核

取
\[
           C'=Q(\mathbb A)/(Q(F)q(A(\mathbb A))).
\]
此群紧且全不连通，因 $q|_A$ 是分裂环面至分裂环面的满射，可用 Smith 形逐个取幂，次数余群有限、次数零类紧。$J^+(\mathbb A)$ 满到该群且为开映射，核为 $J^+(F)A(\mathbb A)J(\mathbb A)$，见 T230。$Y_\sigma$ 由交换字 $a\mapsto [a,\beta]$ 经类域论嵌入 $\widehat {C'}$，因交换子落在 $\widehat Q\cap K$。反向，$\chi\beta$ 与 $\beta$ 共轭时可取 $K$ 内的共轭代表，给同一映射的原像。实际乘字 $m_\chi$ 将严格块送到 $\chi\beta$，见 T252，以下对任一 $\chi\in\widehat {C'}$ 使用此事实。


若 $rf=0$，则由左有理不变及中央等变，$f$ 在上述整个核上为零。取 $f$ 的一个右开稳定子在 $C'$ 中的像，再与所有 $\ker\chi$、$\chi\in Y_\sigma$ 相交得开子群 $U$。则
\[
                   0=\mathbf1_U f=|C'/U|^{-1}
                                    \sum_{\chi\in(C'/U)^\vee}m_\chi f .
\]
取共同细层投回原严格块，恰只留 $Y_\sigma$，故其不变片上 $r$ 为单射。反向 $r m_\chi=r$，得
\[
              \ker(r|\mathscr H_\beta)
                        =\ker\left(|Y_\sigma|^{-1}\sum m_\chi\right).
\]
结合 (251.2) 得 (251.1)。整段不要求分支间已有严格来源的满射，也未用离散谱其余部分的全局限制。

