# R74　有向基的精确权与所有阶的消极点

## 1　实 Euler 积分

设 \(V\) 为维数 \(d\) 的实向量空间，\(D\) 是对偶空间中一张有限非零权表，允许重复。取 \(\beta\) 使这些权在其上皆非零。每条出现的直线上取一代表 \(\alpha\) 使 \(\alpha(\beta)>0\)，令 \(\mathcal L\) 为代表集。令 \(m(\pm\alpha)\) 为该开射线上全部权的重数之和。记
\[
  p(u)=\#\{\zeta\in D:\zeta(u)>0\},\quad
  \Delta_\alpha=m(\alpha)-m(-\alpha).
\]
取 \(\ell\) 不落在任何由权张成的真子空间中，维数零时此条件空。规定空基的正锥为 \(\{0\}\)。有
\[
 \begin{split}
 I(t)&=\int_{\ell(\lambda)\ge0}
             t^{p(\lambda+0^+\beta)}d\chi_c^\mathbb R,\\
 I(t)&\in(t-1)^d\mathbb Z[t,t^{-1}],\\
 \left.\frac{I(t)}{(t-1)^d}\right|_{t=1}
   &=\sum_{\substack{S\subset\mathcal L\ {\rm 为基}\\
                 -\ell\in\sum_{\alpha\in S}\mathbb R_{>0}\alpha}}
                 \prod_{\alpha\in S}\Delta_\alpha
                 =:\mathcal V(D;\ell,\beta).
                                                                            \tag{74.1}
 \end{split}
\]
证明。对每个 \(\lambda\) 有点态恒等式
\[
  t^{p(\lambda+0^+\beta)}
   =t^{p(\beta)}
       \prod_{\alpha\in\mathcal L}
          \left(1+(t^{-\Delta_\alpha}-1)\mathbf 1_{\alpha(\lambda)<0}\right).
\]
选出的子集若不张成，对其共同零空间积分。因 \(\ell\) 在该空间非零，纤维为非平凡空间中的闭半空间，紧支 Euler 数为零。若选出超过 \(d\) 条线，乘积被 \((t-1)^{d+1}\) 整除。余者只剩一组基。写 \(-\ell=\sum c_\alpha\alpha\)，所有 \(c_\alpha\ne0\)。置 \(x_\alpha=-\alpha(\lambda)>0\)，条件变为 \(\sum c_\alpha x_\alpha\ge0\)。系数全正时域为开正交象限，给 \((-1)^d\)；全负且 \(d>0\) 时域为空。异号时，固定负系数那一组的坐标，正系数一组用其和作径向变量，角向是开单形，径向是起点为正的闭射线，故仍为零。每个 \(t^{-\Delta_\alpha}-1\) 的线性系数为 \(-\Delta_\alpha\)，给 (74.1)。当 \(d=0\) 时原积分在一点取值一。这也说明没有格指标或 \(d!\) 因子。

## 2　全局有理项的一阶以上消去

把 (74.1) 用于 R73 各个 \(C\)，权表 \(D_C\) 取 (72.3) 中切空间全部非零 \(A_\omega\) 权。按 R72 §3 忘去母完整细化旗后，令
\[
      b_{\omega,C}=\operatorname{Tr}_c
           \big(\dot\omega,\partial(f_e) C_{\rm partial},\mathscr D\big).
\]
迹为零纤维的紧支交错迹减一纤维的相同迹。若有旧点有限甲板，先作指定投射。因细化旗纤维连通，忘旗不改变连通分量的索引；母完整旗的系数来自部分旗。记 (65.1) 依 R71 换旗、并乘 \(\prod_i(-1)^{r_i}/|W(H_{M_i})|\) 的值为 \(\mathcal I_b\)。有合格轨时得到
\[
 \boxed{\displaystyle
 \mathcal I_b=
 \frac{\prod_i(-1)^{r_i}}{|\widetilde W|}
 \sum_{\omega\in\widetilde W}
 \frac{\varepsilon_0(\omega)}
      {\det(1-\omega\mid\mathfrak t/\mathfrak a_\omega)}
 \sum_C b_{\omega,C}\,
               \mathcal V(D_C;\ell_C,\beta).}                              \tag{74.2}
\]
没有合格轨时值为零。事实上分母唯一可能在一消失的因子为 \((t-1)^{d_\omega}\)。R73 的积分在每个分支已经整除该因子，只需对其余正规因子逐项求值，包括母旗多项式和 \(\mathscr D\) 的 Hodge 迹。此处保留了 \(\mathfrak t/\mathfrak a_\omega\) 的行列式；例如秩一反射给分母二。没有使用不同分支之间的有理函数相抵。

## 3　方向与三个检验

* 若 \(J\) 有限，\(T=1\)，则每项只剩本身的交错迹。这回到 R59、R64 的有限中央化群平均。
* 若某可见 \(C\) 上 \(\mu\ne0\) 且 \(\ell_C(-\mu)>0\)，则 \(\ell_C(\beta)>0\)，(74.1) 中不可能有基。若 \(\dim\mathfrak a_\omega=1\)，另一侧恰给 \(p_C(\beta)-p_C(-\beta)\)。这固定了闭半空间和负号。
* 若 \(\mu=0\)，单一标记的 \(\mathcal V\) 可能依赖 \(\beta\)。但对固定的 \(\omega\)，先把 R73 的原分子按所有可见 \(C\) 求和，(72.2) 证明此和对 \(\beta\) 的选择无关。不可据此改变每个标记所用的方向。即使 \(d_\omega>0\)，若非零差的直线不张成对偶空间，(74.1) 给零。

(74.2) 算的是参数端的稳定指标。要得离散重数还必须识别 \(b_{\omega,C}\) 所含的归一化交织作用，并把正维 \(\mathfrak a_\omega\) 的项同自守端常数项比较。
