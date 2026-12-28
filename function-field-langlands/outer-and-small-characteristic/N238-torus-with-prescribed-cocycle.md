# N238　同时实现给定交换差与全域内型的辅助环面

本篇证明一个独立的构造引理。它让换域时的刚性配对能通过普通环面上同调比较。交换差不必逐处为零，中心不要求光滑。以下 $k$ 是全局函数域，$\Gamma_k$ 是绝对 Galois 群。

**修订说明。** 后续 [P290](P290-preserving-global-class.md) 给出更短也更强的证明，主线采用该版本。具体由一次常数扩张令各分解群的核阶被 $e$ 整除时，已同时有 $N_vh_v=0$ 和 $\prod_{g\in D_v}c(g^{-1})(h_v)=1$。可删去下文多项式、$v_*$ 及所有初值的选择，直接取 $u_v=1$。再按 [Borovoi–Kaletha 引理 4.3.1](https://arxiv.org/pdf/2303.04120#page=38) 保留原全域和零余不变代表的各个上方点，则无需伴随局全单射。该版本适用于任意半单单连导群。下文保留最初的构造作为允许另一种分解群选择的证明。

## 一　命题及格约定

令 $D$ 为准裂、单连、绝对几乎单的群，$C=Z(D)$，$A=\pi_1(D_{\rm ad})=\operatorname{Hom}(X^*C,\mathbf Q/\mathbf Z)$，$E=\operatorname{Hom}(A,\mathbf C^\times)$。因此 $E$ 是对偶导单连盖的中心。设给定

$$
                  a\in H^1(k,D_{\rm ad}),\qquad
                  c\in Z^1(\Gamma_k,E).
$$

则存在一份环面 $P$、嵌入 $C\hookrightarrow P$、记 $\bar P=P/C$，使

$$
 \begin{aligned}
    &\exists\,b\in\widehat{\bar P},\qquad
         \sigma(b)b^{-1}=c(\sigma)
                     \quad\text{经 } E\hookrightarrow\widehat{\bar P},\\
    &a\ \text{来自 }H^1(k,L),\qquad
             L=(D\times P)/C_{\rm diag}.
 \end{aligned}                                                     \tag{238.1}
$$

这里 $C_{\rm diag}$ 由 $(z,z)$ 嵌入。第一行可要求 $b$ 有限阶，等式逐个余圈值成立。第二行没有预选一份只在对偶群上存在的标记。它给的是通常意义下的有理代数群挠子。

构造上需给一份整格 $M$ 和等变满射 $l:M\to A$。令 $X_*(\bar P)=M,\ X_*(P)=\ker l$。对偶格正合列的余项为 $\operatorname{Ext}^1_{\mathbb Z}(A,\mathbb Z)=X^*C$，故恰给所需的群概形嵌入。$L_{\rm der}=D,\ L/D=\bar P$，从而 $\pi_1(L)=M$，投到 $\pi_1(D_{\rm ad})$ 的箭头为 $l$。确取极大环面，在 $D_{\rm ad}\times\bar P$ 下两余标的有限障碍必须相等，恰对应对角商。由此固定全部符号。

## 二　局部类及一个额外位置

取有限 Galois 扩张 $K/k$，使 $A$ 的作用和余圈 $c$ 均经 $\Gamma_0=\operatorname{Gal}(K/k)$。局部 $a_v$ 对应 $A_{\Gamma_{0,v}}$ 中的元素。选有限多处 $S$ 和各处的 $h_v\in A$，使它们代表所给局部像，且

$$
                            \sum_{v\in S}h_v=0
                                     \quad\text{在 } A.             \tag{238.2}
$$

确先取所有非平凡处任意升。由 [Borovoi–Kaletha，定理 5.5.10、备注 5.5.11 及局部化](https://arxiv.org/pdf/2303.04120#page=63)，其和在 $A_{\Gamma_0}$ 为零，因而在 $A$ 中为有限个 $(\gamma-1)h$ 的和。逐项在新好处用 Chebotarev 取指定 Frobenius 并选上方点，在该处放入负的该项。它在该局部余不变群为零。若有限群为零，命题显然，以下容许 $S$ 为空。

置 $e=\exp A$。先把 $K$ 扩成与 $k$ 的一次常数扩张的合成，常数扩张次数同时被 $e\,|\Gamma_{0,v}|\deg(v)$ 整除，$v\in S$。在 $v$ 上这份常数扩张的局部次数是总次数除以它与 $\deg(v)$ 的最大公因数，故新分解群到旧分解群的核阶被 $e$ 整除。在以下记号中以 $K_1$ 指合成域，$n_v$ 指新分解群阶。于是新分解群的范数算子在 $A$ 上为零。此步不可直接从 $A$ 有限推出。

选正整数 $N$ 被各 $en_v$ 整除。选 $v_*\notin S$ 在 $K_1$ 中全裂。取首一 $N$ 次多项式，在 $S$ 各处完全分裂且根互异，在 $v_*$ 处整且模极大理想可分不可约。确两种条件都在系数上给非空开集，前者由局部域无限和简单根的 Hensel 引理，后者由有限域不可约多项式，最后用弱逼近。取 $K'$ 为其分裂域同 $K_1$ 的合成，$\Gamma=\operatorname{Gal}(K'/k)$。于是

$$
       |\Gamma_v|=n_v\ (v\in S),\qquad
       \Gamma_{v_*}\simeq C_N,\qquad h_{v_*}=0 .
$$

根的总数可以被 $p$ 整除。此法不需要预定的循环扩张具有若干指定的分裂点。

## 三　商格无挠

写 $S'=S\cup\{v_*\}$，$D_v=\Gamma_v$，$N_v=\sum_{\sigma\in D_v}\sigma$。为每个 $v\in S'$ 置一份生成元 $m_v$，令

$$
 M_0=\left(\bigoplus_{v\in S'}
          \mathbb Z[\Gamma]m_v/\mathbb Z[\Gamma]N_vm_v\right)
                \bigg/\mathbb Z[\Gamma]\Big(\sum_{v\in S'}m_v\Big).
                                                                    \tag{238.3}
$$

各个括号内的直和项是自由阿贝尔群，因为每个左陪集只施加一个全一向量的关系。末商也是自由阿贝尔群。对任一域 $B$，考察从 $B[\Gamma]$ 到括号内各项张 $B$ 后的对角映射。核是

$$
             \bigcap_v B[\Gamma]N_v
                    =B[\Gamma]^{\langle D_v:v\in S'\rangle,\ {\rm right}} .
$$

事实上 $B[\Gamma]N_v$ 恰为系数在每个左陪集上恒定的向量。即使 ${\rm char}(B)\mid |D_v|$，仍是同一描述。故核维数为所生成子群的指数，与 $B$ 无关。按 Smith 标准形，整映射的非零初等因子皆一，商无挠。

规定 $l(m_v)=h_v$。它在上述关系上为零，因 (238.2) 及
$N_v h_v=0$。后一式由第二节的常数扩张及 $h_{v_*}=0$ 保证。若 $l$ 尚非满，将 $M_0$ 与有限多份 $\mathbb Z[\Gamma]$ 直和，另把自由生成元分别映到 $A$ 的一组生成元。记所得自由整格为 $M$。

## 四　余圈和挠子同时提升

在自由生成元上先给

$$
                  b(gm_v)=u_v\,c(g^{-1})(h_v)
                            \qquad(g\in\Gamma).
$$

余圈关系保证

$$
    b(\sigma^{-1}g m_v)/b(gm_v)=c(\sigma)(g h_v).
$$

故只要检查每一条生成关系的 $b$ 值为一，所有平移关系因 $l$ 在其上为零而自动成立。对 $v\in S$ 取

$$
            u_v^{n_v}=\prod_{g\in D_v}c(g^{-1})(h_v)^{-1}.
$$

可取 $u_v\in\mu_{en_v}$。于是 $u_*=(\prod_{v\in S}u_v)^{-1}$ 满足 $u_*^N=1$，以之为 $u_{v_*}$ 同时消去 $N_{v_*}m_{v_*}$ 和 $\sum_v m_v$ 两条关系。额外自由项同样按该公式定义，初值取一而不需任何关系。故 $b\in\widehat{\bar P}=\operatorname{Hom}(M,\mathbf C^\times)$ 满足 (238.1) 第一行。

对 $K'/k$ 的各 $v\in S'$ 取决定 $D_v$ 的上方点 $\dot v$。令

$$
             y=\sum_{v\in S'}m_v[\dot v]\in M[V_{K'}]_0 .
$$

下标零表示系数和零，由 (238.3) 成立。范数 $N_\Gamma y$ 在每个轨上为零，因其相应坐标正是 $N_vm_v$ 的搬运。故 $y$ 在余不变中代表挠元。由同一 [Borovoi–Kaletha 定理](https://arxiv.org/pdf/2303.04120#page=63)，它给 $H^1(k,L)$ 的一份类。局部化到 $v$ 时其像为 $[m_v]$，投到 $H^1(k_v,D_{\rm ad})$ 为 $[h_v]=a_v$，在其余位置为零。由 [S013 §四](S013-refined-centralizers.md) 的伴随群局全单射，得到 (238.1) 第二行。

这里还可直接核对最后的单射。在 $E$ 上图像为循环群时，处处零的一次类在图核上是由 Chebotarev 检出的零同态，膨胀来源又由一处图生成元检出。唯一非循环图 $S_3$ 对 $D_4$ 中心 $E=\mathbf F_2^2$ 的一次群为零，因为其正规三子群无不变量且阶可逆。于是对偶的 $H_1$ 余核为零，按 [同文推论 7.3.3](https://arxiv.org/pdf/2303.04120#page=83) 得所需单射。证毕。

## 五　作用范围

本引理只为一份给定的 $a,c$ 选择一份 $P$。若要同时处理有限多份 $c$，次数 $N$ 和整格都不依各 $c$ 的取值，只需起始 $K$ 同时截断它们。第一行有相应的多份 $b$，第二行可用同一份挠子。并未要求 $P$ 为诱导环面，亦未要求 $L$ 的任何对偶参数提升定理。
