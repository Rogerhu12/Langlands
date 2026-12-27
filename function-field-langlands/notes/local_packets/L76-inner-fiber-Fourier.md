# L76  任意中心与内型的正规补全纤维 Fourier 公式

本条将 [T44](../trace_stabilization/T44-ordinary-average-by-fibres.md) 扩至实际内型，并保留非平凡 Fourier 字，不先平均。\(H\) 为分裂连通约化群的任意实际内型，\(C=Z(H)\)，底特征大于中心格的有限指数。取分裂环面 \(R\supset C\)，置
\[
             B=(H\times R)/C,\qquad Q=R/C,\qquad q:B\to Q .
\]
\(B\) 为连通中心 \(R\) 的内型。固定 \(C(\mathbb A)\) 的自守字 \(\omega\) 和一份 \(R(\mathbb A)\) 的自守延拓 \(\chi\)，均取有限阶；自由次数可先扭回。用 T44 §§2、3 的紧纤维群
\[
              X=Q(\mathbb A)/(Q(F)\operatorname{im} R(\mathbb A)).
\]
\(F\) 是函数域。给定 \(H\) 的好处球弱类 \(\mathcal C\) 及任意紧开双不变的可分解测试 \(f\)。下面只用连通中心一端已有离散谱的实际 Hecke 空间及 L63 的单点原子判据。

## 1  无需实际群有分裂的环面截面

对 \(k=F\) 或 \(F_v\)，\(B(k)\to Q(k)\) 满。确切地，任一障碍类是
\[
                 H^1(k,C)\longrightarrow H^1(k,H)
\]
的像，此映射恒平凡。取 \(H_{\rm sc}\) 为导群的单连覆盖。在分裂乘法型群上，\(Z(H_{\rm sc})\to\pi_0 C\) 满，故 \(H^1(k,Z(H_{\rm sc}))\to H^1(k,\pi_0 C)\) 满。后一个满射可对字符群取自由分解：分裂乘法型群 \(D(A)\) 的一阶上同调为 \(\operatorname{Ext}^1_{\mathbb Z}(A,k^\times)\)，由 Hilbert 90 及环面分解，沿子群限制满因为二阶 Ext 零。\(C^\circ\) 分裂又使 \(H^1(k,C)\to H^1(k,\pi_0C)\) 单射。因此原像均来自单连覆盖中心，进 \(H^1(k,H)\) 前已在 \(H^1(k,H_{\rm sc})\) 消失，见 [Borovoi–Kaletha, Remarks 5.5.3、5.5.12](https://arxiv.org/pdf/2303.04120)。

在几乎处处的分裂整模型上，极大环面给 \(Q\) 到 \(B\) 的整截面。因而 \(B(\mathbb A)\to Q(\mathbb A)\) 亦满。T44 (3) 只用分裂环面及曲线类域论，仍成立。于是
\[
                B(F)R(\mathbb A)\backslash B(\mathbb A)
                                    \longrightarrow X
\]
在任一选定 \(b_x\) 上的纤维按 \(h\mapsto h b_x\) 识别为
\(H(F)C(\mathbb A)\backslash H(\mathbb A)\)。
给定 \(\chi\) 的协变性在该纤维给出 \(\omega\)。Haar 分解也成立，局部取截面即可。共轭在 \(H\) 上是内自同构型，Lie 行列式一，故不改 Haar。此处只用实测度群商的积分公式，不把 \(B\) 写成分裂半直积。

## 2  有限 Fourier 表

在原坏处及 \(H\) 不分裂处取 \(Q_0\) 足小，沿 \(R\to Q\) 的主同余截面提升，使 \(\chi\) 平凡。这可由 Smith 形及主单位的素于特征幂可逆得到。其余处先取 \(Q(\mathcal O_v)\) 以及分裂整截面。按 T44 §4 只在另一些分裂好点缩为 \(\operatorname{im}R(\mathcal O_v)\)，使
\[
                     Q_0\cap Q(F)\operatorname{im}R(\mathbb A)
                                         \subset\operatorname{im}R(\mathbb A) .
\]
取这些局部截面的积 \(s_0:Q_0\to B(\mathbb A)\)。令 \(X_0\) 为 \(Q_0\) 在 \(X\) 的像，\(Y=(X/X_0)^\vee\)。点 \(x\in X/X_0\) 的代表 \(b_x\) 可各自取在另选的有限多个分裂好点上的同一组分裂极大环面中，并取 \(b_1=1\)。由类域论 Chebotarev 检出 \(Y\) 的全部非平凡字即可。

定义紧测试
\[
             f^+=\pi_B(f)\,e_{s_0(Q_0)},\qquad
             (M_\nu\Phi)(b)=\nu(q(b))\Phi(b)\quad(\nu\in Y).
\]
这里 \(\pi_B(f)\) 是经 \(H\subset B\) 卷积，乘截面平均后才给 \(B\) 的实际紧测试。乘积与其平均交换，因为坏处是中央元，好处的整截面保持球单位。两个算子都与 \(M_\nu\) 交换。用 \(\mathcal D_{B,\chi,\mathcal C}\) 记 \(\chi\) 中心扇上好处球值推到 \(\mathcal C\) 的整个实际离散部分。则
\[
 \boxed{\displaystyle
   {\rm Tr}(M_\nu f^+,\mathcal D_{B,\chi,\mathcal C})
       =\sum_{x\in X/X_0}\nu(x)\,
                   T_{H,\mathcal C,\omega}(f^{b_x}) .}                     \tag{206}
\]
\(f^{b_x}(h)=f(b_x^{-1}h b_x)\)。右端取 \(H\) 真实离散谱普通迹。验证时先作 \(s_0(Q_0)\) 平均。它在 \(Q_0\cap Q(F)\operatorname{im}R(\mathbb A)\) 的条件已自动保持 \(f^{b_x}\) 的像。因为在坏处是 \(\chi\) 平凡的中央元，所余各处可在整环面写为 \(rh\)，\(r\in R(\mathcal O_v)\)，\(h\in H(\mathcal O_v)\)，且 \(h\) 与 \(b_x\) 交换。整提升 \(r\) 的存在见 T44 §4。其余 \(Q_0\) 平移只将每一纤维的函数唯一延拓到该陪集。取右 \(H\) 卷积遂给上述共轭式；\(M_\nu\) 在各陪集即按 \(\nu(x)\) 作用。按 T44 §5 在未改变层的好处取球系统，推高的 Satake 值为对偶投影。固定中心扇后该投影有限，故任取一处好点的原子条件就只留下两边的离散谱，由 L63。取共同有限层后所有迹均为有限维，得 (206)。

特别
\[
   T_{H,\mathcal C,\omega}(f)=|Y|^{-1}
                    \sum_{\nu\in Y}{\rm Tr}(M_\nu f^+,
                                            \mathcal D_{B,\chi,\mathcal C}) .
                                                                            \tag{207}
\]
这里只是取代表 \(1\) 的有限 Fourier 反演。一般不能先删去 \(\nu\ne1\)。
