# N151　胡 II 粘合曲线上的不可分修正项

[原文 II](https://hexagonmath.org/2611.00399v1) 的 “The curve and its square root of the dualizing line” 在混合特征的最终闭纤维允许非结点。此处若将 [N147](N147-G2-meromorphic-Whittaker.md) 的光滑曲线计算直接用于最终闭纤维，会漏掉有限长项。以下给出修正及每处的精确长度。

## 一　平方根的有限长商

设 $C$ 是特征二代数闭域上的约化射影连通 Gorenstein 曲线，$\omega$ 的各分量次数均正。令 $\mathcal K_C$ 是全商环层，定义有限双有理代数

$$
    \mathcal B=\{b\in\mathcal K_C:b^2\in\mathcal O_C\},
                       \qquad\mathcal T=\mathcal B/\mathcal O_C .
$$

这里是 $\mathcal K_C$ 内的**有理平方根**。它们都整，故 $\mathcal B$ 包含于有限正规化代数，$\mathcal T$ 支在奇点。

在 II 的闭纤维上，每个粘合点的完成环可写为

$$
       A=k[[t]][w]/(w(w^d-s)),\quad v_t(s)=j\ge1,\quad d\text{ 奇}.
$$

则

$$
         \boxed{\displaystyle
                \operatorname{length}_A\mathcal T_A
                     =\frac{d+1}{2}\left\lfloor\frac j2\right\rfloor .}
                                                                  \tag{151.1}
$$

确 $A$ 自由于 $k[[t]]$，取基 $1,w,\ldots,w^d$。反演 $t$ 后是可分代数的积，即全商环。对
$b=\sum_{i=0}^d b_i w^i$，

$$
      b^2=b_0^2+\sum_{1\le2i\le d} b_i^2 w^{2i}
                         +\sum_{2i>d}s b_i^2w^{2i-d}.
$$

右侧不同项使用不同基向量。于是 $i\le d/2$ 要求 $b_i$ 整，其余 $v_t(b_i)\ge-\lfloor j/2\rfloor$，相加即得。此计算与完成交换，也可由下面 Frobenius 商的挠子描述看出。普通结点 $j=1$ 无此项，$j=2,d=3$ 时每处已有两维。

更一般地，底特征为 $p$，$p\nmid d$，把 $\mathcal B$ 的平方改成 $p$ 次幂，右侧长度为

$$
      \sum_{i=1}^d
          \left\lfloor \frac{j}{p}
                     \left\lfloor\frac{pi-1}{d}\right\rfloor
          \right\rfloor .
$$

因为 $w^{pi}=s^r w^{pi-rd}$，$r=\lfloor(pi-1)/d\rfloor$，剩余指数在 $1,\ldots,d$ 间仍互异。

## 二　带可动零点的临界集

以 N147 的 $D_a,D_b$ 表示**另选**的两个约化除子，支在光滑开部、不交、与粘合点不交。在每个不可约分量 $C_i$ 取

$$
   m_i=\deg_{C_i}D_a>2\kappa_i,\quad
   n_i=\deg_{C_i}D_b>2\kappa_i,\qquad
   \kappa_i=\deg_{C_i}\omega .
$$

仍令 $L_a=\omega(-D_a)$、$L_b=\omega(-D_b)$。定义

$$
        \mathcal U_d=H^0(C,L_d\otimes\mathcal T).
$$


**命题。** 特征二下，N147 的约化临界集投影到 $Z$ 恰为

$$
       \mathcal U_d\ \oplus\
       H^0(D_a,L_e(D_a)|_{D_a})\
           \oplus H^0(D_b,L_h(D_b)|_{D_b}).                        \tag{151.2}
$$

第一项按 $x_d$ 扭，在 $Z$ 中的权为三。它与其余两项交换。在胡 II 的曲线上，它的维数是 (151.1) 的逐处和。特征零中间纤维则只须后两项。

**证明。** N147 的负次数、正次数消失按分量及 Gorenstein Serre 对偶仍然成立。光滑点处局部极阶计算照旧。在奇点，$u,v$ 都是单位，在各支的分式域先作 (147.3)。由环面值和 $x_{-a},x_{-b}$ 值可直接整解 $A,B,C$，因为用到的系数都是单位。再依 (147.5) 得到 $E,H$ 整，$D^2$ 整，但 $D$ 只属于 $\mathcal B$。逐点幂零条件只需在每个分量的泛点成立，再由闭性回到整个约化曲线。

对照 (147.6)，现在有

$$
  0\to L_d\to F_{C,*}(L_d^2(D_a))\to Q\to0,
                \qquad Q_{\rm tors}\simeq L_d\otimes\mathcal T.     \tag{151.3}
$$

确挠子只在奇点出现，且挠子元恰为在全商环是平方的局部类。取根唯一，与线丛换标相容。Frobenius 有限，完成时源、靶上由极大理想的幂定义的拓扑等价，因为 极大理想的 Frobenius 像生成的理想仍以该极大理想为根基。又挠子可用局部非零因子的某个幂的核计算，在一维取参数即可。故 (151.1) 可用完成求出。

设 $\nu:\coprod \widetilde C_i\to C$ 是正规化。$Q$ 映到各正规化分量按 (147.6) 构成的 $Q_i$ 的直像。此映射泛点同构，核为挠子，因为正规化商线丛的直像无挠。每个

$$
  \deg Q_i=\deg_{C_i}L_d +m_i+g(\widetilde C_i)-1
           =3\kappa_i-m_i-n_i+g(\widetilde C_i)-1<0.
$$

末步使用 $\nu^*\omega$ 是正规化典范线丛再加有效导子，故
$2g(\widetilde C_i)-2\le\kappa_i$。因此 $H^0(Q)=H^0(Q_{\rm tors})$。每个这样的类都可由 $L_d\otimes\mathcal B$ 的局部截面差拼出 $x_d$ 余圈。到 $H^1(L_d)$ 的连接单射由 $L_d$ 拉到正规化后严格负次数给出。故所有 $D$ 方向恰为第一项。

其余步骤与 N147 相同。$x_d,x_e,x_h$ 交换，三种主部同时实现，且各自连接单射。对可动零点的检查，第一项也沿子群 $T x_d x_e x_h$ 变动，所构造微分杀掉它的 Lie 代数。三个主部向量丛均在移动基上光滑。于是固定和可动版本都得 (151.2)。

## 三　对射影误差的修正

在 II 的中间至特殊这一步，若用 [N148](N148-projective-specialization-error.md) 的齐次核，移动的 $D_a,D_b$ 都取在承载 lisse 系数的光滑开部，且每个特殊分量都满足 §二 的次数条件，那么闭纤维的误差载体应写成

$$
               \mathbb P_{3,4,5}
                    (\mathcal U_d\oplus\mathcal P_a\oplus\mathcal P_b).
                                                               \tag{151.4}
$$

对最终两分量分别给零点排序时，可分别取全循环。主部非零模式在每个循环上必须全有或全无才对交替迹有贡献。若 $\mathcal U_d\ne0$，还须允许所有新零点的主部都为零、只有奇点修正项非零的情形。

这里有一个量词区别。若取的额外点都落在同一分量上，另一分量的负次数和 $Q_i$ 的消失未获保证。若把粘合除子本身换成约化除子，带标记提升的野惯性通常也不再适用。本修正不要求这两种替换。它保留了任意粘合重数，但只确定载体及其维数，尚未计算其上的层。
