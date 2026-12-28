# P270　每个分裂低节点只需一个严格提升

复核 [P077](P077-variable-branch-average.md)、[P078](P078-uniform-wild-lift-cutoff.md) 时，可把随层增长的提升表整体省去。这里在分裂尖点空间中直接证明 [N050](N050-adjoint-averaged-vacuum.md) (50.2) 的相应等式，不假定低群导群单连。原链只用 Hu I 的正常像拉回、直积和中心乘字相容。全程不取非光滑中心点群的开截面。

## 一　中性纤维是全部乘字的余不变

设 $H$ 分裂、$D_0\subset Z(H)$ 为分裂环面且 $H/D_0$ 半单。如 P077 取

$$
 Z(H)=D_0\times C_0,\quad
 B=(H\times A_0)/C_0,\quad P=A_0/C_0,
 \qquad q:B\to P .
$$

$A_0$ 为分裂环面，商取反对角，$Z(B)=D_0\times A_0$。$C_0$ 可非光滑。取 $D_0$ 有限阶字 $\chi$，$A_0$ 中取格 $\Xi_0$，在次数上单射满秩。令

$$
 C=P(F)\backslash P(\mathbb A)/q(\Xi_0),\qquad X=C^\vee .
$$

$C$ 是紧全不连通群，$X$ 是离散扭群。令 $V$ 为 $B$ 上 $\chi$ 且 $\Xi_0$ 平凡的光滑尖点空间，$W$ 为 $H$ 上 $\chi$ 的相应空间。这里均为所有有限层的并。$X$ 由 $M_\xi\Phi(b)=\xi(qb)\Phi(b)$ 作用在 $V$。则有 $H(\mathbb A)$ 模同构

$$
                       V_X \xrightarrow[\ \rm res\ ]{\sim} W .
 \tag{270.1}
$$


确 $q$ 在极大环面间有整代数截面 $s$，因核是连通分裂环面 $T_H$。给定 $f\in W$，取紧开层 $K_H$ 固定它。取小紧开 $U\subset P(\mathbb A)$，使 $s(U)$ 正规化 $K_H$，且 $U\cap P(F)q(\Xi_0)=1$。可以先取有限处主同余、其余整点的 $K_H$，再在一处限制 $U$ 为主单位。次数单射先去掉格元，全处整的有理单位又在该处为主单位，只能为一。对

$$
 b=s(t)\xi_0 h s(u),\qquad
    t\in P(F),\quad \xi_0\in\Xi_0,\quad h\in H(\mathbb A),\quad u\in U
$$

置 $\Phi(b)=f(h)$，其余置零。由 $q$ 投影可见该分解唯一。左乘 $B(F)=H(F)s(P(F))$ 只在 $h$ 上引入一份左有理搬运，右 $K_Hs(U)$ 不变性由正规化。两群真抛物对应且幺根相同，在每支只需以 $s(t)$ 有理共轭检验常数项，故 $\Phi\in V$。这证满射。

若 $\Phi|_H=0$，则 $\Phi$ 在 $q$ 投到 $C$ 的幺元纤维全零。由一份统一的右紧开不变性，它在某开子群 $C'\subset C$ 的全部原像上全零。于是

$$
 \Phi=\frac1{[C:C']}\sum_{\xi\in(C/C')^\vee}
                               (1-M_\xi)\Phi .
$$

反过来所有右侧之差限制为零，即得 (270.1)。每个向量只在一份有限商上作 Fourier 求和。并未平均整个无穷扭群。

## 二　先作严格分块再取余不变

记 $\alpha$ 为 $H$ 的算术椭圆严格标记，交换投影相合。照 P077 §二 取一份 $B$ 的提升 $\beta$，在 $A_0$ 上有限阶并杀 $\Xi_0$。设

$$
 X_\beta=\{\xi\in X:\beta\xi\simeq\beta\}.
$$

则

$$
               W[\alpha]\simeq V[\beta]_{X_\beta}
                              \simeq V[\beta]^{X_\beta}
                     \quad\text{为 }H(\mathbb A)\text{ 模}.
 \tag{270.2}
$$

方括号均表示严格 excursion 广义分量，允许空间为零。

第一，Hu I 的 arith-central.tex 第 55–90 行和第 437–454 行给出限制将 $\beta$ 分量送入 $\alpha$ 分量，$M_\xi$ 将 $\beta$ 分量同构到 $\beta\xi$ 分量。后者也可由 $b\mapsto(b,qb)$ 的正常像拉回及直积直接得到。各 $\xi$ 为有限阶且在 $q(\Xi_0)$ 上平凡，所以不用换格。取有限层并与广义直和相容，因为每个向量在一个有限层且分量投影与换层交换。

