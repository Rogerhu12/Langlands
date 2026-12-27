# T52　任意有限惯性下偶且正则的轴，普通公式与尖、余分离

沿 T40、T41、T43、T44 和 T51 的候选输入。本条不使用 T35、T45 的自动侧域作用相位，不需一般双轴正性。结论含多个严格来源和多个地方头组。

## 1　定理

$G$ 分裂连通约化，物理中心连通，固定有限阶中心扇，$K=\widehat G_{\rm der}$、$Z=Z(K)$。给一个球弱类 $\mathcal C$，各严格来源 $\alpha=(\tau,\iota)$ 模中心椭圆、纯零有界部在所有位置惯性有限。令 $S_\alpha=C_K(\alpha)$。要求对这个弱类的**每一份**严格来源
$$
   t_A=\iota(-1)\in Z,\qquad h=\iota|_{\rm diag}
                              \quad\text{在 }D=C_K(\tau)^\circ\text{ 正则}. \tag{1}
$$
两项分别检验。第一项可直接由共同轴检验，第二项不声称只由一个严格同弱来源推出。给定任意有限个位置 $\Sigma$ 含所需全部分歧，其余取指定超特殊球线。则在全部有限层
$$
 \boxed{\displaystyle
  T_{\mathcal C}=\sum_{[\alpha]\in\mathcal C}\frac1{|S_\alpha|}
                 \sum_{s\in S_\alpha}
                       \bigotimes_{v\in\Sigma} A_{v,\alpha,s}.}          \tag{2}
$$
这里的迹是尖加剩余，$A$ 为 T46 的有序转移行。因 $\mathfrak k_{-1}=0$，所有根数字平凡。指定端件有更强的结论。对任意张量 $\Pi$，若它在各处都是相应局部头的 T14 极端泛母张量，则
$$
          m_{\rm disc}(\Pi)
            =\#\{[\alpha]\in\mathcal C:\Pi_\alpha^*\simeq\Pi\}.           \tag{3}
$$
当 $h\ne0$ 时这全部是余重数，尖重数为零，且由 T51 的具体留数张成。$h=0$ 时 (3) 全部由已知泛尖件给出。对其余普通张量，(2) 仅主张尖余之和。

