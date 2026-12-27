# S054　外型局部增强的虚整提升和全域矩阵的闭轨值

设 \(G/k\) 为 S052 的比较群在任一局部域的形式，\(\Gamma\) 表该处的图群或绝对群，\(L_\ell=\overline{\mathbf Q}_\ell\)，\(\mathscr D=D\rtimes\Gamma\) 的图因子取有限商。固定完整温头 \(\Phi=(u,\iota)\)，Weil 部惰性有限、Frobenius 半单有界。写
\[
 \begin{split}
 \lambda(a)&=\iota(\operatorname{diag}(a,a^{-1})),\quad
 N=d\iota(e_{12}),\quad r(w)=u(w)\lambda(|w|^{1/2}),\\
 R&=C_D(r),\quad C=C_D(\Phi),\quad
 C^+=\{s\in K:\exists d\in Z(D),\ sd\in C\},\quad A=\pi_0 C^+ .
 \end{split}
\]
\(K=D_{\rm der}\) 单连，\(E=Z(K)\)。取 \(\omega\in X^*(Z(D))\)，\(h=\omega|_E\)。几何取向以从中性到基本层 \(b=b_\omega\) 的标签为准。若普通行按 O039 的逆字读，局部名字统一换对偶，不逐个挑选。给 \(\rho\in\operatorname{Rep}(A,h)\)，则
\[
                 \widetilde\rho(sd)=\rho(s)\omega(d),
              \qquad s\in C^+,\ sd\in C                         \tag{207}
\]
定义 \(C\) 表，中央 \(Z(D)^\Gamma\) 作用为 \(\omega|\)。确 \((s,d)\mapsto sd\) 的核为 \(\{(e,e^{-1}):e\in E\}\)，上式在核上平凡。这里用的是 \(C^+\)，允许 \(s\) 自己只在模中心后固定 \(\Phi\)。


## 一　整提升及幂等

存在有限个 \(R\) 表 \(E_j\) 和整数 \(a_j\)，满足
\[
    [\widetilde\rho]=\sum_j a_j[E_j|_C],\qquad
        Z(D)^\Gamma|_{E_j}=\omega|_{Z(D)^\Gamma}.                 \tag{208}
\]
且每个 \(E_j\) 都是某一**绝对**中央字为 \(\omega\) 的 \(D\) 表 \(W_j\) 在 \(R\) 上的直和项。

证明沿原 L318 (637)，指出图作用所在。用 \(\mathscr D\) 的忠实表示，Frobenius 作用的不同绝对值分出 \(\lambda\) 权空间，有界部分保持各权。因此
\[
      R=C_D(u,\lambda),\qquad
 \{X:\operatorname{Ad}(r(w))X=|w|X\}
                 =(\operatorname{Lie}C_D(u))_2=\mathscr V.
\]
图不必在 Frobenius 上平凡。\(R\) 约化，允许不连通。轴的 \(\mathfrak{sl}_2\) 分解给
\(\operatorname{ad}N:\operatorname{Lie}R\to\mathscr V\)
满射，且固定 \(N,\lambda\) 的 \(R\) 元固定完整轴，故开轨 \(R\cdot N=R/C\)。在其上延拓 \(\widetilde\rho\) 的齐性丛，取 \(-\lambda\) 分次的极小等变自由解消。详言之，从开推前的局部有限全局截面中取有限维 \(R\) 子模在开轨生成，以它在 \(L_\ell[\mathscr V]\) 上生成的模为延拓，逐次提升模正次理想的商。每一步由完全可约性取等变截面，Tor 振幅至多 \(\dim\mathscr V\) 保证有限终止。坐标环受 \(Z(D)^\Gamma\) 平凡作用，故全程保持所需权。于 \(N\) 取纤维得 (208)。


关键是 \(R\cap Z(D)=Z(D)^\Gamma\)。故 \(E_j\) 延为 \(RZ(D)\) 的表，在 \(Z(D)\) 处取字 \(\omega\)。此群仍约化，按正则函数的限制和完全可约性，取一个 \(D\) 表含该直和项，再只取其 \(\omega\) 绝对权即得 \(W_j\)。固定 \(R\)-投影 \(e_j\)。以有限惯性像的生成元和 Frobenius 选 \(\gamma_i\)，使 \(C_D((r(\gamma_i)))=R\)，轨道闭。可按 [S048 (185)、(189)](S048-finite-excursion-algebra.md) 取
\[
        f_j:\prod_i D\delta_i\to\operatorname{End} W_j,\qquad
                     f_j((r(\gamma_i)))=e_j .                     \tag{209}
\]
其中 \(\delta_i\) 是 \(\gamma_i\) 的图分量。

