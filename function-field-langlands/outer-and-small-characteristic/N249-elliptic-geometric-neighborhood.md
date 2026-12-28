# N249　从算术球线恢复一整个几何无穷小邻域

这是一条反向推论。给定 [N243](N243-twisted-fixed-stack-and-retraction.md) 的几何收缩和 [N245](N245-strict-unramified-upper-twisted.md) 中满足纯性、椭圆性的 $\beta$。只要在相容中心格下严格球空间非零，便可证明在几何底点的形式邻域上，专化给出模范畴等价。非零性例如可用 [N248](N248-strict-unramified-equality.md) 的下界。不把结论扩展到所有自守层。

## 一　非零性固定在哪个分支

设 $b_0=\beta|_P,\ H=Z_D(b_0)$，$Z_1$ 为相应的几何分支，$\mathcal Q_1=\mathrm{QCoh}(Z_1)$，$C_1$ 为 $C$ 在该分支的直和项。沿 [P277](P277-two-sided-spectral-retraction.md) 和 (245.1) 有

$$
 U:\mathcal Q_1\longrightarrow C_1,\qquad
 R:C_1\longrightarrow\mathcal Q_1,\qquad UR\simeq1_{C_1}.
$$

记

$$
 B=RU(\mathbf1),\quad L_\pm=R\Phi^{\pm1}U(\mathbf1).
$$

于是

$$
 B\otimes B\simeq B,\qquad B\otimes L_+\simeq L_+,\qquad
 L_+\otimes\sigma^*L_-\simeq B.
$$

已知严格球空间非零，按 [N245 §一、四](N245-strict-unramified-upper-twisted.md) 只可能来自 $W_\beta$ 的直和项，故 $L_+$ 在闭轨道 $BH$ 上的限制非零。于是 $B$ 在该轨道也非零。按 N223 §四 的结合幂等计算，$B$ 在 $b_0$ 处的导出纤维为 $E[0]$，作为 $H$ 表示必平凡，因为其字满足 $\chi^2=\chi$。故

$$
                         B|_{BH}\simeq\mathbf1_{BH}.             \tag{249.1}
$$

这里 $BH$ 上忘记群作用的函子保守且与通常上同调相容，可由点给出的光滑图检验。又 $L_+$ 在该处的纤维移位为零，因 $W_\beta$ 上有非零零次截面，稳定子取不变量正合。

## 二　有界导出底上的小引理

令 $A$ 为连通意义下非正次的交换 DG 代数，存在 $d<\infty$ 使 $H^{<-d}A=0$，$H^0A$ 的幂零根基幂零。记 $A_{\rm r}=(H^0A)_{\rm red}$。若任意无界模 $B_A$ 满足

$$
                         A_{\rm r}\otimes_A^{\mathbf L}B_A
                                   \simeq A_{\rm r},
$$

则 $B_A\simeq A$ 作为模。若再有 $B_A\otimes_A B_A\simeq B_A$，则平凡化可由乘法本身在退去一份可逆因子后得到。

事实上，$A$ 及 $I=\operatorname{fib}(A\to A_{\rm r})$ 都有有限过滤，分级为 $A_{\rm r}$ 模的非负次移位 $M[j], j\ge0$。先按 Postnikov，再在各上同调上按幂零根基的幂过滤即可。故 $A_{\rm r}\otimes_A-$ 对所有无界模保守，且 $I\otimes_A B_A$ 无正次上同调。由此 $H^0B_A\to H^0(A_{\rm r}\otimes_A B_A)$ 满射。提升生成元一得到 $A\to B_A$，模掉 $I$ 后为等价，对锥用保守性即得结论。这里没有对一般无界复形使用仅对有上界复形成立的 Nakayama 推论。

## 三　形式邻域

记 $\widehat Z$ 为 $Z_1$ 沿闭子叠 $BH$ 的形式完备化。则