若局部 L09 也成立，令 $\rho_{\alpha,v,\pi_v}$ 为相应真正局部增强，包外取零，则
$$
            m_{\rm disc}(\otimes'_v\pi_v)
              =\sum_{[\alpha]\in\mathcal C}
                 \dim\left(\bigotimes_{v\in\Sigma}
                                     \rho_{\alpha,v,\pi_v}\right)^{S_\alpha}.
$$
(2) 本身只需有序虚行，未假定预言的每份增强均可幺化。

## 2　随归纳保持的类

在可能不连通物理中心的低群上，也对 $K=\widehat{G/Z(G)^\circ}$ 使用 (1)。需证明的低端式为
$$
                ST_{\mathcal C}
             =\sum_{[\alpha]\in\mathcal C}
                    {|Z|\over |S_\alpha|}
                       \bigotimes_{v\in\Sigma} A_{v,\alpha,1}.           \tag{4}
$$
列出 (1) 的保持性。

* 真低直接节点中，低 $\tau$ 推高后与某一高严格源同时搬运。低 $C_{K_s}(\tau)^\circ$ 是 $D$ 的子群，包含 $\iota$。$h$ 的连通中央化群包含在高端的环面中，故为环面。低 $t_A$ 仍中央。
* 正规补全的导对偶至原导对偶是中央同源。中央化李代数及其分次不变，$t_A$ 的提升在伴随表示上仍为一。新增连通中央方向不影响该计算。每个所用补全弱类的所有来源都投到相应原弱类。
* 若 $E/F$ 有共同几何提升 $\delta$ 如 T38、T40，保留原参数像，且 $\tau(\delta)=1$，则上域限制球弱类的严格来源恰为原来每个严格来源的限制，取 $\delta=1$ 延拓作逆，因其有界像同一，见 T38 §二。所有延拓在给定中心扇上由 $\tau c^\lambda$ 给出，$c\in S_\alpha$、$c^{[E:F]}=1$，$\lambda$ 表循环字。扩张字与 $\tau$ 是直积像，故新 $D$ 在原 $D$ 内且包含 $\iota$，同样适用第一点。对于全裂筛命中的所有普通下域球弱块，这已经包括其全部严格来源。因而 (1) 可用于所有这些块。

按绝对根数归纳。先处理本层物理中心连通群，假定所有真低的 (4) 已知。随后用 T44 和同层正规补全处理物理中心一般的群。根数零由类域论。

## 3　实际端件缺额只可能非负

对连通物理中心。记 $\lambda_{\rm loc}$ 为在 $\Sigma$ 的同时地方半单头组，记 $N_{\lambda_{\rm loc}}$ 为该组的严格来源数。用 T46 §二 的极端泛母并保持各个地方头组，记对应实际普通总重数为 $m_{\lambda_{\rm loc}}$。按 T14 一组头只给一份泛母端件。T51 直接给
$$
              \Delta_{\lambda_{\rm loc}}
                   :=m_{\lambda_{\rm loc}}-N_{\lambda_{\rm loc}}\ge0 .    \tag{5}
$$
点外球线等于未歧泛母端件这一事实保证加点不改变总数。所有这些副本都已在原域实现。若用实际尖支持读数，T51 还排除了不同来源的所造副本彼此重合。

T40 (1)、T41 的主稳定单线及真低 (4) 逐头组给
$$
   ST_{\mathcal C}
     =\sum_{\alpha\in\mathcal C}{|Z|\over |S_\alpha|}
                                      V_{\lambda(\alpha)}
                       +\sum_\lambda\Delta_\lambda V_\lambda,\qquad
                V_\lambda=\bigotimes_{v\in\Sigma} A_{v,\lambda_v,1}.      \tag{6}
$$
具体地，主项先只写作每头一未知常数。减去第一项后把真低按 T46 (4) 逐份加回。每个真低头转移后仅在所推高的地方头组有支撑，且极端读数一，见 T46 (3)。这些直接资料加上中央部分给每一高端严格源恰一个预言的端件，即 $N_\lambda$。而未知余差自身的读数等于该余差，故正是 (5)。令
$$
  N_{\mathcal C}=\sum_\lambda N_\lambda,\quad
  m_{\mathcal C}=\sum_\lambda m_\lambda,\quad
  \Delta_{\mathcal C}=\sum_\lambda\Delta_\lambda .
$$
今后只须证明实际总数的上界 $m_{\mathcal C}\le N_{\mathcal C}$，便已同时解出该层所有头组。


## 4　没有域相位输入的上界

仍取连通物理中心。按 T34 §三 选择一座保像塔，塔顶原参数处处未歧。每一步要么次数 $p$，要么次数 $n$ 素于 $p$ 且 $|W|\mid n$。后一项总可安排。先把原来局部指定的小素幂字按循环单射放入任意足大相应素幂群，再添加其它素部使 $|W|\mid n$。每个素部按 T13 取一处满惯性新点，不必共用同一个点。各点对原来源均未歧，这些惯性提升的积给一个共同几何 $\delta$，循环值生成全群。不同的局部指定同时按中国剩余合并，取 $n$ 的二部足大满足 T13。对 $p$ 次按 T34 的 Artin–Schreier。此时 T37 和 T40 使用原域迹字，无需额外的局部大阶可提升性。为使所有先前位置行为可控，加入这些位置为指定点即可。

塔顶原限制类 $\mathcal C'$ 处处未歧，T43 由原球严格线得 $m_{\mathcal C'}=N_{\mathcal C'}$。此处只取实际维数，不涉及任何自同构在该线上的归一。欲沿一步 $E/F$ 降回，设上域已知该式。以下 $M_E$ 是所有严格候选共同球弱类的**实际**端件总空间，选相容的泛迹字，维数 $m_{\mathcal C'}$。

若为 $p$ 次，由 T47 (2) 有
$$
                 m_{\mathcal C}=\operatorname{Tr}(\theta|M_E)
                                    \le \dim M_E=N_{\mathcal C}.
$$
不需统一的严格源数量界。$p>|W|$ 保证延拓唯一，两个 $N$ 相同。

