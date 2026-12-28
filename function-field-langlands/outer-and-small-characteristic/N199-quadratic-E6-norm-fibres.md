# N199　二次外 $E_6$ 的拆域延拓及第二核的范数计数

取 $E/F$ 为任意可分二次扩张，$\Pi=\Gamma_E$，$\sigma\in\Gamma_F\setminus\Pi$。物理准裂模板 $G$ 用原 R3114 §二 或 [S006](S006-neutral-fibre.md) 的正规补全。对偶为

$$
 \mathcal D=\widehat G=(D\times D_0)/Z,\qquad
 D=E_{6,\mathrm{sc}},\quad Z=\mu_3 ,
$$

图对合 $\theta$ 在 $Z$ 取逆，在 $D_0,D_0/Z$ 的余标格均为一个二元轨道。以下是对偶特征零的计算。在 $F$ 的特征二、三不需要改动。

给定一份算术椭圆 $b:\Gamma_F\to\mathcal D\rtimes\langle\theta\rangle$，交换投影有限，令 $\alpha=b|_\Pi$，假设像中有一份中央化群恰为极大环面的元素。写

$$
 A=C_D(\alpha),\qquad T=A^\circ,\qquad t=\dim T,\qquad
 \varphi=\operatorname{Ad}(b(\sigma))|_A,\qquad S=A^\varphi,\qquad
 N(a)=a\varphi(a).
$$

因 $A$ 包含在一个极大环面内，它是可对角化交换群，$\varphi^2=1$。由椭圆性 $S$ 有限，$\varphi|_T$ 是取逆。故 $N A\subset S$ 有限。先不假定 $A$ 连通，也不假设 $T\ne1$。

## 一　全部严格延拓

$C_{\mathcal D}(\alpha)=D_0 A$。由 $Z^\theta=1$ 及 $D_0^\theta\to(D_0/Z)^\theta$ 满可得

$$
 C_{\mathcal D}(b)=D_0^\theta\times S .
$$

确交换投影不变的元素可先乘 $D_0^\theta$ 落入 $D$。相应的参数分量群就是 $S$。

对齐在 $\Pi$ 上的值后，所有严格延拓的同构类由 $H^1(C_2,D_0 A)$ 给出。所有 $(D_0/Z)$ 值的一余圈皆为余边界，由两坐标互换立见。因此先可要求 $b'(\sigma)=a b(\sigma)$，$a\in A$。两种这样的表达若共轭，共轭者在 $D_0 A$，交换投影不动，如上可除 $D_0^\theta$。于是

$$
 \mathscr B(\alpha)=\ker(N:A\to S)/(1-\varphi)A,\qquad
 n(\alpha):=|\mathscr B(\alpha)|
                 =\frac{|S|}{2^t |N A|}.                         \tag{199.1}
$$

最后一等式的证明如下。写 $P=A/T$，$1-\varphi$ 在 $T$ 上为平方，故 $S\to P^\varphi$ 满、核为 $T[2]$，且 $(1-\varphi)A\supset T$。$N$ 从 $P$ 出发，核阶为 $|P|/|N A|$。再除 $|(1-\varphi)P|=|P|/|P^\varphi|$ 即得。各延拓对 $A$ 的作用相同，因 $A$ 交换，故都椭圆。选取有限阶代表可行，因为可乘 $T$；由有限指数限制知完全可约、连续、有限分歧。交换投影也完全相同。

## 二　第二核的精确计数

用 [P223](P223-cubic-domain-geometry.md) 的标记方式，暂取 $s\in D$ 非幺、有阶 $j$。非平凡第二核规定的字为二次域字，物理低群 $Y_s^+$ 的连通对偶及额外投影为

$$
    L=C_{\mathcal D}(s),\quad
    L_s^+=(L\times\mathbf G_m)/\langle(s,\zeta_j)\rangle,\qquad
                    [h,z]\longmapsto z^j .                       \tag{199.2}
$$

这里只用真固定升。对偶 $L$ 连通，因为 $D$ 单连。代表置入紧闭基本 alcove 后，其类被 $\theta$ 保持当且仅当 $\theta(s)=s$。正根取高正根中在 $s$ 取一者；保正作用唯一，因为稳定 $s$ 的 Weyl 群即低 Weyl 群。

该作用可取为实际 $\theta$ 在 $L$ 上的限制。说明钉扎。对 $\theta$ 固定的任一正根 $\gamma$，取 $(\gamma,\alpha_i)>0$ 的简单根。若 $\gamma$ 非简单，内积为一。沿 $i$ 的图轨道作反射之积；轨道中两根若不同必正交。该积在 Weyl 群有 $\theta$ 固定的 Tits 代表。变换后仍为正根，因能被反到负室的正根只能支撑在这一个互相正交的轨道中，且高度下降。递归至固定简单根，故固定根线的图作用皆为正。成对的低简单根线可相互搬运。由此在推回母标签时可用直接包含，核因子图作用平凡。

