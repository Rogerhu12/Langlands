# P207　单侧吸引集上的最高次 Whittaker 系数比较

本篇给 [N148](N148-projective-specialization-error.md) 以外的相对判据。它允许负权侧有大维临界集，也不需要底域的二次 Kummer 字。在结论的特定次数上保留一个满射。**并未推出复形同构或交替迹不消失。**

## 一　权一和开闭分解

取 II 或 N148 的绝对整闭赋值基 $S$，用几何泛点 $\eta$、几何闭点 $s$。取 $\ell\ne p$，$\Lambda=\overline{\mathbf Q}_\ell$。令 $Y/S$ 为有 $\mathbf G_m$ 作用的仿射有限型概形，固定一条不动截面 $o$。令 $B=Y^{\mathbf G_m}$ 为不动集。写 $Y^+$ 为相应吸引集，$q:Y^+\to B$ 为极限映射，$P$ 为有界、强等变、对 $S$ 为 ULA 的复形。取权一函数 $f:Y\to\mathbf A^1$，$Z=V(f)$。设

$$
       A_b=R(q_b,f_b)_!(P_b|_{Y_b^+}),\qquad
       A_{b,i}=A_b|_{B_b\times\{i\}},\quad i=0,1,\quad b=\eta,s.
$$

省略到吸引集的普通限制。开部上 $A_b$ 由强等变性典范平凡化为值 $A_{b,1}$ 的常复形。定义

$$
       M_b=\operatorname{Fib}(A_{b,0}\to A_{b,1}).
                                                                  \tag{207.1}
$$

箭头取向 $Rj_*j^*A_b$ 的单位，再取穿孔直线常复形到几何一般茎的限制。等价地，用开闭三角的边界

$$
 A_{b,0}\longrightarrow A_{b,1}\otimes R\Gamma_c(\mathbf G_m,\Lambda)[1]
                  \longrightarrow A_{b,1}.
$$

第二步用坐标 $t$ 的 Kummer 类及紧支迹，符号取使标准常层给恒等。后者在 $S$ 上有同一定义，并与专化相容。取一维基线常层的 $Rj_*$，由 $\mathbf G_m$ 在 $1$ 的截面把 $R\Gamma(\mathbf G_m)$ 分裂，或者在开闭三角中用这份 Kummer 类和原点边界把 $R\Gamma_c(\mathbf G_m)[1]$ 分裂，得到同一投影。具体地都保持次数零为恒等，在 $\Lambda[-1](-1)$ 上取零，这一标准核先于几何点上比较，再张 $A_{b,1}$。

在正特征下，$M_b$ 等于带非平凡 Artin–Schreier 字的紧支积分。确对 $\mathbf A^1$ 的开闭分解给

$$
 A_{b,1}[-1]\longrightarrow R\Gamma_c(\mathbf A^1,A_b\otimes\mathcal L_\psi)
                         \longrightarrow A_{b,0}\longrightarrow A_{b,1}.
$$

这里 $R\Gamma_c(\mathbf G_m,\mathcal L_\psi)\simeq\Lambda[-1]$ 由整个直线消失规范化。末箭头正是上述限制。具体地，开部常值对象的 $Rj_*$ 在原点有复形 $\Lambda\oplus\Lambda[-1](-1)$，沿任意基域的几何点先遗忘 Weil 结构，开闭边界所给到 $\Lambda$ 的箭头在次数零为恒等、在第二项必为零。在带系数情况把这个标准箭头张 $A_{b,1}$ 即可。下文也可直接用此开闭三角的末箭头定义闭端 $M_b$，每次只取几何上同调及自然作用。


## 二　相对三角

