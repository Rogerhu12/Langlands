# P291　刚性配对分解的余标核验及换域的次数

按 [N239](N239-rigid-pairing-by-ordinary-tori.md) 的方向作一次逐格计算。这里需要的外文定理精确到环面即可。[Dillery 地方文 §4.1](https://arxiv.org/pdf/2008.04472#page=34) 对环面对 $[Z\to S]$ 用

$$
 H^1(\mathcal E,Z\to S)=
 \bigl(X_*(S/Z)/I_\Gamma X_*(S)\bigr)_{\rm tors},
$$

配对按[推论 7.11](https://arxiv.org/pdf/2008.04472#page=72) 函子，$Z=1$ 时按定理 5.5 是通常 Tate–Nakayama 配对。[全域文推论 4.12–13](https://arxiv.org/pdf/2110.10820#page=40) 在上述余标群中给有限支撑和求和为零。下文只要求这一方向。特别不需将两域上全域刚性类直接作 Shapiro。

## 一　同一个纤积类而非独立选取两次提升

取 $D,C,A,E$ 同 N238，取 [P290](P290-preserving-global-class.md) 的 $(P,\bar P,M,l,b,A_L)$。设 $\bar T=T/C$ 为一处比较环面，写

$$
    Y=X_*(T),\quad \bar Y=X_*(\bar T),\quad
    M'=X_*(P),\quad
    \Lambda=\bar Y\times_A M.
$$

$\bar Y\to A$ 为标准投影，环面可能扭曲，但 Weyl 群在 $A$ 上平凡。由对角符号，$\Lambda=X_*((T\times P)/C_{\rm diag})$。故

$$
 \begin{array}{ccccc}
   &&\bigl(\Lambda/I_\Gamma(Y\oplus M')\bigr)_{\rm tors}&&\\
  &\swarrow&&\searrow&\\
  (\bar Y/I_\Gamma Y)_{\rm tors}&&&&
       (M/I_\Gamma M')_{\rm tors}
 \end{array}
$$

的两箭头就是坐标投影。另有向
$(\Lambda/I_\Gamma\Lambda)_{\rm tors}$
的自然箭头给普通环面类。这里 $I_\Gamma$ 用当地分解群。

N239 的全域纤积用两份已经固定到同一伴随挠子的 $D$-刚性挠子和普通 $L$-挠子。因

$$
     D\times_{D_{\rm ad}}L=D\times P,\quad
                    (d,p)\mapsto(d,[d,p]),
$$

带作用在第一坐标是 $z$ 且第二个商上为幺，故在 $P$ 坐标是同一个 $z$，不是 $z^{-1}$。这个 $P$ 坐标给全域刚性 $y$。在地方用实际匹配的同一个伴随搬运者，平坦局部升到 $D$，对第一坐标换框。所得过渡元第一项在 $T$，第二项未变；合并取商后为普通 $U=(T\times P)/C_{\rm diag}$ 约化。两份局部搬运升相差 $C$，它在普通商的像已在 $U$，故普通类无歧义。这里只升在忠实平坦覆盖中，未用 $D(k_v^{\rm sep})\to D_{\rm ad}(k_v^{\rm sep})$ 满。

因而合成的刚性类在上图顶端有代表 $(\eta,\mu)\in\Lambda$。两投影分别给 $x_v,y_v$，向普通环面投影给 $A_{U,v}$。若 $\sigma(t)t^{-1}=c(\sigma)^{-1}$，$\sigma(b)b^{-1}=c(\sigma)$，则

$$
     \langle A_{U,v},[t,b]\rangle_{\rm TN}
       =\eta(t)\mu(b)
       =\langle x_v,t\rangle_{\rm rig}
                      \langle y_v,b\rangle_{\rm rig}.
$$

的确 $\eta\bmod Y=l(\mu)$ 使两个中心误差相抵，且 $[t,b]$ 在 $\widehat U$ 真不动，因而消去全部 $I_\Gamma\Lambda$。若误用同号对角作对偶商，上述等式一般连良定义也没有。改用逆配对，则三个数同时取逆。

全域 $y$ 的地方像 $[\mu_v]$ 有限支撑，且
$\sum_v[\mu_v]=0$ 于 $(M/I_{\Gamma_k}M')_{\rm tors}$。
$b$ 因投影到 $\widehat P$ 不动而消去 $I_{\Gamma_k}M'$，评价即给
$\prod_v\langle y_v,b\rangle=1$。
不要求 $b$ 在 $\widehat{\bar P}$ 中不动，亦不要求存在把不同 $T_v$ 一同实现的全域环面。

## 二　通常配对逐轨没有附加次数

记 $k_w/F_v$ 为一个局部轨的有限可分扩张，选共同 Galois 拆域 $K/F_v$，$G=\operatorname{Gal}(K/F_v)$，$H=\operatorname{Gal}(K/k_w)$。令 $V=X_*(U_w)$。向下限制标量后的余标格为 $\operatorname{Ind}_H^G V$。余不变同构

$$
 V_H\longrightarrow(\operatorname{Ind}_H^G V)_G,\qquad
        [m]\longmapsto [1\otimes m]
$$

在挠部也成立。核对它与普通挠子 Shapiro 的方向。Tate–Nakayama 是以本地基本类作杯积，与限制相容，见 [Borovoi–Kaletha §3.4](https://arxiv.org/pdf/2303.04120#page=30)。在 $\widehat H^{-1}$ 上先限制后取 $H$ 陪集坐标，限制把 $1\otimes m$ 送到
$\sum_{g\in H\backslash G}g(1\otimes m)$。
取指定坐标只有 $g\in H$ 的一项，因此恰得 $[m]$。在 $H^1$ 上同样的两步正是通常挠子 Shapiro。对偶不动元对 $1\otimes m$ 的评价也只读这一坐标，故无 $[k_w:F_v]$、剩余次数或分歧指数的因子。若按轨上所有坐标各读一次再相乘，就错误地多乘了次数。

在 N239 的全域框取 $b_F=(b)_i$，每个局部轨的指定坐标给普通不动元 $[t,b]$。若上方点换为 $g\dot w$，在实际参数的箭头框下，搬运 $t$ 给 $c(g)^{-1}s$ 的坐标，若只搬运几何环面则须再按新点的参数框归位。同时 $g b=c(g)b$，两者的积在反对角商中仍为新点的 $[t',b]$。这用的是**整份余圈**的等式，若只知道地点上同一 $H^1$ 类必须先统一余边界。普通 $U$ 约化由相同的实际伴随挠子和同一几何换框构成，亦按通常 Shapiro 对应。因此

$$
 \frac{\langle x_{F,v},t_{F,v}\rangle_{\rm rig}}
      {\prod_{w\mid v}\langle x_w,t_w\rangle_{\rm rig}}
       =
 \frac{\prod_{w\mid v}\langle y_w,b\rangle_{\rm rig}}
      {\langle y_{F,v},b_F\rangle_{\rm rig}} .
$$

分子、分母分别在各自域相乘为一。若只比较局部，右侧一般仍有一项，并不能把两处刚性增广直接等同。

**范围。** 上式针对从一份全域精细方向得到的局部数据。若同一方向的各实际母仍用高群的刚性资料，换匹配环面不改右侧；若另取地方母自己的刚性资料，须先换回共同带。地方值为零时等式只对逐轨配对使用，不以虚行的值作除法。