对一份在 $\Pi$ 给出 $\alpha$ 的带第二核头，沿 $[h,1]$ 识别幺纤维。取 $\zeta_j=\exp(2\pi i/j)$，并固定 $z_0=\exp(\pi i/j)$。在奇元 $\sigma$ 的值写成 $[h,z_0]\theta$ 是唯一的。令 $x=h\theta$，有

$$
 x\alpha(g)x^{-1}=\alpha(\sigma g\sigma^{-1}),\qquad
 x^2=s\alpha(\sigma^2),\qquad xsx^{-1}=s.                         \tag{199.3}
$$

确第二式由 $[h\theta(h),\zeta_j]=[s^{-1}h\theta(h),1]$ 得到。取逆的核约定只改变成对标记。对齐 $\alpha$ 后 $x=c b(\sigma)$ 且 $c\in D_0 A$，由 $s\in D$ 有 $N(c)$ 在 $D_0/Z$ 的投影为一。按第一节的两坐标论证可把 $c$ 改为 $a\in A$。此时恰有 $s=N(a)$。

反向，给 $a\in A$ 且 $N(a)=s\ne1$，取 $x=a b(\sigma)$。同时共轭 $s,\alpha,x$，将 $s$ 搬至上述代表。因 $x$ 固定 $s$，有 $x\in L\theta$。于是 (199.3) 定义真实的 $L_s^+$ 参数。可先将 $a$ 改为有限阶代表，故前节的连续性等结论相同。低中心的图不动单位部不能超过 $D_0^\theta$，因任何额外方向将给 $A$ 上的非零 $\varphi$ 不动 Lie 方向。因此这个 $s$ 自动给出模中心椭圆的低边，低头本身也算术椭圆。普通延拓配任一 $s\in S$ 同理，额外坐标及平方的修正都省去。

计数时使用同时共轭。对齐 $\alpha$ 以后 $D_0 A$ 中的共轭者不能更改 $s$。反向将 $s$ 搬入基本 alcove 的两种选择只差 $L$。故即使 $S$ 中两个元素在 $D$ 共轭，也要保留它们在已对齐纤维的不同贡献。固定 $s$ 后，第二核的全部解精确为

$$
 \{a\in A:N(a)=s\}/(1-\varphi)A .
$$

确固定坐标 $z_0$ 后共轭者的额外坐标约掉，等式在幺纤维上是真等式。于是当 $s\in N A$ 时有 $n(\alpha)$ 份，否则为零。普通方向对每一 $s\in S$ 都有 $n(\alpha)$ 份。

## 三　分母

写 $d_L=|\pi_0Z(L)^\theta|$。普通低头的中央化群为 $D_0^\theta\times S$，因为它先要交换 $\alpha$ 及普通奇实施元，且这些中央化者全在 $L$。固定中心模 $D_0^\theta$ 的阶为 $d_L$。第二核中每个中央化者可任取代表 $[u,z]$，交换条件等价于 $u\in D_0^\theta\times S$，因额外坐标在算术共轭下固定。同理固定中心是 $(Z(L)^\theta\times\mathbf G_m)/\langle(s,\zeta_j)\rangle$。所以两种分量群恰有同一阶

$$
                |\mathcal S_{\rm low}|=|S|/d_L.                 \tag{199.4}
$$

这里 $s$ 在 $\pi_0Z(L)^\theta$ 中确有阶 $j$，因为 $D_0^\theta\cap D=1$。带核的几何系数用 $d_L^{-1}$，由 [N063 §三](N063-outer-cyclic-geometry.md) 及 P223 §二，故每份贡献 $1/|S|$。对普通端和域扭端分别把所有非幺方向计入，若这些稳定低列在泛测试上的值为一，则相应数为

$$
 \frac{n(\alpha)(|S|-1)}{|S|},\qquad
 \frac{n(\alpha)(|N A|-1)}{|S|}.
$$

特别两数之差恰为

$$
                    n(\alpha)-2^{-t}.                            \tag{199.5}
$$

这给出与域扭幺正返回的行列式相同的分数。没有将 $A$ 的有限分量商误作母上的返回 Weyl 群。此条只完成严格延拓、标记和分母，尚须在算术谱比较中保证球筛所见为同一个 $\alpha$，并验证第二核的地方泛值与真实域扭迹。
