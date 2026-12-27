# S017　任意图和任意特征下的伴随搬运字方向

本条从局部环面的 Tate–Nakayama 配对直接算频率，将原 L188 的方向用于带图的 \(H\) 及 \(B_\nu\)。底域 \(k_0\) 是非阿基米德局部函数域。选几何 Frobenius 的互反，标准 Tate–Nakayama 用局部基本类的杯积。刚性转移用 [Dillery，公式 (18) 及命题 7.12](https://arxiv.org/pdf/2008.04472#page=74) 的逆配对约定。局部有序行以这个因子作转移，高端增强相应使用对偶迹。本文证明因子公式；将它用于谱行的步骤只要求相应的正则处有序转移。

## 一　两个环面连接的符号

设 \(1\to T\to V\xrightarrow{q}Q\to1\) 是环面正合列，\(Q\) 诱导。取
\[
    a\in Q(k_0),\qquad t\in\widehat T^{\Gamma_{k_0}}.
\]
设 \(\partial a\) 由 \(v^{-1}\sigma v\) 给出，\(q(v)=a\)。对偶连接 \(\partial^\vee t\) 用同一次序，取 \(\widehat V\) 中的提升。则
\[
                 \langle\partial a,t\rangle_{\rm TN}
                     =(\partial^\vee t)_{\rm geom}(a).            \tag{77}
\]
这可由复环面上同调配对得到。为固定符号并免去互反方向的混淆，直接验证。

若 \(Q\) 是若干诱导因子的积，可逐因子处理。对 \(Q=\operatorname{Res}_{k_1/k_0}\mathbf G_m\)，沿 \(k_1\) 上所选的一个 \(\mathbf G_m\) 嵌入作拉回。原来的 \(a\) 是所选分量上 \(a_1\in k_1^\times\) 的环面范数，连接与余限制相容，左端通过 Tate–Nakayama 中的余限制与限制相伴，右端通过 Shapiro 与局部互反的范数相容。于是归到 \(Q=\mathbf G_m\)。

令 \(L/k_0\) 为有限 Galois 拆域。选一份 \(X_*(V)\) 中抬起 \(1\in\mathbf Z\) 的余标，用它和共轭给出从范数列
\[
  1\to T_L^1\to\operatorname{Res}_{L/k_0}\mathbf G_m
         \xrightarrow{\operatorname{Nm}}\mathbf G_m\to1
\]
到原列的态射，右端为恒等。按自然性只需证范数列。其对偶连接从 \((\widehat T_L^1)^\Gamma\) 到 \(\operatorname{Hom}(\operatorname{Gal}(L/k_0),k^\times)\) 是同构，因为正则置换环面的不动点恰为对角乘法群且一次上同调消失（此处取有限拆群）。按所给字的核域 \(L'/k_0\) 作相对范数，得到到 \(L'\) 的范数列的态射；对偶连接就是膨胀。故只需对循环 \(L/k_0\) 作计算。

设循环群阶为 \(n\)，生成元为 \(\tau\)。取 \(x\in k_0^\times\) 对应于**算术**互反的 \(\tau\)。按 [局部基本类与 Artin 映射的约定](https://jmilne.org/math/CourseNotes/CFT.pdf#page=110)，二周期分解下局部基本类由 \(x\) 表示，即不变量为 \(1/n\)。在增广理想 \(I=X_*(T_L^1)\) 中令 \(e_i=[\tau^i]\) 为环境置换格的基。则 \(\partial x\) 的 Tate–Nakayama 原像是 \(e_1-e_0\) 在 \(I/(\tau-1)I\) 中的类。确二周期分解用微分 \(\tau-1,\sum\tau^i\)，增广列中 \(1\) 从次数 \(-2\) 到 \(-1\) 的连接是 \(e_1-e_0\)，再杯乘基本类即为从零到一次的连接。这里没有额外符号，因为基本类次数为二。局部配对的评价约定见 [Dillery，备注 6.5](https://arxiv.org/pdf/2008.04472#page=53)。

若 \(t\) 的提升为 \((t_i)_i\)，设 \(\partial^\vee t(\tau)=\zeta\)，则 \(t_{i-1}/t_i=\zeta\)。故左端等于 \(t_1/t_0=\zeta^{-1}\)，右端几何互反在 \(x\) 上也为 \(\zeta^{-1}\)。\(x\) 生成范数商，(77) 成立。此计算不要求 \(n\) 素于底特征。

## 二　正则轨的差

取 S006 的 \(S,B,H,J\)，取一份 \(H\) 的完整头及 \(B\) 端的相应提升。给定 S013 的地方精细元 \(s\in K\)，具有交换差
\[
     c_s(\gamma)=s\psi_B(\gamma)s^{-1}\psi_B(\gamma)^{-1}\in E,
        \qquad \nu_s=[c_s]\ \text{经 }\widehat Q
                                    \text{ 及几何互反所得}.
\]
按 (66) 的地方判据，\(\nu_s\) 在 \(q_D D(k_0)\) 平凡。取精细内窥资料时，在 \(s\) 后补一份中心元使其投影在 \(\widehat H\) 中与参数严格交换。设 \(\delta\in H(k_0)\) 强正则，且与给定低端元 \(\gamma_1\) 相配。对 \(g\in B(k_0)\)，有
\[
  \frac{\Delta(\gamma_1,g\delta g^{-1})}
       {\Delta(\gamma_1,\delta)}
                   =\nu_s(q_B g)^{-1}.                           \tag{78}
\]

**证明。** 取 \(I_H=C_H(\delta)\) 及同一根方向的 \(I_S\subset I_H,\ I_B\subset B\)，均在 \(J\) 内，\(I_B\) 中央化 \(\delta\)。有光滑正合列
\[
                   1\to I_S\to I_B\to Q\to1 .
\]
选 \(v\in I_B(k_0^s)\) 提升 \(a=q_Bg\)，故 \(u=g v^{-1}\in S(k_0^s)\)。它把 \(\delta\) 搬到 \(g\delta g^{-1}\)，且
\[
             u^{-1}\sigma u=v\,\sigma(v)^{-1},
\]
所以新增的稳定轨差为 \(-\partial a\) 经 \(I_S\to I_H\) 的像。这个证明不从伴随群沿有限非光滑中心开根，全部搬运者定义在可分闭包上。

精细元在 \(\widehat I_H\) 中的坐标限制到 \(\widehat I_S\) 给 \(t\)，其在 \(\widehat I_B\) 的提升可用 \(s\) 的导盖坐标。补上的中心元投到 \(\widehat I_S\) 为一。此时
\[
                         \partial^\vee t=[c_s]^{-1}.
\]
确沿配对 Cartan 的 Weil 作用由参数的 Weil 陪集代表给出，代表可差一份对偶内窥群的单位部。它在导盖中的相应提升中央化 \(s\)，因为交换差在连通部分代数地取值于有限中心。故对提升的 Galois 差是
\(\psi_B(\sigma)s\psi_B(\sigma)^{-1}s^{-1}=c_s(\sigma)^{-1}\)。
在同一个 Cartan 中换代表只改余边界。

两对相配元素的低端相同，故刚性转移 (18) 中只剩所增轨差的逆配对。这一差属于普通 \(H^1(I_H)\)，由 [Dillery，推论 7.11](https://arxiv.org/pdf/2008.04472#page=72) 的函子性化为
\[
          \langle-\partial a,t\rangle_{\rm TN}^{-1}
               =\langle\partial a,t\rangle_{\rm TN}
               =\nu_s(a)^{-1}.
\]
得 (78)。若本来不相关，二者同属一个稳定类，故两因子均零。Whittaker 正规化及相同内荷不改变比值。

## 三　对实际普通有序行的含义

假定 \(X_s\) 是按上述刚性因子在强正则点满足低稳定行转移的普通虚特征标。按 \(f^g(x)=f(g^{-1}xg)\)，(78) 给
\[
                         X_s(f^g)=\nu_s(q_Bg)^{-1}X_s(f).         \tag{79}
\]
对正则支撑直接逐项适用。若在任意测试上需要此式，可用 [P004](P004-character-integrability.md) 的普通特征标正则检测结论，或用已经在所有相配测试上成立的谱转移。此时 (79) 与真实 \(M_\nu^B\) 的方向相同，故 S010 中选择 \(g_\chi\) 满足 \(\lambda(q_Bg_\chi)^{-1}=\chi(\lambda)\) 后，作用于 \(f^{g_\chi^{-1}}\) 的系数为 \(\chi(\nu_s)^{-1}\)。与 (52) 的 \(\chi(\nu)\) 相乘求和正好选取 \(\nu_s=\nu\)。

本条只证明了方向及比值。若有序谱转移本身尚未建立，(79) 作为谱恒等式仍以此为前提。
