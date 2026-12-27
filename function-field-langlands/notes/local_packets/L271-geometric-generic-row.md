# L271　用全域 Hartl–Pink 曲线读出普通谱标号的弱类重数

本文先把数值推理与几何比较拆开，明确所需的最小几何式。依据是 [Li-Huerta, Theorem 5.11](https://math.mit.edu/~sdlh/papers/hp.pdf)，下称 HP；[Lafforgue–Zhu, Proposition 1.2](https://arxiv.org/abs/1811.07976)，下称 LZ；[Scholze, Geometrization motivically](https://people.mpim-bonn.mpg.de/scholze/MotivicGeometrization.pdf)，下称 MG；及 HJ 精确纤维。**不**预设 HP Conjecture F、完整局部范畴对应、\(c_i\) 真特征标或尚未公布的导出全球 Drinfeld 引理。

## 1　记号

取 T221 的分裂中心连通模板，非空有限 \(Y\)，各处指定椭圆局部 Weil 头 \(r_v\)。无穷远群只指所有指定点的全层极限。固定中心次数格 \(\Xi\) 与椭圆有限像球弱类 \(\mathscr E\)，\(\Omega=\mathscr E_r\) 为命中该 \(Y\) 元组的严格来源。令
\[
     A=\prod_{v\in Y} A_v,\qquad
           B_\sigma=\mathcal S_\sigma
                \ \hookrightarrow A,\quad \sigma\in\Omega.
\]
每个坐标本身即单射，因为在同一对偶群中限制半单头时只是少了些中央化条件，除的中心相同。每一地方的框改变只作内共轭。取 \(Y\) 以外的泛维数和同一层次，\(m_i\) 记 T221 的真实普通重数。R218 的谱作用给各地方泛件 \(g_v\) 及成员标号 \(\rho_{i_v}\in\operatorname{Irr}(A_v)\)，记
\[
    g=(g_v)_v,\quad \rho_i=\boxtimes_v\rho_{i_v},\qquad
    d_i=\dim\rho_i=\prod_v c_{i_v}(1).
\]
若将所有谱名统一对偶化，以下不变量维数不变。

LZ 对每个 \(\sigma\) 给 \(B_\sigma\) 的有限维表示 \(M_\sigma(g)\)：在 LZ 的 \(A_\sigma\) 中取 \(Y\) 各 \(g_v\) 的普通重数空间并在外侧读同一泛维数。不预设 Hecke 半单性，可取有限层半单化或在普通简单成员上取迹，忽略上同调分次并对各次数求和。LZ 只给实际存在的来源；若 \(H_{\emptyset}\) 在该全泛位置确有一次，则它在 \(A_\sigma\) 中存在。按 R198
\[
                           \dim M_\sigma(g)^{B_\sigma}=1.             \tag{534a}
\]

所需几何比较为 \(A\) 的普通表示或其虚类等式
\[
            \sum_{\sigma\in\Omega}
                      \operatorname{Ind}_{B_\sigma}^A M_\sigma(g)^\vee
                         = \sum_i m_i\,\rho_i^\vee .                 \tag{535}
\]
此处两边均写对偶，具体约定以 L274 为准。若只用 Euler 交错求和，必须先确保 \(M_\sigma(g)\) 没有未控的负项，不能直接从 Euler 维数得出真表示的一维性。

## 2　维数恰好锋利

由 T221 与 L261 的正交性，在每份 \(B_\sigma\) 上有
\[
\begin{aligned}
 \sum_i m_i d_i
  &=\sum_{\sigma\in\Omega}
      \frac{1}{|B_\sigma|}
      \sum_{s\in B_\sigma}
          \prod_{v\in Y}\sum_{i_v} c_{i_v}(j_v(s))\,
                                \overline{c_{i_v}(1)}\\
  &=\sum_{\sigma\in\Omega}|A|/|B_\sigma| .                          \tag{536}
\end{aligned}
\]
各 \(c_{i_v}(1)\) 是正整数。第二步只用每个矩阵列 \(s\ne1\) 与单位列正交，和 \(\sum d_{i_v}^2=|A_v|\)。非空 \(Y\) 与 \(B_\sigma\hookrightarrow A\) 保证所有非平凡项消失。

另一方面 (535) 的左维数为 \(\sum_\sigma [A:B_\sigma]\dim M_\sigma(g)\)。每项的最后因子至少一，故必全等于一，结合 (534a) 即得
\[
       M_\sigma(g)=\mathbf1,\qquad
       \boxed{\ m_i=\sum_{\sigma\in\Omega}
                         \dim(\rho_i|_{B_\sigma})^{B_\sigma}\ }.     \tag{537}
\]
此式给普通有限群标号的**弱类**重数，没用非椭圆处的有序行或局部标号。

## 3　还缺什么

若 (535) 的比较进一步与所有全球游程的标量作用交换，则对每份 \(\sigma\) 可独立抽出
\[
   \operatorname{Ind}_{B_\sigma}^A M_\sigma(g)^\vee
         =\sum_i m_{i,\sigma}\,\rho_i^\vee,\qquad
       m_{i,\sigma}=\dim(\rho_i|_{B_\sigma})^{B_\sigma}.                \tag{538}
\]
仅当 \(|\Omega|=1\) 时 (537) 直接给此式。HP Theorem 5.11 的字面结论只含边界各处的局部 Weil 群与外侧普通球 Hecke，不能径以全球游程代换。全泛质量的校准 (534a) 可在全球一端独立完成，完全不要求上述加强。

即使只有 (537)，若取 T221 §4 的一个满像椭圆点和任意多个同头复制点，T221 与 (537) 对照便给所有多重矩
\[
    |A_v|^{-1}\sum_{s\in A_v}\prod_j c_{i_j}(s)=
    |A_v|^{-1}\sum_{s\in A_v}\prod_j\operatorname{tr}\rho_{i_j}(s).
\]
有限集合上的多项式插值表明，矩阵 \(c_i(s)\) 是普通特征标表**统一置换共轭类列**所得。置换保持类大小，且固定单位类。不要从此立即断言每一行都是原有限群的特征标，仍需控制这个列置换。

L272–274 将依次核系数比较、中心格与尖点截取、张量测试与 (535)。
