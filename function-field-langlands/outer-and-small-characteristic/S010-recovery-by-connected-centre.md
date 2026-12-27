# S010　由连通中心、单页群的严格普通迹恢复真实自扭迹

本条将 [S008](S008-central-cancellation.md) 的 (42) 精确化到特殊群的**非扭普通**严格迹。先允许任意多个槽；S011 再分开各槽。本条只涉及真实自守谱及标记，不使用所求重数公式。

令 \(B,S,Q,D_0,\beta_B\) 如 S008，\(\nu\in X_B\)。取 [S009](S009-torus-for-one-twist.md) 的 \(R,\Lambda_\nu,B_\nu,j\)，定义
\[
 \begin{gathered}
      \beta_\nu=\widehat j\beta_B,\qquad
      Z_\nu=\Lambda_\nu\cap X_B,\qquad
      V=V_{B,\star}[\beta_B],\\
      K_\nu=\{b\in B(\mathbb A):
                   \nu_v(q_B b_v)=1\ \text{对每个 }v\}.
 \end{gathered}
\]
这里 \(Z_\nu\) 表示一个有限字群。\(K_\nu\) 是一个**开**正规子群，未要求在 \(B(\mathbb A)\) 中有限指数。\(j:B_\nu(\mathbb A)\to K_\nu\) 光滑地满到其像，其像正为 \(K_\nu\) 由 (45) 给出。

## 一　普通严格块即为有限字的不动部

在 \(B_\nu\) 上选中央次数格如下。\(Z(B_\nu)\simeq D_0\times N^d\) 的第一投影是 \(j\)，取原格 \(\Xi_0\) 沿这份环面截面提升，记为 \(\Xi_\nu\)。\(N\) 无非零 \(F\) 上有理字，故该格已满秩。则有
\[
       j^*:V^{Z_\nu}\ \xrightarrow{\sim}\
                            V_{B_\nu,\star}[\beta_\nu].            \tag{50}
\]
这里 \(j^*\) 指真实函数拉回，在左端由 \(B_\nu(\mathbb A)\) 经 \(j\) 右作用；(50) 在三种谱种类上均成立。

