# P036　两点公式只读有限椭圆环面的 Fourier 次数

沿 P033–34。设 \(r=\operatorname{rank}G\)，\(\operatorname{vol}K_0=1\)，\(W_a=X_*(S)\rtimes W\) 为仿射 Weyl 群。对每个有限阶 \(b\in W_a\)，取一张被它逐点固定的开面 \(\sigma\)，在 \(W_\sigma\) 中读 \(b\) 的线性部为 \(w\)。取对应的 \(\mathbf H_\sigma\) 中有理极大环面 \(\mathbf T_b\)。记
\[
 \Theta_\sigma=\operatorname{tr}\mathscr H_\pi^{P_\sigma},\qquad
 A_b=\sum_{\chi\in T_b^\vee}
       \left\langle \Theta_\sigma,R_{\mathbf T_b}^{\mathbf H_\sigma}
                                     (\chi)\right\rangle_{H_\sigma}.
\]
这里 \(H_\sigma=\mathbf H_\sigma(\mathbf F_q)\)，\(T_b=\mathbf T_b(\mathbf F_q)\)，\(R\) 为有限群 Deligne–Lusztig 虚特征标，内积对第一项线性。令 \(G_q=\mathbf G(\mathbf F_q)\)。

**定理。** 对 \(q\) 充分大、任意 \(p\)，有形式度公式
\[
 \boxed{\quad
       d_\pi=(-1)^r |G_q|_{p'}
          \sum_{\substack{[b]\subset W_a\\
                         1-w\ {\rm 可逆}}}
              \frac{A_b}{|C_{W_a}(b)|\,\det(q-w)} .
       \quad}                                                     \tag{36.1}
\]
和为有限和，每个这样的 \(b\) 只固定一个顶点，故只用 P034 的各向异性环面。公式中 \(q\) 足大仅用于末节选一份标准的有限群尖表示以校准常数。若暂留 P033 的体积常数，所有计算均不需此限制。

## 1　有限群幺幂平均

对分裂有限约化群 \(H\) 和任一类函数 \(\Theta\)，有
\[
     \frac1{|H|}\sum_{u\ {\rm 幺幂}}\Theta(u)
         =\frac1{|W_H|}\sum_{w\in W_H}
              \frac1{|T_w|}\sum_{\chi\in T_w^\vee}
                   \left\langle\Theta,R_{\mathbf T_w}(\chi)\right\rangle .
                                                                  \tag{36.2}
\]

由 [Deligne–Lusztig 定理 4.2、正交及第 7 节](https://publications.ias.edu/sites/default/files/Number27.pdf#page=22)，在任一非幺幂元上对 \(\chi\) 求和后为零，在幺幂元上每项为同一 Green 函数。又
\[
                      |W_H|^{-1}\sum_{w\in W_H}
                                    R_{\mathbf T_w}(1)=1_H .
\]
此式也可从每个 \(R_{\mathbf T_w}(1)\) 含一次平凡、不同环面型正交且同型平方范数 \(|C_{W_H}(w)|\) 得到。故右侧的测试类函数恰为幺幂集指标，得 (36.2)。另一方面按 P026 (26.1)，若 \(\mathbf H\) 半单、\(\Theta\) 为尖表示，则
\[
          \frac1{|H|}\sum_{u\ {\rm 幺幂}}\Theta(u)
                          =\frac{(-1)^{\operatorname{rank}H}}{|H|_{p'}}
                                                \Theta(1).         \tag{36.3}
\]
确非椭圆环面的 \(R_{\mathbf T}(\chi)\) 均从真有理 Levi 作普通抛诱，故无贡献。余下各 \(\epsilon_\mathbf T=1\)，将 (36.2) 化为按全部 \(F\) 稳定极大环面求和再用 (26.1) 即得。

## 2　非椭圆仿射元的相消

\(A_b\) 与面选择无关，且只依赖 \(b\) 在 \(W_a\) 中的共轭类。先在两张邻接的开面 \(\sigma\subset\overline\tau\) 比较，假设 \(b\) 逐点固定 \(\tau\)。有限群 \(H_\tau\) 是 \(H_\sigma\) 中相应有理抛物的 Levi，前者的 \(\Theta_\tau\) 即后者的平凡字 Harish-Chandra 限制，因为两层 pro-\(p\) 核之商恰为该抛物幺根。取同一环面，在这里 Deligne–Lusztig 诱导的传递性就是先到 \(H_\tau\)，再作有限群普通抛诱，故内积逐字相等。所有不动面通过不动仿射空间连通，搬运由仿射正规化群的有理升给出。由此得所述无关性。

在 P033 (33.1) 左边逐面用 (36.2)。每个 \(W_\sigma\) 即 \(W_a\) 的面稳定子，保持面逐点。按有序对 \((\sigma,b)\) 的共同 \(W_a\) 轨改组，先固定 \(b\) 得
\[
     \sum_{[b]\ {\rm 有限阶}}
            \frac{A_b}{\det(q-w)}
             \sum_{\sigma\in C_b\backslash\mathcal A^b}
                    \frac{(-1)^{\dim\sigma}}
                         {|C_b\cap W_\sigma|},\qquad
                 C_b=C_{W_a}(b).
\]
内和指取不动公寓中的各面。一切只涉及有限个轨，因每个有限阶元均有不动点且面轨有限。分母变换由同轨 \(b\) 在 \(W_\sigma\) 中的出现次数为 \(|W_\sigma|/|C_b\cap W_\sigma|\) 得到。

令 \(\Lambda_b=X_*(S)^w\)。它在 \(\mathcal A^b\) 中为满平移格，在 \(C_b\) 中有限指数。沿 \(\Lambda_b\) 取商，内和等于
\[
                       \frac{\chi(\Lambda_b\backslash\mathcal A^b)}
                                               {[C_b:\Lambda_b]} .
\]
对每个面轨使用平移格在面上的自由作用即可。正维时商为正维实环面，Euler 数零。零维时 \(\mathcal A^b\) 是唯一顶点，内和为 \(1/|C_b|\)。故 P033 只剩 (36.1) 中的有限和。

## 3　体积常数

取标准超特殊点上的不可约有限尖表示 \(\tau\)。对 \(q\) 充分大可取 Coxeter 环面的正则字作 Deligne–Lusztig 诱导，见 P006。令 \(\pi=\mathrm{c\!-\!Ind}_{K_0}^{G_0}\tau\)。超尖性及不可约性可由紧诱导的 Mackey 判据直接看出。两个不同超特殊顶点的稳定子交在一端的有限约化包含真抛物幺根，且该幺根可在另一端的核内提起，故无交织。对应的紧支矩阵系数及正交给 \(d_\pi=\dim\tau\)。

对无穷处面 \(\sigma\) 取内点 \(y\)。计算 \(\pi_{\Gamma_{P_y}}\) 时，按超特殊顶点 \(x=g\cdot0\) 的 \(\Gamma_{P_y}\) 轨分解紧诱导。由 P033 §3，可经 \(\Gamma_I\) 搬到标准公寓而不改变余不变是否为零。若 \(x+y\ne0\)，对每一满足 \(\alpha(x+y)>0\) 的根，全部
\[
                       x_\alpha(t^{-\alpha(x)}u),
                                    \quad u\in\mathbf F_q ,
\]
在零端固定 \(x\)，无穷端落在 \(P_y\)。故该轨的有限稳定子已在 \(H_x\) 中给一份真抛物的整个幺根，尖性使贡献为零。

剩下 \(x+y=0\) 只在 \(y\) 为标准超特殊点的同型顶点时可能。只须在基室的这一顶点取 \(y=0\)。由 P034 §1 以及该处 \(\Gamma_y\) 对 \(H_y\) 满，恰一轨，稳定子核平凡，得到 \(R_y(\pi)=\tau^\vee\)。所以由 (36.3) 和 P033，
\[
                   e_{G_\infty}\operatorname{vol}([G])
                             =(-1)^r/|G_q|_{p'} .
\]
合并 §2 即得 (36.1)。此处计算仅用于固定 Haar 常数，并不要求正在研究的任意超尖有紧诱导模型。

