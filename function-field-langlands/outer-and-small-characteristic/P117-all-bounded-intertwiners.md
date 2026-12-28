# P117　好素数、任意中心的分裂有界头件数和实际交织代数

取 [P116](P116-split-all-centres-inner-elliptic.md) 的范围，本篇取实际群 $G$ 分裂，$\lambda$ 为有界半单 Weil 标记，允许任意野惯性。置

$$
 \begin{gathered}
 D=\widehat G,\quad C=C_D(\lambda),\quad U\subset B_C\subset C^\circ
                       \text{ 为极大环面与 Borel 对},\\
 \widehat M=C_D(U),\qquad
 S=C/(C^\circ Z(D)),\qquad A=C_C(U)/Z(\widehat M),\qquad
 R=N_C(U,B_C)/C_C(U).
 \end{gathered}
$$

有 $1\to A\to S\to R\to1$。所有不可约表用特征零系数。

**命题。** 记 $\Pi(\lambda)$ 为全体实际成员。存在双射 $\pi\mapsto b_\pi$ 至 ${\rm Irr}\,S$，使

$$
 \begin{split}
   L_{G,\lambda}:=i_M^G L_{M,\lambda}
      &=\sum_{\pi\in\Pi(\lambda)}\dim(b_\pi)\Theta_\pi,\\
   \#\Pi(\lambda)&=\# {\rm Irr}\,S,\qquad
               \sum_\pi \dim(b_\pi)^2=|S|.                         \tag{117.1}
 \end{split}
$$

按指定泛资料，唯一泛件对应平凡表，其泛维数为一。各头的 $L$ 对全部测试稳定。此处的双射还未要求逐向转移。

## 1　最小母和相对群

由 [P116 §四](P116-split-all-centres-inner-elliptic.md)，每份实际超尖母必须参数椭圆，因而可按 $C^\circ$ 共轭对应至 $M$。反向 $Z(\widehat M)^\circ=U$，因它含 $U$ 且落在 $C$ 中。又 $Z(\widehat M)=U Z(D)$，因为在伴随商里 Levi 中心连通，任一中央化母的伴随元的提升亦中央化母，由根值判定。故在 $M$ 中椭圆，母表可按

$$
              \sigma_\rho[j_\rho]=\rho*g,\qquad
                         \rho\in{\rm Irr}\, A
$$

标号，$g$ 是指定泛件，采用原 R219 的输入表方向。若以原 R375 出发方向读，则把这里的 $\rho$ 全部换为对偶。真实母表有共同的完整中心字 $\chi$，确用 P116 §三 的同一份上方标记，其全部母件中央字相同，整限制覆盖下方。中央字幺正，故所有 $\sigma_\rho$ 幺正。于是所有成员皆为某个 $I_\rho=i_M^G\sigma_\rho$ 的组成。不同抛物的幺正诱导同构。

由原 R220 的群论，参数相对稳定群为

$$
         W_\lambda=N_C(U)/C_C(U)=W(C^\circ,U)\rtimes R,
          \qquad S=N_C(U,B_C)/(U Z(D)).
$$

确每个分量皆保某份已选 Borel 对至 $C^\circ$ 共轭，固定其正系的连通部为 $U$。给 $r\in R$ 取保持母正系的环境 Weyl 代表及其 Tits 升 $n_r$。其作用保持母钉扎，不用假设物理中心光滑。对母简单根 $i$ 及像 $j$，由长度加一有 $n_w n_i=n_j n_w$，先在导单连盖中用本原协根检验根向量比例必为一，再投下。故
$d_{r,t}=n_r n_t n_{rt}^{-1}\in Z(M)(\mathcal O_k)$。
对偶相同。

## 2　乘子及维数

在 $S$ 取截面 $a_r$，记 $k_{r,t}=a_ra_t a_{rt}^{-1}\in A$。对 $\rho$ 的稳定群 $R_\rho$ 取空间上的幺正实施者 $D_r$ 实现 $a_r$ 共轭，记

