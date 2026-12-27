# L373　轨因子的符号和杯积校正

L368 的方向要与普通和非严格有序转移同时使用。本条明确选定 Tate–Nakayama（下记 TN）及几何互反的方向，补上 T183 (183.2) 末句预留的取逆选择。

## 1　可直接检验的配对

令 \(E/k\) 是环面 \(I\) 的有限 Galois 分裂域，\(\Gamma\) 为其群。采用
\[
 H^1(k,I)\simeq
 \widehat H^{-1}(\Gamma,X_\ast I),\qquad
 \langle c,s\rangle_+=s(\lambda_c)
     \quad(s\in\widehat I^\Gamma).
\]
左边识别是由右边**杯基本类到左边**的逆。对循环扩张生成元 \(\sigma\) 和满足 \(\operatorname{Art}^{\rm ar}(a)=\sigma\) 的 \(a\)，类 \(\lambda\) 对应 \(c_\sigma=\lambda(a)\)。未歧时取 \(a=\varpi\)，与 L368 一致。约定精细有序轨权为
\[
                           \langle c,s\rangle_+^{-1}.               \tag{749}
\]

特别若对 \(s\) 取指数列的差 \(\eta_\sigma=\sigma t-t\)，\(t\in X^\ast(I)\otimes\mathbf C\)，则
\[
      e\big(\operatorname{inv}(c\smile\eta)\big)
                      =\langle c,s\rangle_+^{-1},\qquad
                          e(a)=\exp(2\pi i a).                     \tag{750}
\]
确 \(c=\lambda_c\smile u\)，\(u\) 为不变量 \(1/|\Gamma|\) 的基本类。用 Tate 上同调的杯积，\(\lambda_c\smile s\in\widehat H^{-1}(\Gamma,\mathbf C/\mathbf Z)\) 由 \(t(\lambda_c)\bmod\mathbf Z\) 代表。连接到 \(\widehat H^0(\Gamma,\mathbf Z)\) 给 \(|\Gamma|t(\lambda_c)\bmod|\Gamma|\)，而按余边界乘法式它等于
\((-1)^{-1}\lambda_c\smile\eta\)。再乘 \(u\)，即得 (750)。也可在未歧循环扩张直接核实：若 \(w\) 为算术生成元在格上的作用，\(d=|\Gamma|\)，则循环乘积的不变量为
\[
  \frac1d\sum_{i=0}^{d-1}
      \left\langle\sum_{j<i}w^j\lambda_c,\ w^i(wt-t)\right\rangle
       =-\langle\lambda_c,wt\rangle\equiv -t(\lambda_c)\pmod1.
\]

因此 T183 (183.2) 若仍用该处的 \(\eta=\sigma t-t\) 与相对轨 \(h^{-1}\sigma h\)，就须按其后说明选**全取逆**分支，即改用 \(e(+\operatorname{inv} Q_v)\)，连同辅助中心字同取逆。或者保留 (183.2) 而将该篇的 \(\eta\) 从一开始取为负指数连接。不能把 \(\langle c,\eta\rangle=e(\operatorname{inv}(c\smile\eta))\) 和上面的 \(\langle c,s\rangle_+\) 当成同一个配对。

## 2　任意分歧的商字

设 \(1\to I\to I^+\to Q\to1\) 为环面正合列，\(Q\) 分裂。记 \(s\in\widehat I^\Gamma\) 在 \(\widehat I^+\) 中的一份提升为 \(s^+\)，置 \(\partial s(\tau)=(s^+)^{-1}\tau(s^+)\in\widehat Q\)。则
\[
      \langle\partial a,s\rangle_+
                    =\chi^{\rm geom}_{\partial s}(a),\qquad a\in Q(k),
                                                                    \tag{751}
\]
左边 \(\partial a(\tau)=b^{-1}\tau(b)\) 用 \(a\) 的提升 \(b\in I^+(k^s)\)。

按 \(Q\) 的余标化至 \(\mathbf G_m\)。若 \(E/k\) 循环，取 \(\operatorname{Art}^{\rm ar}(a)=\sigma\) 为生成元。选 \(1\) 的余标升 \(\mu\in X_\ast I^+\)，用 \(b=\mu(a)\)。则 \(\partial a(\sigma)=(\sigma\mu-\mu)(a)\)，TN 类为 \(\sigma\mu-\mu\)。故
\[
  \langle\partial a,s\rangle_+
             =s^+(\sigma\mu-\mu)
             =(\partial s)(\sigma^{-1})
             =\chi^{\rm geom}_{\partial s}(a).
\]
两边均杀 \(N_{E/k}E^\times\)，左边因 \(E\) 上环面列分裂，取提升的范数即可。遂得循环情形。一般取 \(\sigma\) 为 \(\operatorname{Art}^{\rm ar}(a)\in\Gamma_{\rm ab}\) 的一份升，\(k'=E^{\langle\sigma\rangle}\)。由类域论范数与包含相容，可取 \(a'\in k'^\times\) 满足 \(\operatorname{Art}^{\rm ar}_{E/k'}(a')=\sigma\)，\(a/N_{k'/k}a'\) 为 \(E\) 的范数。又 \(\partial\) 将范数送至核转移，TN 配对将核转移与 \(s\) 的限制配对，故归至刚证的循环情形。这里没有把惯性字假定为未歧。

应用于实际正规包含 \(J\subset J^+\) 的一份匹配环面。给 \(g\in J^+(k)\)，令 \(a\) 是其商像。取 \(b\in I^+(k^s)\) 升 \(a\)，则 \(h=g b^{-1}\in J(k^s)\)，与 \(g\) 在该正则元上作同一共轭。其轨差 \(h^{-1}\sigma h\) 为 \(-\partial a\)。对非严格有序资料，匹配环面上的 Weil 作用由 \(\Phi\) 共轭再乘保持 \(s^+\) 的连通低群元，故
\[
                   \partial s=y^{-1},\qquad
                         y=[s^+,\Phi].
\]
于是 (749) 对此轨差的值恰为 \(\chi_y(g)^{-1}\)。换言之
\[
                      X_s(f^g)=\chi_y(g)^{-1}X_s(f),
\]
与 L188 的 (398) 一致。本节从有理轨因子给出此式，无须先假定 (BC7) 或联合模存在。内型的精细中心荷在同群两实际轨差上消去；首轨的绝对内型荷则按 L368 是 \(h^{-1}\)。两项不能独立选择。
