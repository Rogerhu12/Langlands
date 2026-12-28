# N253　一枚确实把普通页搬走的整 excursion 算子

针对 [N222 (222.2)](N222-general-strict-Arthur-formula.md) 的第三式，给一族只用两份独立 Weil 元的检验。对任意底特征 $p$ 和任意指定的 $\ell\ne p$，在普通页的平凡 Hecke 字上，有一枚全域整 excursion 算子 $S$ 满足

$$
                 P_0SP_0=0,\qquad P_0S^pP_0=P_0,                 \tag{253.1}
$$

等式先限制到逐页常值空间。这已经否定由普通 Hecke 直和分解直接推断严格算子保普通页的做法。

## 一　域和环面

取 $F=\mathbf F_p(t)$，$p\nmid de$，$d,e>0$，

$$
            u^p-u=t^d,\qquad v^p-v=t^{-e},\qquad K=F(u,v).
$$

两份 Artin–Schreier 字记作 $\epsilon,\eta$。任一非零线性组合在零或无穷处有阶素于 $p$ 的极点，故
$H=\operatorname{Gal}(K/F)=\mathbf F_p^2$，以 $(\epsilon,\eta)$ 为坐标。在零处第一式局部分裂，在无穷处第二式局部分裂；其余各处未歧。因此所有分解群循环。取范数一环面

$$
 T=\ker(\operatorname{Res}_{K/F}\mathbf G_m\to\mathbf G_m),
 \qquad \widehat T=(\mathbf G_m)^H/\mathbf G_m .
$$

后式除去对角线，左平移约定为 $(a f)(x)=f(x-a)$。取 $E=\overline{\mathbf Q}_\ell$，$\zeta$ 为本原 $p$ 次单位根。

定义

$$
                     b(a)(x)=\zeta^{-x_1a_2},\qquad
                     c(a)=[b(a)]\in\widehat T .
$$

则

