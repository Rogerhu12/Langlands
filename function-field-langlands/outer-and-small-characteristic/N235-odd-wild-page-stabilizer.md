# N235　任意奇特征的非实稳定子迹，外酉群与野分歧剩余项

[S014](S014-page-transport-and-counterexample.md)、[S015](S015-wild-outer-residual-example.md) 的二阶例子不能区分一个字和它的逆。本条在每个奇素数 $p$ 上给出阶 $p$ 的真实例子。先用实际函数空间计算，不用待验的 Arthur 增强重数公式。地方有序行的独立检验放在 N236。

取 $F=\mathbf F_p(t)$，$K=\mathbf F_{p^2}(t)$，$\iota$ 为非平凡常数自同构，$\ell\ne p$ 任意。取 $\zeta\in\overline{\mathbf Q}_\ell^\times$ 为本原 $p$ 次单位根，将加法 $\mathbf F_p$ 依 $a\mapsto\zeta^a$ 写成角色值。下述例子中外酉图为常数二次图，野性来自中心拆域和第一槽的真实参数。没有把奇特征的二次图本身说成野图。

## 一　所有分解群皆循环的广义二面体扩张

取互异的两个不可约首一二次多项式 $P_1,P_2\in\mathbf F_p[t]$，取 $c\in\mathbf F_{p^2}^\times$ 使 $c^\iota=-c$。令

$$
       u^p-u=c(P_2/P_1)^d,\qquad v^p-v=c(P_1/P_2)^e ,
       \qquad d,e>0,\quad p\nmid de.
$$

置 $L=K(u,v)$，两份 Artin–Schreier 字记为 $\epsilon,\eta$。由两组互不相交的极点及极阶，它们独立。在每一极点，另一右端取值零，故另一扩张局部分裂。极点在 $K/F$ 全裂。无穷处两右端均为 $c$，迹为零，故在 $K$ 上均分裂。令 $\iota$ 对 $u,v$ 同时取负，得

$$
        \Gamma=\operatorname{Gal}(L/F)
          =A\rtimes C_2,\qquad A=\mathbf F_p^2,
                      \quad\iota a\iota^{-1}=-a .
$$

每个分解群循环。分歧处正是 $A$ 的一条直线，其余由 Frobenius 生成。导子 $d+1,e+1$ 可以任意大。

## 二　带两个反号方向的中心

取

$$
 B_1=\operatorname{Res}_{K/F}{\rm GL}_p,\qquad S_2={\rm SU}_p(K/F)
$$

后者准裂。依 [S006 §一](S006-neutral-fibre.md) 取 $B_2=(S_2\times D_{0,2})/Z(S_2)$ 的诱导中心正规补全，令 $B=B_1\times B_2$，$D_0=Z(B),\ Q=B/B_{\rm der}$。两者都是由 $K$ 拆的诱导环面。对偶导盖中心为

$$
 E=\ker(\widehat Q\to\widehat D_0)
      =(\mathbf F_p\oplus\mathbf F_p)_{\rm perm}\oplus\mathbf F_p^-
      =\mathbf F_p^+\oplus E^-,\qquad
 E^-=\{(x,-x,y)\}.
$$

上标正负是二次图作用。第一槽的坐标由行列式固定。下文把 $E^-$ 识别为 $\mathbf F_p^2$。$H^1(F,E)\to H^1(F,\widehat Q)$ 在此及所有局部均单射，因为末端 $\widehat D_0$ 不动群连通、等源在不动李代数上满。

将 $A$ 以坐标 $(\epsilon,\eta)$ 识别为 $\mathbf F_{p^2}$ 的加法群，同样选 $E^-$ 的基。对 $h\in\mathbf F_{p^2}$ 取把 $a\in A$ 送到 $ha\in E^-$、把 $\iota$ 送到零的余圈 $\lambda_h$。它是余圈因为两边同时取负。置

$$
   W=\{\lambda_h:h\in\mathbf F_{p^2}\},\qquad
   \nu:(x,y)\mapsto(x,0),\quad\nu(\iota)=0 .
$$

这里 $\nu$ 在第一槽经 Shapiro 就是 $\epsilon$。它非零但有核，而 $W$ 的非零元在 $A$ 上全可逆，故 $\nu\notin W$。

对 $W$ 的任意两份基用 [S009](S009-torus-for-one-twist.md) 引理 9.1，得到

$$
  1\to N^2\to R\xrightarrow{r} Q\to1,\qquad
   N=(\operatorname{Res}_{L/F}\mathbf G_m)/\mathbf G_m,\qquad
             H=B\times_Q R,\quad j:H\to B.
$$

不作局部依赖饱和。于是 $H$ 准裂，$Z(H)\simeq D_0\times N^2$，导群为 $\operatorname{Res}_{K/F}{\rm SL}_p\times S_2$，导群的中央交含非光滑的 $p$ 部分。两个槽在同一环面扩张中由 $W$ 联系。

