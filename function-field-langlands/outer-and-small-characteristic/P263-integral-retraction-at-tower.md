# P263　塔顶的整回缩、变字和模素数尖点的提升

补 [P091 §二三](P091-unipotent-generic-count.md) 及 [N206 §三](N206-split-AW-every-root.md)。检验原 R182 §二、R187、R190 §二三 在底特征 $2,3$ 的适用性，并给同余块内排除新模尖点的加强。以下 $p$ 是曲线特征，$L$ 是辅助剩余素数，二者严格分开。群分裂且中心为环面。

## 一　排除只在原曲线上作

用 [P262](P262-arithmetic-companions-and-coefficients.md) 取原曲线上的伴随表示相容系。算术简单项均绝对不可约，行列式有限。取公共数域。[Drinfeld 命题 E.10.1 及其证明](https://arxiv.org/pdf/1509.06059#page=54) 排除的是有限多个系数位，证明中若有无穷多反例即取无穷子列导出矛盾。没有密度子列与指定圆分序列不相交的问题。原一维项是非平凡有限阶字。令 $r$ 为充分大的素数，$L\mid 1+q+\dots+q^{r-1}$。因 $r>q$，有 $L\ne r$、$\operatorname{ord}_L(q)=r$，故 $L\ge r+1$。取 $r$ 超过一维项所有阶、原有限排除下界、$|W|$、所用忠实表维数的两倍及固定根数据界。则原伴随剩余半单化无平凡及模 $L$ 圆分组成。

在原参数所有缺点 $S$ 先取惰性未歧 $r$ 次，再取完全驯分歧 $L$ 次。第二轮地方可作，因为此时每处 $q_w\equiv1\bmod L$。每轮由 [P076 §一](P076-solvable-inertia-tower.md) 加新未歧处分歧满，使原标记及模 $L$ 圆分字的**联合像**不变。上面两个排除遂保留，且常数域仍为 $\mathbf F_q$。原参数在给定整格的惯性只经驯 $\mathbf Z_L$，剩余忠实表里的幺幂元被 $L$ 次幂杀掉，故塔顶的指定整代表处处剩余未歧。其余同余代表另用 R190 §三。未在改变后的曲线上重新选择素数。

## 二　排除真 Levi 时不用模素数半单性

塔顶仍记曲线 $X$、缺点 $S$。取 $S$ 上固定紧开层 $K_S$，以外取球层，取与目标相合的中心次数格 $\Xi$。令 $\mathcal O$ 为充分大有限扩张的 $L$ 进整数，$\kappa$ 其剩余域。取 $S$ 外**全部**整球代数 $\mathscr H$ 的剩余极大理想 $\mathfrak m$。这里不在特征零由某一中心字切片。记 $D_{\mathcal O}$ 为整紧支函数，$C_{\mathcal O}$ 为其尖点子格。则有一份 $h\in\mathscr H\setminus\mathfrak m$ 满足

$$
                 h D_{\mathcal O}\subset C_{\mathcal O}.
 \tag{263.1}
$$


逐条核验原 R187。每一真标准 Levi 在有限多个右移常数项中只需固定有限表的层。把该 Levi 的全部尖点函数按中央次数拆片，得到有限维固定周期尖点函数的双向无限列。球作用是有限位移的矩阵 Laurent 多项式。周期空间在特征零分成有限多个球系统，其组成 $\tau$ 对应的次数扭给

$$
 \mathscr H\longrightarrow\mathcal O[X^*(T_{\rm deg})],
       \quad h'\longmapsto
       \left(z\mapsto h'((\tau({\rm Fr}_v)z^{\deg v})_{v\notin S})\right).
$$

这里忽略无效的扭方向，可用覆盖实际次数环面的有限等源。不对球算子的特征向量选整基。所需的整性是特征**值**整，按 Levi 中央权分解后，每一项由固定周期上的相应整 Satake 算子给出。归一化只反演 $p$ 以及添加平方根。可在同一个有限扩张内完成，因固定周期有限维且各球作用在整格上。

对任一 $v\notin S$ 使 Frobenius 半单值落入整环面，扩大一次有限系数域即可。确忠实表的所有权值是单位，因连续紧像。以这一个位置检验，前述 Laurent 环有限于映射的像。其几何映射逐步为环面幂映射、平移、嵌入、Weyl 有限商。在整模型上不必平均 Weyl 群。故若该族核包含于 $\mathfrak m$，由整扩张提升极大理想，得一份剩余扭实现 $\mathfrak m$。Teichmüller 提升次数扭后，相应参数在高群的导伴随表中有一条不动线，来自真 Levi 额外中心。其与整格相交取本原向量给非零剩余不动向量。另一方面各外幂球值同余，由 Chebotarev 与 Brauer–Nesbitt 给出与目标相同的剩余半单化。矛盾。

于是每族均有核元在 $\mathfrak m$ 外。相乘后在每个 Levi 的特征零全部有限周期及其次数扭上为零，在之前的任意切片序列上也为零，因为各矩阵 Laurent 多项式在全部扭处都零。按常数项传递性，以半单秩为指数取幂即得 (263.1)，其中只须在特征零消去，输出整值由球算子本身保证。

## 三　剩余块内无新尖点

固定层有限支撑见 [P261 §一](P261-finite-spherical-cusp-kernels.md)。$C_{\mathcal O}$ 为有限自由且饱和，常数项在 $\mathcal O$ 上按概率测度可定义。球像是整环上的有限代数，按其剩余极大理想作幂等分解。记 $\operatorname{pr}_{\mathfrak m}$ 为作用在整尖格上的相应幂等。由 (263.1)

$$
 D_{\mathcal O}\longrightarrow C_{\mathcal O,\mathfrak m},
 \qquad f\longmapsto
      (h|_{C_{\mathcal O,\mathfrak m}})^{-1}
                       \operatorname{pr}_{\mathfrak m}(hf)
 \tag{263.2}
$$

为整回缩，与 $S$ 处保层的紧群作用交换。

更有

$$
 C_{\mathcal O,\mathfrak m}\otimes_{\mathcal O}\kappa
               \ \simeq\ C_{\rm cusp}(K,\kappa)_{\mathfrak m}.
 \tag{263.3}
$$

右边按全部模 $L$ 尖点函数的球广义块来取。注入由饱和性。任取右侧 $\bar f$，在该有限维块中 $h$ 可逆。先取 $\bar g=h^{-1}\bar f$，将它任意提升到整紧支函数 $g$。则 $hg$ 是整尖点，约化为 $\bar f$。按球块分解，它的其余整分量约化后在右侧其余主分量，故只取 $\operatorname{pr}_{\mathfrak m}(hg)$ 便已足够。得证。这样在目标同余块无需对 P261 矩阵的 Smith 因子作随塔改变的排除。

## 四　同一整格上变字

令 $P$ 为 $S$ 上的抛物整层积，$\theta$ 为 P091 的乘积字，$K_S=\ker\theta$，$C=P/K_S$。此 $C$ 是有限 $L$ 群。若一个点的稳定子在 $C$ 中非平凡，中心格位移由次数排除后，某有理群与共轭紧开群的有限交在 $C$ 中有非平凡像。故有限交含 $L$ 阶元。在物理群的忠实表里必有本原 $L$ 次单位特征根，其最小多项式次数为 $r$，超过表维数，矛盾。因此 $D_{\mathcal O}$ 是自由 $\mathcal O[C]$ 模，(263.2) 说明 $C_{\mathcal O,\mathfrak m}$ 有限投射。因 $\mathcal O[C]$ 局部，为自由模。取特征零后 $\mathbf1,\theta$ 两种字的重数相等。无需另加辅助层。若取 $K_S=\prod_w\ker\theta_w$，同理同时得到所有乘积字的相同重数。

变字等式中的全部特征零分量都允许所有与 $\Xi$ 相合的中心字。若在一开始固定某一份特征零标签或先乘可能含 $L$ 分母的中心平均，则上述证明不适用。两个塔步骤与 R187 没有使用 $p\nmid |W|$。
