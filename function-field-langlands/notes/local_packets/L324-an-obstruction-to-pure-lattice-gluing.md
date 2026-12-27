# L324　有限群粘合的阻碍与已得的素局部整性

令 \(d(s)=\det(1-s|\mathfrak u)\)。沿 L323。

## 1　任意积乘 \(d\) 是虚角色

再假定 R266 的任意内荷整矩。则对所有实际行的普通乘积 \(f=\prod_i c_{\pi_i}\)，有
\[
                             df\in R(S).                            \tag{657}
\]
确对每个不可约特征标 \(\chi\) 取相应荷，L323 式 \(N^t E_JX_e=B_eD_e\) 在非椭圆列也成立，因为 \(E_J\) 杀掉这些列。故 \(d\overline\chi\) 为实际行的整线性组合。于是
\(\langle\chi,df\rangle=|S|^{-1}\sum_s(d\overline\chi)(s) f(s)\)
为整数，由 R266。这里没有假定实际行取复共轭后仍在整格内。

取有理素数 \(l\) 及 \(l'\) 元 \(z\in S\)，设 \(\mathfrak u^z=0\)。对任一 \(l\) 子群 \(P\subset C_S(z)\)，
\[
     a\longmapsto f(za)\quad\text{在 }P\text{ 上的角色系数属于 }
                          \mathbf Z_{(l)}[\mu_{\operatorname{ord}z}].
                                                                     \tag{658}
\]
确将 (657) 拉回 \(\langle z\rangle\times P\)，先在第一因子代值。\(d(z\,\cdot)\) 是后一个环上 \(R(P)\) 的可逆元。乘法矩阵特征值为 \(d(za)\)，在每个 \(l\) 上方的素理想模掉时都等于 \(d(z)\ne0\)，因为 \(a\) 的特征值为 \(l\)-幂阶根单位且与 \(z\) 交换，\(z\) 的每个非平凡特征值为素于 \(l\) 的阶。故行列式是单位，得 (658)。

## 2　抽象反例

以下只是有限群上的反例，**不主张由某个真实 Weil–Deligne 参数实现**。它说明即使 R279 的交换组正性延到任意交换子群，L323 的格同构也不自动给出真角色。

取 \(V=\mathbf F_2^2\)，
\[
      A=V\oplus V,\qquad S=A\rtimes\langle q\rangle,\qquad
        q(x,y)=(y,x),\quad q^2=1,\qquad
        \mathfrak u=\mathrm{sgn}(S/A).
\]
暂取中央荷平凡且 \(\bar Z=1\)。椭圆集合为 \(qA\)，行列式为二。普通一次字恰为
\[
            \lambda_{b,\epsilon}((x,y)q^j)
                  =(-1)^{b(x+y)}\epsilon^j ,
       \qquad b\in V^\vee,\quad\epsilon\in\{1,-1\}.
\]
余下不可约均从不被交换保持的 \(A\) 字诱出，维二，在 \(qA\) 上为零。这些可直接由指数二 Clifford 理论给出。

取一个非幺 \(T\in{\rm GL}(V^\vee)\)。构造假表
\[
     c_{b,\epsilon}|_A=\lambda_{b,\epsilon}|_A,\qquad
     c_{b,\epsilon}|_{qA}=\lambda_{Tb,\epsilon}|_{qA},
\]
其余二维行保持原样。取 \(Tb\ne b\)，该行并非一次字，因 \(q\) 和 \(A\) 上的值本应唯一确定它。但满足下列所有性质。

* 在任意交换子群上的限制都是真角色。含 \(qA\) 元的交换子群与 \(A\) 交在 \(A^q\) 中，而 \(A^q\) 是对角子群，全部 \(\lambda_{b,\epsilon}\) 在它上面为一。于是这样的子群上 \(c_{b,\epsilon}\) 就是 \(\lambda_{Tb,\epsilon}\) 的限制。
* 普通表酉且单位列不变，膨胀 \(S/A\) 的行全部不变，所有真母 \(A\) 的限制正确。乘法表也与原先完全相同。确两个一次行相乘由 \(T\) 线性给出，一次行乘二维在 \(qA\) 为零；两个二维相乘在 \(qA\) 亦为零，其一次组成总成对含有两种 \(\epsilon\)，所以保持原式。故任何阶普通矩都为非负整数。
* 令 \(E\) 为通常乘 \(1-\mathrm{sgn}\) 在不可约基上的矩阵。它只在每对一次字上给 \(\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)\)。所有椭圆列保持 R246 的归一配对，(653) 可取完整置换，具体在一次标号上用 \(b\mapsto T^{-1}b\)。对任意实际输入 \(\alpha\)，\(c_\alpha|_{qA}\) 都是某个真字的限制或零，故 \(c_\alpha\chi\) 在此陪集也是虚角色限制，L320 的 (640) 在 \(E\) 整像中仍可满足。对 \(t\in A\) 两边在带 \(E\) 的等式中均零。尤其 (654) 的格嵌入为满。

抽象上，若设 \(c_{b,\epsilon}\) 是虚特征标，则经单位概率范数一可知它为真正一次字，致矛盾。故仍缺跨椭圆和非椭圆的粘合信息。对本例，只要另外知道 (655) 所取的 \(a\) 同时满足 \(f_a|_A=\chi|_A\)，便立刻排除 \(T\ne1\)。因此几何上保留同一局部测试的弱 Jacquet 限制比孤立的整 Euler 配对更强。
