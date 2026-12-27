# L192  任意中心的归诱、Fourier 及超尖判据

分裂模板、实际任意内型。取 L186 (397) 的完整温输入，保留幂等标记与高端无撇对偶迹。在背景对偶群 \(D=\widehat G\) 中写
\[
  K=D_{\rm der,sc},\quad \kappa:K\longrightarrow D,\quad
  R=\kappa^{-1}C_D(u),\quad V=\mathfrak r_{2x=2},\quad C=C_R(2x).
\]
\(u\) 为紧部。轴沿单连盖提升；\(s\) 总在 \(K\) 取，低群用 \(\kappa s\) 的连通中央化群。此处包含 \([s,\tilde u]\ne1\) 的方向。任意中心的 \(R,C\) 不得换成在正规补全上严格中央化的子群。

## 1  归诱

L98 (264) 将标准行的标签识别为 \(B_z=\pi_0 C_z\) 的指定实际中心荷表示，按 L186 (397) 与实际相关温件逐个对应。\(K_M\) 取 \(C_K(A_z)_{\rm der}\)，其中 \(A_z=2x-h_z\)。实际母中心荷在 \(K_M\cap U_z\) 上幺，\(U_z=Z(C_K(A_z))^\circ\)。当且仅当实际母不相关或无许用增强时没有该行。故 L98 (265) 是各轨道的实际整数模，(267) 属整数虚表示环。

对任何含参数的母，令 \(A=(\kappa^{-1}Z(\widehat M))^\circ\) 为该母的连通中央导方向，\(K_M=C_K(A)_{\rm der}\)。则
\[
      j:S_M^+ \longrightarrow S^+,\qquad
      j^* M_{\psi,J}(\pi)=
               \sum_{\tau}[i_{P_J}^J\tau:\pi]M_{\psi_M,J_M}(\tau).
                                                                     \tag{408}
\]

确每个方向的低端 \(H\) 虽可能非分裂，\(A\) 已在其 Weil 不动部，因为 \(s\in K_M\) 且母含完整参数，故
\(C_{\widehat H}(A)=C_{\widehat M}(\kappa s)^\circ\)
为有理低母。在该低群用 L02 §一 的环面 Euler 局部化，(14) 改用 R3540 (G2) 的一般准裂温诱导，得 (15)。与高母沿 \(A\) 取常数项匹配得 (408)。若母不相关，原荷非平凡于 \(Z(K)\cap A\)，而 \(A\) 落在高完整中央化群单位部，高端亦空。温情形 (408) 就是每个实际温诱导的精确有限群分支，含全部重数。

## 2  Aubert–Fourier

同 L08 写 \(\mathcal J\) 为各轨道的未移位茎迹泛函到普通标准行的线性对应。由 (397)、(264) 及实际 Langlands 分类，它在指定荷块上为同构。实扭方向移到正室，温输入在其母上的标记按 L193 的实际 Weyl 搬运比较。该比较仅依赖上节的温诱导，故可先行。置
\[
          a=\dim Z(D)^\circ+\operatorname{rk}R^\circ,\qquad
              \Delta_R(s)=\det(\operatorname{Ad}s\mid\mathfrak r).
\]
给定半单 \(s\in C\)，低头 \(\Psi_s\) 沿当前有序出射反除。其完整紧部不动李代数恰是
\(\mathfrak z(D)\oplus\mathfrak r^s\)，因为图群作用用同一 \(u\) 的陪集。故 L191 (407) 中的秩号是真实的
\[
                    (-1)^{a_s}=(-1)^a\Delta_R(s),
\]
用不变型配对即可。
若采用 z 对，新增共同诱导核的分裂秩同时加在 Aubert 各母符号与 (407) 的秩号中，沿核积分前两号相消。旗仍逐一对应。

对 \(z\in V^s\) 用 L98 (266)、L189 (400)、L191 (407) 及 L08 的有限阶固定点公式，得
\[
   \mathcal D_J\mathcal J_+(\ell_{z,s})
       =(-1)^{a+\dim V}\Delta_R(s)\,
              \mathcal J_-(\ell_{z,s}\circ\mathfrak F).             \tag{409}
\]
其中 \(\mathfrak F\) 从负分次送到正分次，保 perverse 的 Fourier–Sato 变换。对给定茎的分量类可取有限阶代表；即使正负分次上的稳定子不同，固定点公式也只在相应交集内取值。低端整公式只需对实际有序高测试及其伙伴成立，读数不要求低测试任意提升。

## 3  超尖判据

\(R^\circ\) 是在正规补全上的严格紧部中央化群的单位部。确可能的额外交换差经有限中心且在单位部上必幺。L09 §§一二中的开轨、等变 Fourier 置换和连通广义 Springer 判据因此适用。其 §三 所需的有序 Fourier 已有 (409)，温性和离散判据沿 L186 的温输入。按 (408) 把 L09 §五 的中心号证明用于全部相关母，得
\[
 \begin{aligned}
 \pi_\rho\text{ 超尖}
 &\ \Longleftrightarrow\
        \Phi\text{ 椭圆且 }\rho|_{R^\circ\cap C_X}
                     \text{ 的各成分为广义 Springer 超尖增强},\\
 \rho(\iota(-1))&=(-1)^{a+a_\pi}\operatorname{Id}.
 \end{aligned}                                                       \tag{410}
\]
这里 \(C_X\) 稳定温头的升元以及分次。开轨局部系统限制至连通群时按各单纯组成分别取判据，升轴的 \(-1\) 在指定荷上按同一标量计算。由此 L09 (48) 的双轴互换亦保持全部精细分量。
