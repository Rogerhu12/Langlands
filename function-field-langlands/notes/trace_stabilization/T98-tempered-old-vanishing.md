# T98　有温旧处时，在无根返回中删去可见的局部分量

保持 T89 的严格输入，含最小母的逐个严格普通重数公式；或按 T94 的弱输入，对一批严格来源同时安排下述旧处测试。用 L01、L02 的完整温标号、归一诱导、母共轭搬运相容性。本条无需指定温自交织的扭相位或先证明局部交织关系。符号 $T\subset J^\circ$ 在全域取极大，本文用 $J^\circ=T$；设某个地方 $v$ 的完整地方参数 $\psi_v$ 温。允许 Deligne 非平凡。若一个地方温，全域 Arthur 轴已平凡，在此情形讨论各温地方。

## 1　局部的两个分量群

省略 $v$。令
\[
  C=Z_L(\psi_v),\quad S=C/C^\circ,\qquad
  H= Z_C(T)/Z_{C^\circ}(T)\ \subset S .
\]
$M=Z_L(T)$ 的地方增强群为 $H$，因连通约化群内环面的中央化子连通。在 $C^\circ$ 中补 $T$ 为极大环面 $T'$，令
\[
  M'=Z_L(T'),\quad K=Z_C(T')/T'\triangleleft S,\quad K\subset H .
\]
$S/K=N_C(T')/(N_{C^\circ}(T') Z_C(T'))$ 为普通图商，$H/K$ 是在商群中可以选代表逐点固定 $T$ 的部分。若 $j\in N_C(T)$，记 $s$ 为其在 $S$ 中的像。则 $s\in N_S(H)$。特别 $s\in H$ 当且仅当有 $r\in N_{C^\circ}(T)$ 与 $j$ 在 $T$ 上作用相同。可在 $Z_{C^\circ}(T)$ 内调 $j$ 使它正规化 $T'$，不改 $s$。


取 $M$ 之一件 $\sigma=\sigma_\eta$，$\eta\in\operatorname{Irr}H$ 对母中心平凡，设相应相对 Weyl 元 $j$ 保持 $\sigma$ 至同构。$j$ 在 $i_M^G\sigma$ 上的通常归一交织只定至非零标量，记为 $R(j,\sigma)$。若 $s\notin H$，则
\[
 \sum_\rho(\dim\rho)
       \operatorname{Tr}\bigl(R(j,\sigma)\mid
                      \operatorname{Hom}_G(\pi_\rho,i_M^G\sigma)\bigr)=0 .
                                                                      \tag{98.1}
\]
$\rho$ 遍历分裂荷的 $\operatorname{Irr}S$，$\pi_\rho$ 取给定温包实际标号。若 $s\in H$ 则 $R(j,\sigma)$ 在整个 $i_M^G\sigma$ 上为标量。

## 2　证明


取 $\beta\subset\eta|_K$，以 $M'$ 的平方可积 $\delta_\beta$ 为源。$Z(M')^\circ=T'$，$Z(M')=Z(L)T'$，后者因 $Z(M')/Z(L)$ 是伴随群的相应母中心，连通。故 $\beta$ 的分裂荷自动满足。令 $I_D=i_{M'}^D\delta_\beta$，$D=M,G$，此处对偶群记号兼指物理群。由 L02，
\[
       [I_G:\pi_\rho]=[\rho|_K:\beta]=m_\rho,\qquad
       [I_M:\sigma_\eta]=[\eta|_K:\beta].
\]
凡 $m_\rho>0$ 者，Clifford 理论给
\[
                     \dim\rho=m_\rho\,|S\beta|\,\dim\beta .
\]
因此 (98.1) 左端是在 $I_G$ 中只保留所选一份 $\sigma_\eta$ 归诱时，交织所给的 $\operatorname{End}_G(I_G)$ 元素左乘正规迹的同一正常数倍。

按 Knapp–Stein 维数定理（A. Silberger, Proc. Amer. Math. Soc. 68 (1978), 243–246 及 76 (1979), 169–170；见 [Solleveld §3.4 (3.18)–(3.19)](https://arxiv.org/pdf/2512.18685#page=12)），平方可积母交换代数为实际稳定 Weyl 群模 $\mu$ 零壁群的扭群代数，以归一交织线为基。此处稳定 Weyl 群为
\[
    \{ w\in N_C(T')/Z_C(T') : w\beta=\beta\},
\]
由完整温相容性和保参数至共轭的标准调整得。

其反射纯量核恰为 $W_0=W(C^\circ,T')$，可不借用 $\mu$ 的精细公式。确每根反射 $s_\alpha\in W_0$ 落在母 $D_\alpha=Z_L((\ker\alpha)^\circ)$ 内。$C\cap D_\alpha$ 的分量群为 $K$，因为保 $\ker\alpha$ 各点的正交变换只有恒等或 $s_\alpha$，后者由 $C^\circ\cap D_\alpha$ 给出。L02 在秩一母给 $I_{D_\alpha}$ 不可约，故该反射交织为标量，再由归诱传递性在 $I_G$ 上为标量。另一方面
\[
      \dim\operatorname{End}_G(I_G)
           =\sum_\rho m_\rho^2=[S_\beta:K]
\]
由有限指数 Frobenius 互反和 $K\triangleleft S$。故核不能再扩大，归一交织基的指标群为 $S_\beta/K$。同样在 $M$ 中得到 $H_\beta/K$，该子代数在归诱后支撑于此子群。

现在把 $j$ 作用搬到 $I_G$。若 $j\sigma\simeq\sigma$，则 $s\eta=\eta$，从而 $s\beta$ 在 $H\beta$ 内。相应地用 $M$ 中一个正规化 $T'$ 的元校准 $j$，可令其稳定 $\delta_\beta$，并保持 $sH$ 陪集。由抛诱传递性和归一交织的乘积公式，这个 $M'$ 级交织等于在 $M$ 内的换旗和搬运、接着在 $G$ 中以 $i_{M'}^M\delta_\beta$ 为源的交织，差非零标量。

这里无需选定所有归一标量。对平方可积母用在幺正轴正则可逆的归一交织，依根分解相乘。取 $M'$ 在 $M$ 内的旗，以及 $M$ 在 $G$ 内的旗。先只变 $M$ 外旗，得标准积分对 $I_M$ 的自然变换，公共标量可取全部外根的平方可积母归一因子。其在 $I_M$ 每份直和项上仍正则可逆，因为两个方向互逆且与母内直和投影交换，正则性可由分级外根交织先按 $M'$ 取到，再限制于 $M$ 的参数子空间。只变 $M$ 内旗则是母内换旗的归诱。复合后在 $\sigma$ 的等型上，母的搬运是一份非零 $\sigma$ 同构与某个可逆重数矩阵的张量。乘以母交换代数的矩阵单位，可抽出任意单份 $R(j,\sigma)$，在其余份上置零。

所得元素支撑于 $(sH\cap S_\beta)/K$，若 $s\notin H$ 则无单位项，扭群代数的左乘正规迹为零，证得 (98.1)。若 $s\in H$，最初即可取校准的 $j$ 在 $C^\circ$ 内，再由 $Z_{C^\circ}(T)$ 搬到正规化 $T'$，不改 $T$ 上的作用。于是平方可积交织为标量，上述复合矩阵在任一等型的不可约直和份上也只能为标量，结论得证。


## 3　全域删去

固定一个旧处集合，各处同时把 T90 的方程按上述 $\dim\rho$ 正权加总。在每个地方只要 $s\notin H$，预测端按 $\sum_\rho\dim\rho\operatorname{Tr}\rho(s)=0$ 消失，因环境中心在 $H$ 中。实际端取极小母各同构类的直和，不被搬到自身者迹为零，固定者取 (98.1) 得零。此处全域交织在指定的有限多个地方分离为地方交织与其余部分的张量至标量，后者含母重数空间搬运。这由一般参数时的 Euler 分解延拓得到，取幺正点前先将这有限多个地方换成正则可逆归一；故无须规定剩余部分在各处的归一。

对 $q\in Q$，某一提升映到 $H$ 等价于所有提升映到 $H$，因 $U/T\to H$。于是只余
\[
       Q_{\rm inv}=\{q\in Q:\text{每个选定地方的 }
             q|_T\text{ 可由 }N_{C_v^\circ}(T)\text{ 实现}\}.
\]
若 $Q_{\rm inv}$ 在 $\mathfrak t$ 上无椭圆元，则每个实际普通 $\pi$ 的离散重数皆零。正权只覆盖给定温包，但其余 $\pi$ 在未插交织的最小母归诱和预测系数中都为零，故方程同样给零。弱式只要允许整个弱批用相同的正权就有同样结论。每个地方实际可取所有具备共同局部分量群的温包并合的正权，重叠时温包相等。

