# P309　一处球纤维的平方可积性可由有限条射线检验

沿用 [P308](P308-spherical-fibre-actual-operators.md) 的 $K,x,R,t$。以下证明 (308.1) 的 $L_t$ 可由**有限多个线性条件**给出，所需数据是有限个双陪集关系、点质量及特征零球字，不使用残谱分类。这里“有限”指选择了 [N014](N014-integral-empty-Hecke.md) 的 Siegel 常数、紧表和次数格之后的一项数学结论，不声称已有计算所有约化常数的程序。

## 一　同时处理各个尖端方向

先在一个纯内页取 $J$ 为实际有理群。用 N014 的标准极小抛物、极大抛物 $P_i=M_iU_i$、相对简单根集 $\Sigma$、分裂环面 $A_0$ 和余标 $\eta_i$。令

$$
     z_i=\eta_i(\varpi_x^{-1}),\qquad
     a_i=\log_q|\alpha_i(z_i)|_x>0.
$$

乘正整数清格后，各 $z_i$ 平移格模中心在 $A_0(F_x)$ 的赋值格上满秩。中心自由格如未支撑于 $x$，可先按其有理次数取有限指数的共同倍数，在 $x$ 以分裂中心表示，再把差额放入中央次数零的紧商。确按 [N068 §一](N068-outer-determinant-normalization.md)，商去有理点与当前紧开后该次数零部分有限。故能按 N014 的 Siegel 覆盖取有限表 $c$，使每个点有代表

$$
                    z_1^{n_1}\cdots z_s^{n_s}c,\qquad n_i\ge0.
 \tag{309.1}
$$

各坐标的有限负下界已移入 $c$。每页可取不同的 $s,\eta_i,c$。

令 $J_A=M_AU_A$ 表缺去 $A\subset\Sigma$ 的标准抛物，即 $M_A$ 的简单根为 $\Sigma\setminus A$。$A\ne\emptyset$ 时 $z_i,\ i\in A$ 位于该 Levi 的中心。对任意右 $K$ 不变函数 $u$ 和固定 $c$，定义在 $M_A(F_x)$ 上

$$
 v_{A,c}(m)=\delta_{J_A,x}(m)^{-1/2}
                    \int_{U_A(F)\backslash U_A(\mathbb A)}
                               u(n m c)\,dn ,
$$

取商体积一。可在 $x$ 处统一取与 $K_x$ 适配的标准抛物及 Levi。若 $c_x\notin K_x$，按 Iwasawa 写成 $u_x m_x k_x$。把 $m u_xm^{-1}$ 吸收到左幺根积分并去掉 $k_x$，即
$v_{A,c}(m)=\delta_{J_A,x}(m_x)^{1/2}v_{A,c^x}(m m_x)$，其中 $c^x$ 在 $x$ 取幺。特别中心平移按同一规律计算，虽 $v_{A,c}$ 本身未必为原 Levi 球向量。

若 $r u=t(r)u$ 对每个 $r\in R$ 成立，按 [N221 §一](N221-cuspidal-socle-and-residual-rank.md) 的归一常数项计算，$v_{A,c^x}$ 作为 Levi 球向量生成的模由

$$
    R_A(t)=\mathcal H(M_A(F_x),K_{M_A,x})
                          \otimes_{R,t}\mathbf C
$$

作用。这里首个 $R$ 经归一 Satake 限制映入，故该代数有限维。此计算对任意函数成立，幺根商紧且 Hecke 只取有限个右平移。于是每个 $i\in A$ 的中心平移满足同一个首尾系数非零的多项式 $p_{A,i}$，可用它在 $R_A(t)$ 上的特征多项式。若该代数为零则相应常数项全零。幂零根和重复根都保留。

对 (309.1) 取充分大阈值 $B$。若 $\min_{i\in A}n_i\ge B$，$z=\prod_{j\in\Sigma}z_j^{n_j}$，则

$$
               U_A(\mathbb A)
           = U_A(F)\bigl(U_A(\mathbb A)\cap z c Kc^{-1}z^{-1}\bigr).
 \tag{309.2}
$$

这是 N014 (14.8) 的同一证明。所有幺根权至少在一个 $i\in A$ 有正系数，其余相对坐标非负。去掉 $x$ 后强逼近给紧的代表集，$x$ 分量被 $z^{-1}$ 一致收缩，故阈值可对有限 $A,c$ 一次选定，与 $n_j,\ j\notin A$ 无关。由此按 $A=\{i:n_i\ge B\}$ 分片，把其余有限指数和各 $z_i^B$ 吸进 $c'$。$A=\emptyset$ 只给有限表，非空时代表为

$$
    g_{\mathbf n}=\prod_{i\in A} z_i^{n_i}c',\qquad
    f(\mathbf n)=
    \delta_{J_A,x}\left(\prod_{i\in A}z_i^{n_i}\right)^{-1/2}
                                         u(g_{\mathbf n}),
              \qquad n_i\in\mathbf Z_{\ge0}.
$$

