# P136　准分裂野循环上的截断、图偏移和旗体积

沿 [P135](P135-quasisplit-congruence-Whittaker.md)，记 $n=[L:k]$、$d=|\Phi^+|$ 为绝对正根数、$J=G_{\rm ad}$、$x_m(X)=z(\varpi^m X)$。对 $F\in C_c^\infty(\mathfrak g(L))$，以加性 Haar 定义

$$
  f'_m(x)\,dx=(x_m)_*(F(X)dX),\qquad
  F_0(Y)\,dY=(\operatorname{Tr}_{L/k})_*(F(X)dX).
$$

若 $d=0$ 直接用光滑性，以下设 $d>0$。证明 [P070](P070-truncated-twisted-character.md) 在一般图下需要的截断公式与估计。全篇的深度在所有延拓域取 $v_k(\varpi)=1$。

## 1　同时容许移动特殊点和移动胞腔

在 $J(L)$ 的约化楼中取 $T$ 的 $L$ 分裂部公寓和特殊点 $o$，置 $K=J(L)_o$。它不必为 $\theta$ 所保。各 $L$ 不可约分支 $j$ 的距离用不可除相对根的绝对值最大值定义，记 $d_j$。设 $\beta_j$ 为这份约化正系的最高根，$h_j$ 为其高度。给在每个 $\theta$ 分支轨上恒定的正整数半径 $R_j$，令

$$
 \Sigma_R=\bigcap_{b=0}^{n-1}
      \{x:d_j(x,\theta^b o)\le R_j\ \text{对一切 }j\}.
$$

这是 $\theta$ 稳定有限凸胞腔子复形。确特殊点在每个根方向有过该点的墙。各简单轨的值可独立取 $\varpi^{l_i}$，故公寓平移群含 $\mathbf Z^{\Delta_L}$，这里 $\Delta_L$ 表 $L$ 简单轨集。任一不可除相对根在约化根格中本原，故每个整数距离都有平行墙。凸性按 [P002 §1](P002-building-trace.md)。$\theta$ 在公寓上可有仿射常数，其线性部置换 $\Delta_L$。以后统一取 $C_1m\le R_j\le C_2m$，$C_1$ 足大，$C_2$ 任一更大的固定常数。

用 P002 与 [P099 §2](P099-cyclic-twisted-euler.md) 的楼系 $U_\sigma$，对每个普通胞腔轨取一代表 $\sigma$。记 $K_\sigma$ 为 $J(L)$ 内集合稳定子，定向号按胞腔的实际映射取。令

$$
 c_\sigma(y)=\frac{(-1)^{\dim\sigma}}{\operatorname{vol}(K_\sigma)}
   {\bf1}_{y\theta\sigma=\sigma}\epsilon(y\theta,\sigma)
      \operatorname{tr}(\pi(y)A\mid V^{U_\sigma}).
$$

支撑外取零。系数系的等变性用域自同构与代数群同构搬运根过滤、零权过滤，根过滤在公寓中的起点一同搬运，故这里也适用于非约相对根。支撑模中心紧，实际在 $J(L)$ 内为空或固定紧开陪集。迹为

