# S012　单槽局部依赖字的完整分类及辅助图的界

对 [S009](S009-torus-for-one-twist.md)–[S011](S011-one-simple-slot.md) 中的一个绝对简单槽，将该槽的定义域重新记为 \(F\)。设
\[
     E=\ker(\widehat Q\to\widehat D_0)
       =Z(\widehat B_{\rm der}),\qquad
     \Delta\subset\operatorname{Aut}(\text{Dynkin 图})
\]
为中心模及实际图像。后一个中心等号由单连导群的正规补全得到，允许反向识别。按 S006 §一 的构造，\(D_0,Q\) 可由图拆域拆开。\(E\) 为有限的特征零对偶群点，按加法记。任一 \(\nu\in X_B\) 的次数格条件自动满足，因为它在 \(D_0(\mathbb A)\) 上平凡。

**结论。** 在 (46) 中通常 \(\Lambda_\nu=\langle\nu\rangle\)。唯一例外限于 \({}^2A_{n-1}\) 且 \(4\mid n\)，或 \({}^2D_m\) 且 \(m\) 奇。这两种例外仍须满足下列全部条件；满足时，\(\Lambda_\nu/\langle\nu\rangle\) 恰为阶二。因而 S009 的 \(d\) 总可取至多二，且 \(L\) 的次数至多 \(|E|\,|\Delta|\)。所加中心环面图的大小及秩仅依赖绝对根系，允许 \(L/F\) 任意野分歧。

## 一　有限仿射群

由 \(\widehat Q^\Gamma\to\widehat D_0^\Gamma\) 满，以及对每个地方的同样满射，\(H^1(F,E)\to H^1(F,\widehat Q)\) 在全域与地方均单。故 \(\nu\) 唯一来自 \(H^1(F,E)\)。\(\Lambda_\nu\) 中的每个 \(\lambda\) 亦如此，因为在诱导 \(D_0\) 上局部处处为零。选取 \(E\) 值余圈 \(z\) 表 \(\nu\)，取
\[
       \Gamma=\operatorname{im}
          \bigl(\Gamma_F\longrightarrow E\rtimes\Delta,\ 
                           \gamma\longmapsto(z(\gamma),\bar\gamma)\bigr),
       \qquad A=\Gamma\cap E.
\]
则 \(\Gamma\) 的固定域（指上面同态核的固定域）可作 (43) 的 \(L\)。对 \(\lambda\) 亦可在 \(\Gamma\) 上取 \(E\) 值余圈。确在 \(\Gamma_L\) 上为同态，地方处处为零，故为零。以 \(z\) 在 \(\Gamma\) 上的第一坐标仍记之；其在 \(A\) 上为包含。

取 \(\lambda\) 的余圈 \(y\)。对每个 \(g\in\Gamma\)，由 Chebotarev 有
\[
                   y(g)\in\langle z(g)\rangle+(g-1)E.             \tag{60}
\]
确可选一处未歧点及其上方点，令 Frobenius 恰为 \(g\)，然后在当地用 (46) 的余边界等式。(60) 只是必要条件，下面在分歧点补足。

在 \(A\) 上，\(y\) 是同态且逐元素 \(y(a)\in\langle a\rangle\)，故 \(y|_A=t z|_A\) 为某个整数倍。对本处的 \(E\)，若循环则直接取生成元，若 \(E=\mathbf F_2^2\) 且 \(A=E\) 则在两条基向量及其和上检验即得。于是 \(y-tz\) 由 \(H^1(\Delta,E)\) 膨胀。

图为平凡时后项为零。偶数秩 \(D\) 的对合图在 \(E=\mathbf F_2^2\) 上是置换两坐标，故一次群零。三循环的阶素于二，且不动群零，所以试旋 \(C_3\) 及 \(S_3\) 的一次群均零。循环中心上反号图则
\[
                     H^1(C_2,E)=E/2E.
\]
因此只余反号且 \(E=\mathbf Z/n\) 的 \(n\) 偶情形。此处 \(n\) 是中心阶，奇数秩 \(D\) 时 \(n=4\)。

## 二　恰有一份额外二次字的判据

现设 \(E=\mathbf Z/n\) 的反号情形、\(n\) 偶。取 \(g_0\in\Gamma\) 的图投影非幺，记 \(b=z(g_0)\)，\(a=|A|\)。以 \(\omega\) 表示膨胀自 \(C_2\) 的余圈类，在图核为零、在另一陪集为 \(1\bmod n\)。唯一可能的新陪集是 \(\omega+\langle\nu\rangle\)。

**命题 12。** 有 \(\Lambda_\nu\ne\langle\nu\rangle\) 当且仅当
\[
 \begin{array}{ll}
  \text{(i)}& A\subset 2E,\quad b\equiv1\pmod2,\\
  \text{(ii)}& a\text{ 偶},\\
  \text{(iii)}&\text{每个图投影非幺的分解群 }\Gamma_v\subset\Gamma
            \text{ 均满足 }|\Gamma_v\cap A|\text{ 奇}.
 \end{array}                                                      \tag{61}
\]
此时 \(4\mid n\)，且
\[
              \Lambda_\nu=\langle\nu\rangle\oplus\langle\omega\rangle,
                \qquad \operatorname{ord}(\omega)=2 .              \tag{62}
\]

**证明。** 对 \(\omega\) 用 (60)。图非幺的每个 \(g\) 上都要有 \(z(g)\) 为奇数，等价于 (i)。在此条件下，\(\omega=t\nu\) 全域成立恰要求 \(a\mid t\) 且 \(t\) 奇。确先在 \(A\) 上验第一条，再在反号陪集上验模 \(2E\) 的值，后者就是膨胀类的全部不变量。故要有新陪集恰需 (ii)。同一计算在地方图非幺的分解群上给 \(\omega_v\in\langle\nu_v\rangle\) 恰需 \(|\Gamma_v\cap A|\) 奇。图平凡处 \(\omega_v=0\)。这给 (iii) 及充分性。由 (i)、(ii) 有 \(4\mid n\)，由第一节所有额外类至多一个陪集，得 (62)。证毕。

条件 (61) 不要求试某个无限未知集合。在未歧点，图非幺的分解群由一个反号仿射元生成，而这种元平方为一，故与 \(A\) 交平凡。只须另检验有限个分歧点。改变 \(z\) 的余边界只在反号陪集加偶数，故条件与选择无关。

## 三　对严格分离的意义

单槽中若 \(\nu\) 为给定严格标记的自扭，则 (50) 的 \(Z_\nu\) 至少含 \(\langle\nu\rangle\)，仅在 (61) 时才可能多一个 \(\omega\)，还必须检验 \(\omega\beta_B\simeq\beta_B\)。全图试旋不出现这个额外项。\(B_\nu\) 的商环面余标可由 \(d\le2\) 份增广列及 \(Q\) 的置换格给出，图像为上述 \(\Gamma\)。改变 \(\nu\) 而固定根型时，仿射子群、余圈类、格扩张的同构类型只有有限多，因而在任何需预先固定根数据表的归纳中，辅助根数据和有限图可预先列入。

本条判断的是 (46) 的**全域字群**，未断言真实自扭总是循环群，也未从图群论推断真实扭迹的相位。
