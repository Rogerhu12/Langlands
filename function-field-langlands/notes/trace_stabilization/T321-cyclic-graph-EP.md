# T321　用矩阵因子把一次自扭改为普通循环分解

设 \(G/E\) 分裂，导群单连，中心连通，\(J\) 为内型。写 \(D=\widehat G,\ K=D_{\rm der}\)，\(Z=Z(K)\)，\(P=G/G_{\rm der}=J/J_{\rm der}\)。允许 \(K\) 有多槽。取局部完整温和头 \(\Phi\)，
\[
 C=C_K(\Phi),\qquad U=C^\circ\ \text{为环面},
 \qquad \nu:W_E\to Z.
\]
设存在 \(s\in K\) 满足 \([s,\Phi]=\nu\)，此式在 Deligne 轴上取平凡字。假设 \({\rm im}\,\nu\) 是非幺循环群或 \(V_4\)，阶素于 \(p\)。以下按几何互反以 \(\nu\) 同时表示 \(P(E)\) 上的字，令 \(y=\nu^{-1}\)，\(\chi=y\circ\delta\)，其中 \(\delta:J\to P\)。置 \(e={\rm ord}(\chi)\)。\(J(E)\to P(E)\) 满，因导群单连。对 \(\Pi\) 满足 \(\chi\Pi\simeq\Pi\)，一次取定实施算子
\[
 T_\Pi\Pi(g)=\chi(g)\Pi(g)T_\Pi,\qquad T_\Pi^e=1 .
 \tag{321.1}
\]
其余分支只用普通限制。若 \(\nu=1\)，下文直接略去矩阵因子，回到普通配对。

## 一　联结群

取 L135 的构造于整个 \(P\)。写
\[
 H=\{(g,r,h_j)\in J\times R\times\prod_j{\rm GL}_{e_j}:
               \det h_j=d_j(\delta g,r)\},\qquad
                 B=J\times R\times\prod_j{\rm GL}_{e_j}.
\]
若像循环，取 \(e_1=e\)，\(R=1\)，\(\eta_1:W_E\to\mu_e\) 为 \(\nu\) 的忠实坐标。把 \(\mu_e\to Z\subset\widehat P\) 延为余标，取其对偶 \(d_1\)。若像为 \(V_4\)，取 \(R=\mathbf G_m,\ e_j=2\) 共三份，\(\eta_j\) 为 \(\nu\) 的三个非平凡坐标，\(\prod_j\eta_j=1\)。把逆标记的两坐标延到 \(\widehat P\)，取对偶 \(d_1^0,d_2^0\)，令 \(d_1=d_1^0r,\ d_2=d_2^0r,\ d_3=r\)。总有
\[
                    \prod_j\eta_j(d_j(t,r))=\nu(t).
 \tag{321.2}
\]
仅需延中央**子群**的坐标，故 \(K\) 多槽或母 \(K\) 有更大中心均无影响。

各取 L133 §1 的一个局部不可约 \({\rm GL}_{e_j}\) 参数，仍记 \(\tau_j\) 及其表示，全部自扭恰为 \(\langle\eta_j\rangle\)。这里每个 \(\eta_j\) 当地满，故只有一份自由轨。按 L133 的深单位选择，野惯性的 \(e_j\) 个特征线两两不同，诱导头不可约，所给表示为超尖。固定 \(R\) 的单位字，令 \(\tau=\boxtimes_j\tau_j\)，以 \(T_j\) 表实际字 \(\eta_j\circ\det\) 的实施算子，按泛线定为一。由泛唯一 \(T_j^{e_j}=1\)。

若 \(H\)-限制中 \(\Pi\boxtimes\mathbf1\boxtimes\tau\) 和 \(\Pi'\boxtimes\mathbf1\boxtimes\tau\) 有公共成分，则 \(\Pi'\simeq \Pi\chi^a\)。确两上件必相差 \(B/H\) 字，见 L134 的有限指数 Clifford 论证。具体地，\(HZ(B)\) 是有限指数开子群，先延 \(Z(B)\) 上中央字之商至 \(B/H\)，再按剩余有限交换群分解交织空间。矩阵槽自扭给幂数组 \((\eta_j^{a_j})\)，\(R\) 字不变在 \(V_4\) 时迫 \(a_1=a_2=a_3\bmod 2\)，循环时只有一个 \(a_1\)。代回 (321.2) 即得。