第二，全部相合提升在 $X$ 下单轨。确两份投影对齐后差在中央 $\widehat P$ 内，连续有限分歧。沿 $A_0\to P$ 拉回后为两份有限阶 $A_0$ 字之商且杀格，因 $\widehat P\to\widehat A_0$ 是有限核等源，原差亦有限阶。类域论给一份 $X$ 字。上方共轭元的调整可在代数闭对偶群中作，不要求物理点群的中央等源满。按 P077 (77.2)，$X_\beta$ 有限且

$$
                  |X_\beta|^{-1}=|L_\alpha|/|\mathcal S_\alpha|.
 \tag{270.3}
$$

具体令 $K_0=\widehat{H/D_0}$，$S_\alpha=C_{K_0}(\alpha)$，$\mathcal S_\alpha=S_\alpha/Z(K_0)$。任一自扭由上方导群的一个共轭元实现，其投影在 $S_\alpha$ 中。反向，任一 $x\in S_\alpha$ 可升到单连导盖，与 $\beta$ 的交换差落入 $\widehat P$ 且在导群中，故有限阶。其在 $A_0$ 上必平凡。以此得满同态 $S_\alpha\to X_\beta$，中心在核中，核模中心正是 $L_\alpha$。核的几何条件是
$\alpha(\Gamma_F)\subset C_{K_0}(x)^\circ Z(\widehat H)^\circ$，
因导单连盖中半单中央化群连通，向下的像是相应中央化群单位分支。

第三，将 (270.1) 限制到投影为 $\alpha$ 的全部严格分量。由于它们是各个相应广义分量的代数直和，且 $M_\xi$ 按一个轨置换，取 $X$ 余不变等于一个代表上取 $X_\beta$ 余不变。可显式把有限和 $\sum v_i$ 按各个乘字搬回代表，再模 $X_\beta$ 之差，代表选择的歧义正被该商消去。有限群在特征零的平均给第二个同构。得证。

## 三　伴随平均精确去掉非平凡自扭

对任一支于 $H$ 的测试 $f$，在对应的固定层计算迹，(270.2) 给

$$
 {\rm tr}_{W[\alpha]} R_H(f)
   =|X_\beta|^{-1}\sum_{\xi\in X_\beta}
                    {\rm tr}_{V[\beta]}(M_\xi R_H(f)).
 \tag{270.4}
$$

这里上方只按 $H(\mathbb A)$ 限制。迹有限性如下。按 [N035](N035-all-prime-local-finiteness.md) 在 $\beta$ 的有限坏点各只见有限局部表，按 [N040](N040-unramified-and-tame.md) 在其余好点各为唯一不可约未歧主系，故 $V[\beta]$ 的全部实际普通组成连同重数在一个固定 $B$ 层被检测，只有有限多个。好处主系限制到 $H$ 后是整份主系，因旗簇、幺根与归一模字相同，仍只有一条 $H(\mathcal O_v)$ 球线。有限其余处在 $H$ 层的不变量有限，由 P073 (73.3) 即可，也可用 N005。因此 (270.4) 右侧确为有限秩算子的迹。

在有限禁集外，每个非幺 $X_\beta$ 字可由一个未歧位置检测，用分裂环面类域论及 Chebotarev。在所选位置取 $b\in B(F_v)$ 的伴随像，搬运 $f$，右侧各项乘 $\xi(qb)^{\pm1}$。该因子只依伴随元模内部搬运及伴随整点，因为 $\xi$ 在 $q(Z(B))$ 及整单位上平凡，$B$ 到伴随群在有理及整点上皆满。故在 N024 的共同有限商平均，正好去掉所有非幺自扭。进一步增加辅助位置不改结果。得到

$$
 \boxed{\quad
 {\rm tr}_{W[\alpha]} R_H(f^{\rm av})
   =\frac{|L_\alpha|}{|\mathcal S_\alpha|}
                  {\rm tr}_{V[\beta]} R_H(f).
 \quad}
 \tag{270.5}
$$


该等式对每个固定的 $f$ 精确成立。右侧只用一份与测试层无关的 $\beta$。在坏点集合 $V_0$ 预取非空且其外 $\alpha$ 未歧时，依 P077 §二 可使 $\beta$ 在 $V_0$ 外未歧。故不需针对变动的导子作任何交换极限。下面核对原来的变层公式亦给同一答案。