在 HP 的动机换底范畴上，局部矩阵 \(\mathcal F_j\) 由 (189) 的锚腿表达式定义。用 [MG，定理 6.1–6.2](https://people.mpim-bonn.mpg.de/scholze/MotivicGeometrization.pdf) 的局部谱作用或原 L318 §二 的矩阵乘法证明，\(f_j\) 的特征多项式各系数为标量游程。在普通不可约 \(g\) 的开延拓 \(P=i_{1,!}g\) 上，若头为 \(r\)，它们按 \(r\) 取值。若使用中心格商，开层普通 \(g\) 的零次自同态向忘却后单射，故同一标量仍成立。由 Cayley–Hamilton，如 \(d_j=\dim W_j\)，有
\[
               \mathcal F_j^{d_j}(\mathcal F_j-1)^{d_j}=0
                       \quad\text{在 }T_{W_j}P\text{ 上}.           \tag{210}
\]


这里 \(W_j\) 本身可不延为 \(\mathscr D\) 表。按 S053 取诱导表的几何直和项，固定在共同纤维，仅辅助腿沿 Weil 元移动。矩阵乘法是将两套辅助腿沿同一元张量，锚腿作评价，故 (210) 的推导不需给 \(W_j\) 本身附加 Weil 结构。取广义一幂等即得紧对象 \(A_j(g)\)。以 \(a_j\) 取虚和后定义
\[
         m^g_{\pi,\rho}
            =\sum_j a_j\,{\rm EP}_{J_b/\Xi}(i_b^*A_j(g),\pi),
                                                                    \tag{211}
\]
与 L318 (639) 同义。紧性沿原 L315–316 的局部论证，在动机上使用的地方群结果为 [HP，附录 B](https://math.mit.edu/~sdlh/papers/hp.pdf#page=57)。若指定的 \(g\) 未在中心格上平凡，先同扭使其平凡，或用后面的整族。此处尚未断言 (211) 为置换。

## 二　任意全域中央化群下的局部代值

设 \(\sigma:\Gamma_F\to\mathscr D\) 为算术椭圆头，\(S=C_D(\sigma)/Z(D)^\Delta\)。在所用处令 \(r\) 为实际 \(\sigma_v\) 的 Weil 半单化，假定对应的 Weil–Deligne 对 Frobenius 半单化后具有给定温轴。则轴可选为受整个 \(C_D(\sigma)\) 固定，而且对任意 \(t\in C_D(\sigma)\) 有
\[
 \operatorname{tr}\big(W_j(t) f_j((\sigma_v(\gamma_i)))\big)
                    =\operatorname{tr}(t\mid E_j).                 \tag{212}
\]
同式对 \(f_j\) 的幂成立，及对 \(p(f_j)\) 在 \(p(0)=0,\ p(1)=1\) 时成立。未要求 \(S\) 交换。


证明。写下实际 Weil 元时，固定惯性幺幂的生成元 \(N\) 及 Frobenius 的 Jordan 分解。\(C_D(\sigma)\) 固定 \(N\)，中央化 \(r\) 和 Frobenius 的幺幂部 \(u_0\)。取 \(N\) 的 \(\mathfrak{sl}_2\) 三元组，要求 \(r(w)\) 作用后补回 \(N\) 及降元的缩放，且受 \(C_D(\sigma)\) 固定。存在性沿 R332 §一，三元组空间是幺幂根基的单齐性空间，上述作用的闭包由彼此交换的两个约化群给出，含图分量，仍约化。分层对向量群消去一次余圈可取不动点。第一组作用确可取其代数闭包，因缩放是 \(r\) 对 \(L_\ell N\) 的字；若 \(N=0\) 直接取平凡轴。

沿该轴 \(\lambda(a)\) 令 \(a\to0\)，\(N\) 缩为零。\(u_0\) 中央化 \(N\)，在此极限下趋向中央化轴的幺幂元 \(u'_0\)，因为 \(\operatorname{Lie}C_D(N)\) 的轴权非负，零权恰为轴中央化 Lie 代数。它仍与 \(r,C_D(\sigma)\) 交换。两者共同中央化群的单位部约化，含 \(u'_0\)。在其中取 \(u'_0\) 的三元组，将它再次压至幺元。两次变换都逐点中央化 \(C_D(\sigma)\)，故左式的正则迹不变。极限后为 \(r\)，所用局部框按它对齐，得 (212)。若 \(N\) 与 Frobenius 幺幂都零，取第一步以前即得。


## 三　多处张量的中央权消去

取全局精细群
\[
     S^+=\{s\in K:\exists d\in Z(D),\ sd\in C_D(\sigma)\}.
\]
商 \(S^+/E=S\)，各处有 \(j_v:S^+\to A_v\)。沿 §二 的框，对给定 \(s\) 用**同一** \(d\) 及 \(t=sd\) 在各处作 (212)。若 \(\sum_v\omega_v=0\) 在整个 \(X^*(Z(D))\) 上成立，(207)、(208) 给
\[
  \prod_v\sum_j a_{v,j}
    \operatorname{tr}\big(W_{v,j}(t) f_{v,j}(\sigma_v(\gamma_{v,i}))\big)
                       =\prod_v\chi_{\rho_v}(j_v(s)).              \tag{213}
\]
中央因子恰为 \(\prod_v\omega_v(d)=1\)。故右边只依赖 \(t\) 模 \(Z(D)^\Delta\)，即 \(s\) 模 \(E\)。伴随预合成的取向用 \(t^{-1}\) 得逆字。特别在 \(K\) 上未必有真正中央化 \(\sigma\) 的升，也无需各 \(d\) 的选择乘法相容。此处若只要求局部字在 \(E^\Gamma\) 上平衡将不足以给 (213)。

