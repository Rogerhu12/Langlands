# P003　用余切高频给出正则区局部常值层，并在紧模中心区证明可积性

沿 P002。关键是同时使用两个约束。Cartan 分解使表示中出现的高频余向量近乎消掉某个抛物，迹非零则还要求这个余向量近乎被共轭固定。前者类似 T211 §1，这里在余切空间直接作，完全不需 Lie 代数的不变非退化型。后者只用共轭自同构的一次项。下文 \(k\) 的特征可为任意正素数，也可为零。

## 1　一个取值于正则函数环的判据

记 \(\mathfrak g=\operatorname{Lie}\mathbf G\)，\(P\) 为一固定极小有理抛物，\(\mathfrak p\) 为其李代数，\(\Delta\) 如 P002。若 \(g,c\in\mathbf G(\bar k)\)、\(Y\in\mathfrak g^*(\bar k)\) 满足
\[
   Y\ne0,\qquad Y\operatorname{Ad}(g)=Y,\qquad
                  Y\operatorname{Ad}(c)|_{\mathfrak p}=0,
\]
则 \(\Delta(g)=0\)。确若 \(g\) 正则半单，取其极大环面 \(T\)。在根空间上 \(\operatorname{Ad}(g)\) 的特征值均异于 \(1\)，故 \(Y\) 在这些空间上为零，受整个 \(T\) 固定。所有被 \(Y\) 消掉李代数的 Borel 所成的旗簇闭子集非空，因为包含 \(cPc^{-1}\) 内的 Borel。它受 \(T\) 作用且射影，故有 \(T\) 不动点。对应 Borel 含 \(T\)，于是 \(Y\) 也杀 \(\operatorname{Lie}T\)，矛盾。这里用的是群作用的根值，对根微分可以为零。

固定 \(\mathfrak g,\mathfrak p\) 的基，令 \(Y_i\) 是余坐标。Hilbert 零点定理给统一整数 \(m_0>0\)，使每个
\[
                  (\Delta(g)Y_i)^{m_0}                              \tag{P3.1}
\]
在 \(k[\mathbf G\times\mathbf G\times\mathfrak g^*]\) 内属于由上面两个等式的坐标生成的理想。先在代数闭包取幂再忠实平坦下降即可。对于 \(g,c,Y\) 限在任一给定紧集，线性组合中的系数赋值有共同下界。如果 \(Y\) 在所取格中本原且两式的误差都在 \(\varpi^s\) 乘相应固定格内，则
\[
                    m_0\,v(\Delta(g))\ge s-C.                      \tag{P3.2}
\]
无须设定判别式在小特征下约化或平方自由。

## 2　高层迹

令 \(L\) 为约化楼一点的稳定子。它的伴随像相对紧。取 \(\operatorname{Ad}(L)\) 稳定的 \(\mathcal O\)-格 \(\Lambda\subset\mathfrak g\)，坐标取此格基。固定幺元附近的分析图 \(\kappa\)，微分为一。对充分大 \(i\)，
\[
                 K_i=\kappa(\varpi^i\Lambda)
\]
为 \(L\) 中的紧开正规子群。确乘法坐标为 \(X+Y\) 加二次误差，逆元及共轭同理，共轭以 \(\operatorname{Ad}(g)\) 为一次项，余项界在 \(g\in L\) 上一致，因为共轭作用经伴随商。上述 \(K_i\) 终究包含在开群 \(L\) 中。

记 \(V_i=V^{K_i}\)。对大整数 \(j\)，置 \(m=\lceil j/2\rceil+c_0\)，取 \(c_0\) 足大使 \(2m-O(1)\ge j\)。有 \(L\) 等变同构
\[
               K_m/K_j \simeq \varpi^m\Lambda/\varpi^j\Lambda
\]
右边取加法与伴随作用。用导子为 \(\mathcal O\) 的加性字 \(\psi\)，\(V_j/V_{j-1}\) 中的字形如
\[
 \chi_Y(\kappa(X))=\psi(\varpi^{-j}Y(X)),\qquad
 Y\in \Lambda^\vee/\varpi^{j-m}\Lambda^\vee,\quad Y\bmod\varpi\ne0 .
                                                                    \tag{P3.3}
\]
确该商等于 \(V_j\) 中所有对 \(K_{j-1}\) 非平凡的等型之和。若某 \(g\in L\) 在该商上迹非零，至少一个出现的字被 \(g\) 保持，故
\[
                 Y\operatorname{Ad}(g)-Y\in\varpi^{j-m}\Lambda^\vee.
                                                                    \tag{P3.4}
\]