**证明。** 令 \(H=B_\nu\)，其 S006 正规补全就是 \(B\times R\)。具体
\[
   (B_\nu\times D_0)/C\xrightarrow{\sim}B\times R,\qquad
         ((b,t),z)\longmapsto(bz,t),
 \qquad q(b,t)=q_B(b)r(t)^{-1}.
\]
确 fppf 局部可先沿 \(D_0\to Q\) 等源提升 \(q_B(b)r(t)^{-1}\)，核正为反对角 \(C\)。上方严格标记取 \((\beta_B,1)\)。在选格时，可对 S006 辅助的 \(D_0\) 再选一份格 \(\Xi'_0\)。上方格由 \(\Xi_\nu,\Xi'_0\) 生成；第一投影均落在 \(\Xi_0\)，第二投影来自 \(\Xi_\nu\)。取 \(\Xi'_0=\Xi_0\)，则上方格等于 \(\Xi_0\times\operatorname{pr}_R(\Xi_\nu)\)，因为每份 \(\Xi_\nu\) 的第一投影可用 \(\Xi_0\) 清掉。第二投影在 \(R\) 的次数满秩且单射，因 \(N\) 无有理字且 \(D_0\to Q\) 等源。于是上方实际严格空间为 \(V\otimes1\)，用 (36) 及直积相容。

依 S007，所需上方稳定子是使
\[
       (\lambda\beta_B,\,(\widehat r\lambda)^{-1})
                                  \simeq(\beta_B,1)
\]
的字 \(\lambda\)。\(\Lambda_\nu\) 的字均在 \(q_B D_0(\mathbb A)\) 平凡，故自动满足辅助格条件。由 (47) 该稳定子恰为 \(Z_\nu\)，在 \(V\otimes1\) 上的作用是 \(M^B_\lambda\otimes1\)；\(R\) 上的乘字甚至作为全丛字也为一。应用 (32) 得 (50)，因为限制 \(f(b)\otimes1\) 正是 \(f(j(\cdot))\)。这也证明右端的作用通过 \(K_\nu\) 下降。注意 (50) 只断言在指定不动部上单射。

## 二　对 (42) 直接作 Fourier 反演

回到原群 \(H\subset J=B D\) 和作用 (41)。固定 \(\nu\in Y\)。则每个 \(h=b_h d_h\) 的 \(b_h\in K_\nu\)，因为 \(\nu\circ q_D\) 在 \(D(\mathbb A)\) 上平凡，取只在一个地方非幺的 \(d\) 即知逐地方也平凡。\(b_h\) 的选择只差 \(D_0(\mathbb A)\subset K_\nu\)。

对每个 \(\chi\in Z_\nu^\vee\)，取 \(g_\chi\in B(\mathbb A)\) 满足
\[
           \lambda(q_Bg_\chi)^{-1}=\chi(\lambda)
                  \qquad(\lambda\in Z_\nu).
\]
存在性由 \(q_B\) 满及有限字符群对偶，且 \(\chi=1\) 可取单位元。由
\(R_B(g)M^B_\lambda R_B(g)^{-1}=\lambda(q_Bg)M^B_\lambda\)
可知
\[
             V[\chi]=R_B(g_\chi)V^{Z_\nu}.
\]
定义 \(H(\mathbb A)\) 在 \(V_{B_\nu,\star}[\beta_\nu]\) 上的普通作用
\[
       R_{\delta,\chi}(h)=
          \theta_\delta(d_h)\,R_{B_\nu}(\widetilde b_{h,\chi}),
       \qquad j(\widetilde b_{h,\chi})=g_\chi^{-1} b_h g_\chi .     \tag{51}
\]
由 \(K_\nu\) 正规和 (50) 可取提升且与选择无关。乘法性及光滑性也由 (41)、(50) 立即得到。于是
\[
 \boxed{\quad
    T_\nu(\pi)=\sum_{\chi\in Z_\nu^\vee}\chi(\nu)\,
          \dim\operatorname{Hom}_{H(\mathbb A)}
            \bigl(\pi,(V_{B_\nu,\star}[\beta_\nu],R_{\delta,\chi})\bigr).
         \quad}                                                   \tag{52}
\]
证明只需将 \(L_\pi\) 分解为全部 \(Z_\nu\) 等型。每个 \(M_\lambda^B\) 与 \(H\) 交换，因 \(b_h\in K_\nu\) 且 \(\lambda_v\) 为 \(\nu_v\) 的幂。(51) 即用 (50) 及 \(R_B(g_\chi)\) 搬运得到的作用。有限维性由 S007 §四已知，不需要任何无限 Fourier 反演。更换 \(g_\chi\) 只是更换该同构。特别 (52) 中只出现普通严格分块的表示重数，完全没有定义在其自守重数空间上的其他未定算子。

对任意普通 \(H\) 测试 \(f\)，(52) 亦可将 \(\operatorname{Hom}\) 维数换成 \(\operatorname{tr}R_{\delta,\chi}(f)\)。若希望只用 \(B_\nu\) 上的通常紧支撑测试，可将 \(f\) 的积分经 (51) 变为紧支撑测度后用小紧开幂等左右压缩。具体在 \(H\) 端取 \(f\) 的双不变紧开，(51) 在这一层的固定空间有限维；选 \(B_\nu\) 的一个紧开固定该空间，则压缩不改变迹。阿代尔点上所有需要的提升均可取在紧集中，只须将紧支撑分成有限个小片，在较小紧开像内逐片选代表。也可用开放满射下紧开陪集的逐级细分取连续截面。与紧开幂等卷积后是普通光滑紧支撑函数。

## 三　提升不增加球弱歧义

对 \(B_\nu\) 的任一参数 \(\gamma\)，若在几乎处处与 \(\beta_\nu\) 具有相同球标记，则 \(\gamma\) 可写为 \(\widehat j\gamma_B\)，其中 \(\gamma_B\) 在几乎处处与 \(\beta_B\) 具有相同球标记。这样的 \(\gamma_B\) 的全部选择，模严格共轭，是一个 \(\Lambda_\nu\) 轨。若在指定有限处还要求局部半单头相同，结论亦逐处保持。只用半单标记，可以有 Arthur 对角及任意野分歧。

**证明。** \(1\to\widehat B\to\widehat{B_\nu}\to\widehat N^d\to1\)。投影到 \(\widehat N^d\) 的一次类在几乎处处未歧且 Frobenius 值为余边界。其像在诱导环面对偶中因 Chebotarev 为零，而 S009 §二中的不动部满射说明 \(H^1(\widehat N)\) 注入后者，故原类为零。共轭后可将 \(\gamma\) 放进 \({}^LB\)，得到 \(\gamma_B\)。\(B_\nu\) 与 \(B\) 的对偶有同一导群，故任何共轭元只需在 \(\widehat B\) 的共轭外再乘一个 \(\widehat R\) 中心元。这个中心元的 \(\widehat N^d\) 像不动，其交换差落在 \(\widehat Q\)，全部可取的交换差类由 (44) 恰为 \(\Lambda_\nu\)。地方论证相同，若只取一个好处的 Frobenius 则取 \(\Gamma\) 中的循环子群即可。

在地方，交换差类为 \(\nu_v\) 的某个幂。由于 \(\nu\beta_B\simeq\beta_B\) 是一份**全域**自扭，每个这样的地方幂都保持 \(\beta_{B,v}\)。故由上方的地方共轭可在下方直接恢复 \(\gamma_{B,v}\simeq\beta_{B,v}\)。对好处只需同样地对 Frobenius 作这一步。反向显然。

于是若 \(\beta_B\) 已由球弱类与旧处指定头唯一确定，则 \(\beta_\nu\) 也一样。这种场合只需 \(B_\nu\) 的普通弱类公式，就可通过 (50)–(52) 求全部 \(T_\nu\) 和 (42) 的普通重数。若原弱类含多个严格标记，(52) 仍为精确恒等式，但不能在没有额外分离时将右端换成整弱类之和。
