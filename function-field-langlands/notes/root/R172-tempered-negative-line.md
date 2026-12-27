# R172　算术椭圆来源的处处温性只需要一条商线

本条和 R173–174 细化 54db R3304–08、3311、3315、3342、4413–14、4426、4536、5624、5995 在本题中用于算术椭圆尖点来源的一个特例。所用局部命题弱于完整单值旗和所有标准 WD 的轨道闭包比较。此处说明它的精确充分性。下两条处理实现。

## 1　实际所需的命题

设 \(G\) 为分裂模板的内型，\(D\) 为其复对偶群，内扭不改变钉作用。\(v\) 处给有理抛物 \(P=MN\)，写 \(C=\widehat M\)；在 \(D\) 中取对应 \(\widehat P=C\widehat N\)。置
\[
        \lambda=\det(\operatorname{Ad}|_{\operatorname{Lie}\widehat N}),
         \qquad V=V_\lambda .
\]
\(\lambda\) 是 \(C\) 的字，也是 \(D\) 的支配最高权，在 Levi 简余根上取零，在其余简余根上严格正。它属于根格，故 \(V\) 在 \(D\) 中心上平凡。\(V_{\widehat N^-}\) 是一条线，\(C\) 按 \(\lambda\) 作用。

取一份尖点自守表示 \(\pi\)，设 \(i_P^G(\tau|\cdot|^x)\twoheadrightarrow\pi_v\) 是其正规 Langlands 商。若 \(P\) 真，则 \(\tau\) 温且 \(x\) 在 \(P\) 的严格正室。记
\[
       m=\operatorname{LL}^{ss}_{\rm GLaf}(\tau|\cdot|^x),
                       \qquad \chi=\lambda\circ m .
\]
所需一条商线命题如下。存在一份全域半单标记 \(b\)，在好处给 \(\pi\) 的 Satake 值（若统一对偶化，则取对偶值），使得
\[
    \operatorname{Hom}_{W_v}\big(V\circ b|_{W_v},\,\chi\big)\ne0 .    \tag{172.1}
\]
这里作用于 \(V\) 的是全域标记到地方的**实际限制**，不先作地方半单化。R174 会准确指定 \(b\)，可从对偶尖点表示取。

## 2　由 (172.1) 排除严格正移位

若 \(\pi\) 的好处类模中心纯零，\(V\circ b\) 在好开上纯权零。此处若需要先证明每一系数嵌入的纯性，在算术椭圆情形可先去中央度数。设 \(A\) 为 \(b\) 像的约化闭包，\(T=Z(A^\circ)^\circ\)。模去 \(D\) 中心后 \(T^{\pi_0 A}\) 有限，因不动环面中央化全像。在余格的有理表示上取对偶亦无不动方向。故在 \(D_{\rm ad}\) 中该像的每个代数字都有限阶，\(V\) 的每个不可约组成行列式如此，L. Lafforgue 的纯性给所需结论。若是同一好处弱类的另一份严格尖参数，用伴随表示中平凡表示的重数即可见其中央化群模中心同为有限。亦可直接用原纯零线性表示与 Chebotarev。统一对偶化不改此事。

取幂后的惯性作用为单值幺幂，记 \(N\) 为对数。任一到 \(\chi\) 的商杀 \(N\)。用 \(\nu=|\cdot|\) 且 \({\rm Ad}(b(w))N=\nu(w)N\) 的约定，按 [Deligne，Weil II，Th. 1.8.4](https://www.numdam.org/item/PMIHES_1980__52__137_0/)，纯零的 Frobenius 半单 WD 写成
\[
                \bigoplus_{a\ge0} U_a\boxtimes\operatorname{Sym}^a
\]
且 \(U_a\) 有界。模 \(N\) 像的商只余各串的最低权，实指数为 \(-a/2\le0\)。即使原 Frobenius 不半单，商上的特征值仍是这些值中的一份。

另一方面，\(\lambda\) 的有界部分也确为有界。这可用 [Gan–Harris–Sawin–Beuzart-Plessis，定理 1.2 及其后的推论](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/local-parameters-of-supercuspidal-representations/10EEB98855332F11F5555C45665BBA5F) 和中央相容，也可只用 \(\lambda\) 对应的有理中央余权上的幺正中心字。对偶群钉作用平凡，实际 Levi 的分裂中心和模板一致，根的实指数在 \(x\) 上按相对正根读取。因此
\[
                {\rm ReExp}(\chi)
                  =\langle\lambda,x\rangle
                  =\sum_{\beta\in\Phi(\widehat N)}\langle\beta,x\rangle>0.
\]
这与 (172.1) 矛盾。故 \(P=G\)，在幺正中心字条件下 \(\pi_v\) 温。由有界 WD 的唯一性，实际局部化的 Frobenius 半单 WD 与 \(\pi_v\) 的有界完成相同。此最后一步所用的是对 \(\pi\) 原来的标记的半单相容，不要求 (172.1) 辅助选取的 \(b\) 与之为同一个严格标记。

## 3　有限矩阵方程

令 \(r=\dim V\)，\(I\) 为有限指标集。对 \(g_i\in D\)、标量 \(z_i\ne0\) 定义
\[
  M_I(g,z):V^{\oplus I}\longrightarrow V,\quad
       (v_i)_i\longmapsto\sum_i(V(g_i)-z_i)v_i,\qquad
                    F_I(g,z)=\bigwedge^r M_I(g,z).
\]
这里 \(z_i\) 乘恒等算子。输出空间
\(U_I=\operatorname{Hom}(\bigwedge^r(V^{\oplus I}),\det V)\)
为 \(D\) 的代数表示。\(F_I\) 对 \(D\) 同时共轭等变，且对 \(z_i\) 为多项式。则 (172.1) 等价于
\[
                 F_I\big(b(\gamma_i),\chi(\gamma_i)\big)=0            \tag{172.2}
\]
对所有 \(\gamma_i\in W_v\) 成立。事实上各像的和不是 \(V\) 正是有非零共同左商向量，若全部 \(W_v\) 的像之和是 \(V\)，至多取 \(r\) 个元素就已如此。因此只需 \(|I|\le r\)。无需知道 \(C\) 的其它代数表示在局部头上的值。

真剩余与本引理分开。算术椭圆来源同好处弱类的真剩余，若有，按剩余来源的真 Levi 中心和实际球读数推出其伴随表示有额外平凡向量，违反 R09 (9.5) 在纯零层的计算。也可直接用于 R03–09 给出的实际严格来源，真残数的诱导支撑在好点给相同的 Levi 推高。这里只在已排除真剩余后使用尖点上的全域输出，未把有向旗要求带到全部 Eisenstein 复形。
