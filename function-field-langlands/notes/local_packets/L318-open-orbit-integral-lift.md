# L318　开轨的增强及其紧复形提升

本文采用主线提出的开轨提升。它只给紧复形的**虚**整提升。设 \(G\) 分裂、中心连通，\(D=\widehat G\)，\(K=D_{\rm der}\) 单连，\(Z=Z(K)\)。\(\Phi=(u,\iota)\) 是完整温和参数，有界 Weil 部 \(u\)，Deligne 部 \(\iota\)，未假定椭圆。置
\[
 \begin{split}
   \lambda(a)&=\iota\left(\begin{smallmatrix}a&0\\0&a^{-1}\end{smallmatrix}\right),
   \qquad N=d\iota\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right),
   \qquad r(w)=u(w)\lambda(|w|^{1/2}),\\
   R&=C_D(r),\qquad C=C_K(\Phi),\qquad S=\pi_0 C,\qquad
   V=\{X\in\operatorname{Lie}D:\operatorname{Ad}(r(w))X=|w|X\ \forall w\}.
 \end{split}
\]
反向的绝对值约定同时倒转对角轴和取升降元即可。取一基本权 \(\omega\in X^*(Z(D))\)，其限制给 \(h=\omega|_Z\)。这里 \(h\) 先用几何 Hecke 方向，后文统一调向。给定 \(\rho\in{\rm Irr}(S,h)\)，含义为所有 \(z\in Z\) 的像按 \(h(z)\) 作用。将之膨胀到 \(C\)，再以 \(\omega\) 延拓到 \(C_D(\Phi)=C Z(D)\)，得 \(\widetilde\rho\)。

## 1　整提升

有有限个中央权 \(\omega\) 的代数 \(R\) 表 \(E_j\) 和整数 \(a_j\)，使
\[
                  [\widetilde\rho]
               =\sum_j a_j[E_j|_{C_D(\Phi)}].                        \tag{637}
\]
证明如下。有界性和 Frobenius 各权的绝对值分离表明
\(R=C_D(u,\lambda)\)，\(V=(\operatorname{Lie}C_D(u))_2\)，下标按 \(\lambda\) 计。第一式可在一份忠实表示上取 Frobenius 的各绝对值空间，第二式用伴随表示；零次方向才有绝对值一。尤其 \(R\) 约化，允许不连通。\(\operatorname{ad}N:(\operatorname{Lie}C_D(u))_0\to V\) 由 \(\mathfrak{sl}_2\) 分解满，故 \(R\cdot N=O\) 开。稳定子正是 \(C_D(\Phi)\)。确其元素已保 \(\lambda\) 及 \(N\)，而同 \(N,\lambda\) 的降元唯一，两降元之差在权 \(-2\) 上被 \(\operatorname{ad}N\) 消掉，必为零。

在 \(O\) 取 \(\widetilde\rho\) 的齐性丛 \(\mathcal V\)。将其开推前到仿射 \(V\) 得等变拟凝聚层，故由全局截面生成，且全局截面为局部有限有理 \(R\) 模。因 \(O\) 拟紧，取有限多个截面在 \(O\) 上生成，再取含它们的有限维 \(R\) 子模。在 \(L[V]\) 上生成的子模 \(M\) 是有限生成等变延拓。\(Z(D)\) 在其上按 \(\omega\) 作用。按 \(-\lambda\) 分次，\(L[V]\) 在正次数生成，每次有限维且零次仅常数。分次与 \(R\) 相容，因 \(\lambda\) 在 \(R\) 的中心。选 \(M/L[V]_+M\) 的等变分次截面（特征零完全可约），以之作自由覆盖，迭代于核。所得极小分次解消有限，因与原点张量后微分全零，且高于 \(\dim V\) 的 Tor 消失，后一项直接由原点的 Koszul 解消。于是各项为 \(L[V]\otimes E_j\)，取 \(N\) 处纤维给 (637)，在开集上 \(\mathcal V\) 局部自由故无高次 Tor。若 \(V=0\) 直接取原表。

## 2　矩阵游程

在 L315–317 的 HP 换底范畴上取中性开层对象 \(P=i_{1,!}g\)，其中 \(g\) 为分裂泛件，头为 \(r\)。物理分裂中心有正秩时用 L316 的商，\(g\) 直接取商群普通对象。要求 \(\Xi\) 在 \(g\) 上平凡，可按 L319 预先选定。以下不要求 \(r\) 椭圆。

