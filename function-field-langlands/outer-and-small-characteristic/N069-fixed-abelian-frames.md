# N069　固定交换余圈的换框群和外型的精细稳定子

沿 [N068](N068-outer-determinant-normalization.md)。给每一份 \(\eta\) 固定一个余圈代表，保持图投影 \(\Delta\)。分裂情形的 SG390 只需导群换框。外型时两个有同一指定交换余圈的标号若在 \(L\) 下共轭，共轭者的投影必须在 \(B^\Delta\)，这群可能不连通。下面构造一份整换框群，允许 \(\ell\) 整除其分量数，以后在局部图上统一使用它。特别不对整体中心在剩余特征上取根。

## 1　整换框群

令 \(K=\widehat G_{\rm der}\)，\(E=Z(K)\)，\(Z_0=Z(\widehat G)\)。按 [N055](N055-ambient-rigid-Levis.md)，在每份有理母 \(M\) 上取同一高刚性覆盖
\[
   \widetilde L=K'_M\times Z_0
        \xrightarrow{\kappa}L,\qquad
   \ker\kappa=\{(e,e^{-1}):e\in E\}.
\]
这里 \(D=L_{\rm der}=(K'_M)_{\rm der}\) 在两端同构，\(K'_M\) 是 \(K\) 中的相应 Levi。令
\[
   \widetilde B=\widetilde L/D
       \xrightarrow{\ f_0\ }L/D=B,\qquad
   U=(B^\Delta)^\circ .
\]
\(f_0\) 是等源，核仍为 \(E\)。以下凡取有限分量群，先在特征零取几何点。挑选有限子群 \(F_0\subset B^\Delta\)，使
\[
                B^\Delta=U\times F_0 .
\]
可将分量群写成有限循环群之积，逐生成元提升，再利用 \(U\) 的可除性使阶相同。置 \(\widetilde F=f_0^{-1}(F_0)\subset\widetilde B\)，这是有限群，阶 \( |E||\pi_0 B^\Delta|\)。

取足够大的固定有限系数扩张，令 \(\mathcal O\) 为其整数环。所有挠点为整单位。用共同 Chevalley 模型定义
\[
      \mathcal J=\widetilde L_{\mathcal O}
             \times_{\widetilde B_{\mathcal O}}
                         \underline{\widetilde F}.                    \tag{69.1}
\]
右下用**常有限群**及到整环面的给定同态。即使特殊纤维上这个同态非单，(69.1) 仍是光滑仿射群，单位部为 \(D_{\mathcal O}\)，各分支为其平移。因为 \(\widetilde L\to\widetilde B\) 是光滑的导群商，整环面上连通核的分裂格给每点一份整升。该构造既不要求 \(\mu_\ell\) 光滑，也不把若干特征零分量并成剩余纤维上的一个点。特殊纤维上允许有限的额外作用核。

对标号、幺根、旗、额外线性标签，换框的底作用通过 \(\kappa\)，对一条图为 \(\delta_g\) 的箭头作用是
\[
                    x_g\longmapsto j x_g\,\delta_g(j)^{-1}.
\]
这里 \(j=\kappa(\widetilde j)\)。其交换投影不变，因为 \(\delta(j)\) 落在 \(F_0\)。对局部精细系数用 \(\widetilde j\) 的原作用，不能先把 \(E\) 的像删去。

## 2　每份严格类正好一轨

在特征零，\(\kappa(\mathcal J)=\delta^{-1}(F_0)\)。设 \(b,b'\) 的交换余圈代表均是 \(\eta\)，且 \(b'=g b g^{-1}\)。则 \(\delta(g)\in B^\Delta\)。因 \(Z^\Delta\to B^\Delta\) 在单位部满，可把 \(g\) 乘上一份 \((Z^\Delta)^\circ\) 元使 \(\delta(g)\in F_0\)。此修改不改变 \(b'\)。因此一份 \(L\) 严格类在指定余圈纤维内恰是一条 \(\mathcal J\) 轨。对同时携带局部幺根、旗和交换的 Arthur 轴亦同。

为核对分母，设 \(\Psi\) 是待比较的半单参数及所保留的轴和次数资料，令
\[
     I=C_L(\Psi),\qquad J_\Psi=\operatorname{Stab}_{\mathcal J}(\Psi).
\]
参数的图作用取实际全图，故 \(\delta(I)\subset B^\Delta\)。同上论证给中心正合列
\[
  1\longrightarrow C_{\rm f}
    \longrightarrow J_\Psi
    \longrightarrow I/Z^\Delta
    \longrightarrow1,\qquad
  C_{\rm f}=\mathcal J\cap\kappa^{-1}(Z^\Delta) .                       \tag{69.2}
\]
\(C_{\rm f}\) 有限，因为其在 \(Z\) 的像再沿等源 \(Z\to B\) 只到 \(F_0\)。它中央，因为中央等源下中心的全逆像仍在中心。故 \(J_\Psi\) 与 [N055 (55.1)](N055-ambient-rigid-Levis.md) 的 \(B_{M|G}(\Psi)\) 都给出 \(I/Z^\Delta\) 的中央扩张，第二份多了连通中心 \(A_M\)。

更精确地，令 \(s(\widetilde j)\in K'_M\) 为第一投影，则
\[
       B_{M|G}(\Psi)=s(J_\Psi)\,A_M,\qquad
                     s(C_{\rm f})\subset E A_M .                    \tag{69.3}
\]
确由 (69.2)，右边已满到 \(I/Z^\Delta\)，且 \(E\) 来自 \(\ker\kappa\)，连同 \(A_M\) 覆盖全部核。投影至各处的精细系数时，\(A_M\) 属于当地 \(A_{M,v}\)，作用平凡，\(E\) 按 \(h_v\) 作用。因此在完整全域张量上 \(C_{\rm f}\) 作用平凡，理由是 [S013 (68)](S013-refined-centralizers.md) 在整个 \(E\) 上给 \(\prod h_v=1\)。\(Z_0^{\Delta_v}\) 在当地第一投影的核上也作用平凡，采用该稿最后的刚性约定。若 \(\Psi\) 只带半单头，局部增强作为等变类或旗上的系数使用，同一核在总系数上仍为一，因核不改变这些旗及 Lie 变量。

取不变量或按精细 Weyl 群求平均时，因此可用 (69.2) 的群。确从任何一个中央扩张取极大环面，正规化群模环面仍满到商上的相应群，有限核使每个元素出现同样次数。按 [N055 (55.4)](N055-ambient-rigid-Levis.md)，除去上述连通中心后，两边根、倒根号与实方向行列式相同。若出现稳定图上的中心核作用，特征零取其不变量正合。**没有另乘 \(|\pi_0 B^\Delta|\) 或 \(|E|\) 的修正。**

## 3　独立的几何框

在固定的每个闭点循环只留一份首框，数为 \(a\)。选择从参考首框至各首框的几何路径 \(p_i\)，用这些路径给目标框标图，使其图坐标和 \(B\) 坐标为幺。循环内部逐步沿 Frobenius 给框，末步读取实际返回。这样只沿一棵连接所有框的树作规范，不对闭路另加条件。实际 \(p_i\) 的矩阵坐标为 \(D\) 值，仍是独立的几何变形变量。

换框群取
\[
           \mathcal J_a=\mathcal J
                  \mathop{\times}_{\underline{\widetilde F}}\cdots
                  \mathop{\times}_{\underline{\widetilde F}}\mathcal J
                          \quad(a\text{ 份}) .
\]
其单位部为 \(D^a\)。按相同的 \(\widetilde F\) 而非仅相同的 \(F_0\) 取纤维积，作用于 \(p_i\) 为
\(p_i\mapsto j_i p_i j_1^{-1}\)。沿参考路径将局部数据 \(x_i\) 先按 \(p_i^{-1}\) 搬到首框，再按 SG390 §二 取外积系数的拉回。等变性由
\[
       (j_i p_i j_1^{-1})^{-1}\cdot(j_i\cdot x_i)
                        = j_1\cdot(p_i^{-1}\cdot x_i)
\]
以及在全部局部系数上使用同一 \(\widetilde j_1\) 给出。若需提升路径，则 \(D\) 上有原来的同构 \(D\subset\widetilde L\)。沿其它首框的 \(D^{a-1}\) 自由换框可在最后把 \(p_i\) 同时取一，剩下对角 \(\mathcal J\)。可变钻石处不增加这组固定的首框，采用沿既定路径描述的旗变量。取局部算术图的对角以前，不用这个自由作用把路径固定，从而保留 SG386 中独立改变各惯性框的论证。

## 4　稳定商的有界平坦截面

对单位部 \(D^a\) 的稳定开集假设原 SG381–382 的条件。丰线可对有限个分量搬运取张积，只需所用数值判据在各分量搬运下不变。在这里旗的权按绝对位置，搬运在旗上由 \(L\) 内作用给出，矩阵按上节的真实换框，故正负判据不改。特征 \(\ell\) 下的稳定性仍以所有余标检验，因为任何余标落在单位部。无旗闭轨的有限分量并仍闭，稳定的有限惯性及分离性也保持。

商栈之间的映射
\[
          [U_{\rm st}/D^a]\longrightarrow[U_{\rm st}/\mathcal J_a]
\]
为次数 \(|\widetilde F|\) 的有限 étale 挠子，无需此数可逆。粗商之间是有限群商，局部在有限轨道周围可取不变仿射开集。例如在相对射影商上取包含该轨道的仿射开，再交其有限多个平移。商映射有限，因为任一函数满足其轨道首一多项式。也可直接取分次环的有限不变量 Proj。

在后一粗商的严格 Hensel 局部上，前一粗商是有限多个 Hensel 局部的并，各剩余域仍可分闭。逐个使用 SG382 的有界平坦截面，开闭并后与上述有限 étale 满射复合，所得次数至多
\[
                       |\widetilde F|\,B_0
\]
其中 \(B_0\) 为单位部的截面次数界，因各点上复合次数为上方诸分支次数之和。所用截面均为有限表示，可降至 étale 邻域。这正是 SG381 所需的第三项。取全局迹时按 SG381 的截断和有限平坦迹作，未在整环上对分量群直接作 Reynolds 平均。

故在单位部的有界维数、真支撑和局部 Tor 估计已证的情况下，外图换框不会增加随钻石阶增长的分母。局部系数本身仍需给出对 \(\widetilde L\) 的算术标记等变构造，特别野处分支不能用没有图的共轭公式。
