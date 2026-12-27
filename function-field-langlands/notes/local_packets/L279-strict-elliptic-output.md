# L279　有限像、指定椭圆处的逐严格来源普通公式

按 L271 的记号，保留 R198、R218、T221 与 L264–268 所列上游假设并用 L275–278 的比较。结论是对每份 \(\sigma\in\Omega\)
\[
  \boxed{\displaystyle
    \sum_{\Pi:\,\Pi_Y=\pi_i}m_{{\rm cusp},\sigma}(\Pi)
       \prod_{v\notin Y}\dim\Pi_{v,N,\psi_v}
         = \dim\Bigl(\bigotimes_{v\in Y}
                           \rho_{i_v}|_{B_\sigma}\Bigr)^{B_\sigma}.}  \tag{551}
\]
指定的每一处须是椭圆 Weil 头，\(Y\ne\emptyset\)。所有地方均可分歧。该式不预设其它地方的局部包。它也不识别某一非平凡的 \(s\) 的标准转移行。

## 1　几何比较与严格分量

在 L273 的有限弱类真空和 L274 的各个 \(W\) 上，有理 HP 比较为
\[
 \mathcal H^0_{I,W}\big|_{\mathscr E,e}
      \simeq H^0D_W\big(\mathcal H^0_{\emptyset}\big|_{\mathscr E,e}\big).
                                                                        \tag{552}
\]
记所有 \(Y\) 处真空泛读数以外还可保留有限层，当地指定头的筛选与其它 Hecke 读数如 L274。右边对真空的所有全域游程有诱导作用。左边有保留 \(I,W\) 的游程。L278 (550) 表明两者在 L276 (545) 的所有向量上一致。这里 (545) 经 (546) 的像正是 L277 的 \(\kappa_\emptyset(w)\)，因为 (542) 由同一开延拓余单位给出。

L276 §1 给这些向量张满，故 (552) 对所有全域游程相容。这里必须使用 L274 §4 的原分次零次性。它事先由**弱类**重数得到 (543)，不预设当前要证的逐严格公式，因此没有循环。实际上左边所有非零次均已在 \(e\) 和该弱类上消失。

于是 (552) 可分别取每个严格 \(\sigma\)。L274 的 \(\operatorname{End}_A(W)\) 运算仍保留它，全球端可直接由 LZ 的分解检验，局部端则由真空游程和 (552) 检验。现在对输出 \(g\) 读外侧正泛幂等可逐份得到
\[
         \operatorname{Ind}_{B_\sigma}^A M_\sigma(g)^\vee
                    =\sum_i m_{i,\sigma}\,\rho_i^\vee.
\]
L271 已先在总维比较中证明 \(M_\sigma(g)=\mathbf1\)，由 Frobenius 互反即得 (551)。

## 2　同一证明的更一般等式

若外侧仅固定层和任一真实幂等 \(P\)，记 \(M_\sigma(j;P)\) 为在 LZ 系数表示上读本地 \(\pi_j\) 和 \(P\) 后的普通重数表示。则
\[
   \operatorname{Ind}_{B_\sigma}^A M_\sigma(j;P)^\vee
             =\rho_j\otimes\sum_i m_{i,\sigma}(P)\,\rho_i^\vee .       \tag{553}
\]
右侧 \(m_{i,\sigma}(P)\) 是实际真空取 \(P\) 后的重数。确左侧在任意 \(W\) 上作 Hom 的计算不变，右侧来自
\(\operatorname{Hom}_A(\rho_j,W\otimes\rho_i)
 =\operatorname{Hom}_A(\rho_j\otimes\rho_i^\vee,W)\)。

特别在 \(j=g\) 和泛切片时恢复 (551)。一般有
\[
       \operatorname{Ind}_{B_\sigma}^A M_\sigma(j;P)^\vee
          =\operatorname{Ind}_{B_\sigma}^A
              \bigl(\rho_j|_{B_\sigma}\otimes M_\sigma(g;P)^\vee\bigr).
\]
若 \(B_\sigma\to A\) 不融合两个不同共轭类，则有限群诱导在虚特征标上单射，可取消诱导。典型情形是某一处命中全域满像，因该坐标的 \(B_\sigma\to A_v\) 已是同构。无需任何上游转移行是真特征标的假设。

**边界。** 此处把 T221 恢复为逐严格公式是依赖 L275–278 解析相容补线的候选证明，尤其 (547)–(549) 应由熟悉有界局部 shtuka 和扭系数比较的读者独立核验。未把 HP 5.11 的字面结论误作逐严格相容。L271–274 的弱式独立于本补线。
