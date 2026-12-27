# L338　商掉外生成元后，交织严格置换 Weyl 位置

沿 L337，写 \(W_\tau=W_{\tau,V}\)。源端 \(Q'\) 和靶端射影群 \(W_\tau\) 在 \(\mathscr H\) 上由
\[
                   (q_0,w)f=J_w\,f\,\mathcal J_{q_0}^{-1}
\]
给出交换的两份作用。它们保次数及 \(A(\mathfrak a)\mathscr H\)。在商上有
\[
               (q_0,w)\overline{\mathscr H}_q
                     =\overline{\mathscr H}_{q_0 q w^{-1}}.           \tag{694}
\]
特别在两端交错迹的联合计算中，不相应的相对位置不可能贡献。

证明。由 (688) 与 (670)，上述算子 \(T=(q_0,w)\) 满足
\[
                   T A(a)=A(q_0a)T,\qquad
                   T B(a)=B(wa)T .
\]
这先给正次数理想像不变。对 \(f\in\mathscr H_q\)，以 \(g_{q'}\) 记 \(Tf\) 的 \(q'\) 位置。由 (693)
\[
                  A\big((q'-q_0q w^{-1})a\big)g_{q'}=0
                          \qquad\text{对所有 }a\in\mathfrak a.
\]
若 \(q'\ne q_0 q w^{-1}\)，由 \(Q'\) 在 \(\mathfrak a\) 上忠实，取 \(a\) 使括号非零。在 (692) 的自由外代数模型按外次数一比较，外乘这个非零向量将外次数零部分单射到一次，故 \(\overline g_{q'}=0\)。再用逆算子得 (694)。论证只在商上置换；原 Ext 上可能有更高外次数的非对角项，不需要排除。

## 1　单个目标的虚 \(Q'\) 表

对每个实际 \(\pi\subset I_\tau\)，令
\[
       \mathscr H(\pi)={\rm Ext}_{J',\eta}^\ast(H,\pi),\qquad
       \overline{\mathscr H}(\pi)
          =\mathscr H(\pi)/A(\mathfrak a)\mathscr H(\pi).
\]
预合成只作用在 \(H\)，故任一靶端的普通直和分解均为 \(A\) 线性的，\(\mathscr H(\pi)\) 在外代数上自由，见 L336 §2。定义
\[
                 \beta_\pi(q_0)=
                      {\rm str}(q_0|\overline{\mathscr H}(\pi)).
\]
它是 \(Q'\) 的虚特征标。由 (691) 有
\[
            {\rm str}(q_0|\mathscr H(\pi))=d_V(q_0)\beta_\pi(q_0).
                                                                    \tag{695}
\]
以 \(E_{J,V}\) 记实际 \(J'\) 在整个温和纤维的 Euler 矩阵。还有
\[
             E_{J,V}(\beta_\pi(q_0))_\pi
                             =d_V(q_0)(\beta_\pi(q_0))_\pi .          \tag{696}
\]

确在任一支撑轨选 \(\tau\)，置 \(\alpha_\pi(w)={\rm tr}(J_w|{\rm Hom}_{J'}(\pi,I_\tau))\)。按 \(I_\tau\) 的普通直和分解，联合迹为
\[
          {\rm str}((q_0,w)|\overline{\mathscr H})
                         =\sum_{\pi\subset I_\tau}
                                         \beta_\pi(q_0)\alpha_\pi(w).
\]
由 (694)，若无 \(q_0=q w q^{-1}\) 的某个 \(q\in Q'\)，该迹为零。因此在 \(W_\tau\) 上把这个射影类函数乘 \(d_V(w)\)，效果恰是整体乘 \(d_V(q_0)\)。由 R255 §2，按 \(\alpha_\pi\) 基乘这个行列式的矩阵即 \(E_{J,V}\) 的该轨对角块。比较坐标逐轨即得 (696)。这个证明不需要两个作用的乘子相同，亦不计算单个 \((q_0,w)\) 的非零迹相位。
