# L264　HKW 的等特征单腿，真局部项只用 FS 的权函子

以下 L264–267 审核并收窄 cc9b/R523。只取 \(k=\mathbf F_q((t))\)、分裂约化 \(G\)，几何腿在 \(S=\operatorname{Spd}C\)，\(C/k\) 完备代数闭。令 \(V\) 为对偶伴随群表示，实际只需 \(\operatorname{Lie}\widehat G_{\rm der}\)。可用分裂 Chevalley 格或分支逐个取整 Weyl 模，固定 \(\sqrt q\)。此处先作 \(\Lambda_n=\mathcal O/\ell^n\mathcal O\)，\(\mathcal O\) 为含所用归一化的有限 \(\mathbf Q_\ell\) 扩张的整数环。每个单一最高权支 \(\mu\) 单独计算。用

* [Fargues–Scholze](https://people.mpim-bonn.mpg.de/scholze/Geometrization.pdf)，下称 FS，特别 VI.3、VI.6–7、VI.11。
* [Hansen–Kaletha–Weinstein](https://arxiv.org/abs/1709.06651)，下称 HKW，重点是 §4、Propositions 5.3.1–2、5.6.2。该文 §6 预设特征零，此处不将其 Theorem 6.5.2 直接用作等特征输入。
* [Fargues, Geometrization of the local Langlands correspondence, an overview](https://www.ms.u-tokyo.ac.jp/journal/32-2-2.pdf)，§1.6.2 末及 §3.3.1。

## 1　最大的开图

在 \(C\) 的 perfectoid 代数 \(R\) 上，\(a\) 为 \(t\) 的像，\(\xi=t-a\)。盘环为 \(B_{\rm dR}^+(R)=R[[\xi]]\)，结构映射送 \(t\) 到 \(a+\xi\)，不能当作常数。由分裂模型，截断 \(J=L_m^+G\) 即 \(C[\xi]/\xi^m\) 上的光滑射流群的解析化、完美化。记 \(Y=\mathrm{Gr}_{\le\mu}\)。取 \(m\) 足大使作用经 \(J\)，如在忠实表示中格被 \(\xi^{\pm h}\) 夹住时取 \(m>2h\)。Satake 物件 \(\mathcal S_{V,n}\) 下降至 \([Y/J]\)。确深核沿各层是加法向量群，取商在有限层对等变导出范畴给全忠实，平凡作用时为等价，由各层同调平凡及 FS VI.4.1 的极限论证。

令 \(T\) 为分裂极大环面，\(J_T=L_m^+T\)，\(N=N_J(J_T)\)，下标 \({\rm sr}\) 指模 \(\xi\) 后强正则半单。有
\[
 \operatorname{In}_S([Y/J])_{\rm sr}
     \simeq [X_*(T)_{\le\mu}\times J_{T,{\rm sr}}/N],
 \qquad
 \operatorname{In}_S(BJ)_{\rm sr}
     \simeq [J_{T,{\rm sr}}/N].                                      \tag{521}
\]
这里 \(N/J_T=W\)，不要求 \(N\) 是半直积。模 \(\xi\) 对角化后逐层以根上 \(1-\alpha(g)\) 的可逆性消去非环面坐标，故右式成立，强正则元素的中央化群为 \(J_T\)。左式还用环面强正则元只固定 \(x_\lambda=\xi^\lambda\)。后者在域上即 HKW Proposition 5.1.2 的无特征限制的格断言。也可在 Iwasawa 分解 \(u\xi^\lambda G(R[[\xi]])\) 中按正根高度逐个消去 \(u\) 的负幂坐标。作为族，按 Fargues Corollary 3.11 整个有界图是经典射流和 Schubert 簇的解析化、完美化，固定点条件为闭的，域点已给同一个约化闭子空间，完美化后即相等。

第二个惯性叠的相对对偶化有 HKW Lemma 4.5.2 的典范平凡化，第一式向第二式的映射有限 étale，故可按此框读特征类。\(J_{T,{\rm sr}}\) 几何连通，因是开环面乘仿射空间。由 HKW Theorem 4.6.1 及随后说明，每个 \(\lambda\) 坐标为真局部项，且对强正则射流 \(g\) 为常数。这样可以把 \(g\) 换成任意 \(t_0\in T(\overline{\mathbf F}_q)\) 的 Weyl 自由点，取在大有限扩张上，阶素于 \(p\)。这里仅在代数闭几何纤维上作此替换。

## 2　对单个 \(t_0\) 用等特征的特殊纤维

可取 \(C\) 为 \(\bar k\) 的完成，剩余体 \(k_0=\overline{\mathbf F}_q\)。其它几何点可基变换，见 HKW Proposition 5.3.1。用 FS VI.6.7 将 \(\mathcal S_{V,n}\) 在 \(\operatorname{Spd}\mathcal O_C\) 上延拓并特化到 \(\operatorname{Spd}k_0\)。这一步的 ULA 性及沿各 Schubert 分层的支撑由 FS VI.6.5–7；权函子沿这一族局部常值且完美，由 VI.6.4。因此特殊纤维的 \(\lambda\)-常数项经 \([\langle2\rho,\lambda\rangle]\) 后仍为单一自由模，秩 \(\dim V[\lambda]\)。权空间识别用 FS VI.7.7、VI.7.13 及 VI.11.1 的固定环面识别，也可先只认同整数秩，再在 \(\mathbf Q_\ell\) 上认权。单腿情形的特殊纤维为 FS 一律记作 \(\mathrm{Gr}^{\rm Witt}\) 的完美簇的 diamond，这里 \(W_{\mathcal O_k}(R)=R[[t]]\)，所以恰为普通仿射 Grassmannian 的完美化。FS VI.7.4 之后、VI.7.5 之前的比较说明上述特殊物件来自其上的代数等变 perverse 层。这就避开了额外假定整 Satake 针定在两个版本中相同。

在这一族中 \(t_0\) 由 Chevalley 常值截面给出，\(k_0\subset\mathcal O_C\)。有界 Grassmannian proper 且空间可表，见 FS VI.2。\(t_0\) 的固定点为不交的 \(\lambda\) 截面。确这些闭截面存在于整个底上，在每个几何点上穷尽固定点，由同一格断言及每个分支坐标 \(t-a\)（特殊处 \(a=0\)）。有限个不交闭截面的并向固定点是闭嵌入，几何点上满，故为同构。HKW Proposition 5.3.1 对 \(t_0\) 的图及每一开闭固定分支适用，因 \(\operatorname{Spd}\mathcal O_C\) 连通，真局部项在两纤维相同。对特殊纤维再用 HKW Proposition 5.3.2，把图上真局部项搬回代数情形。此处 \(c_X^*\) 与 \(f^*,Rf_!\) 相容，故 \(\lambda\)-常数项仍是 \(S_\lambda\) 上的紧支上同调。所有有限层可取为同一 \(\mathbf Z_\ell\) 格在扭系数下的像再扩至 \(\mathcal O\)，因这里可忽略一切 Weil 作用及 Tate 归一，几何 Satake 的等变格与有限层按 FS 相容。

## 3　真局部项的数值

设 \(Z_0\) 为上述特殊纤维有界 Schubert 簇，\(Z_\lambda=Z_0\cap S_\lambda\)，\(S_\lambda\) 为半无限轨。在 \(Z_0\cap\overline S_\lambda\) 及其补去 \(Z_\lambda\) 的闭边界分别作 proper Lefschetz–Verdier 后相减。两边界的共同孤立点局部项可相消，理由是 HKW Proposition 5.6.2 对代数完美簇、素于 \(p\) 阶自同构及整 \(\mathbf Z_\ell\) 复形给真局部项等于茎迹，故在取经过该点的任一稳定闭子簇时不变。这里先用相容的整复形取各有限层的真局部项组成的数，再在 \(\mathcal O\) 中比较及模 \(\ell^n\)；没把只在 \(\mathbf Z_\ell\) 陈述的定理直接套于任意扭系数复形。\(t_0\) 在 \(R\Gamma_c(Z_\lambda,\mathcal S_V)\) 的作用为恒等，因连通环面作用在这个单一次数的等变上同调上。因此最后剩下的唯一固定点 \(x_\lambda\) 给
\[
 \operatorname{loc}_{x_\lambda}(g,\mathcal S_{V,n})
       =(-1)^{\langle 2\rho,\lambda\rangle}\dim V[\lambda]
       =\dim V[\lambda]\quad\text{于 }\Lambda_n .                   \tag{522}
\]
末等号因 \(V\) 过伴随商，权在 \(G\) 协根格。权为零秩的项也按零计算。对 \(\operatorname{Lie}\widehat G_{\rm der}\) 而言，非零权为全部协根，各重数一，零权重数为半单秩。
