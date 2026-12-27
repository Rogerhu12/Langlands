# L383　从连通等变模型到完整分量群

沿 L382。取可能不连通的复约化群 \(R\)，记 \(H=R^\circ\)。下面只在 \(H\) 上作连通几何分级代数，不对 \(R\) 使用任何准支撑比较定理。对幂零增强先限制到 \(H\)，逐个连通超尖支撑取组，再恢复全部分量。

## 1　有限群与乘数

固定一份 \(H\) 的超尖支撑 \(\mathfrak c=(L_0,T,\iota_0,\eta)\)，沿 L382 的记号。置
\[
 R_*=H N_R(L_0,L_0e_0,\eta),\qquad
 A=R_*/H,\qquad
 A_0=\ker(A\to \operatorname{GL}(\mathfrak t)).
\]
这里 \(A\) 的作用要取保室代表。\(W_0=N_H(T)/L_0\) 是几何相对 Weyl 群且保持连通超尖资料，见 [AMS，Lemma 2.1](https://arxiv.org/pdf/1607.02713)。取一份正室，给 \(a\in A\) 选
\[
                 n_a\in N_{R_*}(T)\cap C_R(\iota_0)
\]
保该室和 \(\eta\)。先以 \(W_0\) 调正室，然后在 \(L_0\) 内调三元组，故可以做到。这些代表在 \(T\) 上给真正作用。记
\[
 S_{00}=C_{L_0}(\iota_0)/T .
\]
因超尖轨 distinguished，三元组中央化群的单位部就是 \(T\)，\(S_{00}\) 有限。选 \(B_a\) 在 \(\eta\) 上实现 \(n_a\) 共轭的等变同构，置
\[
   c(a,b)=n_an_bn_{ab}^{-1}\pmod T,\qquad
   B_aB_b=k(a,b)\eta(c(a,b)) B_{ab}.                              \tag{769}
\]
结合律给 \(k\) 为标量二余圈。可改在有限单位根内。置
\[
                     \mathbb H=\mathbb H_0\rtimes_k A .
\]
\(\mathbb H\) 为本条定义的辅助代数，无需先同一份既有不连通代数相认。

若 \(g\in R_*\) 在 \(A\) 中像为 \(a\)，它把分次点 \(y,\sigma\) 送到 \(gy,g\sigma\)，旗与系数按
\[
                 xP_0\longmapsto gx n_a^{-1}P_0,\qquad B_a
\]
搬运。在两个连续搬运 \(g,g'\) 后旗坐标多乘 \(c(a,b)^{-1}\)，由底旗的等变下降，恰消去 (769) 内的 \(\eta(c(a,b))\)。所以所得搬运 \(U_gU_{g'}=k(a,b)U_{gg'}\)。对 \(g\in H\) 它就是原群等变结构。按 L382，搬运在标准模上将 \(\mathbb H_0\) 共轭为由 \(a\) 诱导的分级代数自同构。

## 2　标准模

给一对 \((\sigma,y)\)，设
\[
 P=\pi_0 C_{R_*}(\sigma,y),\qquad
 B=\pi_0 C_H(\sigma,y),\qquad A_y=P/B\subseteq A .
\]
此处 \(P\) 为有限群，底旗仍记 \(P_0\)。\(M_y=H^\bullet(i_y^!K)\) 按上节带 \(P\) 的射影作用，乘数为 \(k\) 的拉回。对真表示 \(\theta\in\operatorname{Irr}P\)，令
\[
  E_\theta=\mathbb H\otimes_{\mathbb H_0\rtimes_k A_y}
                             \operatorname{Hom}_B(\theta,M_y).
                                                                    \tag{770}
\]
在 Hom 内 \(g\) 作用为 \(U_g f\theta(g)^{-1}\)。它在 \(B\) 上等于恒等，故确给 \(A_y\) 的 \(k\) 射影作用。若 \(\theta|_B\) 中有一个成分的连通标签属本组，则所有成分都属本组，由 L382 得 (770) 非零。否则为零。

把 \(M_y\) 换成 L382 (767) 的第 \(\dim C_H(\sigma)y\) 层，记对应上群模为 \(L_\theta\)。对非零的 \(E_\theta\)，\(L_\theta\) 是其简单商。随 \((\sigma,y,\theta)\) 取遍本组的 \(R_*\) 等价类，\(L_\theta\) 恰列完 \(\mathbb H\) 的全体相应实特征简单模，每个一次。

验证最后一点。取 \(\theta|_B\) 中一成分 \(\rho\)，令 \(P_\rho\) 为惯性子群，\(A_\rho=P_\rho/B\)。在 \(P_\rho\) 上取 \(\rho\) 的射影延拓，乘数 \(d\) 来自 \(A_\rho\)。则
\[
  \theta=\operatorname{Ind}_{P_\rho}^{P}
                       (\widetilde\rho\otimes\zeta),
             \qquad \zeta\in\operatorname{Irr}_{d^{-1}} A_\rho.
\]
对应的连通简单模 \(V_{(y,\rho)}\) 的自然射影延拓有乘数 \(k/d\)，因为其作用是在 \(U_g\) 后除去 \(\widetilde\rho(g)\)。\(A\) 内该简单模的稳定子恰为 \(A_\rho\)，由连通几何标号与搬运相容。于是
\[
   L_\theta=
    \operatorname{Ind}_{\mathbb H_0\rtimes_k A_\rho}^{\mathbb H}
                   (\widetilde V_{(y,\rho)}\otimes\zeta^\vee).
                                                                    \tag{771}
\]
此处必须取 \(\zeta^\vee\)，因为普通 \(\theta\) 在 Hom 的第一输入。有限群 Clifford 理论给不可约、互异及穷尽，按 KL 的连通标准唯一商或连通分类知 \(E_\theta\twoheadrightarrow L_\theta\)。

## 3　全等变重数

固定 \(\sigma\) 的 \(R_*\) 轨。取一份 \(R_*\) 代表，写 \(C_*=C_{R_*}(\sigma)\)，
\[
    A_\sigma=C_*/C_0,\qquad
    K_*=\operatorname{Ind}_{C_0}^{C_*}K,\qquad
    \mathbb H_\sigma=\mathbb H_0\rtimes_k A_\sigma .
\]
将 \(K_*\) 实现为直和 \(\mathbf C_k[A_\sigma]\otimes K\)。令 \(N_a\) 为扭群基，\(g\in C_*\) 的像为 \(a\)，取
\[
              g(x\otimes v)=xN_a^{-1}\otimes U_g v.                 \tag{772}
\]
两份乘数互消，给 \(C_*\) 真作用。这正是有限指数延拓，因其分量由商群单传递置换。左侧 \(\mathbb H_\sigma\) 的 \(N_b\) 作用为左乘，\(h\in\mathbb H_0\) 在 \(N_d\otimes K\) 上作 \({}^{d^{-1}}\!h\)。二者与 (772) 交换。

对 \(y\) 的全余茎取 \(P\) 中 \(\theta\) 的重数空间。看 \(N_1\) 投影，由 (772) 即得 \(\operatorname{Hom}_B(\theta,M_y)\)，且由 \(A_y\) 作用正是 (770) 的作用。其余各 \(d A_y\) 同理，由左乘搬运，故所得 \(\mathbb H_\sigma\)-模就是 (770) 的 \(A_\sigma\) 版本。对最小层亦然。用 (767) 的等变性，在单纯 \(C_*\) 层的余茎按全部分量取同样的过滤，得到
\[
    [E_\theta:L_{\theta'}]
       =\sum_j[H^j(i_y^*{\rm IC}(C_*y',\theta')):\theta].
                                                                    \tag{773}
\]
为详明起见，先在 \(A_\sigma\) 版中，(767) 各重数空间由 \(K_*\) 的 \(C_*\)-单纯 perverse 成分读出。对应 \((y',\theta')\) 的 perverse 重数空间，正是在 \(y'\) 取 \(\theta'\) 后余茎过滤的最小层，因为其它支撑对这一层无贡献。故该重数空间就是 (771) 的 \(A_\sigma\) 版本。余茎转茎用 (768)。从 \(A_\sigma\) 到 \(A\) 在 \(\mathbb H_0\) 的中央特征上按不同轨道点取有限指数诱导。由 KL (3.11) 的移位中心和 L380，稳定子为 \(A_\sigma\)。因此各简单模诱上后仍互异且单纯，得 (773)。

## 4　忘到 \(R_*\) 及搬回

现取全 \(R\) 的一个 \(\sigma\) 轨。将 \(C_R(\sigma)\)-单纯层忘到 \(C_0\) 后，单纯成分由 \(C_R(\sigma)/C_0\) 搬运。每个成分的连通超尖支撑由 L382 决定，且同一成分的所有茎只含该支撑的标签。选择其中一组 \(\mathfrak c\) 后，保组的正是 \(C_*\)。取属于这组的全部成分，即得 \(C_*\) 的单纯对象。确若有真子对象，将其按有限陪集搬运再取直和，就会给原对象的真子对象。
反向沿 \(C_*\subset C_R(\sigma)\) 作有限指数延拓得到原单纯对象。对任意一层的各次茎作 Hom，其它组间没有同态，保组部分唯一决定原同态，故 (773) 正是大群全茎重数。给定的 \(R\) 的 \(\sigma\) 轨可能在本成分组中产生几个 \(R_*\) 轨，分别计算这些 (773) 再取直和。不同轨的贡献不能构成重数，因为对固定 \(\sigma\)，各自对应 \(C_R(\sigma)\) 作用下不同的连通超尖组轨、从而相关茎互不混合。

逐点说，大群标签在 \(y\) 处的增强是
\[
             \operatorname{Ind}_{P}^{\pi_0 C_R(\sigma,y)}\theta .  \tag{774}
\]
因为只有能把 \(C_*\)-轨道带到包含 \(y\) 的轨道的陪集才有开纤维。这也证明真实的有序增强并未取逆，尽管 (771) 的辅助射影标签取了对偶。余茎与简单模的约定至此完全固定。
