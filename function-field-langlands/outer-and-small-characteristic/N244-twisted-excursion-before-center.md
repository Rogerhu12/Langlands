# N244　扭曲旋转给全部严格 excursion 算子

继续 [N243](N243-twisted-fixed-stack-and-retraction.md) 的记号。这里的“全部”对空级的 Weil 元组而言。全 Galois 的尖点结论由连续性给出。无须在全体紧支函数上先构造连续的 Galois 作用。

## 一　带中心格的几何次数

按几何修改 $y\to y'$ 定义标签的次数为 $\deg y'-\deg y\in\Lambda=\pi_1(G)$。固定齐次的几何标签 $V$，总次数为 $\kappa(V)$。设初始丛次数为 $c$。因图条件为末丛 $f(y)$，故

$$
                        (a-1)c=\kappa(V).                         \tag{244.1}
$$

有解时解集为 $\Lambda^a$ 挠集。取 $Z_{G_0}$ 有理中心的阿代尔自由格 $\Xi$，使次数像在 $\Lambda^a$ 中有限指数，且次数在该自由格上单射。例如取一处次数为 $n$ 的点，用全局常数分裂中心的余标格作平移。按次数得到 $nX_*(Z_G)^a$ 的像，有理化后为全体，因 $Z_G\to G_{\rm ab}$ 为等源且 $\pi_1(G)\to X_*(G_{\rm ab})$ 的核有限。该格模有理点离散且余紧。确在常数分裂扩张上中心丛的有理次数零部分有限，下降的不同有理结构也只给有限多类，因自同构群的有理点有限。对这个例子也可同时取所有 $r\Xi$。

取位置测试 $Q\in\mathrm{Shv}(X^I)$，用带腿标签 $V$ 及 $Q$ 表示 Ran 对象 $A$。用普通星纤维，按 [N226 §一](N226-spherical-rotation-before-lattice.md) 取

$$
           S(A)=R\Gamma_c(Y,(f,1)^*K_A)
               =R\Gamma_c(X^I,Q\otimes^*\mathcal H_V).
$$

