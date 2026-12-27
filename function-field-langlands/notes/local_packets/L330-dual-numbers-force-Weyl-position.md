# L330　一阶变形强迫交织算子的相对 Weyl 位置

沿 L329。固定 \(V\)，若 \(V\ne1\)，仅用 \(a\) 在 \(\mathfrak u\) 中对 \(\mathfrak v\) 的 \(Q_V\) 稳定正交补上变化，使扩张固定高端 \(J_V\) 的中央字。该补是 \(\mathfrak u/\mathfrak v\) 的模型，在其上 \(Q_V\) 忠实。对 \(V=1\) 取全部 \(\mathfrak u\)。

## 1　实际交织基与未歧方向

对 \(\tau,\tau'\in\mathscr T\)，取
\[
        \mathscr W(\tau,\tau')=\{w\in Q_V:w\tau\simeq\tau'\}.
\]
实际 \(\operatorname{Hom}_{J_V}(I_{\tau,V},I_{\tau',V})\) 有一组基
\(J_w^{\tau',\tau}\) 按这份集合标记。没有相应搬运时 Hom 为零。确 R239、R253–255 给支撑对齐、无零墙及各自身的交织代数，存在一份搬运时以其幺正交织识别源靶即得。允许每枚实际交织任意非零归一，关系可有乘子。对 \(a\) 有
\[
              J_w^{\tau',\tau}\,j_{\tau,V}(a)
                  = j_{\tau',V}(wa)\,J_w^{\tau',\tau}.             \tag{670}
\]
两端分别为 Ext 中的推出和拉回。证明同 R255 §1。将 \(\tau\) 取未歧双数扭，在 \(w\) 的每个约化步骤取正则可逆的交织族，母上搬运同构同时给 \(\tau\otimes\chi_a\to\tau'\otimes\chi_{wa}\) 的搬运。由自扩张短正合列的自然图给 (670)。

并且
\[
    \bigoplus_{w\in\mathscr W(\tau,\tau')}
          \mathfrak u/\mathfrak v
         \longrightarrow {\rm Ext}^1_{J_V,\eta}(I_{\tau,V},I_{\tau',V}),
       \qquad (a_w)_w\longmapsto
                      \sum_w j_{\tau',V}(a_w)J_w^{\tau',\tau}
                                                                    \tag{671}
\]
单射。确有搬运时选一个 \(J_{w_0}\)，从右合成它的逆，将所有交织基送到目标的自交织基，各乘非零标量，故由 R255 (255.2) 的一次部分即得。这里 \(\eta\) 是共同固定中央字。这项独立性也可以直接用第一伴随检验，在弱 Jacquet 的 \(\tau'\) 份上，交织经伴随正是重数空间的基，自扩张读的是母中央字的一阶导数。

## 2　投影后的作用

在 \(H_{V,j}^i\) 上有 \(Q_V\) 的真作用，记为 \(\mathcal J_q\)。它是 \(I_V\) 的 Whittaker 归一自交织经 (664)、取上同调和整块投影诱出的作用。设 \(V,j,i\) 已定，略去下标，以 \(B_\tau\) 记重数空间。则在 (668) 下
\[
       (\mathcal J_q)_{\tau',\tau}=0\quad(\tau'\ne q\tau),\qquad
       (\mathcal J_q)_{q\tau,\tau}
                =J_q^{q\tau,\tau}\otimes b_{q,\tau},
              \quad b_{q,\tau}:B_\tau\overset\sim\longrightarrow B_{q\tau}.
                                                                     \tag{672}
\]

证明。分裂输入 \(I_V\) 的 \(J_q\) 在 \(\delta_a\) 与 \(\delta_{qa}\) 的两份归诱间有双数提升，和 (670) 同理。它在短正合列的子项和商项上均为同一 \(J_q\)。在一阶提升中可用任一在原点取该值的归一，毋须指定其导数。对这份图作 (664) 并取第 \(i\) 个上同调及 (668) 的投影。由 (669) 每列仍然短正合，故
\[
           \mathcal J_q\Big(\bigoplus_\tau j_{\tau,V}(a)\otimes 1\Big)
             =\Big(\bigoplus_{\tau'}j_{\tau',V}(qa)\otimes 1\Big)
                                                               \mathcal J_q .
\]
将 \((\tau',\tau)\) 位置写成 \(\sum_w J_w^{\tau',\tau}\otimes b_w\)。用 (670) 展开并按 (671) 比较各项，有
\[
                         (w a-q a)\otimes b_w=0
                          \qquad\text{对一切 }a.
\]
忠实性说明 \(b_w\ne0\) 必有 \(w=q\)。这给 (672) 的形状，可逆性给最后的同构。

这一结论不指定 \(b_{q,\tau}\) 的数值。特别不能从中直接删掉母上的射影乘子；恰好相反，所取的实际 \(J_q^{q\tau,\tau}\) 与 \(b_{q,\tau}\) 会承担相反乘子。所需的是每个 \(q\) 的位置唯一。若 \(V=U\)，则 \(Q_V=1\)，结论无需双数。
