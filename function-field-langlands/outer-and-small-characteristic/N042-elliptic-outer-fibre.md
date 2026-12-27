# N042　交叉复核 R374 并推广到任意图作用的椭圆半单点

原项目只读版本为 R374《椭圆半单点的标量中心和矩阵作用》。本篇证明其 §一 在任意外图下的概形版本。新处在于中央扭必须在图不动方向上取，Frobenius 的原交换化值通常并非共轭不变量。

## 1　范围与结论

令 \(k\) 为非阿基米德局部函数域，\(L=\overline{\mathbf Q}_\ell\)，\(\ell\ne p\)。记 \(D\) 为连通约化对偶群，\(\delta\) 为固定的有限钉扎作用。在一份固定有限野层取离散 Weil 群 \(W_0\)，即杀掉足小野群后的离散稠密版本，保留精确列
\[
 1\longrightarrow P\longrightarrow I_0\longrightarrow
                  \mathbf Z[1/p]\longrightarrow 1,\qquad
 1\longrightarrow I_0\longrightarrow W_0\longrightarrow
                  \mathbf Z\longrightarrow1
\]
且 \(P\) 有限。选 Frobenius \(F\)，它在驯商上作用为 \(q\) 或 \(q^{-1}\)。固定所有图值。用 [Scholze 的动机参数模型](https://arxiv.org/pdf/2501.07944) 换到带 Tate 平凡化的特征零点后，以下计算只用通常的 \(D\)-余圈概形 \(\mathcal R=Z^1(W_0,D)\)，商 \(X=\mathcal R/\!/D\)。\(W_0\) 由 \(P\)、一驯生成元的升和 \(F\) 生成，故可用有限个矩阵坐标作计算。

设 \(\tau:W_0\to D\rtimes\Delta\) 是惯性有限、Frobenius 半单的标记，且
\[
               C=C_D(\tau),\qquad
               C^\circ=A:=(Z(D)^\Delta)^\circ .
\]
此处 \(\Delta\) 以实际地方图像为准。记 \(x=[\tau]\)。有
\[
        \boxed{\ \mathcal R_x=D/C\quad\text{作为 }L\text{ 概形}.\ }       \tag{42.1}
\]
进一步，中央未歧扭族 \(A\cdot x\subset X\) 开闭，在其逆像上 \(\mathcal R\) 光滑。允许任意中心、任意 \(p\) 及图的任意野性。不需假定 \(D_{\rm der}\) 单连。

## 2　闭轨与切空间

取 \(F\) 的幂使 \(\tau(F)^n\in D\)，并逐点中央化有限惯性像。它也与 \(\tau(F)\) 交换，因而属于 \(C\)。再取幂可令它属于 \(A\)。故 \(\operatorname{Ad}\tau\) 在 \(\mathfrak d=\operatorname{Lie}D\) 上有限，甚至可取 \(A\) 的根作一次未歧扭使 \(\tau\) 本身具有有限像。该扭为全标架空间自同构。于是 \(\tau\) 的轨闭，可用特征零约化子群闭元组判据于 \(D\rtimes\Delta\)，再限到单位分量的轨。其它每份标记的中央化群都包含 \(A\)，故此闭轨维数 \(\dim D-\dim A\) 是最大者。同一粗点纤维的每个几何轨的闭包都含此轨，故只有这一轨。

对 \(M=\mathfrak d\) 的 \(\operatorname{Ad}\tau\) 作用，带框切空间模轨切空间就是
\(H^1(W_0,M)\)。确取 \(\epsilon^2=0\) 写
\(\tau_\epsilon(w)=(1+\epsilon z(w))\tau(w)\)，群关系给一余圈，换框给余边界。因为 \(P\) 有限且系数特征零，
\[
                      H^1(I_0,M)=H^1(\mathbf Z[1/p],M^P).
\]
明确计算右边。驯生成元 \(1\) 的像在 \(M^P\) 有限阶，整个驯像是它生成的循环群，因为原驯加法群有限商皆素于 \(p\) 且由 \(1\) 生成。非一特征空间上可用余边界消去在 \(1\) 的值，交换性随即消去所有元的值。在不动空间上正是
\(\operatorname{Hom}_{\rm add}(\mathbf Z[1/p],M^{I_0})\)。
Frobenius 作用额外乘 \(q^{\pm1}\)，本征值均非一。通胀限制遂给
\[
               H^1(W_0,M)=(M^{I_0})_{F}
                           \simeq M^{W_0}=\operatorname{Lie}A .      \tag{42.2}
\]
中间同构用有限阶作用的平均，来自不变量到余不变量的自然映射。右边每个方向都由 \(A\) 的未歧扭实现。

## 3　图不动方向足以检测全部变形

令 \(T=D/D_{\rm der}\)。将标记在 \(F\) 的对偶群部分投到
\[
                         T_F=T/(1-\delta_F)T .
\]
若换框 \(g\)，原值乘 \(g_T/\delta_F(g_T)\)，故在 \(T_F\) 中值不变。得到正则映射 \(X\to T_F\)。复合 \(A\to X\) 的未歧扭是平移后的环面同态，核有限。确在 Lie 代数上
\[
      \operatorname{Lie}A\hookrightarrow (\operatorname{Lie}T)^{\delta_F}
                         \xrightarrow{\sim}(\operatorname{Lie}T)_{\delta_F}
\]
第一箭头单射由中心到交换化等源，第二箭头同构由有限阶平均。不要求第一箭头满，尤其惯性图非平凡时维数可以变小。

因此粗纤维在 \(\tau\) 的切空间中，(42.2) 给出的所有非轨方向都已被检出。切维恰为轨维。其约化概形是一条光滑闭轨，故纤维的局部维数也等于轨维，各闭点皆正则。这证明 (42.1)。

另有
\[
                  D/C\times A\longrightarrow\mathcal R
\]
按扭和共轭给出，像中每点有有限纤维，因为 \(T_F\) 已将扭限制为有限种。故像的维数为 \(\dim D\)，其上各闭点局部维数至少为此数，亦可由准有限性和源的局部维数不等式得出。由 (42.2) 其切空间维数恰为此数，故靶在该处光滑。上述态射切同构，遂 étale，像开。其像已经是相应粗点族的整个逆像，故粗点族开，或对闭不变补集用仿射约化商的闭像性。\(A\to T_F\) 有限到其闭像，故也是有限态射。由仿射环生成元或闭图，\(A\to X\) 亦有限，像闭。

## 4　矩阵作用

写 \(R=\mathcal O(\mathcal R)\)，\(M'=\operatorname{Hom}_L(V,V')\)。对任何两个代数 \(D\) 表示，
\[
             (R\otimes M')^D/\mathfrak m_x(R\otimes M')^D
                             \simeq \operatorname{Hom}_C(V,V').
                                                               \tag{42.3}
\]
左边等于在概形纤维上取等变矩阵，由取不变正合及 Reynolds 投影逐项提取不变系数。右边由 (42.1) 在基框代值得出。若需几何上有图作用的表示，可先对 \(D\rtimes\Delta\) 作有限诱导，再在固定几何框取 \(D\) 直和项。任一 \(C\) 模都是 \(D\) 模限制的直和项，由坐标环限制满及特征零完全可约。

这给原 R374 §二 在**标量中心真作用**的对象上所需的代数矩阵识别。它本身没有证明粗中心在一个广义特征块上逐个标量作用。任意内型或图作用下若要据此在基本层作几何比较，仍须对相应实际张量作用、层支撑和伴随矩阵逐项核对。

