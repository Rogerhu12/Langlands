# P094　特征二保全整条微茎函子及两纤维迹公式

**命题。** 在胡伯阳 [II](https://hexagonmath.org/2611.00399v1) “From a microstalk to a rational trace” 的赋值基设置中，容许闭纤维特征二，仍取有理 $\ell$ 进系数，$\ell$ 在基上可逆。设 $Y$ 为带 $\mathbf G_m$ 作用的光滑仿射图，$x_*$ 为不动截面，$f$ 光滑、齐次权二且沿截面为零。设 $P$ 强等变，在基上 ULA，并在 $Y-x_*$ 上沿 $f$ 对相对仿射线 ULA。记

$$
                     \mu_b(P)=(R\Phi_{f_b}P_b)_{x_*}[-1].
$$

则有忽略 Frobenius 的、在同伦范畴中自然且与移位交换的同构

$$
                              \mu_s\simeq\mu_\eta ,                 \tag{94.1}
$$

其中 $\eta,s$ 取一份指定的专化旗的两端。若 $s$ 处的数据定义在特征二的 $\mathbf F_q$ 上，带相容 Weil 结构，置

$$
       C_a=R\Gamma_c(\{x\in Y_s:\lim_{t\to0}t x=x_*,\ f(x)=a\},P_s).
$$

则

$$
       \operatorname{Str}({\rm Frob}_q;\mu_s(P))
          =\operatorname{Str}({\rm Frob}_q;C_0)
                   -\operatorname{Str}({\rm Frob}_q;C_1).          \tag{94.2}
$$

右侧只见本域的吸引点，特别适用于 $q=2$。不要求 $\mathbf F_q$ 另有非平凡乘法字。

## 1　以三次幂比较，不在三次特征空间上取算术迹

只需考虑泛特征零或二、剩余特征二的专化及其上方的特征零专化。令

$$
      Y'=Y\times\mathbf A^1_y,\qquad
           g=f+y^3,\qquad \widetilde P=\operatorname{pr}_Y^*P[1].
$$

重定义作用为

$$
                    t\cdot(x,y)=(t^3\cdot x,t^2 y).
$$

则 $g$ 权六。三次单位根的作用在 $Y$ 上恒等，在 $y$ 上是原始旋转。沿 $y\ne0$ 时 $3y^2$ 可逆，沿 $x\ne x_*$ 时按原文 “Changing the sign” 的光滑复合，故除去 $(x_*,0)$ 仍有相对仿射线上的 ULA。

对 $g,\widetilde P$ 用原文 “Successive specializations” 的三角。该引理不使用 $2$ 可逆，所需的是底上的 ULA 和相对直线的非 ULA 集包含在一个截面。误差项是 $g=0$ 这一不变子概形上的强等变专化锥之不动点茎，故整个 $\mathbf G_m$ 在其上同调平凡。取任一几何非平凡字 $\chi:\mu_3\to\overline{\mathbf Q}_\ell^\times$，得

$$
               \mu_{g,s}(\widetilde P)_\chi
                              \simeq\mu_{g,\eta}(\widetilde P)_\chi.
                                                                  \tag{94.3}
$$

允许 $\ell=3$，投影只在反演系数素数后作。比较在几何点上进行，故此处不要求 Frobenius 保持 $\chi$。

在每个几何纤维，$\mu_f(P)$ 是驯的。特征零自明；特征二时在 $t=u^2$ 下基变，新的 $u$ 权一。纯不可分基变不改变 étale 邻域及几何泛点的 Galois 群。由 II 检出证明第 3 步所用的 Verdier 齐次族论证，野惯性平凡，且在不动点处整个惯性在上同调平凡。具体地，考察 $\lambda u$ 在新图乘 $\mathbf G_m$ 上的附近圈，由作用同构可识别为沿作用映射拉回的 $R\Psi_u$，在不动截面上为常值。其反向单值为原驯惯性。也可先对 $R\Psi_u$ 使用该论证，再以典范三角得到 $R\Phi_u$ 的驯性。

由 [Illusie 定理 4.5](https://arxiv.org/pdf/1604.07004#page=35) 和 [命题 5.18、推论 5.25–5.26](https://arxiv.org/pdf/1604.07004#page=52)，代数闭几何底上，驯局部卷积选择相容核平凡化后为张量积。在此只需上同调函子。局部卷积使用移位归一后在驯模上正合，第二项 $y^3$ 的约化邻近纤维为 $\mu_3$ 的增广表示，集中在一个次数。因此按截断过滤每个总次数只有一个分次，函子性直接从模上的核同构得到，无须给整份复形选取上同调分裂。对有理系数亦可用原文 “Changing the sign” 的整层核论证，兼容的核平凡化在剩余层选后逐层提升。若整系数模型存在野挠性，先在几何惯性模上取野不变的正合直和项，反演系数素数后其余部分已为零，故不会改变结果。

自然性对旋转亦成立，故
$\mu_{g,b}(\widetilde P)_\chi\simeq\mu_{f,b}(P)\otimes L_b$，
其中 $L_b$ 是与 $P$ 无关的线，两端移位一致。选定两线的识别，(94.3) 给出 (94.1)。特别，若泛端微茎函子如原文同构于 $\Gamma(\mathfrak F_\rho,-)$ 张一条分次线，则对特殊端**原来的** $\mu_f$ 直接运用 II “Rigidity of the functor of global sections”。所以特殊端的原微茎 Frobenius 与谱系数的 Frobenius 在上同调上只差一个非零标量。若对 (94.3) 的全部非平凡字之和先作 Frobenius 迹，$q\equiv-1\bmod3$ 时会得到零；上面的顺序避开了这个问题。

## 2　特征二直接取两个吸引纤维的迹差

重复 $t=u^2$ 的纯不可分基变，记新图为 $Y''$，新复形为 $P''$，$\mathbf G_m$ 在 $u$ 上按权一作用。$Z=(u=0)$ 包含全部排斥集，令 $i,j$ 为闭、开嵌入，$Q=j^*P''$。按原 II “A nonzero microstalk trace gives a rational point” 第 2 步，用两次 Braden 及开闭三角，在 $x_*$ 处有

$$
                \operatorname{Hyp}_{Z}i^*Rj_*Q
                           \simeq \operatorname{Hyp}_{Y''}j_!Q[1].
$$

这里 $\operatorname{Hyp}$ 取吸引纤维的紧支上同调。右边在开集用 $u$ 缩放到 $u=1$，迹为 $-(q-1)\operatorname{Str}(C_1)$。

用原文 “Inertia and hyperbolic restriction”，左边为
$R\Gamma(I,\operatorname{Hyp}_Z R\Psi_u P'')$。
在带惯性和 Frobenius 的 Grothendieck 群里有

$$
    [\operatorname{Hyp}_Z R\Psi_u P'']
       =[C_0]+[(R\Psi_uP'')_{x_*}]-[P''_{x_*}].
$$

这是因为消失圈只支于 $x_*$。右边三项上的惯性在上同调平凡，第二项由 §一 的权一论证。故取惯性上同调后 Frobenius 超迹为

$$
                  (1-q)\bigl(\operatorname{Str}(C_0)
                                      -\operatorname{Str}(\mu_s(P))\bigr).
$$

这里超迹与所取 Frobenius 升无关，写成三个上同调平凡的项，避免要求整个扩张复形上的惯性作用已选定平凡化。两式比较后除以 $1-q$，即 (94.2)。紧支迹公式表明若微茎迹非零，就有 $f=0$ 或 $1$ 的吸引纤维上一个 $\mathbf F_q$ 点的茎迹非零。纯不可分基变在这两纤维上保持有理点及茎。

**范围。** 本篇只替换齐次函数构造完成后的守恒及迹检出。要求 $P$ 在指定截面外相对 ULA。坏素数下正则余伴随锥的几何仍须另做。
