# P135　任意准分裂群的带字同余投影与半线性实施者

令 $k=\mathbf F_q((\varpi))$，$L/k$ 循环可分，生成元 $\theta$，也允许 $L=k$。群 $G/k$ 准分裂，中心 $D$ 为诱导环面。包含 [P101](P101-induced-centres-all-graphs.md) 的所有模板和 Levi。给定有理 $B=TN$、$B^-=TN^-$ 及钉扎。下文的 $\theta$ 作用按整个 $k$ 形式定义，在绝对根上可有图置换。记 $V$ 为有限长容许光滑 $G(L)$ 表示，$A\pi(g)=\pi(\theta g)A$。固定导子 $\mathcal O_k$ 的 $\psi$，非退化字取

$$
  \Psi(n)=\psi(\operatorname{Tr}_{L/k}l(n)),\qquad
        l=\text{绝对正简单坐标和},\qquad Q=V_{N(L),\Psi}.
$$

$l$ 同时表示在 Lie 代数上仅取这些坐标的 $k$ 线性型。记 $w_A=\operatorname{tr}(A\mid Q)$。

**命题。** 存在固定 $\theta$ 稳定的加性格 $\Lambda\subset\mathfrak g(L)$、$k$ 解析坐标 $z$ 及 $N(L)$ 的紧开子群 $J_0$。令

$$
 K_m=z(\varpi^m\Lambda),\qquad
 \xi_m(z(\varpi^m X))=\psi(\operatorname{Tr}_{L/k}l(X)),
          \quad U_m=N(L)\cap K_m .
$$

则 $m$ 充分大时 $K_m$ 为群、$\xi_m$ 为字、$U_m\triangleleft J_0$，且

$$
 \boxed{\quad
       \operatorname{tr}(\pi(e_{K_m,\xi_m})A)
          =\#(J_0/U_m)^\theta\; w_A .
       \quad}                                                       \tag{135.1}
$$

其中投影用乘逆字的概率平均。格和子群不依赖表示，充分大门槛可依赖表示及实施者。该式免去对野外图直接计算各个有限商固定点。后文只与平凡字归一整主系比较同一因子。

## 1　外图坐标与格

每个正绝对根轨在 $\mathfrak n$ 中给一份由其定义域限制标量的一维线。可在轨稳定子上用 Hilbert 90 选基，简单根用钉扎基。存在 $k$ 定义的 $T$ 等变同构

$$
                       N\simeq\mathfrak n
$$

微分恒等，群律在高度 $h$ 的坐标上是加法加低高度多项式。确 $T$ 为乘法型，在 $k[N]$ 中可取增广理想模其平方的 $T$ 等变线性提升。绝对分裂后，按所有简单值同为 $t$ 的缩放取正权分次，普通有序 Chevalley 坐标已给正分次多项式环，所提坐标按高度三角且有恒等线性项。故回到 $k$ 上也是同构。简单坐标就是原坐标。这个证明连非约相对根、剩余特征二都适用。负幺根同理。取 $N,T,N^-$ 乘积作 $z$，环面用幺元附近任意微分恒等的 $k$ 坐标。

$T_{\rm ad}$ 的简单根坐标给诱导环面，$T\to T_{\rm ad}$ 有 $k$ 定义的群截面，由两份置换格间的扩张分裂，见 P101 §2。于是各 $L$ 简单轨 $i$ 给独立 $L_i^\times$ 坐标，$L_i/L$ 为其有限可分定义域，简单层为 $\bigoplus_i L_i$，字的线性配对为 $\sum_i\operatorname{Tr}_{L_i/k}(y_i)$。所有这些域容许任意野分歧。取 $a_m\in T(k)$ 为各绝对简单值 $\varpi^m$ 的截面像。

取按正负根轨和环面分解的 $\theta$ 稳定格 $\Lambda^0$，各根线取定义域整数格。以下用 $\Lambda=\varpi^{-a}\Lambda^0$，其中 $a$ 是一次选定的足够大常数。选 $\theta$ 稳定的小紧开群 $J\subset N(L)$，使 $\operatorname{Ad}(J)$ 保持 $\Lambda^0$。对固定 $a$ 及足够大 $m$，由乘法和逆元图的线性项，$K_m,\xi_m$ 为群和字，$J$ 正规化 $K_m$，对字的作用只读 $\operatorname{Ad}$。取

$$
 J_0=\{u\in J:\psi(\operatorname{Tr}_{L/k}l((\operatorname{Ad}(u)-1)X))=1
                                     \quad(\forall X\in\Lambda)\}.
$$

这是 $\theta$ 稳定的紧开群，最终含 $U_m$。因 $N$ 在简单层共轭作用平凡，测试 $X$ 只须取在 $\Lambda\cap\mathfrak b^-$ 内。

## 2　从投影支撑推出有限生成式

