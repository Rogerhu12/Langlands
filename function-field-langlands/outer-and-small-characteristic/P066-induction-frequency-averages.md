# P066　归诱开胞腔的幺根平均与交织算子

令 \(k\) 为局部函数域，\(G/k\) 分裂且中心为环面，固定 \(B=TN\) 与标准抛物 \(P=MU\supset B\)。取模中心幺正平方可积的 \(\sigma\) 于 \(M(k)\)，用归一诱导
\[
                           I=i_{P^-}^G\sigma .
\]
允许 \(P=G\)。记 \(N_M=N\cap M\)，\(\Delta\) 为简单根集，\(\Delta_M\subset\Delta\)。取导子为 \(\mathcal O\) 的加法字 \(\psi\)，对 \(\xi\in k^\Delta\) 定义
\(\Psi_\xi(n)=\psi(\sum_i \xi_i n_i)\)。
各根群测度取整数环体积一。

将幺正诱导在开胞腔上按 \(L^2(U,\sigma)\) 实现，取标准等距模型，记
\(\mathcal D=C_c^\infty(U,\sigma)\)
为开胞腔紧支光滑子空间。其元素都给光滑诱导向量。对 \(v\in\mathcal D\)，记
\[
          q_\xi(v)=\left[\int_U v(x)\Psi_\xi(x)^{-1}dx\right]
                                       \in Q_{\sigma,\xi_M}.
\]
当所有 \(\xi_i\ne0\) 时，这是标准开胞腔同构
\(I_{N,\Psi_\xi}\simeq Q_{\sigma,\xi_M}\)
在 \(\mathcal D\) 上的公式。确取 \(P^-\backslash G/N\) 的 Bruhat 过滤，在非开胞腔有某个正简单根被代表元搬到负的非 Levi 根，故该根群作用在相应纤维平凡，非退化字的余不变为零。这里代表取左 \(W_M\) 余类的最短元，非恒等元有右下降，所变负根不可能在 Levi 内。每层的紧支截面余不变可直接按 \(N\) 轨做带字积分，或用紧开平均的正合性；在开胞腔先对 \(U\) 积分，再对 \(N_M\) 取余不变即得。

## 1　开胞腔系数的正性

\(v,w\in\mathcal D\) 的 \(N\) 矩阵系数
\(c_{v,w}(n)=\langle I(n)v,w\rangle\)
在 \(N\) 上绝对可积。确写 \(n=n_M u\)，中间变量为 \(x\in U\)，系数由
\[
                    \langle \sigma(n_M)v(n_M^{-1}x n_M u),w(x)\rangle
\]
积分给出。固定 \(n_M\)，将 \(u\) 换为 \(n_M^{-1}x n_M u\)，只见两份紧支及有限多 \(\sigma\) 向量的系数，故由 [P064](P064-square-integrable-estimates.md) 得绝对可积。再作同一换元有
\[
           \int_N c_{v,w}(n)\Psi_\xi(n)^{-1}\,dn
              =H_{\sigma,\xi_M}(q_\xi(v),q_\xi(w)) .               \tag{66.1}
\]
对非退化字，右边的 \(H\) 是 [P065](P065-square-integrable-Whittaker.md) 的正定型。特别左边连续且一致有界，\(v=w\) 时非负。

若 \(T_0\in\operatorname{End}_G I\) 是有界交织算子，记其在上述余不变上的作用为 \(B_\xi\)。通过 \(t_\xi\in T(k)\) 满足 \(\alpha_i(t_\xi)=\xi_i\) 可把各余不变搬到单位频率。此搬运在开胞腔上由 \(\sigma(t_\xi)\) 乘一非零标量给出，确 \(I(t)\) 作用为
\(\delta_{P^-}(t)^{1/2}\sigma(t)v(t^{-1}(-)t)\)。
因而 \(B_\xi\) 按 \(\sigma(t_\xi)\) 共轭即常算子 \(B_{\mathbf1}\)。两份 \(H\) 在此搬运下只差正标量，直接在 \(N_M\) 积分换元可见。故 \(B_\xi\) 对 \(H\) 的范数一致有界。

## 2　各高度不同速度扩大的平均群

取 \(a_s\in T(k)\) 使全部简单根值为 \(\varpi^s\)，令
\[
              V_s=a_s^{-1}(N\cap K_s)a_s .
\]
其高度 \(h\) 坐标在 \(\mathfrak p^{-(h-1)s}\)。令 \(e_s\) 为 \(V_s\) 概率平均。固定 \(b\ge0\)，设 \(z_s\in N\) 各高度坐标落在
\(\mathfrak p^{-(h-1)s-b}\)，并且简单坐标 \(y\) 不依赖 \(s\)。考虑两种情形

* 所有非简单坐标均在 \(\mathfrak p^{-(h-1)s}\)；
* 每个充分大 \(s\) 至少有一个非简单坐标不在这个格内。

相应记 \(\epsilon_z=1,0\)。

