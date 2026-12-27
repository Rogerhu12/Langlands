# L369　带稳定自扭的开轨整提升

沿 L367–368，设 \(U=C^\circ\) 环面，剥去环境中心后 \(u\) 有限。固定 \(\Pi,\gamma,\rho\) 和 \(Y_0=Y_\gamma=Y_\rho\)，\(s_y,c(y,z)\)，记 \(a=a_\rho\) 为 L367 §2 的二余圈。下文幂指数另记 \(a_K\)。\(Y_0\) 有限，可同时把 \(B_y\) 缩放至 \(a\) 取单位根值，且 \(B_1=1\)。例如固定 \(N\) 的有限像模型取酉 \(B_y\)，再使其行列式为一，由乘法式取行列式即得。

置
\[
  \bar R=\{(d,y)\in D\times Y_0:\operatorname{Ad}(d)r=y r\},
 \qquad
  \bar C=\{(d,y)\in D\times Y_0:\operatorname{Ad}(d)\Phi=y\Phi\}.
\]
这里 \(r=u\lambda(|\cdot|^{1/2})\)，幺零元记 \(e\)，余同态 \(\lambda\) 同 L318。二者向 \(Y_0\) 满，核分别为 \(R=C_D(r)\) 和 \(C_D(\Phi)\)。任一 \(s_y\) 的代表均在 \(\bar C\)，从而由 L318 §1 的核上结论立知 \(\lambda\) 中心化 \(\bar R\)，后者自然作用于同一 \(V\) 并在 \(e\) 处有稳定子 \(\bar C\)，开轨仍为 \(O=R e\)。

取 \(\omega\in X^\ast(Z(D))\)，\(\omega|_Z=h^{-1}\)，由 (738)、(740) 与 \(\rho\) 相容。这可以是给定实际内型的一份基本代表所要求的权。以 \(\omega\) 把 \(\rho\) 延到 \(C_D(\Phi)=C Z(D)\) 并以 \(B_y\) 给出 \(\bar C\) 的 \(a\) 射影表 \(\bar\rho\)。定义在代表上与 \(C^\circ\) 无关，且 \(B_y\) 共轭 \(C_D(\Phi)\) 中心因子的作用平凡。乘法按 L367 §2 正是由 \(Y_0\) 膨胀的 \(a\)。

## 1　整提升

有有限个中央权 \(\omega\) 的 \(\bar R\) 的 \(a\) 射影代数表 \(E_j\) 和整数 \(m_j\)，满足
\[
       [\bar\rho]=\sum_j m_j[E_j|_{\bar C}]
              \quad\text{于 }K_0{\rm Rep}_a(\bar C).                 \tag{742}
\]
确将 \(Y_0\) 换成由 \(a\) 给出的有限中央扩张 \(\widetilde Y_0\)，\(\bar R,\bar C\) 换成原像，取新中心指定权。二者仍约化，\(\lambda\) 仍中央，故 L318 §1 的齐性丛、等变有限生成延拓、按 \(-\lambda\) 取极小分次解消的全部步骤适用。坐标环上 \(Z(D)\) 与新有限中心都平凡，故各自由生成项同时保持二者的指定权。开轨限制后取 \(e\) 处纤维即证。此处仅在 \(K_0\) 中取交错和。

## 2　矩阵投影

将每个 \(E_j\) 作为等变直和项放入
\[
           W_j=V_j^D\otimes P^a,\qquad
                 P^a=L_a[Y_0]\text{ 的左正则表}.
\]
\(D\) 仅作用于 \(V_j^D\)，其中央权为 \(\omega\)。确按 L318 §2 把 \(\widetilde{\bar R}\) 的正则函数从 \(D\times\widetilde Y_0\) 延拓，取必要的有限直和和指定中心权即得。记 \(P_y\) 为 \(P^a\) 上的作用，\(p_j\) 为等变投影。

选 \(\tau_i\) 为 Frobenius 以及使 \((r,(y)_{y\in Y_0})\) 在惯性群上的联合像被生成的一有限组元素。令 \(D\times Y_0\) 在 \(D^I\) 上作用为
\[
                 (d,y)\mathbf t=y^{-1}\operatorname{Ad}(d)\mathbf t.
\]
元组 \(\mathbf r=(r(\tau_i))\) 的稳定子正是 \(\bar R\)，轨为有限个闭 \(D\) 轨之并，闭性同 L318。将 \(p_j\) 沿此轨等变平移，再用完全可约性延拓到全 \(D^I\) 得
\[
 f_j:D^I\to\operatorname{End}(W_j),\qquad f_j(\mathbf r)=p_j,\qquad
         f_j(y\mathbf t)=P_y^{-1} f_j(\mathbf t) P_y.                \tag{743}
\]

这是普通等变延拓，因射影标量在 End 上相消。忘 \(Y_0\) 后，(742)–(743) 正是 L318–319、L356 和 R294 所许的普通开轨提升与矩阵投影，故仍计算同一个整数 \(n_{\Pi\rho}\)。不依赖先前某份指定的逐项解消。
