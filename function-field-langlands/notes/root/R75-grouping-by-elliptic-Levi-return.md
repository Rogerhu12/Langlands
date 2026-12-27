# R75　按椭圆返回和 Levi 分组

本稿对 (74.2) 作一项重要的合并。用到较小群的量是 Arthur 离散迹的带交织版本。它允许把各个自交织算子的独立局部相位问题从正维边界的比较中拿掉。下文 \(L\) 表大群的对偶群，先令其半单；\(M\subset L\) 表对偶 Levi。如大群本身有连通中心，所有次数方向和极大环面同时模该中心，固定其普通中心字即可。

## 1　固定空间必为整个 Levi 中心

对 R73 的 \(\omega\)，令
\[
            A=(T^\omega)^\circ,\qquad M=Z_L(A),\qquad
            J_M=J\cap M=Z_J(A).
\]
此时
\[
 Z(M)^\circ=A,\qquad T\text{ 为 }J_M^\circ\text{ 的极大环面},\qquad
 J_M=Z_M(\tau_b,\phi_e).
                                                                            \tag{75.1}
\]
事实上 \(A\) 中央化 \(\tau_b,\phi_e\)，故二者都在 \(M\) 内。\(\mu\in X_*(A)_{\mathbb Q}\)。所以 \(Z(M)^\circ\subset J\)，而 \(T\subset M\)，由极大性 \(Z(M)^\circ\subset T\)。又 \(\dot\omega\in M\)，它逐点固定 \(Z(M)^\circ\)，得到所要的反向包含。后两项随即成立。此论证允许 \(\omega\) 为保持正系的外部分量与普通 Weyl 元的乘积，也允许多个不同的 \(\omega\) 在 \(\mathfrak t\) 上作用相同。

在 \(J_M\) 中记
\[
        \widetilde W_M^J=N_{J_M}(T)/T,\qquad
        (\widetilde W_M^J)_{\rm ell}
          =\{u:\det(1-u\mid\mathfrak t/\mathfrak a)\ne0\}.
\]
给定 \(A\)，恰好这些 \(u\) 给出此固定环面。符号 \(\varepsilon_0(u)\) 只需用 \(J_M^\circ\) 的根计算。选一条 \(A\) 的一般余权作正系的第一读数，外根在 \(u\) 下保正，内根给所述符号，记为 \(\varepsilon_M(u)\)。

## 2　固定底的迹

在 \(\widehat X_0^A\) 上忘去母细化旗，保留所有可见标记。对一条一般 \(\beta\in\mathfrak a\) 仍先读 \(-\mu\) 再作微扰，所有 \(u\) 用同一 \(\beta\)。对这个底记
\[
 H_M(u)=\sum_C\mathcal V(D_C;\ell_C,\beta)
        \Big(\prod_i(-1)^{r_i}\Big)
          \operatorname{Tr}_c(\dot u,\partial(f_e)C_{\rm partial},\mathscr D).
                                                                            \tag{75.2}
\]
\(C\) 取 \(\dot u\) 稳定的分量，或将同一权表和扰动限制的分量合在一起后取迹。所有系数对 \(J_M\) 的作用等变，切权、标记中的 \(A\) 坐标和 \(\ell_C\) 在其轨道上不变。于是 (75.2) 实为 \(J_M/J_M^\circ\) 的类函数。允许旧处有限甲板作用，此时在各等变系数中同时作原有投射。

定义在这组母数据上的线性泛函
\[
   \mathfrak E_M(H)=\frac{1}{|\widetilde W_M^J|}
       \sum_{u\in(\widetilde W_M^J)_{\rm ell}}
        \frac{\varepsilon_M(u)}
             {\det(1-u\mid\mathfrak t/\mathfrak a)}\ H(u).
                                                                            \tag{75.3}
\]
若 \(J_M/A\) 有限，式子退化为有限群平均。正维时依旧可能有项。例如 \(J_M^\circ/A\) 秩一、Weyl 群二阶且 \(J_M\) 连通时，给 \(-H(1)/4\)。若 \(J_M^\circ/A\) 是一维环面，分量群二阶且以反演作用，则给 \(H(u)/4\)，其中 \(u\) 是非单位分量。两者符号不同。

## 3　重数因子的计算

记 \(D_J(A)=N_J(A)/Z_J(A)\)。给定 \(A\subset T\)，它在 \(\widetilde W\) 中的稳定子模 \(\widetilde W_M^J\) 恰为 \(D_J(A)\)。证法是任一 \(N_J(A)\) 中的元把 \(T\) 送到 \(Z_J(A)^\circ\) 的另一极大环面，可在后群中调整。相同理由说明 \(T\) 中的两个此种环面 \(J\) 共轭当且仅当扩充 Weyl 群共轭。按 R74 §3 可为共轭的一组 \(A\) 选互相搬运的 \(\beta\)，选择不唯一亦不改 (75.2) 的值。故 (74.2) 为
\[
                \mathcal I_b=\sum_{[A]_J}
                          \frac{\mathfrak E_{Z_L(A)}(H_{Z_L(A)})}
                               {|D_J(A)|}.                                \tag{75.4}
\]
可取所有 \(A\subset J\) 满足 \(Z(Z_L(A))^\circ=A\)、\(\mu\in X_*(A)_\mathbb Q\) 的类，没有椭圆返回时 (75.3) 空和。给定 \(T\) 后这些 \(A\) 只有有限多个，因由根的核交给出。

还有一个便于和实际谱对照的写法。令 \([M]\) 遍历 \(L\) 中 Levi 的共轭类，\(W_L(M)=N_L(M)/M\)。令 \(\mathcal P_M\) 为 \((\tau,\phi,\mu)\) 的 \(M\) 共轭类，\(\mu\) 为其中心实扭，与规定大群算术支撑及 (69.3) 相符，按原有各处条件取全体合格者。则
\[
        \sum_{[b]_L}\mathcal I_b
          =\sum_{[M]}\frac{1}{|W_L(M)|}
             \sum_{\xi\in\mathcal P_M}\mathfrak E_{M,\xi}(H_{M,\xi}).
                                                                            \tag{75.5}
\]
为证此式，固定 \([b]\) 与其唯一合格轨。其 \(L\) 共轭数据落入 \(M\) 且满足上述中心条件，等价于把 \(Z(M)^\circ\) 拉回到 \(J\) 内包含 \(\mu\) 的环面 \(A\)。拉回后只记其 \(J\) 类，相当于在 \(M\) 数据上再除 \(W_L(M)\)。该有限群的稳定子正是 \(D_J(A)\)，因为保持数据至 \(M\) 共轭的搬运元可乘 \(M\) 中元改成逐点保持。由轨道公式即得。若各处带标记，先对所有标记求和，或把它一起加入群作用按同一轨道公式计算，不能同时两次作平均。

注意 (75.5) 的 \(M=L\) 项必有 \(\mu=0\)。它只涉及 (75.3) 的椭圆返回；目标好点弱类 \(\delta(\chi)=0\) 时它正是所求的参数侧有限群平均。对同余范围内的其它弱类，\(\delta\) 可以变化，故归纳时必须允许 (75.3) 整个式子。真 \(M\) 返回的次数正维，其外根贡献全部储存在 (75.2) 的 \(\mathcal V\) 中。
