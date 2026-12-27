# L371　以单位 Euler 列确定实际自扭余圈

本文得出 (171) 在 \(U=C^\circ\) 环面且剥中心后 \(u\) 有限时的结论。沿 L367–370。所有 \(J^+(k)\) 上的字均通过 \(P_{\rm ab}\) 识别，\(T_y\) 的方向为
\[
       T_y\Pi(g)T_y^{-1}=\chi_y(g)\Pi(g).
\]

## 1　稳定子

有序行的扭相容同 R256。还可直接用 (741) 证明所需的扭置换，避免假定有关各内型成员的任何自扭结论。对任意 \(y\in Y\)，取 \(s_y\) 提升和 L370 的单个 \(J_\alpha\)，\(\alpha=(w,y)\)；L370 依赖泛母头，故对全部 \(Y\) 都成立。对普通 L318 投影 \(f_j\)，(741) 把它搬成 \(f'_j(\mathbf d)=f_j(y\mathbf d)\)。在 \(\mathbf r\) 处新投影的像为 \(W_j(s_y)E_j\)，对应
\[
             {}^{s_y}\rho(n)=\rho(s_y^{-1}ns_y).
\]
用 \(U_\alpha^{-1}\) 预合成即把
\({\rm RHom}(i_b^*T_{W_j}i_{1,!}I_A,\Pi)\)
运到靶为 \(\chi_y^{-1}\Pi\) 的同类 Hom，并在 (725) 上按上述方式变换投影。\(Q\) 作用相差 \(q\mapsto wqw^{-1}\)，故不变空间相同。由 (726)
\[
                   n_{\Pi,\rho}=n_{\chi_y^{-1}\Pi,{}^{s_y}\rho}.
\]

这里 \(\chi_y^{-1}\Pi\) 仍在同一完整头，因半单头及温性在扭字下相容，有界参数的完整提升由 L318 的开轨唯一。由单位列与 (738)
\[
      \Pi\simeq\chi_y\Pi\quad\Longleftrightarrow\quad
                                    y\in Y_\rho=Y_\gamma .
\]

## 2　同一个乘子

现在取 (742)–(743) 的提升。对 \(y\in Y_0\) 任选 \(T_y\)，\(T_1=1\)，写
\( T_yT_z=t(y,z)T_{yz} \)。
令 \(U_\alpha\) 为 L370 在 \(i_b^\ast T_{W_j} i_{1,!}I_A\) 上的 L368 运输，按 L370 §2 理解。令
\[
                      A_\alpha=P_y U_\alpha .
\]
\(P_y\) 只作用于外部重数向量空间，故与所有 \(U_\alpha\) 交换。由 (741)、(743)，
\[
      A_\alpha\mathcal F_j=\mathcal F_j A_\alpha,\qquad
      A_\alpha A_{\alpha'}=a_\rho(y,z)A_{\alpha\alpha'}.
\]
第一式默识右端靶已扭字，第二式 \(\alpha'=(w',z)\)。因此 (725) 中每个 \(P^i_{j,\Pi}\) 带着 \(\widehat Q\) 的射影作用
\[
                    \varphi\longmapsto
                           T_y\circ\varphi\circ A_\alpha^{-1}.
\]

该式按公共扭字同时消去源靶，用于导出 Hom 的上同调。其乘子正是 \(t/a_\rho\) 从 \(Y_0\) 膨胀。\(Q\) 在其上给 R292 的普通逆预合成，不带额外字，故 \((P^i_{j,\Pi})^Q\) 是 \(Y_0\) 的 \(t/a_\rho\) 射影表。

最后 (726)、L367 的**具体**单位列给
\[
               \sum_{j,i}m_j(-1)^i
                         \dim (P^i_{j,\Pi})^Q=1 .                    \tag{746}
\]
对每项取行列式，再按左端整数次幂相乘，即得一个 1 上链，其余边界等于 \(t/a_\rho\)。由 (738)
\[
                  [t]=[a_\rho]=[a_\gamma]^{-1}
                     \quad\text{于 } H^2(Y_0,L^\times).              \tag{747}
\]
于是 \(\Pi\otimes\gamma\) 上 \(T_y\otimes B_y^\gamma\) 可调成严格满足乘法的 \(S_{\gamma}\) 作用。对 \(n\in N\) 作用为 \(1\otimes\gamma(n)\)。这就是 (171) 的余圈方向。论证没有把 (746) 视为一维真线，也不要求复形集中于一个次数。
