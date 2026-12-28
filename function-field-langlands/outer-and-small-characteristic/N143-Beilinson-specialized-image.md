# N143　用精细对角核得到全特征的谱投影像

沿 [N142](N142-specialization-compactness.md) 的 $X,Y,K,k$，在特征零使用原链的限制几何 Langlands 等价。记

$$
 Z=\mathrm{LS}^{\rm restr}_{\check G,k}\ \subset\
                 \mathrm{LS}^{\rm restr}_{\check G,K},\qquad
 A=\mathrm{Shv}_{\rm Nilp}(Y_K)_{Z},\quad D=\mathrm{Shv}(Y_k).
$$

开闭嵌入及专化约定见 [GR §§3.1、4.1](https://arxiv.org/pdf/2508.02237v1#page=22)。令 $i:A\to\mathrm{Shv}(Y_K)$ 为嵌入，$S=\mathrm{Sp}\,i$。定义

$$
                C=\langle S(A)\rangle_{\rm colim}\ \subset D.
$$

尖括号是稳定、对所有小余极限封闭的满子范畴。设 $P_K=P_{K,k}$ 为特征零仅保留 $Z$ 的 Beilinson 投影，$P_k=H_{\mathcal R,k}$ 是在特殊端直接使用 Ran 对象 $\mathcal R$ 的 Hecke 算子。此时暂不赋予 $P_k$ 任何像或伴随性质。

**命题。** 采用下面列出的原文输入，任意 $p,\ell\ne p$ 有

$$
      SS^R\simeq P_k,\qquad S:A\longrightarrow C
           \text{ 为 Verdier 商},\qquad
      P_k\simeq j j^R,\quad j:C\hookrightarrow D.                 \tag{143.1}
$$

特别，$P_k$ 的本质像正是 $C$。这个等式不要求把 $C$ 和特殊端天真余伴随幂零支撑的范畴等同。

## 一　输入及其范围

* 在特征零，$i$ 全忠实保紧，$P_K=i i^R$。采用 [A1 §§16–17](https://arxiv.org/pdf/2010.01906v2#page=175)、[A2 §§2.6–2.7](https://arxiv.org/pdf/2012.07665#page=28) 及 [GR §§2、5.4.7–9](https://arxiv.org/pdf/2508.02237v1#page=41) 的特征零结论。取 $Z$ 仅为取开闭直和项。
* 两端全层范畴上的对偶、核及带第二个 $\mathrm{co}$ 因子的外积采用 [A2 附录 B、C](https://arxiv.org/pdf/2012.07665)。用

$$
    u_b=(\Delta_{Y_b})_*^{\rm fine}\,\omega_{Y_b}
             \in\mathrm{Shv}(Y_b\times Y_b)_{\rm co2},
                        \qquad b=K,k .
$$

此为全层范畴的恒等核。全层范畴的张量积到混合核范畴的函子全忠实。其像内 $D\otimes D^\vee$ 给连续自函子，$d\boxtimes d'{}^\vee$ 给 $x\mapsto d\otimes\operatorname{Hom}(d',x)$，其中 $d'$ 紧。恒等核本身无需属于此外积像。特别要区分全层范畴的恒等核与对偶单位的几何表示问题。
* 使用 [GR 命题 4.2.5、4.3.3 和注 4.3.4](https://arxiv.org/pdf/2508.02237v1#page=32)，以及 [命题 5.3.8](https://arxiv.org/pdf/2508.02237v1#page=39) 的全层版本。于是

$$
 \mathrm{Sp}\,P_K=P_k\,\mathrm{Sp},\qquad
          \mathrm{Sp}^{\rm co2}u_K\simeq u_k.                     \tag{143.2}
$$

第一式也允许第二个带参数的因子。其证明只用 Satake 的 ULA、固有推前、通用 lisse 系数和 $\Gamma_!(Z,-)$ 的连续性。第二式使用 GR 定理 5.1.3 的对角 ULA、命题 5.2.3 的开集交换以及全层 Verdier 对偶。两式的证明在任何谱像识别之前均可使用。尤其不调用 GR 推论 4.3.6 的特殊端目标范畴识别。关于 HN 开集深度见 N142 §三。

## 二　先算核

由 N142，$S:A\to D$ 保紧，右伴随连续。令 $S^{\rm op}=(S^R)^\vee$，即紧对象上的反范畴函子的连续延拓。对 $a\in A^c$，有

$$
    S^{\rm op}(a^\vee)=(Sa)^\vee
      =\mathrm{Sp}^{\rm co}\big(\mathbb D_{Y_K}(ia)\big) .
$$

后一式为 GR (5.6)，$\mathbb D$ 取值于 $\mathrm{co}$ 范畴。记 $u_A\in A\otimes A^\vee$ 为对偶单位。由特征零的 A2 命题 2.7.6，$u_A$ 经 $i\otimes i^{\rm op}$ 的几何像为 $P_K^{(1)}u_K$，上标表示作用在第一因子。外积专化和 (143.2) 给

$$
 \begin{split}
       (S\otimes S^{\rm op})u_A
          &\ \longmapsto\ \mathrm{Sp}^{\rm co2}(P_K^{(1)}u_K)\\
          &\ \simeq P_k^{(1)}\mathrm{Sp}^{\rm co2}(u_K)
                  \simeq P_k^{(1)}u_k .                           \tag{143.3}
 \end{split}
$$

外积专化先在各个紧外积上使用 GR (4.5)、(5.4) 和 (5.6)，再取余极限。这里**先从泛端得到特殊端的外积表示**。没有用任何特殊端幂零支撑 Künneth 定理。

左端表示 $SS^R$，由 $S^{\rm op}=(S^R)^\vee$ 即得。右端是 $P_k$ 的几何核，来自全层恒等核在第一槽的作用。因此得到 (143.1) 第一式。

## 三　确定是哪一条箭头

自函子同构本身不能代替伴随余单位。写 $\eta:\mathrm{Id}_A\to S^RS$，$\varepsilon:SS^R\to\mathrm{Id}_D$。对 $a\in A^c$，取

$$
        a\otimes a^\vee \longrightarrow u_A
$$

为恒等元相应的典范箭头。经 $S\otimes S^{\rm op}$ 并用 §二 的识别，得

$$
       Sa\boxtimes (Sa)^\vee\longrightarrow P_k^{(1)}u_k .
                                                                  \tag{143.4}
$$

它的 Yoneda 元是

$$
                         S\eta_a:Sa\to SS^RSa.                    \tag{143.5}
$$

确先在 $A$ 内看 $a\otimes \operatorname{Hom}_A(a,-)\to \mathrm{Id}_A$ 的求值，再在右边预合成 $S^R$，在左边后合成 $S$。取值于 $Sa$ 的恒等元时，伴随送恒等元到 $\eta_a$，这正给 (143.5)。

另一方面，写

$$
    t_b(d):d\boxtimes\mathbb D_b d\to u_b
$$

为全层范畴的精细对角箭头，$d$ 紧。在泛端，$a\otimes a^\vee\to u_A$ 的几何像是

$$
 ia\boxtimes\mathbb D_K ia
     \simeq P_K(ia)\boxtimes\mathbb D_K ia
       \xrightarrow{P_K^{(1)}t_K(ia)} P_K^{(1)}u_K .               \tag{143.6}
$$

这是特征零的右伴随性质，也可直接在全层范畴将求值后复合 $P_K$。

[GR §§5.5.5–7 的 (5.23)、(5.26)、(5.27)](https://arxiv.org/pdf/2508.02237v1#page=43) 给

$$
               \mathrm{Sp}^{\rm co2}(t_K(ia))=t_k(Sa).
$$

其证明是常层对角到 $ia\boxtimes\mathbb D_K ia$ 的箭头与专化相容，再取 Verdier 对偶，最后回到精细核。这里只取未投影的那个方块，故完全不用特殊端 $P_k$ 已是右伴随。对 (143.6) 专化，(143.4) 正是

$$
 Sa\boxtimes(Sa)^\vee\
      \xrightarrow{\ \sim\ } P_k(Sa)\boxtimes(Sa)^\vee
      \xrightarrow{P_k^{(1)}t_k(Sa)} P_k^{(1)}u_k .                \tag{143.7}
$$

第一箭头来自 $ia\simeq P_K ia$ 及 (143.2)。对 (143.7) 取同一 Yoneda 元，得到 $Sa\xrightarrow{\sim}P_k Sa$，因为最后一步只是 $P_k$ 作用于求值。因此 **$S\eta_a$ 是同构**。由三角恒等式 $\varepsilon_{Sa}$ 为其逆。由连续性，$\varepsilon$ 在整个 $C$ 上为同构。

## 四　结论

$C$ 由一组 $D$ 中的紧对象生成，故本身紧生成，$j$ 保紧且有连续右伴随。把 $S$ 限制目标到 $C$ 记为 $S_0$。其右伴随为 $S^R j$，上段给 $S_0 S^R j=\mathrm{Id}_C$，所以为 Verdier 商。又 $SS^R=j S_0 S_0^R j^R\simeq j j^R$，(143.1) 证毕。

本证明替代的是 GR §5 在特殊端先知道对偶单位的用法。它不要求 $C$ 有从全层范畴诱导的 $t$ 结构，不要求它包含所有几何逐点幂零支撑的层，也未断言所有谱分支必存活。
