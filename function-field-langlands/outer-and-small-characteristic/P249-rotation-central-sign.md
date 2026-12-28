# P249　循环置换、半 Tate 扭与中心符号

补 [N144](N144-trace-on-specialized-image.md) §三 的逐球算子匹配。[Liu，*Global Langlands functoriality over function fields*，第 99–102 页](README.md#liu) 明确区分循环置换和 Satake 修正对称。该文定理 6.1 假设 $p\nmid |W_G|$ 且半单，此处只借用其核的计算方法，在 [P244](P244-specialization-transpose.md) 的范畴 $C$ 重做所需部分。沿 P244 的 A1、A2、A3 记号，先取分裂 $G$。

## 一　中心格以前的多腿光滑性

令 $\mathcal U=\operatorname{Rep}(\check G)_{\rm Ran}$，
$K_A=(1\boxtimes H_A)v_k$，$A\in\mathcal U$。核的第一槽为输入，第二槽为输出，函子复合从右向左记。$f=\operatorname{Frob}_Y,\ T=f_!\simeq f_*$。在这里只取普通 $*$ 跟随紧支积分的核约定。定义

$$
       S(A)=R\Gamma_c(Y,(f,1)^* K_A).
$$

这保留修改的位置作参数时，就是通常多腿 Shtuka 的紧支上同调，见 [A3 (3.1) 和注 3.2.5](https://arxiv.org/pdf/2102.07906v2#page=27)。把位置测试层纳入 Ran 后得到上式。对非拟紧叠，紧支推前是在有界开上的余极限。

[Xue 定理 4.2.3](https://arxiv.org/pdf/2012.12833#page=2) 的陈述用了中心格商。说明它如何给未取商的结论。选一处支撑的中心格 $\Xi_0$，由分裂中心余标在当地一致化元上的值生成。它在初始丛的次数指标 $\pi_1(G)$ 上按有限指数自由子格平移。确到 $X_*(G_{\rm ab})$ 的复合是次数乘中心到交换商的等源。故按初始丛次数分解，商叠即每个 $\Xi_0$ 轨道取一份指标的对应叠之并。每份原指标的紧支上同调是商后紧支上同调的直和项，商前全部上同调是这些核的直和。因而在每个固定上同调次数均 ind-lisse。这里不要求单独一个初始次数的直和项稳定于部分 Frobenius。

于是 A3 §3.2 的证明适用，$S=S_0\circ\operatorname{Loc}$。用 P244 (244.1) 及紧支对偶计算

$$
    \operatorname{Tr}(H_A T,C)
          \simeq S(A\star\mathcal R)
          \simeq S_0(\operatorname{Loc}(A)) .
 \tag{249.1}
$$

在第一式中用 $f_!$ 在对偶另一腿变成 $f^*$。第二式用 $\operatorname{Loc}(\mathcal R)=\mathcal O$，在 [A3 推论 2.4.9](https://arxiv.org/pdf/2102.07906v2#page=26) 中这是乘法同构，不需要 Ran 中有幺箭头指向 $\mathcal R$。

## 二　核的旋转

先在线性化 $T H_A\simeq H_{dA} T$ 中取普通 Satake 运输，$d$ 作用于位置测试层，包含固定的半 Tate 扭。设 $\operatorname{tr}_!(Q)=R\Gamma_c(Y,\Delta^*Q)$，下式各 $K$ 及 $T$ 同时记对应函子核。循环映射

$$
 r_{A,B}:\quad
 S(B\star dA)=\operatorname{tr}_!(K_BT K_A)
       \longrightarrow \operatorname{tr}_!(K_AK_BT)=S(A\star B)
 \tag{249.2}
$$

由 $Y^2$ 上两个核的紧支积分交换两变量及两因子，取普通 Koszul 对称。该变换对 $A,B$ 分别自然，两侧都经 $\operatorname{Loc}$ 分解，故映射也下降。确 [A3 §2.3](https://arxiv.org/pdf/2102.07906v2#page=24) 给出连续泛函沿 $\operatorname{Loc}$ 的预合成全忠实，可分别对两个变量用该断言。故把 $A,B$ 都张 $\mathcal R$ 再将定位的两个单位消去，不改 (249.2)。

这正是 (249.1) 下的范畴循环性。详证如下。$C$ 可对偶，$D$ 可对偶，故 $j\otimes j$ 全忠实。后者对 $D$ 可由 A1 附录 F 的紧生成及拟紧开穷尽得到，无须专化保紧。再用 A1 §F.9.1，$C\otimes C\to\operatorname{Shv}(Y^2)$ 全忠实。在此像中，核复合、迹、循环同构由普通卷积、$\operatorname{tr}_!$ 及 Fubini 换位给出。先对纯外积核验，它对应 $M\mapsto d_k(E,M)F$ 的秩一函子，余极限延拓即得。

恒等函子的核是 $P_0=K_{\mathcal R}$，$H_A$ 和 $H_BT$ 的核分别为 $K_A P_0$ 和 $K_B P_0T$。因此两者循环交换正是对 $A\star\mathcal R,B\star\mathcal R$ 的 (249.2)。把两个 $P_0$ 化成一个时，用 $d\mathcal R=\mathcal R$ 及交换修改，将两份 $\mathcal R$ 相乘。这个收缩就是三角收缩，因为两侧属 $C\otimes C$，在所表示的函子上由定位后的单位乘法给出，外积全忠实。依前段下降即可证明循环图相容。

保留腿也成立。对两组腿分别张任意位置测试层，所得到的变换即 (249.2)。未积分的两侧均在曲线幂的 quasi-lisse 范畴中，各组位置的外积全忠实。由各曲线幂上的 Verdier 对偶，分组测试层检出这些对象之间的态射。或者对固定闭点的应用直接在测试层中取点层，交换积分保留求值定义。

## 三　修正符号的位置

对齐次修改块 $A$，记

$$
     e(A)=\sum_{\lambda\ \text{在该块}}\langle2\rho_G,\lambda\rangle
                       \pmod2,\qquad
     z_\rho=(2\rho_G)(-1)\in Z(\check G).
$$

它只依赖丛次数的改变量，因为各简单协根与 $2\rho_G$ 的配对是 $2$。$z_\rho$ 在齐次表示上作用为 $(-1)^{e(A)}$。非齐次块按此分解。对 (249.2) 的非空支撑，修正符号为

$$
                (-1)^{e(A)e(B)}=(-1)^{e(A)} .                     \tag{249.3}
$$

确修改路径从 $y$ 经 $A,B$ 到 $f(y)$，首尾次数的奇偶相同，故 $e(A)+e(B)=0$。路径旋转把
$y\to y'\to f(y)$
改写为
$y'\to f(y)\to f(y')$，
后段是对 $A$ 施 $f$，前段原样保留。这是部分 Frobenius 的底映射。系数比较中，[V. Lafforgue 注 1.19、1.21 及命题 3.3](https://arxiv.org/pdf/1209.5352v10#page=50) 在普通 Koszul 对称外另取 (249.3)，并在移动的块取 $q^{-\dim/2}$。后者已在半 Tate 归一中。

因此若从普通核交换开始，应在 $T H_A\simeq H_{dA}T$ 的已选线性化中将移动块再乘 $z_\rho$ 的作用。它是张量自同构，和融合相容，沿 $\operatorname{Loc}$ 下降给相应半线性结构。若采用已含这一修正的归一，则勿重复。对增强迹，[A3 §§4.5.3–7](https://arxiv.org/pdf/2102.07906v2#page=36) 所说的部分 Frobenius 即在通用腿上用半线性交换再作范畴循环，故上述计算给与通常部分 Frobenius 的匹配。可直接看 Hochschild 链的循环表示。移动第一块时，最后一个面以 Frobenius 扭过的作用收尾，再用循环换位，在表示腿上即该半线性结构的约束。

对次数 $n$ 的闭点 $v$，取两腿 $V,V^\vee$ 于对角，用余求值产生、在第一腿旋转 $n$ 次、再求值。改正后由 [V. Lafforgue 命题 6.2](https://arxiv.org/pdf/1209.5352v10#page=77) 得通常归一球作用，而谱侧给

$$
             \beta\longmapsto\operatorname{Tr}_V(\beta(\mathrm{Fr}_v)).
$$

此等式可先在中心格商和任意有界开上用该命题。为看到商以前的等式，固定初始次数和末次数，选择中心格在次数格中足够稀，使所有这些有限修改路径产生的次数差在商中仍互异。商前固定输出次数的和便等于商后对应次数的和。等价地，命题 6.2 的两边均为固定总次数改变量的对应，位置及系数的局部计算在逐指标商图上完全相同。

**仅求上界时的独立保险。** 即使统一采用普通核交换而不更改线性化，余下差别在次数 $n$ 的处是标量 $(-1)^{n e(V)}$。它仅将 $\beta$ 换成

$$
          \beta_\rho(\gamma)=z_\rho^{\deg\gamma}\,\beta(\gamma).
$$

这给严格参数和完整弱类的双射，保持椭圆性、几何限制、伴随纯性以及交换投影有限。对任何中心平移的余标，$2\rho_G$ 配对为零，故中心格也不变。于是 (145.1) 的数值上界即使采用该约定也不变。

**附注。** 第三节的支撑奇偶论证也适用于常数域图扭的 Frobenius，因为钉扎图自同构保持 $2\rho_G$。这只说明修正相容，非恒定外型的几何迹比较没有由此推出。
