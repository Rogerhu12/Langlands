# P277　N223 的第二种证明。直接转置核，不要求自对偶同一分支

[AGKRRV II 式 (2.4)](https://arxiv.org/pdf/2012.07665v2#page=19) 说交换 Hecke 的两份丛得到 Chevalley 标号的 Satake 层。将此用于 [N223 §三](N223-universal-spectral-projector.md) 时，还应处理多步卷积的反序和 Satake 的修正对称。下面给另一证明。**只用 (2.4) 判定泛端全幂零范畴的像，不将它当成预先带齐全部反序约束的模等价。** 特别无须先证几何开闭部分对 Chevalley 稳定。此论证同 [P274](P274-balanced-graph-audit.md) 和 [P275](P275-kernel-normalization-audit.md) 兼容。

## 一　两个方向的作用

沿 N223 记 $D=\mathrm{Shv}(Y_k)$，$\mathcal U=\operatorname{Rep}(\check G)_{\mathrm{Ran}(X_k)}$，$\mathcal Q=\mathrm{QCoh}(Z)$。对 $B\in\mathcal U$ 记普通核为 $K_B$，交换两丛而不动腿的核为 $K_B^{\mathrm t}$。在 $D$ 上得到两种作用

$$
           H_B,\qquad H_B^-:=\operatorname{act}(K_B^{\mathrm t}).
$$

第二种是 $\mathcal U^{\mathrm{rev}}$ 的左作用，也可用对称约束把它拉回成 $\mathcal U$ 的左作用。反序相容由
$(K_A K_B)^{\mathrm t}\simeq K_B^{\mathrm t}K_A^{\mathrm t}$
和迭代卷积的 Fubini 同构给出。将两种作用的底范畴分别记作 $D^+,D^-$。有

$$
               d_k(H_B^- M,N)=d_k(M,H_B N),\qquad
               d_k(M,N)=\Gamma_c(Y_k,M\otimes^*N).                \tag{277.1}
$$

对任意长的有序链，等式的两边是同一个多重积分，使用同一反序同构，位置测试未变。**此处的转置不是取伴随。**

用 [AGKRRV I 命题 13.3.4、推论 13.4.6、命题 13.4.7](https://arxiv.org/pdf/2010.01906v2#page=148)，分别取

$$
 C^\pm=(D^\pm)^{\mathrm{spec}},\qquad j^\pm:C^\pm\hookrightarrow D,
 \qquad P^\pm=H^\pm_{\mathcal R}.
$$

两者是全忠实连续嵌入且有连续左逆，投影为 $P^\pm$。正向取 $C=C^+$。反序经对称性拉回时不改变 $\mathcal R$ 这个对象，因此 $P^-$ 的核恰为 $P_0^{\mathrm t}$，其中 $P_0=K_{\mathcal R}$。两范畴作为可对偶范畴的收缩均可对偶。

## 二　泛端对偶分支的准确定义

置

$$
  A_0=\mathrm{Shv}_{\mathrm{Nilp}}(Y_K),\qquad
  I:A=(A_0)_Z\hookrightarrow A_0,\quad q:A_0\to A .
$$

用 [AGKRRV II 命题 3.1.4、定理 3.2.2](https://arxiv.org/pdf/2012.07665v2#page=32) 将 $A_0^\vee$ 识别为 $A_0$，评价是 $d_K$。定义

$$
           J:A^\vee\xrightarrow{q^\vee}A_0^\vee\simeq A_0.
$$

它是全忠实的分支嵌入，未要求其像等于 $I(A)$。对 $l_A\in A^\vee\otimes A$ 取通常余评价，则

$$
        \boxtimes(J\otimes I)l_A
              \simeq P_{K,k}^{(2)}v_K,\qquad
              v_K=(\Delta_{Y_K})_!\mathbf1 .                      \tag{277.2}
$$

确 $q^\vee\otimes I$ 把恒等函子的核送到 $Iq$ 的核。后者是在 $A_0$ 的余评价第二槽上作 $P_{K,k}$。全幂零余评价为 $P_K^{(2)}v_K$，先投全幂零再投 $Z$ 与直接作 $P_{K,k}$ 相同。[GR §§4.3.1–4](https://arxiv.org/pdf/2508.02237v1#page=32) 使用的就是该投影，允许另带任意丛参数。

在 $A^\vee=\operatorname{Funct}_{\mathrm{cont}}(A,\mathrm{Vect})$ 上取 $\mathcal Q$ 的反序作用，给定 $a$ 的作用为预合成 $H^A_a$。这里不需 $a$ 为刚性对象。与第一节相同，借对称性拉回成左作用。

## 三　带腿转置的专化

令 $\Lambda=\mathrm{QLisse}(X_k)^{\otimes I_0}$，$\Lambda_K=\mathrm{QLisse}(X_K)^{\otimes I_0}$，以 $u:\Lambda\to\Lambda_K$ 表示从特殊端提升。$I_0$ 这里是有限腿集，不是第二节的嵌入 $I$。用星拉腿归一 $H_l$，如 [AGKRRV III §1.2.3](https://arxiv.org/pdf/2102.07906v2#page=15)。对 $V\in\operatorname{Rep}(\check G)^{\otimes I_0}$ 记正向的相应谱作用为

$$
       F_V:A\to A\otimes\Lambda .
$$

泛端带腿 Hecke 在 $I(A)$ 上为 $(I\otimes u)F_V$，因为限制通用系数到 $Z$ 即 $u$ 所给提升。令

$$
             F_V^{\mathrm t}:A^\vee\longrightarrow A^\vee\otimes\Lambda
$$

为交换对应核 $A^\vee\otimes A\otimes\Lambda$ 的前两因子。于是有**保留腿的公式**

$$
             H_{V,K}^-\, J\simeq (J\otimes u)F_V^{\mathrm t}.       \tag{277.3}
$$


先说明左边的值在 $A_0\otimes\Lambda_K$ 中。交换双丛的 Satake 核作为单个带腿核同构于 Chevalley 标签的核，这是 (2.4)，与泛端带腿 Hecke 保全幂零范畴合用即可。对单个核的这个检验足够，因该外积嵌入全忠实，故像中的态射及相容性自动可见。然后将两边与任意 $N\in A_0$ 作 $d_K$ 配对，不积分腿。给定 $\lambda\in A^\vee$，得到

$$
 \begin{aligned}
     d_K(H_{V,K}^-J\lambda,N)
        &\simeq d_K(J\lambda,H_{V,K}N)\\
        &\simeq(\lambda\otimes1)(q\otimes1)H_{V,K}N\\
        &\simeq(\lambda\otimes u)F_V(qN).
 \end{aligned}
$$

第一式是 (277.1) 的带腿版本，第二式是 $J$ 的定义，第三式是开闭投影的谱线性。最后一项是右边的配对。$A_0$ 自对偶，带 $\Lambda_K$ 参数的配对识别为从 $A_0$ 到 $\Lambda_K$ 的连续函子，故得 (277.3)。这一步的同构来自卷积变换的转置。对多步链以同一有序多重积分给出，无需为 (2.4) 另选与反序相容的符号。

取

$$
             S^+=\mathrm{Sp}\circ I,\qquad S^-=\mathrm{Sp}\circ J .
$$

[GR 命题 4.2.5、式 (4.14) 及注 4.3.4](https://arxiv.org/pdf/2508.02237v1#page=31) 的带腿专化比较对两个方向都成立。确有界 Hecke 对两丛均真，所用 Satake 层按其定理 4.2.2 对两丛连同腿基底都是 ULA。先将 (277.3) 专化，后张特殊端任意位置测试再积分，得

$$
      H_B S^+\simeq S^+ H_B^A,\qquad
      H_B^- S^-\simeq S^- (H_B^A)^\vee .                           \tag{277.4}
$$

其中 $B\in\mathcal U$，$H_B^A$ 用 $\mathrm{Loc}(B)$。作用约束在各腿处由 GR 的融合图及有序卷积的基变得到，详见下篇。$u$ 后专化还原原系数，用的是曲线局部系统提升的 ULA 与外积公式，非任意位置测试可提升。对 $g>0$，[AGKRRV I 推论 E.2.3 及定理 E.2.8](https://arxiv.org/pdf/2010.01906v2#page=301) 允许从构造性局部系统连续延拓。$g=0$ 的上界按 N223 单独处理。

## 四　两个收缩和一份余评价

由 (277.4)，按 N223 的显式公式将 $S^\pm$ 提升为 $\mathcal Q$-模函子

$$
          U^+:A\to C^+,\qquad U^-:A^\vee\to C^- .
$$

由 (277.2)、GR 命题 4.3.3 带参版本和 [N224](N224-diagonal-for-toral-center.md) 得

$$
 \boxtimes(S^-\otimes S^+)l_A
       \simeq\mathrm{Sp}(P_{K,k}^{(2)}v_K)
       \simeq P^{+,(2)}v_k=K_{\mathcal R}=P_0.                    \tag{277.5}
$$

评价取 $d_k$ 在 $j^-C^-\times j^+C^+$ 的限制，余评价取 $(U^-\otimes U^+)l_A$。对正侧收缩是 $P^+|_{C^+}=\mathrm{id}$，对负侧收缩是 $P^-|_{C^-}=\mathrm{id}$，因为普通核交换两丛后恰为第二个投影。得到

$$
                            C^-\simeq (C^+)^\vee .
$$

比较 N226 时，把 P275 §一中的核范畴稳妥地取为 $C^-\otimes C^+$，其余证明逐字用同一评价、同一卷积即可。

定义

$$
            R_D:D^+\to A,\qquad
       \lambda(R_D N)=d_k(S^-\lambda,N)\quad(\lambda\in A^\vee).
$$

此处等式表达连续泛函对 $A^\vee$ 的作用，$A^{\vee\vee}=A$。由 (277.1)、(277.4) 的反向式，$R_D$ 对原正向 $\mathcal U$ 作用线性。由 (277.5) 对第二槽留输出，$S^+R_D=P^+$。所以 $R_0=R_D j^+$ 是 $\mathcal U$-模函子，且 $U^+R_0\simeq 1$ 作为普通函子。由 [AGKRRV I 推论 12.8.4(b)](https://arxiv.org/pdf/2010.01906v2#page=141)，$R_0$ 是 $\mathcal Q$-模函子。按 N223 取

$$
             U=U^+,\qquad R=R_0(U^+R_0)^{-1}.
$$

遂有模收缩 $UR\simeq1_C$，可直接用于 P274。整个构造只要求正分支 $A_b$ 为正则模，不要求对偶分支在泛端是同一分支。

**结论。** 这给出 N223 的备选推导，消去将逐核 Chevalley 同构升级为严格反序模等价的需要。尚需的专化相容性按两种原始核作用分别核查。没有把 $D\to D^\vee$ 当作自对偶。
