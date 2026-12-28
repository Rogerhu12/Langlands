# P101　适合扭椭圆比较的准分裂补全

给任一准分裂半单单连群 $S/k$，包括一般试旋、任意因子置换及任意底特征。存在准分裂连通约化群 $G/k$ 满足

$$
             G_{\rm der}=S,\qquad Z(G),\ G/G_{\rm der}
                                      \text{ 均为诱导环面}.        \tag{101.1}
$$

每个有理 Levi 和每次有限可分换域仍有此性质。因此 [P099](P099-cyclic-twisted-euler.md)–[P100](P100-norm-elliptic-isometry.md) 的群条件不妨碍外图与小特征交叉时的导群选择。这里只说物理群的选择，不声称普通虚行已经沿此补全下降。

## 1　有限中心的整格分解

置 $D=X^*(Z(S))$，图有限群为 $\Gamma$。只须给出正合列

$$
                      0\to P_1\to P_0\to D\to0                     \tag{101.2}
$$

其中 $P_i$ 都是置换格。确对偶即得到嵌入 $Z(S)\to Z_0$ 及商 $A=Z_0/Z(S)$，两环面分别诱导。取

$$
                           G=(S\times Z_0)/Z(S)
$$

用反对角嵌入，即有 (101.1)。此处为乘法型群概形的正合列，绝不要求在所有域值点上满。

按绝对简单因子轨，从返回图诱导格即可，故列出单因子。在图作用平凡时每个循环因子用整数乘法，零群取零格。

* 图在循环中心 $\mathbf Z/n$ 上反演，包括外 $A$、奇数秩外 $D$ 和外 $E_6$。若 $n$ 奇，取 $P_0=P_1=\mathbf Z^2$，图交换两坐标，商映射为 $(x,y)\mapsto x-y\bmod n$，注入为

$$
               \begin{pmatrix}a&b\\ b&a\end{pmatrix},
         \qquad a=(1+n)/2,\quad b=(1-n)/2 .
$$

行列式 $n$，两列均在核中。若 $n$ 偶，令 $m=n/2$，取 $P_0=P_1=\mathbf Z^3$ 交换前两坐标，固定第三坐标，商映射

$$
             (x,y,z)\longmapsto x-y+mz\bmod n .
$$

注入矩阵

$$
                 \begin{pmatrix}m&0&1\\0&m&1\\1&1&0\end{pmatrix}
$$

行列式 $-n$，仍逐列在核中。第三个平凡坐标在偶数情形不能直接从这个构造删去。
* 偶数秩外 $D$ 的两半自旋中心字构成 $\mathbf F_2^2$ 的基，通常的图对合交换两基向量。取两坐标置换格上的乘二。$D_4$ 的任一对合经重命名也属此类。
* $D_4$ 的任意图还可统一取三端点的置换格 $P_0=P_1=\mathbf Z^3$。商映射约化模二再模对角线，所得三端点的像正是中心的三个非零字。注入为 $2I-\mathbf1\mathbf1^{\mathsf t}$，行列式 $-4$，像恰是三坐标同奇偶的格。这同时处理全 $S_3$ 和三次图。

其它非平凡图只已由因子置换给出。(101.2) 因而成立。特别这份证明不使用 $H^1(k,Z(S))$ 有限，此群在底特征整除中心长度时可以无限。

## 2　真母与换域

取标准 Levi $M$ 对应保留的简单根集 $J$。其导群由 $S$ 的相同 Levi 给出，仍单连。中心有正合列

$$
       1\longrightarrow Z(G)\longrightarrow Z(M)
                            \longrightarrow U\longrightarrow1 .
$$

$U$ 是伴随群对应 Levi 的中心，其字格以被删简单根为基，故诱导。确在伴随极大环面，简单根本身给整基，令保留根等于一即可。相同地

$$
        1\longrightarrow U'\longrightarrow M/M_{\rm der}
                            \longrightarrow G/G_{\rm der}
                            \longrightarrow1 ,
$$

其中 $U'$ 是 $S$ 中相应 Levi 的交换商，字格以被删简单根的基本权为基，仍为置换格。这里使用 $S$ 单连。

有限群 $\Gamma$ 的任两置换整格间的一次扩张均分裂。按轨约化到

$$
 \operatorname{Ext}^1_{\mathbf Z[\Gamma]}(\mathbf Z[\Gamma/H],P)
    =H^1(H,P)=0
$$

即可，因 $P$ 在 $H$ 上仍置换，Shapiro 化为有限群到 $\mathbf Z$ 的同态。故以上两份中间环面均诱导。任意有理 Levi 可有理共轭到标准 Levi。换域时限制置换基仍给置换基，故全部断言成立。
