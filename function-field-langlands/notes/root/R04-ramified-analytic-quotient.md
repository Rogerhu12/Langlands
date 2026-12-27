# R04　从一个好点的代数 Hecke 商恢复任意层的解析过滤

承接 R03，先假设 \(R\) 在 \(\mathscr H\) 上的 Hilbert 谱包含于 \(B=\coprod B_{\mathcal O}\)。\(K\) 在 \(x\) 以外可以有任意分歧。

## 1　定义与结论

固定 \(t\in B_{\mathcal O}\)，\(\mathfrak m=\mathfrak m_t\subset R\)。帽表示 \(\mathfrak m\)-进完备化。用同一 \(R\) 通过 Bernstein 中心作用于 \(I\) 层。对 \(p(a)=t\) 的有序点，令 \(e_a\) 为 \(\mathbb C[T]\otimes_R\widehat R\) 在 \(a\) 的局部分支的幂等元。令
\[
 N_{\rm neg}=\sum_{\substack{a\mapsto t\\\nu(a)\notin\mathcal P}}
             e_K\widehat H_I e_a \widehat C_I,\qquad
 U_t=\widehat C/N_{\rm neg}.                                                   \tag{4.1}
\]
这里 \(\mathcal P\) 为与一切优势权配对非负的锥。精确定义见第 4 节。

**定理。** 成像于 \(\widehat C\) 的子模 (4.1) 满足
\[
        N_{\rm neg}=\widehat{C_{<\mathcal O}},\qquad
        U_t \simeq \widehat{A_{\mathcal O}} .                                 \tag{4.2}
\]
特别有不使用 \(L^2\) 投影定义的公式
\[
          U_t[\mathfrak m]\simeq L^2_{\mathrm{disc}}(G(F)\backslash G(\mathbb A))^K[t].
                                                                                \tag{4.3}
\]
同构保留远处 Hecke 作用及联合特征主分量。只用一个好处及指数的符号就能恢复分次的完整局部模，任意有限阶增厚也保留。

### 正向

R03 引理 1、2 的多项式 \(P_0,P_a\) 在相应有序点均为单位。R03 式 (3) 在 \(P_a\) 两侧都允许插入任意 \(H_I\) 元素，故完备化后
\[
             N_{\rm neg}\subseteq\widehat{C_{<\mathcal O}} .
\]
由 \(P_0 C\subseteq C_{\le\mathcal O}\)，有 \(\widehat C=\widehat C_{\le\mathcal O}\)。

### 反向

固定 \(j\ge1\) 和 \(U_t/\mathfrak m^j U_t\) 的线性泛函 \(u\)，按 R03 引理 4 写成自守函数。它的全部 \(I\)-平移都被 (4.1) 的负向幂等元的转置消掉。由 R03 引理 4 的最后两段以及引理 5 的约化论证，有
\[
          \delta_{B_0}(a)^{-1/2}|u(nac)|\le C_u (1+\textstyle\sum m_i)^{D_u}.
                                                                                \tag{4.4}
\]
特别地，在高度 \(\sum m_i\le H\) 的 Siegel 覆盖的像上，截断 \(u\) 的 \(L^2\) 范数至多为 \(H\) 的多项式。此处无需有限重叠，因为只估计积分上界。

给 \(f\in C_{<\mathcal O}\)。取 \(R\) 的有限代数生成元 \(r_1,\ldots,r_b\)，令
\[
        L_t=\sum_i (r_i-r_i(t))^*(r_i-r_i(t)),\quad
        P=1-\varepsilon L_t^j .
\]
在 \(B\) 上 \(*\) 等于复共轭，\(L_t\) 只在 \(t\) 为零。低轨道的紧谱与 \(t\) 不交，选取 \(\varepsilon>0\) 后有
\[
       P\equiv 1\bmod\mathfrak m^j,\qquad
       \max_{B_{<\mathcal O}}|P|=\rho<1.
\]
若边界为空，不需要此步。于是 \(u(f)=u(P^n f)\)，而 \(\|P^n f\|_2\le\rho^n\|f\|_2\)。