(309.2) 使 $f(\mathbf n)=v_{A,c'}(\prod z_i^{n_i})$。故

$$
                          p_{A,i}(T_i)f=0\quad(i\in A),
 \tag{309.3}
$$

其中 $T_i$ 为前移一次。这里只用右 $K$ 不变函数的逐点值。

## 二　群胚测度在多方向及单方向的不等式

有限页的权按各页的 Haar 规范计算。令

$$
  m([g])=\frac{\operatorname{vol}(K)}
                   {|J(F)\cap gKg^{-1}|}
$$

差一固定正常数。因 $\Xi$ 的次数单射，稳定子中没有非平凡周期。对 $g=g_{\mathbf n}$，写 $z=\prod_{i\in A}z_i^{n_i}$。有

$$
              m([g])\ \le C_{A,c'}\,\delta_{J_A,x}(z)^{-1}.
 \tag{309.4}
$$

确由 (309.2) 右端的紧开幺根子群投满体积一的幺根商。它同 $U_A(F)$ 的交的阶等于其体积，而体积是给定 $c'$ 时的初始体积乘 $\delta_{J_A,x}(z)$。该交包含于上式的稳定子。这一步只要求单向不等式，不需同时为多变量建立稳定子的完整渐近式。

反向固定 $i\in A$ 及其余 $n_j$，于是 $g=z_i^n c''$。随 $n$ 趋于无穷，有

$$
            m([g])\asymp_{c''}\delta_{P_i,x}(z_i)^{-n},
 \qquad
            \sup_y\#\{n\ge0:[z_i^n c'']=y\}<\infty .
 \tag{309.5}
$$

第二式由 N014 (14.3) 直接得到，高度为 $n(\deg x)\langle\chi,\eta_i\rangle+O_{c''}(1)$。第一式中，根据 N014 (14.4)，该射线上充分深处 $g$ 的所有最大旗来自 $P_i(F)$。若 $\gamma\in J(F)\cap gKg^{-1}$，左乘 $\gamma$ 置换这些最大旗，因而 $\gamma\in P_i(F)$。模掉 $U_i$ 后，像在

$$
     M_i(F)\cap\operatorname{pr}_{M_i}
                        \big(P_i(\mathbb A)\cap c''K(c'')^{-1}\big),
$$

是固定有限集，因为 $z_i$ 在 $M_i$ 中中央。幺根核的阶按 (309.2) 对单根集合计算，恰是固定正数乘 $\delta_{P_i,x}(z_i)^n$。这证明所需双边界，常数可依赖固定其余坐标。又
$\delta_{P_i,x}(z_i)=\delta_{J_A,x}(z_i)$，因为 $U_A/U_i$ 的所有根在 $z_i$ 上为一。

## 三　只用有限盒的判别

设 $u$ 是共同球本征函数，可以先没有增长假设。对每份非空 $A,c'$ 的 $f$ 分别用 (309.3)。令 $d_i=\deg p_{A,i}$，把 $p_{A,i}$ 的根按模小于一和模不小于一分组，均计重数。用中国剩余定理作 $E_i^{\ge1}\in\mathbf C[T_i]/(p_{A,i})$，令它在后一组为一、前一组为零。则

$$
 \boxed{\quad u\in\mathscr H
   \ \Longleftrightarrow\
   (E_i^{\ge1}(T_i) f)(\mathbf n)=0
   \quad\bigl(i\in A,\;0\le n_j<d_j,\; \text{每份 }A,c'\bigr).\quad}
 \tag{309.6}
$$

确固定其它坐标，(309.5) 与平方可积性使每条 $i$ 向的 $f$ 平方可和。递推初值向量的历次前移趋零，而在特征值模不小于一的一份 Jordan 块中，任何非零向量的前移均不趋零。故相应分量为零。反向由有限盒递推出各 $E_i^{\ge1}f$ 在全部非负格点为零。余下各方向皆为严格收缩的广义根，独立前移的伴随矩阵给

$$
       |f(\mathbf n)|\le C\prod_{i\in A}(1+n_i)^{d_i}\rho_i^{n_i},
                 \qquad 0<\rho_i<1 .
$$

空根组时相应 $f$ 为零。用 (309.4) 及有限片覆盖即可求和。重复代表只使这个上界增大。

在 (308.1) 应用 (309.6)，按 $\lambda$ 定义的 $u_\lambda$ 即使尚未判可积也满足 $r u_\lambda=t(r)u_\lambda$，因球卷积逐行有限，加权伴随由有限和直接检验。因此 (309.6) 只需有限个 $\lambda([e_y])$ 的线性条件，若出现复共轭则对整条方程共轭。所有涉及的点质量都能按 N014 (14.9) 降到同一有限生成集。已有 $W_t$ 的有限表示时即可作有限线性运算。如未预给表示，可将每份点质量依 (14.9) 选一次下降表达，再对每个球代数生成元与每份点质量写出作用后的两种表达，要求在代值 $t$ 后相等。所得线性关系切出 $W_t^\vee$，由有限维性有有限子族已足够。这里未给出自动判定子族已足够的停止条件。
