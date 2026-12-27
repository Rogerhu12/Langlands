# T44　从普通离散谱的纤维积分计算正规补全平均

这里不使用严格 excursion 对真实剩余谱的先验分块。按实际层给出 R2190 的普通弱类版本。$H$ 分裂连通约化，$C=Z(H)$ 可不连通且 $p\nmid|\pi_0 C|$，$D=C^\circ$。选分裂环面 $R\supset C$，令
$$
 B=(H\times R)/C,\qquad Q=R/C=B/H,
$$
商中 $C$ 反对角嵌入。$B$ 物理中心为 $R$。固定 $D$ 的有限阶中心字及一份 H 球弱类 $\mathcal C$，条件如 T40。普通平均可另按 $C$ 的完整中心字 $\omega$ 分开。固定 $\omega$，取 $R$ 的有限阶自守字 $\chi$ 延拓之，存在性沿 cc9b/R2019 §一 的紧商延拓。所有表示均指实际离散谱，包含尖与剩余。

## 1　公式

令 $\alpha$ 遍历 $\mathcal C$ 的全部严格源，$\beta$ 是到 $\widehat B$ 的任一中心投影有限的 Arthur 提升。使用 cc9b/R1878、R2019 对有界部的分裂中心提升。轴从 $\mathrm{SL}_2$ 唯一提升，与有界部通勤，因为交换差是到中央环面的代数字。延拓存在性只用有界部完全可约，不要求它在 $\widehat H$ 单独椭圆。由正规补全的对偶投影，$\beta$ 仍模中心椭圆、纯零、惯性有限。其 $R$ 中心字限制到 $C$ 只依赖 $\alpha$，记 $\omega_\alpha$。若 $\omega_\alpha=\omega$ 可取 $\chi_\beta=\chi$。详见第 3 节。

定义
$$
        Y_\beta=\{\xi:Q(F)\backslash Q(\mathbb A)\to\mathbf C^\times
                        \mid \xi|_{R(\mathbb A)}=1,\quad
                                      \xi\beta\sim\beta\}.
$$
用连通中心的普通公式作输入，要求它在各所需 $B$ 球弱类上给出
$$
                        T_{B,\mathcal B}=\sum_{[\beta]\in\mathcal B} M_\beta ,
                                                                         \tag{1}
$$
其中张量普通虚行 $M_\beta$ 按 $Q$ 自守字扭转相容，支于相应局部半单头，且按普通不可约张量在固定层取值。该式只需弱类等式。则
$$
 \boxed{\quad
       T_{H,\mathcal C,\omega}^{\rm av}(f)=
         \sum_{\substack{[\alpha]\in\mathcal C\\\omega_\alpha=\omega}}
                 {1\over |Y_\beta|}\operatorname{Tr}
                                     (f,M_\beta|_{H(\mathbb A)}).
           \quad}                                                       \tag{2}
$$
整限制意指在有限多个位置取实际整限制的局部迹，其余留原超特殊单位。容许在好处提升另有中央分歧，先以商环面字在当地扭去，限制相同。本条的证明不从球弱类公式反推某一份严格参数已经给一个实际直和分量。

## 2　中心商和紧纤维

选分裂环面截面 $s:Q\to B$。存在性因 $B$ 的分裂极大环面到 $Q$ 的核是 $H$ 的连通分裂极大环面。令
$$
 P=Q(F)\operatorname{im}R(\mathbb A),\qquad
                   X=P\backslash Q(\mathbb A).
$$
$X$ 为紧全不连通交换群。确 $R\to Q$ 在剩余环面格取 Smith 形后为各坐标 $d_i$ 次幂和若干被忽略的自由环面，$p\nmid d_i$。取幂在各 idèle 类群的紧次数零部分像闭，在次数格有限指数，故 $P$ 闭。又有
$$
                 Q(F)\cap\operatorname{im}R(\mathbb A)
                                      =\operatorname{im}R(F).           \tag{3}
$$
逐坐标为一个有理数字若处处是 $d_i$ 次幂则全域为该次幂。说明这里在一般 $\mu_d\not\subset F$ 时也无 Wang 障碍。对 $f\in F^\times$ 取一根 $z$，在常数扩张 $F'=F(\mu_d)$ 上 Kummer。若 $F'(z)/F'$ 非平凡，Chebotarev 取在 $F'$ 全裂而在 Kummer 非全裂的处即矛盾。否则 $z\in F'$，$\operatorname{Gal}(F'/F)$ 循环，取 Frobenius 为生成元的好处，由当地有根知该元在全部根上有不动点，故 $F$ 已有根。得 (3)。

