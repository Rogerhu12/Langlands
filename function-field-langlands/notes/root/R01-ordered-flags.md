# R01　好旗、Bernstein 顺序与常数项的符号

本文是候选证明的一部分。先只讨论分裂半单群。用 GAE 表示 [Global Arthur Enhancements of Cuspidal Excursion Parameters](https://github.com/openai/math/blob/main/preprints/Global-Arthur-Enhancements-of-Cuspidal-Excursion-Parameters-October-5-2026/manuscript.pdf)，用 FFD 表示 [Ramanujan–Arthur Decompositions of Cuspidal Functions at Full Finite Level](https://github.com/openai/math/blob/main/preprints/Ramanujan-Arthur-Decompositions-of-Cuspidal-Functions-at-Full-Finite-Level-September-24-2026/paper.pdf)。本文使用 GAE §4–6 的相容柱形迹模型，包括其 §4 中的构造，未在此重证。引理 1、3 为通常的代数论证。引理 2 解释需要从该构造读取的额外相容性。

令局部域的剩余基数为 \(Q>1\)，复对偶群为 \(L\)。保留 FFD §§2,5 的 Hecke 约定。取和正根相容的 Iwahori \(I\)，\(H_I\) 的正 Bernstein 元在优势 \(\lambda\) 处为
\[
 \theta^+_\lambda=Q^{-\ell(t^\lambda)/2}1_{It^\lambda I},\qquad
 t^\lambda=\lambda(\varpi).
\]
平凡表示的有序权在优势方向上读 \(Q^{\langle\rho,\lambda\rangle}\)。\(K\) 为相容的超特殊子群，\(e_K\) 为平均幂等元。以下 \(t\in L\) 半单，\(H=Z_L(t)\) 连通，采用 GAE Lemma 3.1 允许的切片。设
\[
 t=c\,m(Q^{1/2}),\quad m=\phi|_{\mathbb G_m},\qquad
 c\in Z_L(\phi),\quad c\text{ 半单且紧},
\]
其中 \(\phi:\mathrm{SL}_2\to L\)，取对角 \((z,z^{-1})\)。\(E=\mathfrak l(t,Q)\) 为 \(\mathrm{Ad}(t)\) 的 \(Q\) 本征空间。令 \(e_0\) 为 \(\phi\) 的升算子。由 \(\mathfrak{sl}_2\) 理论 \(He_0\) 在 \(E\) 中开稠密，\(m\) 在 \(H\) 中居中，且 \(E\subset\mathfrak l(2,m)\)。零轴也允许，此时 \(E=0\)。对 \(t\)-不动的 Borel \(B\) 定义旗型 \(b\) 为其在 \(\mathcal B^t\) 中的连通分支。称 \(b\) 好，如果
\[
 \mathfrak n_B\cap He_0\ne\varnothing .
\]
其余称坏。用 \(B\) 的正根标记抽象 Cartan，记 \(t_B\) 为 \(t\) 在此标记下的有序值。不同型正好给不同有序值，因为 \(H\) 连通。

## 引理 1　好旗落在闭锥内

若 \(b\) 好，则对所有优势权 \(\lambda\in X^*(\widehat T)\) 有 \(|t_B^\lambda|\ge 1\)。更精确地，若相等，则在该旗的开轨交集中，有一个升算子属于由 \(\lambda\) 的正交根生成的 Levi 李代数。

取 \(T\subset B\) 同时含 \(t,m\)，令 \(\mathfrak l_j\) 为 \(m\) 权 \(j\) 空间。采用 GAE 式 (8.6) 的多项式
\[
 D(X)=\prod_{j>0}\det\big((\mathrm{ad}\,X)^j:\mathfrak l_{-j}\longrightarrow\mathfrak l_j\big)^j .
\]
其在 \(e_0\) 处非零，且在 \(E\) 上的非零集就是开轨。后一个结论可直接验证。给 \(D(X)\ne0\)，\((\mathrm{ad}\,X)^2:\mathfrak l_{-2}\simeq\mathfrak l_2\) 推出 \([X,\mathfrak l_0]=\mathfrak l_2\)，再取 \(c\) 的固定子空间得 \([X,\mathfrak h]=E\)。在 \(E\) 上有
\[
 D(\mathrm{Ad}(a)X)=\gamma(a)D(X),\qquad
 \gamma=\sum_{\alpha\in\Phi}\langle\alpha,m\rangle\alpha,\quad a\in T .
\]
故 \(\gamma\) 是正定 Weyl 不变型下 \(m\) 的像。由于在 \(E\cap\mathfrak n_B\) 上此多项式不恒零，有一个仅含正根坐标的非零单项式。它的根权之和就是 \(\gamma\)，所以 \(m\) 是相应正余根的非负实组合。与优势权配对即得结论。等号时单项式中所有根都与该权正交，限到这些根的空间上仍有非零值。证毕。

## 引理 2　两种幂等元的比较

把 \(H_I\) 在中心点 \(Wt\) 处完备化。GAE Theorem 6.8 中分解 \(P=\bigoplus_b P_b\) 对应的幂等元记作 \(p_b\)。用于此分解的自对偶同构取 GAE §5.2 的逐旗真推自对偶。则存在同一个可逆元，将这列幂等元同时共轭为正 Bernstein 子代数中分离有序点 \(t_B\) 的幂等元。若更换模型的同构，只需保留相应双边理想相同这一结论。

证明分以下几步。

1. 先在未取切片的相干 Springer 模型看作用。采用 [Bezrukavnikov](https://arxiv.org/pdf/1209.0403) §3.3 的 Wakimoto 约定 \(J_\lambda=\nabla_{t^\lambda}\)（优势 \(\lambda\)），负室则为标准延拓。由其 §§4.1–4.2 的线丛作用及下降到 Iwahori 双边版本的张量相容性，几何像是 Springer 解消对角上的相应等变线丛。若选择相反的正根，下面把正负室互换。带 Weil 作用的比较只需在迹单位自同态上进行。GAE Proposition 4.8 的增强与原等价在纯 IC 生成元及其 Weil 映射上相同。单位的迹特征对三角可加（GAE Lemma 5.2），故两者对每个混合 Wakimoto 核的特征相同，亦可按 GAE Lemma 4.9 对混合逐项比较。一个对角线丛的几何自同态代数在零次只有标量。事实上对角推前是心内对象，次数零自同态为 Springer 解消上不变正则函数，等于常数。这使其 Weil 结构与自然结构至多相差标量。
2. 对角线丛的迹特征在 Springer 旗上就是对应的 holonomy 字。按 GAE §5.2 的二段旋转公式，在闭合箭头 \((s,N,B)\) 上，线丛的起点沿该箭头移到终点，求迹给出 \(s\in B\) 在该线纤维的标量。也可只在正则半单且无 \(Q\) 共振的稠密开集计算。那里 Springer 映射为 Weyl 标记的有限 étale 覆盖，线核逐页给上述标量。这个计算确定全局自同态，因为 GAE Lemma 5.2 的代数 \(H_I\) 对中心无挠，由 Bernstein 自由基及群代数对不变环无挠即得。旗上的正则标量本身定义全局自同态，故可以比较。
3. 说明正室选择及标量。若所得为负室 Bernstein 元 \(\theta^-_\lambda\)，用
\[
 \theta^+_\lambda=T_{w_0}\theta^-_{w_0\lambda}T_{w_0}^{-1}
\]
同时共轭。此式在优势 \(\lambda\) 上来自两边长度可加及 \(w_0t^{w_0\lambda}=t^\lambda w_0\)，然后按乘法延伸。因此经同一共轭，正 Bernstein 代数按旗的抽象 Cartan 标记 \(s_B\) 作正则标量。其有序值是 \(s_B\) 的代数函数，因为每一生成元来自一条线丛，允许按标号乘常数。对任意正则一般 \(s\)，中心值是 \(W(zs)\)，其中 \(z\) 是 GAE 式 (5.3) 的中心校正。故在抽象 Cartan 上这个有序值恒为 \(w(zs_B)\)，其中 \(w\) 为同一个 Weyl 元。这里用到 Cartan 不可约，有限个闭图的并覆盖它，必有一个图包含全部。计算发生在固定地方的整个抽象 Cartan 上，不随中心点改变。
4. 在同一地方改用标定点 \(zs=m_{\rm prin}(Q^{1/2})\)，其中 \(m_{\rm prin}=2\rho^\vee_L\)。此点正则，伴随中心化子连通且无非平凡中央自扭。切片及旗分解适用。此时开轨为简单正根坐标全非零的向量，唯一好旗是标准正旗。平凡表示是球简单模，所有坏旗幂等元都作用为零。理由同 GAE Lemma 8.5，若有坏旗贡献，球角经过该旗的某个复合在简单球线上非零，但复合为与 \(e\) 无关的不变函数，在 \(u=1\) 的开轨上因中间对象缺支撑而为零。平凡表示的正 Bernstein 权恰为该标定点的优势排列，所以 \(w=1\)。
5. 返回一般切片。旗上 \(s\) 的有序值在 \(u\) 的幺幂纤维上正是各 \(z^{-1}t_B\)。完备化后不同有序点的幂等分解因此就是旗型分解。对偶逐个旗型进行，因为单位来自真推，源的对偶线已在 GAE §5.2 抵消，随后 GAE Proposition 6.5 的 Koszul 计算也按这些分支进行。将相反代数和共轭一并转回，仅改变同时共轭的可逆元。证毕。

## 引理 3　对偶中的常数项指数

设 \(U\) 是一个球向量 \(v\) 生成的光滑 \(G(F_x)\) 表示，球中心在 \(v\) 上为有限阶广义 \(Wt\)。若 \(U^I\) 的有序权全为好旗的值，则对任意标准抛物 \(P=MN\)，在 \(P\) 的正中心余权 \(\lambda\) 上，归一化 Jacquet 模的 \(\lambda(\varpi^{-1})\) 特征值模均至多一。若 \(v\) 是对一个右平移自守函数空间的线性泛函，且它消掉 \(e_K H_I(\sum_{b\ {\rm bad}}p_b)U_{\rm test}^I\)，则相同结论成立。

事实上 \(U\) 是球紧诱导在固定有限重中心特征处的商，有限长，且均在非分歧环面主系列 Bernstein 分支中。Iwahori 固定向量到极小 Jacquet 的紧环面不变向量是同构。在优势元处，模掉上三角幺根后，Hecke 求和中的项相等，指数为 \(Q^{\ell(t^\lambda)}\)，两个归一化分别给 \(Q^{-\ell(t^\lambda)/2}\)。所以正有序值恰读归一 Jacquet 在 \(\lambda(\varpi)\) 处的值。一般旗用 Jacquet 传递性，所有 Levi 成分都在环面主系列分支，故极小 Jacquet 不丢失任何中心指数。引理 1 给出不等式。

泛函情形，\(U^I=H_Iv\)，因为 \(e_I C_c(G(F_x))e_K=e_I H_I e_K\)。作用移到测试侧用反自同构 \(f(g)\mapsto f(g^{-1})\)。此反自同构把 \(\theta_\lambda^+\) 送到 \(\theta^-_{-\lambda}\)，所以对偶的优势值由原侧在 \(-w_0\lambda\) 处的值给出。该权仍优势。坏旗双边理想被泛函的全部 Iwahori 平移消掉，故仍有相同的模不等式。证毕。

**验证范围。** 引理 2 最敏感之处是线丛作用随 [Bezrukavnikov](https://arxiv.org/pdf/1209.0403) 的 §10 下降到双 Iwahori 版本。本文暂以这一相容性为输入，另作复核。三个结论仅控制一处的指数，没有由此假定整体正性或稳定化。
