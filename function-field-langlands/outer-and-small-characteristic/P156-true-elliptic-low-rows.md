# P156　真后继的椭圆低行、共同中心与几何内积

固定 [P154](P154-ordinary-outer-Whittaker.md) 的模板 $G/k$，图可为任意外图，暂只取好素数。记 $D=\widehat G,\ K=D_{\rm der},\ E=Z(K),\ C=Z(D)$。令 $\Phi$ 为完整椭圆温头，按需要扭到有界 Weil 部分有限像。令

$$
 C_0=C_K(\Phi),\quad A=C_0/E^\Gamma,\quad
 s\in C_0-E,\qquad L=C_D(s).
$$

这里 $\Gamma$ 为整个实际图像。低物理群为 $H$，反除 [O025](O025-marked-finite-sections.md) 的截面得到完整低头 $\Psi$。因 $L$ 连通，$C_L(\Psi)=C_D(\Phi)\cap L$，低头及资料均椭圆。低图允许有额外的置换及除截面所需的中心字。

**归纳假设。** 所有较少正根的 P101 模板在本特征下已有完整椭圆头上的正整系数稳定行，平方范数为有效分量群阶，泛唯一且泛读数一。任何有限多个椭圆严格头的实际离散表上，椭圆强正则集稳定虚行是这些行的直和。无需当前 $G$ 的任何非环面包假设。本篇只处理真后继的椭圆头，各槽的素数仍好，因根系为扩图的真子系，见 [P093 §二](P093-split-good-prime-generic.md)。

## 1　完成低群而不改泛读数

对 $H$ 取 [N046](N046-induced-kernel-accounting.md) 的诱导环面核 $P$ 扩张 $H^+\to H$，导群 $S$ 单连。按 [S006 (22)](S006-neutral-fibre.md) 置

$$
 U=Z(S),\quad
 B=(S\times D_0)/U,\quad J=(H^+\times D_0)/U,\quad
 D_J=(Z(H^+)\times D_0)/U .
$$

$D_0,Q=D_0/U$ 诱导，$B$ 是模板积。$J/S=(H^+/S)\times Q$，有

$$
  1\to H^+\to J\to Q\to1,\qquad
  1\to D_0\to B\times D_J\to J\to1 .                              \tag{156.1}
$$

不要求把 $U\to D_0$ 延至 $Z(H^+)$。这里 $D_J$ 是环面，不一定诱导。

从 $H$ 到 $H^+$ 先用对偶嵌入，真实物理核字平凡。由 N046 (46.1)，相应的完整头在这两层的有效分量群相同。确 $Z(\widehat{H^+})^\Gamma\to\widehat P^\Gamma$ 满，可将任何中央化元调入 $\widehat H$。标记、中央字和有理轨按该文 §三四 同步。$H^+$ 头可升到 $J$。若先取有限像 Weil 头，中央核 $\widehat Q$ 置换，乘法缺陷用 [P149 §一](P149-vector-D-auxiliary-spherical.md) 的 Shapiro 论证消去。为直接构造有限阶集合升，对任一有限子群的全逆像，连通核为环面，模掉该核的扭点后障碍在有限群作用的有理向量空间中，一次、二次上同调均零，故可取乘法误差在扭点的升。轴由导群等源提升，中央交换差在扭点中，或由 $SL_2$ 向环面无代数字直接消去。无界次数先按 [P096 §一](P096-saturated-local-tower.md) 处理椭圆头的幺正未歧扭。有限像提升之间和其它幺正提升之间只差共同商字。

$J(k)=B(k)D_J(k)$，因第二个核为诱导环面。故在指定 $D_J(k)$ 中央字后普通不可约表和 $B(k)$ 上相容的表逐一相同。对偶上为 $\widehat B,\widehat D_J$ 在 $\widehat D_0$ 上的纤维积，指定两份参数且公共投影相同，即指定 $J$ 上唯一严格类。确分别取对齐共轭者，其到 $\widehat D_0$ 的差在 $\widehat D_0^\Gamma$，而 $Z(\widehat B)^\Gamma$ 满到该环面，因目标连通且 Lie 代数可平均。相同论证给有效中央化群不变。这样 $J$ 上各提升的稳定行由归纳假设得到。其稳定性直接在共同伴随页读，因 $D_J$ 为中心，$B(k)$ 已满到伴随群。中央字分离和 $B$ 的多头直和也给混合稳定直和。有限乘积及限制标量按逐槽的普通张量和诱导参数在一个返回槽上的评价，保留相同断言。

在第一个箭头，$J(k)\to Q(k)$ 满，因 $J/S$ 为直积而 $S$ 一次消失，且 $Z(\widehat J)=\widehat{H^+/S}\times\widehat Q$。故升头作为 $Q(k)$ 字的稳定子 $X$ 满足

$$
             1\longrightarrow A_J\longrightarrow A_{H^+}
                                      \longrightarrow X\to1 .
$$

确由下方中央化元取升读交换差，中心在不动部仍满，故没有另一个中央商。$J(k)/(H^+(k)D_J(k))$ 有限。确 $Z(H^+)$ 为 $Z(H)$ 的诱导环面核扩张，故光滑，$D_J(k)\to Q(k)$ 的像开，余紧按次数格。令 $R$ 为整限制矩阵，$\widetilde L$ 为 $J$ 的归一稳定行。用有限交换商的 Clifford 计算，

