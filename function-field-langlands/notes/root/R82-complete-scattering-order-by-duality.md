# R82　完整散射阶数与参数切权逐射线相等

这里不要求所有母外根在增长向量上非零。一次中间延拓空间 \(P\) 与各处旧点、辅助点的切权差加起来，**恰是**对应普通交织的总过墙次数。用对偶性同时处理幺正方向和非幺正方向。

## 1　完整比值

固定 R75 中的 \((\tau_b,\phi_e,\mu)\)、\(\widehat M=Z_L(A)\)。按 R81 选一条正射线及 \(\mathfrak n\)，写 \(\mathfrak n_b\) 为由 \(b\) 在此空间给的系统，\(\mathfrak n_b^-\) 为反向系统，二者对偶。对多自由次数扭在此墙的一般横截线取局部除子阶。用 \(L^B\) 表示在有限处集 \(B\) 去掉 Euler 因子的几何归一 \(L\) 函数。定义
\[
       g_\alpha^B=\operatorname{ord}
              \frac{L^B(0,\mathfrak n_b)}{L^B(1,\mathfrak n_b)} .            \tag{82.1}
\]
取零为正、极为负。变量指加在 \(b\) 上的额外复次数扭，读原点。各条真实 \(A\) 权是同向射线的正倍数，故对任一横截线，相同本征值给的阶数均按重数计，倍数不改变阶。由 T67 (3) 的逐未歧处比值，(82.1) 正是未单位化全域交织在 \(B\) 外球线的贡献。这只要求使用的实际母与 \(b\) 在 \(B\) 外有相同的母球头，不预设母的完整重数式。

定义 \(a_j^\pm(c)=\dim H^j(\bar X,j_*\mathfrak n_b^\pm)_{F_{\rm ss}=c}\)，用 \(+\) 指原射线。曲线的行列式公式与对偶性给
\[
   g_\alpha^\varnothing=
     \sum_{j=0}^2(-1)^{j+1}\big(a_j^+(1)-a_j^+(q)\big),\qquad
                    a_j^+(q)=a_{2-j}^-(1).                                  \tag{82.2}
\]
\(j_*\) 为开曲线上系统的普通层直像，移一位即中间延拓。这里同样允许 Frobenius 非半单，取广义本征空间。\(a_0^\pm(1)=\dim\mathfrak g_{\pm\alpha}\)，
\(a_0^\pm(q)=\dim E_{\pm\alpha}\)，下标均表所有同向权。因为 \(b\) 完全可约，此处几何不变部上的次数作用半单。由 (71.2)
\[
  \big(a_0^+(1)-a_0^+(q)\big)
       -\big(a_0^-(1)-a_0^-(q)\big)
        =\dim\mathfrak j_{+\alpha}-\dim\mathfrak j_{-\alpha}=0
\]
因 \(J\) 约化。此即 (82.2) 中零次、二次两组之和差一个总负号，故它们全部消去。

一次项 \(a_1^\pm(1)\) 恰为 \(\dim P_{\pm\alpha}\)。确实在 R57 的纯零系统 \(\tau_b\) 上，中间延拓一次上同调纯权一。在实方向 \(B_b=h_e+\mu\) 的权 \(k\) 处，\(b\) 的相应一次本征值绝对值为 \(q^{(1+k)/2}\)，故只能取 \(k=-1\) 且未扭的本征值为 \(\sqrt q\)，这就是 \(P\) 的定义。因而
\[
     \boxed{\displaystyle
       g_\alpha^B=\dim P_{+\alpha}-\dim P_{-\alpha}
           +\sum_{v\in B}\big(h_1^{N_v}(\mathfrak n)-h_{Q_v}^{N_v}(\mathfrak n)\big).
              }                                                              \tag{82.3}
\]
末项来自除去各局部比值，保留实际惯性，即有限惯性与 \(N_v\) 核的交。未用单个 \(L\) 函数在边界上正则；零、极的抵消是在完整比值里验证的。

## 2　辅助点与旧点使用同一切空间恒等式