$$
          b(a)(a b(a'))b(a+a')^{-1}=\zeta^{a_1 a'_2}
                    \quad\text{为对角标量}.                     \tag{253.2}
$$

故 $c$ 为一余圈。置换环面的高次群上同调为零，因而

$$
 H^1(H,\widehat T(E))\simeq H^2(H,E^\times)
                  \simeq\operatorname{Hom}(\bigwedge^2 H,E^\times).
$$

后一同构也可直接由中央扩张的交换子得到。交换子平凡给交换扩张，因 $E^\times$ 可除而分裂；(253.2) 已实现生成元。每个循环子群上此类全为零。反之任一局部处处平凡的类限制到 $\Gamma_K$ 为处处平凡同态，故由 Chebotarev 从 $H$ 膨胀而来。因此

$$
                    B_T=\ker^1(\Gamma_F,\widehat T)
                             =\langle c\rangle\simeq C_p .
$$

按 [S004 §一](S004-sha-orbits.md)，$A_T=\ker^1(F,T)$ 也为阶 $p$。

## 二　直接写出全丛字

本例不需要一般二次上同调提升引理。在分离闭包取
$z^p-z=v\,t^d$，并记

$$
       r(\gamma)=\gamma z-z-\eta(\gamma)u\in\mathbf F_p .
$$

确右侧取 $p$ 次幂减自身为零，且

$$
        r(\gamma\delta)=r(\gamma)+r(\delta)
                                     +\epsilon(\gamma)\eta(\delta).
$$

于是

$$
      \widetilde c(\gamma)(x)=\zeta^{r(\gamma)-x_1\eta(\gamma)}
$$

是实际的置换环面一余圈，因 (253.2) 的误差恰被抵消。它有限像、连续，投到 $\widehat T$ 给 $c$。由 Shapiro 对应的类域字就是 $r|_{\Gamma_K}$ 所给的字。

按 [S004 §三](S004-sha-orbits.md)，把该字从诱导环面沿 $T$ 拉回，得到全丛实际函数 $\chi$，在通常页为一，在各页常值。对这里用到的参数函子性可直接用 [V. Lafforgue 命题 12.5](https://arxiv.org/pdf/1209.5352#page=153)。每份 $\chi^j$ 属于严格标签 $c^j$，不同 $j\bmod p$ 给不同严格广义特征，故线性独立。逐页常值空间恰有维数 $p$，所以这些向量成基，且在这一空间各严格广义特征线即通常特征线。这里 $T$ 无分裂中心方向，阿代尔商紧，各函数在每个固定层紧支。取页号 $a\in\mathbf F_p$ 使

$$
                            \chi(a)=\zeta^a .
$$

该定号由上面实际类域字决定，与 S004 的乘字配对一致。

## 三　两个 Weil 元和一个辅助幺腿

在 $W_F$ 取 $\gamma_1,\gamma_2$ 投到 $e_1=(1,0),e_2=(0,1)$。因野惯性在两处各自满到一条直线，可直接在各自惯性上取。有

$$
       \widetilde L=(\mathbf G_m)^H\rtimes H
                        \longrightarrow L=\widehat T\rtimes H .
$$

在 $L^2$ 的 $(e_1,e_2)$ 分支上，令

$$
          f(g_1,g_2)=
              [\widetilde g_1,\widetilde g_2](0),\qquad
           [x,y]=xyx^{-1}y^{-1},                                 \tag{253.3}
$$

即两个升的交换子在零坐标的值。核为中央，故与升无关。因 $H$ 交换，交换子在置换环面内。同时按 $\widehat T$ 共轭时它不改变。在指定分支上是整 Laurent 单项式，可在其他分支延零。因此

$$
               F(g_0,g_1,g_2)=f(g_1g_0^{-1},g_2g_0^{-1})
$$

是两侧对角 $\widehat T$ 不变整字。按 [N087 (87.1)](N087-integral-outer-words.md) 用右平移格表示为一枚整矩阵系数，置第零腿为幺。取 [Li–Huerta 定理 6.12](https://math.mit.edu/~sdlh/papers/gl_fs.pdf#page=49) 的**全丛**算子 $S$。系数格可取含 $\zeta$ 的有限扩域的整数环。

该算子同阿代尔右平移交换，所以保持逐页常值空间。由 (253.2)，在 $c^j$ 上 (253.3) 的值为

$$
                    \zeta^{j\left((e_1)_1(e_2)_2-
                                           (e_2)_1(e_1)_2\right)}
                                     =\zeta^j .
$$

因而对 $\delta_a=\mathbf1_{\text{第 }a\text{ 页}}$，

$$
                  S\chi^j=\zeta^j\chi^j,\qquad
                  S\delta_a=\delta_{a-1}.                         \tag{253.4}
$$

第二式由
$\delta_a=p^{-1}\sum_j\zeta^{-ja}\chi^j$
给出。计算对任意指定的 $\ell\ne p$ 都是整的。交换两腿给相反循环，尤其在奇特征可以识别方向。取普通页投影立得 (253.1)。

## 四　结论的边界

每一份严格标签在此 Hecke 块的全丛重数为一，$B_T$ 传递且自由，普通页的轨道重数也为一。若先在普通页分别求每个严格特征线与该页的交，则每项都是零。若将全域算子压缩到普通页，(253.1) 也说明压缩不保乘法。这一现象完全发生在尖点空间内。

[Li–Huerta §6.13](https://math.mit.edu/~sdlh/papers/gl_fs.pdf#page=49) 中由 Hecke 稳定直和项直接转向普通页算子，若理解为限制全部全域 excursion，(253.4) 给出反例。本文在 [S001 §四](S001-discrete-excursions.md) 只取 §6.15 证明里**一个地方**的元组及指示函数的推前方块。(253.3) 的两份非幺标签不能来自同一分解群，故没有和那个方块冲突。一般普通页应按严格轨道和稳定子取字，正是 (222.2) 及 [Liu 定理 4.3 对主扇区的表述](README.md#liu)。
