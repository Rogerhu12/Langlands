# P205　相邻深度的奇偶选择使主部的 Cartan 严格下降

用 [P203](P203-deep-common-Whittaker.md) 的记号。根系先取不可约。下述结论纯局部，统一涵盖所有特征和全部例外坏素数。输入 $r$ 已在原分式域 $k((t))$ 定义，这可由 P203 另在足够多的辅助点安排。记 $\omega_i^\vee$ 为基本余权，$\rho^\vee=\sum_i\omega_i^\vee$，$w_0\omega_i^\vee=-\omega_{i^\star}^\vee$。在伴随群中用余标，不要求每个余标在原群有升。

## 一　局部奇偶引理

取非空的互不相邻的单根集合 $J$，奇数 $M\ge1$。取

$$
 m_i=\begin{cases} M&i\in J,\\M+1&i\notin J,\end{cases}
 \quad a=(M+1)/2,\quad
 \lambda=2a\rho^\vee-\sum_{i\in J}\omega_i^\vee,\quad
 \eta=a\rho^\vee-\sum_{i\in J}\omega_i^\vee.
$$

设 $u_i=t^{m_i}$，$r\in N(k((t)))$ 满足 ${\rm Ad}^*_r f_u$ 整。则

$$
       \boxed{\quad v(r_\alpha)\ge -\langle\alpha,\eta\rangle .\quad}
                                                                  \tag{205.1}
$$

简单字再乘单位不改变此结果，按伴随环面的整元校正即可。

证明。可扩剩余域到代数闭包。置 $r'=\lambda(t)r\lambda(t)^{-1}$，假设 $r'\ne1$。用 P203 得

$$
              c=\min_\alpha v(r'_\alpha)/h_\alpha\ge a-1/2.
$$

假设 $c<a$。在有限分歧扩张中按 $\rho^\vee(t^{-c})$ 共轭 $r'$，得到整元，记其约化为 $v_0\in N(k)$，必不为一。若正根 $\beta$ 不在 $J$ 中，则它的支集必至少有一个顶点不在 $J$，因为 $J$ 是独立集。故

$$
       m_\beta\ge M h_\beta+1\ge a(h_\beta+1).
$$

结合 $v(F_\beta(r'))\ge m_\beta$ 和齐次性得到 $F_\beta(v_0)=0$。按 P203 §一，必有某个 $i\in J$ 的 $F_{\alpha_i}(v_0)\ne0$。所以 $2c=v(F_{\alpha_i}(r'))$ 是整数，从而 $c=a-1/2$。

现在证明 $v_0$ 在由 $J$ 生成的正幺根中。写 $v_0=b^-_1 w b^-_2$。左撤 $b^-_1$ 后，场在 $\mathfrak n^-$ 上仍为只支于 $J$ 的简单字。右侧 ${\rm Ad}^*_{b^-_2} f$ 在所有正单根上均非零。因此 $w$ 将每个单根送到正根或某个 $-\alpha_i,\ i\in J$。将这些确实出现的负单根所对应的互相交换的反射相乘为 $s$。$s$ 翻负的正根恰为被选中的单根，它们不可能同时是某个单根的 $w$ 像和另一个这种像的负。因此 $sw$ 将所有单根送到正根，$sw=1$。于是 $w\in W_J$，等价地 $v_0\in N\cap P_J^-=\prod_{i\in J}U_{\alpha_i}$。

但 $c$ 为半整数且非整数，各简单根上的 $r'_{\alpha_i}$ 赋值为整数，故 $v_0$ 的所有简单坐标为零。矛盾。于是 $c\ge a$，即 (205.1)。证毕。

这里奇偶性是**赋值格的性质**，不要求 $2\in k^\times$。无须对二次根的单位群取几何点。

## 二　相对于零挠子的 Cartan 界

由 (205.1) 有 $r=t^{-\eta}v t^\eta$，其中 $v\in N(k[[t]])$。$\eta$ 优势，故以 $\mu$ 记几何 Cartan 位置时

$$
    \mu(r),\ \mu(r^{-1})\ \preceq\ \eta-w_0\eta
                        =\lambda-\sum_{i\in J}\omega_{i^\star}^\vee .
                                                                  \tag{205.2}
$$

确 $t^{-\eta}$ 的位置为 $-w_0\eta$，右侧为两个位置之和，此处可直接用仿射 Grassmannian 卷积的 Cartan 上界，或分别对最高权模比较最小赋值并核对连通分量。两边位置都在余根格内。若 $\lambda$ 也在余根格，因根系不可约，$\sum_{i\in J}\omega_{i^\star}^\vee$ 为每个简单余根都出现的正整和。否则同样在有理余根锥中严格下降，但不能比较不在同一分量的 Schubert 闭包。

在 [P204](P204-critical-principal-parts.md) 中单独加入任意多个这种颜色的点。取 $\lambda\in X_*(T)$，令该点的 $D_i$ 重数为上述 $m_i$。其它辅助颜色的次数足够大就保证光滑性和全域有理性。应用 P203 时 $E$ 可只计辅助颜色，故允许额外颜色的 $M=1$。再由 (205.1) 将其在 $E$ 中的重数增至 $a$，得到更小的 (204.1) 和同一 (204.2)。特别 $M=1$ 时，$J$ 上的简单主部一律为零。F、E 型均可在单连格内实现非空 $J$。$F_4,E_8$ 任一顶点即可，$E_6,E_7$ 可取最高余根所给的基本余权。

(205.2) 度量的是临界挠子与**同一 $T_0$ 的零挠子**的相对位置。若改以 $T_*$ 为参考，则过渡元为 $t^\lambda r^{-1}$，其位置仍然是 $\lambda$，因为 $t^\lambda r^{-1}t^{-\lambda}\in N(k[[t]])$。这两个界不可混用。即使使用 (205.2)，还需证明误差的真实系数可由这些较小位置的球 Hecke 核产生。只知道其支撑在较小的 Schubert 闭包内，并不蕴含该结论。
