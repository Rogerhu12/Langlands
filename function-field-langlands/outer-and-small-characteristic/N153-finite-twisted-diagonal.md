# N153　扭对角的有限迹与孤立不动点

本条给 [N152](N152-G2-triality-parameter-table.md) 所需的一个迹引理。重点在于通常不为迹类的波包变换。直接交换两个无穷和没有依据。下面在乘两份球函数以后，交换的各项只剩有限多项。

## 一　带整数次数的有限传播

令 $\Lambda$ 为满格，$A=\operatorname{Hom}(\Lambda,\mathbf C^\times)$，$A_u$ 为幺正部分，取概率 Haar。令 $E$ 为有限维内积空间，$E_A=L^2(A_u,E)$。以 $(m,i)\in\Lambda\times\{1,\dots,\dim E\}$ 的单项式向量为正交基。另取带权离散集合 $\mathscr X$，用单位化点基组成 $L^2(\mathscr X)$。设有界算子

$$
                       D:E_A\longrightarrow L^2(\mathscr X).
$$

在一有限维欧氏空间中给出一个有限反射群 $W_0$ 及闭室，$+$ 表取闭室内的轨代表。设 $\iota:\Lambda_\mathbf R\hookrightarrow V_0$ 为线性嵌入，$H:\mathscr X\to V_0$ 在有界集上原像有限。假设

$$
          D_{x,m i}\ne0\quad\Longrightarrow\quad
                         \|H(x)-(\iota m)^+\|\le C.                \tag{153.1}
$$

允许统一改变 $m$ 的符号。

设 $\tau$ 是 $A_u$ 的仿射自同构，写为 $\tau(z)=a\,\tau_0(z)$，其拉回单项式为 $z^m\mapsto a^m z^{r m}$。取

$$
         (L h)(z)=B(z)h(\tau z),\qquad B(z)\in\operatorname{End}E[\Lambda].
$$

假设

$$
               (\iota m)^+\ne(\iota r m)^+
                      \quad(0\ne m\in\Lambda_\mathbf R).           \tag{153.2}
$$

则两侧对角和都只有有限个非零项，且

$$
          \sum_{x\in\mathscr X}(DLD^*)_{xx}
             =\sum_{m,i}(L D^*D)_{mi,mi}.                         \tag{153.3}
$$

确一个非零乘积 $D_{x,ni}L_{ni,mj}\overline{D_{x,mj}}$ 必有 $n=rm+O(1)$，两端折到闭室后相距有界。若 $\|m\|\to\infty$，除以此范数并取收敛子列，单位极限违反 (153.2)。故 $m,n$ 有界，再由 (153.1) 得 $x$ 只取有限值。每行每列亦有限，故有限和可以任意结合。没有把 (153.3) 写成 Hilbert 迹类算子的循环性。

## 二　单次仿射作用的对角

假定 $1-r$ 可逆于实空间。则

$$
        \sum_{m,i} L_{mi,mi}=
              \frac1{|\det(1-r)|}
                       \sum_{\tau z=z}\operatorname{tr}B(z).        \tag{153.4}
$$

确写 $B(z)=\sum_d B_d z^d$，对角贡献恰为 $d=(1-r)m$ 的
$a^m\operatorname{tr} B_d$。方程 $\tau z=z$ 的解是阶 $|\det(1-r)|$ 有限群的挠集。平均 $z^d$ 仅在 $d\in(1-r)\Lambda$ 时非零，且这时正是 $a^m$。得证。这里仿射平移不能从 $\tau$ 中略去。

还可使 $B$ 仅为光滑矩阵。其 Fourier 系数绝对可和，同一式仍成立。下文以球函数清分母，以便第一节中有真实的有限传播。

## 三　带有限搬运的局部公式

设有限群 $R$ 在 $A_u$ 有仿射作用，给出相容的酉搬运 $U_r$，其矩阵有理且幺正轴上正则。约定在纤维上 $U_r(z):E_z\to E_{rz}$。再给正规化此作用的 $\tau$ 及 $U_\tau$。设 $P=|R|^{-1}\sum_{r\in R}U_r$，波包变换 $\mathcal E:E_A\to L^2(\mathscr X)$ 满足 $\mathcal E^*\mathcal E=P$。设 $T(z)$ 是 Laurent 多项式矩阵族，与 $R$ 的运输相容。令 $d$ 为 $R,\tau$ 不变的 Laurent 多项式，幺正轴上复共轭写 $d^*$。要求

1. $D=\mathcal E d$ 满足 (153.1)；
2. $d\,U_\tau$ 为矩阵 Laurent 多项式乘仿射换元，且 (153.2) 对其换元成立；
3. 每个 $\tau r$ 的线性部分没有特征值一。

对另一不变标量 $q\in\mathbf C[\Lambda]$，把
$L=q d\,T U_\tau$
代入 (153.3)。若 $d$ 已同时清掉 $U_{\tau r}$ 的分母，则由 (153.4) 得

$$
 \begin{split}
 \sum_x(\mathcal E \,q d^2d^* T U_\tau\mathcal E^*)_{xx}
   &=\frac{1}{|R|}\sum_{r\in R}
       \sum_{\tau r z=z}
     \frac{(q d^2d^*)(z)\ \operatorname{tr}(T(z)U_{\tau r}(z))}
             {|\det(1-d_{\rm lin}(\tau r))|}.                       \tag{153.5}
 \end{split}
$$

$d_{\rm lin}$ 表明取环面上的对数线性部，分母与取拉回逆方向相同。这里不要求 $T$ 与 $U_\tau$ 交换。具体地
$L D^*D=q d^2d^* T U_\tau P$，
所以只出现一个平均。

若所有被保留的不动点组成 $Rz_0$，$\tau z_0=z_0$，标量 $q d^2 d^*$ 在此轨上为一，余下不动点上为零，(153.5) 简化为

$$
             \frac1{|R_{z_0}|}\sum_{r\in R_{z_0}}
                \frac{\operatorname{tr}(T(z_0)U_{\tau r}(z_0))}
                         {|\det(1-d_{\rm lin}(\tau r))|}.           \tag{153.6}
$$

对每一 $h z_0$ 的求和，用 $h^{-1}(\tau r)h$ 对齐即可。这一步允许有限的次数自扭，只用点稳定子。

## 四　$D_4$ 的位置条件

按 N152 后两行，$\iota$ 为 $A_2$ 型 Levi 的中心次数空间嵌入 $D_4$ 实 Cartan 空间，$W_0=W(D_4)$。由图试旋搬到另一母，再用 Weyl 元搬回，得 $r$。对任何这样的搬回，

$$
                      (\iota r m)^+=\delta^{\pm1}(\iota m)^+ .
$$

若二者等于 $(\iota m)^+$，此闭室点的零简单根集受 $\delta$ 保持。因其零根系含 $A_2$，N152 §四 迫整点为零。这证明 (153.2)，同时对所有以母正规化元改动后的搬回成立。故不论先取哪份相伴的母，扭对角只见有限多个高度。下一步需在自守波包上证明 (153.1) 及实现所需的球乘子。
