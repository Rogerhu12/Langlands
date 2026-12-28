# N223　用通用谱范畴作专化转置

本篇重证 [P244](P244-specialization-transpose.md) 的收缩步骤。可以完全省去从专化对象生成一个满子范畴，再对其全部态射延拓融合的方法。关键是 AGKRRV 已在抽象 Ran 模上构造了一个足够的范畴。待校验的几何输入由此压缩为普通对角和带参 Satake 两项。

## 一　通用构造

记 $X_k$ 为光滑射影几何连通曲线，系数 $E=\overline{\mathbf Q}_\ell$，$\ell\ne p$。令 $G$ 分裂连通约化，$Y=\mathrm{Bun}_G$，取

$$
 D=\mathrm{Shv}(Y_k),\quad Z=\mathrm{LS}^{\mathrm{restr}}_{\check G,k},
 \quad\mathcal Q=\mathrm{QCoh}(Z),\qquad
 \mathcal U=\operatorname{Rep}(\check G)_{\mathrm{Ran}(X_k)}.
$$

$D$ 是**全层**，$H$ 是 $\mathcal U$ 的积分 Hecke 作用。用 [AGKRRV I §§13.3–13.4](https://arxiv.org/pdf/2010.01906v2#page=147) 的定义

$$
       C=D^{\mathrm{spec}}=
                 \operatorname{Funct}_{\mathcal U}(\mathcal Q,D),
                 \qquad j(c)=c(\mathbf1_{\mathcal Q}).
$$

取连续模函子。$\mathcal U\to\mathcal Q$ 是 $\mathrm{Loc}$，$\mathcal Q$ 在 $C$ 上按前合成乘法作用。$j$ 连续、$\mathcal U$-线性。由该文 [F.1.1–2](https://arxiv.org/pdf/2010.01906v2#page=313)，$D$ 由光滑仿射图的紧支推前紧生成，故可对偶。于是其命题 13.3.4、推论 13.4.6、命题 13.4.7 的假设满足，得到

$$
        j\text{ 全忠实},\qquad p:D\to C,\qquad
        jp=H_{\mathcal R}=P,\qquad pj\simeq 1_C.                  \tag{223.1}
$$

$\mathcal R$ 为文中 §13.4.1 的交换代数，$\mathrm{Loc}(\mathcal R)=\mathbf1$ 连同乘法由推论 13.4.3 给出。这里没有辨认 $C$ 与特殊纤维上按奇支撑定义的幂零子范畴，也不需要 $\Gamma_!$ 有幺。

Frobenius 在 $D$ 上的传送 $T$ 和在 $\mathcal Q$ 上的对应自同构 $F^*$ 均与 $\mathcal U$ 的位置传送相合。故 $c\mapsto T c(F^*)^{-1}$ 在 $C$ 上给 $F^*$-半线性自等价 $\Phi$，并有 $j\Phi\simeq Tj$。这里 $F^*$ 按 Hecke 线性化方向定义，逆向同时更换。此构造保留 P249 所述的中心张量自同构选择。

## 二　泛端块和一项模函子

如 [Gaitsgory–Raskin §3.1.3–4](https://arxiv.org/pdf/2508.02237v1#page=21) 取曲线的 Witt 提升和几何泛端 $K$。$Z$ 为泛端参数叠的开闭分支之并，置

$$
 A=\mathrm{Shv}_{\mathrm{Nilp}}(Y_K)_Z,\qquad
 S=\mathrm{Sp}|_A:A\longrightarrow D.
$$

在 $A$ 上取通过 $\mathcal Q$ 的 $\mathcal U$ 作用。按 [同文命题 4.2.5 和 (4.14)](https://arxiv.org/pdf/2508.02237v1#page=31) 的带腿交换，$S$ 是 $\mathcal U$-线性的。这里有一个容易混淆的系数问题。

* 先在泛端对 $A$ 作带腿 Hecke。每个有限表示的腿系数是 $Z$ 上的通用局部系统沿 $X_k$ 至 $X_K$ 的提升。这来自谱作用的定义及开闭分支基变。提升再专化为原系数，因曲线局部系统 ULA 且符合该文 (4.5)、引理 4.1.9。对 $g(X)>0$，[AGKRRV I §1.3 及定理 E.2.8](https://arxiv.org/pdf/2010.01906v2#page=302) 使逐个构造性局部系统的检验足够。有限外积及任意余极限由连续性得到。张上通用参数范畴时同样先在纯张量上检验。
* 于是特殊端未积分的腿已等于 $S$ 作用于对象因子、曲线因子保持原通用系数。**在这一步之后**才在 $X_k^I$ 上张任意位置测试并积分。故即使特殊端某个位置测试没有选泛端提升，仍得到 $H_B S\simeq S H^A_B$ 对所有 $B\in\mathcal U$ 成立。分组腿用同一卷积图及 (4.14)，所有组合的同构都是对同一几何拉推比较所作的限制。按 Ran 的有限集余极限即得模约束。
* 本篇仅服务于 N206 的处处未歧椭圆上界。$X_k=\mathbf P^1$ 时无须用第二节。几何基本群平凡，分裂对偶的算术半单像由一次半单 Frobenius 拓扑生成，其中央化群包含极大环面，故椭圆只可能在原群为环面时出现。环面由类域论。因而没有使用在 $\mathbf P^1$ 上会失败的 $\mathrm{IndLisse}=\mathrm{QLisse}$。

现有显式提升

$$
                       U(a)(B)=S(B\cdot a),\qquad B\in\mathcal Q.
$$

确右端作为 $B$ 的函子是连续 $\mathcal U$-线性函子，且 $U$ 连续、$\mathcal Q$-线性，$jU=S$。至此只用专化的带腿交换，还没用专化保对角。特别 $PS\simeq S$ 直接由 (223.1) 得到。

## 三　转置确实给收缩

泛端由 [AGKRRV II 命题 3.1.4、定理 3.2.2](https://arxiv.org/pdf/2012.07665v2#page=32) 取自对偶，配对为 $d_K(M,N)=\Gamma_c(Y_K,M\otimes^*N)$。开闭块 $Z$ 在 Chevalley 变换 $\theta$ 下稳定。由交换修改两端的核等式 (2.4) 和 [AGKRRV I 推论 12.8.4(b)](https://arxiv.org/pdf/2010.01906v2#page=141)，配对在谱作用上是 $\theta$-平衡的，故该块与补块互相正交。具体把配对看成到对偶范畴的函子，目标模作用先经 $\theta$ 扭转，Ran 线性唯一给谱线性。于是 $A$ 的余评价核 $l_A\in A\otimes A$ 在全层中的像就是 $P_{K,k}^{(1)}v_K$，其中 $v_e=(\Delta_{Y_e})_!\mathbf1$，$P_{K,k}$ 是先作泛端幂零投影再取 $Z$。

另取两项几何输入，分别是 GR 命题 4.3.3 带参数的交换式和普通对角专化。第一项中特殊端只取 $\mathcal R$ 的具体 Hecke 函子，按其证明用提升的腿系数、带参 Hecke 和 $\Gamma_!$ 的连续性。第二项即 $\mathrm{Sp}(v_K)\simeq v_k$，不涉及精细星对角。由前者及 (4.5) 得

$$
 L=\boxtimes(S\otimes S)(l_A)
     \simeq \mathrm{Sp}(P_{K,k}^{(1)}v_K)
     \simeq P^{(1)}v_k\simeq P^{(2)}v_k.                          \tag{223.2}
$$

最后一步也可由泛端两份对角等式取得。

用 $d_k(M,N)=\Gamma_c(Y_k,M\otimes^*N)$，令 $R_D:D\to A$ 为 $a\mapsto d_k(Sa,-)$ 按 $A$ 自对偶所表示的转置。它连续，因为有由 $l_A$、$S$、$d_k$ 给出的显式复合。两端 $d_e(H_BM,N)=d_e(M,H_{\theta B}N)$ 由同一修改的源靶交换给出，位置测试不动。因此 $R_D$ 是 $\mathcal U$-线性的，两次 Chevalley 恰相消。更精确地，$D\to D^\vee$ 由 $d_k$ 给出，仅需它是扭线性函子。将它同 $S^\vee$ 及 $A^\vee\simeq A$ 复合时，源靶交换的两套模约束由同一卷积反序产生，不用 $D\to D^\vee$ 是等价。

计算普通函子

$$
 S R_D(F)=\operatorname{pr}_{1,!}
      ( L\otimes^*\operatorname{pr}_2^*F)\simeq P(F).
$$

第一式先对纯外积计算再用连续性；第二式由 (223.2) 及 Hecke 对应的紧支基变，把 $P^{(1)}$ 提到外面，再令 $\operatorname{pr}_i\Delta=1$。由 $j$ 全忠实有

$$
                     U R_D j\simeq1_C
$$

作为普通连续函子。令 $R_0=R_D j$。由 AGKRRV I 推论 12.8.4(b)，$R_0$ 的 $\mathcal U$-线性给出 $\mathcal Q$-线性。此时 $E_0=UR_0$ 是 $\mathcal Q$-模自等价，因为忘却模约束反映等价。取

$$
                R=R_0 E_0^{-1},\qquad
                UR\simeq1_C\quad\text{作为 }\mathcal Q\text{ 模函子}. \tag{223.3}
$$

这样无需另称某个普通核的同构已带全部模同伦。且 $C$ 是可对偶范畴的收缩。其普通自对偶可以直接取 $d_k|_C$ 和 $(U\otimes U)l_A$，两条三角等式是 (223.2) 对两槽的计算和 (223.1)。

## 四　椭圆纤维上至多一维

令 $Z_b$ 为 Frobenius 稳定的一个几何分支，另假定 $A_b\simeq\mathcal Q_b=\mathrm{QCoh}(Z_b)$ 作为模。把 (223.3) 限制在此分支。用 $B=RU(\mathbf1)$ 和 $L_\pm=R\Phi^{\pm1} U(\mathbf1)$。在 $\mathcal Q_b$ 上，线性函子由其作用于单位的值给出，半线性函子再加 $F^{\pm *}$。由相邻的 $UR$ 收缩，

$$
 B\otimes B\simeq B,\qquad B\otimes L_+\simeq L_+,\qquad
                       L_+\otimes F^*L_-\simeq B .
$$

第一项的乘法结合，因 $R(UR)(UR)U$ 的两个收缩在不同位置，交换律由自然性给出。对任何域值点取导出纤维，即使是无界复形，域上的 Künneth 仍成立。若 $V=H^*(B_b)\ne0$，则对 $x\ne0$ 及所有 $y,z$ 有 $m(x,y)\otimes z=x\otimes m(y,z)$。这由结合律及乘法同构的单射性得到。故 $m(x,V)\subset E x$，单射性迫 $\dim V=1$，次数只能为零。于是该点 $L_+$ 的纤维为零或一条分次线。该论证不要求 $B$ 有幺。

这只解决模收缩、三角等式和几何纤维的秩。使用它作算术球上界还要核对 (223.2) 的普通对角专化及 Frobenius 旋转、算术固定叠与中心格，见 P245–250。若改用 P244 §二 的原构造，所得满子范畴和这里的 $C$ 相同，因为 $S(A)\subset j(C)$，且 $j(C)=P(D)=S R_D(D)$。
