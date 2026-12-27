# P068　正则余切同余字的等型空间最终为正则模

设 \(G/L\) 分裂，中心为环面，\(L\) 任意局部函数域。沿 [P066](P066-induction-frequency-averages.md) 的根坐标，取加法字 \(\psi_0\) 的导子为 \(\mathfrak p_L\)，记
\(\Psi_0(n)=\psi_0(\sum_i n_i)\)。
令 \(l\) 在 Lie 代数上取正简单坐标和。对 \(s\ge1\)，令
\[
       \xi_s(z(X))=\psi_0(\varpi_L^{-s} l(X))
                                      \quad(z(X)\in K_s).
\]
该字只用 \(K_s/K_{s+1}\)。取 \(a_s\in T(L)\) 使 \(\alpha_i(a_s)=\varpi_L^s\)，更一般可统一取深度 \(s\) 的任意元素 \(d_s\)，同时将字的 \(\varpi_L^{-s}\) 改为 \(d_s^{-1}\)。记
\[
       H_s=a_s^{-1}K_s a_s,\qquad V_s=H_s\cap N,\qquad
       L_s=a_s^{-1}(K_1\cap N)a_s .
\]
在 \(H_s\) 上令 \(\xi_s^*\) 为搬回的字，在 \(V_s\) 上等于 \(\Psi_0\)。\(L_s\) 正规化 \(H_s,\xi_s^*,V_s\)。

**定理。** 设 \(\pi\) 是任一有限长光滑容许表示，记 \(Q=\pi_{N,\Psi_0}\)。所有充分大的 \(s\) 都有
\[
    \boxed{\quad
       \pi^{H_s,\xi_s^*}\simeq
             \Psi_0|_{L_s}\otimes \mathbf C[L_s/V_s]\otimes Q
                           \quad\text{为 }L_s\text{ 模} .\quad}     \tag{68.1}
\]
特别
\[
                        \dim\pi^{K_s,\xi_s}
                             =q_L^{(s-1)d}\dim Q .
\]
门槛可依赖 \(\pi\)，不以 \(p\)、\(q_L\) 大为条件。\(L_s/V_s\) 等于
\((N\cap K_1)/(N\cap K_s)\)，无需交换性。

## 1　用有限多个向量生成

取有限个生成向量，连同它们的 \(K\) 搬运仅有有限多个值，记为 \(\mathcal W\)。由 Cartan 分解，只需在
\(\pi(k a_\lambda)w,\ w\in\mathcal W,\ k\in K\)
上应用 \(K_s,\xi_s\) 投影，其余中央作用可预先计入生成向量。确中心按有限多个广义字作用，而每个生成向量的中央张成包含在一个有限维紧开不变量中。

若该投影非零，则 \(k\) 模 \(\mathfrak p_L\) 在 \(B^-\) 中。确 \(a_\lambda^{-1}(K_s\cap B^-)a_\lambda\) 固定 \(w\)，故 \(l\) 的约化杀掉 \(\operatorname{Ad}(\bar k)\mathfrak b^-\)。被 \(l\) 消去的 Borel Lie 代数唯一来自 \(B^-\)。按 Bruhat 写 \(\bar k=b^-\dot v b_1^-\)，左侧 \(b^-\) 作用后 \(l\) 在各正简单线上仍非零。若 \(v\ne1\)，其左下降给被搬后的负 Borel 含一条正简单根线，矛盾。该论证在任意特征也只看根空间及实际几何点。

因此可写 \(k\in K_1 B^-(\mathcal O_L)\)，后一因子移过 \(a_\lambda\) 后吸收进 \(\mathcal W\)。\(K_1\) 保持投影。若 \(\lambda_i\le s-C\)，则第 \(i\) 简单根的第 \(s\) 层固定 \(\pi(a_\lambda)w\)，但 \(\xi_s\) 在其上非平凡，故可排除。

