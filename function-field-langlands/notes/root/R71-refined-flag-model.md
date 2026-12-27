# R71　按母标记细化的旗与稳定方向

R65–69 所用的独立完整旗很方便，但它的微扰方向还没有反映自守复形 SG82 各个局部标记的顺序。此处改用 [SG73](../spectral_geometry/SG73.md)、[SG74](../spectral_geometry/SG74.md) 的细化旗，并明确在没有共同余权条件时如何使用。最终归一化为 \(\prod_i(-1)^{r_i}/|W(H_{M_i})|\)。以下约定仍有至少 \(\operatorname{rk}L+1\) 处。

## 1　交换旗的方式

在 R62 (62.2) 去掉独立完整旗的图交，改在 \(\widehat A\) 上乘一份 \(H_M/B_M\) 并使 \((z,w)\) 通过 \(w\) 作用在这份旗上。这是恒等作用，图交的结构层等价于张量旗的余切外代数。除去 \(H_M\) 挠子后，\((kP_H,\mathcal F_M)\) 给 \(H/B_H\) 的一份完整旗。因 \(k^{-1}zk\in U_H w\) 且 \(w\in R\)，这份旗必被 \(z\) 固定。按这份旗在 \(H/B_H\) 上选 R56 的小一般扰动。形式上可先把同一完整旗连同仿射变量加到稳定测试的靶上，再由已有母框及细化旗的等变映射拉回稳定开集。整个普通支撑先除母框后仍真于无旗底。

R65 的真性只用了稳定测试的旗被 \(z\) 固定。R62 的有界性只用第一张图的几何变量及固定旗的真性，故未受影响。R63 §1–2 的 \(k_0\) 分支改为 (63.4) 乘 \(H_M/B_M\)，其被 \(w^0\) 逐点固定。此旗连同 \(kP_H\) 正是 \(\mathcal F^{u^0}\) 中相应的分支。R65 §3 的 \(\rho_{\rm ss}\) 有限性依然成立，因为普通解中 \(\rho\) 固定由 \(k\) 搬运的完整旗。\(d=0\) 时稳定性照旧使 \(\rho=1,\eta=1\)。母框的存在使 R61 仍用 \(H'\times H_M\)，不必在非约化抛物上另作整不变量理论。

具体地，若 \(u^0\) 换到一个母标记 \(w^0\)，记该框下 \(H'=Z_H(w^0)\)， \(P_H'=P_H\cap H'\)。设
\[
   \widetilde V=\{(x,\mathcal F): x\in V' ,\
        \mathcal F=kB'_H\in H'/B'_H,\
                      \operatorname{Ad}(k^{-1})x\in V_P^{w^0}\}.
\]
这里 \(B'_H\) 是细化 \(P'_H\) 的 Borel，相对旗为 \(H_M/B_M\)。这是向量丛，投影至 \(V'\) 真。以 \(x=N+v,\ v\in U'\) 拉回得 \(\widehat U\)，记其中 \(x\) 在开轨的开部为 \(\widehat W\)。各标记有相应的 \(k_0\) 搬运，记号中省略。\(\widehat U\) 光滑，因为轨道切向加 \(U'\) 满射于 \(V'\)，在 \(N\) 处由 Deligne 分解，在整片上由收缩得到。这个收缩可用 \(-B\)，因 \(B\) 在 \(H'\) 中，固定 \(N\)，在 \(U'\) 上严格负权。\(B\) 有理时乘公分母。各 \(\widehat W\to W\) 也光滑，其纤维是开轨齐性部分旗及其完整细化。系数 \(\mathscr D_i\) 为母开轨上的 \(D_{R_i}\) 拉回，而不是先推到 \(W_i\) 后的 \(E_{R_i}\)。

## 2　有标记的余权展开

R68 的输入改为
\[
        \widehat X_0=Y_0\times\prod_i\widehat W_i,\qquad
        \widehat X=f^{-1}(0),\qquad \mathscr D=\boxtimes_i\mathscr D_i
                                                     \otimes\mathscr D_{\rm old}.
\]
\(f\) 不变。稳定性使用各 \(\widehat W_i\) 上的完整旗。各处取全部母标记的并，(64.3) 改用本稿的归一化。因 \(\widehat W_i\to W_i\) 光滑，\(f\) 在 \(\widehat X_0\) 上仍为浸没。扇展开 (68.4) 保持，其中
\[
 \widehat Z_\lambda\subset\widehat X_0^\lambda
      \text{ 取完整旗的总扰动权非负的分支},\qquad
 k_\lambda=\dim(T\widehat X_0)_{>0}
                -\dim(E^\vee)_{>0}-\dim\mathfrak u_\lambda-\dim E^\lambda .
                                                                            \tag{71.1}
\]
完整旗的位置在沿 \(\lambda\) 吸引时由极限读取。相同条件在每个固定分量恒定。R69 各处独立缩放使用 \(B-h_e\) 在 \(\widehat W_i^\lambda\) 上的作用，既然它与 \(\lambda\) 通勤，就保持完整旗的 \(\lambda\) 权。\(k_\lambda\) 局部常值亦不变。因此全部非合格项仍消去。

合格项满足 (69.3)，\(\mu\) 在所有 \(H_i'\) 中央，因而中央化 \(G\) 及 \(E\)。\(G_e\) 的幺根为零：其 Lie 代数中的向量被 \(B\) 及 \(\mu\) 同时固定，故也被 \(h_e\) 固定；固定升元则固定三元组。群层面同理。因此记
\[
                       J=G_e=Z_L(\tau_b,\phi_e,\mu).
\]
它约化，且 \(\mu\in X_*(Z(J)^\circ)_{\mathbb Q}\)。对 \(J\) 的所有余权 \(\lambda\)，有 \((h_i,\lambda)=0\)，故 R68 §3 允许在 \(J\) 的整个余权空间按锥展开；旗位置上的扰动权决定了正负标记。

## 3　移位的简化

有 \(J\) 等变正合列
\[
               0\to\mathfrak j\to\mathfrak g
                          \xrightarrow{[-,e]} E\to0 .                       \tag{71.2}
\]
事实上 \(\mathfrak g\) 与 \(E\) 都在 \(\mathfrak z_{\mathfrak d}(\mu)\) 中，那里按 \(B\) 取零、二权等于按 \(h_e\) 取相应权。于是由逐条三元组表示得到满射。这也说明合格 \(e\) 在 \(E\) 中为开轨。把 (71.2) 代入 (71.1)，利用 \(\dim(E^\vee)_{>0}=\dim E_{<0}\)，得
\[
             k_\lambda=\dim(T\widehat X_0)_{>0}
                                   -\dim\mathfrak j_{>0}-\dim E .             \tag{71.3}
\]
所以 R68 主式在取常数项之前，合格项总和可以写为
\[
 t^{-\dim E}\!
     \sum_{[\sigma]}(-1)^{\dim\sigma}
        [\,\partial(f_e)\widehat Z_\lambda,\
                   t^{\dim(T\widehat X_0)_{>0}}\mathscr D:P_J(\lambda)\,]_t .
                                                                            \tag{71.4}
\]
这里在固定底上 \(P_J(\lambda)\) 通过 \(Z_J(\lambda)\) 作用，幺根分母正好扣除 \(\dim\mathfrak j_{>0}\)。锥按 \(J\) 的扩充 Weyl 群分轨。非合格的有理函数逐项在一为零，故 (71.4) 在一正则，其值即 (65.1) 对新旗的版本。没有合格项时该稳定指标为零。
