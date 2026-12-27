# S009　一份自扭对应的环面，局部精确核与全域 Hasse 性

本条给出一种替代增添矩阵群的构造。给一份自守字，造 \(r:R\to Q\) 使每个地方的点像**恰好**为所给字的核。全域对偶的核同时可取为所有局部逐处为该字若干次幂的全域字。这样得到的新群与原正规补全有同一绝对导根系，中心连通，物理和对偶导群均单连，而且新的全丛只有一页。

沿用 \(k=\overline{\mathbf Q}_\ell\)，固定 \(\mathbf Q/\mathbf Z\simeq\mu_\infty(k)\)。不赋予右侧圆分作用。全域及地方的一次上同调均按连续余圈。

## 一　增广理想构造

设 \(Q\) 为任意环面，\(\nu_1,\ldots,\nu_d\in H^1_{\rm fin}(\Gamma_F,\widehat Q)\)。取有限 Galois 扩张 \(L/F\) 拆开 \(Q\) 且各类可由 \(\Gamma=\operatorname{Gal}(L/F)\) 上的有限余圈表示。记
\[
       N=(\operatorname{Res}_{L/F}\mathbf G_m)/\mathbf G_m,\quad
       I=\ker(\mathbf Z[\Gamma]\xrightarrow{\mathrm{aug}}\mathbf Z),
       \qquad M=X^*(Q).
\]
**引理 9.1。** 存在环面正合列
\[
                 1\to N^d\to R\xrightarrow{r} Q\to1               \tag{43}
\]
使对任意 \(V\le\Gamma\)，置 \(F'=L^V\)，有
\[
 \ker\left[H^1(F',\widehat Q)\xrightarrow{\widehat r}
                         H^1(F',\widehat R)\right]
       =\langle \nu_1|_{F'},\ldots,\nu_d|_{F'}\rangle .            \tag{44}
\]
对所有地方取 \(V\) 为分解群，同一等式在 \(F_v\) 上成立。此外对任意 \(Q_0\to Q\) 且 \(Q_0\) 亦由 \(L\) 拆开，若全部 \(\nu_j\) 退到 \(H^1(F,\widehat Q_0)\) 为零，则 (43) 沿 \(Q_0\) 拉回**作为环面扩张分裂**。

**证明。** 有自然同构
\[
  H^1(\Gamma,\widehat Q)
   \simeq H^1(\Gamma,M\otimes\mathbf Q/\mathbf Z)
   \simeq H^2(\Gamma,M)
   \simeq \operatorname{Ext}^1_{\mathbf Z[\Gamma]}(I,M).
\]
前两个箭头用有限群与唯一可除商，第三个用增广列及自由模。以各 \(\nu_j\) 的像为分量取格扩张
\[
                0\to M\to P\to I^d\to0.
\]
\(P\) 自由为有限秩整格，反变取环面给 (43)。沿 \(Q_0\) 拉回是格扩张的推出，故分裂断言由同构的自然性及一次膨胀单射得到。

核对 (44) 及其地方形式。对偶化并取 \(V\) 不动部，所求核为 \((\widehat N^V)^d\) 的连接像。对绝对群也是如此，因为不动部只见 \(V\)，连接类由 \(V\) 膨胀。按
\[
       \widehat N =
       \ker\Bigl((k^\times)^\Gamma
                          \xrightarrow{\prod} k^\times\Bigr)
\]
（这里上标 \(\Gamma\) 指按元素编号的直积），\(\widehat N^V\) 在每个左 \(V\) 轨上恒定，轨值的乘积属于 \(\mu_{|V|}\)。该乘积给出全部连通分量，单位分支连接为零，因不动李代数正合。一个生成元取在 \(V\) 本身这一个轨上全为 \(\zeta_{|V|}\)，其余轨全为一。

在 \(I\otimes\mathbf Q/\mathbf Z\) 中，上述生成元可由
\[
                 |V|^{-1}\sum_{v\in V}v - [1]
\]
代表。其 Bockstein 为 \(H^1(V,I)\) 中由增广列的 \(1\) 得到的连接类的负。对格扩张再作连接，给出 \(H^2(V,M)\) 中第 \(j\) 个扩张类与增广列的拼接，至统一正负号。这就是 \(\nu_j\) 对应的二次类限制到 \(V\)，因为限制后的 \(\mathbf Z[\Gamma]\) 对 \(V\) 仍自由，增广列与扩张同时限制即为 Yoneda 积的限制。等价地，先在扭点取连接再作 Bockstein，两次连接反交换，只改变统一符号。故每个生成元的连接像生成 \(\nu_j|_V\) 所在的循环群，得 (44)。证毕。

**推论 9.2。** 各处有
\[
               rR(F_v)=\bigcap_j\ker\nu_{j,v}\subset Q(F_v).       \tag{45}
\]
确 \(r\) 光滑，像开，商为有限群，后者也可由 \(H^1(F_v,N)^d\) 有限看出。由局部环面对应及 (44)，这个商的全部字就是给出的有限群。闭子群由其湮没子唯一确定。在好处对整点满是指 \(R(\mathcal O_v)\to Q(\mathcal O_v)\) 满，因光滑及连通核。故阿代尔点像为 (45) 的限制直积，开于 \(Q(\mathbb A)\)。没有要求取 \(p\) 次根。

## 二　全域饱和

以下设 \(Q\) 为诱导环面，\(\nu\) 为一份有限阶字，亦按其对偶类记。取有限群
\[
    \Lambda_\nu=
    \{\lambda\in H^1(F,\widehat Q):
                  \lambda_v\in\langle\nu_v\rangle
                          \quad\text{对所有 }v\}.                 \tag{46}
\]
先说明有限性。取有限 \(L\) 拆 \(Q,\nu\)。每个 \(\lambda\) 在 \(\Gamma_L\) 上是连续同态，且局部处处为零，故由 Chebotarev 为零。于是由一次膨胀来自 \(H^1(\Gamma,\widehat Q)\)，这是有限群，见上节与二次格上同调的同构。特别全部 \(\lambda\) 有有限代表。取 \(\Lambda_\nu\) 的一组生成元作 (43) 的输入，仍可用此 \(L\)。当 \(\nu=1\) 可取 \(R=Q\)。

有
\[
 \boxed{\quad
   rR(F_v)=\ker\nu_v,\qquad
   \ker H^1(\widehat r)=\Lambda_\nu,\qquad
   \mathcal K_R=A_R=0.\quad}                                      \tag{47}
\]
前两项由 (44)–(46)。证明第三项，先有 \(\mathcal K_N=0\)，因为
\[
 1\to\widehat N\to
     \widehat{\operatorname{Res}_{L/F}\mathbf G_m}
        \xrightarrow{\prod}\mathbf G_m\to1
\]
的不动部末箭头为幂映射，满到特征零代数闭域的乘法群，诱导环面的局全核为零。故任一 \(\mathcal K_R\) 中的类来自 \(H^1(F,\widehat Q)\)，其每个地方限制在 (44) 的地方核内。于是原像就是 \(\Lambda_\nu\) 的一个元，全域已被杀掉。\(\mathcal K_R=0\) 后由 S004 得 \(A_R=0\)。涉及任意连续类时，一次正合性的所需部分只须将投影的余边界元取一份提升后修正余圈。

## 三　保持根系、单连性和一页

取 S006 的绝对简单槽或其乘积
\[
    S=B_{\rm der},\qquad D_0=Z(B),\qquad
       q_B:B\to Q=B/S
\]
且 \(D_0,Q\) 均诱导。记 \(\nu\) 为保持严格标记 \(\beta_B\) 的自扭，故 \(\nu\) 沿 \(q_B|_{D_0}\) 的拉回为零。于是 \(\Lambda_\nu\) 每个元在 \(D_0\) 上局部处处为零，从而全域为零。令 \(L\) 兼拆 \(D_0\)，取 (47)，定义
\[
            B_\nu=B\times_Q R,\qquad j:B_\nu\to B.                \tag{48}
\]
则
\[
 \begin{gathered}
    (B_\nu)_{\rm der}=S,\qquad B_\nu/S=R,\qquad
    Z(B_\nu)=D_0\times_Q R\simeq D_0\times N^d,\\
    \widehat{B_\nu}_{\rm der}=\widehat B_{\rm der}
                 \ \text{单连},\qquad
    A_{B_\nu}=\mathcal K_{B_\nu}=0 .
 \end{gathered}                                                   \tag{49}
\]
中心分裂由引理 9.1 的末项，非典范；\(S\) 经 \(s\mapsto(s,1)\) 嵌入，余导商为环面，故导群即 \(S\)；中心连通给对偶导群单连，亦可直接由 \(\widehat B\hookrightarrow\widehat{B_\nu}\) 具有环面商得出。局全核用 (13)、(47)。给定相干实际内型时，所有构造在该实际群上实行，伴随群和其内扭不变。

特别在需要一次自扭时，(48) 不增加半单秩，不增加导群的简单槽。其核环面 \(N^d\) 通常不是诱导环面，不能把 \(j\) 当作 \(z\)-扩张并声称局部点满。下一条利用 (45) 的精确像来恢复整份自扭迹。
