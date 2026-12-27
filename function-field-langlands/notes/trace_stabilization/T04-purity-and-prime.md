# T04　由权二排除残余单幺降轨道，并同时选择次数与系数素数

目标是把纯参数的真实坏处单幺惯性纳入有序驯变形。下列两个论证分别处理局部降轨道和整体 Selmer 群。尤其不能把“在特征零换系数时 WD 不变”当作“在剩余特征中秩不降”。

## 1. 假设与来源

设 $X/\mathbf F_q$ 为光滑射影几何连通曲线，$U=X-S$，$S$ 有限非空，$j:U\hookrightarrow X$，$q=p^f$，$p$ 为奇素数。令 $\widehat G$ 为分裂单连通单群，给定连续、几何 Zariski 稠密的 $\widehat G$ 型算术参数，除 $S$ 未分歧。先假定每个坏处真实惯性像均单幺。用 [Böckle–Harris–Khare–Thorne，§6，Prop.6.4–6.7](https://arxiv.org/pdf/1609.03491) 取包含原参数的稠密相容系及 Galois 数域 $K$。除一个 Dirichlet 密度零集外，在 $K$ 完全分裂的大素 $\ell$ 上有整模型 $\sigma_\ell$，其算术像为 $\widehat G(\mathbf Z_\ell)$。几何剩余像亦为 $\widehat G(\mathbf F_\ell)$，因算术与几何之商交换且此有限群在大 $\ell$ 下完美。

对任一有限列非平凡不可约代数表，复合后的表示都不可约且行列式有限，故 [L. Lafforgue 的函数域 $\mathrm{GL}_n$ 对应，Cor. VII.5 与 Th. VII.6](https://doi.org/10.1007/s002220100174) 给纯零、真实局部 WD 相容及其纯性。可取一份忠实表（必要时有限个不可约之和）和伴随表。这样几乎处处 Frobenius 的相容性经 $\mathrm{GL}_n$ 强重数一给所有坏处 WD 数据相容。特别地没有在换素数时添上有限惯性。下文只需这些相容性与剩余几何像在伴随表没有不变量。

## 2. 残余单幺不降

给 $\mathfrak g_\ell=\operatorname{Lie}(\widehat G)_{\mathbf Z_\ell}$ 伴随作用，$M=\mathfrak g_\ell\otimes\mathbf F_\ell$。在一个坏处 $v$，取几何 Frobenius $F_v$，令 $N$ 为惯性生成元的对数，作为李代数元素，采用 $F_v N F_v^{-1}=q_v^{-1}N$。可在固定忠实矩阵表示内定义 $\log$ 和 $\exp$。对 $\ell$ 大于矩阵维数及所需有限分母，对数为整且在李代数中，指数和对数在所涉单幺与幂零矩阵上互逆。

把 $\mathfrak g_\ell$ 按 $F_v$ 的 Weil 权作分次，记 $(\mathfrak g_\ell)_a$。具体先扩张数域使所有根有定义，再排除不同权的特征多项式因子结式的有限素数。于是分次在整数环上由互素多项式投影得到，不用假设 Frobenius 已半单。括号保持权，$N$ 属于 $-2$ 次，非退化不变配对将第 $a$ 次和第 $-a$ 次对偶。特征零纯 WD 的单幺权过滤给
$$
       [(\mathfrak g_\ell)_0,N]\otimes\mathbf Q_\ell
       =(\mathfrak g_\ell)_{-2}\otimes\mathbf Q_\ell .
$$
若约化后 $[M_0,\bar N]\ne M_{-2}$，取配对的非零零化向量 $Y\in M_2$。不变性给 $[Y,\bar N]=0$，故 $M^{I_v}$ 中出现权二的 Frobenius 特征值的约化。

另一方面几何全局不变量为零给出注入
$$
 \bigoplus_{s\in S(\overline{\mathbf F}_q)} M^{I_s}
       \hookrightarrow H^1_c(\bar U,M).                           \tag{1}
$$
左侧的 Frobenius 在 $v$ 的各几何提升之间轮转，故若上述 $Y$ 存在，右侧的 $\mathrm{Fr}_q^{\deg v}$ 也必须出现 $F_v$ 权二特征值的约化。右侧的整系数提升没有基变换问题。$H_c^2(\bar U,M)=0$ 由对偶和几何不变量为零，故整系数 $H_c^2$ 为零。$H_c^0(\bar U,M)=0$，故 $H_c^1$ 无挠且约化给 (1) 的右端。由全局迹公式其特征多项式是 $L(U,\operatorname{Ad}\sigma,T)$，与 $\ell$ 无关，仅含权至多一的根。因而与固定 $v$ 的局部权二特征值的相应结式非零。只需再排有限素数就得矛盾。结论为
$$
                         [M_0,\bar N]= M_{-2}.                    \tag{2}
$$

解释 (2) 的轨道含义。权分次来自幂零元的关联 $\mathrm{SL}_2$ 的对角协权，允许将其符号取成 $N$ 的权为 $-2$。使此论断在约化后仍可使用的一种办法是取固定分次的 Chevalley 模型。特征零出现的分次共轭型有限。对所有大 $\ell$，分次在有限自由整李代数上定义 $\mathbf G_m$ 到 $\operatorname{Aut}(\mathfrak g_\ell)$ 的态射，由分次的括号关系得到。在分裂简单李代数上这个自同构群的单位分支为伴随群，结论由特征零延展，排去有限素数。对严格 hensel 整数环，分裂环面共轭把协权搬到标准极大环面，分次与泛纤维有相同权型。于是 $Z_{\widehat G_{\rm ad}}(\mathbf G_m)$ 在 $M_{-2}$ 的轨道于 $\bar N$ 处微分满，轨道开。特征零同型的一个整三元组约化后在大素数也有开轨道，因为满秩小行列式非零。仿射空间中开轨道唯一。因此 $\bar N$ 与同型三元组的约化共轭，特别地惯性不变量维数保持。这个一般论证也可先只用下面较简单的主单幺版本。

**主单幺版本。** 此时只需看 $M_{-2}$。它为负简单根空间之和，$M_0$ 为 Cartan，(2) 使每个简单根坐标均非零，故 $\bar N$ 正则。也可直接用伴随表示的分次线性代数。主 $\mathrm{SL}_2$ 在伴随表的所有不可约段均有奇长度。第 $-2$ 次及第零次维数均为秩。由 (2) 及开轨道可知残余中心化子的维数恰为秩。

## 3. 中延拓与两个 Selmer 群

仍排除有限素数。由上节，(1) 左边是整系数局部不变量的真实约化。因此
$$
 \det(1-T\mathrm{Fr}_q\mid H^1(\bar X,j_*M))
 =\overline{\det(1-T\mathrm{Fr}_q\mid
                 H^1(\bar X,j_*\operatorname{Ad}\sigma_\ell))}.     \tag{3}
$$
这也可在紧支长正合列上直接相除。右边约化前的逆根记 $\lambda_1,\ldots,\lambda_m$，由相容性固定且纯权一。扩大 $K$ 使其全在 $K$。对几何连通的常数扩张 $X_n/\mathbf F_{q^n}$，若
$$
               q^n=1,\qquad\lambda_i^n=-1\quad\bmod\ell,          \tag{4}
$$
则 $H^1(X_n,j_*M)$ 和 $H^1(X_n,j_*M^\vee(1))$ 均为零。事实上几何零次不变量为零，Hochschild–Serre 把这两个群分别化为几何一次群的定点。用不变配对 $M\simeq M^\vee$，Tate 扭在 $\mathrm{Fr}_q^n$ 上为一，故两群的算子都无特征值一。这里的两个群正是所有指定点取未分歧切条件的 Selmer 和对偶 Selmer。加任意个原未分歧点、在这些点仍要求切条件未分歧，群不变。

## 4. 同时取 $\ell$ 和 $p$ 不整除的 $n$

下述小引理与群无关。设 $K/\mathbf Q$ 有限 Galois，含 $\mu_p$ 与上述权一数。可找到**正密度**的完全分裂有理素数 $\ell$，以及 $p\nmid n$，满足足以代替 (4) 的条件 (6)。可按需在考虑前扩大 $K$。

选 $a$ 使 $2^a$ 不整除 $f[K:\mathbf Q]/2$，可把 $a$ 再取大。置 $K_0=K(\mu_{2^a})$。在 $K_0^\times/K_0^{\times 2^a}$ 中由 $q,\lambda_i$ 生成的子群上，赋值
$$
                         q\mapsto 1,\qquad \lambda_i\mapsto-1     \tag{5}
$$
是良定义的特征。若 $q^c\prod_i\lambda_i^{b_i}$ 在 $K_0$ 中为 $2^a$ 次幂，由于 $K_0/K$ 在 $p$ 上不分歧，原来在 $K$ 中每个 $p$ 处的估值均被 $2^a$ 整除。对 $K/\mathbf Q$ 取范数，$p$ 进估值为
$$
              f[K:\mathbf Q]\left(c+\tfrac12\sum_i b_i\right).
$$
这用每个 $\lambda_i$ 的所有复共轭的绝对值均为 $\sqrt q$。于是 $\sum b_i$ 偶，证得 (5)。Kummer 对偶给扩张 $K_0(q^{1/2^a},\lambda_i^{1/2^a}:i)$ 的一名 Galois 元，作用由 (5) 指定。

为控制 $p$ 部，令 $P_\infty=\mathbf Q(\mu_{p^\infty},p^{1/p^\infty})$。其 Galois 群为标准仿射群 $\mathbf Z_p\rtimes\mathbf Z_p^\times$。可见 $p$ 在无穷分圆域中没有 $p$ 次根，因为 $\mathbf Q(p^{1/p})$ 非正规而任意有限分圆子域均交换正规。因此在含全部 $p$ 次幂单位根的域上逐层 Kummer 次数全满，且可取固定相容根的分圆自同构提升。取 $b$ 充分大，则固定全部 $p^{1/p^r}$、对单位根取 $1+p^b$ 次幂的元固定 $K_0\cap P_\infty$。它给有限扩张
$$
               K_0(\mu_{p^{b+1}},p^{1/p^b})/K_0
$$
的元素。该扩张是 $p$ 幂次扩张，与上述二幂次扩张线性无关。合并这两个指定元素。在正规闭包上取一个延拓，由 Chebotarev 得正密度的 $\ell$，在一个选定的 $\ell$ 上方素处实现该元素。其在 $K_0$ 上为恒等，且 $v_p(\ell-1)=b$。置
$$
                           n=\frac{\ell-1}{2^a p^b}.
$$
则 $p\nmid n$，$q^{p^b n}=1$，$q^{2^a n}=1$，因此 $q^n=1$。同时 $\lambda_i^{p^b n}=-1$，故 $\lambda_i^n$ 可能带 $p$ 幂根因子，却一定**不等于一**。这是足以使第三节两个 Selmer 群消失的实际条件。若要字面 (4)，在 $p$ 部有限域再加入所有 $\lambda_i^{1/p^b}$ 并要求固定它们，需另验与分圆作用的相容。本文只使用较弱条件
$$
                   q^n=1,\qquad \lambda_i^n\ne1 .                \tag{6}
$$
若这些 $n$ 有界，则固定有限个 $q^n-1$ 被无穷多个不同素数整除，矛盾。所以 $n$ 可无界。最后从正密度集扣除 BHKT 的密度零例外和上文有限例外。这里没有假设 Sophie Germain 素数猜想，也不需在任一固定常数层上指定剩余素数。

## 5. 用法

后续 T05 只用条件 (6)。正则单幺分支的变形将用到 $q^n=1\bmod\ell$ 与整单幺元约化正则。常数扩张下降要用真正的扭迹，不能直接断言上层与下层普通维数相等。

