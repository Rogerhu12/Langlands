# S077　外 \(D_m\) 对合图的严格差只需两种字

由 S073、S075、S076，仍待退出的节点满足 (260)、(265)、(267) 及图核单射条件。以下纯粹在其分量群 \(C\) 上计算，保留指定 \(\ell\)。记
\[
 \begin{gathered}
   \delta:C\to\mathbf F_2,\quad A=\ker\delta,\quad
   P=A\cap C_*,\quad D=C/C_*,\\
   z=z_\nu:C\to E,\qquad \vartheta=\theta\circ z:C\to\mathbf F_2.
 \end{gathered}
\]
\(D\) 循环，阶偶时写 \(\alpha\) 为其唯一二次字，阶奇时按零读。用加法记 \(E\)。若 \(m\) 奇，定义 \(\omega\) 为非平凡图陪集取任一奇元的图余圈，两种选择在 \(E\) 中同上同调。

**命题。** \(B\) 上给定球弱类的严格同伴，按 S023 可全部用以下字扭出。\(B_\nu\) 再取 S010 的 \(\Lambda_\nu\) 轨。
   
1. 通常只需 \(\epsilon\alpha\) 一份字，所需非平凡者至多一份。
2. 若 \(C_*=P\)、\(z(P)=\langle\epsilon\rangle\) 且 \(\vartheta\ne0\)，则用一份来自 \(D\) 的 \(E\) 值余圈代替上项。此时图经 \(D\)，该余圈在一生成元上取奇图值，即向量像为负的中心元。它在 \(m\) 偶时也可能出现。
3. 只有当 \(m\) 奇、\(z(P)=\langle\epsilon\rangle\)、\(\delta(C_*)=\mathbf F_2\) 且 \(\vartheta=\delta\) 时，才须同时保留 \(\epsilon\alpha\) 和 \(\omega\)。

因此歧义群阶至多四。若 \(C_*=C\)，只有第三项可能留下两份严格头；对 \(B_\nu\) 还须至少一处的图连同 \(z\) 的局部像满到四元群，否则只余一份。上述都是上界。

## 一　初次约化

按 S023、R321 §四，余项类可由一份 \(\lambda:C\to\langle\epsilon\rangle\) 同态代表。其值仍在 \(Z(H)\) 中，\(H\) 如 S023。两份同在中心的余圈若在 \(T_K\) 中同类，则给同一严格头，由 S023 的单射。因而可减去
\[
    z,\qquad \epsilon\delta,\qquad
    \epsilon\sigma_O                                                \tag{268}
\]
的任意组合。第一项由全域实施元给余边界，第二项是 \(E\) 中的余边界，第三项是任一坐标轨 \(O\) 上的总反号奇偶，按 R321 (321.3) 为环面余边界。


若已能使 \(\lambda|_P=0\) 且仍为 \(\epsilon\) 值，则 \(\lambda\) 经
\[
                    C/P\ \subset\ \mathbf F_2\times D .
\]
若 \(\delta(C_*)\ne0\)，右侧为满像。否则只需 \(D\)。两种情形减去 \(\epsilon\delta\) 后都只余至多 \(\epsilon\alpha\)。在 \(\delta(C_*)=0\) 时，图本身就是 \(\alpha\)，故后一份也已是余边界。

\(z(P)\) 是 \(E\) 的图稳定子模，因为 \(z(gpg^{-1})=g z(p)\) 对 \(p\in P\) 成立。单射给 \(P=1,\langle r\rangle\simeq\langle\epsilon\rangle\) 或 \(P\simeq E\)。第一种已毕。若 \(P\simeq E\)，偶 \(m\) 时用 (267) 第二行。对 \(z\) 为两个非固定中心元的原像，均没有负循环，故逐循环平凡性迫使 \(\lambda\) 在这两个生成元上为零。奇 \(m\) 时 \(E\) 循环阶四，\(\lambda|_P\) 是零或 \(2z|_P\)，减去 \(2z\) 仍为 \(\epsilon\) 值。故只需研究中间一种。

## 二　两根被反转的轴

设 \(P=\langle r\rangle\)，\(z(r)=\epsilon\) 且 \(\lambda(r)=\epsilon\)。由 (267)，\(r\) 恰反转两轴。它在全群中中央，因为 \(P\) 正规且阶二。故该轴对 \(X\) 被全群保持。全域实施元 \(s_*\) 在两轴的向量坐标为 \(1,-1\) 各一个。确反号不改其向量投影，故各为 \(\pm1\)，而在单连环面中的差是 \(\epsilon\)，用偶和格计算恰有一份为负。因此一元交换该轴对当且仅当它的 \(\vartheta\) 值为一。

若 \(\vartheta=0\)，减去其中一根单轴的 \(\epsilon\sigma_O\)，就使 \(\lambda(r)=0\)。否则 \(\delta(C_*)=0\) 时 \(\vartheta\) 也经 \(D\)，必等于 \(\delta\)。减去 \(z\) 使余圈在 \(P\) 上平凡，因 \(P\) 对 \(E\) 作用平凡，新余圈来自 \(D\)，其在生成元上取向量像为负的中心值。这正是第二项。由上一节，在 \(P\) 上取零的其它可能差异都是余边界。


## 三　图在 \(C_*\) 上非平凡

取 \(q\in C_*\) 为图元，仍假定 \(\vartheta\ne0\)。若 \(\vartheta(q)=0\)，则 \(q,qr\) 都是钉扎共轭，即各恰反转一根单轴。故 \(q\) 反转 \(X\) 的其中一根。取 \(\vartheta(g)=1\)，由 \(g\) 交换两根轴，得 \(gqg^{-1}=qr\)。这与 \(\lambda(r)\ne0\) 矛盾。

若 \(\vartheta(q)=1\) 且 \(m\) 偶，(265) 给 \(q^2=r\)，仍不可能有 \(\lambda(r)\ne0\)。现令 \(m\) 奇，则 \(q^2=1\)。对每个 \(u\in A\)，
\[
       z(uqu^{-1})=z(q)+(1-\delta)z(u)
                    =z(q)+\epsilon\vartheta(u).
\]
\(uqu^{-1}\) 只可能为 \(q\) 或 \(qr\)，故若有 \(\vartheta(u)=1\) 仍矛盾。于是 \(\vartheta=\delta\)。

此时 \(\lambda-z\) 在 \(P\) 上平凡，降为 \(\mathbf F_2\times D\) 上的余圈。在图生成元上为奇值，在 \(D\) 上取 \(\epsilon\) 值。减去 \(\omega\) 后只余 \(\epsilon\alpha\)，得第三项。若 \(C_*=C\)，则 \(C=\langle r,q\rangle\cong\mathbf F_2^2\)，按 S012 (61) 或逐循环直接计算，\(\omega\) 在各真子群上属于 \(z\) 的局部生成群。在全域每处都只见真子群时 \(\omega\in\Lambda_\nu\)，于是 \(\widehat j\omega\) 消失。证毕。

**应用界线。** 任意 \(\ell\) 下，若上面列出的所有候选均由 \(\Lambda_\nu\) 和实施余边界消去，或余下者在某个指定地方头已可排除，则 S073 按 N053 直接退出。存在局部头仍相同的候选时，本篇只给有限歧义表。没有将有效严格标签的平均充作逐严格乘字迹。

