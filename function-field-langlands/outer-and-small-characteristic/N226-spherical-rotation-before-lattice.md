# N226　从平衡迹到真实球作用，先不商中心格

在 [N223](N223-universal-spectral-projector.md) 及 [N225](N225-balanced-trace-arithmetic-action.md) 的记号下，设球上界所用的分裂群中心为环面。这里把 [P249](P249-rotation-central-sign.md) 的核论证同 (225.2) 对齐。参考 [Liu 原稿第 99–102 页](README.md#liu)，仅用其旋转比较方法。其定理 6.1 的 $p\nmid |W_G|$ 条件不能直接用于本题。

## 一　没有中心格商的泛函

记 $Y=\mathrm{Bun}_{G,k}$，$f$ 为 $q$ 次幂 Frobenius，$T=f_!$。令 $K_A=(1\boxtimes H_A)\Delta_!\mathbf1$，其中 $A\in\mathcal U$。约定核先写输入、再写输出，函数复合从右向左。按 [GR §4.2.4](https://arxiv.org/pdf/2508.02237v1#page=31)，Hecke 的输入在 $\overrightarrow h$，输出在 $\overleftarrow h$。故 $K_A(b,c)$ 的**几何修改**方向是 $c\to b$。取

$$
 \operatorname{tr}_!(L)=\Gamma_c(Y,\Delta^*L),\qquad
 S(A)=\operatorname{tr}_!(K_A T)=\Gamma_c(Y,(f,1)^*K_A).
$$

这样确实是从丛 $y$ 修改至 $f(y)$。核与图的基变按 [AGKRRV III §§1.1、3.1–2](https://arxiv.org/pdf/2102.07906v2#page=27)。空腿为 $M=C_c(Y(\mathbf F_q),E)$ 放在零次，因 Frobenius 不动丛叠为各个有理同构类上的有限自同构群分类叠的无交并，系数特征零。

说明 [Xue 定理 4.2.3](https://arxiv.org/pdf/2012.12833#page=32) 在这里的应用。取一份按初始丛次数自由平移、像有限指数的中心格 $\Xi_0$。可在一个好点以分裂中心全部余标作用取得，因 $Z_G\to G_{\rm ab}$ 为等源。每一固定初始次数的 shtuka 叠同商后相应次数轨道的叠同构，取同一有界截断再作余极限即可。故商前每一初始次数的紧支上同调是商后对象的直和项，商前全部为这些项的直和。分次上同调逐个 ind-lisse，足以使腿复形在 $\mathrm{QLisse}(X^I)$ 中。由 [AGKRRV III 推论 2.3.3、3.1.4](https://arxiv.org/pdf/2102.07906v2#page=24)，作为连续泛函有

$$
                              S=S_{\rm loc}\circ\mathrm{Loc}.      \tag{226.1}
$$

没有在这里要求每个次数的直和项单独被偏 Frobenius 保持。

由 (223.2)，$C$ 的余评价在普通核中为 $P_0=K_{\mathcal R}$，评价为上述紧支配对。于是

$$
       \operatorname{Tr}_C(H_A\Phi)
               =\operatorname{tr}_!(K_A T P_0)
               \simeq S(A\star\mathcal R)\simeq S(A).             \tag{226.2}
$$

第一同构用 $T K_{\mathcal R}\simeq K_{d\mathcal R} T$，其中 $d$ 从 Frobenius 的位置传送而来，$d\mathcal R\simeq\mathcal R$ 由通用系数和 $\Gamma_!$ 的换元给出。第二同构用 (226.1) 和 $\mathrm{Loc}(\mathcal R)=\mathbf1$ 的乘法相容性。没有从 Ran 单位到 $\mathcal R$ 选箭头。

## 二　旋转的两个比较

取 $A,B\in\mathcal U$，先用自然的 Satake 传送 $T K_A\simeq K_{dA}T$，半 Tate 扭已包含在内。几何映射

$$
 S(B\star dA)=\operatorname{tr}_!(K_B T K_A)
     \ \longrightarrow\ \operatorname{tr}_!(K_A K_B T)=S(A\star B)
                                                                  \tag{226.3}
$$

是两核在 $Y^2$ 上紧支积分中交换变量及系数。它与 (225.2) 同向。依次核对两个问题。

1. (226.3) 对变量 $A,B$ 分别自然。两端按 (226.1) 都经 $\mathrm{Loc}$ 分解，因 $\mathrm{Loc}\,d=F^*\mathrm{Loc}$。推论 2.3.3(a) 给预合成在连续泛函上全忠实。对二元变换可先固定第一变量，逐个延拓并保留全部自然性，再固定已经延拓的第二变量，故此映射本身也下降。于是分别把 $A,B$ 乘上 $\mathcal R$，再在谱侧去掉单位，不改该交换。
2. $C$ 已可对偶，$D$ 也可对偶，故 $j\otimes j$ 全忠实。再用 [AGKRRV I F.9.1](https://arxiv.org/pdf/2010.01906v2#page=326)，$C\otimes C\to\mathrm{Shv}(Y^2)$ 全忠实。对此像中的核，复合、取迹及循环性是卷积、对角积分及 Fubini 换位。确在 $M_1\boxtimes M_2$ 上，所表示的函子是 $W\mapsto d_k(M_1,W)M_2$，逐一代入即得这些运算；再按外积两变量连续性延拓。$H_A$、$H_B\Phi$ 的核分别为 $K_A P_0,K_B P_0 T$。因此 (225.2) 中循环性的两核交换就是把 $A,B$ 都乘上 $\mathcal R$ 后的 (226.3)。在两复合核中将双 $P_0$ 收为一个时，使用的是位置交换后 $\mathcal R\star\mathcal R\to\mathcal R$。该收缩在 $C$ 上由 $\mathrm{Loc}(\mathcal R)$ 的单位乘法给出，与三角收缩相同，故在上述满忠实像内也是同一核态射。再由第 1 项即得 (226.2) 连同全部旋转映射的比较。

## 三　符号、闭点和格商

按本篇核顺序，(226.3) 从已转过的路径的上同调拉回原路径，底映射为

$$
  y\xrightarrow A y'\xrightarrow B f(y)
       \quad\longmapsto\quad
        y'\xrightarrow B f(y)\xrightarrow{dA} f(y').
$$

系数的换位先用普通 Koszul 对称。对修改块 $A$ 定义
$e(A)=\sum_i\langle2\rho_G,\lambda_i\rangle\bmod 2$，其中 $\lambda_i$ 为各腿最高权，按齐次分量计算。修改总次数在 $\pi_1(G)$ 中等于零是非空的必要条件，故 $e(A)=e(B)$。由 [V. Lafforgue 注 1.19、1.21 和命题 3.3、3.4](https://arxiv.org/pdf/1209.5352#page=63)，偏 Frobenius 还需用修正对称，系数的额外因子遂为

$$
                      (-1)^{e(A)e(B)}=(-1)^{e(A)} .
$$

在开胞腔上的 $q^{-\dim/2}$ 已由半 Tate 扭计入。上述额外因子由 $z_\rho=(2\rho_G)(-1)\in Z(\check G)$ 给出。把 $T H_A\simeq H_{dA}T$ 对每一移动块按此因子修正。这是所有张量积和融合相容的同一个修正，因为中央元在每份普适层上给张量自同构。局部化的 $\mathcal R$ 是单位，故对其乘法以及第二节的两份收缩不起作用。在 $C$ 上用修正后的模约束计算 (225.2)–(225.5)。此举不改变底函子 $\Phi$。

特别取闭点 $v$，$n=\deg v$，在对角取两份点标签 $V,V^\vee$。按 [V. Lafforgue (6.2)–(6.5) 及命题 6.2](https://arxiv.org/pdf/1209.5352#page=74)，余求值、第一腿偏 Frobenius 的 $n$ 次迭代、求值的复合，在格商后的空腿函数上为通常归一球作用。只需在每个有界开上取足够大的目标截断，再沿有界开作余极限。由 (226.1)–(226.3)，系数箭头、融合及此复合都已经逐项比较。

补证在格商前的等式。对每个 $r\ge1$ 取中心格 $r\Xi_0$，按次数轨道求和得

$$
             q_r:M\longrightarrow M_{r\Xi_0}.
$$

在中间的有腿叠同样按初始次数轨道求和。每个单次数到其轨道的映射是同构，中心平移同全部修改、融合、系数态射及 Frobenius 相容，故创生、旋转、湮灭与这些求和相容。这里可以在任一有限个源次数上先逐项比较，目标次数在给定齐次修改后固定，最后相加。通常卷积也与 $q_r$ 相容。若 $m\in M$ 在每个 $q_r$ 下均为零，则 $m=0$。确 $m$ 的支撑只占有限多个次数，取 $r$ 足够大，没有其中两个不同的次数被识别；单次数映射又是同构。故两算子在 $M$ 上相等。

结合 [N225 §四](N225-balanced-trace-arithmetic-action.md)，(225.3) 的作用在通常球子环上为

$$
        h_{V,v}\ \longleftrightarrow\
           \big(\beta\longmapsto\operatorname{tr}
                                 (V(\beta(\mathrm{Fr}_v)))\big).
                                                                  \tag{226.4}
$$

全域次数相位在整个计算中只出现一次。若统一保留未修正的线性化，则相差中央扭 $z_\rho^{\deg}$，次数 $n$ 上为 $(-1)^{ne(V)}$，它保持中心平移、完整弱类大小和伴随纯性。本文的 (226.4) 已作修正。

本篇没有把单个 Hecke 特征值当作全套严格 excursion 算子。它所给的是通常球环在算术作用中的识别，用于每个完整球弱类维数的上界。
