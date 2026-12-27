# R138　平面三轮换的母乘子和三次方向

取 R134 (134.3)，写 \(t=(\kappa,\kappa^{-1},1)\)，先取一份三轮换 \(q\) 使 \(q(t)t^{-1}=\kappa I_3\)。取 \(n_0\in SL_3\) 为置换矩阵，中心化 \(D\)。\(n=c n_0\) 保头，\(c\in D\)。反向三轮换的公式以 \(\kappa^{-1}\) 代 \(\kappa\)，二者在末端按 (134.4) 共同使用。以下记 \(B\) 为物理母，\(B_{\rm glob}=Z_D(\psi_D)/Z(D)\)，不再以 \(B\) 兼指后者。

取
\[
             \ell(z)=\operatorname{diag}(z,z,z^{-2})\in T=Z(M),
             \qquad \lambda:B\longrightarrow\mathbf G_m
\]
彼此对偶，\(\nu=\kappa\circ\lambda\)。则
\[
      q\psi_M=\ell(\kappa)\psi_M,\qquad
               c\psi_M c^{-1}=\ell(\kappa)^{-1}\psi_M .                   \tag{138.1}
\]

## 1　实际搬运

在 \(B\) 上用 \(q\) 的保钉同构 \(\theta\)，它在导群恒等。母函数的搬运取 \(T_\theta f(m)=f(\theta^{-1}m)\)，右平移为 \(R\)，故
\[
      T_\theta R(m)T_\theta^{-1}=R(\theta m),\qquad
              T_\theta f(m)=\nu(m) f(m) .                               \tag{138.2}
\]
确 \(\theta^{-1}(m)m^{-1}\in Z(B)\) 且仅依交换商；取母中心字的值给一维字。其对偶正是 \(q\psi_M/\psi_M\)，亦可在共同分裂环面上直接代入 \(q^{-1}\) 再作对偶。特别此字在 \(Z(B)\) 上平凡，因为 \(\ell(\kappa)\) 在 \(M_{\rm der}\) 中。若用相反的旗把 \(q^{-1}\) 称为第一次搬运，则 (138.1)–(138.2) 全部同时反向。

对一份有贡献的母件 \(\sigma\)，实施 \(I:{}^q\sigma\to\sigma\) 满足
\[
              I\sigma(m)I^{-1}=\nu(m)^{-1}\sigma(m).
\]
作为同一底向量空间的自同构，它因而是 \(\sigma\to\nu^{-1}\sigma\) 的实施。全域母算子按 (138.2) 分解为各地的这些 \(I\) 和一份真实重数矩阵。在实施线选三次方一的向量时，只以便书写为目的，乘上三次单位根应使最后的母矩阵乘上倒数。

## 2　辅助群

令
\[
         \widetilde B=B\times GL_3,\qquad
         P=\ker(\lambda/\det),\qquad
         \eta=\kappa\circ(\lambda/\det).
\]
\(\widehat P\) 为 \(M\times GL_3\) 商去 \((\ell(z),z^{-1}I_3)\)。故 \(D\times SL_3\) 在此的核为 \(\mu_3\)，且
\[
                  S_0=Z_{D\times SL_3}(\psi_M,\varrho),\qquad
                  |S_0|=9|B_{\rm glob}|
\]
对任意不可约全局三维探针 \(\varrho\) 成立。此处 \(Z_D(\psi_D)\) 模中心有限且 \(Z(D)=\mu_3\)。\(\lambda\) 在 \(Z(B)\) 上是一个本原字的三次方，因为 \(\ell\) 在中心交换商 \(T/\mu_3\) 的投影可被三除且恰好一次。可直接用 \(t_i/t_j\) 配对，所得整数最大公因数为三。因而商环面上保持全部中心字的乘子恰为三次字。

## 3　两种逆的位置

按 \(f^g(x)=f(g^{-1}xg)\)、\(M_\eta f(x)=\eta(x)f(x)\)，有
\[
              {\rm tr}(M_\eta R(f^g))=\eta(g)^{-1}\,{\rm tr}(M_\eta R(f)).
\]
按 L188 (398)，这是因 \(R(g)^{-1}M_\eta R(g)=\eta(g)^{-1}M_\eta\)。在 L124 (321) 中 \(X_s\) 对此共轭取字 \([s,\tilde\psi]^{-1}\)，与这一项配对的是 \(s=(c^{-1},\xi)\)，其中 \(\xi\varrho\xi^{-1}=\kappa^{-1}\varrho\)。因 (138.1)，第一槽的交换差为 \(\ell(\kappa)\)。在 \(X_s\) 上的几何作用是 \(s^{-1}\)，即第一槽按 \(c\) 实施。高端读 \(n\) 的迹，即在同一有序逆元约定里用 \(X_{n^{-1}}\)。这与 (134.4) 相容，因为行列式与有限平均在取逆时把两份三轮换交换。

这里采用 L188 核对后的 (321) 的定向，使用其所列的局部搬运输入。在二次情形，两套撇号造成的反向不导致不同特征标；三次时必须核对。不能只引用一个未说明 \(f^g\) 和 \(\chi_s\) 方向的 Fourier 和式就把其中一条当作 (138.2)。
