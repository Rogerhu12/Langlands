# P071　远端求和的拟多项式与截断独立性

沿 [P070](P070-truncated-twisted-character.md)。在 \(k\) 上固定导子 \(\mathcal O_k\) 的字 \(\psi\)，对偶变量同样取整数环体积一。在 \(L\) 上用 \(\psi\circ\operatorname{Tr}\) 作 Fourier 正变换，原变量仍取整数环体积一。记
\[
        \widehat H_h(z)=\int_{k^\Delta}H_h(x)\psi(-z\cdot x)\,dx,\quad
        C_{\sigma,\gamma}(\mu)=
                \widehat E_{\sigma,\gamma,b_\mu}((-d_{\mu_i})_i)
                         \quad(\mu\in\mathbf Z^\Delta).
\]

**命题。** 对固定的 \(\pi,A\)，存在函数 \(D:\mathbf Z^\Delta\to\mathbf C\)，使对每个 \(F\)
\[
 \begin{split}
             \lim_{m\to\infty}q^{-md}\operatorname{tr}(\pi(f'_m)A)
              =\sum_{h_0}\int_{\mathfrak p_k^d}
                     \int_{(k^\times)^\Delta}
                         \widehat H_h(z)D((v_k(z_i))_i)\,dz\,dy_0 .
                                                                  \tag{71.1}
 \end{split}
\]
其中 \(dz\) 为加性量。在每一各坐标有共同下界的区域内，\(D(j)\) 至多按 \(\|j\|\) 多项式增长。这里暂不使用 Whittaker 余不变。

## 1　去掉变动的下端

对 (70.3) 作 Fourier 反演。忽略坐标为零的零测集，令 \(z_i=\varpi^{j_i}u_i\)，\(u_i\in\mathcal O_k^\times\)。由 \(c_{\sigma,\gamma}\) 的扭紧环面不变性，在 \(N(L)\) 上按各简单值 \((u_i)\) 的有理紧环面换元，可得
\[
               \widehat E_{\sigma,\gamma,b_\nu}((-d_{\nu_i}z_i)_i)
                                     =C_{\sigma,\gamma}(\nu+e j).
\]
因 \(\widehat E\) 在有限族内，有固定 \(M\) 使 \(C(\mu)\) 在任意 \(\mu_i<-M\) 时为零，且对每个 \(\mu_i>M\) 把该坐标增加 \(e\) 不变，其他坐标任意。以下暂略下标 \(\sigma,\gamma\)。

可把 (70.3) 里的各 \(\nu_i\ge-\kappa m\) 条件全部删去，代价为一致 \(o(1)\)。确 \(\widehat H_h\) 是固定有限多个紧支函数，故 \(j_i\ge-B\)。在固定 \(j\) 处，任意有贡献的项满足
\[
              \mu_i=\nu_i+ej_i\ge-M,\qquad
              \beta_a(\mu)\le R_a-em h_a-\gamma_a+e\beta_a(j)
                                                       \quad(\forall a).
\]
每支最高根在该支各坐标都有严格正系数，故总项数至多 \(O((1+m+\|j\|)^r)\)，且每项有界。删下端新加入的项必有某个 \(j_i>(\kappa m-M)/e\)。其加性量按 \(q^{-\sum_i j_i}\) 衰减，在 \(j_i\ge-B\) 中求和即给 \(o(1)\)，对所有许可半径一致。

## 2　按单个整数参数拟合

考察
\[
                S_{\sigma,\gamma}(b)
                    =\sum_{\mu:\,\beta_a(\mu)\le b_a\ \forall a}
                                        C_{\sigma,\gamma}(\mu).
\]
当每个 \(b_a\) 充分大时，这是 \(b\) 的拟多项式。具体，各 \(\mu_i\) 在 \([-M,M]\) 中逐值固定，或写作 \(t_i+e l_i\)，其中 \(M<t_i\le M+e,\ l_i\ge0\)。各这样的盒中 \(C\) 恒定。记 \(\beta_a=\sum_{i\in\Delta_a} b_{ai}\alpha_i\)。在单个盒中，每个分支的计数生成函数至一 Laurent 单项因子外是
\[
                 \frac1{1-x}\prod_{i\in I_a}\frac1{1-x^{e b_{ai}}},
\]
其中 \(I_a\) 是该支取尾部的坐标。各极点都是单位根，作部分分式分解即得要求。取所有 \(e b_{ai}\) 的公倍数 \(D_0\) 作为共同周期，次数统一有界。不同分支只作乘积。

令
\[
               R_a=em h_a+D_0 l\qquad(\forall a)
\]
其中 \(l\) 取整数区间 \([C_3m,2C_3m]\)，\(C_3\) 为充分大的固定正整数。这是 P070 可用的半径族。给定每个 \(\sigma,\gamma,j\)，定义 \(P_{\sigma,\gamma,j}(l)\) 为
\[
                S_{\sigma,\gamma}((D_0l-\gamma_a+e\beta_a(j))_a)
\]
对充分大 \(l\) 的多项式。对 \(j_i\ge-B\)，所有这些表达式同时在充分大 \(m\) 的上述区间内与多项式相等，因阈值只须各分支的自变量有统一下界。各多项式次数有统一上界，系数按 \(j\) 至多多项式增长。其构造与 \(F,C_3\) 无关。

## 3　精确截断消除正次

由 §1、§2，(70.3) 变为
\[
              q^{-md}\operatorname{tr}(\pi(f'_m)A)
                       =P_F(l)+o(1),
\]
其中
\[
             P_F(l)=\sum_{h_0}\int_{\mathfrak p_k^d}
                   \int_{(k^\times)^\Delta}\widehat H_h(z)
                         \sum_{\sigma,\gamma}P_{\sigma,\gamma,j(z)}(l)
                                                  \,dz\,dy_0.
\]
各系数绝对可积，故这是一个与 \(m\) 无关的多项式。左端按 P070 的精确截断，完全不依赖 \(l\)。取 \(l=C_3m\) 和 \(2C_3m\) 相减，其差趋于零迫多项式常数。取
\[
                         D(j)=\sum_{\sigma,\gamma}P_{\sigma,\gamma,j}(0)
\]
即得 (71.1)。注意这里并未断言逐个胞腔或逐个 \(z\) 的正次系数消失。所有正次项只在完整迹中相消。
