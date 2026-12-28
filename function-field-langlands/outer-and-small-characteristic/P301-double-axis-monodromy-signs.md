# P301　同一局部单值的三种用途及相对全域符号

核 [N229](N229-relative-spin-sign.md)、[N139](N139-E6-scalar-return.md) §二三。设 $\mathfrak j=\mathfrak t$，$T$ 为该案的一维低中心，直接读两个正外权之差
$\Delta=(\mathfrak e_6)_{t=1}$。[N133](N133-E6-common-D5.md) 的 $D_5$ 比较群在正权二给相同的 $W_8$，因为 $(2e_0,2,0)$ 对根 $(b,0,1)$ 的取值仍是二。用 $n$ 表反转陪集上的任意一个真升。记号取局部几何 Frobenius $F$，$F N F^{-1}=q_v^{-1}N$。若 Arthur 对角原取反向，先用该轴的 Weyl 元统一改变方向。

## 一　同时固定所有反转后再取地方分块

本案全域中央化群有连通环面，故不应直接套用只写有限群的 [S013](S013-refined-centralizers.md) §三。令 $A$ 为全域 $T$ 正规化群在伴随方向的像，含所有 $na$ 所需方向。它为环面有限扩张。它在伴随作用下中央化整个 Weil 头和 Arthur 轴，故固定各地方惯性对数，也中央化去幺幂、Frobenius 半单化后的伴随 Weil 作用。将 $A$ 加入 Weil 和 Arthur 轴生成的作用群，所得仍为特征零约化群。确各份两两交换，且有限惯性与半单 Frobenius 的闭包为环面有限扩张。三元组主齐性幺群的特征中心列在各层用线性约化性消去一次类，即有一份同时固定的 Deligne 三元组。它在 $T$ 的中央化母内，投到比较端用同一份。因而下述符号可以对同一 $na$ 的全部地方限制同时计算。

## 二　$\gamma$ 可忘单值，删点的 $L$ 不可忘

