# P185　任意底特征及任意外图的准裂稳定 Jacquet 旗公式

采用 [P184](P184-stable-detection-plancherel.md) 的符号和输入。设 $u$ 为有界 Weil 头，$x$ 为其固定的实方向，$z\in\operatorname{Lie}R_{[x,-]=1}$。按相容三元组取 $x-h_z/2$ 的中央化母，在母上用 $(u,\iota_z)$ 的泛一单位行，乘实字后正规归诱，记所得稳定标准行为 $P_G(u,x,z)$。给标准旗 $Q$ 及其母 $B$，置

$$
 \mathcal Q=\big\{\widehat Q'\in D/\widehat Q:
       u\text{ 保持 }\widehat Q',\quad x,z\in\operatorname{Lie}\widehat Q'
                                  \big\}.
$$

将旗搬回标准位置再取 Levi 商，记商数据为 $u',x',z'$。则

$$
          r_Q P_G(u,x,z)
             =\int_{\mathcal Q}P_B(u',x',z')\,d\chi_c.               \tag{185.1}
$$

特别原 L102 (278) 及 [N074](N074-outer-refined-Jacquet.md) 的地方输入一可由 P166–184 给出，除列明的分裂槽 (92.1) 等输入外，本步没有底特征下界。

## 一　椭圆轴上的旗读数

沿 P184，实际旗 $P$ 给 $R^\circ$ 内含 $T$ 的 Borel $B_0$，记

$$
 \Omega=N_R(T,B_0)/C_R(T),\qquad
 \mathcal F_P(x,z;y)=
    \{\mathfrak b\in{\rm Bor}(\mathfrak r):
         x,z\in\mathfrak b,\quad x_{\mathfrak b}=y\}.
$$

这里 $x_{\mathfrak b}$ 由搬至 $\mathfrak b_0$ 后投到 $\mathfrak t$ 取得。$W=W_0\rtimes\Omega$。有

$$
         W_P(P_G(u,x,z);y)=
              \sum_{\omega\in\Omega}
                   \chi_c\big(\mathcal F_P(x,z;\omega^{-1}y)\big).   \tag{185.2}
$$

先设 $\Phi=(u,\iota)$ 椭圆、$x=h_\iota/2,\ z=d\iota(e)$。此时标准行是 $L_{G,\Phi}$，且 $z$ 在 $R^\circ$ 导部 distinguished。模型上用原地方卷第 20 章 §一 (20.2)，即 $y\in W_0 x$ 时，$D_{G',P',1}(y)=a_z\chi_c(\mathcal F_P(x,z;y))$，$a_z>0$ 与 $y$ 无关。这里用的是同剩余基数的混特征分裂 Iwahori 模型，幺幂形式度与广义权重数都在该模型取。模型根系由复中央化群给出，实际野根线不再参与。相应正实 Hecke 参数为同一 $q$，未把任意野块假设为 Iwahori 块。若 $y\in Wx$，可由 $\Omega$ 搬回 $W_0x$，可选搬运数恒为 $W/W_0$ 中稳定 $W_0x$ 的子群阶，搬运前后模型 Haar、$a_z$ 及对应权重数相同。

对 $y\in Wx$，P184 (184.3) 中所有离散件的头由推高共轭和完成唯一性都是 $\Phi$。用 [P181](P181-all-centre-formal-degrees.md) 后实际测得

$$
    W_P(L_{G,\Phi};y)=
       \frac{\kappa_M D_{G',P',1}(y)}
            {\kappa_G d_{M'}(1) k_\Phi}
              \sum_\sigma\lambda_\sigma d_M(\sigma)
                                    c_{G,\sigma}(\nu^y).
$$

该和在 $Wx$ 上恒定。确 $W$ 同时搬运整表 $\sigma$、权 $\lambda_\sigma$、其形式度与实指数，两个 Plancherel 因子按对应 Weyl 位置或模型根图自同构不变。这里不对单个 $\sigma$ 断言其因子在全轨道恒定。比例常数还与实际旗的选取无关，两向复合及 Iwasawa 常数在换旗后不变。取 $x$ 位于 $P$ 的正闭室，$y=x$，右侧旗公式为 $|W_x|$。确每一 $\omega$ 的非空份是 $C_{R^\circ}(x)$ 的整份旗簇，权一空间包含在正幺根内。按 P184 (184.2) 左侧也是这个数，故比例为一，得椭圆情形。若 $y\notin Wx$ 两端同零。

## 二　归诱和全旗

一般 $P_G$ 可先在一母 $L$ 上取椭圆温行，乘 $x-h_z/2$ 的实字再归诱。把 $A_L$ 放在 $T$ 内。所用 $T$ 可同时含 $x$ 及 $h_z$，换旗时按共同搬运。几何引理中欲命中 $M$ 的超尖项，必须将 $\widehat L$ 搬到包含 $\widehat M$ 且有界母头可在搬后母内与 $u$ 对齐的位置。因对齐后可在有界部的母中央化群单位分量内再对齐极大环面，此种位置由

$$
            W/W_L,\qquad
       W_L=N_{C_{\widehat L}(u)}(T)/C_R(T)
$$

逐个给出。反向各代表确有实际有理位置，理由同 P184。于是读取的是各位置的 §一 母读数加实字平移，权随整份超尖表搬运。

几何侧取 $A_L$ 作用于全旗。它交换 $u,x,z$，非固定部分的紧支 Euler 数为零。固定旗按同一组相对位置分成母旗，商中的实方向正多出上述实字。可具体按原 L102 §三 将 (185.2) 右端视为实际对偶全旗的 Euler 数。即在 $\widehat P$ 型旗中，先保留 $u$ 保持且商紧部为指定 $u_M$ 的旗。$u$ 的闭包线性约化，在旗幺根的各向量商上一次上同调为零，故能在旗内把它对齐到母。所得旗族为

$$
                      R/(C_R(T)U_{B_0}).
$$

映到 $R^\circ$ 的 Borel 后，离散标架恰由 $\Omega$ 给出。保留 $x,z$ 和商中实方向 $y$ 的条件给右边各 $\mathcal F_P$。商幺零为零，因商紧部在母椭圆而中央化群单位部是环面。固定旗的 $A_L$ 位置和上述双陪集于是逐份相同，得 (185.2) 对任意标准行。

## 三　部分旗和等式

对 (185.1) 两边在 $B$ 上施全部 (184.1)。左端按 Jacquet 传递只读 $G$ 上的细旗，右端是先取 $\widehat Q$ 型旗，再在其商上取细旗的 Euler 积分。两者是同一个代数旗族，因保持 $u$ 和包含 $x,z$ 的条件与取旗商相容。商头种类有限，先在旗内用上述线性约化性搬运紧部，余下余标位置由有限 Weyl 集给定，固定分次内幂零轨道有限，可用 [N074 §一](N074-outer-refined-Jacquet.md) 的三元组论证。故紧支 Euler 推前适用，两边读数相同。

右端各项由稳定温行、实字及正规归诱给出，在母的模中心强正则点值稳定。左端由 P183 §一 也稳定。两者普通有限且有有限多严格头，P184 的共同单射即证 (185.1)。这里不需原地方卷第 17 章关于任意奇异测试上有序转移的陈述。