用特殊点全稳定子的 Cartan 分解写生成元的全部搬运为
$\pi(h a_\lambda)w$，其中 $h$ 在固定紧集，$w$ 有限多个，$a_\lambda$ 的简单值为每个 $L_i$ 的素元的非负整数次幂。这里取模中心的全稳定子。其有界代表可吸收到上述两侧，因 $Z(G)=D$ 诱导而有理点满射到伴随，伴随环面上的剩余紧单位亦吸收。中心在一向量上的作用张成有限维空间，因落在某个紧开不变量中。故只需所述向量。坐标中的深度用延拓的 $v_k$ 计，简单值深度记为 $\lambda_i$。

若 $e_{K_m,\xi_m}\pi(h a_\lambda)w\ne0$，则

$$
     \psi(\operatorname{Tr}_{L/k}l(\operatorname{Ad}(h)X))=1
       \quad(X\in\varpi^{-a+c}(\Lambda^0\cap\mathfrak b^-)).
                                                                 \tag{135.2}
$$

确 $c$ 可以仅依赖 $h$ 的紧集和基格选得，使 $h z(\varpi^m X)h^{-1}\in K_m$，其字由上述线性项给出。按 $a_\lambda^{-1}$ 搬运原 $B^-$ 元会收缩或维持有界深度，最终固定全部 $w$。故 (135.2) 成立。

当 $a$ 大时，(135.2) 迫使 $h\in J B^-(L)$。否则取越来越大的 $a$ 及反例收敛子列，极限 $h_*$ 满足 $l\circ\operatorname{Ad}(h_*)$ 在 $\mathfrak b^-$ 上为零，由迹配对非退化得此结论。绝对 Bruhat 分解中若 $h_*$ 的 Weyl 元不为一，取一个左下降，其搬运的负 Borel 含一条正简单根线，而左侧负 Borel 移到 $l$ 后仍在每条正简单线上非零，矛盾。故 $h_*\in B^-(L)$，与 $JB^-(L)$ 开冲突。固定这样大的 $a$，并进一步保证每个简单格的字非平凡且平凡化所需的频率邻域足够小。

现写 $h=u b^-$，$u\in J$，$b^-$ 有界，将 $b^-$ 穿过 $a_\lambda$ 吸收到 $w$ 中，仍有限多个。因为 $J$ 保持整个格，这次 (135.2) 可对 $u$ 取 $c=0$。于是 $u\in J_0$，投影可与 $\pi(u)$ 交换。这一步允许 $J_0$ 在较高根方向大于按统一深度定义的群。

对非零投影必须每个 $\lambda_i\ge m-C$，否则简单轨的非平凡字在固定 $w$ 的测试上产生矛盾。具体取只有该简单轨坐标非零的 $N$ 元，坐标在 $\varpi^m\Lambda_i$，按 $a_\lambda^{-1}$ 搬运后趋入所需固定开群。另一端按 [P068 §1](P068-regular-congruence-module.md) 的 Jacquet 递推。设 $t_i$ 只在 $i$ 取素元，其余取一，$N_i$ 是删除 $i$ 的标准抛物幺根，则 $t_i$ 属相应 Levi 的中心。在 Jacquet 模内，有限多个 $w$ 的像都在同一有限维紧开不变量内，故存在首一 $P_i$ 使
$P_i(\pi(t_i))w$
被某个 $N_i$ 紧开平均杀掉。若 $\lambda_i\ge m+C$，按 $a_\lambda$ 搬运该群落入 $\ker\xi_m$，因其中每条绝对根至少含一个属于 $i$ 的简单根。故
$e_{K_m,\xi_m}\pi(a_\lambda)P_i(\pi(t_i))w=0$。
逐方向递推得只须 $\lambda_i=m+O(1)$。于是 $a_m^{-1}a_\lambda$ 有界，能再次吸收入有限多个向量。

记

$$
 H_m=a_m^{-1}K_m a_m,\quad V_m=a_m^{-1}U_m a_m,\quad
 B_m=a_m^{-1}J_0 a_m,\qquad v_m(w)=e_{V_m,\Psi}w .
$$

$H_m$ 上搬回的字记 $\xi_m^*$，在 $V_m$ 上等于 $\Psi$。因 $a_m^{-1}(K_m\cap B^-)a_m$ 收缩，并且采用 $N,T,N^-$ 顺序分解，固定向量最终经 $H_m,\xi_m^*$ 投影即 $v_m(w)$。从而存在固定有限向量集 $\mathcal W$ 使

$$
        V^{H_m,\xi_m^*}
         =\operatorname{span}\{\pi(n)v_m(w):n\in B_m,\ w\in\mathcal W\}.
                                                                 \tag{135.3}
$$

这里群乘积的 Haar 密度在给定小图上是各因子乘积量乘常数。

## 3　正则模和实施者

记 $\Lambda_{\rm sim}$ 为简单坐标格，$\Xi=1+\Lambda_{\rm sim}^{\perp}$ 按上述迹配对取。按 §2 的 $a$ 选择，$\Xi\subset\prod_i\mathcal O_{L_i}^{\times}$。令 $t_\eta\in T(L)$ 是截面，$q_\eta(w)=[\pi(t_\eta)w]\in Q$，故 $q_\eta$ 读频率 $\Psi_\eta$。每个 $\Xi\to Q$ 局部常值函数都可由同一 $w$ 给出，确可先逐点提升，由紧性取有限分片，用 $\eta\mapsto\Psi_\eta(n)$ 的有限和拼接。这里使用简单层的加性有限 Fourier 反演。