逐个令 \(E=E_j\)。取中央权 \(\omega\) 的 \(D\) 表 \(W\) 包含 \(E\) 作为 \(R\) 子表，方法同 L302 §1，把 \(R\) 的正则函数从 \(D\) 限制得到，再取有限直和、直和项和中央权。固定等变幂等元 \(e:W\to W\) 投到该 \(E\)。选有限元组 \(\gamma_i\) ，其 \(r(\gamma_i)\) 生成像，取有限惯性像生成元和 Frobenius 即可，均可取自标准离散稠密 Weil 子群。该元组的 \(D\) 同时共轭轨闭，因生成群的 Zariski 闭包约化，亦可见其为有限惯性和半单 Frobenius 某次幂生成的对角化群的有限扩充。由 L274 §2 等变延拓有
\[
            f:D^I\to{\rm End}(W),
                     \qquad f((r(\gamma_i)))=e.
\]
令 \(\mathcal F=\mathcal F_{W,f,\gamma}\) 为 L301 §2 算子。

在 \(T_WP\) 上
\[
               \mathcal F^{d}(\mathcal F-1)^{d}=0,
                              \qquad d=\dim W.                       \tag{638}
\]
确矩阵函数的乘法在 \(\mathcal F\) 上成为合成，标量不变函数则为游程中心作用。可由 [MG Theorems 6.1–6.2](https://people.mpim-bonn.mpg.de/scholze/MotivicGeometrization.pdf) 谱作用直接沿离散 Weil 元组拉回，矩阵丛自同态在作用后就是 L274 的分腿表达式；也可用锚腿在同一分腿展开两项，先后插入等于相同 Weil 元在辅助表示张量积之上的联合作用，用有限维矩阵系数的 Peter–Weyl 分解得同一矩阵关系。对 \(f\) 作 Cayley–Hamilton，特征多项式各系数都是不变函数。在 \(P\) 上按 \(r\) 代值，因中性层上的比较仅需 MG Corollary 6.3 及 FS 的通常参数，见 L272 §1。标量在 \(T_W\) 上的作用可先在 \(P\) 上作，故特征多项式已是 \(e\) 的特征多项式，得到 (638)。

中心商情形，所有分腿、并合、游程和上述关系按 L316 §1 作 \(D(A)\)-线性换底。特别 Cayley–Hamilton 可以在换底后的分腿表达式上直接验证，仍只用刚性及融合相容。对普通 \(g\) 上中心标量的验证，可以忘掉增广模结构回到原范畴，因为在 \(i_{1,!}g\) 的 \({\rm End}^0\) 上遗忘为单射，两边即商群和原群中同一不可约的普通自同态。因而 (638) 在商范畴也成立，不要求遗忘在任意导出自同态上单射。

取多项式 \(p_j\) 同时满足 \(p_j=0\bmod X^d,\ p_j=1\bmod(X-1)^d\)。于是
\[
                    A_j={\rm im}\bigl(p_j(\mathcal F)
                                      \mid T_WP\bigr)
\]
存在，是中央权 \(\omega\) 分支内紧且可容的对象。确 \(P\) 紧且可容，由 L315、L316，且 Hecke 保这两性质。其虚和
\[
                   A_\rho=\sum_j a_j[A_j]
\]
取于 Grothendieck 群。即使 \(\rho\) 对 \(S\) 不可约，这个构造也不预设 \(A_\rho\) 是单个对象。

记 \(b\) 为该权对应的唯一基本层，\(J=J_b\)。对于其上任意在 \(\Xi\) 上平凡的不可约可容 \(\pi\) 定义
\[
               m_{\pi\rho}=\sum_j a_j\,
                      {\rm EP}_{J/\Xi}(i_b^*A_j,\pi)
                                   \in\mathbf Z.                    \tag{639}
\]
由 L315 §2，层限制紧，故各项有限；需要的只是 \(\pi\) 可容。这里 EP 是 Hom 复形维数的交错和。另有带旁作用的版本，用交错迹取代交错和。在 \(\pi\) 外张一个有限维重数空间时就是 (639) 乘该空间上的迹。

**范围。** (637)–(639) 无须声称几何 Hecke 在完整椭圆 WD 的半单头上保心，亦无须该头的 HJ 精确纤维。\(m_{\pi\rho}\) 现阶段只是整数；非负性与对 (637) 的选择无关均待证明。
