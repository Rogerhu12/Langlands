# L77  无全局严格自扭时任意中心与实际内型的未平均公式

沿用 L76 的记号。令 \(\mathcal C\) 为椭圆 Arthur 球弱类。以下以 L64 的严格增强及 L69 的普通公式 (198) 或其加强版为输入。所有提升只用 [T44 §§1–3](../trace_stabilization/T44-ordinary-average-by-fibres.md) 及其引用的 cc9/R1878、R2019，故沿用这些论证的假设。

## 1  乘字对完整 excursion 的共轭

固定 L76 的有限字 \(\nu\)。在坏点取足深的满层 \(N\)，使局部截面和整个层均在 \(\nu\circ q\) 的核中，再对原层取回幂等角。选择分裂球点 \(y\notin N\)，使 \(\nu_y=1\)。这样的 \(y\) 有无穷多个，因为可在有限分裂扩张中取全分裂点。取 \(y\) 的实际有限层球离散谱为整的一个辅助素位，见 R09 及 L63。令 \(\widehat\nu:W_F\to\widehat Q\) 为与本稿几何 Frobenius 约定相配的类域论字，经对偶嵌入视为 \(\widehat B\) 中央字。

**命题。** 乘字 \(M_\nu\) 将任一严格特征 \(b:W_F\to\widehat B\) 的广义因子同构到 \(\widehat\nu b\) 的广义因子。若右平移和 Artin 同构反向搭配，则文中 \(\widehat\nu\) 一律换成其逆。

证明先在紧支撑空腿空间进行。取给定 \(\nu\) 的射线模 \(N_0\subset N\)，非空。将各步 \(B\)-丛及层结构投到分裂环面 \(Q\) 的带 \(N_0\) 刚性化的 Picard 群 \(P\)。这个操作在坏处只需局部整模型上的 \(q\) 与取得的 \(N_0\) 级框。具体可取连通抛物模型。幺正字符 \(q^*X^*(Q)\) 各为有理代数字，均延至该模型的整可逆函数。确模型光滑且特殊纤维几何连通，竖约子只能为整纤维倍数，沿单位截面阶数为零。于是在坏处再加深到 \(N_0\) 以上的同余层即可。若原层非抛物，先取共同细化。

设标签各腿在 \(\widehat Q\) 上的权为 \(\lambda_i\in X_*(Q)\)，可逐不可约项计算，创生湮灭要求 \(\sum\lambda_i=0\)。在这些腿的 shtuka 上，源丛的投影 \(a\in P\) 满足
\[
              ({\rm Frob}-1)a=\sum_i\lambda_i[x_i] .                    \tag{208}
\]
按修改方向等式可整体带负号。右边的点在 \(P^0\) 上，\([x_i]\) 是相应开曲线上的带自然刚性化的点因子。该式在对角碰撞处仍成立，因为总相对位置在 \(Q\) 上相加。若用 \(\Xi\) 则改为 \(P/\Xi_Q\)，其中 \(\Xi_Q=q(\Xi)\)。\(\nu\) 在 \(\Xi_Q\) 上平凡。L64 §4 说明源次数可在 \(\Xi\) 商前后相容地处理。

在 \(P\) 的每个次数分量取 \({\rm Frob}-1\) 的 Lang 覆盖。各分量均有有理点，由 Lang 定理，故可选一组次数基底的有理升。以 \(\nu\) 的 \(P^0(\mathbb F_q)\) 限制推前该覆盖成一条乘性秩一 Weil 层，再以各有理升的 \(\nu\) 值规定其在全 \(P\) 的乘性延拓，记 \(\mathcal L_\nu\)。它在 \(a\in P(\mathbb F_q)\) 的迹为 \(\nu(a)\)。\({\rm Frob}-1\) 下的拉回有自然平凡化，正由 Frobenius 结构给出，该平凡化在各有理 \(a\) 上是 \(\nu(a)\) 或其逆。

因此 (208) 在整个 shtuka 上给
\[
                  {\bf 1}\ \simeq\
                    \bigotimes_i(\lambda_i[x_i])^*\mathcal L_\nu .
\]
在创生、湮灭的对角上，右边由总权零平凡化，于是这正是源 \(a\) 处的乘字操作。该同构与融合及每一偏 Frobenius 相容。后一件事可直接验算：将第 \(i\) 个修改移到链尾，源改为 \(a+\lambda_i[x_i]\)。左端给出的平凡化因乘性而多出 \({\rm Frob}^*\mathcal L_\nu\simeq\mathcal L_\nu\) 在 \(\lambda_i[x_i]\) 上的因子，恰为右端第 \(i\) 腿的 Weil 识别。无 \(\Xi\) 时按次数逐个检验，取 \(\Xi\) 商则因 \(\nu(\Xi_Q)=1\) 而下降。

由投影公式，创生后沿 \((\gamma_i)_i\) 作用再湮灭的算子被 \(M_\nu\) 共轭时，多出因子
\(\prod_i\lambda_i(\widehat\nu(\gamma_i))\)。确 \((\lambda_i[x_i])^*\mathcal L_\nu\) 的各闭点 Frobenius 为该类域论字，故由 Chebotarev 可识别其整个表示。按球算子右平移确定正反约定。这个检验保留所有元组，而不只检测单个 Frobenius 类。最后 \(M_\nu\) 与 \(y\) 处全部 Hecke 作用交换，故 R09 (9.1) 的商、(9.2) 的比较和相应原子零化子均保持。比较到实际空间时，紧支撑函数的自然正交投影也与此幺正算子交换，因为它保持 \(y\) 球特征，保持离散谱并在其余处将球子代数送到自身。由 L64 §2，命题成立。

