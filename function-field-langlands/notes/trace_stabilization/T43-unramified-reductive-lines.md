# T43　分裂连通中心约化群的球严格线和域相位

本条给 T42 需要的连通物理中心约化版本。需要把 [RAT](https://github.com/openai/math/blob/main/preprints/Rationality-of-the-Canonical-Unramified-Arthur-Filtration-September-24-2026/paper.pdf) 的测度比较证明用于分裂约化群。为分清引用范围，第 1 节把这一推广列为附有核对的研究性输入。第 2–4 节是中心格和椭圆性上的补证，与此推广可独立检查。

令 $G$ 分裂连通约化，$D=Z(G)^\circ$，$A=G_{\rm ab}$，
$$
           L=\widehat G,\quad K=L_{\rm der},\quad T=Z(L)^\circ=\widehat A,
                            \quad \chi\in\widehat{D(\mathbb A)/D(F)}
$$
为固定有限阶未歧中心字。$\chi$ 在球层才有需要，若分歧则该扇球层为零。$D\to A$ 和 $T\to\widehat D$ 为同源。取曲线 $X/\mathbf F_q$，全域 $F$。按相容的 Satake 规范（含一致中心校正），每个处处球模中心椭圆 Arthur 参数 $\psi=(\tau,\iota)$，投到 $\widehat D$ 为 $\chi$，对应一个真实离散球线。按 $L$ 严格共轭记一次，要求
$$
                           \dim C_K(\psi)=0.                          \tag{1}
$$
不要求 $C_L(\psi)$ 本身有限。不同来源可给同一球值，取其直和。若 $G$ 中心连通，$Y/X$ 为 T35 的几何循环覆盖，$\tau|_{\Gamma_E}$ 未歧、仍满足 (1)，上方中心字为范数拉回，则上方此严格球线上的 $\theta$ 作用是 $\epsilon_\psi(t_A)$。

## 1　完整紧支空间的测度比较范围

RAT 定理 6.1 的标题假设为分裂半单。这里只需要 (6.1)、(6.2)，不需要 §7.3 及以后任何尖点应用。下列是把该证明重用到约化群的核查。

1. 需要 RAT 假设 1.1 的四个条件，逐个在实际约化群检验。大特征且与相关中央同源核的阶互素时，可由分裂中央环面和半单导群的 Lie 直和检验。用一个完美中央型及半单型的正交和。Weyl 在中央部分平凡，Chevalley 限制张量多项式环。每个半单 Lie 元的中央化是原中央化与中央环面同源所得；幂零在中央坐标为零，抛物取原抛物的原像或中央像。约化模板有有限多 Levi，故无新的无界特征条件。
2. RAT §§2.1–2.3 的几何输入在分裂连通约化群中取，[GR](https://arxiv.org/abs/2508.02237)、[AGKRRV3](https://arxiv.org/abs/2102.07906)、[GLR](https://arxiv.org/abs/2612.29494)、[RGL](https://github.com/openai/math/blob/main/preprints/The-Restricted-Geometric-Langlands-Equivalence-in-Positive-Characteristic-September-24-2026/paper.pdf) 采用其完整分量范围。$\operatorname{Bun}_G$ 有无穷多个几何次数分量，不影响紧对象。对分量开闭直和，紧性保证仅有限多个分量有支撑。RAT 定理 2.3 对应的是**有限支撑函数本身**。§2.2 的有限 Hom 配对只需两份紧对象，故一次计算只在有限多个分量。RAT 定理 2.5、2.6 的单组件参数、纯 Weil 升及变形只用约化结构群。几何中心引入的纯零中心扭可在 Weil 升中任选紧相位，不会改变伴随上同调。
3. RAT §§3–5 的局部模型使用 $J=\operatorname{Aut}(\sigma)$ 约化、$V=H^1(\bar X,\mathfrak l_\sigma)$、$\mathfrak j^*$ 障碍及杯积。这里 $J$ 本来就是允许正维中心和非连通的约化群。加中央因子使 $\mathfrak l$ 多一个平凡 $J$ 模，$V$ 多一个 Frob 权一辛空间；在 Hamiltonian 模型中其矩映射为零，中央障碍坐标亦须照实保留。对 $\mathfrak j$ 取幂零支撑时中心坐标恰零，与 RAT 中从环境幂零锥取交相同。§4.3 的紧群构造、稳定子约化商、Clifford 函子及 §5 的 Koszul 提升只用 $J$ 约化与有限个幂零轨道。特别 §5 的紧对象不需横跨所有几何分量取直积，该文 (5.9) 的有限支直和仍用原样。这里并非把新增源忽略掉，中心自由度在单组件迹中给出真实的算术中心坐标。
4. RAT §6 的矩阵系数与 Hom 公式对任意有限维 $L$ 表成立，允许中央权。相配紧形上的谱测度构造、由极小轨道检验总质量非零及边界排除，均沿该文证明，不需 $Z(L)$ 有限。引理 6.7 在 $\mathfrak j\subset\mathfrak l$ 取 $J$ 稳定补及伴随秩，中央直和不改秩。引理 7.1 首句所用幂零轨道有限性在约化 Lie 代数同样成立，因零中央坐标。其后极分解、三元组开轨、表示字符及 Stone–Weierstrass 已逐一用约化群表述。中央**紧**相位不改紧集 $B_\mathcal O$。

据此在上述几何输入适用于实际约化模板时重用 RAT 的证明，得到完整球紧支空间 $C$ 上
$$
    \operatorname{Spec}_{\rm Hilb}\subset B,\qquad
                    F_Y C=C\cap E_Y\mathscr H .                       \tag{2}
$$
由测度到这两式的证明见 [R03 §七](../root/R03-unramified-comparison.md)。分裂约化群在全域的 Hasse 识别可由分裂中央环面乘单连半单的覆盖及有限对角核的 Kummer 障碍局部整体单射得到。此节的使用边界是 RAT 的**证明推广**及其几何输入，不是声称 RAT 原定理文字已包含此例。

## 2　取中心格不会破坏过滤

令 $x$ 为任一辅助球点。取 $\Xi\subset D(\mathbb A)$ 为在 $x$ 由 $d\,X_*(D)$ 的一致化元幂生成的群，$d$ 取 $\chi$ 的阶的倍数。若需 $\theta$ 等变，可在上域改用下域一处对应的所有点的同一对角幂。其在 $A$ 的次数格有满秩，且 $\Xi$ 注入该格。记 $\mathscr H=L^2(G(F)\backslash G(\mathbb A))^{K^0}$，$K^0$ 为全处超特殊。以 $A$ 的次数分片，取相对于 $\deg\Xi$ 的有限组代表 $\mathcal R$，记 $C^0,\mathscr H^0$ 为在其中的支撑。于是
$$
         C=\mathbf C[\Xi]\otimes C^0,\qquad
         \mathscr H=\ell^2(\Xi)\widehat\otimes\mathscr H^0.
$$
次数单位字乘法使 $x$ 处 Satake 只改中央紧相位，故保持所有 $B_\mathcal O$，与正交投影 $E_Y$ 交换。对次数角色紧环面 Fourier 投影即得 $E_Y$ **保持每个次数片**。它亦与 $\Xi$ 平移交换，故 $E_Y=1\otimes E_Y^0$。由 (2)
$$
                         F_Y C=\mathbf C[\Xi]\otimes F_Y C^0.           \tag{3}
$$
有限商格的所有过滤商取 $\Xi$ 余不变都正合。这里 $\Xi$ 自身是无限格，正合性来自 (3)。

在 $C_\Xi$、$\mathscr H_\Xi$ 以按次数代表的周期化识别 $C^0,\mathscr H^0$。对应投影确是各 $\mathcal O$ 的 Hilbert 球谱投影。给一份降下来的球算子，按次数分量在各片之间是有限个 $\Xi$ 平移与固定算子的和。$\Xi$ Fourier 变换后，所得算子在紧参数上按算子范数连续。故**每点**谱落在 $B$，可用有界正规元的多项式范数逐一检验。特别在平凡字处，统一多项式逼近 $1_{B_Y}$ 表明谱投影为 $E_Y^0$，无需将几乎处处结论直接代入单点。于是有
$$
         (F_Y C)_\Xi=C_\Xi\cap E_Y^0\mathscr H_\Xi .                   \tag{4}
$$
再取 $D(F)\Xi\backslash D(\mathbb A)$ 的 $\chi$ 等型。球层上此紧群经有限群作用，所有等式保持。

[R03 定理 A](../root/R03-unramified-comparison.md) 对 (4) 仍成立。准确地，单处球中心有限性用 [Xue](https://arxiv.org/abs/1811.09513) 对容许中心格的空腿情形；有限层离散谱此时模中心紧方向已固定。Siegel 区中导方向的基本余权取足够整倍，中央次数余类有限，次数零环面模有理点紧，所以该稿引理 5 的严格衰减证明只在导方向进行。双陪集的质量估计中有理点若乘上 $\Xi$ 位于紧子集，则其次数像使 $\Xi$ 部分只有有限个，故同一估计成立。局部 Bernstein、投影与有限阶完备化在幺正中央方向实指数零，解耦不变。由此真实球离散部分就是 $\chi$ 等型下过滤分次的单处 Hecke 局部有限部分。

## 3　谱侧中心切片及模中心椭圆点

用 [GLR 定理 1.2.6、1.4.6、推论 1.4.8](https://arxiv.org/pdf/2612.29494) 完整球分次写成
$$
       \Gamma(\operatorname{LS}_{H}^{\rm arithm,coarse},
                                               \mathcal L_{\mathcal O}),
                         \qquad H=C_L(\iota).
$$
$H$ 可不连通。按 GLR §2.3.4 的图 (2.1)、定理 1.2.9，粗空间对单处球商有限，每个连通分量的坐标环整，$\mathcal L_{\mathcal O}$ 为粗空间上的线丛。每个 $\Xi$ 平移是对应的中央球算子，谱侧即 $\widehat D$ 投影对相应 idèle 的求值。若用整个轨道的和而非 $x$ 一点，同样用球算子乘积。此处生成格取同一个正次数 idèle 的全部中央坐标幂。

在一连通分量 $P$ 上将这些求值合成
$$
                a:P\longrightarrow\mathbf G_m^{\dim D}.
$$
$T$ 的算术中央扭 $\tau\mapsto\tau\,t^{\deg}$ 保持分量，$a$ 等变于同源 $u:T\to\mathbf G_m^{\dim D}$，后者为 $T\to\widehat D$ 后取统一正次数幂，若采用逆 Satake 则同时反向。设 $P_0=a^{-1}(1)$，有概形同构
$$
             P\times_{\mathbf G_m^{\dim D}} T
                  \simeq P_0\times T,\qquad
                       (p,t)\longmapsto(t^{-1}p,t).
$$
因 $u$ 有限 étale，$P$ 整，$P_0$ 约化且全体不可约分支等维，为 $\dim P-\dim D$。这里取 $\Xi$ 余不变就是取**概形纤维**上的线丛截面，因粗空间仿射且余不变是除以生成格平移减一。再取 $\chi$ 等型是限制到相应开闭分量并，因未歧中央商有限。

正维的这些纤维没有非零单处球局部有限截面。确一份非零截面在某个正维不可约分量的泛点非零，任何杀其球理想也杀该分量，而单处球映射有限，正维分量不能落在有限的点集内。零维纤维则为约化点集，每点恰一线。

最后核对零维恰是 (1)。$H$ 通过 $H\to\widehat D$ 投影，限制到 $T$ 是同源。若 (1) 失败，有一非平凡余权 $\lambda:\mathbf G_m\to C_K(\psi)$。以 $\lambda(t)^{\deg}$ 扭 $\tau$ 给出纤维中连通的无穷多个半单点。确 $\lambda$ 与 $\tau$ 交换，故半单性保持，中央投影不变；在单处沿 $\lambda$ 改变半单共轭商有无穷多个值，可在共同极大环面及有限 Weyl 商检验。故纤维有正维。

若 (1) 成立，$\tau$ 投到 $H/T$ 后有限中央化。确其 Lie 中央化元在 $\operatorname{Lie} H$ 有 $d(H\to\widehat D)$ 核内的唯一起升，与参数作用相容即落在 $\operatorname{Lie} C_K(\psi)$。按 GLR 命题 2.2.3，该投影参数所在算术粗连通分量是一个点。故 $P$ 全体投到同一份 $H/T$ 参数。将任意另一份对齐，可在 $H$ 中举共轭，差为 $T$ 值字。在 $P_0$ 中这些字的次数值至多相差固定同源的核，几何部分也只有有限选择。详言之，未歧 Weil 环面字在几何群上的值由 $\operatorname{Pic}^0(X)(\mathbf F_q)$ 的有限字给出，在指定正次数 idèle 上经同源取固定值便只剩有限个选择。故 $P_0$ 只有有限多点，必零维。以上也证明 (1)、有限阶中心投影的点纯零并可按算术参数使用，或直接按 T36 §四 的斜率环面。严格来源与球值对应仍由 GLR 的实际移位映射确定。

## 4　连通物理中心的域等变性

现设 $D=Z(G)$。伴随商 $G\to G_{\rm ad}$ 的核是分裂环面，故在选定极大环面上 $\rho^\vee_{\rm ad}$ 有整提升 $b$。真空资料可取 $b(\omega_Y)$。这是沿曲线同构自然的，且所有正简单根均给 $\omega_Y$。若比较预印本采用一个有理平方根 $\vartheta$ 和 $2\rho^\vee(\vartheta)$，则两者相差
$$
                         (2b-2\rho^\vee)(\vartheta)
                                  \in \operatorname{Bun}_D(\mathbf F_q).
$$
确两个余权投到伴随端相同。改变所用真空资料是对自动侧作此中央丛平移。它与 Hecke 核和 support 交换，改变的 Whittaker 系数由同一平移下的换元给出。故按 T35 §三 的唯一性和等变图可直接使用 $b(\omega_Y)$。等价地在中心等型下，额外域相位是 $\chi_E(\theta^*\eta/\eta)$，$\eta$ 为上述中央丛；其范数平凡，从而此相位为一。若中央位移更改了全体球变量中的固定中央校正，按统一 Satake 规范同步改回，伴随空间不变。

选取第 2 节的 $\theta$ 不变中心格，次数投影及中心切片均与 $\theta$ 交换。第 3 节每个严格点恰一条真正的线，没有取 $T$ 方向上同调的附加交错项。于是 T35 的 Clifford 交换子作用原样落在该线上。中央方向全为 $h$ 权零，不影响 $W=\mathfrak l_{-1}$。得到所述 $\epsilon_\psi(t_A)$。

**推论。** T42 对固定有限阶中心扇、分裂连通物理中心的约化群也适用。原中心字在坏处可有分歧，只要求完整 $\tau$ 满足 T42 的地方条件，故上域范数中心字未歧。以上中心格处理仅用于上域。原域实际谱、局部幺正母及 R2011 的两核计算都保留给定中心字。