投影
$$
        B(F)R(\mathbb A)\backslash B(\mathbb A)\longrightarrow X
$$
在 $x$ 的纤维用 $b_x=s(q_x)$ 识别为 $H(F)C(\mathbb A)\backslash H(\mathbb A)$，即 $h\mapsto h b_x$。确 (3) 说明在同一 $Q$ 坐标上相差的左作用恰来自 $H(F)C(\mathbb A)$。带 $\chi$ 的函数在此纤维正是带 $\omega$ 的函数。选可测截面，按商量逐层积分，得到上述 Hilbert 空间的直积分。更具体地在 $B=H\rtimes s(Q)$ 上取乘积 Haar，$s(Q)$ 在 $H$ 上共轭保量。先按 $H(F)C(\mathbb A)$ 取商，剩余的左群按 (3) 正投到 $P$，给 $Q(\mathbb A)$ 的左平移，同时对纤维作保量同构及单位模标量。该投影为局部紧群的同构，可由连续双射及可数个紧集覆盖的开映射定理得到。于是按 $P\backslash Q(\mathbb A)$ 再积分就是所述分解。

## 3　完整中心扇与商字

两个严格 $\widehat B$ 提升在对齐 $\alpha$ 后只差 $\widehat Q$ 值的算术字，故其 $\omega_\alpha$ 相同。若 $\chi_\beta$ 与 $\chi$ 同限于 $C(\mathbb A)$，其比给 $P/Q(F)$ 的字，因 (3) 良定义。此字连续，因前段的闭像描述。它延至 $Q(F)\backslash Q(\mathbb A)$ 的有限阶字。可先在次数零紧开上取使字平凡的足小开群，再在离散有限生成交换群上延拓有限阶字，逐 Smith 因子取单位根。扭转即得指定 $\chi$。此后可调字群恰为 $\widehat X$，其中每一份离散字有限阶。由类域互反与中心环面对应，这些字与算术有限阶字一致。

各局部 $\beta_v$ 在 $\alpha_v$ 未歧时可用商字去掉额外惯性。确 $\beta_v(I_v)\subset\widehat Q$ 中央，故给惯性的字对 Frob 不变，可在 $W_v$ 上以 Frobenius 取一作延拓。按局部类域论即得断言。没有假设这些局部扭转必须同时来自同一全域字。

## 4　选取紧开和有限个平均点

先固定 $f=\otimes f_v$，原有限集 $S$ 以外球单位。将 $\chi$、各所取 $\beta$ 的例外处补入 $S$，仍在新加处保留 $H$ 球单位。$f$ 的紧支撑写法与中心协变写法可由中央投影互换。取
$$
                  Q_0=\prod Q_{0,v}\subset Q(\mathcal O_{\mathbb A})
$$
为紧开，在 $S$ 取足小使 $Q_{0,v}\subset\operatorname{im}R(F_v)$，而 $s(q)=rh$ 可取 $r$ 使 $\chi_v(r)=1$，$h\in H(F_v)$ 落在 $f_v$ 左右不变的开群中。可取 $r,h$ 在分裂环面，因为 $p\nmid d_i$，在主单位幂映射可逆。其它处先取整个 $Q(\mathcal O_v)$。

可在另外有限多个好处缩为 $\operatorname{im}R(\mathcal O_v)$，使
$$
                       Q_0\cap P\subset\operatorname{im}R(\mathbb A).
                                                                         \tag{4}
$$
确若 $a\in Q(F)$ 落在 $Q(\mathcal O_{\mathbb A})\operatorname{im}R(\mathbb A)$，则各坐标全部赋值被相应 $d_i$ 整除，模 $\operatorname{im}R(F)$ 只有有限种，由曲线 Picard 群的 $d_i$ 挠点及有限常数域得出。对各非平凡类取一新好处不属局部像，按第 2 节 Chebotarev 可避开任何既定有限集合。于是 (4) 成立。在这些新增处 $Q_0$ 上的相应 $h$ 皆整，$r$ 整，故同样令 $s(Q_0\cap P)$ 在 $f$ 的像上为一。

