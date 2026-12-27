# L84  添一份单项式 \({\rm GL}_d\) 使高群及局部筛均分裂

本条给 L82 (222) 需要的参数识别。沿 L79–82，\(d\) 为 \(2,3\)，\(Z(K)\) 阶 \(d\)，\(\widehat B_*=(K\times D)/\Delta\mu_d\)。取 \(E/F,\Gamma^+\) 如 L81，固定 \(\delta:\Gamma\to D[d]\) 以 \(\Gamma^+\) 为核。假设目标 \(\beta:\Gamma\to\widehat B_*\) 为椭圆算术标记且
\[
                              \delta\beta\sim\beta .                  \tag{230}
\]
若所选弱类没有这样的成员，则 (222) 为空。若要按 \(S\) 上局部头筛出一份非空贡献，可取该份中满足 (230) 的成员起始。

在分裂物理端取 \(q:B_*\to\mathbb G_m\) 为交换商，选同构使 \(D=\widehat{\mathbb G}_m\) 经 \(q^\vee\) 嵌入。因此令
\[
     H=\{(b,g)\in B_*\times{\rm GL}_d:q(b)=\det g\},
       \qquad
     \widehat H=(\widehat B_*\times{\rm GL}_d)/
                        \{(c,c^{-1}I):c\in D\}.
\]
\(H\) 分裂且导群单连。根之外的一个连通中心由 \(Z(\widehat H)\simeq D\) 在对偶端表示，物理中心一般不连通。记 \(\widetilde K=K\times{\rm SL}_d\)。其到 \(\widehat H_{\rm der}\) 的核是
\(\{(z,z^{-1}I):z\in D[d]\}\)。

## 1  辅助矩阵

取 \(\lambda:\Gamma^+\to\mu_p\) 使
\[
                         V={\rm Ind}_{\Gamma^+}^{\Gamma}\lambda
\]
在每个 \(P_v\)，\(v\in S\)，含全部对角 \(\mu_p^d\)。确取 L81 §2 (220) 证明中取商到 \(\mathbb T[p]\)**以前**的一份字即可。这里 \(p>d!\) 且 \(\mu_p\) 在系数域中。\(S\) 非空。\(V\) 不可约，有限像；在循环陪集代表的幂给出的基下为单项式矩阵。其在 \(\Gamma^+\) 上为相异的 \(d\) 条字，乘以 \(\Gamma/\Gamma^+\) 的角色不变。因对角 \(\mu_p^d\) 的像已满，任何 \(\xi V\sim V\) 必满足 \(\xi|_{\Gamma^+}=1\)。确在每个 \(\Gamma^+\) 元上原来的 \(d\) 个特征根都是 \(p\) 次根，故 \(\xi\) 值也在 \(\mu_p\)，而行列式又给 \(\xi^d=1\)。于是
\[
       Y(V)=\langle\delta\rangle,\qquad
       Y(V_v)=\langle\delta_v\rangle\quad(v\in S).
                                                                       \tag{231}
\]
后一式在 \(v\) 全裂时表示平凡。实际上只要 \(\lambda\) 阶 \(p\)，各局部等式便成立，含全部对角的条件另用于下节。

## 2  全域投影表的还原

记 \(\alpha_0=[\beta,V]\) 为投影至 \(\widehat H\) 的参数。每一高弱伴 \(\alpha\) 在 \({\rm PGL}_d\) 上的投影均与 \(\bar V\) 整体共轭。
证明。先在 \({\rm PGL}_d\) 的伴随模用 Chebotarev 及半单性，两份全域线性模同构。故投影有同一核，且有限像相同至抽象同构。 \(\bar V\) 的像是
\[
                   A\rtimes C_d,\qquad A=\mu_p^d/\mu_p ,
\]
其第二因子循环置换，因一个生成元升的 \(d\) 次幂为标量。两份在 \(A\) 上逐元同类，用 L82 §2 的有限环面对齐及 \(p>d!\) 可逐点对齐。于是生成元升在第二份必正规化对角环面，作同一个置换，差一个对角元。该置换在射影对角环面上没有正维不动点，故 \(1-\rho\) 满，按对角共轭消去差。并且
\[
          C_{{\rm PGL}_d}(\bar V)
            =(\mathbb G_m^d/\mathbb G_m)^{C_d}
                           \simeq \mu_d
\]
作用在 \(V\) 上正为 (231) 的全部扭字。这里用 \(A\) 的中央化群就是射影对角环面，由同一有限格计算可知。

