# R05　球表示有序广义权的计算

本文给出 R03 第 3 节和 R04 式 (4.5) 的一个共同证明。取分裂连通约化群，系数为复数，剩余基数 \(Q>1\)。约定与 R03 相同。\(T\subset B\subset L\) 都是对偶群一侧的群，\(\Phi^+\) 为正根。取正 Bernstein 代数 \(A=\mathbb C[T]\) 及 \(R=A^W\)。\(H\) 为 Iwahori–Hecke 代数，\(\epsilon=e_K\) 为超特殊平均幂等元，采用 \(\mathrm{vol}(I)=1\) 及
\[
 \theta_\lambda=Q^{-\ell(t^\lambda)/2}1_{It^\lambda I}
 \qquad (\lambda\text{ 优势}).
\]

## 1　公式

设 \(V\) 为中心值 \(Wa\) 的球简单 \(H\)-模，\(a\in T\)，\(p_a\) 是在 \(Wa\) 完备化后 \(A\) 的 \(a\) 分支幂等元。令
\[
 D=Z_L(a)^\circ,\quad B_D=D\cap B,\quad X=D/B_D,\quad
 E=\mathfrak l(\operatorname{Ad}(a)=Q),\quad E^+=E\cap\mathfrak n_B .
\]
\(E\) 是 \(D\)-模，\(E^+\) 是 \(B_D\)-子模。在 \(X\) 上置
\[
 \mathcal V=D\times^{B_D}(E/E^+),\quad
 d=c_{\rm top}(\mathcal V),\quad \mathcal R=H^\bullet(X,\mathbb C).
\]
以 \(d\) 表示陈类及给出该类的权多项式。对固定非零球向量 \(v\)，作为 \(A\)-循环模有
\[
 \boxed{\quad p_a V\simeq \mathcal R/\operatorname{Ann}_{\mathcal R}(d),
         \qquad \dim p_a V=\operatorname{rank}(\mathcal R\xrightarrow{\times d}\mathcal R).\quad}        \tag{5.1}
\]
生成元是 \(p_a v\)。在右侧 \(\theta_\lambda\) 作用为乘以
\(a^\lambda\exp(c_1(D\times^{B_D}\mathbb C_\lambda))\)。这里固定特征类映射把权送到相应线丛的第一陈类，不作对偶，全文同此约定。

若 \(E\) 有开 \(D\)-轨道，固定其中的 \(e\)。令
\[
 F_a(e)=\{gB_D\in X:\operatorname{Ad}(g^{-1})e\in E^+\},
       \qquad A_e=\pi_0 Z_D(e).
\]
则还有
\[
 \boxed{\quad p_a V\simeq H^\bullet(F_a(e),\mathbb C)^{A_e},
         \qquad p_a V\ne 0\ \Longleftrightarrow\ F_a(e)\ne\varnothing .\quad}                         \tag{5.2}
\]
这里已忘掉分次，\(A\) 的作用由 (5.1) 限制。\(Z_L(a)\) 本身无需连通。公式 (5.1) 不要求存在开轨道。

## 2　Macdonald 配对

由 Bernstein 基底，\(H\epsilon=A\epsilon,\ \epsilon H=\epsilon A\)。由于 \(V\) 简单，\(V=Av\) 且 \(\epsilon V=\mathbb Cv\)。若 \(u\in V\) 满足 \(\epsilon A u=0\)，则 \(\epsilon H u=0\)，由简单性得 \(u=0\)。所以 \(p_a V\) 是局部配对
\[
   (f,g)\longmapsto \epsilon p_a f g \epsilon\big|_{\epsilon V},
   \qquad f,g\in\widehat A_a                                                   \tag{5.3}
\]
除去根基得到的循环模。这里 \(\widehat A_a\) 是有序点的形式局部环。\(A\) 在 \(R\) 上有限，按 \(R\) 的点完备后是各有序点完备环的直积。有限维模上可以任取这些形式芽。

