# L382　只用连通群的等变 KL 过滤

本条至下数条给 L17、L224、L365、L379 一条较短的替代路径。外部几何分级代数结果一概只对连通群使用。非连通情形直接等变化，避免需要不连通定理中若干容易误读的递推与重数公式。以下 KL 指 [Solleveld，arXiv:2106.03196](https://arxiv.org/pdf/2106.03196)，AMS 指 [Aubert–Moussaoui–Solleveld，arXiv:1607.02713](https://arxiv.org/pdf/1607.02713)。

## 1　数据

取复连通约化群 \(H\)，超尖 Levi 数据 \((L_0,T,\iota_0,\eta)\)，其中 \(T=Z(L_0)^\circ\)，\(e_0\) 为三元组的升元，\(\eta\) 为超尖局部系统在 \(e_0\) 处纤维的增强。固定一份抛物 \(P_0=L_0U_0\)。记 \(\mathbb H_0\) 为几何分级 Hecke 代数，\(r'\ne0\)，\(\sigma\) 半单，\(V=\{y:[\sigma,y]=2r'y\}\)，\(C_0=C_H(\sigma)\)，\(D=C_0\times\mathbf C^\times\)。取 KL (2.12) 的固定旗复形 \(K=K_{\sigma,r'}\)。其源由
\[
     (y,gP_0),\quad y\in V,\quad \sigma\in\operatorname{Ad}(g)\mathfrak p_0,
     \quad\operatorname{Ad}(g^{-1})y\in L_0e_0+\mathfrak u_0
\]
给出。\(r'\ne0\) 使 KL 的附加中心方向自动为零。系数沿旗由 \(\eta\) 搬运，\(K\) 为对 \(V\) 作紧支撑直像。同步作用为 \((g,z)y=z^{-2}\operatorname{Ad}(g)y\)。称某单纯 \(C_0\)-等变层为本组，若移位后是 \(K\) 的直和项。同步缩放不改标签，因为稳定子投影到 \(\mathbf C^\times\) 由 \((h_y(z),z)\) 分裂。

**仅用的连通输入。** \(K\) 半单且其直和项由 KL 命题 4.1、定理 4.2 给出，等价于剥去 \(r'h_y\) 后的连通中央化群内取广义 Springer 支撑，再按 \(H\) 共轭为原组。不同组的茎上同调不混合。由 KL 定理 2.5(a)，在 \((\sigma,r')\) 的形式完备化
\[
      \widehat{\mathbb H}_0
           \simeq \widehat{\operatorname{Ext}_D^\bullet(K,K)}.
                                                                     \tag{766}
\]
用 L380 (761) 区分移位中心特征。按 KL (3.15) 与命题 3.5(a)，
\[
                 M_y=H^\bullet(i_y^!K)=E^{H}_{y,\sigma,r'}(\eta)
\]
为未分取分量群的标准模总空间。余茎与标准模间的作用是把同步稳定群单位部等变上同调在 \((\sigma,r')\) 特化得到。下文不用 KL 定理 5.4 或不连通 §4。

## 2　分离中心环面

取 \(A\) 为 \((\sigma,r')\) 的指数像生成的代数环面。它在 \(D\) 中中央，逐点固定 \(V\) 和上式的旗源。取中央等源 \(D_1\times A\to D\)，下文只用复系数，故有限核不改两个拉回物件之间的 Ext。若有外有限群保此数据，令 \(D_1\) 的中心在有理余特征上取共同不变补。单位部内自同构自动保持这一选择。

因为 \(A\) 连通、逐点固定旗源，所用局部系统在这份作用下只有平凡等变结构。推前时 \(K\) 遂由 \(D_1\) 的对应物外乘单位层得到。于是
\[
   \operatorname{Ext}_D^\bullet(K,K)=
         \operatorname{Ext}_{D_1}^\bullet(K,K)\otimes H^\bullet(BA).
\]
把后因子在 \((\sigma,r')\in\operatorname{Lie}A\) 取值，前因子保留分次，得到在 \(M_y\) 上的作用。确 \(D_y^\circ\) 同样由 \((D_1)_y^\circ\times A\) 等源覆盖。在 \((D_1)_y^\circ\) 上取零值就是忘记此等变性。可用 L380 的奇偶性验证这一基变换。在 \(K\) 的每个移位单纯直和项上，由其开轨知道移位与支撑维数同奇偶。再由 L380 对对偶 IC 的逐茎奇偶性，得该项的余茎只在偶度。故在点的等变上同调谱序列中没有高微分，沿增广特化就是普通上同调。

## 3　余茎过滤

写
\[
       K\simeq\bigoplus_{\alpha,d}
              P_\alpha[-d]\otimes V_{\alpha,d},
        \qquad V_\alpha=\bigoplus_d V_{\alpha,d}
\]
其中 \(P_\alpha={\rm IC}(C_0y_\alpha,\rho_\alpha)\) 为单纯 perverse 层。对 \(\mathbb H_0\) 的作用先在 (766) 右端计算。把 \(A\) 专门化后，一个 \(D_1\) 等变 \(k\) 次 Ext 元从 \((\alpha,d)\) 到 \((\beta,d')\) 的块来自
\[
                \operatorname{Ext}^{k+d-d'}_{D_1}(P_\alpha,P_\beta).
\]
仅当 \(k+d-d'\ge0\) 才可能非零，等号时只在 \(\alpha=\beta\) 有标量。故在 \(M_y\) 上按 \(m-d\) 递减过滤，其中 \(m\) 为余茎总次数。即 \(F^j\) 保留所有 \(m-d\ge j\) 的部分。所有 Ext 元保过滤，取分次恰只留等号块，故
\[
          \operatorname{gr}^j M_y
             \simeq\bigoplus_\alpha H^j(i_y^!P_\alpha)\otimes V_\alpha .
                                                                     \tag{767}
\]
这里 \(V_\alpha\) 是 \(\mathbb H_0\) 的单纯模，且两两不同。事实上任意同一 \(P_\alpha\) 的两个移位副本之间，取相应次数的恒等 Ext 就给矩阵单位。投到 \(\bigoplus_\alpha\operatorname{End}V_\alpha\) 是满射。对角部分过 \(H^*(BD)\) 的作用恰在 \((\sigma,r')\) 取值，故完备化不改变这些单位能被 \(\mathbb H_0\) 命中。原余茎上的作用也只需在这一点读：\(D_1\) 部分的正次系数忘等变后为零。因而不必在无限级数中任意交换次数和。不同直和分解间的换基是 \(K\) 的零次自同构，它和逆都保上述过滤，故过滤不依分解。

若 \(d_y=\dim C_0y\)，中间延拓的余茎条件给 \(H^j(i_y^!P_\alpha)=0\) 对 \(j<d_y\)，在 \(j=d_y\) 只可能来自自身轨道。于是
\[
           M_{y,\rho}=\operatorname{Hom}_{\pi_0(C_0)_y}(\rho,M_y)
                    \twoheadrightarrow V_{(y,\rho)}
\]
正是标准的简单商，按 KL 定理 3.2 与其标号相符。作用于 \(H^j(i_y^!P_\alpha)\) 的稳定群与 \(V_\alpha\) 的分级 Hecke 作用交换。逐点 Verdier 对偶给总重数为带对偶标签的茎重数。

**等变性。** 允许有限外群搬运 \(\sigma\)、\(y\)、\(P_0\) 和给定的等变局部系统，并以单位模的射影标量复合。凡固定 \(\sigma\) 的搬运，(766) 的各步由旗、含参数特征类的限制及局部化给出，自然相容。对连通 Hecke 生成元该断言也可直接验证。多项式来自底旗超尖轨同步稳定子的有理字和缩放，因此按所给线性作用搬运。简单反射为次数零，其搬运与目标同名反射满足同一交叉关系。取差并模去分次变量 \(r\)，按半直积知差只能是该反射的标量倍。次数零在模 \(r\) 时不变。代回原式，交叉关系中 \(c_s r\ne0\)，故差为零。

(767) 是保过滤的等式，故兼容所有上述搬运。两套分解不需共同选定。\(V_\alpha\) 可具体取各次 perverse 上同调中 \(P_\alpha\) 的重数空间之和，其自然作用正给 (767) 的等号块。若 \(P_\alpha\) 自身给了一份外稳定子等变结构，则外群对 \(V_\alpha\) 的作用按
\[
                      f\longmapsto U_K f U_{P_\alpha}^{-1}
\]
读取，余茎因子保留 \(P_\alpha\) 上的作用。换一份外等变结构时两个因子相消。

最后在有限运送群下，余茎的总表示与茎的总表示同构，不只维数相同。确开纤维及搬运可同时幺正化。若为射影作用，先把乘数改在有限单位根内并取相应中心扩充。于是 \(\mathbb D P_\alpha\simeq\overline{P_\alpha}\) 等变成立，先在开轨由 Hermitian 型给出，再取中间延拓。逐点 Verdier 对偶及有限群幺正化给
\[
        H^j(i_y^!P_\alpha)
          \simeq \big(\overline{H^{-j}(i_y^*P_\alpha)}\big)^\vee
          \simeq H^{-j}(i_y^*P_\alpha).                             \tag{768}
\]
对被置换的多份开轨亦可在每个轨道稳定子上选定再搬运。式 (768) 只用于有限稳定群表示的同构类，不声称有一个无选择的茎到余茎层态射。