**引理。** 对 \(v,w\in\mathcal D\)，有
\[
 \lim_{s\to\infty}\operatorname{vol}(V_s)
      \langle T_0 I(z_s)e_s v,e_s w\rangle
    =\epsilon_z\int_{\mathcal O^\Delta}
        \psi(\xi\cdot y)\,
        H_{\sigma,\xi_M}(B_\xi q_\xi(v),q_\xi(w))\,d\xi .            \tag{66.2}
\]
坐标超平面测度为零，无需在其上定义右端。这里不要求 \(T_0\) 保持开胞腔紧支子空间。

## 3　证明平均引理

取固定 \(a\ge b\)，令 \(D_a\subset N\) 为高度 \(h\) 坐标落在 \(\mathfrak p^{-ha}\) 的群。这些群递增穷尽 \(N\)。\(s\) 充分大时，\(D_a\) 正规化 \(V_s\)，
\[
    D_{a,s}=D_a V_s,\qquad
           D_{a,s}/V_s\simeq (\mathfrak p^{-a}/\mathcal O)^\Delta .
\]
且 \(z_s\) 正规化两群并在商上作用平凡。可直接用 Chevalley 换序，两个高度 \(h,j\) 的实根坐标交换时，所得混合项 \(i\alpha+l\beta\) 高度 \(ih+lj\)，深度至少两深度的 \(i,l\) 加权和。因 \(s\gg a+b\)，若其中一个来自 \(V_s\) 或 \(z_s\) 而另一个来自 \(D_a\)，混合项均在 \(V_s\)。\(z_s\) 与 \(V_s\) 的混合项也在 \(V_s\)。\(D_a\) 的非简单坐标在 \(V_s\)，商式随之成立。这也证明第一种 \(z_s\) 正好在 \(D_{a,s}\)，第二种在其外。后一情形的陪集 \(z_s D_{a,s}\) 逃出任意固定紧集。确该陪集的简单坐标在 \(\mathfrak p^{-a}\)，固定紧集中有这些简单坐标的全部元最终都在 \(D_{a,s}\)。

在 \(V_s\) 不变向量上按此有限交换商分解，对
\(\xi\in(\mathcal O/\mathfrak p^a)^\Delta\)
记等型投影为 \(e_{a,s,\xi}\)，它即 \(D_{a,s}\) 的 \(\Psi_\xi\) 概率字平均。于是 \(e_s\) 为这些正交投影之和，且各投影与 \(T_0\) 及 \(I(z_s)\) 交换。先对开胞腔向量 \(v'\) 及 \(w\) 算
\[
 \begin{split}
  &\operatorname{vol}(V_s)
      \langle I(z_s)e_{a,s,\xi}v',w\rangle\\
  &\hspace{6mm}=q^{-a|\Delta|}\psi(\xi\cdot y)
       \int_{z_s D_{a,s}} c_{v',w}(n)\Psi_\xi(n)^{-1}\,dn .
 \end{split}
\]
第二种情形极限为零。第一种情形极限为
\[
      \int_{\xi+\mathfrak p^{a\Delta}}\psi(\zeta\cdot y)
           H_{\sigma,\zeta_M}(q_\zeta(v'),q_\zeta(w))\,d\zeta .      \tag{66.3}
\]
这里 \(\mathfrak p^{a\Delta}\) 表示各坐标均在 \(\mathfrak p^a\)。确 \(D_{a,s}\) 递增穷尽简单坐标在 \(\mathfrak p^{-a}\) 的全体，积分绝对收敛，在 (66.1) 上按该频率陪集平均即得。

固定一个整数 \(c\)，在紧集
\[
                  \{\zeta\in\mathcal O^\Delta:
                               \zeta_i\notin\mathfrak p^c\ \forall i\}
\]
上，每点 \(\zeta\) 可选 \(v'\in\mathcal D\) 代表 \(T_0 v\) 的同一 \((N,\Psi_\zeta)\) 余不变类。故某个 \(D_{a_0}\) 的带字平均杀掉 \(T_0v-v'\)。此等式在 \(\zeta+\mathfrak p^{a_0\Delta}\) 上仍成立，且对任何更大群的同字平均仍成立。取有限覆盖及足大 \(a\ge c,b\) 后，每个好频率陪集均有一份 \(v'\) 同时可用于 \(e_{a,s,\xi}\) 和 (66.3)。于是这些项全部得到 (66.2) 的对应积分。

余下的坏频率投影之和记为 \(P_{\rm bad}\)。由 (66.3) 对 \(z_s=1,\ v'=w=v\)，
\[
       \lim_s\operatorname{vol}(V_s)\|P_{\rm bad}v\|^2
          \le C_v q^{-c}.
\]
这里坏集即某个坐标在 \(\mathfrak p^c\) 内的并，界与选的 \(a\) 无关。对 \(w\) 同样成立。由有界性及 Cauchy 不等式，坏项至多 \(O(q^{-c})\)。右端被略去的积分也有此界，由 §1 末的统一范数及 (66.1) 即得。令 \(c\to\infty\) 完成证明。

