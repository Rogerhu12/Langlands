# P023　有限域泛向量的抛物支撑障碍在所有剩余域成立

改写 R183，可删除 \(q>8\operatorname{rk}G+6\)。方法是逐层取幺根的字等型，最后用一个非平凡的双陪集。这个论证也适用于坏特征及 \(\mathbf F_2\)。

**命题。** 令 \(G\) 为分裂连通约化群在有限域 \(\mathbf f\) 的有理点，\(T U\) 为标准 Borel，\(\xi\) 是只用简单根坐标的非退化字。对任何真标准抛物 \(P\)，不存在不可约表示
\[
                  D=\operatorname{Ind}_P^G D_0
\]
使 \(D_0|_U\) 含 \(\xi\)。此命题本身无需中心连通。

## 1　幺根等型的递归

令 \(\Delta\) 为简单根集。记 \(P_J=M_J V_J\)，\(J\subsetneq\Delta\)。对任一 \(R\subset\Delta\) 记
\[
             T_R=\{t\in T:\alpha(t)=1\ (\alpha\in R)\}.
\]
用 \(M(J,R)\) 表示 \(T_R\) 与 \(J\) 生成的根子群（含正负）所生成的群，前提是 \(J\) 与 \(R\) 的元素逐对正交。它有通常 Bruhat 分解，环面换为 \(T_R\)。这是因为 \(T_R\) 含全部 \(J\) 协根的值，取 \(J\) 的导子群之单连覆盖像再乘此环面即可。特别 \(M(J,\varnothing)=M_J\)。

从 \(R=\varnothing\) 开始，考虑
\[
          H=V_J M(J,R),\qquad R\subset \Delta\setminus J,
                       \quad R\perp J .
\]
设 \(D_0\) 是 \(H\) 的不可约表示，含有 \(U\) 上字 \(\xi\) 的非零向量 \(a\)。则 \(a\) 属于正规子群 \(V_J\) 的线性字
\(\chi=\xi|_{V_J}\)
等型。其在 \(M(J,R)\) 中的稳定子为
\[
            (U\cap M_J\cap V_{J'})\, M(J',R'),
       \quad R'=\Delta\setminus J,\quad
       J'=\{\beta\in J:\beta\perp R'\}.                           \tag{23.1}
\]

验证 (23.1)。正幺部 \(U\cap M_J\) 保持 \(\chi\)，因为它是整个 \(U\) 的字的限制。用 Bruhat 分解，若有稳定者落在 \(w\in W_J\) 所在的胞腔中，则 \(\chi\) 与经 \(w\) 搬运的字在某些环面伸缩后相同。对 \(\alpha\in R'\)，\(w\alpha\) 仍是正根，并保留在所有漏掉简单根坐标上的系数。它若为非简单根，则该根群上一个字平凡、另一个非平凡。因此每条 \(\alpha\in R'\) 必逐一固定。作为 \(W_J\) 上的权，这些 \(\alpha\) 都反优势，公共稳定子恰为 \(W_{J'}\)。其代表可由 \(J'\) 的根子群取，交换全部漏掉的简单根群并保持 \(\chi\)。确两个正交简单根间无根串，且 \(J'\) 的 Weyl 代表不把其它 \(V_J\) 中的根送到漏掉的简单根。环面保持字的条件恰为 \(T_{R'}\)，因非零加性字在非恒等的乘法伸缩下必变。由 \(M_J\) 中相应抛物的分解即得 (23.1)。

故 \(\chi\) 在 \(H\) 的稳定子为 \(H'=V_{J'}M(J',R')\)。取 \(D_0\) 的 \(\chi\) 等型为 \(D_1\)。由同一轨中各等型直和及不可约性，
\[
                        D_0=\operatorname{Ind}_{H'}^H D_1,
\]
\(D_1\) 不可约，且仍含同一 \(a\)。无需假定 \(V_J\) 交换，只取一维表示的等型。初始 \(D\) 不可约保证 \(D_0\) 不可约。

逐次重复后，\(J\) 只剩最初完全未被漏掉的 Dynkin 连通分支的并。再作一次即可令 \(R=\Delta\setminus J\)。因此若命题中的 \(D\) 存在，传递性给
\[
        D=\operatorname{Ind}_{V_J M(J,R)}^G \tau,\qquad
        J\amalg R=\Delta,\quad J\perp R,\quad R\ne\varnothing .     \tag{23.2}
\]

## 2　最后一个双陪集

取 \(R\) 中最长元的代表 \(\dot w_R\)，在相应根子群中取。它交换 \(M(J,R)\)，因为它交换全部 \(J\) 根群，且 \(T_R\) 逐点中央化 \(R\) 根群。它将 \(V_J\) 送到相反的幺根。因此在 (23.2) 的诱导子群与其共轭的交 \(M(J,R)\) 上，\(\tau\) 和 \({}^{\dot w_R}\tau\) 相同。Mackey 公式中除恒等双陪集外，\(\dot w_R\) 的双陪集也贡献非零自交织。与 \(D\) 不可约矛盾。

## 3　代回 R183

若中心连通，取 \(H_0\subset P\) 和 \(L\) 如原 R183。以 \(H_0 U\) 为支撑取一个非零泛向量 \(a\) 于 \(\operatorname{Ind}_{H_0}^G L\)。若含 \(\xi\) 的各个组成均在同一几何 Lusztig 系列，则由 [Digne–Michel 第 12 章](https://www.cambridge.org/core/books/abs/representations-of-finite-groups-of-lie-type/regular-elements-gelfandgraev-representations-regular-and-semisimple-characters/85B9C46D9075EC0C649C59CA5A84AE53) 的 Gelfand–Graev 分解，只有一个泛不可约且泛维数一。故 \(\langle Ga\rangle\) 本身不可约。令 \(D_0=\langle Pa\rangle\)，因 \(a\) 支于 \(P\)，不同陪集平移的支撑不交，故 \(\langle Ga\rangle=\operatorname{Ind}_P^G D_0\)。命题迫 \(P=G\)。

R183 末段用分裂环面有理点的主系沿长胞给唯一泛组成，不用 \(q\) 界。故原 R184 的两端点和单系列论证如今对一切 \(q\) 有效。其局部输入仍是给定的紧诱导模型，本篇没有假设所有坏特征超尖都有该模型。