验证 \(P^n f\) 的传播高度至多线性。其支撑可由 \(g'\in C_0 D^n\) 表示，其中 \(C_0,D\) 是固定紧集。若 \(n_0 a c=\gamma g' k\) 为约化表示，\(\gamma\in G(F),\,k\in K\)，用权为严格优势的 \(2\rho_{B_0}\) 的有理最高权向量 \(v\)。可取 \(\bigwedge^{\dim N_0}\mathrm{Ad}\) 中的 \(\bigwedge^{\dim N_0}\mathfrak n_0\)。在有理基下取局部最大坐标范数的乘积，记为 \(\|\cdot\|_{\mathbb A}\)。由 \(n_0^{-1}v=v\) 得
\[
        \|(n_0ac)^{-1}v\|_{\mathbb A}
           \ \ll\ Q^{-\sum_i m_i\langle 2\rho_{B_0},\lambda_i\rangle}.
\]
而 \(\gamma^{-1}v\) 为非零有理向量，乘积公式给其范数至少一。紧集上矩阵及逆矩阵的算子范数乘积有界，所以右侧表示的逆作用给出下界 \(c_0 c_1^{-n}\)。故 \(\sum m_i=O_f(1+n)\)。由 (4.4) 和 Cauchy–Schwarz，
\[
          |u(f)|=|u(P^n f)|\ll_{u,f} (1+n)^{D'}\rho^n\longrightarrow0.
\]
所有 \(j,u\) 一起说明 \(f\) 在 \(U_t\) 中消失，用完备模的分离性得另一包含。这给出 (4.2)。式 (4.3) 由 R03 定理 A 及式 (5) 得到。

## 2　换用幂零旗理想

令 \(\widehat B\subset L\) 是固定正 Borel，\(\widehat{\mathfrak n}\) 为其幺根李代数。定义
\[
 \mathcal D_{\mathcal O}=
 \{a\in T : \exists e\in\widehat{\mathfrak n}\cap\mathcal O,\
                   \operatorname{Ad}(a)e=Qe\}.
\]
这是 Zariski 闭集，见 R03 引理 1。由 [R05](R05-spherical-weight-formula.md) 式 (5.6)、(5.7)，对于给定球不可约 \(\pi_x\) 及球值 \(t\in B_{\mathcal O}\) 有
\[
    \mathrm{Supp}_{\mathbb C[T]}\pi_x^I
      =p^{-1}(t)\cap\mathcal D_{\mathcal O}
      \ \subseteq\ \{a\in p^{-1}(t):\nu(a)\in\mathcal P\}.                       \tag{4.5}
\]
所以 (4.1) 中负权的和可换为 \(a\notin\mathcal D_{\mathcal O}\) 的和。新和含原来的和。对每个这样的 \(a\)，取在 \(\mathcal D_{\mathcal O}\) 上为零、在 \(a\) 非零的多项式，用它作 \(P_a\) 进行正向包含即得相等。换言之，只需保留包含开轨道元素的那些旗型。此结论在 Bernstein 完备代数内成立。别的几何旗模型使用的投影必须单独比对。

## 3　分裂群任意有限层的谱假设

若使用 [FFD](https://github.com/openai/math/blob/main/preprints/Ramanujan-Arthur-Decompositions-of-Cuspidal-Functions-at-Full-Finite-Level-September-24-2026/paper.pdf) 的定理 5.1、引理 5.2，则任意分裂连通约化群的离散表示，只要 \(x\) 处有 \(K_x\) 球向量，就有所需的单处球值形式。理由为引理 5.2 对每个优势绝对值排序给出所需的有序 Bernstein 权，它在 \(I_x\) 固定向量中出现。定理 5.1 随即可用。连续谱用 Langlands 的真 Levi 离散扭曲积分。若有 \(K_x\)-球向量，Levi 处必有相应球向量。幺正中心扭不改变紧性，Levi 的对偶三元组复合到母群仍给出 \(B\) 中的点。闭性给整个 Hilbert 谱的包含。式 (4.3) 在这一输入下覆盖分裂半单群、任意有限层的实际尖点和剩余部分。它尚未计算 \(U_t\) 在坏处的表示内容。

## 4　完备化的精确定义

只需 \(C\) 对 \(R\) 有限。定义 \(N_{\rm neg}\) 为所有
\(e_K h e_a v\) 在 \(\widehat C\) 中生成的子模，\(v\in C_I,\ h\in H_I\)。这里 \(e_a\in\mathbb C[T]\otimes_R\widehat R\) 可写作有限个 Laurent 多项式乘完备标量之和，故表达式直接有意义。容许 \(v\in\widehat C_I\) 只会取闭包，结果不变。反向只需 \(U_t/\mathfrak m^j U_t\) 有限维，已经得到。特别不能把在 \(I\) 层加深了的 \(x\) 误当成 Xue 定理的好处。若另取一个不动好处 \(y\) 先完备，和在 \(x\) 处先完备再取联合 \(\chi\) 因子给同一结果，理由是 \(C\) 对两者各自有限，从而作用像的 \(\chi\)-主因子中这两个极大理想给等价的进拓扑。