特别对 \(\chi\)-稳定 \(\Pi\)，整个 \(B/H\) 自扭群是由
\[
                   (\chi,1,(\eta_j\circ\det)_j)
\]
生成的阶 \(e\) 循环群。向 \(H\) 限制时，\(T_\Pi\boxtimes1\boxtimes\bigotimes_j T_j\) 的各个特征值 \(\zeta\in\mu_e\) 恰给一个不可约组成 \(P_{\Pi,\zeta}\)，没有重数。确实施各幂张成全部交换代数，且满字搬运循环置换特征空间。不同稳定 \(\Pi\) 的这些列表互斥。

## 二　Ext 公式

取 \(Y\) 为 \(J\) 的有界有限长复形，和 \(\Pi\) 同一完整幺正中央字，带一份 \(T_Y\) 如 (321.1)。先按上同调作交错和，以下可取普通模。令 \(Y^\natural=Y\boxtimes\mathbf1\boxtimes\tau\)，以 \(Y^\natural_\lambda\) 为乘积 \(T_Y\otimes\bigotimes_jT_j\) 的 \(\lambda\) 特征空间，视为 \(H\) 模。写
\[
 {\mathfrak z}(Y)=\sum_{\lambda\in\mu_e}\lambda[Y^\natural_\lambda],
 \qquad
 Z_\Pi=\sum_{\zeta\in\mu_e}\zeta[P_{\Pi,\zeta}],\qquad
 E_\Pi(Y)=\sum_i(-1)^i{\rm Tr}(F\mapsto T_\Pi F T_Y^{-1}
                           \mid {\rm Ext}_J^i(Y,\Pi)).
\]
所有 Ext 取固定中央字。由 L316 也可先除中央满格，在剩余紧中心上按字取扇。则
\[
                 {\rm EP}_H({\mathfrak z}(Y),Z_\Pi)=e E_\Pi(Y).
 \tag{321.3}
\]
确在 \(H\) 上取 \(Y^\natural\) 到 \(\Pi^\natural\) 的固定中央 Ext。两端中央字在 \(Z(B)\) 完全一致，故此计算等于在 \(HZ(B)\) 固定这份中央字的计算，沿中心指定字唯一延拓即可。由有限指数限制及 Frobenius 伴随，此空间按 \(B/HZ(B)\) 的字 \(\xi\) 分解为
\[
                {\rm Ext}_B^i(Y^\natural,\Pi^\natural\xi).
\]
在每个矩阵槽，固定中心字的超尖是投射，见 L322 §1。因此只留使所有矩阵槽及 \(R\) 字不变的 \(\xi\)，恰为上一节的 \(e\) 个幂，且矩阵槽的 Hom 是实施幂所给的线。对分量零的恒等字，取与右两槽恒等箭头的外积得 \({\rm Ext}_J^i(Y,\Pi)\)。外积断言可用第一槽有限生成投射分解，另两槽在固定中心下均投射。其余分量经在靶端乘实施算子之幂与零分量同构。各份都与 \(F\mapsto T_{\Pi^\natural}F T_{Y^\natural}^{-1}\) 相容，迹遂为 \(e E_\Pi(Y)\)。按两端特征分解计算同一迹即左侧，因第一变量共轭线性。

在实际使用中 \(Y\) 来自 T320 的矩阵项，中央字与输入 \(\alpha\) 一致。确每个中心点给丛叠恒等的自同构，Hecke 对应两端同步作用，Satake 核上作用为一；故其作用若在输入是某标量则在输出仍为该标量。即使只在各次上同调上使用此论证，也已足够作 (321.3)。虚和一律取整数或实数系数。有射影标量时可先统一缩放使 (321.1) 成立。
