# P105　不用最小超尖支撑假设的扭椭圆消失

取分裂 $G$、$L/k,\theta$ 如 [P103](P103-all-degree-local-cyclic-comparison.md)。称 $\theta$-不动不可约 $V$ 的扭特征标在模中心强正则扭椭圆开集非零为具有扭椭圆贡献。令 $\lambda$ 为其有界半单头。选实际超尖支撑 $(M,\tau)$，搬动后把 $\lambda$ 取值在 $\widehat M$ 内，恰为 $\tau$ 的标记。记

$$
             D=\widehat G,\qquad C=C_D(\lambda),\qquad
                          U=Z(\widehat M)^\circ .
$$

不同于原 T218，不假设 $U$ 在 $C^\circ$ 中极大。

**引理。** 若 $V$ 有扭椭圆贡献，则

1. $U\subset Z(C^\circ)$，故 $C^\circ\subset\widehat M$。
2. 若 $\lambda$ 是 $k$ 上一份标记的限制，$\xi$ 是所给域实施者在对偶群上的值，则 $U$ 内任何同时由 $N_C(U)$ 和一次实现 $\theta$ 搬运的 $N_D(U)\cap C\xi$ 元固定的有理余标，均在 $Z(D)^\circ$ 内。

第二项取 $V$ 的实际相对 Weyl 支撑搬运给出的实施者；由于它们彼此相差 $N_C(U)$，一份足够。$U$ 已极大时第二项正是原 T218 无零墙部分的逆否应用。

## 1　所有特征下的零墙输入

本篇只用原 T215–217 的分裂超尖版本。对当前母相对秩一相邻扩张 $M\subset Y$，令 $\mathfrak n_Y^\vee$ 为相应对偶幺根 Lie 代数，$z$ 为非平凡的相对未歧一维变量。则

$$
       \operatorname{ord}_{z=1}\mu(\tau_z)
               =2\dim(\mathfrak n_Y^\vee)^{\lambda(W_L)}.          \tag{105.1}
$$

