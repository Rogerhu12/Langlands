# L404　球投射与普适主系列的一个广义分支

沿 L403，进一步假设
\[
                \alpha(t)\ne q,\ q^{-1}
                         \qquad(\alpha\in\Phi(D,\widehat T)).
\]
\(C_D(t)=\widehat T\) 已保证 \(\alpha(t)\ne1\) 及 Weyl 自由。令 \(K=G(\mathcal O)\)，\(P_K=L[G(k)/K]\)，\(\mathfrak n_{[t]}\subset\mathcal H_K\) 为归一 Satake 球理想。\(P_K\to I\) 将单位陪集送到值在 \(1\in G(k)\) 为 \(1\in\Lambda\) 的普适球向量。

**命题。** 对任一光滑可容的 \(G(k)\) 表示 \(H\)，由上述箭头得自然同构
\[
            \operatorname{Hom}_G(I,H)_{\mathfrak m_t}
                     \ \xrightarrow{\ \sim\ }\
                        (H^K)_{\mathfrak n_{[t]}} .                \tag{825}
\]
左端作为广义 \(t\) 直和项先嵌入全 Hom，再作预合成。若 \(H\) 是逐次可容的复形，(825) 也给导出 Hom 每一上同调的同构。与 \(H\) 上任何旁作用相容。特别在比较若干算子时，不需要 \(H\) 半单，也不要求任意正合列分裂。

## 一　正则未歧主系列

先证在 \(\Lambda_{\mathfrak m_t}\) 上 \(i_B^G\Lambda_{\mathfrak m_t}\) 和 \(i_{\bar B}^G\Lambda_{\mathfrak m_t}\) 同构，且在 \(t\) 上不可约。全为分裂根，沿相邻旗逐面作秩一换旗。

详述秩一计算。将导群方向限制到相应 \(SL_2\) 根映射。相邻换旗在公共极小上级 Levi 作，取根子群 \(\mathcal O\) 体积一，正根 \(\gamma\) 的变量为 \(u=[\gamma^\vee(\varpi)]\in\Lambda\)。在紧模型，积分
\(\int_k F(x_{-\gamma}(z)g)\,dz\)
中 \(|z|=q^n>1\) 的片，用
\[
  \begin{pmatrix}1&0\\z&1\end{pmatrix}
   =\begin{pmatrix} z^{-1}&1\\0&z\end{pmatrix}
     \begin{pmatrix}0&-1\\1&z^{-1}\end{pmatrix}
\]
分解。第一项给 \(q^{-n}u^n\)，后一项在 \(n\) 充分大时对给定光滑向量等同 Weyl 代表，片体积为 \((1-q^{-1})q^n\)。这里在秩一 Levi 内取归一化，高端再用归诱传递性。故尾项是等比级数，只有分母 \(1-u\)，球向量系数为
\[
                   1+(1-q^{-1})u/(1-u)
                    = (1-q^{-1}u)/(1-u).
\]
由绝对收敛区的换元或逐紧级的有理恒等延拓给交织。除以球系数后得保持球向量的箭头。反向同算，变量为 \(u^{-1}\)。各紧级上这些矩阵都在所用局部环定义。

在一般点前后复合为恒等。确归一 Jacquet 模的 Bruhat 过滤给每个 \(wt\) 一份，故一般点的主系列由 Frobenius 互反得 End 一维，球向量固定就给恒等。此为逐个紧级的有理恒等式，故在 \(\mathfrak m_t\) 局部环亦成立。每个相邻旗交换后作复合，得所求同构。

