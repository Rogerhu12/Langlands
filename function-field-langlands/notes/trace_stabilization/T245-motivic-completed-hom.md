# T245　HP 动机端与 FS 端在整 Frobenius 点的紧态射比较

这是朝 T229 (B) 的新路线。要用 [Li–Huerta，Hartl–Pink 曲线稿，5.11 及附录 B](https://math.mit.edu/~sdlh/papers/hp.pdf) 的比较，困难是主动处参数可以非椭圆，不能先把整个动机端丛叠换成基本开层。下面只比较**紧态射**在指定整 Frobenius 点的完备化。此方法可保留 T244 的余变量及幂等。以下把 HP 与 [Scholze，MG](https://people.mpim-bonn.mpg.de/scholze/MotivicGeometrization.pdf) 的扭系数识别及紧对象保性作为输入，沿 L272 的具体版本。尤其不将动机端有理对象一般地等同 FS 同名对象。

## 1　共同的有限环

令 $\mathcal O$ 为含 $\sqrt q$ 的有限 $\ell$ 进扩张整数环，$\ell$ 可取根数据的好素数。先在一个分裂中心连通模板和任意基本层上工作。令
\[
                 R=\mathcal O[\widehat G]^{\widehat G}.
\]
通过选定 Frobenius 升的闭合操作作用。只用到此 Noether 环的作用，可等价地选忠实整表的特征多项式系数、行列式的逆生成的有限型子环，因为完整环在其上有限。

对任一实际基本群 $G_b(k)$，$P_{b,J}=\mathrm c\text{-}\operatorname{Ind}_J^{G_b(k)}\mathcal O$，$J$ 为 pro-$p$ 紧开。关键是
\[
                       (P_{b,J})^{J'}\text{ 是有限 }R\text{ 模}.
                                                               \tag{245.1}
\]


[Fargues–Scholze 的整中心有限性在 DHKM，Cor. 3.5、pp.6,11](https://arxiv.org/pdf/2203.04929) 恰给 (245.1)。紧诱导从某个有限深度的紧开诱出，故在深度上有界。其中心作用经某一有限野层的游程环，且因无 $\ell$ 挠经约化环。这个约化环在 $\operatorname{Exc}(\langle{\rm Fr}\rangle,\widehat G)=R$ 上有限，见该文 Thm 2.3 后接 Cor. 2.6 前的计算。DHKM 用 $\mathbf Z_\ell[\sqrt q]$ 的版本即可，再扩整数环。对基本内型其群头仍为同一分裂根资料，由 FS IX.7.1 及 L272 §1 的约化比较，所用 $R$ 作用恰是两端基本层的同一作用。

两端各取 $X=T_U i_{a!}P_{a,J}$，$Y=T_V i_{b!}P_{b,J'}$，允许有限次平移、有限直和。$U,V$ 取整自由 Satake 格，含足够的直和及张幂以供有理代数表取直和项。则
\[
         H^j_a(X,Y):=\operatorname{Hom}_{a,\mathcal O}(X,Y[j]),
                  \qquad a=\text{mot},\text{FS}
\]
各为有限 $R$ 模且只有有限多次非零。这里 $a$ 同时用作实现下标时与基本层标记无关。按伴随只须计算
\[
                    (i_a^* T_{U^\vee\otimes V}i_{b!}P_{b,J'})^J.
\]
括号内为通常光滑层的紧对象，见 L272 §2 的同一论证。由基本层紧生成元、(245.1) 和 $R$ 诺特得到有限性。$R$ 的作用在上式可从任一源、靶计算，因两端 Hecke 都与谱中心交换，开层限制与余单位相容。


## 2　逐层极限

记 $H_{a,n}^j$ 为把 $X,Y$ 换到 $\mathcal O/\ell^n$ 的同一次 Hom。紧性与导出换底给自然短正合列
\[
       0\to H^j_a/\ell^n\to H^j_{a,n}
                    \to H^{j+1}_a[\ell^n]\to0.
\]
可在上一节最后一式直接验证，开限制、开延拓、Hecke 均保此换底。右端在约化映射下按 $\ell$ 乘，且因 $H^{j+1}_a$ 为有限 $R$ 模其 $\ell$ 挠被某一固定幂杀掉。故
\[
       \widehat R_{(\ell)}\otimes_R H^j_a
                      \simeq\varprojlim_n H^j_{a,n},                 \tag{245.2}
\]
左边下标表理想 $(\ell)$ 进完备，未局部化。按 L272 §2，右边两实现有自然同构，保留合成、Hecke、各腿 Weil 作用、刚性及普通基本层箭头。因在逐层比较中取的就是同一有限系数的核与相同开延拓，此处不需任何非基本层 $i_*$ 的有理比较。

设 $L=\operatorname{Frac}\mathcal O$，$R_L=R[1/\ell]$，$\lambda:R\to\mathcal O$ 为选定当地 Frobenius 的整类。所有从全域 Galois 有界 $\ell$ 进头来的点满足此整性，必要时扩大系数域。令 $R_\lambda^\wedge$ 为 $R_L$ 沿 $\ker\lambda_L$ 的完备化。存在同态
\[
                  \widehat R_{(\ell)}[1/\ell]\to R_\lambda^\wedge .
\]


确 $R/(\ker\lambda)^d$ 有限于 $\mathcal O$，故可将 $R$ 到它的同态先完备再取有理化，最后沿 $d$ 取极限。于是由 (245.2) 得两端的有理紧 Hom 在同一形式邻域的自然识别
\[
 \operatorname{Hom}_{\rm FS,L}(X,Y[j])\otimes_{R_L}R_\lambda^\wedge
       \simeq
 \operatorname{Hom}_{\rm mot,L}(X,Y[j])\otimes_{R_L}R_\lambda^\wedge .
                                                                  \tag{245.3}
\]
扩标和 Hom 交换因紧性，也可在 §1 伴随后的普通光滑层上做。合成与所有列出的操作仍相容。对任意有限生成投射的光滑层改用有限直和的 $P_{a,J}$ 的直和项。所有投射幂等及普通箭头在两端相同。扩至 $\bar{\mathbf Q}_\ell$ 时可先在有限域上取包括这些幂等的有限组资料，再将完备局部环换到代数闭系数的同一完备局部环。有限性使两次完备的结果相同。

## 3　对 T244 的用法

取 T244 §2 的完备箭头，在 FS 端先把有限多份原附 $D_0$ 箭头忘为通常紧箭头，再按 (245.3) 传送。在共同 $\mathfrak m$ 零化子上，$R_L$ 通过点 $\lambda_L$ 作用，因为源 $P_i$ 上 $R_L$ 按同一普遍母扭计算。即使基本分支不同，任何一次正规化子或有限商字扭也在对应的两个点之间计算。半线性时相应搬运 $R_L$ 完备邻域。


具体地，在每个环境对象上取
\[
     \operatorname{Hom}_{\rm mot,L}(X,Q[j])[\ker\lambda_L].
\]
其上原有的紧箭头预合成作用按完备系数的点值延至 (245.3) 整个右边，因为 $\ker\lambda_L$ 对输出也为零。再取其中 $\mathfrak m$ 零化子，对原附变量箭头，忘却后的箭头仍与 $D_0$ 每个生成元严格交换，此性质由 (245.3) 的合成相容保留，故预合成保持相应零化子。至此才可用 T244 (244.1) 把有限和各自乘 $\Lambda$ 系数点值。这个步骤与表示选择无关，因为先对附变量箭头得到了一个按 $D_0/\mathfrak m$ 作用的模映射。因而完备附变量的全部合成恒等保留，包括半线性箭头乘积及求平均。若普通坐标间附变量次数非零，T244 §2 的互素支撑消失在传送前已证。

无需把整个附变量态射复形在动机端与 FS 端比较。既不要求对 $Q$ 作代数化或完备化，也不要求 $(\ker\lambda_L)$ 的零化子正合，末端只对已裂的直和取零化子。对有限地点的外积按同一论证逐因子应用，或在共同 Frobenius 环上作上述有限计算。

