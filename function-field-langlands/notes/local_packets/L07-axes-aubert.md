# L07  稳定双轴虚行与 Aubert–Hermitian 对偶

沿 L01 至 L06。先在分裂物理中心连通模板上证明。约定普通 Aubert 算子 \(D_G\) 的母项系数是 \((-1)^{\dim A_L^{\rm phys}}\)，Hermitian 对偶在虚迹上按共轭线性延拓。取 \(\psi^\dagger\) 为互换两轴后的参数，将两个 \({\rm SL}_2\) 同时作内共轭，使其三项 \(2x,X,Y\) 为原来的 \(-2x,Y,X\)。记
\[
         a=\dim Z(D)^\circ+\operatorname{rk} R^\circ,\qquad
         r=\operatorname{rank}\operatorname{Hess}_X(l_Y|_{CX}).
\]
则 L01 的稳定虚行满足
\[
 \boxed{\quad D_G^h A_G(\psi)=(-1)^{a+r} A_G(\psi^\dagger).\quad} \tag{31}
\]
这是全测试上的式子。证明只用稳定普通迹和泛超尖权，未要求高端一般 Kazhdan–Lusztig 假设。

## 1  规则余法向与 Hessian 退化方向

设 \(d=\dim V,\ d_X=\dim CX,\ d_Y=\dim CY\)。\(C=C_R(2x)\) 在 \(V\) 与 \(V^\vee\) 上均只有有限轨道。\(C\) 轨道 \((X,Y)\) 在 \(CX\) 上的余法丛中开稠密，取连通分支时理解为 \(C^\circ\) 的相应开轨。证明用 L01 的双轴分解。在 \(V_m^D\otimes V_n^A\) 中，\(Y'\in V^\vee\) 与 \(X\) 交换的可能双权只有
\((m,-m-2)\)，各副本贡献一维，条件为 \(n\ge m+2\) 且同奇偶。它们全由 \((m,-m)\) 的 \(C_X\) 李代数方向对 \(Y\) 作用得到。此即 \(C_X\) 在余法纤维有开轨。两轴交换后同理。

由此 \(\dim C(X,Y)=d\)。不同 \(C^\circ\) 轨道的余法丛闭包均为 \(d\) 维不可约，故 \((X,Y)\) 不落在另一份闭包内。L01 §4 的 Hessian 核是 \(C_Y X\) 的切空间，得
\[
 \dim C_Y X=d-d_Y,\qquad
       r=d_X+d_Y-d,\qquad
 \dim C_X Y=d-d_X .
 \tag{32}
\]
所以两轴互换时 \(r\) 相同。

## 2  线性函数与横截二次测试

对 \(C^\circ\) 不变的构造函数 \(p\) 用 \(I_{X,f}(p)\) 表示 \(X\) 处函数值减 \(f\) 的局部邻近纤维 Euler 积分。这里 \(f(X)=0\)。记 \(l_Y(Z)=\langle Y,Z\rangle\)。若 \(f\) 满足 \(df_X=Y\) 且限制到 \(CX\) 的 Hessian 非退化，则
\[
           I_{X,f}(p)=(-1)^{d_X-r} I_{X,l_Y}(p).
 \tag{33}
\]
说明如下。轨道在此可作 Whitney 分层，因为代数群轨道有限，Whitney 坏集在每个低轨道中为不变真闭子集，故为空。取 \(X\) 处横截光滑小片和群的局部坐标，得到轨道方向与小片的乘积，\(p\) 沿轨道方向常值。可先取 \(C_Y X\) 方向，再取余下 \(r\) 个轨道方向。前一段用 \(C_Y\) 元搬运，所以 \(l_Y\) 不依这些变量。余下方向有非退化二次部，由带参数 Morse 引理，消去它们等于把横截指标乘 \((-1)^r\)。对 \(f\) 则可一次消去全部 \(d_X\) 个轨道方向，乘 \((-1)^{d_X}\)。两种横截函数在原点的微分相同，均为规则余法向。由第 1 节，它们的法向 Morse 数据相同，得 (33)。所用一般局部事实是复分层 Morse 理论中的法向 Morse 数据仅依赖规则余法向，以及增加一个非退化复二次变量使茎减邻近纤维的 Euler 指标变号。参见 [Goresky–MacPherson 的分层 Morse 理论](https://www.math.ias.edu/~goresky/pdf/SMT.pdf) 与 [Maxim–Schürmann §3](https://people.math.wisc.edu/~lmaxim/handbook.pdf)。

## 3  旗簇子丛与对偶子丛的局部指标

取 L06 §5 的固定旗簇开闭部分 \(F\)，其光滑射影，取子丛 \(E\subset F\times V\) 及对偶正交子丛 \(E^\perp\)。记
\[
 p(Z)=\chi\{b\in F: Z\in E_b\},\qquad
 p^\vee(W)=\chi\{b\in F: W\in E_b^\perp\}.
\]
两者都是 \(C^\circ\) 不变的。断言
\[
          I_{X,l_Y}(p)=(-1)^r I_{Y,l_X}(p^\vee).
 \tag{34}
\]

取一般可逆对称映射 \(Q:V\to V^\vee\)，置
\[
 f(Z)=\langle Y,Z-X\rangle+\tfrac12\langle Q(Z-X),Z-X\rangle,\qquad
 g(W)=\langle W-Y,X\rangle+\tfrac12\langle W-Y,Q^{-1}(W-Y)\rangle .
\]
可使 \(f,g\) 分别在两个轨道上有非退化 Hessian。各条件均为非空 Zariski 开条件，取逆在可逆对称型上是自同构。由附近纤维的 proper base change，对 \(p\) 的 \(I_{X,f}\) 等于逐 \(b\) 积分 \(E\) 上 \(f\) 在 \((b,X)\) 的局部指标。若 \(Y\notin E_b^\perp\)，沿纤维已有非零导数，此项消失。对 \(p^\vee\) 也只能在同时满足 \(X\in E_b,\ Y\in E_b^\perp\) 的旗有贡献。

在每个这样的旗附近，对光滑空间
\[
           \{(b,Z,W): b\in F,\ Z\in V,\ W\in E_b^\perp\}
\]
考虑同一个函数
\[
                    H(b,Z,W)=f(Z)-\langle W,Z\rangle .
\]
在 \(Z\) 变量配方，唯一临界点为 \(Z=X+Q^{-1}(W-Y)\)。消去 \(d\) 个变量后，余函数是 \(-g(W)\)，因为 \(\langle Y,X\rangle=0\)。反向在局部取 \(V=E_b\oplus F_b'\)，消去 \(Z\) 的 \(F_b'\) 分量及 \(W\)。这两组变量的混合配对可逆，联合 Hessian 非退化，余函数是限制到 \(E\) 的 \(f\)。此处消去的复变量数 \(2\operatorname{rank}(E^\perp)\) 偶。在两边，\((b,X,Y)\) 都对应所述临界值，乘函数以 \(-1\) 不改变 Euler 指标。由二次稳定化因此
\[
                      I_{X,f}(p)=(-1)^d I_{Y,g}(p^\vee).
\]
这里无需取 \(Q\) 使它在所有 \(E_b\) 上非退化。两端用 (33) 除去横截测试，指数差的奇偶为
\[
          (d_X-r)+d+(d_Y-r)\equiv r\pmod 2
\]
由 (32) 即得 (34)。

## 4  回到普通测试

对 L01 式 (6) 取 (17) 的泛超尖权，再用 L06 式 (29)。每一份被积函数恰为上节的 \(p\)，而 \(x,y\) 同时反号的对偶参数簇给相应 \(p^\vee\)。同一个 \(\Omega\) 在两个方向搬运同一个参考位置。由 (34) 和两边相同的 \((-1)^r\) 规范，
\[
                  W_P(A_G(\psi);y)=(-1)^r W_P(A_G(\psi^\dagger);-y).
\]
权均为整数。用 L04 式 (18) 及 \(a=\dim A_M^{\rm phys}\)，得 (31) 在各旗各权上的等式。双方是稳定有限行且支在同一半单头。L04 的单射给 (31) 在全部测试上成立。

## 5  当前界限

(31) 是稳定行的等式。把它逐个有序内窥方向送回 \(J\) 时，仍须核对母的连通中心补全、Aubert 与有序转移的符号、\(t_D t_A\) 的增强标量，以及真实载体的幺性。仅由 (31) 不可宣称全部虚增强已经有效。
