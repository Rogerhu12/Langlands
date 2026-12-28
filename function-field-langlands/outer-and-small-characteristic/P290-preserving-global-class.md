# P290　用一份全域余不变代表直接提升内型

独立复核 [N238](N238-torus-with-prescribed-cocycle.md) 的核心。对角商和商格符号成立。还可删去那里第二次多项式造域、额外 $v_*$、伴随局全单射以及逐个 $u_v$ 的选择。以下证明适用于任意半单单连 $D$ 的有限中心 $C$，不要求图群循环或单槽。特别保留特征整除中心阶、分裂域次数被特征整除和野分歧。

## 一　保留全域类本身

记 $A=\pi_1(D_{\rm ad})$，$e=\exp A$，$E=\operatorname{Hom}(A,\mathbf C^\times)$，取有限 Galois 域 $K_0/k$ 同时拆开所需格和给定有限表的 $E$ 值余圈。对 $a\in H^1(k,D_{\rm ad})$，由 [Borovoi–Kaletha 定理 5.5.10、备注 5.5.11](https://arxiv.org/pdf/2303.04120#page=63) 在函数域上的函子双射，选一份

$$
             z=\sum_{i=1}^r h_i[w_i]\in A[V_{K_0}]_0,\qquad
             \sum_i h_i=0,
$$

其余不变类就是 $a$。这里 $w_i$ 为互异的**上方点**，同一个 $k$ 的点可以出现若干次。勿先将同一轨上的系数合并到一个点。那种合并在全体余不变模中合法，但在和零子模的余不变中可能改变全域类。

按 [同文 §4.3、引理 4.3.1](https://arxiv.org/pdf/2303.04120#page=38)，更换 Galois 拆域 $K/K_0/k$ 时，上式代表的换域映射把每个 $w_i$ 送到任取一个在其上的 $w'_i$，逆为向下投影。它不是把 $w_i$ 上所有点按局部次数相加的 $H^0$ 映射。故可在 $K$ 上用

$$
                         z'=\sum_i h_i[w'_i]
$$

表示同一 $a$，仍精确保持系数和零。

令 $v_i$ 为 $w_i$ 在 $k$ 上的点，$n_i^0$ 为 $w_i/v_i$ 分解群阶。取 $k$ 的一次常数扩张，次数 $d$ 被各 $e\, n_i^0\deg v_i$ 整除，$K$ 取其与 $K_0$ 的合成。写 $\Gamma=\operatorname{Gal}(K/k)$、$D_i=\Gamma_{w'_i}$，$D_i^0=\operatorname{Gal}(K_0/k)_{w_i}$。自然满射 $D_i\twoheadrightarrow D_i^0$ 的核阶 $b_i$ 被 $e$ 整除，因为 $|D_i|$ 被常数扩张在 $v_i$ 的局部次数 $d/\gcd(d,\deg v_i)$ 整除。若表空可取 $d=1$。写 $N_i=\sum_{g\in D_i}g$。同一个 $e\mid b_i$ 给出两式

$$
  N_i h_i=0,\qquad
  \prod_{g\in D_i}c(g^{-1})(h_i)
       =\left(\prod_{g_0\in D_i^0}c(g_0^{-1})(h_i)\right)^{b_i}=1 .
                                                               \tag{290.1}
$$

后一式利用 $c$ 也已经通过 $\operatorname{Gal}(K_0/k)$，其值的指数整除 $e$。这正是可去 $v_*$ 的原因。

## 二　同一格和对角商

令

$$
 M_0=\left(\bigoplus_i\mathbf Z[\Gamma]m_i/
                         \mathbf Z[\Gamma]N_i m_i\right)
                         \Big/\mathbf Z[\Gamma]\sum_i m_i .
$$

此处每个 $w'_i$ 一份生成元，分解群重复或互为共轭没有影响。逐左陪集商去原始全一向量仍自由。最后的对角映射在任意域 $B$ 上的核为
$\bigcap_i B[\Gamma]N_i=B[\Gamma]^{\langle D_i\rangle,{\rm right}}$，
维数为相同指数。故 Smith 形无非单位初等因子，$M_0$ 是整格。按 $l(m_i)=h_i$ 借 (290.1) 和系数和零给等变映射。另添有限份自由 $\mathbf Z[\Gamma]$ 使 $l:M\twoheadrightarrow A$ 满。每份余圈各取

$$
          b(gm_i)=c(g^{-1})(h_i),\qquad g\in\Gamma ,
$$

新增自由生成元也用各自 $l$ 像代替 $h_i$。该式在 $\sum_i m_i$ 及各 $N_i m_i$ 值为一。余圈律给
$b(\sigma^{-1}m)b(m)^{-1}=c(\sigma)(l(m))$，
因此在关系的全部平移上也为一。得到 $b\in\operatorname{Hom}(M,\mu_e)$，不需更高阶单位根。

如 N238 作 $X_*(\bar P)=M,\ X_*(P)=\ker l$。用函子 $\operatorname{Hom}(-,\mathbf Z)$ 的连接，将
$X^*(P)/X^*(\bar P)=\operatorname{Hom}(A,\mathbf Q/\mathbf Z)=X^*C$。
在 $D$ 的一个极大环面 $T$ 上检验符号。两份余标 $m_1\in X_*(T/C),m_2\in M$ 在有理化后各自唯一提升到 $T,P$。其障碍在 $A$ 中分别为 $m_1\bmod X_*(T)$ 和 $l(m_2)$。在 $(T\times P)/C_{\rm diag}$ 上整，当且仅当两障碍相等。再商掉 $X_*(T)$ 即给 $\pi_1(L)=M$ 且到 $\pi_1(D_{\rm ad})$ 的箭头是 $+l$。对偶环面的有限核因此是 $(e',e'^{-1})$ 型反对角，恰与 N239 一致。此为格上的论证，不调用非光滑中心在可分闭包上点的满射。

在 $M[V_K]_0$ 取

$$
                           Y=\sum_i m_i[w'_i].
$$

其每个单项的 $\Gamma$-范数都为零，因 $N_i m_i=0$。在余不变中 $|\Gamma|[Y]=0$，故 $[Y]$ 给一份 $H^1(k,L)$ 的类。它沿 $l$ 的像是上文的 $[z']$，由 Borovoi–Kaletha 的函子性及换域公式就是原来的**全域** $a$。这直接证明 (238.1)。

**边界。** $P$ 为依赖给定资料的辅助环面，不要求诱导。$b$ 的选择可对给定有限余圈表同时进行，实际 $L$-挠子与表内所取余圈无关。没有从通常 $H^1$ 的同构推出两个刚性 gerbe 间的同构。后一比较只需 N239 的配对。
