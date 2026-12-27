# L135  逐槽联结和公共比较群

固定 L132 的一份 \(\nu\)。对每个槽，写 \(q_i:B_i\to P_i\)。若 \(\nu_i\) 非幺，按下面方法取分裂环面 \(R_i\)、若干整字符
\[
       d_{ij}:P_i\times R_i\to\mathbf G_m ,
\]
以及相应的 \({\rm GL}_{e_{ij}}\) 探测参数 \(\tau_{ij}\)，各自扭为 \(\eta_{ij}\)。要求
\[
             \prod_j d_{ij}^\vee(\eta_{ij})=(\nu_i,1)
                                  \quad\text{在 }\widehat P_i\times\widehat R_i .
                                                                         \tag{340}
\]
定义实际群
\[
 U_i=\{(g_i,r_i,h_{ij})\colon g_i\in B_i,\ r_i\in R_i,\
                           \det h_{ij}=d_{ij}(q_i(g_i),r_i)\}.
\]
其导群单连，半单槽为 \(J_i\) 与这些矩阵槽的导群。上方取 \(B_i\times R_i\times\prod_j{\rm GL}_{e_{ij}}\)，参数分别为 \(\beta_i\)、幺字及 \(\tau_{ij}\)。对 \(U_i\) 的自扭取
\[
                          (\nu_i,1,(\eta_{ij}^{-1})).
\]
若 \(\nu_i=1\)，取 \(U_i=B_i\)，略去 \(R_i\) 与矩阵槽。

## 1  两种构造

若 \(\nu_i\) 像为阶 \(e\) 的循环群，取 \(\eta\) 为该字经一份同构到 \(\mu_e\)，\(R_i=1\)，只取一份 \({\rm GL}_e\)。同构的逆 \(\mu_e\hookrightarrow Z_i\subset\widehat P_i\) 可延拓为余字符，因目标是分裂环面。取 \(d\) 为其对偶即得 (340)。对偶导盖在 \(\widehat U_i\) 中的核为这份 \(\mu_e\) 在 \(Z_i\times\mu_e\) 中的反图，故适用 L125。无需延拓余字符为本原，因为参与定义商的另一坐标本身为行列式。

唯一其余情况是偶 \(D\) 且 \(\nu_i\) 的像满 \(Z_D\)。按 (333) 取
\[
 \eta_j=\lambda_j\circ\nu_i,\quad
               (e_1,e_2,e_3)=(2,2,2),\qquad R_i=\mathbf G_m .
\]
把 \(\mu_2^2\to Z_D\) 的逆标记即 \((\lambda_1,\lambda_2)^{-1}\) 的两份坐标，延为 \(d_1^{0,\vee},d_2^{0,\vee}\) 到 \(\widehat P_i\) 的余字符，取
\[
        d_1(t,r)=d_1^0(t)r,\quad
        d_2(t,r)=d_2^0(t)r,\quad
        d_3(t,r)=r .
\]
因 \(\eta_1\eta_2\eta_3=1\)，(340) 成立。对偶核由 \((z_1,z_2,z_3)\) 给出，落入导盖要求 \(z_j^2=1\)，且 \(z_1z_2z_3=1\) 因多出的 \(R_i\)。所以它正是 (333)，适用 L131。

在任一局部 \(k\)，给定 \(t\in P_i(k)\) 且 \(\nu_{i,v}(t)=1\)，则可取 \(r\in R_i(k)\) 使
\[
                         \eta_{ij,v}(d_{ij}(t,r))=1\qquad(\forall j).
                                                                         \tag{341}
\]
循环情形立即成立。偶 \(D\) 非循环情形，三个字在 \(k^\times\) 上若秩二，则它们联合像为全部乘积一的符号三元组，所需修正的乘积按 (340) 为一。若秩一，则一字为幺，另两字相同，所需两项相同，亦可修正。秩零无需修正。这说明为何保留第三份槽和 \(r\)。仅用两份独立二次字时，总乘子为幺不保证两个各自为幺。

## 2  两种对角嵌入

令 \(R=\prod_i R_i,\ T_0=T\times R\)，令
\[
 \begin{aligned}
 A &=\{(t,r,h): \det h_{ij}=d_{ij}(p_i(t),r_i)\},\\
 U &=\prod_i U_i\times T,\qquad
 D=J\times_T A .
 \end{aligned}
\]
于是 \(D\subset U\) 和 \(D\subset J\times A\) 都是具有相同导群的正规嵌入，商依次为 \(Q,T\)。两边取同一上方参数，包括 \(\beta_T\) 一次，在 \(A\) 的环面上一律取幺字。它们在 \(D\) 中投影相同。因 \(T\subset P\) 上 \(\nu\) 平凡，(340) 使 \((\eta_{ij}^{-1})\) 为 \(A\) 的一份自扭，恰适用 L134。

在 \(U\) 上用各 \(U_i\) 的指定字及末环面幺字记为 \(\nu_U\)，在 \(A\) 上用 \(\nu_A=(\eta_{ij}^{-1})\)。给 \(D\) 两边的测试均按整限制，有
\[
\begin{aligned}
 (A_{U,\nu_U})|_D
    &=(A_{J,\nu}\boxtimes A_{A,\nu_A})|_D ,\\
 (P_{U,\nu_U})|_D
    &=(P_{J,\nu}\boxtimes P_{A,\nu_A})|_D .                               \tag{342}
\end{aligned}
\]
实际式直接从 (337)，两边上方空间只差一个平凡环面字，所有乘子相同。预测式逐个 \(s\) 用 L130。确 \(U\) 一边的 \(s\) 列表与 \(J\times A\) 一边严格相同，任一组皆为 \(S_{b,\nu}\) 乘上实施各 \(\eta_{ij}^{-1}\) 的矩阵组成元的积。平均分母也都为 \(|S_\beta|\prod_{ij}e_{ij}\)。内型荷只在原导槽上，故没有多余符号。此式只比较两边限制，不取 \(D\) 自身自扭平均。
