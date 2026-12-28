# N221　一个球特征空间分出尖点，连接同态的秩给剩余重数

本篇在总离散公式之外区分尖点和剩余。第一节是函数论断言，只用球 Satake、抛物常数项和尖点函数的紧支撑定理。第二节给以紧支函数为输入的尖点重数式。第三节的第二个剩余重数式另用 [N019](N019-outer-analytic-atoms.md) 的轨道过滤。两种计算均不要求剩余表示已按 Eisenstein 留数分类。

## 一　单处球有限性

设 $J/F$ 为任意连通约化群，$\Xi$ 为中心次数格，$x$ 为完全分裂好点，$K=K^xK_x$，其中 $K_x$ 超特殊，$K^x$ 任意。取特征零系数经 $\iota$ 看作复数。记

$$
 D_K=C_c(J(F)\backslash J(\mathbb A)/\Xi K),\qquad
 R=\mathcal H(J(F_x),K_x).
$$

亦可对有限个纯内页取直和，各页用给定框识别 $x$ 处的群。全丛记号仍写 $D_K$。

**引理。** 若 $f\in D_K$ 满足 $\dim Rf<\infty$，则 $f$ 是尖点函数。特别对 $R$ 的任意复特征 $t$，写 $I=\ker t$，有

$$
           D_K[I^\infty]=D_K[I]=\mathscr H^K_{\rm cusp}[I].
                                                                  \tag{221.1}
$$

本式取纯内页直和或逐页均可。中间等号里的 $I$ 是湮灭理想，左端是所有被某个 $I^n$ 湮灭的向量之并。

**证明。** 在一页取真有理抛物 $P=MN$。固定远离 $x$ 的 $g^x$，写

$$
 u(m)=\delta_{P,x}(m)^{-1/2}
       \int_{N(F)\backslash N(\mathbb A)} f(nm g^x)\,dn,\qquad m\in M(F_x).
$$

可在 $P_x$ 内选与 $K_x$ 适配的局部 Levi 作为上式的 $M(F_x)$。改变该截面只改左幺根，积分不变。置 $K_M=M(F_x)\cap K_x$，$R_M=\mathcal H(M(F_x),K_M)$。右卷积在 $u$ 上按归一常数项

$$
        h\longmapsto h_P(m')=\delta_{P,x}(m')^{1/2}
                                \int_{N(F_x)}h(m'n')\,dn'
$$

