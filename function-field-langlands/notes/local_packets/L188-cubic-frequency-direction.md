# L188  三次自扭的方向，(321)、(337) 的无歧义写法

统一采用几何 Frobenius、几何类域互反和无撇普通转移。在 \(J\lhd B\) 上固定
\[
  f^g(x)=f(g^{-1}xg),\qquad
  \pi^g(x)=\pi(g^{-1}xg),\qquad
  R(g)F(x)=F(xg),\qquad M_\nu F(x)=\nu(x)F(x).
\]
令 \(s\) 为精细元，\(\beta\) 为同一坐标的上升，\(\nu_s\) 是
\[
                  [s,\beta]=s\beta s^{-1}\beta^{-1}
\]
经几何互反给的商字。则在对应的温有序资料上
\[
 \begin{aligned}
          X_s(f^g)&=\nu_s(g)^{-1}X_s(f),\\
   \operatorname{tr}(M_\nu R(f^g))
          &=\nu(g)^{-1}\operatorname{tr}(M_\nu R(f)).
 \end{aligned}                                                        \tag{398}
\]
所以 (337) 中 \(M_\nu\) 与 \([s,\beta]=\nu\) 正好配对，(321) 中若 \(D_{b,\nu}\) 用这一配对的下标，则须把系数 \(\nu(g)\) 改为 \(\nu(g)^{-1}\)。反过来沿用旧 (321) 的 Fourier 下标 \(\eta\) 时，旧 \(D_{b,\eta}\) 对应 (337) 的 \(\nu=\eta^{-1}\)。秩一三次自扭不可省这一次反向。

**第一式。** R3486 (236) 使用几何时，R3474 (172) 的 \(\chi_s=\nu_s\)。R3474 (175) 逐字规定
\[
                \rho_{\pi^g}(s)=\rho_\pi(s)\,\nu_s(g)
\]
至同构；这是在 \(\operatorname{Hom}_J(\pi,\mathscr M)\) 上左乘上群作用 \(M(g)\) 后应用 (172)。当前读的是高端对偶迹。因共轭保 Haar，\(\Theta_\pi(f^g)=\Theta_{\pi^{g^{-1}}}(f)\)。重新标为 \(\pi=\tau^g\)，故
\[
 X_s(f^g)
   =e(J)\sum_\tau
           \operatorname{tr}\rho_{\tau^g}(s^{-1})\Theta_\tau(f)
   =\nu_s(g)^{-1} X_s(f).
\]
若约定 \(e(J)\) 已除，等式相同。统一轨内换相位字不改 (175)。即使只使用初始名，沿 R3638 (BC7) 的各片算子也与此共轭特征相容，因此不依赖 L186 的最后真性。特别在 B 升的原上模上也可直接对 \(D_{s}^{-1}\) 与 \(M(g)\) 作循环换位，以 (172) 立即得到该式。

**第二式。** 由定义
\[
 R(f^g)=R(g)R(f)R(g)^{-1},\qquad
               R(g)^{-1}M_\nu R(g)=\nu(g)^{-1}M_\nu .
\]
迹循环即得，必要时将原有限层与其 \(g\) 共轭一并置于较小固定层。这里没有把乘法算子 \(M_\nu\) 当成 (172) 的正频率实施 \(D_s\)。它对右正则作用的交换差恰为 \(\nu^{-1}\)，与 \(D_s^{-1}\) 同向。

特别设 \(P=\ker(\lambda/\det:B\times GL_3\to\mathbf G_m)\)，则 \(\nu_s\) 作为商字通过
\(\lambda(g_B)(\det g_3)^{-1}\) 取值。若其在该比值上的值为 \(\zeta_3\)，两个迹的变比分别都是 \(\zeta_3^{-1}\)。若作抽取，取代表的有限商 \(A\)，则相应投影为
\[
           \frac1{|A|}\sum_{\bar g\in A}\nu(g)\,D_b(f^g).
\]
这里按同一 L124 的约定 \(J\) 也可换为 \(P\)，外群换为 \(B\times GL_3\)。若 \([s,\beta]\) 只在 \(\widehat P\) 的某个提升上书写，须先沿固定商升入 \(\widehat{B\times GL_3}\) 取交换差。
