# S082　正则盘与任意基本盘并存的刚性权重

沿 S052、S078–079。\(G_{\rm der}\) 单连，\(Z=Z(G)\) 为环面，\(D=\widehat G\)，\(K=D_{\rm der}\)，\(C=Z(D)\)，\(E=Z(K)\)。在 \(Y\) 给有限个基本升
\[
       l_v\in L=X^*(C),\qquad h_v=l_v|_E,\qquad b_v=b_{v,l_v}.
\]
按 S052 (200) 与实际内型 \(J_v\) 上的刚性框对齐。允许原 \(G\) 的任意野分歧。不要求这些位置的 \(h_v\) 已经相干。在另选的好处分裂盘 \(z\) 取
\[
    \lambda\in X_*(T_G)=X^*(\widehat T),\qquad
    \lambda|_C+\sum_{v\in Y}l_v=0\quad\text{在 }L,\qquad
    b_z=\lambda(\varpi_z).                                        \tag{282}
\]
\(\lambda\) 严格优势并满足 S078 的所有规避条件。这总能做到，因为固定中央限制后仍可加任意导余根。\(d=\langle2\rho,\lambda\rangle\) 现在可奇。

**结论。** 取 \(x,\mathscr E\) 如 S079，取正规化的 Igusa 上同调 \(\mathscr I_{l,\lambda}^{\rm ren}\)，\(Y\) 处在 \(J_v\) 上任意强正则测试。将 \(x\) 框定好后，从 \(S_\sigma\) 的 \(s\) 取精细升 \(t\in K\)，即 \(t c\in C_D(\sigma)\) 在 \(S_\sigma\) 取 \(s\)。有
\[
 \boxed{\displaystyle
 D_{l,\lambda}(f_Y)=
   \sum_{\sigma\in\mathscr E}\frac1{|S_\sigma|}
    \sum_{s\in S_\sigma}\lambda(t)^{-1}
                  \prod_{v\in Y} X_{h_v,t,\sigma_v}(f_v).}
                                                                   \tag{283}
\]


这里左侧同 (273)，只改 \(Y\) 的盘，右侧 \(X\) 取 O039 (39.1) 的有序列。若 \(t\mapsto et\) 且 \(e\in E\)，(39.2) 给右侧各项总变化为
\(\lambda(e)^{-1}\prod_v h_v(e)^{-1}=1\)。
这是任意 \(E\) 元，不限图不动部分。以下采用 S079 同样的谱输入。

## 一　高平移的附加基本盘

