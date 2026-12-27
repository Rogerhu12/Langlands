# S008　全丛环面的严格线及非平凡稳定子迹的消去

本条完成 [S007](S007-lifts-and-stabilizers.md) 式 (34) 中**额外页字**的计算。除已经给定的自守谱外，只剩绝对简单槽的自扭算子，没有另选的纯内页矩阵。本文不预设这些自扭迹的 Arthur 预测值。

## 一　环面的全丛字，包括无穷层

设 \(D\) 是任意全域环面，\([D]\) 指尚未商中央格的全层点群，带各深层的逆极限拓扑。记
\[
 H^1_{\rm fin}(\Gamma_F,\widehat D)
       =\{\text{有有限值代表的一次类}\}.
\]
有函子性同构
\[
 H^1_{\rm fin}(\Gamma_F,\widehat D)
        \longrightarrow
 \{\text{\([D]\) 的有限阶连续字}\},\qquad
            \delta\longmapsto\theta_\delta.                        \tag{36}
\]
\(\theta_\delta\) 是严格标记 \(\delta\) 的归一特征线生成元，即在单位点为一。它在通常页上的限制是该标记的普通自守字，在局全核上给 (13) 的页字。

**证明。** 取 \(D\hookrightarrow R\) 为诱导环面嵌入。由 (14) 可将 \(\delta\) 提成 \(\widehat R\) 值有限余圈；对应诱导环面字拉回 \([D]\) 即为所求。按 S004 §三、V. Lafforgue 命题 12.5，它在一份合适中央格上有严格标记 \(\delta\)。若两份提升，拉回字之比由差的提升给出，严格标记平凡。它在通常页为一，故为页字。S004 §三已将页字与局全核双射，并使幺类对应平凡字，故该比为一。由此选择无关及乘法相容，且沿环面映射拉回时相容。不同 \(\delta\) 的标记不同，故单射。