非零时该维数为一，壁反射实际保持 $\tau$。这里 $\mu$ 表示未归一交织复合逆的标量。说明不涉及小特征的新输入。原 T215 在 $Y$ 分裂时取一份当地超尖，另处选择足大剩余域及 pro-$p$ Iwahori 旗，非幺候选通过真闭条件排除，不使用残余同余阶的界。原 T216 的两份函数方程比较只用 [Li–Huerta 定理 A、C](https://arxiv.org/abs/2301.09711)、未歧球 Gindikin–Karpelevich 标量及 [Gan–Lomelí 第六节](https://pure.mpg.de/rest/items/item_3185258/component/file_3451109/content#page=26) 的主系计算。也可直接在分裂极大抛物情形用该文定理 6.1。单值修正只改 Laurent 单项式，原 T216 §一。因 $\lambda$ 有界，$L(1)$ 无极点，两个 $L(0)$ 各贡献上述不动维数。对相对秩一的正反交织，原 T217 §二 的几何引理只可能有两个非零层，以相对中心元分离，两向在此点各至多一阶极。非零留数给出相应反射及 $\tau^w\simeq\tau$。整个运算用特征零系数，与底域整数可逆性无关。

还用原 T217 §三 所列 [Solleveld 的交织代数维数定理](https://arxiv.org/pdf/2512.18685#page=12)。在幺正超尖上，自交织代数维数为 $[W_\tau:W_\tau^0]$。$W_\tau$ 为实际相对稳定子，$W_\tau^0$ 由零墙反射生成，二者作用于

$$
                   E=X_*(U)_\mathbf R/X_*(Z(D)^\circ)_\mathbf R .
$$

取环境 Weyl 不变内积。这里 $\tau$ 幺正，因标记有界且中央字相容，故归一诱导完全可约。改变抛物不改变幺正归一诱导的同构类，可沿一般未歧变量比较后用有限层迹延拓至该点。

## 2　非平凡零墙足够

若 $\operatorname{Lie} C^\circ$ 有 $U$ 的非零权，则选其正射线决定相邻秩一扩张 $Y$。在该射线上的全部外根组成 $\mathfrak n_Y^\vee$，有序标记的作用保持此空间，故 (105.1) 给出一个零墙。于是 $W_0=W_\tau^0\ne1$。

令 $w_0$ 是把 $\tau^\theta$ 搬到 $\tau$ 的相对 Weyl 元，由 $V^\theta\simeq V$ 和超尖支撑唯一性存在。域换元保持未归一交织的零极点及其阶，且分裂根数据上域作用平凡，故 $w_0$ 和 $W_\tau$ 一起正规化 $W_0$。在 $E$ 中取 $W_0$ 的一个开室，令 $v$ 为该室内部的一份有理点在保室的 $\langle W_\tau,w_0\rangle$ 子群上的平均。可用有理内积及正交补作提升。有限群平均仍在开室中；$W_0\ne1$，故零点不在其中。于是 $v$ 非中央，且被所有保室的搬运固定。每个 $W_\tau$ 元及 $w_0$ 均可左乘 $W_0$ 调成保室，故相应代表都固定 $v$。

下面的论证亦适用于 $W_0=1$ 且已有非中央 $v$ 被 $W_\tau,w_0$ 固定的情形。取 $\widehat M'=C_D(v)$，一份真 Levi，含 $\widehat M$。在 $W_\tau$ 中，属于 $W(M',M)$ 的部分就是 $v$ 的稳定子。因此

$$
       W_\tau\cap W(M',M)\longrightarrow W_\tau/W_0
$$

满，核是 $W_0$ 中的 $v$ 稳定子，由过 $v$ 的零墙反射生成，恰是 $M'$ 内的零墙群。等价地，当前取 $v$ 在 $W_0$ 开室，后二者都平凡。由 §一 交织维数，

$$
       \operatorname{End}_{M'(L)} i_M^{M'}\tau
                 \longrightarrow\operatorname{End}_{G(L)}i_M^G\tau
$$

是同构。故 $i_M^{M'}\tau$ 的每个不同不可约组成 $\delta$ 诱至 $G(L)$ 仍不可约且互异。取产生 $V$ 的那一份。因 $w_0$ 已能在 $M'$ 中调齐，$\delta^\theta$ 是同一母诱导的组成，且其高诱导同构 $V$，故 $\delta^\theta\simeq\delta$。

由 Schur 引理，$V$ 的域实施者可从真母借一个标量诱上。在扭椭圆开集，紧旗模型上没有固定旗。否则共轭至真抛物，幺根上按高度逐次用 $1-\operatorname{Ad}(m)\theta$ 消去幺根分量，该算子由有序积强正则可逆，遂得扭中央化群有额外分裂中心，矛盾。无固定旗时取有限开闭分割使相应对角块全零，故扭迹为零。这与假设矛盾。

## 3　读出两项结论

因此 $U$ 在 $\operatorname{Lie} C^\circ$ 上无非零权，因 $U\subset C^\circ$，得 $U\subset Z(C^\circ)$。于是 $C^\circ\subset C_D(U)=\widehat M$。若有第 2 项禁止的 $v$，实际 $W_\tau$ 作用在 $U$ 上包含于 $N_C(U)$ 的像，因可以在 $\widehat M$ 内调整到精确中央化 $\lambda$。同理 $w_0$ 的作用由 $N_D(U)\cap C\xi$ 取得，取向相反时同步换逆。此时 §二 的第二种情形迫使扭迹为零。引理得证。

**要点。** 第 1 项没有把 $U$ 命名为参数中央化群的极大环面。它只用了 $\operatorname{Lie}C^\circ$ 出现一个非零 $U$ 权就足以产生一面零墙。这允许在一般野情形先用半单秩归纳消去有根的中央化群。
