# T343　一处球值与平方可积性直接排除真剩余

这里给 T340–342 所需的离散母判据。用归一常数项的局部递推和实际商上的平方和，不用离散剩余支撑的分类、绝对收敛墙或局部 Langlands 标号。

## 一　命题

\(k\) 为全局函数域，\(H/k\) 连通约化，\(A=A_H\) 为最大分裂中央环面。设 \(\varphi\ne0\) 是
\[
       H(k)\backslash H(\mathbb A_k)
\]
上的光滑自守函数，按 \(A(\mathbb A_k)\) 的一个酉字变换，模它平方可积。取一个 \(H\) 分裂的地方 \(v\)，假设 \(\varphi\) 对超特殊 \(K_v\) 不变，为该处球代数的本征函数，归一 Satake 参数在 \(\widehat H_{\rm ad}\) 上的各根值模一。则 \(\varphi\) 尖。只知某个合法余紧中央格上平方可积时，先按紧中心商的有限个出现的字作投影即可。

固定 \(v\) 以后，一份不可约离散表示若在这里球且满足上述模一条件，任一实际离散嵌入都落在尖空间中。取非零球向量应用命题，再用尖性在右平移下封闭即可。命题不要求中心连通，也允许其它地方的群不分裂。

## 二　一个真抛物上的递推