$$
             \|R\widetilde L\|^2
                 =\sum_{\eta}\langle\widetilde L,\eta\widetilde L\rangle
                 =|X|\,|A_J|=|A_{H^+}|.
$$

第一和在上式有限商的全字群上取。每个 $X$ 元都在其中，因保持完整头即保持实际中央字。其余扭后标记不同，故离散正交。给定下方实际成员，按 N005 可先提到 $J$，再扭商字对齐参数。稳定行是 $R\widetilde L$，与所用提升无关；有限指标诱上及转置限制按 [O024 §三](O024-general-tempered-stable-lines.md) 最后两段得混合稳定直和。具体地，椭圆稳定系数在 $J(k)$ 的伴随搬运轨上恒定，因稳定类相同且该搬运保严格头。先按中心分开，沿 $H^+(k)D_J(k)$ 诱起再投到给定提升，就是转置限制，按限制的单轨等重该映射在上述轨常数上单。故任一固定低头的此种行只能是一维，混合的行亦逐头分开。此处用的是有限实际商，未假设 $p\nmid|U|$。

退去 $P$ 得到

$$
          L_{H,\Psi}>0,\qquad W(L_{H,\Psi})=1,\qquad
          \|L_{H,\Psi}\|^2
                  =|C_L(\Psi)/Z(L)^\Gamma| .                       \tag{156.2}
$$

这里正性是每一实际件系数为正整数。泛与限制相容因三层共同幺根。退核和整限制的全测试稳定性亦可先在每一头用 [P141](P141-outer-positive-weak-Jacquet.md) 的上行与混合唯一性对齐，再按 [P057 §§一二](P057-stable-central-descent.md) 的小开片及卷积读取；下文仅在强正则开集使用。泛测试 (154.1) 同样适用此行。确在 $J$ 上可将 $B\times D_J\to J$ 的中心核 $D_0$ 先加厚，$B$ 槽用 P138，$D_J$ 槽只读足小中央概率。更直接地，$T_J\to T_{\rm ad}$ 有截面，因 $B$ 的标准环面有截面，$J(k)$ 满至伴随群，标准环面一次虽未必消失但其到群一次的核为零，由 $B\times D_J\to J$ 及 $H^1(k,D_0)=1$ 得出。故 P154 中加厚的标准环面测试按中央核上升后分成 $B$ 标准管和中心概率，坐标可在共同伴随方向选取。只读 $B$ 的同一份幺根泛数。

## 2　只在强正则集先定义各行

令 $X_{\Phi,\bar s}(f)=L_{H,\Psi}(g)$，其中 $g$ 是 [N049](N049-outer-strong-regular-identity.md) 的有序伙伴。此泛函目前只在共同强正则集定义，不要求已知属于普通温特征标的张成空间。则

$$
 \begin{split}
   \langle X_{\Phi,\bar s},X_{\Phi',\bar s'}\rangle_{\rm ell}
       &=\mathbf1_{\Phi=\Phi',\ [\bar s]=[\bar s']}
                                        |C_A(\bar s)|,\\
   \langle X_{\Phi,\bar s},V_{\rm st}\rangle_{\rm ell}&=0,\qquad
                  \lim_m X_{\Phi,\bar s}(f_m)=1 .                 \tag{156.3}
 \end{split}
$$

第一式对相同中央字计算，不同字先分开。第二式对任一椭圆稳定且可积配对的高行成立，末式用 P154 的共同测试。

为说明第一式无需预知高端增强，只用 [O041 §§二三](O041-outer-ordered-Euler.md) 的有理框计算。低稳定行已由 (156.2) 取得，匹配环面在高端的有理基页由 N041 给。各高椭圆页的差字为 $s$ 在共同对偶环面模 $C^\Gamma$ 的像，非幺，故与稳定行正交。两份同字框的实际升差在 $E^\Gamma$，因为共同整环面的 Weil 搬运都逐点固定相应升，正是 O041 (41.5) 的交换差为幺。低出射的环面改扭同步搬运低行，可在 (156.1) 上先升到对偶中心连通情形，中央字相容后退核。于是非零交项只来自同一低完整头。按 O041 同一有理 Cartan 的 Weyl 分母消去，所得范数为

$$
    [Z(L)^\Gamma:C^\Gamma]\,|\mathcal A_\Psi|\,
                                        |C_L(\Psi)/Z(L)^\Gamma|.
$$

其中 $\mathcal A_\Psi$ 是有序低框搬运中保持低头的群。由保低头者可在 $L$ 内调齐整份 $\Phi$，有正合列

$$
   1\to C_L(\Psi)/C^\Gamma
        \to C_A(\bar s)\to\mathcal A_\Psi\to1 .
$$

这里 $C_D(\Phi)/C^\Gamma=A$，由 [P095 §四](P095-cyclic-elliptic-lifts.md)。故上式恰为所需数值。低端平方可积及有理框有限保证各配对收敛。这只取 O041 中普通椭圆部分，没有调用其非离散列的 Euler 配对结论。