取共同有限 Galois 拆域 \(E'/F\)，图群 \(\Delta'\)。按 S004 的丛框描述，
\[
     [D]=\bigl(X_*(D)\otimes
              (\mathbb A_{E'}^\times/E'^\times)\bigr)^{\Delta'} .
\]
同构亦为拓扑同构，可由逐页用阿代尔作用、度零紧性和有限页数验证。余标格嵌入的商无挠，因此到 \([R]\) 为闭嵌入，直接在不动部之前取一个不一定图相容的格补即可。任一有限阶连续字在与 \([R]\) 的某个紧开子群的交上平凡。模掉这个紧开后 \([R]\) 给有限生成交换群，原字可延拓为有限阶字，因为 \(\mu_\infty\) 可除。延拓字由类域论给出，故 (36) 满。

商任一中央次数格 \(\Xi_D\) 后的全丛环面紧，全部光滑函数是有限阶字的代数直和。上述各字在该格上仍有同一严格标记，可先在共同子格上比较再沿有限格商求和。故每份实际严格广义空间就是一条线。特别，在一切地方点上平凡的字仍可在其他页非平凡，必须先在 (36) 中带全丛相消。

## 二　诱导核拉回的严格张量分解

取 (22) 的 \(m:B\times D\to J\)，令 \(\Xi_B=\Xi_0,\ \Xi_D=\Xi_J\)，后者由 \(Z(J)=D\) 识别。正合列对偶为
\[
           \widehat J=
                \widehat B\times_{\widehat D_0}\widehat D.           \tag{37}
\]
写 \((\beta_B,\delta)\) 为 \(\beta\) 的两份投影。对于一切可用 \(\beta\) 和各谱种类，有
\[
      m^*V_{J,\star}[\beta]\ =
         V_{B,\star}[\beta_B]\otimes k\theta_\delta ,
                                                               \tag{38}
\]
右端当 \(\delta\notin H^1_{\rm fin}\) 或 \(\theta_\delta|_{\Xi_J}\ne1\) 时定为零。此处 \(m^*\) 是单射，并且全部沿 \(m\) 的右作用相容。

**证明。** \(m\) 在有理点、地方点及几乎处处整点满，因为核为诱导环面 \(D_0\)。全丛乘法也逐页满。可用代表 \(D\)-挠子给 \(J\) 各页，其内扭为平凡，且 \(A_D\to A_J\) 双射。在这种代表下每页就是将通常有理商的乘法平移。纤维为
\[
      D_0(F)\backslash D_0(\mathbb A)/\Xi_0,
\]
作用是 \((z,z^{-1})\)，因 \(\Xi_B\times\Xi_D\) 满到 \(\Xi_J\)，相应核格恰为 \(\Xi_0\)。故 \(m^*\) 的像为此紧群的不动部，按相容测度等距至常数，并保紧支撑。离散部分为不动部中的离散部分，因为该投影是与右群作用交换的有界正交投影，且作用经满射 \(B(\mathbb A)\times D(\mathbb A)\to J(\mathbb A)\) 下降。抛物幺根同构，尖点与剩余同样成立。

严格算子由 (19) 和 (2) 相容。直积标记按两分量取，可用 S005 §四的外积，或先逐环面特征线作 \(B\times\{1\}\) 的限制。所需的标记映射单射。若两份 \(\widehat J\) 值参数在 \(\widehat B\times\widehat D\) 中共轭，则共轭元投到商 \(\widehat D_0\) 的像为全域不动。由
\(\widehat Q^\Gamma\to\widehat D_0^\Gamma\)
满（等源且目标不动部连通），可减去不动中央元使之落在 \(\widehat J\)。故张量特征线与 \(B\) 的指定严格广义空间在不动部内只来自 \(\beta\)。反向，(37) 保证 \(\theta_\delta\) 在 \(D_0(\mathbb A)\) 上的字与 \(\beta_B\) 的右中央字相同，后者由引理 7.1 中诱导中心的论证确定。故整个右端在不动部内，得 (38)。

## 三　额外页字如何相消

以下只看 (38) 右端环面线非零的情形。记
\[
   X_B=\{\xi\in X:\xi\beta_B\simeq\beta_B\},\qquad
   Y=\{\xi\in X_B:\xi(q_D D(\mathbb A))=1\}.
\]
\(X_B\) 是将 S007 应用于 \(S\subset B\) 得到的有限群。对 \(\xi\in X_B\)，置
\(\delta_\xi=\widehat q_D\xi\in H^1_{\rm fin}(\Gamma_F,\widehat D)\)。
经 \(\mathcal K_D=\mathcal K_J=\mathcal K_H\) 识别，
\[
 \begin{aligned}
   &\xi\in Y\quad\Longleftrightarrow\quad
                    \delta_\xi\in\mathcal K_D,\\
   &Y_\beta\xrightarrow{\sim}Y,\quad(\xi,\kappa)\longmapsto\xi,
        \qquad \kappa_\xi=\delta_\xi^{-1},\\
   &1\to X_\beta\to Y\xrightarrow{\xi\mapsto\kappa_\xi}
                           (\mathcal K_H)_\alpha\to1 .
 \end{aligned}                                                   \tag{39}
\]
第一项用 (36) 和地方环面对应的单射，第二项由 (37) 及标记映射的单射。具体地，\(\kappa\) 在 \(B\) 上为零，在 \(D\) 上为 \(\kappa\)，所以 \(\xi\kappa\beta\simeq\beta\) 恰要求 \(\xi\in X_B\) 且 \(\delta_\xi\kappa=1\)。末项为 (30)。

在 (38) 下，
\[
          m^*(M_\xi U_{\kappa_\xi})\, (m^*)^{-1}
                   = M^B_\xi\otimes 1,\qquad
     M^B_\xi F(b)=\xi(q_B b)F(b).                                \tag{40}
\]
确 \(q\circ m=q_B q_D\)，在全丛 \(D\) 上分别乘 \(\theta_{\delta_\xi}\) 和 \(\theta_{\kappa_\xi}\)，按 (36) 的群同构积为一。故没有未定标量。这也说明若先把中心字限制到中性页、再在别处补任意扩张，就可能丢掉 (39) 的 \(\kappa_\xi\)。

## 四　所有页的有限迹公式

给 \(h\in H(\mathbb A)\subset J(\mathbb A)\) 选 \(h=b_h d_h\)，\(b_h\in B(\mathbb A),\ d_h\in D(\mathbb A)\)。令
\[
             R_\delta(h)=\theta_\delta(d_h)R_B(b_h)
                  \quad\text{作用于 }V_{B,\star}[\beta_B].        \tag{41}
\]
由 (38) 与选择无关，给光滑表示。各 \(M_\xi^B,\xi\in Y\) 与此作用交换，因为 \(\xi(q_B b_h)=\xi(q_D d_h)^{-1}=1\)。对给定 \(\pi\)，记
\[
       L_\pi=\operatorname{Hom}_{H(\mathbb A)}
            \bigl(\pi,(V_{B,\star}[\beta_B],R_\delta)\bigr),\qquad
       T_\xi(\pi)=\operatorname{tr}(M^B_\xi\mid L_\pi).
\]
各空间有限维由 S007 §四。相应的分布 \(T_\xi(f)=\operatorname{tr}(M^B_\xi R_\delta(f))\) 对 \(H(\mathbb A)\) 上每个光滑紧支撑 \(f\) 为有限秩迹。于是
\[
 \boxed{\begin{aligned}
     m^{\rm full}_\alpha(\pi)
        &= |X_\beta|^{-1}\sum_{\xi\in X_\beta}T_\xi(\pi),\\
     \operatorname{tr}\bigl(U_\kappa\mid
       \operatorname{Hom}_H(\pi,V_{H,\star}[\alpha])\bigr)
        &= |X_\beta|^{-1}
                 \sum_{\xi\in Y,\ \kappa_\xi=\kappa}T_\xi(\pi),\\
     m_{a,[\alpha]}(\pi)
        &= |Y|^{-1}
           \sum_{\xi\in Y}\langle a,\kappa_\xi\rangle^{-1} T_\xi(\pi).
 \end{aligned}}                                                   \tag{42}
\]
式 (42) 由 (32)、(34)、(35)、(38) 及 (40) 逐一给出。在 \(\mathcal K_H\) 作用自由时，\(Y=X_\beta\)；在不自由时，全丛严格式和普通单页式使用**不同的有限群**。若某页的 \(\pi\) 本身不存在，都按零读。所有分解均可先固定右紧开层。

一般 \(G\) 取 S004 的 \(c:H\to G\)。其拉回的像是中央核 \(P(\mathbb A)\) 不动部，证明同 (38)，格取满到 \(\Xi_G\) 且核在 \(P\) 上余紧。单射的标记映射和 (19) 说明 \(G\) 上 \(b,\pi\) 的读数就是 (42) 中 \(\alpha=\widehat c\,b,\ \pi\circ c\) 的读数。确任一 \(\pi\circ c\) 的像必为 \(P(\mathbb A)\) 不动，故不再引进系数。内扭 \(G_a\) 的页号经 \(A_H\simeq A_G\) 对齐。这样 (42) 允许原群导群非单连、中心非光滑或不连通。

**尚余的比较。** (42) 给出了所有真实稳定子迹的自守化简。要把它写成预测的逐地方增强表达式，仍须算 \(B\) 的真实自扭迹。\(B\) 是逐槽的诱导中心正规补全，\(A_B=\mathcal K_B=0\)。下一步将这些迹和逐槽比较式作精确的等价及分解。