若有非零真子模 \(H'\subset i_B^G L_t\)，由嵌入和 Frobenius 互反，\(r_B H'\) 含 \(t\)。非零商 \(H''\) 同时是 \(i_{\bar B}^G L_t\) 的商，由第二伴随，\(r_B H''\) 也含 \(t\)。这与 Jacquet 正合及前述重数一矛盾。这里的第二伴随在等特征也成立，可参见 [HHS 推论 2.2.1 的证明](https://arxiv.org/pdf/2409.07363#page=12) 所用 DHKM 推论 1.3。对本题的纯零参数，其实只需 \(t\) 幺正情形，此时半单性和 End 一维亦可直接给不可约。

## 二　可容及高次

\(I\) 是紧投射，因
\[
         {\rm Hom}_G(I,H)=(r_{\bar B}H)^{T(\mathcal O)}
\]
正合且保持直和。故 \(I\) 是有限个开紧诱导直和的直和项。该式的 \(\Lambda\) 作用为 \(T(k)\) 的实际作用，按预合成计算即知，并不以 \(t^{-1}\) 代 \(t\)。普适球向量的 Satake 等式是 \(\mathcal H_K=\Lambda^{\rm Weyl}\) 的通常归一式，亦可逐幺正未歧字验证后用稠密性。

不可约 \(\pi\) 上，若左端非零，其 \(t\) 真本征向量给非零箭头 \(i_B^G L_t\to\pi\)。于是 \(\pi=i_B^G L_t\)。若右端非零，同样只有此球不可约，依通常球分类。也可直接用幂等 \(e_K\) 的一般性质，对简单模 \(\pi\) 有 \(e_K\pi\ne0\) 时它由角代数的这个简单模唯一确定，因 \(P_K\otimes_{\mathcal H_K} e_K\pi\) 有唯一不被 \(e_K\) 杀的简单商。此主系列上两端都一维，左端由特化箭头生成，预合成送到非零球向量。

一般可容 \(H\) 上，取 \(K'\subset K\) 足小，使 \(I\) 为若干个 \(P_{K'}\) 的直和项。两端正合、有限维，且在 \(K'\) 不变为零时消失。按 \(\dim H^{K'}\) 归纳即可。具体取一个非零 \(K'\) 不变向量生成的循环子模，取其任一简单商。商上该向量非零，故循环子模的核和 \(H\) 模去此循环子模都严格下降。不可约情形和两次正合性证毕。两测试物均投射即得导出说法。

## 三　两种延拓在正则头相同

在 L403 的 (822)、(824) 取 \(A=\Lambda_{\mathfrak m_t}\)。上一节的换旗与 \(F\)、\(e\) 自然交换，故
\[
                  i^{\rm ren}_{b,\sharp}A
                          \simeq i^{\rm ren}_{b,!}A .
\]

上述结论也对 \(A=L_t\) 成立。实际规范箭头由伴随下 \(\mathrm{id}_A\) 定义，亦为同构。确任一这样的同构经 \(i_b^{\rm ren,*}\) 得 \(A\) 的可逆自同态，由伴随唯一性可将它改为规范箭头。

因此对于可容 \(Q\)，规范映射给
\[
 \left(H^j i_b^{\rm ren,!} Q\right)^{T(\mathcal O)}_{\mathfrak m_t}
    \ \simeq\
 \left(H^j i_b^{\rm ren,*} Q\right)^{T(\mathcal O)}_{\mathfrak m_t}.
                                                                      \tag{826}
\]
此处先取 \(T(\mathcal O)\) 不变再取广义点。两侧该不变的复形均为有界有限维，\(*\) 由 \(i^{\rm ren}_{b,\sharp}\Lambda\) 紧，\(!\) 由 HHS 的 \({\rm Eis}_{\bar B,!} i_{\lambda,!}^T\Lambda\) 紧。也可由 (823) 在 \(\bar B\) 下的逐项紧性得到。取两复形间锥 \(C\)。以上 \(A=L_t\) 的结论给 \(R{\rm Hom}_{\Lambda}(L_t,C)=0\)。若 \(C\) 在 \(t\) 处的广义项非零，则该项最低非零次的上同调含 \(L_t\) 子模，与此消失矛盾。证毕。

(826) 是局部丛叠上的结论。若 \(Q=\operatorname{loc}_! L\)，它本身没有将 \(\operatorname{loc}_!\) 换成 \(\operatorname{loc}_*\)，因此也没有自动将 Igusa 的紧支上同调换成普通上同调。
