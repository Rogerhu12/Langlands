# L384　连通归诱定理及精细归诱的分量修正

沿 L382–383。把 \(\mathfrak t_{\mathbf R}\) 写作 \(E\)，保室代表取同一份。给 \(v\in E\) 属闭室，写
\[
 Q=C_R(v),\quad Q^\circ=C_H(v),\quad
 Q_*=Q\cap R_*,\quad A_v=\{a\in A:av=v\}.
\]
\(Q^\circ=C_H(v)\) 由环面中央化群连通。则
\[
 Q_*=Q^\circ N_Q(L_0,L_0e_0,\eta),\qquad Q_*/Q^\circ=A_v.            \tag{775}
\]
确若 \(g=xn_a\in Q_*\)，则 \(av,v\) 在 \(H\) 中共轭。由 L380 (761) 于 \(r'=0\)，它们在 \(W_0\) 中共轭，已同属闭室，故相等。于是 \(x\in Q^\circ\)。反向显然。对所有这些 \(Q\) 一起取相同的 \(n_a,B_a\)，乘数就是 \(k|_{A_v}\)。记 \(\mathbb H_{Q,0}\subset\mathbb H_0\) 为对应标准子图，保留全部多项式方向，
\[
             \mathbb H_Q=\mathbb H_{Q,0}\rtimes_k A_v\subseteq\mathbb H .
\]

## 1　连通归诱的等变性

取 \(\sigma,y\in\mathfrak q\)，\([\sigma,y]=2r'y\)，\(\sigma\) 半单。记 \(\mathfrak n_Q\) 为由 \(v\) 定义的 \(H\) 抛物的幺根。设
\[
    \varepsilon(\sigma,r')
        =\det\bigl(\operatorname{ad}\sigma-2r'\mid
             \operatorname{coker}(\operatorname{ad}y:
                               \mathfrak n_Q\to\mathfrak n_Q)\bigr)\ne0 .
\]
按 [Lusztig III，§1.16 及推论 1.18](https://arxiv.org/pdf/math/0108173)，有
\[
      \mathbb H_0\otimes_{\mathbb H_{Q,0}}M^Q_y
             \xrightarrow{\sim} M_y,
             \qquad h\otimes m\longmapsto h\,j_!m .                 \tag{776}
\]
\(M_y\) 均为连通标准模总空间。\(j\) 为把母中 \(P_0\cap Q^\circ\) 型旗延为环境中 \(P_0\) 型旗的闭嵌入。这里 \(H\) 连通，\(Q^\circ\) 是标准 Levi。正因为一开始选了保室 \(n_a\)，对每个 \(a\in A_v\)，其在两个层级上均保持相应底旗与 \(j\)。旗系数搬运均来自同一 \(B_a\)，故 \(j_!\) 与 L383 的搬运交换。几何上的实际换元对 \(g=xn_a\in C_{Q_*}(\sigma,y)\) 作，即旗坐标 \(p\mapsto gp n_a^{-1}\)，低高均用这一份。

原文在含 \((\sigma,r')\) 的极大环面上计算。为保留全部分量，先在 \(D_Q=Z_{Q^\circ\times\mathbf C^\times}(y)^\circ\) 上取等变旗同调。由 [Lusztig I，命题 7.5 及 8.6(a)](https://www.numdam.org/article/PMIHES_1988__67__145_0.pdf) 的变基和奇偶性，高群的 \(D_H=Z_{H\times\mathbf C^\times}(y)^\circ\) 版本经变基给 \(D_Q\) 版本，再特化与原来相同。也可在紧支撑对偶系数上用两组等变上同调谱序列。普通纤维只有偶次，连通群分类空间亦然，故自然变基由其关联分次即为同构。等变同调取对偶的交换因这些模在点的等变环上自由。\(j_!\) 在 \(D_Q\) 上先定义，其特化再限制到任一所需极大环面，按同样变基即为推论 1.18 的映射。因此无需一份被所有分量同时保持的极大环面。

## 2　同一乘数的有限 Frobenius 互反

写
\[
 \begin{array}{lll}
 P=\pi_0 C_{R_*}(\sigma,y), & B=\pi_0 C_H(\sigma,y), & D=P/B,\\
 P_1=\pi_0 C_{Q_*}(\sigma,y), & B_1=\pi_0 C_{Q^\circ}(\sigma,y),&
                                              D_1=P_1/B_1.
 \end{array}
\]
\(P_1\to P\) 允许有核，但 \(D_1\to D\) 按 (775) 为单射。令 \(\xi\in\operatorname{Irr}P_1\)。
从 \(\mathbb H_Q\) 归诱 (770) 到 \(\mathbb H\)，用 (776) 及 \(\mathbb H_0\) 作为右 \(\mathbb H_{Q,0}\) 模的自由性，有
\[
  \mathbb H\otimes_{\mathbb H_Q}E^Q_\xi
        \simeq\mathbb H\otimes_{\mathbb H_0\rtimes_k D_1}
                             \operatorname{Hom}_{B_1}(\xi,M_y).
\]
其中 \(M_y\) 上 \(P_1\) 的作用按 \(P_1\to P\) 拉回。有限群恒等式为
\[
 (\mathbb H_0\rtimes_kD)\otimes_{\mathbb H_0\rtimes_kD_1}
                       \operatorname{Hom}_{B_1}(\xi,M_y)
       \simeq\operatorname{Hom}_B\bigl(
                    \operatorname{Ind}_{P_1}^{P}\xi,M_y\bigr).      \tag{777}
\]
若有核，先取该核的余不变量再按像归诱。因核在 \(B_1\) 内，两边均自动作此化简。单射情形按
\(B\backslash P/P_1=D/D_1\) 展开右端。幺陪集在 \(B\) 上是 \(\operatorname{Ind}_{B_1}^B\xi\)，经互反恰给左端的原空间。该份空间上的 \(D_1\) 作用是 L383 的 \(f\mapsto U_gf\xi(g)^{-1}\)，因左乘同时搬运系数与 Hom 输入。其余各份按 \(D\) 搬运，乘数为同一 \(k\)。于是得到 (777)。

再用普通互反得
\[
           \mathbb H\otimes_{\mathbb H_Q} E^Q_\xi
                  \simeq\bigoplus_\theta
             E_\theta^{\oplus[\theta|_{P_1}:\xi]}.                  \tag{778}
\]
只取重数的同构类，不把乘数空间误作其对偶的规范同构。若某增强不属本连通支撑组，(770) 自动给零。使用 L383 (774) 回到完整标签，令
\(\bar P=\pi_0 C_R(\sigma,y),\ \bar P_1=\pi_0 C_Q(\sigma,y)\)。由 Frobenius 互反及 \(\theta\) 为自身诱导限制的直和项，有
\[
  \left[(\operatorname{Ind}_{P}^{\bar P}\theta)|_{\bar P_1}
                  :\operatorname{Ind}_{P_1}^{\bar P_1}\xi\right]
                  \ \ge\ [\theta|_{P_1}:\xi].                      \tag{779}
\]
零扭或实轴为零时暂保留不等号。

## 3　两个应用

取 \(r=\log(q)/2>0,\ r'=-r\)，\(\sigma=\sigma_0-rh_y\) 与 L366 相同。若 \(v=\sigma_0\) 取闭室代表，或 \(\sigma_0=0\) 但 \(v\) 为任一闭室向量，三元组在 \(Q^\circ\) 中。每个 \(\mathfrak n_Q\) 内最高权为 \(m\) 的串，余核为最低权线。其上 \(\operatorname{ad}\sigma+2r\) 取值
\[
                   \lambda+(m+2)r>0
\]
其中 \(\lambda\ge0\) 为该串的 \(\operatorname{ad}\sigma_0\) 权，故 (776) 的非消失条件成立。
应用 [KL (3.11)](https://arxiv.org/pdf/2106.03196) 的 \({\rm sgn}^*\) 时取每个 \(a\in A\) 的基元不变。该作用与所有保室代表交换，故 (778) 仍是解析标准模的等式。

当 \(v=\sigma_0\)，在剥去 \(rh_y\) 后的连通中央化群内取超尖支撑，原组可搬成 \(L_0\subset Q^\circ\)，且 \(v\in E\)。若需搬到闭室，再同搬三元组。由 L366 (736)，\(P_1=P\)，\(\bar P_1=\bar P\)，因为两侧均以 \(C_{R_*}(\sigma_0,\iota_y)\)、\(C_R(\sigma_0,\iota_y)\) 为约化商，差一份连通幺根。故 (778) 恰同标签一次，且不等式 (779) 取等。从低端剥去共同中心扭后，低标准为温简单模。

若 \(\sigma_0=0\)，则在连通模型上标准即温简单模，见 KL 定理 3.4 与命题 B.4(a) 的连通情形。也可因 \(y\) 正是 \(V\) 的开轨，(767) 在此只有开层，可直接得到简单性。从而 (778) 给真实温分级模归诱重数，而 (779) 给指定的大分量群分支的上界。与实际端的等号另由 L18 的平方和论证。
