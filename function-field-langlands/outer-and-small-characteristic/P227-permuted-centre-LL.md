# P227　轮换分裂中心的实际次数格公式

在 P225 的拆域比较取

$$
         H=\operatorname{Res}_{E/F}G_E,\qquad
         A=A_H\simeq\mathbf G_m^3,\quad A'=A^\theta\simeq\mathbf G_m .
$$

$A$ 是 $H$ 的最大分裂中心，不把它和 $Z(H)$ 本身等同。因为 $E$ 为图域，$G_E$ 的中心是分裂三维环面，$H$ 的最大分裂中心取三份沿限制标量的对角。其上 $\theta$ 循环置换坐标。记 $C=F^\times\backslash\mathbb A_F^\times$，次数零部分体积一。则

$$
                  [A]=C^3,\quad [A']=C,\quad
                  [A]/(1-\theta)[A]\simeq C
$$

最后一个同构为三坐标乘积。约定与 [Labesse–Lemaire 第 8、11、14 章](https://arxiv.org/pdf/2102.02517v7#page=101)（下称 LL）一致。原 T341 假设中心次数上作用平凡。以下给本处非平凡作用所需的改动。

## 一　中央次数的 Fourier 变量

使用 P139 的 $\Xi_E$，可写为 $\langle c\rangle^3\subset[A]$，$\deg c=h>0$。确在全分解点的三支同时用一个 $E$ 有理余标，正是 $A$ 的一个标准余标作用于底域同一个素元；选择三份共同的倍数。固定格 $\Xi_E^\theta$ 为 $\langle c\rangle$ 的对角，余格 $\Xi_E/(1-\theta)\Xi_E$ 按乘积亦为 $\langle c\rangle$。

对紧支测试 $f$ 取

$$
 J_f(a)=\int_{A'(\mathbb A)H(F)\backslash H(\mathbb A)}
             \sum_{\gamma\in H(F)}
               f(a^{-1}x^{-1}\gamma\theta(x))\,dx .
$$

支撑为 T341 §一 及 N062 §二 的类型，保证原始椭圆展开且所有中央平移后的真抛物核为零。此式仅依赖 $a$ 在 $[A]/(1-\theta)[A]$ 的类，且在该商光滑紧支。确乘积坐标的次数受 $f$ 支撑所限，其余两方向用中心变量平移 $x$ 消去。于是

$$
              T_{E,\theta,\Xi_E}(f)=h\sum_{i\in\mathbf Z}J_f(c^i).
                                                                  \tag{227.1}
$$

这里右边以余格的任一代表读取。由 P139 §一 展开，中心积分由 $\Xi_E^\theta$ 改为 $[A']$ 的商，体积比正为 $h$。固定格在余格的像为立方，若误在此步只用固定格作求和索引，就会丢失两类。

对 LL 的谱侧作同样的 Fourier 识别。按 T340 (340.3) 和 N172 §一，固定层后为有限多个幺正紧片上的连续密度。每份返回 $\tilde u$ 的中央字 $\xi$ 满足 $\xi^\theta=\xi$，故是 $C$ 上的字。中央平移的标量正是 $\xi(a)$，权迹先取交织部分的值，测试仅在右端。每片沿

$$
         \sigma\star\mu\longmapsto(\omega_{\sigma\star\mu}|_{[A]})
                                     \ \in\widehat C
$$

满到各自连通片，因为可乘 $\theta$ 不动的共同幺正次数字，中心次数像只差有限指数。按 T341 §二 分解，条件纤维维数为

$$
                   \dim\mathfrak a_M^{\tilde u}-1 .             \tag{227.2}
$$

平移不变测度的分解包括所有有限核分支，因局部截面而沿 $\widehat C$ 连续。故 Fourier 变换给逐字等式。

## 二　孤立项的分母

按 [LL 引理 14.5.1–2、命题 14.5.3](https://arxiv.org/pdf/2102.02517v7#page=202)，零维项以 $\Xi(H,\theta,1)=\widehat C$ 的每个次数连通片体积一作积分，故在每个 $\xi$ 上的密度为

$$
 \sum_{[M]}\frac1{|W^H(M)|}
   \sum_{\tilde u\in W^{\widetilde H}(M)_{\rm reg}}
   \frac{\displaystyle
      \sum_{\sigma:\ \tilde u\sigma\simeq\sigma,\ \omega_\sigma|_{[A]}=\xi}
       \operatorname{tr}\!\left[
          \mathbf M_{P\mid\tilde uP}(0)\,
                \rho_{P,\sigma,0}(\tilde u,f,1)\right]}
        {|\det(1-\tilde u\mid\mathfrak a_M/\mathfrak a_H)|}.
                                                                  \tag{227.3}
$$

这里 $\sigma$ 按母的实际离散表示同构类取，包含全部次数扭，迹在其整个重数空间上读取。因三坐标轮换，
$j(\widetilde H)=|\det(1-\theta\mid\mathfrak a_H/\mathfrak a_{A'})|=3$。
若先对 $[A']$ 的字积分，确有此分母。但在 LL 引理 14.5.2 中已经把固定字纤维的三个次数解并回，它来自 $\widehat C$ 的次数连通片限制到 $[A']$ 的三次映射，见 LL 引理 8.1.5。改用余格的字 $\xi$ 时不可再除三。

将 (227.1) 施于每个连通片。对 $\xi(c)$ 这一变量，条件 $\xi(c)=1$ 给等距 $h$ 个解，(227.1) 中的 $h$ 抵消 Fourier 选取给的 $1/h$。严格地可先用 Fejér 求和，左端只有有限非零项，右端按连续性取值。故周期化迹中的 (227.3) 对所有 $\xi(c)=1$ **逐字求和**，没有额外因子。此条件恰为三坐标上的 $\theta$ 不动中央字在 $\Xi_E$ 上平凡。非零维项也按相同的有限字取条件密度。

## 三　共同筛选

依 N062 §二 和原 T342 分两步操作。先对全树各实际层，通过共同的 $E$ 全分解球点选出命中 $y$ 的所有孤立项。全树包括 P225 普通主群、三阶低端及其第二核扩张在普通稳定式中的所有实际后继。核字及固定周期均先处理，未固定的紧方向按层有限分解。在平移点要求在图及全部截面处拆开，要求各命中头的 Frobenius 半单部生成连通环面。包含非椭圆时仍可按 N052 §一 选取，因为只需对已确定的有限个 $\ell$ 进线性化同时在幺附近取点。非椭圆分支的幺正性来自 P214 的有限像，其他分支按算术椭圆性得到。于是所有命中项的 Iwahori 读数相对球线均乘同一个 $c_N$，可选大 $N$ 使其非零。扭端此处只在一支用平移，其余支为球单位。

定下 $N$ 后取另一个次数超过 T342 的几何排除界的全分解点。按其 §五 作星球乘子的高幂，任何正维片的目标纤维均为 Haar 零集，因为相对次数扭到该支的 Satake 环面商为有限到像。故按 (227.2) 的连续密度，正维项趋零，孤立项保持。母及各低群的最大分裂中心若作用平凡，就用原 T341，无须作本篇前两节的改动。大次数点可随正则小片及 $N$ 改变。得到的是每一固定层的孤立项精确等式，随后才对 P138 取极限。
