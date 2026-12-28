# P275　复核 N226。规范化投影核，逐项比较循环与双投影收缩

使用 [N223 (223.1)–(223.2)](N223-universal-spectral-projector.md) 的输入。以下只需 $C$ 有自对偶评价 $d_k$，其余评价在普通核中同构于 $P_0=K_{\mathcal R}$，且 $j:C\to D=\mathrm{Shv}(Y)$ 为全忠实 Ran 模函子。要防止一个可能的歧义。即使余评价的**对象**同构于 $P_0$，若未指定这个同构，不能把任意三角收缩同指定的 $\mathcal R$ 乘法混同。下面给出规范化论证。

## 一　从范畴核到普通核

对 $C\otimes C$ 取第一槽为对偶槽。其普通核函子 $k$ 是

$$
       C\otimes C\xrightarrow{j\otimes j}D\otimes D
                          \xrightarrow{\boxtimes}\mathrm{Shv}(Y^2).
$$

前箭头逐因子全忠实，因为另一因子可对偶，张量相当于从其对偶取连续函子。后者由 [AGKRRV I F.9.1 的 (F.17)](https://arxiv.org/pdf/2010.01906v2#page=326) 全忠实。$D$ 的可对偶性见 [同文 F.1.2–4](https://arxiv.org/pdf/2010.01906v2#page=313)。这里只用全忠实，无需整个 $\mathrm{Shv}(Y^2)$ 等于外积。

对普通核用 ! 推、星拉的卷积和对角积分。[AGKRRV II A.1.7](https://arxiv.org/pdf/2012.07665v2#page=62) 给出任意栈态射的 ! 推及其对星拉的基变，故对非拟紧的 $Y$ 可以这样计算。普通核 $k(M_1\otimes M_2)$ 在 $jC$ 上表示

$$
                W\longmapsto d_k(M_1,W)M_2 .
$$

自对偶保证其给出 $k$ 的本质像到 $\operatorname{End}_{\mathrm{cont}}(C)$ 的等价，记逆向的核到函子为 $e$。对两个纯张量核，卷积就是先在相邻槽取 $d_k$，积分就是取两槽的 $d_k$，换序就是交换两项紧支积分。各变量均连续，故 $e$ 对所有像内的核保持复合、迹与循环同构。特别，**像内两个核之间的给定态射，可以在 $jC$ 上按自然变换检验**。这个结论来自 $e$ 全忠实，不能对任意普通核这样做。

## 二　用 $\mathrm{Loc}(\mathcal R)$ 规范化余评价

[AGKRRV I 推论 13.4.3](https://arxiv.org/pdf/2010.01906v2#page=149) 给指定的乘法相容同构

$$
                    \eta:\mathrm{Loc}(\mathcal R)\xrightarrow{\sim}\mathbf1 .
$$

因此 $e(P_0)\simeq\mathrm{id}_C$ 已有一个指定同构 $\epsilon$，即 $\eta$ 在 $C$ 上的作用。现选 $P_0$ 同余评价的同构，使它在 $e$ 下正是 $\epsilon$。这始终可行且空间可缩，因为 $P_0$ 已在像内而 $e$ 全忠实。任意先前得出的余评价对象同构只用于证明它在像内。

于是 $K_A P_0,T P_0,K_B T P_0$ 都在像内，分别作用为 $H_A,\Phi,H_B\Phi$。确在纯外积上对第二因子施相应函子即可，再用连续性。对

$$
    P_0 K_A P_0
       \simeq K_A K_{\mathcal R\star\mathcal R}
       \xrightarrow{\ \mu\ }K_A P_0
$$

用 $e$ 检验。先把 $\mathrm{Loc}(\mathcal R)$ 越过 $\mathrm{Loc}(A)$，再施乘法，按 $\eta$ 正是删掉左边单位。这是采用上述规范化后的三角收缩。即使 $A$ 是一般位置测试而没有泛端提升，论证仍成立。

Frobenius 的 $d\mathcal R\simeq\mathcal R$ 可以直接由定义获得。Ran 乘法的右伴随在对称幺半自等价 $d$ 下通过伴随唯一性同变，故其作用在单位上给的双核同变。再用 $\mathrm{Loc}\,d=\sigma^*\mathrm{Loc}$，以及 $\Gamma_!$ 作为单位对偶在自等价下的传送，即得所需同构。各步同乘法相容，见 [AGKRRV III §§2.4.1–4](https://arxiv.org/pdf/2102.07906v2#page=25) 和 AGKRRV I 推论 13.4.3 的证明。经过 $\eta$ 是单位的标准同构。因此在核 $T P_0\simeq P_0 T$ 上也可用 $\epsilon$ 规范化。若半线性约束再乘由中心给出的张量自同构，它在 $\mathrm{Loc}(\mathcal R)=\mathbf1$ 上仍为恒等。

## 三　双投影的两条边

记 $S(A)=\operatorname{tr}_!(K_AT)$。对 (225.2) 中间的循环，把两核取为 $K_A P_0$ 和 $K_B P_0 T$。按第一节，这恰为

$$
 \begin{aligned}
    \operatorname{tr}_!(K_B P_0 T K_A P_0)
      &\longrightarrow \operatorname{tr}_!(K_A P_0 K_B P_0 T),\\
    S((B\star\mathcal R)\star d(A\star\mathcal R))
      &\longrightarrow S((A\star\mathcal R)\star(B\star\mathcal R)).
 \end{aligned}
$$

在左边先把 $T$ 向右移，使用 $T K_A\simeq K_{dA}T$，得到
$K_B P_0 K_{dA}P_0 T$。再按第二节删去中间 $P_0$。右边必须同样先用 $P_0K_BP_0\to K_BP_0$ 删除中间一份。两条边都使用已核对的 $\mu$，无须另证在所有 $D$ 上有右单位。第一条边里半线性比较的逆向正好是 [P274 §一](P274-balanced-graph-audit.md) 从 $H_{\sigma^*b}\Phi$ 回到 $\Phi H_b$ 的箭头。

由 [AGKRRV III 推论 2.3.3(a)](https://arxiv.org/pdf/2102.07906v2#page=24)，若 $S=S_{\mathrm{loc}}\mathrm{Loc}$，交换

$$
           S(B\star dA)\longrightarrow S(A\star B)
$$

本身在两个变量上同时下降。确预合成 $\mathrm{Loc}$ 在取值 $\mathrm{Vect}$ 的连续函子范畴上全忠实，将双函子视为从第一变量到第二变量的泛函范畴的函子，先用后复合保持全忠实，再转置两个变量重复一遍。这给出映射空间上的全忠实。故在上述双投影式中，最后一次按 $\eta$ 删去余下的 $\mathcal R$，正是对两个变量分别代入
$\mathrm{Loc}(A)\otimes\mathbf1\to\mathrm{Loc}(A)$ 和
$\mathrm{Loc}(B)\otimes\mathbf1\to\mathrm{Loc}(B)$
的自然性方块。由此得到 [N226 (226.2)–(226.3)](N226-spherical-rotation-before-lattice.md) 所需的**同一个箭头**。

**结论。** 所担心的三角同构歧义可按第二节消去。此比较独立于最终是否再对第一步半线性使用中心符号修正。它以 N223 的余评价核存在、Ran 模线性和 $S$ 的局部化为前提，不单独证明上述输入。
