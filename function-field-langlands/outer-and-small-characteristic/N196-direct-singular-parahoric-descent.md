# N196　奇异 Frobenius 处的直接降球证明

为核对 [P218](P218-parahoric-generic-descent.md)，给一个独立的局部证明。它不需要先把主系的所有层向量与 Jacquet 模对齐，也不需要在实际尖格上构造 $\mathfrak n_1$ 投影。核心是一个在特征零就有的单向支撑条件。只把这个条件对应的**整算子等式**带到任意别的格。下文沿通常的右平移表示约定。与 [Whitmore §5](https://arxiv.org/pdf/2205.05062#page=40) 的用途相同。

## 一　局部引理

设 $G$ 在 $k$ 分裂，剩余基数 $Q$，$r\ne p$ 为素数，$Q\equiv1\bmod r,\ r>|W|$。系数取有限 $r$ 进扩张的整数环 $\mathcal O$，剩余域 $\mathfrak k$。取 $B=T U\subset P=L N$，$I\subset\mathfrak p\subset K$ 分别为 Iwahori、$P$ 的抛物层和超特殊层。令 $\chi$ 为 $T(k)$ 的整单位值字，其在 $T(\mathcal O_k)$ 上限制经 $L(\mathbf F_Q)$ 上一个 $r$ 幂阶字，拉回 $\mathfrak p$ 记为 $\eta$。令 $\bar s$ 由 $\overline{\chi(\lambda(\varpi))}$ 给出。假设

$$
                         W_{\bar s}\subset W_L.                    \tag{196.1}
$$

归一主系 $i_B^G\chi$ 中取 $f$ 支撑于 $B(k)\mathfrak p$，$f(1)=1$，在右 $\mathfrak p$ 按 $\eta$ 作用。它存在，因为两种定义在 $B(k)\cap\mathfrak p$ 一致。设它在任意一个该主系的整实现中给出本原向量 $v$，即取整倍数后约化非零。整实现指特征零表示的一份嵌入，其目标有 $G(k)$ 稳定的函数格，只要求 $v$ 在格内且约化非零。则对任意一组右陪集代表有

$$
                         \sum_{x\in K/\mathfrak p}x\bar v\ne0.
                                                                    \tag{196.2}
$$

这里在模 $r$ 的 $\mathfrak p$ 不动向量上求和。该结论不要求所选整格与紧模型的自然格同构。

## 二　从特征零携带的等式

对 $B$ 的任一反优势余字 $\lambda$，取 $t=t_\lambda=\lambda(\varpi)$。即 $\langle\alpha,\lambda\rangle\le0$ 对正根成立。写

$$
      U_{\lambda,\eta}v
        =\sum_{a\in\mathfrak p/(\mathfrak p\cap t\mathfrak p t^{-1})}
                             \eta(a)^{-1}\,a t v .                 \tag{196.3}
$$

在交群上 $\eta(h)=\eta(t^{-1}ht)$。确幺根方向均平凡，Levi 部由交换商的整点决定，在 $t$ 下共轭不变。可用两种次序的抛物层分解检查，$t$ 保持正反幺根，且保持 Levi。故对 $\eta$ 向量该和与代表无关，输出仍为 $\eta$ 向量。

关键是

$$
 B(k)\mathfrak p\,t^{-1}\mathfrak p\subset B(k)\mathfrak p.
$$

确 $\mathfrak p=(\mathfrak p\cap P(k))\bar N_1$，其中 $\bar N_1$ 为反根群的第一同余层，${\rm Ad}(t)\bar N_1\subset\bar N_1$。又 $P(k)\mathfrak p=B(k)\mathfrak p$，由 $L$ 中 Iwasawa 分解。故 $U_{\lambda,\eta}f=c_\lambda f$。这条线是一维，因支撑和右字已定。从 $1$ 处取值即知 $c_\lambda\in\mathcal O$。式 (196.3) 为有限和，所以在任何本原实现上均有

$$
          [\mathfrak p t_\lambda\mathfrak p]\bar v
                       =\bar c_\lambda\bar v .
$$

左端按每个右陪集一次，因 $\bar\eta=1$。下一节只在计算 $\bar c_\lambda$ 时回到自然模型。

## 三　求值及全旗平均

按 Iwahori–Matsumoto 关系，剩余系数下 $I$ 的双陪集算子按

$$
                  \mathfrak k[X_*(T)]\rtimes W
$$

相乘，因为每个单反射的二次关系为 $T_s^2=(Q-1)T_s+Q=1$。这也可从秩一根群的 $Q$ 个陪集及长度相加时的根坐标乘积得到。$I$ 的体积归一为一。记 $e_L=|W_L|^{-1}\sum_{w\in W_L}w$。对任一 $\mathfrak p$ 不动向量，在该代数中

$$
 [\mathfrak p t_\lambda\mathfrak p]
   =\frac{1}{|W_L|}\sum_{x\in W_L t_\lambda W_L}x
   =\left(\sum_{\mu\in W_L\lambda} t_\mu\right)e_L.              \tag{196.4}
$$

第一步按 $I$ 双陪集分解，每个 $\mathfrak p$ 右商有 $\sum_{w\in W_L}Q^{\ell(w)}\equiv |W_L|$ 个 $I$ 右商。第二步只取不同的余字。

在自然模型的约化中，$\chi$ 已未歧。取 $f_I$ 支撑在 $B(k)I$ 且 $f_I(1)=1$。对反优势余字，由第二节同一支撑论证及在 $1$ 处求值，

$$
       t_\lambda f_I=\tilde s^\lambda f_I,\qquad
       \tilde s^\lambda=\overline{\delta_B(t_\lambda)^{1/2}
                                                  \chi(t_\lambda)}.
$$

确在 $I/(I\cap tIt^{-1})$ 可取反幺根的代表，只有单位项使 $a t\in B(k)I$。反优势余字生成整个格，此式对所有余字成立。这里记 $t_\lambda$ 在 $I$ 层表示相应双陪集算子。变换 $\bar s\mapsto\tilde s$ 是乘上 $(2\rho)(\overline{Q^{1/2}}^{\,-1})$，在对偶中心，因为 $\overline{Q^{1/2}}=\pm1$。因而 (196.1) 同样适用于 $\tilde s$。

在该约化模型中，$\bar f=|W_L|e_L f_I$。确 $\mathfrak p/I$ 的陪集和有相同支撑和右不动性，在 $1$ 处只有单位陪集给一。故 (196.4) 给

$$
                   \bar c_\lambda=\sum_{\mu\in W_L\lambda}
                                                        \tilde s^\mu.
$$

这些**相同**的标量已经作用在 $\bar v$ 上。它们恢复所有 $W_L$ 轨和。确任一余字先经 $W_L$ 搬到 $L$ 反优势，再加一个足大倍数的、在 $L$ 中央且对外根严格反优势的整余字。后者的平移已知，作用可逆，可以除回。故 $\bar v$ 在交换代数 $\mathfrak k[X_*(T)]^{W_L}$ 上的特征为 $[\tilde s]$。

在代数闭剩余域上按平移群的广义权分解。只须对 $\bar v$ 生成的 $I$ 层子模分解，该模有限维，因为格代数在不变环上有限，且 $W$ 有限。向量 $\bar v$ 的权都在 $W_L\tilde s$。若 $w\notin W_L$，则 $wW_L\tilde s$ 与 $W_L\tilde s$ 不交，由 (196.1) 即得。故

$$
   \sum_{x\in K/\mathfrak p}x\bar v
          =\frac{1}{|W_L|}\sum_{w\in W}w\bar v
          =\sum_{w\in W/W_L}w\bar v
$$

投回原权集正是 $\bar v\ne0$。得到 (196.2)。没有对由残余参数所见的全部局部不可约假设球性。

## 四　回到固定的旧尖点层

以本引理替换 P218 §§二三 的新处步骤，还可以去掉那里对变动层尖点格的群环自由性要求。取 P218 的 $b,b',S,r,w$。沿无穷子列固定旧处逐个泛表示 $\pi_S$ 和层 $U_S$，如该稿第二节。中心只用固定的自由次数格 $\Xi$，再取规定全中心字。实际尖点实现的有限层和所需的局部 Hecke 简单模都可以取在代数数上。由 N040 在 $w$ 的主系结论，取第一节的向量，选旧处层向量和其它各处球层向量，把所得尖函数乘一个标量使它在全部陪集取整且有单位值。各次 $r$ 允许不同标量。中心有限阶，且原尖函数在周期商支撑有限，故可以做到。

将此函数逐点约化，再作 (196.2)，得一个非零函数 $h_r$，在 **$S$ 外全部球层**，包括 $w$。它仍然尖，因紧开右平移与常数项相容；每个幺根商上的积分可归一为体积一，有限平均只需除以 $p$ 的幂。具体地，局部幺群是递增的紧 pro-$p$ 子群之并，取足大一份全域紧开 pro-$p$ 子群，使其在幺根自守商上传递，存在性由商紧及有限个局部点需要放大得到。其 Haar 推前就是商的概率测度。每个指定常数项因此可在 $\mathbf Z[1/p]$ 上计算。此处只要求**约化后的和**球不变，未把同一陪集和在特征零当作 $K$ 平均。

固定旧层 $U=U_S K^S$。P001 §二、P005 §一 的 Siegel 截断在域 $\mathfrak k$ 上仍给同一有限支撑集 $X\subset G(F)\Xi\backslash G(\mathbb A)/U$。确在每个过高的单根处，幺根商已有一份位于右层共轭内的代表集，函数在整条幺根轨道恒定，概率积分就是该值。因此 $X$ 不依赖 $w,r$。在 $X$ 以外延零，常数项、中央字均为固定的代数数线性方程。全部方程的行空间有限维，选一组有限基即可用于特征零；其每一行的相同方程在剩余域仍由 $h_r$ 满足。

现在在固定旧层选 P218 §二 的 $D$ 及区分有限旧球表的有限个外部球算子。它们的支撑地方可避开 $w$，因为 $r\mid Q_w-1$ 且 $r$ 无界。由实际向量的特征方程、变形的整同余及新处求和，$h_r$ 满足

$$
 D h_r=h_r,\qquad T_jh_r=\overline{b(T_j)}h_r .
$$

将这组方程也加入 $X$ 上的有限矩阵。若在特征零没有共同非零解，必有一个最大列秩子式非零，除有限个剩余素数外仍非零，矛盾。故在特征零确有一份 $S$ 外球层的旧尖点表示，球系为 $b$ 且在 $S$ 为 $\pi_S$。P218 的泛存在回传成立。此论证没有将模 $r$ 的标签当作某个严格头。

**可用的推广。** 固定旧处有限表、固定有限个检验算子的目标值为代数数时，第四节只要这些算子的逐次同余即可。若有限多个新处同时满足局部假设，则在张量主系中各取第一节的向量。模 $r$ 后，不同处平移代数交换，取原权集投影逐处撤去求和，仍非零。只要新处最终避开每个固定有限集，所需的旧层支撑和最大秩子式完全相同。局部正则性和剩余不可约性均未用到。
