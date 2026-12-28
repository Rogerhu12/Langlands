# P308　由一处球纤维恢复离散空间上的实际算子

本篇给 [N189](N189-strict-return-all-p.md) 和 [N221](N221-cuspidal-socle-and-residual-rank.md) 一个独立的算子检验。它区分两个问题。若给出从紧支点函数算出的实际多腿作用，可以连同幂零部分恢复**全部**离散矩阵。若仅给普通迹，则恢复严格广义块及稳定子另有范围，见后文。此处不用 Arthur 增强、[N019](N019-outer-analytic-atoms.md) 的轨道过滤或 Eisenstein 展开。

设 $G/F$ 及 $\Xi$ 如 [S001](S001-discrete-excursions.md)。预定 $\ell\ne p$，按指定域同构把系数送到 $\mathbf C$。给任意层 $K=K^xK_x$，$x$ 为全分裂超特殊球处。全丛空腿点集记为 $\mathcal X_K$，其权为 $m(y)>0$，

$$
 D=C_c(\mathcal X_K,\mathbf C),\qquad
 \mathscr H=L^2(\mathcal X_K,m),\qquad
 R=\mathcal H(G(F_x),K_x),\qquad \mathcal H_K=\mathcal H(G(\mathbb A),K).
$$

$R$ 交换，按右作用落在 $\mathcal H_K$ 的中心，带实际 Haar 伴随 $r^*$。取 $*$-字 $t$ 及 $I=\ker t$，非 $*$-字在幺正空间上无原子。由 [N014](N014-integral-empty-Hecke.md)，

$$
                        W_t=D/ID
$$

有限维，在全丛上同时取。以 $e_y$ 表示点 $y$ 的指示函数，$d\mapsto[d]$ 为商映射。

## 一　保留哪个有限商

定义

$$
 \begin{split}
   L_t&=\left\{\lambda\in W_t^\vee:
           \sum_{y\in\mathcal X_K}
              \frac{|\lambda([e_y])|^2}{m(y)}<\infty\right\},\\
   N_t&=\{w\in W_t:\lambda(w)=0\text{ 对所有 }\lambda\in L_t\}.
 \end{split}                                                       \tag{308.1}
$$

则球联合核的正交投影 $P_t$ 给同构

$$
 \boxed{\quad W_t/N_t \xrightarrow{\ [d]\mapsto P_t d\ }
           \mathscr H[I]=(\mathscr H_{\mathrm{disc}})^K[I].\quad} \tag{308.2}
$$

这是原始的线性同构，不把右端换成半单化。这里 $\mathscr H_{\rm disc}$ 在最后一项指全层 Hilbert 表示的离散部分。

证明取内积对第一变量线性。$I$ 对 $*$ 稳定，故 $P_t ID=0$。$P_t D$ 稠密又已有限维，因而等于 $\mathscr H[I]$。若 $\lambda\in L_t$，令

$$
                   u_\lambda(y)=\overline{\lambda([e_y])}/m(y).
$$

则 $(d,u_\lambda)=\lambda([d])$，$u_\lambda$ 正交于 $ID$，由 $D$ 稠密及卷积有界，等价于 $u_\lambda\in\mathscr H[I]$。反向任一该空间的向量都给此种 $\lambda$，故核正为 $N_t$。

球联合核是有限维 $\mathcal H_K$ 子模，并对伴随封闭。取其不可约直和分解。每个不可约子模 $A$ 的全群平移闭包 $\mathscr U_A$ 满足 $\mathscr U_A^K=A$，因为先平移再作 $K$ 平均的算子在 $K$ 不变向量上就是双陪集卷积。若有闭不变子空间，其正交投影在 $A$ 上为零或恒等，按平移生成性在 $\mathscr U_A$ 上也一样。所以 $\mathscr U_A$ 是离散不可约子表示。正交子模间所有平移也正交，用同一次 $K$ 平均计算即可。得 (308.2)。

## 二　实际算子及其伴随

令 $T:D\to D$ 与 $R$ 交换，且其 Hilbert 伴随稠定。则

$$
    T(ID)\subset ID,\quad \overline T_t(N_t)\subset N_t,\qquad
    (\overline T_t\bmod N_t)[d]\longleftrightarrow P_t T d ,
 \tag{308.3}
$$

其中 $\overline T_t$ 是 $W_t$ 上作用。确图闭包仍是单值图，且由 $R$ 的对角作用及伴随约化。取有限代数生成元 $r_j$ 后，置

$$
      H=\sum_j(r_j-t(r_j))^*(r_j-t(r_j)),\qquad
      B=1-H/c,\qquad
      c>\sum_j(\|r_j\|_1+|t(r_j)|)^2 .
$$

$0\le B\le1$，由谱定理 $B^n$ 强收敛到 $P_t$。于是 $(P_t d,P_tTd)$ 在图闭包中，$P_t d=0$ 时 $P_tTd=0$，这即给 (308.3)。采取若干此类算子的乘积与线性组合时，(308.3) 在 $D$ 上逐次计算，故为真正的代数作用。若 $T^\dagger$ 在 $D$ 上取值仍在 $D$，则此构造也保 $\dagger$。整个论证没有把 $T$ 假定有界。

具体可取 [Li–Huerta 定理 6.12](https://math.mit.edu/~sdlh/papers/gl_fs.pdf#page=49) 的全丛紧支作用，由 [S001 §二](S001-discrete-excursions.md) 的加权转置保证稠定伴随。Hecke 测试、页字算子 $U_k$、普通页投影 $P_a$ 也逐个满足条件。它们之间不必两两交换。对每个 $\pi^K$ 的完整等型，由 (308.3) 与 [S001 (2)](S001-discrete-excursions.md) 的唯一性得到同一矩阵。中心或页乘字若改变 $x$ 处球字，按相应 $*$-同构把源、靶的 $t$ 分开即可。

## 三　两个读法和尖点

任取 N014 的有限点生成集 $d_1,\ldots,d_N$，下式在 $\mathbf C$ 中成立，

$$
 G_{ij}=\lim_{n\to\infty}(B^n d_i,d_j),\qquad
 G_{ij}(T)=\lim_{n\to\infty}(B^n T d_i,d_j).
$$

它们即 $P_t d_i$ 的 Gram 矩阵与实际矩阵系数。取 $G$ 的一个满秩主小阵即可由 $G(T)$ 线性解出 $T$ 的真实矩阵，包含非半单部分。每个有限 $n$ 仅用紧支点函数。这是极限等式，不在 $\ell$ 进赋值下取极限。另一读法由 (308.1) 直接作有限线性运算，所需平方可积条件在 [P309](P309-finite-L2-ray-criterion.md) 给出有限检验。

[N221 (221.1)](N221-cuspidal-socle-and-residual-rank.md) 给尖点子空间 $D[I]$。其到 $W_t/N_t$ 的自然映射单射，因为 $P_t$ 在其上恒等。故有真实的同构

$$
 \begin{split}
 (\mathscr H_{\mathrm{cusp}})^K[I]&\simeq D[I]\subset W_t/N_t,\\
 (\mathscr H_{\mathrm{res}})^K[I]&\simeq W_t/(N_t+[D[I]]) .
 \end{split}
$$

第二行用尖点正交补与商空间的同构，严格转置也保尖点，故与严格作用相容。两边的 $\pi$ 重数空间再取 $\operatorname{Hom}_{\mathcal H_K}(\pi^K,-)$。这个恢复不先输入剩余离散标号，也不在普通页上单独作用全域严格算子。它不替代 N019 把离散空间同**几何**轨道开部比较的任务。