记 $X_0$ 为 $Q_0$ 在 $X$ 的像，$Y=(X/X_0)^\vee$。另选若干好处 $U$，避开以上全部位置，使它们的 $Q(F_v)$ 同时满到 $X/X_0$。这是对有限个非平凡的 $Y$ 字用类域论 Chebotarev 逐一检出。通过 $s$，此映射也经实际伴随商
$$
                \prod_{v\in U} H_{\rm ad}(F_v)/\operatorname{im}H(F_v)
                       \longrightarrow X/X_0
$$
满射，因为 $R$ 为分裂环面，$B(F_v)\to H_{\rm ad}(F_v)$ 满，$H$ 和 $R$ 在右端投影平凡。加上 R1974 所需的其它平均处，可全放在以上避开集之外。

## 5　有限层等式及真实离散部分

在 $B$ 的固定中心字空间取算子
$$
                f^+=\pi_B(f)\,e_{s(Q_0)} .
$$
按半直积坐标这是实际光滑紧支测试，两个算子通勤。在 $S$ 由选择，在其余处由整分裂环面共轭保持球单位得通勤。固定 $s(Q_0)$ 是按 $X/X_0$ 取有限多份纤维，在每份上取 $s(Q_0\cap P)$ 的固定条件。这可在每个陪集选 $b_x$ 后，由右平移定义所有点上的函数；一致性恰为固定条件，Haar 量归一后为等距。代表可用 $U$ 上的分裂环面。由 (4) 及前节，固定条件在每份纤维的 $\pi_H(f^{b_x})$ 像上自动成立，其中 $f^{b_x}$ 为取 $b_x$ 共轭或逆共轭的函数，约定取与 $h b_x$ 一致者。确 $q\in Q_0\cap P$ 给 $s(q)=rh$，取 $r,h$ 在相应环面，因而 $h$ 与 $b_x$ 通勤。

在 $S$、新增缩群点和 $U$ 以外，$f^+$ 的单位部分正是 $B(\mathcal O_v)$ 概率单位，因 $B(\mathcal O_v)=H(\mathcal O_v)s(Q(\mathcal O_v))$。在那里插入 $H$ 球算子时，其在 $B$ 球向量的作用即以 $\widehat B\to\widehat H$ 投影的 Satake 读数。这在未歧完整主系上由 $B(F_v)=H(F_v)P_B(F_v)$ 和共同幺根的主系限制得到，球子商用球不变量正合性。对应纤维上的作用正为 $H$ 球算子，因 $b_x$ 在这些点为一。

因此可在两边同时取原普通弱类全部球特征。其一侧只含真实离散谱。确任一好点球值已在 $H$ 上排除连续谱，在固定 $B$ 中心字下，从 $B$ 处球商到 $H$ 处球商的投影在所取扇上有限。因为 $\widehat B\to\widehat H\times\widehat R$ 的核有限，取相容 Weyl 商亦有限。故 $B$ 的连续谱也没有这些本征向量。反方向，$B$ 离散谱中推高球特征符合者的相应纤维皆在 $H$ 的离散部分。按几乎处处的弱类定义，可以把球插值作在原例外集合之外，T36 给出每个未列入例外集合且有球线的位置必与指定值相符。若在本段固定算子前要先取一个有限层，可把 $f$ 写在共同左右紧开不变量上，$\pi_H(f^{b_x})$ 亦同。故比较只涉及有限维联合本征空间。得到等式
$$
 \sum_{\mathcal B\to\mathcal C,\ \chi_\mathcal B=\chi}
                          T_{B,\mathcal B}(f^+)
                 =\sum_{x\in X/X_0} T_{H,\mathcal C,\omega}(f^{b_x})
                 =|Y|\ T_{H,\mathcal C,\omega}^{\rm av}(f).            \tag{5}
$$
第二个等号要验证同一陪集的不同代表读数相同。若两者 $Q$ 坐标相差 $Q(F)\operatorname{im}R(\mathbb A) Q_0$，所作伴随共轭依次由有理 $B(F)$、中央 $R(\mathbb A)$、$H(\mathbb A)$ 及 $s(Q_0)$ 给出。有理共轭在实际 $H$ 商上实现，保持固定中心字和几乎处处球值，在好处整共轭保持球算子。$H(\mathbb A)$ 的作用为内共轭，$s(Q_0)$ 保持原 $f$，且可选环面代表相互交换。故伴随有限群的全平均沿上述满射恰给均匀陪集平均。这里从未把同一处不同顶点的球向量视作一条相同的线。

