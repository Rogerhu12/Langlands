# P209　不可分主旗的局部修改界和唯一格子判据

设 $k$ 是代数闭域，$F=k((t))$，$O=k[[t]]$，$G$ 为分裂半单群。仍按 [P086](P086-quasiminuscule-detector.md) 取余伴随格子

$$
 \mathscr S_\theta=\{gG(O)\in G(F)/G(O):
                         \theta\circ{\rm Ad}_g\in\mathfrak g^*(O)\},
                    \qquad \theta\in\mathfrak g^*(O).
$$

只对几何支撑断言。前一命题不要求 $\theta$ 幂零。

## 一　何时允许的 Cartan 位置有界

若不存在真 $F$-抛物 $P$ 使 $\theta(\operatorname{Lie}R_uP)=0$，则 $\mathscr S_\theta$ 的 Cartan 位置有界。反之若有这样的 $P$，则位置无界。

证明。若有 $P$，由有理共轭及 Iwasawa 可写成 $aP^-_\lambda a^{-1}$，$a\in G(O)$，$\lambda\ne0$ 优势。于是 $at^{n\lambda}$ 对所有 $n\ge1$ 给出所求格子，因负权根上的值全为零。

反面须注意 $k$ 无限，不能用 $G(O)$ 的局部紧致性。若有无界列，取一个简单指标 $i$，沿子列 $\langle\alpha_i,\lambda_n\rangle\to\infty$。令 $P_i^-$ 为删去该顶点的极大抛物。写 $g_n=a_nt^{\lambda_n}$。条件 (86.1) 给

$$
        (\theta\circ{\rm Ad}_{a_n})(\operatorname{Lie}R_uP_i^-)
                               \equiv0\pmod {t^{\langle\alpha_i,\lambda_n\rangle}}.
$$

用 Greenberg 逼近的 [Moret–Bailly 推论 1.2.2](https://arxiv.org/pdf/1106.0984#page=2)。本环完备，完成上的分式域扩张为恒等。故固定的有限型 $O$-概形

$$
             \{a\in G_O:(\theta\circ{\rm Ad}_a)
                                      (\operatorname{Lie}R_uP_i^-)=0\}
$$

有任意高阶模解即有 $O$-点。于是将标准抛物按该点共轭即得所求。证毕。

在 $\theta$ 的几何一般值属于 $G\cdot f$ 时，还有更初等的下降说明。对这样的主字，在每个抛物型中，满足消灭幺基 Lie 代数的几何旗唯一。确对 $f$ 写 $a=b^-_1wb^-_2$，要使
$f\circ{\rm Ad}_a$ 消灭 $\mathfrak u^-_I$，只需考察 $w$ 和一份在所有正单根上均非零的负三角场。若 $w\notin W_I$，取 $wW_I$ 的最短代表，它有一份左下降，使某个单根在其逆下为负根。该负根不可能在 $I$ 内，因为最短代表保持 $I$ 的正根为正。矛盾。故所求几何旗是唯一被消灭的负 Borel 旗的部分旗。由几何点唯一性，其定义域纯不可分。存在任意高阶近似解时，对 $a$ 的所有 $t$-系数共列方程，各有限子集由近似解得到解。取坐标环的极大理想及剩余域的代数闭包 $k'$，得 $k'[[t]]$ 内的整解。唯一几何部分旗因此在 $k'((t))$ 内定义。但 $F^{1/p^\infty}\cap k'((t))=F$，逐项看 Laurent 级数即得，故该部分旗已在 $F$ 内定义。特征零直接用唯一性下降。

## 二　最高根一阶非零时只剩单位格子

设 $G$ 绝对单，$\vartheta$ 为最高根。假设

$$
           \theta(t)=f+t v+O(t^2),\qquad v(x_{-\vartheta})\ne0 .
                                                                  \tag{209.1}
$$

则 $\mathscr S_\theta$ 中只有零或极小 Cartan 位置。若 $G$ 单连，则

$$
                            \mathscr S_\theta=\{1\}.               \tag{209.2}
$$

此处不要求 $\theta$ 在一般点幂零，亦不使用底特征的限制。

证明。写 $g=a(t)t^\lambda$，$\lambda$ 优势。在常数项上 (86.1) 及 §一 的主字唯一性给 $a(0)\in P^-_\lambda$。该群的常环路属于 $G(O)\cap t^\lambda G(O)t^{-\lambda}$，故可将 $a(t)$ 右乘 $a(0)^{-1}$，保持格子不变。设 $a(t)=1+tA+O(t^2)$。则

$$
 (\theta\circ{\rm Ad}_{a(t)})(x_{-\vartheta})
      \equiv t\{v(x_{-\vartheta})+ f([A,x_{-\vartheta}])\}
                                                   \pmod {t^2}.
$$

因为 $\vartheta$ 最高，括号不可能产生正单根分量，故后项为零。(86.1) 遂迫使 $\langle\vartheta,\lambda\rangle\le1$。单连群的余根格内没有非零极小余标，证毕。一般 $G$ 时，每个非零极小位置也恰有一个几何点 $t^\lambda$，因整个开轨是常数旗簇。

## 三　怎样出现于不可分主旗

局部若

$$
              \theta(t)=f+y(t)x_{-\vartheta}^*,
$$

且对每个常数 $z\in k$ 都有某个 $b_z\in N(k)$ 满足
${\rm Ad}_{b_z}^* f=f+z x_{-\vartheta}^*$，则在 $dy\ne0$ 处可按 (209.1) 使用。确用 $b_{y(0)}^{-1}$ 作常数共轭，不改变非零一阶项在 $x_{-\vartheta}$ 上的值。因为 ${\rm Ad}_{b}x_{-\vartheta}$ 的最低根系数恒为一。例子包括 N146 所列的 $G_2,p=2$ 场。若 $p\mid h_\vartheta+1$，全域 $y\in H^0(W^{h_\vartheta+1})$ 的局部微分可以相容粘合，确换标单位的 $h_\vartheta+1$ 次幂导数为零。

另有一个反向检查。若 $\lambda=\vartheta^\vee$ 且 $v(x_{-\vartheta})=0$，则准极小开轨内的几何解正是仿射直线
$a(t)=x_\vartheta(tc)$，$c\in k$。
确常数旗仍唯一。按 P086 §三 的准极小坐标只余这一参数，(86.1) 中唯一多一阶的检验就是上述等式，遂得断言。故单位点结论不能仅从 $\theta(0)=f$ 推出。

**边界。** 只有单位格子，不等于球 Hecke 推前无贡献。即使开轨上的临界集为空，闭 Schubert 边界的交上同调仍可有相位贡献。需要处理这份贡献才能把 (209.2) 用于排除实际微支撑。