## 三　同时计算全域和地方

记 $\Lambda$ 为所有在各处落于 $W$ 的地方像的 $\widehat Q$ 值一次类。断言

$$
  \Lambda=\operatorname{Hom}_{\mathbf F_p}(A,E^-),\qquad
  {\cal K}_H=\ker^1(F,Z(\widehat H))=\Lambda/W\simeq\mathbf F_p^2.
                                                                    \tag{235.1}
$$

确逐处在 $D_0$ 上平凡，故全域来自 $H^1(F,E)$。在 $\Gamma_L$ 上是局部处处零的同态，故由 Chebotarev 为零。因 $p$ 奇，二次商的正次上同调为零，限制给
$H^1(\Gamma,E)=\operatorname{Hom}(A,E)^{C_2}=\operatorname{Hom}(A,E^-)$。
反向，对每个 $A$ 中非零 $a$，所有 $ha$ 跑遍 $E^-$，故上述全部同态在每个阶 $p$ 分解群上都落在所需像内。阶二处一次群为零。最后用 S009 (47) 的正合列证明，${\cal K}_{N}=0$，$\ker H^1(\widehat r)=W$，故 ${\cal K}_R=\Lambda/W$，而 $H/H_{\rm der}=R$ 给 (235.1)。

同一计算和局部环面对应给

$$
       jH(F_x)=B_{1,x}^0\times B_{2,x}^0                           \tag{235.2}
$$

其中每个因子是全群或一个指数 $p$ 的正规子群，包含相应导群。这里因子指 $F$ 上的两个槽，在 $K$ 的两个分裂位置不再拆第一槽。具体在阶 $p$ 的地方，两独立限制张满 $E^-$，给第一槽的反号字及第二槽的一份字，二者可分开取核。在阶一或二处没有限制。几乎处处整点满到 $B(\mathcal O_x)$，由连通核及光滑的好模型可知。

## 四　一份自扭群精确为 $C_p$ 的尖点表示

令 $K_1=K(u)$。在无穷处上方选一处 $w_0$，在 $K_1$ 中由 Riemann–Roch 取仅在 $w_0$ 有极点的函数 $f$，极阶充分大且素于 $p$。令 $\theta$ 为 $u^2+f$ 的 Artin–Schreier 字，置

$$
                  \beta_1=\operatorname{Ind}_{\Gamma_{K_1}}^{\Gamma_K}
                                                            \theta .
$$

其 $p$ 个共轭在无穷处各有不同的单一分歧位置，故互异，诱导不可约。若一份自扭字限制到 $K_1$ 不平凡，则等于 $\theta^{g}/\theta$ 对某个非幺 $g\in\operatorname{Gal}(K_1/K)$。此字在无穷处上方恰分歧于两点，不为阶 $p$ 的传递置换所保，矛盾。于是自扭群恰为 $\langle\epsilon\rangle$。

又在 $P_1$ 的任一上方 $K$ 点，$K_1/K$ 全分歧。若 $g(u)=u+i$，$i\in\mathbf F_p^\times$，则

$$
           g(u^2+f)-(u^2+f)=2iu+i^2+g(f)-f .
$$

在 $K_1$ 的该点极阶为 $d$，素于 $p$，故不为 Artin–Schreier 差。各共轭字在此局部仍互异，局部诱导不可约。此处是实际的野局部标记。