$$
                    B|_{\widehat Z}\simeq\mathbf1_{\widehat Z}.
                                                                    \tag{249.2}
$$

为证此式，拉到带框的形式仿射图及其有限重交。带框图准光滑，因为曲线的几何上同调只在 $0,1,2$ 次，取框消去负一次自同构，见 [AGKRRV I §§21.1–2](https://arxiv.org/pdf/2010.01906v2#page=224)。由该文 (21.1) 此图是准光滑仿射概形的滤过并，它们约化后相同。在每一项上再沿闭轨 $D/H$ 完备化，取切出该轨的有限个函数的 $n$ 次幂的导出零点。由 [同文 §7.1 及 (7.1)](https://arxiv.org/pdf/2010.01906v2#page=84) 这是该形式完备化的呈示。等价地，把原形式仿射呈示中的切出函数加上切出闭轨的函数，再一起取幂。对任意测试，约化像在闭轨中的条件正是这些函数的拉回在零次环中均幂零。

每一项仍为局部有限表示的准光滑仿射概形，因为只加了有限个导出方程。其函数代数同调有界，局部可用光滑仿射上的有限 Koszul 复形计算，拟紧给共同界。零次环为 Noether 环。在每个这样的项上，(249.1) 与第二节给 $B$ 可逆。有限重交只再乘若干光滑的 $D$，同样成立。可逆性在对称幺半范畴的极限中逐项检验，因可逆对象的逆及其相容约束的选择空间可缩。故 $B|_{\widehat Z}$ 可逆。将其乘法同构张以其逆，即得 (249.2)。此步骤避免为每个加厚的生成元作彼此相容的任意选择。

现在沿 $\mathcal Q_1\to\mathrm{QCoh}(\widehat Z)$ 对模范畴作基变。$UR=1$ 仍然成立，$RU$ 为张 $B$，故有

$$
 \boxed{\quad
       \mathrm{QCoh}(\widehat Z)\otimes_{\mathcal Q_1} C_1
                           \simeq \mathrm{QCoh}(\widehat Z).
          \quad}                                                  \tag{249.3}
$$

且转移的 $\Phi$ 是张一条可逆对象后作 $\sigma^*$，精确地说是
$L_+|_{\widehat Z}\otimes\sigma^*(-)$。因 $\sigma$ 保持 $BH$，$L_+\otimes\sigma^*L_-$ 在此为单位。$W_\beta$ 上该线由粗空间上一条普通线丛拉回，稳定子作用平凡，否则在中心扭覆盖上无截面。粗空间为代数闭域上的环面挠子，坐标环为 Laurent 多项式环，Picard 群为零。故在该开闭部分上，选一份平凡化后，(243.3) 正是通常的全局截面函子。平凡化没有指定唯一标量。

## 四　几何本身椭圆时

若另有

$$
                        H^\circ=Z(D)^\circ ,
$$

则 $\widehat Z=Z_1$。确带框约化分支上每个 $D$ 轨道的闭包都含该唯一闭轨道。闭轨道维数已为 $\dim D-\dim Z(D)^\circ$，任一轨道因 $Z(D)^\circ$ 平凡作用都不可能更大。由轨边界的严格降维，只能有这一个轨道。约化带框图有限型，其约化闭子概形 $D/H$ 覆盖全部闭点，故相等。因此 (249.3) 在整个分支成立，

$$
             U:\mathrm{QCoh}(Z_1)\ \xrightarrow{\ \sim\ }\ C_1.
$$

在一般算术椭圆而几何可约时，仅凭闭轨道上的纤维不能作最后的推断。开轨道处的局部化复形可能在闭轨道纤维为零。上述证明没有排除这种可能。

**范围。** $C_1$ 是几何 Ran 作用的通用谱范畴的直和项，结论不含其与小特征某个朴素幂零支撑定义的等同。这里也没有倒用待证的任意深度 Arthur 公式。
