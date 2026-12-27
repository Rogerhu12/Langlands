# R73　把全部余权面统一到扭 Weyl 元

沿用 R71–72。取 \(T\) 为 \(J^\circ\) 的极大环面，\(\mathfrak t=X_*(T)_{\mathbb R}\)，\(W=W(J^\circ,T)\)，\(\widetilde W=N_J(T)/T\)。允许后者作用不忠实。给 \(\omega\in\widetilde W\)，取有限阶代表 \(\dot\omega\in N_J(T)\)，记
\[
     A_\omega=(T^\omega)^\circ,\quad \mathfrak a_\omega=\mathfrak t^\omega,
     \quad \varepsilon_0(\omega)=
         (-1)^{|\{\alpha\in\Phi_J^+:\omega\alpha<0\}|},\quad n=|\Phi_J^+|.
\]
有限阶代表通过在分量中取循环闭包及消去环面部分得到。符号为正根乘积在 \(\omega\) 下的符号，改变正系不影响它。特别保正系的分量元符号是正，并非对 \(\mathfrak t\) 取行列式。注意 \(\mu\) 中央，属于每个 \(\mathfrak a_\omega\)。

## 1　扭 Weyl 恒等式

若 \(W_0\) 为某个 Levi 的 Weyl 群，\(s\) 为它的有限阶正规化子元且保持正系，记 \(P_{W_0,s}(t)=\sum_{w\in W_0,\ sws^{-1}=w}t^{\ell_0(w)}\)。则
\[
 \frac{1}{\det(t-s\mid\mathfrak t)\,P_{W_0,s}(t)}
    =\frac{1}{|W_0|}\sum_{w\in W_0}
              \frac{(-1)^{\ell_0(w)}}{\det(t-ws\mid\mathfrak t)} .          \tag{73.1}
\]
给出推导以固定符号。取 \(x=t^{-1}\)，对称代数的 \(s\) 分次迹为 \(1/\det(1-xs)\)，实表示自对偶。按 Chevalley 自由性和 Borel 旗上同调的余不变量描述，其不变子代数的分次迹为此式除以 \(P_{W_0,s}(x)\)。具体地，取 \(s\) 等变的分次余不变量截面，乘法给不变量张量该截面。余不变量与旗上同调的同构由齐性线丛一阶陈类诱导，故保正系的 \(s\) 将 Schubert 基按 \(w\mapsto sws^{-1}\) 置换，次数取一半。反不变量是正根乘积乘不变量，因沿每一反射超平面消失，除积后不变。正根乘积的 \(s\) 符号为正，次数为 \(n_0=|\Phi_0^+|\)。故带符号平均给
\(x^{n_0}/(\det(1-xs)P_{W_0,s}(x))\)。乘 \(t^{-\dim\mathfrak t}\)，用最长元反转长度且被 \(s\) 固定，得 (73.1)。中心方向两边保留，不能先弃去。

## 2　分母的重排

在 R71 (71.4) 对一个锥取 \(\lambda\)。可令它在固定的闭优势室。相应的 \(W_\lambda\subset W\) 为 \(Z_{J^\circ}(\lambda)\) 的 Weyl 群，\(\widetilde W_\lambda\) 为 \(\lambda\) 在扩充群中的稳定子，商为 \(\pi_0 Z_J(\lambda)\)。可为每份分量取一个保持 \(W_\lambda\) 正系的代表 \(s\)。R66 (66.2) 给
\[
 t^{\dim\mathfrak j_{\lambda>0}}\,
             P_{\operatorname{Ad}s}(Z_J(\lambda)^\circ;t)
             =t^n\det(t-s\mid\mathfrak t)\, P_{W_\lambda,s}(t).
\]
用 (73.1) 展开。代入每个 \(w\in W_\lambda\) 时，分子在**尚未作 R72 局部化的空间上**可把 \(s\) 换成 \(\dot\omega\)，\(\omega=ws\)。它们相差 \(Z_J(\lambda)^\circ\) 的作用，在有等变系数的紧支上同调平凡。原锥标记、正权切维和旗权条件也都保持。因为 \(\lambda\) 优势，\(\omega\) 保持所有在 \(\lambda\) 上严格正的根的集合，所以 \((-1)^{\ell_\lambda(w)}=\varepsilon_0(\omega)\)。在非优势室时可先同时共轭，所得符号相同。