$$
                D_rD_t=c_\rho(r,t)\rho(k_{r,t})D_{rt}.
$$

由原 R219 的有限腿计算，$r$ 真搬运 $\sigma_\rho$ 至 $\sigma_{{}^{a_r}\rho}$，次数相同。在 $R_\rho$ 内可取普通实施者 $U_r$ 满足 $U_r U_t=c_\rho(r,t)U_{rt}$。具体说取中性对偶母表 $V$ 含全部 $\rho$，再对有限钉扎作用作诱导。在 $V$ 的 $\rho$ 等型 $\rho\otimes E_\rho$ 上，$a_r$ 的作用为 $D_r\otimes B_r$，其中 $B_r B_t=c_\rho(r,t)^{-1}B_{rt}$。[P111 §二](P111-neutral-Levi-equivariance.md) (111.3) 的证明并未用 $A$ 交换性。把它用于整个矩阵代数 ${\rm End}(E_\rho)$，知相应普通上同调上的实施者为 $U_r\otimes B_r$。泛母线上保向量的实施者给真复合，故 $U_r$ 取上述乘子。这一论证允许相对移位。

由 [P105 §一](P105-twisted-vanishing-without-minimality.md)，所有特征下零墙恰来自 $C^\circ$ 的根，实反射必保持母表。故实际稳定群为 $W(C^\circ,U)\rtimes R_\rho$，由同处维数定理
$\dim{\rm End}\,I_\rho=|R_\rho|$。不同 $R$ 轨给互不相交的普通表，由超尖支撑唯一性。

在零墙正室内取 $P$，所有 $rP$ 均在这同一正室内。原 R221 §一 的正实归一化只用非零墙的正反积分与幺性，适用于这些室，亦见 [P112](P112-abelian-operator-model.md)。组合 $U_r f(n_r^{-1}\,\cdot\,)$ 与从 $rP$ 回 $P$ 的正实归一算子，得自交织子 $J_{r,\rho}$，相乘为

$$
          J_{r,\rho}J_{t,\rho}
                      =c_\rho(r,t)\chi(d_{r,t})^{-1}J_{rt,\rho}.
$$

在 $\rho=1$ 的归诱泛线上它有非零值 $b_r$，故
$b_rb_t/b_{rt}=\chi(d_{r,t})^{-1}$。对每个 $\rho$ 同时改用 $b_r^{-1}J_{r,\rho}$。由原 R221 §二 在各 Bruhat 双胞腔内部取支撑之检验，这些算子线性无关，合维数得

$$
                {\rm End}\,I_\rho\simeq\mathbf C^{c_\rho}[R_\rho].
$$

其重数空间 $E_\pi={\rm Hom}_G(\pi,I_\rho)$ 正好跑遍此扭群代数的简单左模。

## 3　Clifford 计算

取 $S_\rho$ 为 $R_\rho$ 的逆像。逐轨各选一个 $\rho$，置

$$
       b_\pi={\rm Ind}_{S_\rho}^{S}
             \big((k a_r\mapsto\rho(k)D_r)\otimes E_\pi^\vee\big).
$$

两个乘子相消。由 Clifford 理论正好给全部不可约各一次，维数为
$[R:R_\rho]\dim\rho\dim E_\pi$。它也是 $L_{M,\lambda}$ 归诱中 $\pi$ 的系数，由 P116 的母维数行即得。故有 (117.1)，泛归一由 $b_r$ 的定义成立。全测试稳定性直接用原 R222 §二 的常数项轨公式，按匹配环面正负外根的幺根坐标计算，不含底特征分母。

本篇使用了原 R219–221 的形式部分，所需原 T219–220 的地方输入已由 P115–116 代替。尚未使用有 Deligne 轴的精确数或任一实际真内型的非椭圆结论。