## 6　逐份候选的限制读数

现在代入 (1)。按 $H$ 严格源分组是对 (1) 右侧**规范虚行清单**的代数求和，不是在左侧真实迹上作未知的严格投影。给定 $\omega_\alpha=\omega$，其提升中取一份指定 $\beta$。所有其它同中心字提升为 $\beta\xi$，$\xi\in\widehat X$，重复恰由 $Y_\beta$ 给出。证明
$$
      \operatorname{Tr}(f^+,M_{\beta\xi})=
        \begin{cases}
          \operatorname{Tr}(f,M_\beta|_H),& \xi\in Y,\\
          0,& \xi\notin Y .
        \end{cases}                                                     \tag{6}
$$
在 $S$ 内 $Q_0$ 已足小且在当地 $R$ 的像中，所有扭字在其上平凡，$s(Q_0)$ 在 $f$ 的像上恒一。在新增缩群点也同样。其余处 $\beta$ 未歧，$H$ 测试是球单位。对半单头为 $\beta_v$ 的任一 $B$ 不可约 $\pi$，
$$
                         \pi^{H(\mathcal O_v)}=\pi^{B(\mathcal O_v)} .
$$
确左侧由 $s(Q(\mathcal O_v))$ 作用，任一有限阶特征可延至 $Q(F_v)$。扭去此字便有球向量，故其完整半单头未歧。原头也未歧，因 $\widehat Q$ 注入 $\widehat B$，判惯性为一可知所扭字在整点上平凡。故等式成立。于是 $M_{\beta\xi}$ 的 $B$ 球单位迹非零只能在 $\xi_v$ 未歧时，且此时恰为原限制读数。得 (6)。同一惯性论证说明 $Y_\beta\subset Y$，因为 $\xi\beta$ 严格同构必在 $\beta$ 的未歧处也未歧，其余缩群方向在 $R$ 像内全部平凡。因此所有互异提升的总读数恰为 (6) 第一行乘 $|Y|/|Y_\beta|$，代 (5) 即得 (2)。

(5) 也保证没有漏掉其它完整 $\omega$。对任一真实 $H$ 张量，取球以外的非零紧开不变量并取伴随平均，非负且恒等项非零。由 (5) 有一实际 $B$ 命中者。其全局提升投给某个 $\alpha$，故 $\omega=\omega_\alpha$。在有限张量层内从一开始也只能有有限多个实际 $\omega$。

## 7　中央化群的解释

记 $K_H=\widehat{H/D}$、$K_B=\widehat{B/R}$，$S_\alpha=C_{K_H}(\alpha)$，$Z_H=Z(K_H)$，$\mathcal S_\alpha=S_\alpha/Z_H$，补全上同记。$K_B$ 为 $K_H$ 的导单连覆盖。则
$$
              1\longrightarrow\mathcal S_\beta
               \longrightarrow\mathcal S_\alpha
                  \longrightarrow Y_\beta\longrightarrow1.           \tag{7}
$$
确 $x\in S_\alpha$ 提到 $K_B$，它与 $\beta$ 的交换字在 $\widehat Q$ 且在 $K_B$，因而有限并给 $\widehat X$ 的字；在轴上必平凡。换升不变，对 $Z_H$ 平凡，因为任何中央元的升仍中央。核恰为取自 $S_\beta$ 者，中心的全部升正是 $Z(K_B)$。反向，任一全域自扭的实施共轭可先去 $\widehat B$ 的中央部分，在 $K_B$ 取代表，投影就在 $S_\alpha$。由相同计算，
$$
 xZ_H\in\operatorname{im}\mathcal S_\beta
       \ \Longleftrightarrow\
    \alpha\text{ 因子化于 }C_{K_H}(x)^\circ Z(\widehat H)^\circ .
$$
确 $K_B$ 上单个半单元的中央化连通，投影给右侧。反之在此连通群上与给定升的交换差取值在有限核，故必平凡。这是 R2903 的资料筛选，在此保留完整 Arthur 轴。