$\mathcal H_V$ 为不商中心、沿有界开取余极限的紧支 shtuka 复形。图条件及系数即 [V. Lafforgue §12.3.2](https://arxiv.org/pdf/1209.5352#page=159) 的扭曲修改，去掉中心格商。

先对有限维 $L^I$ 标签，在商 $\Xi$ 后用 [Xue 定理 6.0.12 及命题 6.0.13](https://arxiv.org/pdf/2012.12833#page=36)。这里全曲线群概形约化，分裂扩张为常数扩张，得逐次上同调 ind-lisse，且有 $W(X_0)^I$ 作用。单一初始次数的叠同商后相应次数轨道的叠同构，因平移在次数上自由，截断可用伴随丛的界。故在商前每一次数仍有 ind-lisse 性质。次数直和及几何直和项保持它。对任意几何 $D^I$ 标签，可诱导至 $L^I$ 再限制到恒等陪集取直和项。所有这些操作都在几何曲线上进行，不要求每个次数或几何标签为单次偏 Frobenius 所固定。完整标签在商前的输运可直接用各次旋转，或用与所有 $r\Xi$ 商的相容性检验关系。于是

$$
        \mathcal H_V\in\mathrm{QLisse}(X^I),\qquad
           S=S_{\rm loc}\circ\mathrm{Loc}.                         \tag{244.2}
$$

最后一步用 [AGKRRV III 推论 2.3.3、3.1.4](https://arxiv.org/pdf/2102.07906v2#page=24) 的几何满忠实性及本质像。不在非分裂群上套该文的算术定理。

## 二　先比较复形，再比较旋转

令 $\mathscr V$ 为 $Z\times X^I$ 上的几何通用评价，取值于 $\mathcal Q\otimes\mathrm{QLisse}(X^I)$。则有

$$
  \mathcal H_V\simeq
          (\mathfrak T\otimes1)(i^*\mathscr V),\qquad
  \mathfrak T(\mathbf1)=M=C_c(Y^{f}(k),E),                         \tag{244.3}
$$

其中 $Y^{f}(k)$ 取有理丛同构类。证明如下。取 [P277](P277-two-sided-spectral-retraction.md) 的 $C^-\otimes C^+$ 中的余评价，其普通核为 $K_{\mathcal R}$。由 (243.1)、(244.2)，在任意 $Q$ 上取迹得到

$$
      \operatorname{Tr}_C(H_A\Phi)
        =S(A\star d\mathcal R)\simeq S(A).
$$

由 $\mathrm{Loc}(A)$ 的定义，左端即 (244.3) 右边与 $Q$ 的紧支配对。已知两复形属于准光滑层范畴，故对所有位置测试的自然等价给出复形等价，且保留几何标签的态射与腿的缩并。空腿从有理丛有限自同构群的特征零不变量得到。

分块移动 $A$，剩余为 $B$。先用通常的 Satake 传送。(225.2) 在 (244.3) 下是

$$
      S(B\star dA)=\operatorname{tr}_!(K_B f_! K_A)
         \longrightarrow\operatorname{tr}_!(K_A K_B f_!)=S(A\star B).
$$

这是 [N226 §二](N226-spherical-rotation-before-lattice.md)、[P275](P275-kernel-normalization-audit.md) 的同一个两核计算，$f$ 已含外作用。两端分别在两变量经 $\mathrm{Loc}$ 分解。双变量满忠实性使插入 $\mathcal R$ 的比较等于原映射。核在 $C^-\otimes C^+$ 中，两个收缩为正负两种恒等，普通核交换是在两丛上作紧支积分的 Fubini 交换。将位置测试分作两块仍检测得到未积分映射。确准光滑对象在两块层范畴张量积的全忠实外积像中，在构造性外积上紧支配对由 Künneth 等于两个 Verdier 配对的张量。在光滑真腿空间上普通张量与该对偶规范只差可逆的对偶化移位。连续延拓给整个像内的全忠实检验。比较 [Liu 第 101 页](README.md#liu)。

记 $e(\lambda)=\langle2\rho_G,\lambda\rangle\bmod 2$。它杀余根且固定于 $a$，故由 (244.1) 得 $e(A)+e(B)=0$。Satake 修正因子为

$$
             (-1)^{e(A)e(B)}=(-1)^{e(A)}.
$$

用 $z_\rho=(2\rho_G)(-1)$ 改 (243.1) 的半线性约束。因 $z_\rho$ 是 $\theta$ 不动的中央元，该改动在所有缩并下相容并固定局部化单位的乘法。在 $L$ 标签上，从 $V$ 到 $V\circ\theta$ 的系数箭头为 $V(1,\theta)$，由
$V(1,\theta)V(h)=V(\theta(h))V(1,\theta)$
可验方向。对任意几何态射，取循环商函数代数的幂等分解，诱导标签在第 $j$ 个直和项为 $V_0\circ\theta^{-j}$，Frobenius 拉回把 $j$ 送到 $j+1$。按相同幂等元张量兼容缩并，见 [Liu 第 100 页](README.md#liu)。于是修正后的平衡同构加上述系数箭头给通常偏 Frobenius。

## 三　Weil 元组的严格函数

固定几何泛点，记 $P=\pi_1(X)$，取几何次数一生成元的提升 $w$，使 $W(X_0)=P\rtimes\langle w\rangle$。框架路径使用同一 $w$。给有限集合 $I$、$L^I$ 的表示 $V$、$x\in V^{\Delta D},\ \xi\in(V^*)^{\Delta D}$、$u_i\in W(X_0)$。有

$$
  h_{V,x,\xi,\mathbf u}\in H^0\Gamma(W,\mathcal O_W),\qquad
  h_{V,x,\xi,\mathbf u}(\beta)
        =\xi\left(V\big((\beta(u_i))_{i\in I}\big)x\right).        \tag{244.4}
$$

其在 $M$ 上的作用经 $\mathfrak T$ 给出通常的创生、逐腿输运、湮灭。尤其这里构造的是导出单位上的自同态，未从经典点的函数值宣称存在唯一的导出提升。

证明。把 $\mathscr V$ 限制到 $W$，取各腿在几何泛点的茎。对角创生是由几何 $D$ 态射 $x$ 和缩并给出的单位至该对象的箭头。对角湮灭同理。这里用 [V. Lafforgue (12.18)–(12.20)](https://arxiv.org/pdf/1209.5352#page=163)。完整 $L$ 的对角不变量条件过强，扭曲情形在限制到几何泛点以前应保留 $\Delta D$ 不变量所对应的常数域局部系统。

在中间逐腿分别作以下操作。

1. $u\in P$ 取几何函数域 Galois 群中的提升，在几何泛点茎函子上给对称张量自然变换。对不同腿取独立提升。整个比较也可在乘积的几何泛点上检验。取各独立变量的代数闭包，在常数代数闭域上张量，独立变量给出整环，所取自同构延至其分式域的代数闭包。用由乘积几何泛点至对角点的专化识别茎时，逐腿映射在外积上就是各个投影路径的移送。故在 $\mathrm{QLisse}(X)^{\otimes I}$ 上由连续性得到同一映射。
2. $w$ 取算术函数域中的提升，先把茎比较到 $F_X$ 像处，施 $V(1,\theta)$ 再用实施 $i^*\sigma^*\to i^*$。前一个比较由提升与绝对 $q$ 次幂的复合得到，该复合在常数代数闭域上恒等，在函数域上为 $q$ 次幂，且把拉回前的几何作用变为 $u\mapsto w^{-1}uw$。在带框点 $(r,g)$ 上后两步为 $V(g)V(1,\theta)=V(g,\theta)$。由第二节，施 $\mathfrak T$ 后正是茎比较与通常偏 Frobenius 的复合。

任意字由以上同构及其逆合成。所用茎、输运、系数箭头在外积上和 $\mathfrak T\otimes1$ 交换，故在连续延拓后也交换。把这些箭头置于创生和湮灭之间即得 (244.4) 的单位自同态。只要求茎提升选择对经典参数值和作用在通常上同调上的算子无影响。前者由局部系统，后者由 Xue 的乘积 Weil 作用及 (244.3) 给出。可先在各 $r\Xi$ 商上检验后者，再用初始次数分离拉回。这里使用了 [Liu 第 105–107 页](README.md#liu) 的茎比较办法。

## 四　格商和中央作用

创生、湮灭、专化与旋转都同有理中央平移交换。将初始次数按任一格的轨道求和，得到商后相应算子。这可以在每个齐次几何直和项上作，因为经过任意有限次输运，可能出现的目标次数只有有限种。不同幂格的求和映射共同单射，理由同 [N226 §三](N226-spherical-rotation-before-lattice.md)，即有限支撑的任意两个不同次数由足够深的格分开。

对闭点 $v$，$n=\deg v$，可单用地方 $D\rtimes\langle\theta^n\rangle$ 标签。把第一腿转满 $n$ 次，依次传送几何标签，最后用指定的 $V(1,\theta^n)$ 合拢，无须对该地方标签定义一次偏 Frobenius。由 [V. Lafforgue (12.15)–(12.16)](https://arxiv.org/pdf/1209.5352#page=161) 及所有幂格的分离，得到通常球作用，对应

$$
             \beta\longmapsto\operatorname{tr}
                   V\big(\beta(\operatorname{Fr}_v)\big).
$$

特别 $\lambda_v\in X_*(Z_G)^{a^n}$ 给 $D$ 的一维表示，延至地方半直积使生成元取一。它给中央平移，无 $q$ 的归一幂。若卷积把平移写成逆平移，在整套格基上同时改号即可。

因此每个中心平移和每个 (244.4) 都来自同一交换环在 $M$ 上的作用，且在 $M_\Xi$ 上经通常余不变得到。限制到有限维尖点 Hecke 有限部分后，与严格 excursion 的 Weil 子族相同。这里使用的是通常创生和湮灭在该部分的限制，并未对整个 $M_\Xi$ 预设尖点性或 Galois 延拓。