若 $q_\eta(w)$ 在 $\Xi$ 恒零，则 $v_m(w)=0$ 对充分大的 $m$ 成立。由余不变定义及紧性有同一 $N(L)$ 紧开群 $C$ 使 $e_{C,\Psi_\eta}w=0$ 对全部 $\eta\in\Xi$ 成立。可取递增穷尽 $N(L)$ 的紧开群，确取一个与缩放相容的小坐标格群并按 $a_j^{-1}$ 扩大。最终 $C\subset B_m$。由高度 $h$ 的 $V_m$ 格为 $\varpi^{-(h-1)m}\Lambda_h$，$CV_m/V_m$ 恰为 $C$ 的简单层像模与 $\Lambda_{\rm sim}$ 的交。因 $V_m\triangleleft B_m$，在 $V_m,\Psi$ 等型上可按此有限交换商分解，全部延拓由 $\eta\in\Xi$ 给出。各投影杀 $w$，故断言成立。

取 $Q$ 的基 $e_j$，选 $w_j$ 使 $q_\eta(w_j)\equiv e_j$。由上段，每个 $\mathcal W$ 中的 $w$ 可在 $v_m$ 后以有限多个 $w_j$ 的固定 $N$ 搬运替代。因这些搬运元最终在 $B_m$，故有满射

$$
 \mathbf C[B_m/V_m]\otimes Q\ \longrightarrow\ V^{H_m,\xi_m^*},
 \qquad [n]\otimes e_j\longmapsto \Psi(n)^{-1}\pi(n)v_m(w_j).
                                                                 \tag{135.4}
$$

左侧省略一维字因子。

为同时说明 $Q$ 有限及满射为同构，先取 $V=i_{P^-}^G\sigma$ 为超尖诱导。超尖 $\sigma$ 的泛函有限维。确取一生成向量，按 Iwasawa 在模中心环面上计算 Whittaker 函数，紧因子产生有限多个向量。每个简单值的深度有下界，因其共轭小开群时非退化字必须平凡。有上界，因该极大抛物幺根上的某个紧开平凡平均杀掉这些向量，而深度过大时字在其共轭上平凡。故只需有界环面上的有限多个值。开胞腔同构 $Q\simeq \sigma_{N_M,\Psi}$ 照 [P066 §1](P066-induction-frequency-averages.md) 成立。非开胞腔最短代表的右下降给简单根轨，轨中根均被送到负非 Levi 根，故相应有理根方向的字非平凡而纤维作用平凡。

把 $\sigma$ 按正实未歧字幺正化，不改上述维数。对超尖系数有

$$
  H([v],[w])=\int_{N_M}\langle\sigma(n)v,w\rangle\Psi(n)^{-1}\,dn
$$

为正定型，因系数紧支，$H([v],[v])=\operatorname{vol}(C)\|e_{C,\Psi}v\|^2$ 对充分大的紧开 $C$ 成立，且非零类不被投影杀掉。在开胞腔紧支空间选择 $w_j$，取 $e_j$ 对上述 $H$ 标准正交。开胞腔紧支空间在 $N,T_{\rm compact}$ 下稳定且给全部余不变。于是

$$
 c_{ij}(n)=\langle\pi(n)w_i,w_j\rangle\in C_c^\infty(N(L)),\qquad
 \int_N c_{ij}(n)\Psi_\eta(n)^{-1}\,dn=\delta_{ij}\quad(\eta\in\Xi).
$$

确先在抛物幺根上换元，剩下有限多个超尖系数在 $N_M$ 的积分，如 P066 (66.1)。紧环面变量不改量。由 $V_m$ 的高层格穷尽，在上述固定紧支集内，$nV_m$ 条件只读简单层模 $\Lambda_{\rm sim}$，其中 $n$ 可先换成支撑中的代表。故

$$
 \int_{nV_m}c_{ij}(u)\Psi(u)^{-1}du
                 =\mathbf1_{V_m}(n)\delta_{ij}
                           \qquad(n\in B_m).
$$

确这是前一式按 $\Xi$ 的带相位平均，支撑不交时亦成立，因 $c_{ii}(1)>0$。由幺正性，(135.4) 各基像两两正交且非零。对原 $\sigma$ 回到维数即可，因 $K_m$ 等型维数和开胞腔余不变维数均不变。

任意不可约为某超尖诱导子商，按正合性先得余不变有限维，再对同一诱导的有限组成列用满射的维数不等式求和。总和取等，故逐项取等。有限长情形随即成立。

最后 $A$ 与 $\pi(a_m)$ 交换，截面定义在 $k$，所以若 $A_Q=(b_{ij})$，则

$$
 q_\eta(Aw_j)=A_Q q_{\theta^{-1}\eta}(w_j)=\sum_i b_{ij}e_i.
$$

应用消失断言后，(135.4) 中 $A$ 正是陪集 $\theta$ 置换与 $A_Q$ 的张量。用 $a_m$ 搬回得 (135.1)。整个论证未对 $\theta$ 取除阶平均。