作用。确写 $g_x=m'n'k$ 分解 Haar 积分，在左幺根商上以 $mm'n'(mm')^{-1}$ 作右平移，正好余此因子。整点量度为一。由分裂 Satake，$R\to R_M$ 是共同环面字代数上大 Weyl 群不变量到小 Weyl 群不变量的包含，因而有限。故 $R_Mu$ 有限维。

选 $z\in Z(M)(F_x)$ 使 $\delta_{P,x}(z)>1$。这样的元由定义 $P_x$ 的严格正余标及适当方向的素元给出。右平移 $T_z$ 是 $R_M$ 中的单位，故 $R_Mu$ 上有首尾系数均非零的多项式关系。

对每个 $m$ 有 $u(mz^r)=0$ 于全部充分大 $r$。为证之，取有理向量

$$
          0\ne v\in\det\operatorname{Lie}N
                       \subset\bigwedge^{\dim N}\operatorname{Lie}J .
$$

记此外幂表示为 $\rho$，取有理基下逐处最大范数之积。$N$ 固定 $v$，$P$ 在该线上按模字的代数字作用，中心平凡作用。在 $f$ 的支撑上写 $g=\gamma c \xi$，$c$ 走固定紧集，$\gamma\in J(F),\xi\in\Xi$。由乘积公式非零有理向量的积范数至少一，故

$$
                \|\rho(g^{-1})v\|\ge c_0>0 .
$$

而在 $g=nmz^r g^x$ 上此范数等于
$\|\rho((g^x)^{-1})v\|\delta_{P,x}(m)^{-1}\delta_{P,x}(z)^{-r}$，与 $n$ 无关。得证。可逆递推由大 $r$ 逐步退回 $r=0$，故 $u(m)=0$。由 Iwasawa 分解及远处 $g^x$ 任意，整个常数项为零。所有真抛物皆如此。

因 $R/I^n$ 有限维，左侧所有向量都适用该引理。球卷积在 Hilbert 空间上为交换、伴随封闭的有界算子族。正规算子的广义本征向量已经是本征向量，故得到前一等号。反向用尖点光滑向量模中心格紧支撑，见 [S001 §二](S001-discrete-excursions.md)。证毕。

## 二　从紧支球模读逐个重数

取 $\pi^K\ne0$，$t=t_{\pi_x}$。由 [N014](N014-integral-empty-Hecke.md)，$D_K$ 在 Noether 环 $R$ 上有限，故

$$
 \begin{split}
 B_{K,t}&=D_K[I]=\ker\!\left(D_K\longrightarrow D_K^u,\
             f\longmapsto ((r_i-t(r_i))f)_{1\le i\le u}\right),\\
 c^{\rm full}_{b}(\pi)
    &=\dim\operatorname{Hom}_{\mathcal H_K}
               \big(\pi^K,(B_{K,t})_b\big),\\
 c_{a,[b]}(\pi)
    &=\dim\operatorname{Hom}_{\mathcal H_K}
               \big(\pi^K,\operatorname{pr}_a(B_{K,t})_{[b]}\big).
 \end{split}                                                       \tag{221.2}
$$

这里 $r_i$ 是 $R$ 的代数生成元，$\mathcal H_K$ 是全域双 $K$ 不变 Hecke 代数。$(B_{K,t})_b$ 为全部 excursion 的广义主分量，下标 $[b]$ 对严格轨道取直和。$B_{K,t}$ 为有限维，因它有限生成且被 $I$ 杀掉。它的定义使用全丛点质量及球作用，可以先不输入任何尖点或剩余标记。右边是有限生成球模上的核，再作有限维分解。在某一选择的有限表示中，求核需知道关系，仅有生成元的支撑界不足以构成有效算法。

由 (221.1)，$B_{K,t}$ 等于此球值的尖点层。(221.2) 两个数恰为相应尖点重数。确 $\pi^K$ 为简单 Hecke 模，固定层在此球值为有限维幺正直和，严格广义分块与 Hecke 通勤，普通页投影与轨道和通勤。换深层或换分裂好点得到同一个数。若总离散重数记为 $m$，则

$$
 \boxed{\quad m^{\rm cusp}=c,\qquad m^{\rm res}=m-c .\quad}         \tag{221.3}
$$

这两式适用于上面两种下标。由 S001 (2)–(3)，严格作用和其伴随都保尖点，故正交剩余也被保持，广义主分量在该直和上分别取。稳定子迹的尖点项同样在 (221.2) 第一行的 Hecke 重数空间上求迹，剩余取差。

## 三　剩余的连接同态

再假设 N019 §一至四 在所取层和 $t$ 上的单球比较。取 $t\in B_{\mathcal O,x}$，这是非零离散项必有的情形。沿该篇记

$$
     D_- = D_K\cap E_{<\mathcal O}\mathscr H^K,\qquad
     D_+ = D_K\cap E_{\le\mathcal O}\mathscr H^K,\qquad
     A=D_+/D_-,\qquad k_t=R/I.
$$

则有正合列

$$
 0\longrightarrow D_K[I]\longrightarrow A[I]
      \xrightarrow{\partial}\operatorname{Ext}^1_R(k_t,D_-),
 \qquad
 \boxed{\ \operatorname{im}\partial\simeq\mathscr H^K_{\rm res}[I]\ }.  \tag{221.4}
$$

证明如下。球谱支撑分离给 $D_-[I]=0,\ D_+[I]=D_K[I]$。对短正合列取 $\operatorname{Hom}_R(k_t,-)$ 即得左边。N019 §四 给 $A[I]\simeq\mathscr H^K_{\rm disc}[I]$，作用在 $D_K[I]$ 上就是原嵌入，因为比较由正交投影给出。商掉 (221.1) 即得像的识别。具体地，若 $\bar f\in A[I]$ 提升为 $f\in D_+$，则连接类由

$$
                 I\to D_-,\quad r\mapsto rf
$$

模去 $r\mapsto rd,\ d\in D_-$ 给出。其为零当且仅当此提升可改成紧支球本征函数。有限模及 Noether 性还给伴随的 Ext 空间有限维。

Hecke、严格、稳定子及轨道求和的相容性可直接检查。对严格算子在紧支空间上的图闭包，S001 引理 1 的图投影与右作用对易，故固定层上与球卷积及其谱投影对易。若紧支向量本在一个谱子空间，图的单值性使像仍在其中。于是不必要求 $E_{<\mathcal O}$ 保持整个紧支空间，即得 $D_\pm$ 的稳定性。其它搬运按 N019 与 S004。故在 (221.2) 将 $B_{K,t}$ 换成 $\operatorname{im}\partial$ 正给剩余重数。特别 $\mathcal O=0$ 时 $D_-=0$，这一层的全部离散谱必为尖点。

(221.3) 给的是总离散公式配合一份独立的球模计算。(221.4) 说明直接计算剩余时的障碍类。两者都不声称单看抽象局部增强的维数就能判定某个非温副本的来源。