在地方用 $V$ 表带外扭变量的 Weil–Deligne 模，先在惯性有限的 Weil 部取 $M=V^I$，置 $J=M/\ker(N|_M)$。用 [Deligne (8.12.2)–(8.12.4)](https://publications.ias.edu/sites/default/files/Number20.pdf#page=72) 的局部公式

$$
           \epsilon(V,N)=\epsilon(V,0)\det(-F\mid J)
$$

在变量已吸入 $F$ 的约定下使用。由于 $N:J\to N M$ 为同构且带权 $q_v^{-1}$，

$$
 \frac{\gamma(0,V,N)}{\gamma(0,V,0)}
    = \det(-F\mid J)
       \frac{\det(1-q_v^{-1}F^{-1}\mid N M)}
            {\det(1-F\mid J)}
    = \det(-F\mid J)\frac{\det(1-F^{-1}\mid J)}
                            {\det(1-F\mid J)}
    =1 .
$$

这里 $V^\vee$ 的单值核对偶于 $M/N M$。以上均为有理函数等式，不是在奇点把零因子分别相除。因此 [N136](N136-outer-Whittaker-flags.md) 的 $\gamma$ 可以在半单头上算，随后仍能用含单值的全域函数方程。

取

$$
        \Delta^{u_v}=\bigoplus_{a,b} E_{ab}\otimes
             \operatorname{Sym}^a\otimes\operatorname{Sym}^b
$$

按 Deligne、Arthur 两轴分解，令 $H=h_D+h_A$。对每串，$H$ 权零向量按权对 $(i,-i)$ 枚举，$X_D$ 在其中只杀 $i=a$ 的一份，若存在。权二向量对应 $(i,2-i)$。逐串相减即有

$$
      m-u=\sum_{\substack{b>a\\ b\equiv a\ (2)}}\dim E_{ab},
      \quad
      m=\dim(\Delta^{u_v})_{H=2},\quad
      u=\dim X_D(\Delta^{u_v})_{H=0}.
$$


分别计入以下三项。

1. 实管比较末尾的 $\mathscr D=L_v(1,V^\vee)/L_v(1,V)$ 仍用半单 $V$。分母中每一极点取 $H=-2$，共有 $m$ 个，分子改外扭 $z$ 为 $-z$，比值极限为 $(-1)^m$。
2. 全 Morse 还原正规 Morse 时，新增的 $U$ 在正负 $T$ 权上各有 $u$ 维。因为只在 $a+b$ 偶时有贡献，重数空间的型对称，固定的 $\mathfrak{sl}_2^2$ 权空间可配任一非退化对称型，故两半正交对偶。$n^{-1}t_A$ 交换两半，块矩阵为 $\left(\begin{smallmatrix}0&C\\ C^{-t}&0\end{smallmatrix}\right)$，行列式 $(-1)^u$。无需 $n^2=1$。与第一项合成的号为 $(-1)^{m-u}$。
3. 删点的 $L_{\Delta,v}(1)$ 必须取**单值核**，其中 Deligne 权只能是 $a$，Arthur 权相应为 $-a-2$。故极阶恰为 $p_{\Delta,v}=m-u$。若错用忘单值的 $L$，例如 $(a,b)=(2,0)$，就凭空多出一个极点。

## 三　全域两端及一次项

由球积分与全域函数方程，取正向扭作用为 $z$。记 $L_\Delta^S$ 为去掉指定各点的完整外模 $L$ 函数。先在一般变元计算，余下的外部标量为

$$
      \frac{L_\Delta^S(z)}{L_\Delta^S(1+z)}
       \prod_{v\in S}\gamma_v(z,\Delta)^{-1}
              =\frac{L_\Delta^S(1-z)}{L_\Delta^S(1+z)} .
$$


使用的是 $\Delta\circ\tau$ 连同 Arthur 对角，坏点计入第二节的第三项。$n$ 和不变配对使该外模自对偶。两份 $C$ 比较中，新增十六根按图成八个双轨，局部归纳常数之比 $\lambda_{k'/k}^{-8}=1$，因其平方为二次字在 $-1$ 的值。分裂处本来无该因子。指定集合外的加法字、分歧和量度取 N139 的约定。

按 Arthur 权 $j$ 写 $W_j=(\Delta\circ\tau)_{h_A=j}$。未作 Arthur 对角扭前是纯零 Weil 模。中间延拓的 $H^i$ 纯权 $i$，在 $s=1$ 只有 $j=i-2$ 能出现特征值 $q^{1+j/2}$。一次项贡献

$$
         \dim P_\Delta,\qquad
         P_\Delta=H^1(\bar X,j_*W_{-1})_{F_{\rm ss}=\sqrt q}.
$$

零次及二次分别来自 $W_{-2}^\tau$ 和 $W_0^\tau$ 的维数，后者由对偶及半单性计算。即使 $W_j$ 本身不是自对偶，二次项仍由 $W_j^\vee$ 的算术不变量对偶给出，维数相同。每个非平凡偶最高权串同时给这两项各一次，奇串两项都无。两项的差为 $\dim\Delta^{\tau,\phi}=0$，因 $\mathfrak j=\mathfrak t$。故

$$
        \operatorname{ord}_{s=1}L_\Delta^S
            \equiv\dim P_\Delta+\sum_{v\in S}p_{\Delta,v}\pmod2 .
$$


由 Arthur 权负一的交错型及曲线一次对偶，$P_\Delta\oplus P_{\Delta^-}$ 是两半相互对偶的正交模。$n$ 交换两半，给 $\epsilon_1(n)/\epsilon_*(n_*)=(-1)^{\dim P_\Delta}$，其余共同权及低群在两边相消。这给全域式

$$
          \frac{E_1}{E_*}
              =\frac{\epsilon_1(n)}{\epsilon_*(n_*)}
                        \prod_{v\in S}(-1)^{p_{\Delta,v}}.
$$

替 $n$ 为 $na$ 也同样。式中没有额外的中央剪切，因低实际母的实施已单独保留。由 [P300](P300-low-label-cross-products.md) 的实际及几何两份线性式，局部符号与上式各自再乘一次消去，得到
$\sum_\pi h(\pi)(F_\pi(q)-L_\pi(q))=0$。
于是 (111.5) 对 $|Q|=2$、$\det(1-q)=2$ 给 $4\sum_\pi h(\pi)d_\pi=0$，非负覆盖检出逐件消失。

**边界。** 这一步是对 N229–231 的符号及传递的独立核算，仍用 [N059](N059-duality-and-oriented-divisors.md) 的纯性和行列式字、N136 的实际局部归一、低群椭圆公式和比较群整数界。对坏处既不假设惯性有限阶与 $p$ 互素，也不令原头的 Deligne 轴为零。