## 2  从完整对角特征到严格 Arthur 源

在 L76 的 (207) 中取一次共同细层，分解 \(\mathcal D_{B,\chi,\mathcal C}\) 的有限层为严格因子。\(f^+\) 与全元组 excursion 交换，故
\[
        {\rm Tr}(M_\nu f^+,\mathcal D_{B,\chi,\mathcal C})
         =\sum_{[b]:\,\widehat\nu b\sim b}
                           {\rm Tr}(M_\nu f^+,\mathcal D_b) .            \tag{209}
\]
此处 \(\mathcal D_b\) 只是实际的严格广义因子，不预设其局部张量分解。

每个 \(b\) 均给一份严格椭圆 Arthur 源 \(\beta\)，且
\[
                      \widehat\nu b\sim b
              \quad\Longleftrightarrow\quad
                      \widehat\nu\beta\sim\beta .
\]
这是因为纯性决定中性权分解，有界部即逐权除去相应的次数幂。更显式地，在任一忠实表示上，\(b\) 的不同纯权子表示间没有非零同态，故保持 \(b\) 的共轭必保持 \(h\) 及有界部。相容的升元在有界部中央化群的权二空间中成开轨，因 \({\rm ad}(e):\mathfrak c_0\to\mathfrak c_2\) 在三元组中满。两个开轨相同，固定中性元和升元后降元唯一。因此上述等价对任意有限字成立。

## 3  未平均的普通公式

记 \(K_H=\widehat H_{\rm der}\)，\(\widetilde K=\widehat B_{\rm der}\)，\(p:\widetilde K\to K_H\)。后者为单连覆盖。对 \(\alpha\in\mathcal C\) 的一份提升 \(\beta\)，置
\[
               S_\alpha^+=p^{-1} Z_{K_H}(\alpha),\qquad
               S_\beta=Z_{\widetilde K}(\beta).
\]
由 T44 (7)，有 \(S_\beta\trianglelefteq S_\alpha^+\)，且商正是 \(Y_\beta\)。假设
\[
        \forall[\alpha]\in\mathcal C,\quad
         \omega_\alpha=\omega\ \Longrightarrow\
                            S_\beta=S_\alpha^+ .                        \tag{210}
\]
例如各 \(\alpha\) 的**算术**包络在伴随群中连通即充分，因为任一 \(s\in S_\alpha^+\) 的交换差是该包络到有限核的代数态射，在单位元处为一。更一般只须算术分量群没有到 \(\ker p\) 的非平凡商字。这里可完全在参数侧检验，不问实际严格因子是否出现。

由 (209)、(210)，L76 (207) 全部 \(\nu\ne1\) 项消失。对余下的 \(\nu=1\) 项代入连通中心普通公式，用 T44 (6) 按规范虚行分组。该步骤只需连通中心的**弱类**公式，仍未用任何实际严格重数。实际内型点在 L76 §2 都用中央小截面，故 T44 (6) 无变化。于是对一切中心字为 \(\omega\) 的实际张量 \(\pi\) 有
\[
 \boxed{\displaystyle
 m_{{\rm disc},H}(\pi)=
        \sum_{\substack{[\alpha]\in\mathcal C\\\omega_\alpha=\omega}}
        \dim_{\rm vir}{\rm Hom}_{S_\alpha^+}\!
               \left(\epsilon_\alpha,
                          \bigotimes_{v\in S}
             \sum_{\Pi_v}[\Pi_v|_{H_v}:\pi_v]\,
                             M_{\beta_v,B_v}(\Pi_v)
               \right). }                                              \tag{211}
\]
\(S\) 含全部坏点、所选提升的分歧点，取 \(\pi\) 在其余处球，\(H_v=H(F_v), B_v=B(F_v)\)。在外部未写的球处，虚行按一维平凡球线读数。\(S_\alpha^+\) 依 (210) 以 \(S_\beta\) 作用；整体符号即 \(\epsilon_\beta\)，由伴随表示相同得知。

确切地，T44 (6) 在固定 \(\alpha\) 上给 \(|Y|/|Y_\beta|=|Y|\) 个相同项，恰消 (207) 的分母。局部限制有限，因为 \(R(F_v)H(F_v)\) 开且指数有限，局部限制保持可容许性。若 \(\beta_v\) 未歧，任一自身半单头为该对角头的 \(\Pi_v\) 的 \(H(\mathcal O_v)\) 不变量即其 \(B(\mathcal O_v)\) 不变量，证明见 T44 (6)。所以右侧与 \(S\) 的加大无关，且只需有限多个不同 \(\alpha\) 对给定 \(\pi\) 贡献。换提升所添的 \(Q\) 字在 \(H\) 上平凡，且 (210) 的全群作用也不变。按普通不可约张量取秩一读数即得 (211)。若输入仅为复虚行，则 (211) 中的虚 Hom 表示相应的有限群特征标配对。

**界限。** (211) 计算真实未平均重数，但只要求局部行在全局 \(S_\alpha^+\) 的像上，尚未规定所有局部自扭的实施算子。若某一来源违反 (210)，则 (209) 仍逐字删去没有相应自扭的严格块；未定项恰为余下严格块上的扭迹。不能单由 (198) 恢复这些扭迹。