对齐射影投影后，\(\alpha\) 有唯一逐点表达
\[
                               \alpha=[\gamma,V].
\]
因为第二坐标固定，第一坐标不再有标量歧义，故 \(\gamma\) 是真实同态，连续性也由中心纤维积的代数同构保证。它在 \(\widehat B_*\) 中逐元半单共轭于 \(\beta\)。在 \(\Gamma^+\) 上，任何使 \(V(g)\) 共轭于自身倍数的标量同时为 \(p\) 次及 \(d\) 次根，故为一。在其它陪集，标量属于 \(\mu_d\)，每个都在 \(\beta(g)\) 上可由 (230) 实现。
反过来任意高弱伴给一份 \(\alpha\)。因此有等价
\[
   \mathcal E_{\rm w,H}(\alpha_0)=
               \mathcal E_{\rm w,B_*}(\beta)/\langle\delta\rangle .
                                                                       \tag{232}
\]
这里商作用是对严格来源乘字，而非预先假设各份均被固定。

在任意 \(v\in S\) 上，两份 \(r_v([\gamma,V]),r_v([\beta,V])\) 在 \(\widehat H\) 下共轭，当且仅当 \(r_v(\gamma),r_v(\beta)\) 在 \(\widehat B_*\) 下共轭。确同时共轭需要的标量差是一条字，必须为 \(V_v\) 的自扭；由 (231)、(230) 在目标上可以吸收。半单化不影响结论，因为 \(V\) 有限像，局部联合半单化亦由两坐标的分别半单化给出。此处的**坏点整头**检验没有把逐元共轭当成同时共轭。

## 3  分量与权

写 \(S_\gamma=C_K(\gamma)\)，\(Z=Z(K)\)，
\(Y_\gamma=\{\xi\in\langle\delta\rangle:\xi\gamma\sim\gamma\}\)。
设 \(\alpha=[\gamma,V]\)，则
\[
 \mathcal S_\alpha=C_{\widehat H}(\alpha)/Z(\widehat H),\qquad
      1\longrightarrow S_\gamma/Z\longrightarrow
                \mathcal S_\alpha\longrightarrow Y_\gamma
                    \longrightarrow1 .                               \tag{233}
\]
确取 \((s,g)\in\widetilde K\) 的代表。两边的交换差分别为同一 \(\xi\) 与其逆，故得最后的映射。给定 \(\xi\)，第二槽的实施者在射影群中唯一，由不可约性；第一槽恰是 \(S_\gamma\) 的一个陪集，模其中心 \(Z\)。

若取与 \(\delta\) 相应的指定非幺频率，则只有被固定的 \(\gamma\) 留下。这些在 (232) 中逐份各一次，且 \(|\mathcal S_\alpha|=|S_\gamma|\)。此时指定频率上的每个二槽实施者在 \({\rm GL}_d\) 中正则半单，因为它是各循环本征线上的等比对角阵，公比本原 \(d\) 次根。一槽中央化群为 \(D_4 T_2\)（三次）或 \(E_6 T_1\)（二次）时，第一槽的 \(s\) 模 \(Z\) 与高参数的合格轴 \(x\) 一一对应，由 L79 (215) 或 cc9/R3112 首段。于是
\[
  \sum_{[\alpha]\in\mathcal E_{\rm w,H}(\alpha_0)}
     \frac{1}{|\mathcal S_\alpha|}
       \sum_{\substack{a\in\mathcal S_\alpha\ {\rm 指定频率}\\
                       {\rm 指定轴类型}}}
                       h(\gamma,x_a)
   =\sum_{[\gamma]\sim_{\rm w}\beta}
                  \frac1{|S_\gamma|}\sum_{x\ {\rm 合格}}h(\gamma,x).
                                                                       \tag{234}
\]
两边可同时加 \(S\) 上上述头筛。若取 \(h=1\) 并去掉指定轴类型，则每份固定 \(\gamma\) 给 \(1/d\)。该等式说明 L82 (222) 可以在一个**分裂的**高根节点计算。尚须用全域稳定展开，证明 (234) 左侧在实际误差 \(h\) 下消失。
