# P070　有限长扭特征标的楼截断与主室换元

沿 [P062](P062-Cartan-bound.md)、[P063](P063-twisted-supercuspidal-leading-term.md)、[P069](P069-twisted-congruence-calibration.md) 的全部记号。群在 \(k\) 分裂，中心为环面，\(L/k\) 循环可任意野。取有限长光滑容许 \(\pi\)，实施者 \(A\pi(g)=\pi(\theta g)A\)。下文没有超尖性或幺正性假设。设正根集非空，环面情形可直接用光滑性。记简单系的不可约分支为 \(\Delta_j\)，该支最高根为 \(\beta_j\)，高度为 \(h_j\)。

## 1　用楼得到紧支系数

令 \(R=(R_j)\) 为整数，按各不可约分支的 Weyl 不变范数
\(\|v\|_{*,j}=\max_{\alpha\in\Phi_j}|\alpha(v)|\)
取以标准特殊点 \(o\) 为心、半径 \(R_j\) 的球的积 \(\Sigma_R\)。由 [P002 §1](P002-building-trace.md)，它是有限凸胞腔子复形，标准紧群及 \(\theta\) 保持，且有一固定系数系 \(U_\sigma=U_\sigma^{(e_0)}\) 使
\[
              \pi^{K_{em+C}}\subset
                \sum_{x\in\Sigma_R^0} \pi^{U_x}
                                  \quad(R_j\ge C_1m,\ m\gg1).
\]
此处选 \(C\) 大到 \(f'_m\) 左 \(K_{em+C}\) 不变即可，因 \(F\) 紧支局部常值。各球边界是仿射根墙，分裂情形不需半径的额外整除。标准公寓上的 \(\theta\) 恒等，根深度层及零权层均保持，故系数系也对 \(\theta\) 等变。

在标准公寓中取有限多个胞腔 \(\sigma\) 代表全部 \(\bar G(L)\) 轨道。代表可取在一个闭腔内。记 \(\bar H_\sigma\) 为模中心的全保集稳定子，\(\epsilon_\sigma\) 为定向符号。令
\[
        c_\sigma(y)=\frac{(-1)^{\dim\sigma}}{\operatorname{vol}(\bar H_\sigma)}
          \mathbf1_{\bar H_\sigma}(\bar y)\epsilon_\sigma(y)
                       \operatorname{tr}(\pi(y)A\mid\pi^{U_\sigma}).
\]
约定支撑外为零，此式不要求 \(\bar y\) 有唯一升。沿 \(\bar G\) 积分时只出现 \(y=g^{-1}x\theta(g)\)，改换 \(g\) 的中央升使迹内算子被中央作用共轭，故无影响。对这样的 \(R\)，有精确等式
\[
 \operatorname{tr}(\pi(f'_m)A)=
 \sum_\sigma\int_{\bar G(L)}\mathbf1_{g\sigma\subset\Sigma_R}
       \int F(X)c_\sigma(g^{-1}z(\varpi^m X)\theta(g))\,dX\,dg .    \tag{70.1}
\]
确 \(\pi(f'_m)A\) 的像已经包含于零次同调内，按 P002 的链复形计算迹。因支撑在 \(K_L\)，每个 \(\pi(x)A\) 也是该复形上的链映射。定向链迹逐胞腔仅在 \(x\theta\) 保持该胞腔时出现，搬回标准代表时 \(\theta\) 固定该代表上每一点。故恰为上式，分母除去代表的重复次数。积分在有限多个紧集上，无条件收敛问题。

## 2　远离墙时的截面

下文始终让 \(C_1m\le R_j\le C_2m\)，其中 \(C_2>C_1\) 任一固定大常数。按 P062 §1 的 Cartan 分解写 \(g=h a_\lambda k'\)，\(h,k'\in\bar K_L\)。距离三角不等式给全部 \(\lambda_i=O(m)\)，因为 \(\sigma\) 与 \(o\) 的距离有界。

固定 \(0<\kappa<e/4\)。若某个 \(\lambda_i<em-\kappa m\)，则这些项在 (70.1) 乘 \(q^{-md}\) 后的总量是 \(O((1+m)^r q^{-\kappa m/e})\)。这里用 P062 的 (62.1) 第二行的绝对积分估计，只需系数有界及支撑模中心紧。具体，删去截断指标，在紧因子取有界升。所有有贡献的 \(\bar y\) 落在固定紧集中，且 \(y\) 的有理字赋值全零，因为 \(x\in K_L\)，\(\theta\) 不动有理字的赋值。这两条合起来使 \(y\) 在固定紧集中，故各系数统一有界。对 \(h\) 的旗分解中保留右 \(B^-(\mathcal O_L)\) 也不影响 (62.2)、(62.3) 的上界，因为该紧因子经 \(a_\lambda^{-1}(-)a_\lambda\) 后仍有界。不使用 (62.1) 第一行。

在剩余区域，每个 \(k'\) 存在仅依赖于 \(k'\sigma\) 的有界整数向量 \(\gamma\)，使
\[
                \mathbf1_{h a_\lambda k'\sigma\subset\Sigma_R}
                          =\prod_j\mathbf1_{\beta_j(\lambda)\le R_j-\gamma_j}.
                                                               \tag{70.2}
\]
确 \(k'\sigma\) 仅有有限多个值。对每个出现的顶点 \(x\) 写成 \(x=u y\)，其中 \(y\) 在标准公寓内，\(u\in N(L)\)。可用以正室无穷远为心的回缩，或用含 \(x\) 和该无穷远室的公寓由 \(N(L)\) 从标准公寓搬到这一事实。因 \(\min_i\lambda_i\to\infty\)，有 \(a_\lambda u a_\lambda^{-1}\in K_L\)。故 \(a_\lambda x\) 的各个距离等于 \(a_\lambda y\) 的。取 \(a_\lambda\) 在公寓上平移 \(-\lambda\) 的惯例，这给
\(\beta_j(\lambda-y)\)，
因为各 \(\lambda-y\) 已在优势室内。对顶点取最大值，再把常数部分向上取整即得 (70.2)。

用这有限个 \(\gamma\) 定义
\[
               c_{\sigma,\gamma}(y)=
                 \int_{\gamma(k'\sigma)=\gamma}
                       c_\sigma(k'^{-1}y\theta(k'))\,dk' .
\]
区域不另归一。它对 \(y\mapsto t^{-1}y\theta(t)\)，\(t\in T(\mathcal O_L)\) 不变，因 \(t\) 与所有 \(a_\lambda\) 交换。对 \(t=a_\lambda^{-1}b^-a_\lambda,\ b^-\in B^-(\mathcal O_L)\) 也不变，当各 \(\lambda_i\) 充分大时成立。确负根幺部收缩到固定有限多个 \(k'\sigma\) 的共同稳定子内。故 P062 §3 吸收右 \(B^-(\mathcal O_L)\) 的操作仍有效。

## 3　主室内的一致线性化

令 \(\lambda_i=em+\nu_i\)，\(\nu_i\ge-\kappa m\)。写
\[
       a_\lambda=a_m^0 a_\nu,\quad
       \alpha_i(a_m^0)=\varpi^m,\quad
       \alpha_i(a_\nu)=d_{\nu_i}:=
           \varpi^{\lfloor\nu_i/e\rfloor}\varpi_L^{\nu_i\bmod e},
             \qquad b_\nu=a_\nu^{-1}\theta(a_\nu).
\]
各升皆用同一代数截面。以 \(u\in L^\Delta\) 表示简单坐标，写
\[
             E_{\sigma,\gamma,b}(u)=
               \int c_{\sigma,\gamma}(n(u,u')b)\,du'
\]
其中 \(u'\) 遍历较高正根。\(b=b_\nu\) 仅依赖 \(\nu\bmod e\)，所得函数是有限多个紧支局部常值函数。取 P063 §1 的 \(H_h\) 以及 \(h=h_0n(y_0)\)，则
\[
\begin{split}
 q^{-md}\operatorname{tr}(\pi(f'_m)A)
    =\sum_{\sigma,\gamma}\sum_{h_0}\int_{\mathfrak p_k^d}
      \sum_{\substack{\nu_i\ge-\kappa m\\
                    \beta_j(\nu)\le R_j-em h_j-\gamma_j}}
       \int_{L^\Delta} H_h((\operatorname{Tr}(d_{\nu_i}u_i))_i)
                         E_{\sigma,\gamma,b_\nu}(u)\,du\,dy_0
           +O((1+m)^r q^{-\kappa m/e}).
                                                               \tag{70.3}
\end{split}
\]
特别式中主室上逐 \(\nu\) 的换元是精确等式。

验证一致性。P062 §2 的 \(b_\alpha\ge em-\kappa m\) 迫有贡献的旗一致趋向 \(k\) 有理旗，故可用 §3 的残余胞腔。写
\(n(y)=n(y_0)n(\varpi^m Z)\)，
仍有 (62.4) 的精确 Jacobian。这里允许 \(Z\) 扩到 \(\varpi^{-\lceil\kappa m/e\rceil}\) 倍的固定格，因对 \(1-\theta\) 的有界逆及按高度的三角项估计照旧。具体在第二份 \(n\) 坐标上递归，每个较低坐标深度至少 \(em-\kappa m-O(1)\)，其非线性贡献深度至少 \(2em-2\kappa m-O(1)\)。取 P063 的 \(Y\) 换元。\(Y,Z\) 均在上述放大格内，故原坐标与线性近似
\(\operatorname{Ad}(h)(Y+(1-\theta)Z)\)
相差 \(\varpi^{m-2\lceil\kappa m/e\rceil}\) 倍有界格，已不改 \(F\)。所有导数误差也趋零。根换元后系数支撑使 \(u,u'\) 在固定有界集内，负根与环面在缩放图中趋幺。非简单正根满足
\[
                 \alpha(\lambda)-em\ge em-2\kappa m ,
\]
所以 \(F\) 内这些 \(Y_\alpha\) 可精确取零。反向用 \(E\) 与 \(F\) 的支撑，\(u,u'\) 有界，简单项 \(d_{\nu_i}u_i\) 及 \(Z\) 都在同一放大格内，换元有效。于是逐项应用 P063 §1 的体积乘积和正规基迹纤维公式正好给出 (70.3)。误差仅为 §2 略去的近墙项。
