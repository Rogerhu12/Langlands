# P250　分裂球上界的依赖与谱侧复核

本篇汇总 [N145](N145-unramified-upper-all-primes.md) 的独立核验。沿 P244 的 A1–3、GR 记号。取 $G$ 分裂连通约化，$D=\check G$，$E=\overline{\mathbf Q}_\ell$，$p,\ell\ne p$ 任意。用原 R172 的纯性、R176 的球约定。相容中心格指离散、自由、余紧的中心次数格；在紧单位处的因子不作用于球向量。

## 一　几何入口

这一路线对 Liu 一文的依赖很小。[Liu](README.md#liu) 第 98、104 页的定理 6.1–2 采用 $p\nmid |W_G|$。他在第 104 页用 OpenAI 限制几何 Langlands 等价时依赖四条 Lie 假设。不能直接借此去掉坏素数。可以保留其中核的换位计算和射影化幂零方向的论证。

1. [GR 定理 1.3.9(ii)、§3.1.3](https://arxiv.org/pdf/2508.02237v1#page=22) 给特征零整份限制几何 Langlands 等价和特殊曲线限制局部系统的开闭嵌入。后者只用曲线局部系统的提升与限制。泛端固定 $Z=\operatorname{LS}^{\rm restr}_{D,k}$ 块。两槽的普通紧支配对和投影单位取 A2 命题 3.1.4、定理 3.2.2，均只在特征零用。
2. GR 4.2.5、4.3.3、注 4.3.4 给参数 Hecke 与专化的交换。4.3.3 所谓特殊端投影只读作具体 Ran 函子。其证明逐项用 Satake 传递、提升的通用局部系统及连续 $\Gamma_!$。Satake 的 ULA 由 [GR §§6.1.1–8](https://arxiv.org/pdf/2508.02237v1#page=44) 的相对 Iwahori 分解和简单反射卷积得到。这里简单反射的相对旗簇为射影直线，开胞腔和闭截面均相对光滑，标准延拓由定位三角得 ULA。约化词长度相加，开胞腔的乘积同构，卷积的有界闭支撑真。对右端可交换源靶。故标准、余标准和各自的相对逐纤维中间延拓均可专化。取中间延拓时，在丛叠和腿的光滑正则图上用 [Hansen–Scholze 定理 1.10、推论 1.12](https://arxiv.org/pdf/2109.06766#page=7) 的相对 perverse ULA 范畴，逐纤维取像。该证明没有用幂零锥维度、良素数或组合分母。
3. 对普通 $!$ 对角用 [P245](P245-integral-Vinberg-diagonal.md) 至 [P248](P248-diagonal-specialization.md) 的证明。由 [P244](P244-specialization-transpose.md) 得 $\mathcal Q=\operatorname{QCoh}(Z)$ 线性的 $U:A\to C,\ R:C\to A,\ UR\simeq1$。$C$ 是 $U$ 像生成的满子范畴。这里 $R$ 为紧支转置，整个上界不需要把它辨认为右伴随，也不需要专化保紧。由 [P249](P249-rotation-central-sign.md) 有

$$
 M=C_c(Y(\mathbf F_q),E)\simeq
                 \Gamma_!(Z^{\rm ar},\mathcal T_C),\qquad
       Z^{\rm ar}=Z^{\operatorname{Frob}} .
$$

通常的全部球作用经算术迹函数给出。若选择普通核线性化则统一作 P249 §三 的中心重标，下文取修正后的线性化。
4. [A1 §7.10.4、定理 7.10.6](https://arxiv.org/pdf/2010.01906v2#page=96) 与附录 C 表明，底 DG 范畴可对偶就给这里所需的半刚性模对偶。增强迹位于 $\operatorname{QCoh}(Z^{\rm ar})$，普通迹通过 $\Gamma_!$ 获得。在给定稳定分支上可选基点路径使 Frobenius 在带标架的仿射表示上与 $D$ 的作用交换。对整个算术叠，[A1 定理 24.1.4](https://arxiv.org/pdf/2010.01906v2#page=250) 给拟紧代数叠，故该处 $\Gamma_!=\Gamma$，亦见 A3 注 4.5.4。不能把这一点无条件搬回几何形式叠。

## 二　椭圆处的几何分支

令 $\mathcal H'$ 是任一余有限处的球代数在 $A_{\rm ar}=\Gamma(Z^{\rm ar},\mathcal O)$ 的像。[Gaitsgory–Lin–Reeves，定理 3.7.2、4.4.2(a)](https://arxiv.org/pdf/2602.11343#page=49) 表明该算术环是经典环，且有限于任一单处球代数，故也有限于 $\mathcal H'$。其极大点对应半单 Weil 系统的严格共轭类。这些断言对系数域上的约化群，未规定底曲线特征的良素数条件。

设余有限球系统来自处处未歧的算术椭圆、交换投影有限的 Galois 参数，完整弱类为 $\mathscr E$。每个上方点 $\beta$ 均延至 Galois。确一个好点的 Frobenius 在忠实表示的所有特征值是 $\ell$ 进单位，因而其全部整数次幂相对紧。几何像紧，所用点的次数在 $\mathbb Z$ 生成有限指数子群，故整个 Weil 像相对紧。借有限商延拓到算术基本群。再用 Chebotarev 比较各线性表示，得每个上方点均椭圆，$\operatorname{Ad}\beta$ 纯零，其严格类属于 $\mathscr E$。

写 $b=\beta|_{\pi_1(X_k)}$，$H=Z_D(b)$，$\alpha$ 为一次 Frobenius 在 $H$ 上的共轭作用，$Z_c=Z(D)^\circ$。$b$ 的几何像闭包是算术像闭包的正规约化子群，因幺根根基特征且算术闭包约化。故 $b$ 半单，$H$ 约化。有

$$
                  H^\circ=T\text{ 为环面},\qquad (T^\alpha)^\circ=Z_c .
 \tag{250.1}
$$

给不依赖选半单 Frobenius 的证明。若 $J=H^\circ_{\rm der}\ne1$，其任一自同构写成 $\operatorname{Int}(g)\delta$，其中 $\delta$ 为钉扎图作用。随 $h\in J$ 及钉扎环面元素 $t$ 变化，$ht\delta(h)^{-1}$ 稠密于 $J$。确在一般 $t$ 上，每个根轨上的 $1-\operatorname{Ad}(t)\delta$ 可逆，因为同轨根同号，其和不为零，余下环面方向由 $t$ 的微分补齐。对 $\operatorname{Ad}(t)\delta$，一个简单协根轨道的和是非零不动向量。特征值含一是闭条件，故 $\alpha$ 在 $\operatorname{Lie}J$ 上也有不动向量，违背椭圆性。这就是 Liu 第 104 页的论证，容许 $Z_c\ne1$。后式由椭圆性立即得。且 $\alpha|_T$ 有限阶，因为 $N_D(T)/Z_D(T)$ 有限。

令 $Z_b\subset Z$ 为对应几何分支。[Gaitsgory–Lin–Reeves §§3.3.3–6](https://arxiv.org/pdf/2602.11343#page=38) 给唯一闭半单轨道 $BH$ 及半单化解释。系数域为特征零，选 $D$ 不变的非退化配对，取导群的 Killing 型和中心上的任一非退化型的直和。由谱奇方向描述，$b$ 上的幂零水平方向为 $\operatorname{Lie}T$ 中的幂零元，只有零。若同分支任一点有非零幂零方向，将其形成的直线一起沿半单化取极限，射影空间真，恰落在 $b$ 上的非零幂零方向。这里零作用方程是每个群元 $g$ 作用满足 $(g-1)L=0$，为闭条件，强于仅保持射影点。矛盾。等价地取锥的射影化，像闭，非空必含唯一闭轨。故由零奇支撑定理

$$
                 A_b=\operatorname{IndCoh}_{\rm Nilp}(Z_b)
                         \simeq\operatorname{QCoh}(Z_b).
$$

这是带作用的等价，未要求和 Frobenius 相容。

在正则模范畴上置 $B=RU(\mathbf1)$，$L=R\Phi U(\mathbf1)$。由 P244 §四，

$$
                  \mathcal T_C|_{Z_b^F}=\iota^*L,\qquad
                      L|_{BH}=0\text{ 或一条分次表示线}.
 \tag{250.2}
$$

此处只用了结合的乘法同构 $B^{\otimes2}\to B$。未用 $B$ 带幺或其闭纤维检测整个无界复形。

## 三　算术开闭分支与中心

取 $\beta$ 对应 Frobenius 实施元作基点。几何半单闭子叠的算术固定叠为扭共轭商 $[H/\operatorname{Ad}_\alpha H]$。令 $H_1$ 为 $H/T$ 的 $\alpha$ 不动子群的原像。含 $\beta$ 的分支为

$$
       W_0=[T/\operatorname{Ad}_\alpha H_1],\qquad
             h:t\longmapsto ht\alpha(h)^{-1}.
$$

先按 $T$ 取商，其粗空间为 $T/(1-\alpha)T$。由 (250.1) 及 $\alpha|_T$ 有限阶，$Z_c\to T/(1-\alpha)T$ 是等源。余下有限群与 $Z_c$ 的传递平移交换，故只按平移作用。最后的粗空间 $A_0$ 仍为环面挠子，所有点为 $\beta$ 的中心次数扭。

$W_0$ 是整个算术叠的开闭部分，包含导出结构。先在经典截断上，几何闭嵌入取固定叠后仍闭，因为在对象已属该满子叠时，Weil 结构自动在其中。其源 $W_0$ 为光滑经典叠。在 $\beta$ 处比较切复形，

$$
   \operatorname{Fib}(\alpha-1:\operatorname{Lie}T\to\operatorname{Lie}T)[1]
   \longrightarrow
   \operatorname{Fib}(F-1:R\Gamma(X_k,\operatorname{Ad}\beta)
                            \to R\Gamma(X_k,\operatorname{Ad}\beta))[1].
$$

箭头由几何自同构给出，右侧公式为 [A1 §24.5.1](https://arxiv.org/pdf/2010.01906v2#page=255)。按伴随纯零和曲线的真光滑性，$H^1,H^2$ 都不含特征值一，故箭头为同构。中心扭不改这一计算。在有限型光滑图上，相对余切复形拟上有界且几乎完美，导出 Nakayama 给出其消失，故该闭嵌入形式 étale。对经典截断即开闭嵌入，并由逐次无穷小唯一提升、收敛性得到所述导出结论。亦可先在经典闭点的普通局部环上用相对切空间和光滑源，再以逐阶 Postnikov 理论排除导出厚化。

因 $W_0\to Z_b$ 经 $BH$，(250.2) 在 $W_0$ 上为零或分次线。沿有限 étale 覆盖 $Z_c\to A_0$ 后，$W_0$ 变为
$Z_c\times BZ_D(\beta)$，因中心次数扭给截面并恒等识别稳定子。特征零的稳定子为环面乘有限群的扩张，不变元正合。故推到 $A_0$ 上每点的秩至多一，实际为零或分次可逆模，由有限平坦下降可知。因空腿迹集中在零次，非零时该移位只能为零。

对 $\xi\in\Xi$，其各处球作用由中心余标 $\lambda_v$ 给出。即使中心不光滑，也可在分裂 $T_G$ 里对各坐标取赋值，所得余标被全部简单根杀掉，余因子在 $G(\mathcal O_v)$ 中。在 $z^{\deg}\beta$ 上该作用有固定非零标量与

$$
                  z\longmapsto
                     \chi_{\sum_v(\deg v)\lambda_v}(z)
$$

的乘积形式，此处 $\chi_{\lambda}$ 为对偶群的一维表示。中心余标限制到 $Z_c$ 后给有限指数格，$\Xi$ 的总次数也为满秩自由格。故 $A_0\to\operatorname{Hom}(\Xi,\mathbf G_m)$ 是平移后的等源，在 $E$ 上有限 étale。设置中心平移为一，即取普通余不变以后，上述线模在各极大点局部的长度至多一。

## 四　结论

在 $\mathcal H'$ 的给定极大理想处局部化。算术环为有限半局部代数，所有上方点都属于刚才处理的开闭部分。中心平移与该环作用交换。故普通格商后的局部化是有限长度模，其维数至多为这些极大点数；这里不要求商前整个 $M$ 有限生成。普通格余不变确实等于先取商后的紧支函数，因中心格在丛次数上自由平移。在其中取指定有理页的尖点球子空间便得

$$
 \boxed{\displaystyle
 \dim C_{\rm cusp}(G(F)\Xi\backslash G(\mathbb A)/K^0,E)_{\mathscr E}
                     \le |\mathscr E| .}
$$

这条链给 [N206 (206.1)](N206-split-AW-every-root.md) 所需的上界。算术侧无需小特征版本的整个 Arthur 过滤定理。

**核验状态。** 在本文标出的几何输入和原链原范围命题下，这是对 N145 上界的替代推导。最关键的新步骤是 P244 的转置、P245–248 的对角及 P249 的旋转比较。没有把坏特征下的全部限制几何 Langlands 等价列成已知，也没有独立证明 N206 §一 的分歧泛下界。本篇不声称已核实较强的 N142、N143 或新推导已经过其他读者独立审查。