取任意真 \(k\) 抛物 \(P=MN\)。在 \(v\) 对 \(\varphi\) 作一个右平移，同时把 \(K_v\) 共轭到与 \(P_v,M_v\) 相容的位置。常数项为零的断言对这样的搬运不变。以后仍记 \(\varphi,K_v\)。记 \(K_{M,v}=M(k_v)\cap K_v\)，记 \(\delta\) 为 \(P\) 的模字，正号取 \(|\det(\operatorname{Ad}\mid\mathfrak n)|\)。固定 \(x\in H(\mathbb A_k)\) 且 \(x_v=1\)，在 \(M(k_v)\) 上取
\[
       C(m)=\delta(m)^{-1/2}
        \int_{N(k)\backslash N(\mathbb A_k)}
                  \varphi(u m x)\,du .
                                                               \tag{343.1}
\]
若 \(h\) 为 \(v\) 的球函数，\(C_{R(h)\varphi}\) 等于 \(C\) 的右卷积，乘子为 \(h_P(m')=\delta(m')^{-1/2}\int_{N(k_v)}h(u'm')\,du'\)。确在 \(u'm'k'\) 坐标中 Haar 有因子 \(\delta(m')^{-1}\)，将 \(m u'm^{-1}\) 吸入幺根积分的右移，(343.1) 的正规化贡献 \(\delta(m')^{1/2}\)。超特殊紧群及其交的体积取一。归一 Satake 下 \(h\mapsto h_P\) 是
\(\mathbb C[X_*(T)]^{W_H}\subset\mathbb C[X_*(T)]^{W_M}\)，其中 \(T\) 为相容的局部分裂极大环面。

取在 \(\mathfrak n\) 上严格正、在 \(\mathfrak m\) 上为零的 \(k\) 余权 \(\lambda\)，并令其落在 \(H_{\rm der}\) 中。可将定义 \(P,M\) 的余权减去其在分裂中心方向的有理投影，再乘正整数。置 \(a=\lambda(\varpi_v^{-1})\)，其它处为幺。此时 \(\delta(a)>1\)。在 Levi 球环中，平移 \(m\mapsto ma\) 所对应的单项 \(z\) 满足
\[
               \prod_{w\in W_H}(Z-wz)=0\quad (Z=z);
\]
系数在高球环中。把此式作用到 (343.1)，序列 \(C(a^i)\) 满足常系数递推，其所有特征根模一。事实上 \(\lambda\) 的某个正倍在导群的余根格中，故所有 \(wz\) 在本征点处的对应正次幂都只测对偶根值。

## 三　平方和

以下直接证明
\[
                     \sum_{i\ge0}|C(a^i)|^2<\infty.               \tag{343.2}
\]
取使 \(\varphi\) 右不变的积紧开 \(K\)。置 \(V=\bigwedge^{\dim N}\mathfrak h\)，取 \(0\ne e\in\bigwedge^{\dim N}\mathfrak n(k)\)，其生成的直线恰为 \(\lambda\) 的唯一最高权线，因为 \(\mathfrak n\) 恰是正权之和。\(P\) 保线，线的有理点稳定群就是 \(P(k)\)。后者可在代数闭包上用 Bruhat 分解检验，所保的导根集合正是 \(\mathfrak n\) 的根，稳定它的 Weyl 元在 \(W_M\) 中。此论证不要求任何关于李代数正规化子光滑的断言。


用按 \(\lambda\) 分解的 \(k\) 基、以 \(e\) 为最高向量，取逐处最大模范数，记总乘积为 \(\mathcal H\)。对足够大且 \(j\ge i\)，若
\[
      \gamma u a^i x=z_0 u' a^j x k',\qquad
      \gamma\in H(k),\quad u,u'\in N(\mathbb A_k),
      \quad z_0\in A(\mathbb A_k),\quad k'\in K ,
                                                               \tag{343.3}
\]
则 \(\gamma\in P(k)\)。确右端逆作用于 \(e\) 的 \(\mathcal H\) 至多为 \(C_x\delta(a)^{-j}\)，因 \(z_0\) 作用平凡、幺根固定 \(e\)。若左端的 \(\gamma^{-1}e\) 有比最高权 \(d\) 小的非零分量，取其最低者 \(d'<d\)。\(u^{-1}\) 只抬高权，故该分量不动。取此分量的一个非零有理坐标，用乘积公式，左端逆作用的 \(\mathcal H\) 至少为 \(C_x^{-1}q_v^{-i d'}\)，而 \(\delta(a)=q_v^d\)，矛盾。互换两端可去掉 \(j\ge i\)。现在 \(x k'x^{-1}\in P(\mathbb A_k)\)，在 \(\delta\) 下值一，故由 (343.3) 得 \(i=j\)。还得到 \(\gamma\) 的 Levi 投影落在
\[
       M(k)\cap A(\mathbb A_k) C_M,\qquad
 C_M=\operatorname{pr}_M(P(\mathbb A_k)\cap xKx^{-1}).
\]
因为 \(a\) 在 Levi 中央。这个交模 \(A(k)\) 的大小至多为某个常数 \(b\)，只须投影到 \(M/A\) 后用有理点离散。


最后说明积分重数。置
\[
  \bar H=H(\mathbb A_k)/A(\mathbb A_k),\quad
  \Gamma=H(k)/A(k),\quad K_N=N(\mathbb A_k)\cap A(\mathbb A_k)xKx^{-1}.
\]
\(\Gamma\) 是 \(\bar H\) 的离散子群，见其在 \((H/A)(\mathbb A_k)\) 的像。对每个固定 \(i\) 在紧商 \([N]\) 上按右 \(a^i K_Na^{-i}\) 轨道取代表 \(u\)，相应轨道体积为
\[
       \delta(a)^i\,\operatorname{vol}(K_N) / d_u,\qquad
       d_u=|N(k)\cap u a^i K_N a^{-i}u^{-1}|.
\]
该轨道映入 \(\Gamma\backslash\bar H/\bar K\) 的一格 \([u a^i x]\)，其中 \(\bar K\) 为 \(K\) 的像。对于充分大的 \(i\)，每格至多有 \(b\) 个这样的轨道。确把其中某一代表固定，(343.3) 中 \(\gamma\) 的 Levi 投影模 \(A(k)\) 一旦给定，其余代表至多相差左 \(N(k)\) 和右 \(a^i K_N a^{-i}\)。此处特意取模 \(A\) 的 \(K_N\)，它是紧开，因为 \(N\) 闭嵌入 \(H/A\)，且轨道上 \(|\varphi|\) 不变。由 (343.3) 同理，该格的 \(\Gamma\) 稳定子阶至多 \(b d_u\)，其映至 Levi 模 \(A(k)\) 的核恰有 \(d_u\) 元。故
\[
 \delta(a)^{-i}\int_{[N]}|\varphi(u a^i x)|^2 du
 \le
 b^2\,\frac{\operatorname{vol}(K_N)}
              {\operatorname{vol}(\bar K)}
 \int_{\Omega_i}|\varphi(g)|^2\,dg ,
\]
\(\Omega_i\subset\Gamma\backslash\bar H\) 为上面诸格之并，Haar 采用相应计数商测度。不同充分大的 \(i\) 的 \(\Omega_i\) 互不相交。用 Cauchy–Schwarz 及 \([N]\) 体积有限，得到 (343.2)。


## 四　完成

同样对 \(m_0\in M(k_v)\) 任意，第二节的递推适用于 \(C(m_0 a^i)\)，第三节把其中的 \(x\) 换成 \(m_0x\)，只另有固定因子 \(\delta(m_0)^{-1/2}\)。递推序列是有限个 \(P_\alpha(i)\alpha^i\) 之和，\(|\alpha|=1\)。若趋零，除以最高次幂，用互异单位根值幂的 Cesàro 正交，所有最高项系数为零。这里不要求 \(\alpha\) 阶有限。下降得序列恒零，故 \(C(m_0)=0\)。由 \(H(k_v)=N(k_v)M(k_v)K_v\) 及幺根积分右不变，\(P\) 常数项处处为零。所有真 \(k\) 抛物皆如此，命题得证。

特别，在 T342 以单支或全部分支检验的任何真离散母，投至目标伴随群后根值模一，而母的每根本就是其中一根，便是一份实际尖母。对域扭项把 \(k\) 取作上域，任一相合的单支已足。此处连正实剩余指数的存在性也不用预设。

