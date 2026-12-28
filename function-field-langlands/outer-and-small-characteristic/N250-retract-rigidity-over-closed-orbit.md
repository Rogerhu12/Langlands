# N250　带连续右伴随的模收缩在唯一闭轨道上可检验

本篇为一般范畴引理，不使用算术 Langlands 等价。它将 [N249](N249-elliptic-geometric-neighborhood.md) 最后一节的几何椭圆条件换成紧性条件。特别不应用前文 [N143](N143-Beilinson-specialized-image.md) 的精细对角核或 Verdier 商判据。

## 一　假设与结论

令 $E$ 代数闭、特征零，$D$ 连通约化，$Z=[Y/D]$，$Y$ 为准光滑形式仿射概形，局部几乎有限型。设 $Y_{\rm red}$ 为有限型仿射概形，只有一个闭 $D$ 轨道 $O$，每个 $E$ 点的轨闭包均含 $O$。令 $\mathcal Q=\mathrm{QCoh}(Z)$，假定由可对偶对象在余极限下生成。这最后一项在 [AGKRRV I 定理 7.9.13](https://arxiv.org/pdf/2010.01906v2#page=95) 的几何局部系统分支上成立，因为有限余极限和张积保可对偶性。没有要求张量单位紧。

给可呈示稳定 $\mathcal Q$-模范畴 $C$ 和连续的模函子

$$
        U:\mathcal Q\to C,\qquad R:C\to\mathcal Q,
                \qquad UR\simeq 1_C
$$

为模同构。设 $U$ 保紧，$\mathcal Q$ 紧生成。若
$B=RU(\mathbf1)$
在 $O$ 的一点有非零导出纤维，则

$$
                              U\text{ 是等价}.                    \tag{250.1}
$$

关键是区分给定的截面 $R$ 和真正的右伴随 $V$。不能未经证明地给 $B$ 加单位。

## 二　引入有单位的对象

$V=U^{\rm R}$ 连续。确右伴随正合，余和交换可用 $\mathcal Q$ 的紧生成元及 $U$ 保紧来检验。其自然松模约束

$$
                          a\otimes Vc\longrightarrow V(a\otimes c)
$$

在 $a$ 可对偶时由伴随及对偶性为同构，故由连续性对一切 $a$ 为同构。这些箭头是 $U$ 的模约束取伴随所得，结合与单位关系由同一伴随演算给出，伴随单位和余单位也为模自然变换。令

$$
                       u:\mathbf1\to A=VU(\mathbf1).
$$

于是 $\mathrm{id}\to VU$ 为张 $u$。把模范畴及所有函子基变到任意几何点 $y$ 的域 $K$ 上，仍有

$$
                   U_yR_y\simeq1,\qquad U_y\dashv V_y .
$$

这是对函子、单位及余单位取相对张量积，三角等式随之保留。

每点有如下二择一。若 $B_y=0$，则 $R_y U_y=0$，因而 $U_y=U_yR_yU_y=0$，目标范畴为零，$A_y=0$。若 $B_y\ne0$，则 $B_y\simeq K[0]$。确 $B_y\otimes B_y\simeq B_y$ 的同构来自 $UR$ 的收缩，因而结合，按 [N223 §四](N223-universal-spectral-projector.md) 的域上论证即可。于是 $R_yU_y\simeq1$，$U_y$ 是等价，$u_y:K\to A_y$ 是同构。因此

$$
                \text{每个点上}\qquad
             A_y=0\quad\text{或}\quad u_y\text{ 是同构}.         \tag{250.2}
$$

特别 $u$ 在闭轨道的每个点为同构。

## 三　一个局部环上的传播引理

令 $R_0$ 为有限型 $E$ 代数在闭点的局部环，极大理想 $\mathfrak m$，给映射 $u_0:R_0\to A_0$ 至任意无界复形。假定在闭点拉回为同构。则对每个素理想 $\mathfrak p\subset R_0$，有

$$
                     A_0\otimes^{\mathbf L}_{R_0}
                                  \kappa(\mathfrak p)\ne0.         \tag{250.3}
$$


证明。令

$$
        I=\varinjlim_n\operatorname{Hom}_E(R_0/\mathfrak m^n,E).
$$

因每项为有限长度，按有限过滤得
$I\to A_0\otimes^{\mathbf L} I$
为同构。对每个 $\mathfrak p$ 都有非零 $R_0$ 线性映射 $\kappa(\mathfrak p)\to I$。具体地先用

$$
                 R_0/\mathfrak p\longrightarrow E\hookrightarrow I,
$$

再由 $I$ 的内射性延拓至分式域。

核验内射性。给理想 $J$ 到 $I$ 的映射 $\varphi$，因 $J$ 有限生成，其像落在某一项。函数 $\lambda(x)=\varphi(x)(1)$ 在 $\mathfrak m^nJ$ 上为零。由 Artin–Rees，存在 $N$ 使
$J\cap\mathfrak m^N\subset\mathfrak m^n J$。于是 $\lambda$ 延拓为 $R_0/\mathfrak m^N$ 上的 $E$ 线性泛函 $\widetilde\lambda$，即 $I$ 元。以此为一的像给 $R_0\to I$，因为
$\widetilde\lambda(rx)=\varphi(x)(r)$
对 $x\in J,\ r\in R_0$ 成立，它延拓原映射。故 Baer 判据给内射性。

若 (250.3) 为零，取上述非零映射 $s:\kappa(\mathfrak p)\to I$，自然性给

$$
       (u_0\otimes I)s=(A_0\otimes s)(u_0\otimes\kappa(\mathfrak p))=0 .
$$

左端第一个因子为同构，矛盾。这里并未由闭点纤维直接对无界模作 Nakayama 推理。证毕。

## 四　从唯一闭轨道传播至所有点

把 $u$ 拉到 $Y_{\rm red}$。对任一闭点 $y$，其轨闭包不可约，含 $O$ 中的闭点 $o$。令 $t$ 为该轨闭包的泛点。在 $o$ 的局部环中应用 (250.3) 得 $A_t\ne0$。因轨在其闭包中开，轨映射 $D\to D y$ 支配 $t$。等变性使 $A$ 沿该映射的拉回等于常复形 $A_y\otimes\mathcal O_D$。若 $A_y=0$ 将与 $A_t\ne0$ 矛盾。故每个闭点上 $u_y$ 都是同构。对任一素点再选一个在其闭包内的闭点，重复 (250.3)，得每个点上 $u$ 都是同构。

这里要从所有域纤维传回无界复形。对 Noether 环 $R_1$，各剩余域在 $\mathrm{Mod}_{R_1}$ 中生成含 $R_1$ 的局部化子范畴。确对 $R_1/\mathfrak p$ 按素理想反向 Noether 归纳，嵌入 $\kappa(\mathfrak p)$，其商为有限生成挠子模的滤过并，各有限子模的有限素过滤只用严格包含 $\mathfrak p$ 的素理想。最后对 $R_1$ 也取有限素过滤即可。故张所有剩余域为零的复形为零。施于 $u$ 的锥得它在 $Y_{\rm red}$ 上为等价。

按 [N249 §二、三](N249-elliptic-geometric-neighborhood.md) 的准光滑滤过呈示，在每一层有界导出仿射概形上，张约化环保守。故 $u$ 在整个 $Y$ 上为等价，沿换框群下降则在 $Z$ 上为等价。于是 $\mathrm{id}\to VU$ 是同构，$U$ 全忠实。由 $UR=1$ 本质满，得 (250.1)。

**要点。** 唯一闭轨道的纤维只能直接检测带有限性条件的对象。本篇通过 $V$ 取得对任意模都自然的箭头 $u\otimes-$，并由 (250.2) 保证非零即单位同构。两步缺一不可。对于 $\mathcal Q$ 上一个任意非幺的幂等张量对象，闭轨道取值一不蕴含全分支取值一。