由 [L. Lafforgue，定理 VI.9](https://www.laurentlafforgue.org/math/fulltext.pdf#page=158) 取得 $\mathrm{GL}_p(\mathbb A_K)$ 尖表示 $\Pi_1$。用 [S011](S011-one-simple-slot.md) 识别限制标量，$\Pi_1$ 的严格标记就是 $\beta_1$，因线性半单参数由好点确定。此标记的整个离散空间正是一份 $\Pi_1$。一方面，任一有此标记的离散项有上述不可约局部半单头，故该处超尖，因真母归诱的半单头可约。具有该处超尖分量的自守项必尖点，这是因为各真抛物的常数项局部通过相应 Jacquet 模。另一方面，尖点对应及 $\mathrm{GL}_p$ 的重数一给唯一副本。这里用的带中心次数格的普通重数一约定可对照 [Badulescu–Roche §3.3](https://arxiv.org/pdf/1302.5289#page=10)。预先缩小中心格使各中央字均相容。

## 五　常数项给出的第二槽

在 $B_2$ 取常数表示，严格头记作 $\beta_2$。它是主 Arthur 轴的算术半单化，紧部只含图。给出直接理由。常数向量在全丛的右不动部一维，因为 $A_{B_2}=0$。其各处球值由标准 Borel 的模字半次给出，与主轴吻合。用带图对偶群的一份忠实表示，在几乎处处比较 Frobenius，Chebotarev 及半单性表明严格头在几何基本群上平凡，因为主轴的该半单化在其上平凡。故只需识别常数域生成元。$K/F$ 是常数域扩张，$B_2$ 有处处好模型，在一次点的 Satake 共轭类即给所需识别。对角方向反转给共轭的同一半单头。

第二槽无非平凡自扭。确自扭先在诱导中心上平凡，来自 $H^1(F,\mathbf F_p^-)$。限制至 $K$，在导盖中主轴对角的 $p$ 个自然权值按绝对值逐个不同，任何非幺有限标量都不能保持一次 Frobenius 的这个谱。在次数零上也只能取幺，故限制平凡。再用 $H^1(C_2,\mathbf F_p^-)=0$。这里若在正规补全内计算，可将共轭者写成导群元乘中心；在 $K$ 上图平凡，中心的共轭不改变导群内的等式。

不需分类 $B_2$ 的其它离散项。只取 $S_2(\mathbb A)$ 平凡部分。这些项全经诱导环面 $Q_2=B_2/S_2$ 因子化，因 $B_2\to Q_2$ 在有理点及阿代尔点满。于是它们是自守字，由无自扭性，在这份严格头上只有平凡字一份。

## 六　实际剩余重数和非实迹

写 $\beta_B=(\beta_1,\beta_2)$，令 $\alpha=\widehat j\beta_B$ 为 $H$ 上的严格头。使用

$$
       H\subset B\times R,\qquad
          q(b,t)=q_B(b)r(t)^{-1},\qquad
               \beta=(\beta_B,1).
$$

中心格按 S010 §一 取。由第四、五节，

$$
       X_B=\langle\nu\rangle,\qquad
       X_\beta=X_B\cap W=1,\qquad
       Y=X_B\cap\Lambda=\langle\nu\rangle .
$$

因此 $({\cal K}_H)_\alpha=\langle\kappa_\nu\rangle$ 阶为 $p$，其中
$\kappa_\nu=\widehat r\,\nu$ 表示 $\nu$ 在 $\Lambda/W$ 下的像。这里取正向，是因为 $q$ 的第二因子取逆，故 $\nu$ 乘到第二坐标后要用 $\widehat r\,\nu$ 抵消。轨道也有 $p$ 个元素。

由 [S007 (32)–(33)](S007-lifts-and-stabilizers.md) 及 [N234](N234-proper-excursion-pullback.md)，在 $S_2(\mathbb A)$ 平凡部分有实际同构

$$
 {\mathscr H}^{\rm full}_{\alpha,\rm disc}[S_2=1]
     \simeq j^*(\Pi_1\boxtimes1),\qquad
          U_{\kappa_\nu}=M_\nu,\qquad
          (M_\nu h)(b)=\nu(q_B b)h(b).                              \tag{235.3}
$$

该部分全属剩余谱，因为 $S_2$ 准裂且有真抛物，一个 $S_2(\mathbb A)$ 平凡的非零函数沿此抛物取归一概率常数项就是自身。尖点和剩余的正交投影保右不动部，故尖点投影为零。将支撑限制到严格轨道各页时仍如此。

(235.2) 给出无重限制。确局部对指数 $p$ 的正规开子群限制是半单的，交换代数由商的 $p$ 个字分解，每个特征方向至多一维。非零方向构成自扭子群，均由可逆交织生成。循环群的扭群代数可由取生成元的 $p$ 次根改基成普通群代数，故交换，各重数为一。几乎处处原球向量在唯一的限制组成中，因为下方好层映满原整层，而球线仅一条。光滑受限张积遂只容许在有限多个地方另选组成，各普通张量互异，无重。

选择 $g\in B(\mathbb A)$ 使 $\nu(q_Bg)=\zeta$。此元存在，因 $q_B$ 满且该字阶为 $p$。$R_B(g)$ 保持 (235.3) 的上方空间并正规化下方作用，有

$$
                    M_\nu R_B(g)=\zeta^{-1}R_B(g)M_\nu .
$$

因此全部 $p$ 个本征空间都非零。取本征值一的一份不可约 $\pi_0$，置 $\pi_j=R_B(g)^j\pi_0$。则在给定严格轨道有

$$
 \boxed{\begin{aligned}
  m^{\rm full,res}_{\alpha,\ell}(\pi_j)&=1,\\
  \operatorname{tr}(U_{\kappa_\nu^i}\mid\mathscr H_\alpha(\pi_j))
                                  &=\zeta^{-ij},\\
  m^{\rm res}_{a,[\alpha],\ell}(\pi_j)
                   &=\mathbf1_{\langle a,\kappa_\nu\rangle=\zeta^{-j}} .
 \end{aligned}}                                                      \tag{235.4}
$$

末式只用 S004 (16) 的实际页字投影。每行有 $p$ 个页号给一，其余给零。对 $j=1$，将最后一个字取逆会在两组互不相交的页上给出不同答案。这个检查对 $p=3$ 已有效。