用 $\Delta_i=\operatorname{Cone}(A_{s,i}\to R\Psi_B A_{\eta,i})$，$\Delta M$ 同理。开闭三角、紧支推前的专化箭头、Kummer 类和迹均相容。由 Richarz 双曲局部化与附近圈交换，沿 $Y^+$ 所取的整个复形
$T_b=Rq_{b,!}(P_b|_{Y_b^+})$
满足 $\Delta T=0$。同一定理用于闭子概形 $Z$ 上的 $P_\eta|_{Z_\eta}$，得到

$$
 \begin{aligned}
   \Delta_0&=\operatorname{Hyp}^+_{Z_s}
       D_Z,\qquad
   D_Z=\operatorname{Cone}(P_s|_{Z_s}\to R\Psi_Z(P_\eta|_{Z_\eta})),\\
   \Delta_0&\simeq \Delta_1\otimes R\Gamma_c(\mathbf G_m,\Lambda)[1]
                \simeq \Delta_1\oplus\Delta_1[-1](-1),\\
   \Delta M&\simeq \Delta_1[-1](-1).
 \end{aligned}                                                      \tag{207.2}
$$

首式用 $Z^+=Z\times_Y Y^+$ 及 $Z^{\mathbf G_m}=B$。第二式由
$A_{b,1}\otimes R\Gamma_c(\mathbf G_m)\to T_b\to A_{b,0}$
的专化三角得到，第三式用上述边界的投影。对 $S$ 为一般赋值基时采用 [N148](N148-projective-specialization-error.md) 使用的双曲局部化版本。若只用离散赋值情形，则 (207.2) 只在该范围主张。

特别，若

$$
       \operatorname{Supp}(D_Z)\cap Y^+_{o_s}\subset\{o_s\},
                                                                  \tag{207.3}
$$

有 $(\Delta_0)_{o_s}\simeq (D_Z)_{o_s}$。未假定对斥退方向的支撑有任何维数界，也未假定 $P$ 限制到吸引集后仍为 ULA。

## 三　充分的最高次条件

令 $d\in\mathbf Z$。假设 $P_\eta\in{}^pD^{\le d}$，且
$P_\eta|_{Z_\eta}\in{}^pD^{\le d-1}$。第二条在最高次 perverse 上同调没有支在零超曲面上的非零商时成立。几何附近圈在所用系数上 perverse 正合，故 $P_s\in{}^pD^{\le d}$，普通闭限制右正合。由 $D_Z$ 的定义

$$
                       D_Z\in{}^pD^{\le d-1}.
$$

于是 (207.3) 蕴含 $(\Delta_0)_{o_s}\in D^{\le d-1}$，由 (207.2) 得

$$
         \boxed{\quad H^d(M_s)_{o_s}\longrightarrow
                     H^d(R\Psi_B M_\eta)_{o_s}
                         \text{满射}.\quad}                          \tag{207.4}
$$

更一般地若交的支撑维数不超过 $e$，则紧支推前的 perverse 上幅度不超过 $e$，相同推论适用于 $d+e$。如果 $M_\eta$ 在有关不动基的邻域仅支在所给截面，则 (207.4) 右侧就是泛端那一茎的最高次。这最后一条要由支撑条件证明，不能在一般不动基上直接把附近圈当成截面上的值。

## 四　能否应用于 II

需要同时控制三条。

1. 在 $Y^+_{o_s}$ 内，(207.3) 可用 [P088](P088-relative-Hecke-any-p.md) 把 $df$ 与逐点余伴随幂零锥的交来检验，或用更小的真实缺陷支撑。
2. 泛端必须令检测系数落在 (207.4) 所保留的次数上。取消稳定化常使吸引侧的支撑变小，也可能使所需次数低于 $d$。两项要一起记账。
3. 有非零商只给出几何不消失。在 II 的算术应用还须控制 Frobenius 在其余项造成的抵消。

以上对权一写出。若 $2\rho^\vee$ 只给权二，使用额外覆盖时还需检验基变是否仍为 ULA。尤其不能对平方根覆盖的拉回未经检查使用首段 $P$ 的假设。