选出 \(V\) 的有限组生成向量，取共同固定紧开群 \(U\)。若 \(\chi_Y\) 出现，至少有一份生成向量的平移在 \(\chi_Y\) 上投影非零，因此存在 \(h\) 使
\(\chi_Y|_{K_m\cap hUh^{-1}}=1\)。
确可直接对 \(V\) 上的向量作 \(K_m\) 平均，不要求这些平移本身在 \(V_j\) 内。写 Cartan 分解 \(h=c t c'\)，其中 \(c,c'\) 在固定紧集，\(t\) 属于某极大分裂环面的一个闭室（允许中央方向）。有限陪集可吸入紧集。选取 \(P\) 使 \(t^{-1}(\cdot)t\) 在 \(P\) 幺元的固定小邻域上等度连续。具体对 Levi 部为恒等，对幺根部按 P001 的收缩坐标通过模长不超过一的根值作用。若有多个室，取有限份 \(P\) 分别作 (P3.1)。

给 \(\mathfrak p\) 一份格 \(\Lambda_P\) 以及幺元分析图 \(\kappa_P\)，也取微分为一。固定 \(c_1\) 足大后，对 \(X\in\varpi^{m+c_1}\Lambda_P\) 有
\[
                 c\kappa_P(X)c^{-1}\in K_m\cap hUh^{-1},\qquad
       \kappa^{-1}(c\kappa_P(X)c^{-1})
                    =\operatorname{Ad}(c)X\bmod\varpi^j\Lambda .
\]
前一项用 \(c,c'\) 的紧性及上述一致收缩，后一项用 \(2m-O(1)\ge j\)，必要时一开始增大 \(c_0\)。代入 (P3.3)，得
\[
             Y\operatorname{Ad}(c)|_{\mathfrak p}
                     \in\varpi^{j-m-c_1}\Lambda_P^\vee .
\]
连同 (P3.4)，由 (P3.2) 知，对于固定紧集 \(\mathcal D\subset L\) 有
\[
   \operatorname{tr}(g\mid V_j/V_{j-1})\ne0,\quad g\in\mathcal D
            \quad\Longrightarrow\quad
              j\le 2m_0\,v(\Delta(g))+C_{\mathcal D,V}.             \tag{P3.5}
\]
因此在正则区，局部常值函数 \(\theta_j(g)=\operatorname{tr}(g\mid V_j)\) 在紧片上一致最终稳定，记极限为 \(\theta(g)\)。对一般测试 \(f\) 支在 \(\mathcal D\) 中，因其作用像最终在 \(V_j\) 中，且 \(L\) 保 \(V_j\)，有
\[
                   \Theta_V(f)=\int f(g)\theta_j(g)\,dg
                                  \quad(j\gg_f1).
\]
于是 \(\theta\) 表示正则区的分布。

## 3　带衰减的积分

可令 \(\mathcal D\) 为 \(L\) 中的紧开集。取
\(\mathcal D_n=\{g\in\mathcal D:v(\Delta(g))=n\}\)，
当 \(n\ge0\) 时，取 \(j_n\le C(n+1)\) 足大，使 \(\theta_{j_n}=\theta\) 于 \(\mathcal D_n\)。可加大 \(C\) 使 \(\mathcal D_n\) 受左 \(K_{j_n}\) 保持，因为 \(\Delta\) 在紧域上一致 Lipschitz。于是取
\(h_n={\bf1}_{\mathcal D_n}\overline\theta/|\theta|\)
（零处取零），有左 \(K_{j_n}\) 不变性。由 (P2.1)
\[
                 \int_{\mathcal D_n}|\theta(g)|\,dg
                     =\Theta_V(h_n)
                     \le C'(1+n)^b q^{-cn}.                        \tag{P3.6}
\]
负的 \(n\) 只有有限项，均为紧正则片。故 \(\theta\) 零延拓后在 \(\mathcal D\) 上绝对可积。最后对任一固定测试 \(f\) 用 \(f{\bf1}_{|\Delta|\le q^{-n}}\) 代入 (P2.1)，其层至多 \(n+C_f\)，分布读数趋零；而正则部分的剩余积分也趋零，故
\[
                         \Theta_V(f)=\int f(g)\theta(g)\,dg .
\]
这一步排除了奇异集上另有一项分布。若用判别式 \(A\) 完成额外筛选，只需同一局部常值层控制；上式本身已经容许删掉任意 Haar 零测集。

**核对。** 本条没有使用 [Meyer–Solleveld，定理 7.2](https://arxiv.org/pdf/0908.1489#page=24) 中依赖个别环面分裂域和公寓位置的半径公式。(P3.5) 的常数在一份紧片内统一，\(\Lambda^\vee\) 始终为对偶格，无需和 \(\Lambda\) 等同。本条与 P002 的合论仍限于紧模中心区。