若为 $n$ 次，列出所有限制到 $\mathcal C'$ 的普通下域弱块 $\mathcal C_0$，包括所求的 $\mathcal C$。每一块均有 (6)。应用 T40 (2) 的极端泛母读数，并选联合回返幂列使有限个紧相位都趋一，得
$$
    \sum_{\mathcal C_0\to\mathcal C'}
            \left(\sum_{\alpha\in\mathcal C_0}{|Z|\over|S_\alpha|}
                                    +\Delta_{\mathcal C_0}\right)
                         =|Z|\,\operatorname{Tr}(\theta|M_E).             \tag{7}
$$
端线的回返定义沿 T33、T37、T47，有限阶即足够。对上域每份严格来源 $\beta$，所有下端延拓按 $S_\beta$ 的共轭类索引，因 $S_\beta$ 指数除 $n$，见 T40 (3)。相应分母为 $|C_{S_\beta}(c)|$，故上式首项总和恰为
$$
           \sum_{\beta\in\mathcal C'}\sum_{[c]\subset S_\beta}
                  {|Z|\over |C_{S_\beta}(c)|}=|Z|N_{\mathcal C'}.
$$
而 $\operatorname{Re}\operatorname{Tr}(\theta|M_E)\le\dim M_E=N_{\mathcal C'}$，所以
$$
         0\le\sum_{\mathcal C_0\to\mathcal C'}\Delta_{\mathcal C_0}\le0 .
$$
左端的非负由对**全部下域延拓**在原域的 T51 留数保证。于是每份缺额都为零，特别 $m_{\mathcal C}=N_{\mathcal C}$。这一步还反推出真实域作用在 $M_E$ 上为恒等。

归纳到原域，由 (5) 得每头缺额为零，(6) 即 (4)。再按 T40 (1)、T46 (4) 加回真低，得到 (2)。由 T51 及实际端点总数的相等，(3) 和尖余区分同时得证。

## 5　闭合真低节点归纳

现在同一根数的物理中心可能不连通，按 T44 取正规补全。只需在这类节点证明 (4)，不主张真实未平均普通张量公式。对补全的每份命中弱类，前两节说明新参数均满足 (1)。用 T44 (2) 取得伴随平均，取相应地方半单头组的极端泛母读数。正规补全在商环面方向取纤维平均，Jacquet 的幺根不变，端件维数按 T46 §四 不变。这个论证可逐份原头组使用，因任何局部补全半单头限制后推到唯一半单头。具体地，母标准诱导在整限制下是相应的整诱导，全部母温件的限制由其局部对应的正规补全相容性控制，故任何目标高头组外的读数为零。等价地用 L08 的同一整限制及局部全测试转移。

所以每份 $\alpha$ 在所对应的地方头组的伴随平均端件读数恰为
$$
           \frac1{|Y_\beta|}
              =\frac{|L_\alpha|}{|\mathcal S_\alpha|},\qquad
     \mathcal S_\alpha=S_\alpha/Z,\quad L_\alpha=
                        \operatorname{im}(\mathcal S_\beta\to\mathcal S_\alpha),
$$
用 T44 (7)，$\beta$ 为任一补全严格升。此处仍只在候选公式右侧按 $\alpha$ 求和，没有要求真实未平均重数按 $\alpha$ 分组。扣去已知真低 (4) 时，正是 $xZ\in L_\alpha$ 的非中央元参与，逐头组计算与 T46 §四 同样，各余项变成 $1/|\mathcal S_\alpha|$。T41 的主稳定单线给 (4)，闭合归纳。

## 6　覆盖范围与依赖

(1) 包括 $D$ 为秩一、$t_A$ 中央的全部来源，也包括 $D$ 为任意半单型且轴主。允许任意深野及非交换地方有界像，不需弱类严格唯一，不需低端来源不融合。结论仍以 R2939 泛尖副本、T40 全裂比较、T41 主稳定单线、T43 约化球严格线、T44 正规补全等为研究性输入。原轴若在 $D$ 中为非正则 distinguished 轴，T51 (4) 的横截极点消失判据需要更换，不能直接套用。