另一端用 Jacquet 递推。记 \(a_i\) 只在第 \(i\) 简单坐标取 \(\varpi_L\)，其余取一。它在删除 \(i\) 的极大标准抛物 Levi 中中央。由 Jacquet 模可容性，对固定的有限多个 \(w\) 存在一首一多项式 \(P_i\) 使
\(P_i(\pi(a_i))w\)
在 Jacquet 核中。取该幺根 \(N_i\) 的一个紧开平均杀掉所有这些向量。只要 \(\lambda_i\ge s+C\)，按 \(a_\lambda\) 搬运后该紧开群进入 \(K_{s+1}\)，因为每个涉及 \(i\) 的正根在 \(\lambda\) 上的值至少为 \(\lambda_i\)。故
\[
                e_{K_s,\xi_s}\pi(a_\lambda)P_i(\pi(a_i))w=0 .
\]
递推对其余坐标无关，可逐方向把全部 \(\lambda_i\) 降至 \(s+O(1)\)。

用 \(a_s^{-1}\) 搬回后，只剩有限多个固定向量及 \(a_s^{-1}K_1a_s\) 的作用。此群由 \(L_s\) 乘 \(a_s^{-1}(K_1\cap B^-)a_s\) 给出，后者含在 \(K\) 内并保持投影，同样可吸收为有限多个向量。故 \(\pi^{H_s,\xi_s^*}\) 由
\[
                      \pi(n)e_{V_s,\Psi_0}w,\quad n\in L_s,
                              \quad w\in\mathcal W'                 \tag{68.2}
\]
张成，其中 \(\mathcal W'\) 有限而固定。这里用 \(a_s^{-1}(K_s\cap B^-)a_s\) 最终固定每个 \(w\)，故 \(H_s\) 投影等于所写 \(V_s\) 投影。


## 2　按简单根频率拼接

记 \(\Xi=(1+\mathfrak p_L)^\Delta\)，相应的字为 \(\Psi_\eta(n)=\psi_0(\sum_i\eta_i n_i)\)。选代数截面给 \(t_\eta\in T(\mathcal O_L)\) 的各简单值为 \(\eta_i\)。对向量 \(w\) 定义
\[
                   q_\eta(w)=[\pi(t_\eta)w]\in Q .
\]
于是 \(q_\eta(\pi(n)w)=\Psi_\eta(n)q_\eta(w)\)，这是将 \(\Psi_\eta\) 余不变平凡化为 \(Q\)。由光滑性，\(q_\eta(w)\) 随 \(\eta\) 局部常值。一切 \(\Xi\to Q\) 的局部常值函数都可由 \(w\) 给出。先在每点取一个提升，得到有限开覆盖，再将分片特征函数写成有限和 \(\sum_n b_n\Psi_\eta(n)\)，用 \(\sum_n b_n\pi(n)\) 拼接。

若 \(q_\eta(w)\) 在 \(\Xi\) 上恒零，则
\[
                         e_{V_s,\Psi_0}w=0\qquad(s\gg_w1).
\]
确令 \(D_a\subset N\) 在高度 \(h\) 上取深度 \(-ha\)。按余不变的定义和字的局部常值性，紧性给同一 \(a\ge0\) 使 \(e_{D_a,\Psi_\eta}w=0\) 对全部 \(\eta\) 成立。对 \(s\) 足大，\(D_a\subset L_s\)，且 \(D_aV_s/V_s\) 按简单坐标等于
\((\mathfrak p_L^{-a}/\mathcal O_L)^\Delta\)，因为较高根均已吸收。\(\Psi_0\) 在 \(V_s\) 上的全部延拓由 \(\eta\) 模 \(\mathfrak p_L^{a+1}\) 给出，故 \(e_{V_s,\Psi_0}\) 分解为 \(D_aV_s\) 上这些字投影的和，作用在 \(w\) 上为零。

取 \(Q\) 的一组基 \(e_j\)，用上段构造 \(w_j\) 满足 \(q_\eta(w_j)=e_j\)。对 (68.2) 的有限多个 \(w\)，它们的 \(q_\eta\) 都可由这些 \(w_j\) 的有限多个 \(N\) 搬运线性实现。搬运元最终都在 \(L_s\) 中，故交换 \(V_s,\Psi_0\) 投影。由消失断言，(68.2) 中只用 \(w_j\) 即可。各 \(e_{V_s,\Psi_0}w_j\) 最终也都在所求等型中。于是有满射
\[
   [n]\otimes e_j\longmapsto
              \Psi_0(n)^{-1}\pi(n)e_{V_s,\Psi_0}w_j                 \tag{68.3}
\]
从 (68.1) 右边到左边，左侧记号省略一维字因子。若不预用 \(Q\) 的有限维性，也可先用任意有限组线性无关类作下节的下界，再由超尖诱导余不变有限维性给出有限性。

## 3　由超尖诱导达到维数上界

先设 \(\pi=I=i_{P^-}^G\sigma\)，其中 \(\sigma\) 超尖。可对 Levi 的 \(\sigma\) 乘一正实未歧字使其幺正。此操作不影响 \(K\) 上的模型，在开胞腔不改 \(N\) 或 \(T(\mathcal O_L)\) 作用。下文只用这几种作用，故可直接在幺正化后证维数。沿 P066 §1，\(Q\) 在开胞腔由 \(\sigma\) 的 Whittaker 余不变给出，取其正定型的标准正交基 \(e_j\)。上述 \(w_j\) 可在 \(\mathcal D=C_c^\infty(U,\sigma)\) 中选，因为此子空间对 \(N,T(\mathcal O_L)\) 稳定并给全部余不变。

对
\[
                     c_{ij}(n)=\langle I(n)w_i,w_j\rangle
\]
有 \(c_{ij}\in C_c^\infty(N)\)。确 P066 §1 的积分中先由 \(\sigma\) 的超尖系数紧支模中心控制 \(n_M\)，再由两份紧支控制 \(u\)。由 (66.1) 和紧环面换元，
\[
                    \int_N c_{ij}(u)\Psi_\eta^{-1}(u)du
                                       =\delta_{ij}\quad(\eta\in\Xi).
\]
取 \(v_i=e_{V_s,\Psi_0}w_i\)。对任一 \(n\in L_s\) 有
\[
   \operatorname{vol}(V_s)\langle I(n)v_i,v_j\rangle
                  =\Psi_0(n)\int_{nV_s} c_{ij}(u)\Psi_0^{-1}(u)du .
\]
若 \(nV_s\) 交 \(c_{ij}\) 的支撑，换为紧支中的代表，则在该固定紧集内，\(u\in nV_s\) 当且仅当各简单坐标属于 \(n_l+\mathcal O_L\)。确较高坐标在 \(n^{-1}u\) 中一致有界。于是上式右边的积分等于
\[
               \int_\Xi\Psi_\eta(n)\Psi_0(n)^{-1}\delta_{ij}\,d\eta
                        =\mathbf1_{V_s}(n)\delta_{ij}
\]
其中 \(d\eta\) 为概率。此等式对不交支撑的陪集也成立，因 \(i=j\) 时支撑含幺元。由幺正性，(68.3) 中各不同基向量及不同陪集的像两两正交，故满射是同构。

最后任意不可约表示是某个超尖诱导的子商。组成列上两端维数都可加，确 \(K_s,\xi_s\) 投影及 \(N,\Psi_0\) 余不变均正合。对同一诱导的有限多个组成因子取公共门槛，每项都有 §2 的维数上界且总和达到上界，故逐项等号。再用正合性即得任意有限长情形。证毕。

上述论证中的 \(\psi_0\) 与 P066 的导子约定相差一个素元，(66.1) 本身只需在非退化频率计算，等价地将每一频率作同一非零缩放即可。