写 \(\epsilon f\epsilon=S(f)\epsilon\)。标准球投影公式为
\[
 S(f)(z)=\frac{1}{W(Q^{-1})}\sum_{w\in W} c(wz) f(wz),\qquad
 c(z)=\prod_{\alpha>0}\frac{1-Q^{-1}z^{-\alpha}}{1-z^{-\alpha}},\quad
 W(y)=\sum_{w\in W}y^{\ell(w)} .                                                 \tag{5.4}
\]
可参见 [Haines–Kottwitz–Prasad, §§1–2, 5.5](https://arxiv.org/pdf/math/0309168)。这里核对取向。用 \(H\epsilon=A\epsilon\) 识别，有限简单反射的未归一生成元按
\[
 T_s f=Q\,s f+(Q-1)\frac{f-s f}{1-z^{-\alpha}}
\]
作用。记 (5.4) 的右边为 \(S_0(f)\)，配对 \(wz,s wz\) 即得 \(S_0(T_sf)=Q S_0(f)\)。且 \(\sum_w c(wz)=W(Q^{-1})\)。这个和的可能极点由反射配对消去，沿任意正则余权射线取一般起点时都有界，故为常数，在正室取极限给出该值。于是 \(S_0(\epsilon f)=S_0(f)\)，而 \(\epsilon f\) 为 \(W\)-不变，故 \(S_0(\epsilon f)=\epsilon f\)（在多项式表示中）。这证明 (5.4)。例如平凡表示的唯一有序点为优势排列。式 (5.4) 为 \(R\)-线性等式，因而可在完备化后使用。

记 \(W_a=\{w:wa=a\}\)，\(W_D=W(D,T)\)，
\[
 \Phi_D^+=\{\alpha>0:\alpha(a)=1\},\qquad
 \Delta(u)=\prod_{\alpha\in\Phi_D^+}\alpha(u),\qquad
 d(u)=\prod_{\substack{\alpha>0\\\alpha(a)=Q^{-1}}}(-\alpha)(u).
\]
最后一个乘积确为 \(\mathcal V\) 的陈根之积，因为商空间的权恰好是这些负根。在 \(z=a\exp u\) 的形式邻域内有
\[
                 c(a\exp u)=b(u)d(u)/\Delta(u),\qquad b(0)\ne0                    \tag{5.5}
\]
且 \(b\) 为正则形式幂级数。分子及分母中发生的一阶消去均由指数函数在零处的一阶展开得到。

求 (5.3) 时，只有 \(w\in W_a\) 留下。把它们按左作用 \(W_D\) 的轨道 \(W_D w'\) 分组。记 \(\widetilde f(u)=f(a\exp u)\)，\(\widetilde g\) 同理。每组的和恰好是
\[
 \left(\frac{\operatorname{Alt}_{W_D}(d b\widetilde f\widetilde g)}{\Delta}\right)(w'u).
\]
这个商在形式原点正则，因为交替幂级数被每条反射超平面的线性方程整除。故各组在原点的值相同，给出非零因子 \([W_a:W_D]\)。这样处理也包括不连通中央化子的情形。

令 \(\mathrm{cl}\) 为权多项式到 \(\mathcal R\) 的特征类同态，可延伸到形式幂级数。由旗簇的环面不动点积分公式，
\[
 \left.\frac{\operatorname{Alt}_{W_D} P}{\Delta}\right|_0
          =(-1)^{\dim X}\int_X \mathrm{cl}(P).
\]
确实在 \(wB_D\) 处分子为 \(wP\)，切空间的等变欧拉类为 \(w((-1)^{\dim X}\Delta)\)，只需保留次数为 \(\dim X\) 的齐次项。也可由 Borel 的余不变式表示直接验证。故 (5.3) 为一个非零常数乘以
\[
            \int_X d\,\mathrm{cl}(b)\,\mathrm{cl}(\widetilde f)\,
                                              \mathrm{cl}(\widetilde g).
\]
\(\mathrm{cl}(b)\) 可逆，\(\mathrm{cl}\) 满射，Poincaré 对偶给出 (5.1)。

## 3　开轨与不变圈

考虑关联簇的真映射
\[
 r:Y=D\times^{B_D} E^+\longrightarrow E,\quad
             [g,v']\longmapsto\operatorname{Ad}(g)v'.
\]
事实上 \(Y\) 为 \(X\times E\) 的闭子丛。若像不含开轨道，\(e\) 给 \(\mathcal V\) 的处处非零截面，故 \(d=0\)。若含开轨道，则 \(r\) 支配。总空间光滑，由一般光滑性及等变性，在开轨道上处处光滑。因此 \(F_a(e)\) 是该截面的光滑零簇，余维为 \(\mathrm{rank}\,\mathcal V\)，基本类对偶为 \(d\)。只要它非空，取充足类的恰当次幂积分即知 \(d\ne0\)。这足以证明出现判据，无需不变圈定理。

为得到精确向量空间，令 \(i:F_a(e)\to X\) 为包含。复数上全局不变圈定理应用于 \(r\) 在开轨道的限制，取 \(Y\) 的光滑射影紧化。紧化的上同调对纤维的限制像是单值作用不变子空间。该像经 \(H^\bullet(Y)=H^\bullet(X)\) 分解，后者的限制像又必为单值不变，故
\[
             \operatorname{im}i^*=H^\bullet(F_a(e))^{A_e}.
\]
这里开轨道为 \(D/Z_D(e)\)，纤维丛为相伴丛。\(D\) 连通保证基本群满射到 \(A_e\)，而 \(Z_D(e)^\circ\) 在上同调上平凡。紧化可先把向量丛射影化，再在开轨道逆像的补上解消边界。由有限群平均，纤维 Poincaré 配对在不变子空间上仍然完美。结合
\[
            \int_X d\, u v'=\int_{F_a(e)} i^*u\,i^*v'
\]
得 \(\ker i^*=\operatorname{Ann}(d)\)。这给出 (5.2)。

## 4　Arthur 形的有序权

设 \(a\) 有 Arthur 形，即
\[
             a=h(\sqrt Q)c,\qquad h(z)=\phi(\mathrm{diag}(z,z^{-1})),
       \qquad c\in Z_L(\phi)\ \text{紧半单}.
\]
把 \(h,c\) 放在 \(T\) 内。这可以通过 \(D\) 共轭做到，因为 \(h\) 在 \(Z_L(a)^\circ\) 中，且 \(c=a h(\sqrt Q)^{-1}\)。记 \(\mathfrak l_j\) 为 \(h\)-权 \(j\) 空间，\(e\) 为三元组的升算子，\(\mathcal O=Le\)。有
\(E=\mathfrak l_2^c,\ \operatorname{Lie}D=\mathfrak l_0^c\)，且 \([\operatorname{Lie}D,e]=E\)，由每个 \(\mathfrak{sl}_2\) 串的权零到权二满射和取半单 \(c\) 的不变得到。故 \(De\) 是开轨道。于是
\[
   p_a V\ne0 \quad\Longleftrightarrow\quad
                  \mathfrak n_B\cap E\cap\mathcal O\ne\varnothing .             \tag{5.6}
\]
为核对反向，取 \(\mathfrak l_2\) 上的多项式
\[
   D_h(X)=\prod_{j>0}
     \det\big((\mathrm{ad}\,X)^j:\mathfrak l_{-j}\longrightarrow\mathfrak l_j\big)^j .
\]
在 \(e\) 处每个行列式都非零。在 \(\mathfrak l_2\cap\mathcal O\) 中的每个 \(X\) 处同样如此，因为 \((\mathrm{ad}\,X)^j\) 的总秩等于 \((\mathrm{ad}\,e)^j\) 的总秩，而后者在每个权块 \(\mathfrak l_k\to\mathfrak l_{k+2j}\) 上已达可能的最大秩。后一事实由 \(\mathfrak{sl}_2\) 权串的嵌套区间得出。若 \(X\in E\) 且 \(D_h(X)\ne0\)，则 \([X,\mathfrak l_0]=\mathfrak l_2\)，再取 \(c\) 的不变知 \([X,\operatorname{Lie}D]=E\)。故 \(X\) 属于唯一开轨道。这也涵盖 \(E=0\)。

若 \(p_aV\ne0\)，则对于每个优势 \(\lambda\in X^*(T)\) 有
\[
                         |a^\lambda|\ \ge\ 1 .                                  \tag{5.7}
\]
具体地，\(D_h(\operatorname{Ad}(z)X)=z^\gamma D_h(X)\)，其中
\[
                         \gamma=\sum_{\alpha\in\Phi}\langle\alpha,h\rangle\alpha .
\]
由 (5.6) 可取一个在 \(E^+\) 上非零的单项式。它的根权之和为 \(\gamma\)，所用的根均为正。将余权按型 \(\sum_{\alpha\in\Phi}\alpha\otimes\alpha\) 识别到权，导群上的这个型正定，各正根的逆像为相应正余根的正倍数。\(h\) 由 \(\mathrm{SL}_2\) 给出，在导群内。因此 \(h\) 在正余根锥中。结合 \(c\) 紧可得 (5.7)。这里的行列式也见 [GAE, 式 (8.6)](https://github.com/openai/math/blob/main/preprints/Global-Arthur-Enhancements-of-Cuspidal-Excursion-Parameters-October-5-2026/manuscript.pdf)。

综上，R03 引理 3 和 R04 式 (4.5) 得证。这里不涉及几何 Langlands 对 Iwahori 线丛的选择，也不使用局部非球表示的分类。将此判据用于另一种构造的旗型投影时，仍须验证投影之间的相容性。