$$
 \operatorname{tr}(\pi(f'_m)A)=\sum_\sigma
  \int_{J(L)}{\bf1}_{g\sigma\subset\Sigma_R}
       \int F(X)c_\sigma(g^{-1}x_m(X)\theta(g))\,dX\,dg.            \tag{136.1}
$$

因 $D$ 诱导，$g$ 有 $G(L)$ 的升，换升仅将迹内作用作中央共轭。式 (136.1) 来自有限链复形交替迹。确 $x_m(X)$ 在给定紧支上一致趋幺，故固定所有球心。像在 $m+O(1)$ 级的紧开不变量内，按 P002 的半径界落在零次同调中。每项定向链迹要求 $x_m(X)\theta$ 保持所搬运的胞腔，搬回后即所写的支撑条件。此处不把 $\theta\sigma$ 换成 $\sigma$。

## 2　Cartan 及每个简单轨的有限偏移

写 $g=h a_\lambda k'$，$h,k'\in K$，$\lambda=(\lambda_i)_{i\in\Delta_L}$ 为非负简单值赋值向量，按 $T(L)\to T_{\rm ad}(L)$ 的截面取代表。每个 $\lambda_i$ 独立跑 $\frac1{e_i}\mathbf Z_{\ge0}$，$e_i=e(L_i/k)$。取 $a_\lambda$ 在公寓上作 $-\lambda$ 平移。设

$$
     s(\lambda)=\sum_{\alpha\in\Phi^+}\alpha(\lambda),
$$

其中每条绝对根都计，绝对简单根按所属轨读坐标。取 $\operatorname{vol}(K)=1$。Cartan 双陪集量满足

$$
 v_\lambda\ll q^{n s(\lambda)},\qquad
 v_\lambda=c_K q^{n s(\lambda)}
                      \quad(\min_i\lambda_i\gg1) .                  \tag{136.2}
$$

给一个免整模型的验证。用 $N B^-$ 的小乘积图，$K\cap a_\lambda K a_\lambda^{-1}$ 含
$a_\lambda J_N a_\lambda^{-1}J_-$，其中 $J_N,J_-$ 为固定的充分小根向与负 Borel 紧开群。按 P135 的坐标，缩放正根 Jacobian 为 $q^{-n s(\lambda)}$，得上界。当 $\min_i\lambda_i\to\infty$，此交一致趋近 $K\cap B^-$。确在 $J$ 的忠实表示中按 $T$ 权写矩阵，任一极限都要保持按固定严格优势余标定义的负过滤，理由如下。可以改用 $J$ 的负 Borel 旗的射影嵌入，取一个负极端权向量 $v$，其线稳定子为 $B^-$。其他权与该最低权之差是非零正根和。若 $b\in K$ 且 $a_\lambda^{-1}b a_\lambda\in K$，则 $bv$ 在其余权上的坐标都趋零。故极限保持此线。所用表示可在绝对分裂后选，一切有界性在有限扩域上仍成立。

此时可把交中的 $b$ 写作 $u b^-$ 且 $u\in K\cap N,\ b^-\in K\cap B^-$。负 Borel 紧部在 $a_\lambda^{-1}$ 共轭下进 $K$，因环面值有界且其紧单位固定整个公寓，负根幺部一致收缩。交因而恰为
$a_\lambda(K\cap N)a_\lambda^{-1}(K\cap B^-)$。
乘积图的 Haar 密度沿 $N$ 左不变，故得固定常数 $c_K>0$。

(136.1) 的支撑迫

$$
           \lambda_i=O(m),\qquad \theta\lambda-\lambda=O(1).
                                                                 \tag{136.3}
$$

第一条由截断及胞腔离 $o$ 有界。第二条用优势向量距离，固定一个端点时，其随另端的变动至多 Lipschitz。确可沿连接两点的线段按公寓分段，每段用 Weyl 折回优势室，搬动第一端点亦同。$g^{-1}x_m(X)\theta(g)$ 模中心在固定紧集，故 $go,\theta(go)$ 相距有界，且 $o,\theta o$ 相距有界。两对端点的优势距离分别由 $\lambda,\theta\lambda$ 给出，遂得式。

记 $I=\theta\backslash\Delta_L$ 即 $k$ 简单轨集。每轨取一个代表 $i_O$，由 (136.3) 可唯一写

$$
       \lambda_i=m+\nu_O+\tau_i\quad (i\in O),\quad
       \nu_O\in\mathbf Z,\quad 0\le\tau_{i_O}<1                     \tag{136.4}
$$

且 $\tau$ 在一个固定有限集。选
$a_\lambda=a_m t_\nu t_\tau$，其中 $t_\nu\in T(k)$ 在轨 $O$ 取简单值 $\varpi^{\nu_O}$，$t_\tau$ 从各固定偏移取。故 $a_\lambda^{-1}\theta(a_\lambda)$ 仅有有限多个值。取 $K$ 的有界升后，(136.1) 的系数实参在支撑上落于固定紧集。确模中心已知，有理字的赋值由有界升及上述有限比值控制，剩余共轭不改赋值。模中心与有理字赋值同时有界即有界，可在中心取最大分裂部验证。因此所有出现的系数一致有界。

## 3　略去近墙区

取 $0<\kappa<1/4$。归一化 $q^{-md}$ 后，(136.1) 中某个 $\nu_O<-\kappa m$ 的项总计

$$
                         O((1+m)^{|I|}q^{-\kappa m}) .             \tag{136.5}
$$

下面给体积估计。按 $J(L)/B^-(L)$ 的有限紧片分解左侧 $h$，写 $h=h_0 n(y)b^-$，其中 $h_0\in J(k)$ 在有限集，$y,b^-$ 有界。这样的覆盖来自 $J(k)$ 的 Zariski 稠密及旗簇紧性。旗量与 $N(L)$ 坐标量在这些片上可比。有限片取有界升，$b^-$ 按 $a_\lambda^{-1}$ 共轭有界。若有贡献，$n(y)^{-1}h_0^{-1}x_m(X)h_0\theta(n(y))$ 在 $N B^-$ 图上正部的每个绝对根坐标深度至少 $\alpha(\lambda)-O(1)$。这是因为 $B^-$ 部近幺而按 $a_\lambda^{-1}$ 共轭有界，正部在伴随群内闭嵌入，扩张后须有界。

对每个 $k$ 正根轨 $a$ 写 $r_a=|a|$，取
$c_a=\min_{\alpha\in a}\alpha(\lambda)$，$b_a=\min(m,c_a)$。
同轨所有 $\alpha(\lambda)$ 相差 $O(1)$，由 (136.4) 即知。$X$ 的体积代价至多

$$
      C q^{-n\sum_a r_a(c_a-m)_+}.
$$

确各坐标原在相应中心的 $\varpi^m$ 倍有界球上，按两边平移换元的 Jacobian 一致有界，正根条件给额外代价。对 $y$ 还必须有 $n(y)^{-1}\theta(n(y))$ 的第 $a$ 坐标在 $\varpi^{\lfloor b_a\rfloor}$ 倍有界格内。按 P135 的 $k$ 等变坐标，这是
$(\theta-1)y_a$
加低高度多项式，线性部的 $k$ 秩为 $(n-1)r_a$，因第 $a$ 块为 $k$ 向量空间的 $L$ 基变。逐高度积分，体积至多

$$
        C' q^{-(n-1)\sum_a r_a b_a}.
$$

这里没有在单条被置换的绝对根上使用核为 $k$ 的错误断言。乘 (136.2) 与归一化量，得
$O(q^{-\sum_a r_a(m-c_a)_+})$。
若某个简单轨的 $\nu_O<-\kappa m$，指数至少损失 $\kappa m-O(1)$。由 (136.3) 求和得 (136.5)。

## 4　远墙区的截面

若 $\nu_O\ge-\kappa m$ 对全部 $O$ 成立，则有

$$
        {\bf1}_{h a_\lambda k'\sigma\subset\Sigma_R}
         =\prod_j {\bf1}_{\beta_j(\lambda)\le R_j-\gamma_j(h,k'\sigma)}
                                                                  \tag{136.6}
$$

其中 $\gamma$ 仅取有限多个值，随 $h,k'$ 局部常值。确 $h^{-1}\theta^b o$ 和 $k'\sigma$ 的顶点 $v$ 各仅有限可能。写 $h^{-1}\theta^b o=u^- z,\ v=u y$，$z,y$ 在标准公寓内，$u^-\in N^-(L),u\in N(L)$，由相反两端的公寓回缩。所有表达可一次固定。$a_\lambda u a_\lambda^{-1}$ 最终固定所有这些球心像，且 $a_\lambda^{-1}u^-a_\lambda$ 最终固定 $y$。故相应距离

$$
 d_j(h^{-1}\theta^b o,a_\lambda v)
       =d_j(z,a_\lambda y)=\beta_j(\lambda+z-y).
$$

取所有 $b,v$ 的最大值得 (136.6)，这里不要求 $o$ 为 $\theta$ 固定点。$k'$ 左乘紧环面不改此向量，因为它固定标准公寓并正规化 $N$。分片积分时 $h$ 只须落在某个固定紧开片，使其对有限多个球心的逆像恒定。

下一步仅需在此远墙区内对近固定旗坐标作一致线性化，再用截断半径独立性消去正次项。