在可见辅助点 \(i\)，令 \(\widehat P'_i\subset K_i'\) 为标记给出的部分旗，\(\widehat D_i\) 为其商母。只按 R71 局部的有效位置计算。可令 \(A\) 落在该旗的一份 Levi 中，投进 \(R_i\)，所以中央化商母。\(\mathfrak h_i'\) 是 \(t_i'\) 的一特征空间，\(V_i'\) 是 \(Q_i^{-1}\) 特征空间。全 \(\mathfrak l\) 上 \(1,Q_i^{\pm1}\) 这三份特征空间都已在 \(\mathfrak k_i'\) 中，见 R60。辅助点的有限惯性为幺，Deligne \(N_i\) 仍然保留。

从部分旗关联向量丛计算正切，沿 \(A\) 的非零权部分，其类为
\[
    [\mathfrak h_i'/(\mathfrak h_i'\cap\widehat{\mathfrak p}'_i)]
         +[V_i'\cap\widehat{\mathfrak u}'_i]-[V_i'/U_i'] .                   \tag{82.4}
\]
确实商母内向量和母完整细化旗都无移动方向，开条件不改变切空间，取正规片用 R71 的横截。这恰为 R72 (72.3) 的后两项在辅助处的合并，用向量丛和用开轨上齐性纤维计算相同切空间。用 R81 §1 的证明于 \(\mathfrak n\cap\mathfrak k_i'\)，得其正负差为
\[
   L_{i,\alpha}+h_1^{N_i}(\mathfrak n)-h_{Q_i}^{N_i}(\mathfrak n),\qquad
   L_{i,\alpha}=\sum_{\substack{\theta|_{\mathfrak a}\in\mathbb R_{>0}\alpha\\
                      \theta\in\widehat{\mathfrak u}'_i}}
       \big(\mathbf1_{\theta(t_i')=Q_i^{-1}}+
             \mathbf1_{\theta(t_i')=Q_i}-2\mathbf1_{\theta(t_i')=1}\big).     \tag{82.5}
\]
这里按绝对根取和，公共环面含 \(A,t_i'\) 并适应该旗。若 \(\alpha(\mu)\ne0\)，三份特征空间均无此射线，因为 \(\mu\) 中央化 \(K_i'\)，所以两项分别为零。若 \(\alpha(\mu)=0\)，正是 T73 (73.2) 和 (73.3) 合并的数，也等于 SG88 §4 的 (85.5) 加该处去局部因子项。分次格校正按 SG88 (88.4) 在全图完成后外插 \(N_{\rm aux}=-1\)，此处 \(N_{\rm aux}\) 为乘子指数，与 Deligne 降元无关。

## 3　逐位置的总等式

令 \(B\) 由全部旧点及使用相对 EP 的辅助点组成，普通旧测试按 SG91 分解。对每组保留标记及每条射线，参数端的有向差 \(\Delta_\alpha\) 与自守端 Hilbert 级数的负半空间幂增量 \(m_\alpha\) 满足
\[
 \boxed{\qquad
   \Delta_\alpha
       =g_\alpha^B+\sum_{v\ {\rm old}} L_{w_v,\alpha}
                        +\sum_i L_{i,\alpha}
       =m_\alpha .
       \qquad}                                                               \tag{82.6}
\]
第一等号是 (72.3)、(80.5)、(81.1)、(82.3) 和 (82.5)。第二等号是 R81 (81.2)、SG93、SG88 的有序格次数和未歧全域比值。普通旧处中若额外保留某个变化点在该闭点的实际有限长读数，也须按 SG91 分解，与原旧点一样计入 \(B\)。若直接使用球线则可从 \(B\) 拿掉并从局部和中拿掉。对于所有分量迹，标号须在所取元素下固定，维数不取其固定部分。

R74 中负半空间使正切指数减少 \(\Delta_\alpha\)，分母是 \((t-1)^d\)。SG84 的 Hilbert 式使次数增加 \(m_\alpha\)，分母是 \((1-t)^d\)。因此 (82.6) 给完全相同的
\[
     \sum_{S:\,-\ell\in\operatorname{Cone}_{>0}(S)}
                              \ \prod_{\alpha\in S}\Delta_\alpha
\]
系数，其中 \(S\) 遍历无序基。这一步回答多墙同时退化的数值问题。它需要 SG89、T74–77 在实际图上实现联合齐次计算的前提，且尚须比较这些数字所乘的**母上的完整迹**。
