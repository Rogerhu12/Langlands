# L310　不保持截断的对应也有固定点公式

沿 L309。另假定 \(\bar D_0\to\bar X\) 的第二投影在靶 \(U\) 上拟有限。以下用 [Varshavsky，arXiv:math/0505564，Theorem 2.3.2 与 §1](https://arxiv.org/abs/math/0505564)。令 \({\rm Fr}\) 为选定有限定义域的 Frobenius 态射。允许先把所用的全部概形、支撑、旗编号定在同一有限域，\(\widetilde k\) 本身不要求关于该域下降。

## 1　边界局部不变

\(\bar X-U\) 对 \(\bar D\) 局部不变。具体地，所有“源在 \(U\)、靶在 \(\bar X-U\)”的对都属于
\[
               \bigcup_{i,\ a\ne b}
                         \overline{B_{i,a}}\times\overline{B_{i,b}} .  \tag{622}
\]
对 \(D_0\) 这是 (620) 和它在 \(U\times\bar X\) 已闭，对 \(E_i\) 由定义。右边是闭集且与对角无交。因此每个几何点有一个邻域 \(V\)，使 \(V\times V\) 避开上述坏点。此即 Varshavsky 的局部不变条件。并且 (622) 对 \(({\rm Fr}^n,1)\) 的扭对角也无交，因为旗片各自定义于底域。

对应 \(\bar D\) 真，且其靶在 \(U\) 时没有任一 \(\overline{E_i}\)，所以第二投影在这里仍拟有限。令 \({\cal F}=j_!L_U\)，其在 \(\bar X-U\) 限制为零。Varshavsky Theorem 2.3.2(c) 于是逐项适用，无须对应在整个边界拟有限。由其 Remark 2.3.3(c)，对充分大 \(n\) 有
\[
 {\rm tr}\bigl(R\Gamma_c(\widetilde k)\circ {\rm Fr}^{n,*}
                                     \mid R\Gamma_c(U,L)\bigr)
       =\sum_{\substack{d\in\bar D,\ d_2\in U\\
                              {\rm Fr}^n d_1=d_2}}
                          {\rm tr}(k_d^{(n)}).                       \tag{623}
\]
左端取交错迹。右端各点都在 \(U\times U\)，因为 \(U\) 定义在底域上，所以指标和局部项都只见原核。具体先在 \(\bar D\) 的开片 \(U\times U\) 取限制，再按 Varshavsky §1.5 的拟有限脚计算，得到普通茎迹。

## 2　多分支和实际迹

若原来的对应是有限个有限 étale 双脚对应的线性组合，\(D_0\) 取其支撑像的并，核由这些对应真推前得到。右侧等于各原对应在 \(U\times U\) 中的扭固定点按原系数计数。可用 Varshavsky Proposition 1.2.5 的真推前相容沿分支到乘积求和；也可在拟有限的靶纤维上逐个取直接和的迹。故压缩到闭支撑没有漏掉同一对点上的不同同构或重数。

左端的像在 \(eR\Gamma_c(U)\)，且此部分与 \(eR\Gamma_c(X')\) 相同。故可取在 \(e\) 部分的实际迹。若 \(U\subset X'\subset X\) 均为开，其中 \(X\) 是整个有限级空间，且 \(eR\Gamma_c(U)\to eR\Gamma_c(X)\) 同构，则左侧就是全空间上的原对应在 \(e\) 部分的迹。这里原对应作用于全空间由紧开截断的余极限定义，与 HK §6.1 一致。若所有扭固定点本来已在 \(U\)，则右侧也已是全空间的固定点公式。

**边界说明。** 原对应即使两脚有限 étale，限制到 \(U\times U\) 后也可能两脚都不真。不可直接用 Fujiwara 或把对全空间的某个 Hecke 迹当成截断迹。L309 建立的提升给真支撑和局部不变性，才是 (623) 的依据。