各地选 [Hamacher–Kim 式 (4.22.2)](https://arxiv.org/pdf/2208.01069#page=31) 的 decent 代表。S078 §一 的大间隙证明仍成立。确在各个 \(v\in Y\) 上，一份由最高线给出的有理根格字在基本盘上的回返标量赋值为零。取公共高次幂，半线性回返为中央 Newton 余标乘系数 Frobenius 幂，该中央余标在表示上恒等。用同一盘的坐标中任一非零分量算赋值即得零，再除回返次数。这给与单盘相同的最高线矛盾。

计数时 Frobenius 的高幂除 \(n\lambda\) 外，在 \(Y\) 给一份固定中央阿代尔元 \(c_*\) 的相应幂。确在每个基本盘，幂后的 Newton 平移在 \(Z(F_v)\)，取适当共同回返倍数即可。把它视为 \(z\) 处取幺的阿代尔元。在固定有限层，某个幂已在 \(Z(F)\Xi K_{\rm lev}\) 内。理由是
\(Z(F)\backslash Z(\mathbf A)/\Xi\) 紧，整层与它的相交给开子群。全域有理中央元由丛上中央同构消去，\(\Xi\) 由预定自由次数格消去。故增大共同整除条件后，此次高平移计算仍可在 \(Y\) 用原来的测试。这里只规定一组测试及其固定层，未取对全部层的统一幂次。


## 二　局部配对的完整计算

固定一份命中的有理稳定不变量，准裂基页为 \(\gamma\)，环面为 \(I\)。对 \(v\ne z\) 的实际 \(y_v\)，记
\(\kappa_v(y_v)\in B(F_v,I)=X_*(I)_{\Gamma_v}\)
为 S078 (271) 中的地方类，现用 \(g^{-1} b_v\sigma(g)\) 计算。取一份标记如 N045 (45.1)，写 \(u_t=t c_b\in \widehat I^\Gamma\)。有
\[
       \langle\kappa_v(y_v),u_t\rangle^{-1}
             = p_v(t,y_v)\,l_v(c_b)^{-1}.                          \tag{284}
\]
其中 \(p_v\) 是 N045 §二 的刚性因子。取 \(l_v=0\) 包含所有表外位置。

证明。取 S052 (202) 的地方同构。相对于 \(y_v\) 与 \(\gamma\) 的同一搬运，把 \(b_v\) 约化到 \(I\)。在两带同时存在的扩张环面类中，得到
\[
             \kappa_v(y_v)
                = X_v(y_v)\ \text{的像}+ c_{v,l_v}
                         \qquad\text{于 }B^e(F_v,I).              \tag{285}
\]
确将 \(G\) 挠子选定与 \(\gamma\) 的相对同构后，自同构缩到 \(I\)。在刚性端可将搬运者提升到 \(G_{\rm sc}\) 的平坦点，余圈为 N045 §二 的 \(I_{\rm sc}\) 上 \(X_v(y_v)\)。中央张量只在 \(Z\) 增添 S052 的 \(c_{v,l_v}\)。两份搬运者实现同一实际点时差在 \(I\)，故 (285) 的 \(I\) 类相同。此处使用 (200) 的实际同构，不能只比较伴随内扭的同构类。


将 (285) 用 [Dillery 地方刚性对偶第 7 节](https://arxiv.org/pdf/2008.04472#page=71) 及 [扩张环面类定理 3.6、命题 3.9](https://arxiv.org/pdf/2602.19382#page=19) 写成余标。令 \(\eta_v\in X_*(I_{\rm ad})\) 代表刚性类，允许改动 \(I_{\Gamma_v}X_*(I_{\rm sc})\)，令 \(l_v^Z\in X_*(Z)_\mathbf Q\) 表示 \(l_v\)。将 \(X_*(I_{\rm ad})\) 放入 \(X_*(I_{\rm sc})_\mathbf Q\)，则
\[
       \kappa_v(y_v)\equiv\eta_v+l_v^Z
                       \pmod{I_{\Gamma_v}X_*(I)}
                    \qquad\text{于 }X_*(I)_\mathbf Q .
\]
特别右端为整点。也可直接用 fppf 正合列 \(I_{\rm sc}\to I\to G/G_{\rm der}\) 和 S052 §三 的带计算验明。更具体地，
\[
  X_*(I)=\{(\eta,l)\in X_*(I_{\rm ad})\oplus L:
                                  \eta|_E=l|_E\},
\]
因为对偶极大环面是
\((\widehat I_{\rm ad}\times C)/\{(e,e^{-1}):e\in E\}\)。
故 \(\eta_v+l_v^Z\) 在 \(u_t\) 上的值为 \(\eta_v(t)l_v(c_b)\)。无须把两份有理余标在同一环面元上分别取有理幂。\(u_t\) 不动使模增广项的选择无关，\(\eta_v(t)^{-1}=p_v(t,y_v)\)，得 (284)。


## 三　全域相消与符号

(271) 的全域升判据仍用 \(X_*(I)_\Gamma\)。总和在自由商为零，因模中心椭圆且在交换化的绝对和由 (282) 为零。故仍只对 \(P_I\) 作 Fourier 展开。选同一标架，一份 \(u_t\) 的权为
\[
 \lambda((u_t)_z)^{-1}
        \prod_{v\ne z}\langle\kappa_v(y_v),u_t\rangle^{-1}
    = \lambda(t_z)^{-1}
        \prod_{v\ne z}p_v(t,y_v) .                                 \tag{286}
\]
这里 \(t_z\) 由实际有序环面盒给出的搬运确定，\(c_b\) 的各项由 (282) 严格相消。各 \(v\) 的 \(l_v\) 与 \(\lambda\) 都以全域延拓处标号，中心在 Weyl 搬运下不变，未将任一 \(c_b\) 假定为图不动。若改 \(u_t\) 的升，至多再乘共同 \(C^\Gamma\)，同理相消。

最后 (269) 的上同调移位额外给 \((-1)^d\)。在各基本盘 Kottwitz 号为
\[
                      e(J_v)=h_v\big((2\rho)(-1)\big)
\]
其中 \(2\rho\) 是物理正根和，作为 \(K\) 的余标，见 N053 §五 的半根和计算。故
\[
                   (-1)^d=\prod_{v\in Y}e(J_v).
\]
由此 (286) 与 (274) 一起正给 O039 的实际有序列，符号没有遗漏。N047 的椭圆性只需在导余根方向规避超面，(282) 无妨。逐份升计数及还原 \(x\) 的方法同 S079，得 (283)。证明不要求有一份全域基本类局部化到整组 \(b_v,b_z\)，实际的 \(z\) 盘一般为非基本。