每个锥的分量平均及 Weyl 平均合在一起是 \(|\widetilde W_\lambda|^{-1}\) 乘上述求和。因扇已无反折，锥稳定子就是 \(\widetilde W_\lambda\)。故可把按锥的轨道求和换为对全部锥求和并除以 \(|\widetilde W|\)。交换顺序后，固定 \(\omega\) 所余的锥恰组成 \(\mathfrak a_\omega\) 的完整扇。包含零锥，且只取逐点固定的锥，不需对被置换的面另取迹。

## 3　一个扭元只用同一个不动底

在各个新分子中用 R72 的 \(s=\dot\omega\)，取 \(A=A_\omega\)。它未必是 \(Z_J(\lambda,\dot\omega)^\circ\) 的极大环面，但证明只要求包含 \(\lambda,\mu\) 且与 \(\dot\omega\) 交换，这些条件均成立。对给定 \(\omega\) 取**同一条** \(\beta\in\mathfrak a_\omega\)，优先为 \(-\mu\)，随后是有限权表的一般微扰。令
\[
             \mathcal Z_\omega=\widehat X_0^{A_\omega},
                   \qquad d_\omega=\dim\mathfrak a_\omega .
\]
按其不动底上的切权及旗标号作有限个开闭分支，取 \(\dot\omega\) 稳定的分支 \(C\)。非稳定分支的轨道对迹为零。可按每份连通分量取，再保留满足 R72 §3 可见条件者。记 \(\ell_C\) 为该分支的总扰动权在 \(\mathfrak a_\omega\) 上的限制，\(p_C(u)=\dim (T\widehat X_0|_C)_{u>0}\)，
\[
                 B_{\omega,C}(t)=P_{\dot\omega}(\partial(f_e)C,\mathscr D;t).
\]
同一 \(\omega\) 的这些数据均不再依赖原锥。旗标记所给的各处余权坐标只差固定 Weyl 变换；同一 torus 的任一处评价为单射，故可见时，\(\mathfrak a_\omega\) 到 \(\bigoplus_i X_*(R_i)_{\mathbb R}\) 的标号映射单射。若 \(d_\omega>0\)，选扰动一般，使 \(\ell_C\) 在所有所需的非零有理子空间上不恒为零。只需避开有限个超平面，亦可用保持原符号的实扰动。空间的权型有限：\(J\) 的极大环面是 \(Z_L(T)^\circ\) 所给 Levi 的连通中心，因为 \(J\) 是同时中央化群；\(A_\omega\) 是其正规化子上的有限 Weyl 作用的不动环面。旧点可用既有有限权表。 


综上，(71.4) 等于
\[
 \frac{t^{-n-\dim E}}{|\widetilde W|}
 \sum_{\omega\in\widetilde W}
       \frac{\varepsilon_0(\omega)}{\det(t-\omega\mid\mathfrak t)}
 \sum_C B_{\omega,C}(t)
 \int_{\substack{\lambda\in\mathfrak a_\omega\\\ell_C(\lambda)\ge0}}
       t^{p_C(\lambda+0^+\beta)}\,d\chi_c^{\mathbb R}.                    \tag{73.2}
\]
积分是实半代数集的紧支 Euler 积分，即每个相对开锥取 \((-1)^{\dim\sigma}\) 乘其值。这里 \(0^+\) 在每一点按先读 \(\lambda\)、平手再读 \(\beta\) 的规则处理，不能对整个锥商取一个共同实常数。有限有理扇先对旗、切权和根超平面同时细分，其后在有限维 \(\nu\) 空间选一般有理扰动再加相应墙，足以实现这个读数。零锥在闭半空间内。式中 \(C\) 对可见稳定分支求和，仍含母细化旗。母旗因子只在最后取值时消去。
