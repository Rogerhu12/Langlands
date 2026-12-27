# R07　由开轨道恢复实际的分歧离散谱

**目标。** 设 \(G,F,U,K\) 如 R06，分裂半单，坏点的层任意。固定一个好点联合 Hilbert 特征 \(\chi\)，令 \(\mathcal O=\mathcal O_\chi\)。记 \(\mathscr T_\chi\) 为《分歧全层的开轨截面与 Iwahori 商》（下称 SG02）式 (1) 的开轨道截面，在该文的同时下界和重定次数约定下取零次不变量。本文在 [GAE](https://github.com/openai/math/blob/main/preprints/Global-Arthur-Enhancements-of-Cuspidal-Excursion-Parameters-October-5-2026/manuscript.pdf) 定理 6.8、SG02 定理 1 及 R03–06 的输入下证明自然同构
\[
 \boxed{\quad
       \mathscr T_\chi\simeq\widehat{(A_{\mathcal O})}_\chi,\qquad
       \mathscr T_\chi[\mathfrak m_\chi]\simeq
             L^2_{\rm disc}(G(F)\backslash G(\mathbb A))^K[\chi] .\quad}         \tag{7.1}
\]
两者保留所有原坏点有限层 Hecke 作用。这里 \(\mathfrak m_\chi\) 是联合好点理想。结果依赖上述研究稿和预印本的比较输入，不取决于某一个 Wakimoto 线丛的几何归一化。核心是用两次不同的球模测试，分别证明两个方向的包含。

## 1　局部切片

先取一个 R06 选出的试验点，省去其下标，剩余基数为 \(Q\)。令 \(L\) 为复对偶群，\(t=h(\sqrt Q)c\in T\subset L\) 为球值的代表，\(H=Z_L(t)\) 连通，\(E=\mathfrak l(\operatorname{Ad}t=Q)\)，\(E^\circ\) 为开轨道，\(e\in E^\circ\) 为相应升算子。写
\[
 J=Z_H(e),\quad
 Y=\{(u,e')\in U_H\times E:\operatorname{Ad}(u)e'=e'\},\quad
 Y^\circ=Y|_{E^\circ}.
\]
\(J\) 约化。事实上 \(H\) 中的元保持对角 \(h\)，再保持 \(e\) 就保持三元组，故 \(J\) 是三元组与 \(c\) 的共同中央化子。记 \(R=\mathbb C[T]^W,\ R'=\mathcal O(U_H)^H\)，中心映射为 \([u]\mapsto[tu]\)。\(U_H\) 总可按 GAE 引理 6.1 在单位类附近饱和缩小。用 \(\mathcal H\) 记 Iwahori 代数，\(\epsilon\) 记球幂等元，\(\mathcal H'=\mathcal H\otimes_R R'\)。

GAE 定理 6.8 给出
\[
       \mathcal H'=\operatorname{End}_{[Y/H]}(P)^{\rm op},\qquad
       P=\bigoplus_b P_b,\qquad B=\mathcal O_Y\text{ 为 }\epsilon\text{ 的直和项}.
\]
这里 \(b\) 跑遍 \(t\) 不动旗簇的连通分支，\(P_b\) 为该文 (6.16) 的导出旗直像。若 \(E^\circ\) 不交 \(b\) 中任一旗的正幺根李代数，称为坏旗型。相应投影 \(p_b^{\rm geom}\) 在 \(Y^\circ\) 上限制为零。另一方面在 \(t\) 处 Bernstein 代数 \(\mathbb C[T]\) 的局部分支给出另一组有序投影 \(p_a\)。下文不假定这两组投影已匹配。

在此 étale 切片上，即可定义全部 \(p_a\)。事实上由 GAE 强 étale 同构在极大环面 \(T\) 的共轭作用下取不动点，得
\[
          T\times_{T/W}\operatorname{Spec}R'
             \simeq\coprod_{w\in W/W_H} (U_H\cap T),\qquad
                (w,v)\longmapsto (w(tv),[v]).
                                                                                \tag{7.2}
\]
右侧对每个陪集固定一个代表，\(W_H=W(H,T)\)。确实 \(T\)-不动的 \(L/H\) 陪集可用 \(N_L(T)\) 的元表示，稳定子在每个这样的纤维内以极大环面共轭，留下 \((U_H\cap T)\)。不动点概形光滑，这个计算也给出概形同构。完备后这些幂等元恰是 \(a=w(t)\) 处的 Bernstein 投影，因为 \(T\cap U_H\to U_H/\!/H\) 在单位类上仅有一个几何点。

## 2　几何坏旗的像落在解析边界

令 \(Z=p(\mathcal D_{\mathcal O})\subset\operatorname{Spec}R\) 取约化结构，定义理想 \(I_Z\)。此闭集含 \(B_{\mathcal O}\)，见 R03 引理 1。考虑有限 \(R\)-模
\[
 \mathcal K_Z=\ker\!\left[
    \epsilon\mathcal H\longrightarrow
       \operatorname{Hom}_R(\mathcal H\epsilon,R/I_Z),\
       r\longmapsto(s\mapsto rs\bmod I_Z)
                         \right].
                                                                                \tag{7.3}
\]
球角 \(\epsilon\mathcal H\epsilon\) 识别为 \(R\)。对每个中心值在 \(Z\) 的简单球模，\(\mathcal K_Z\) 的每一行作用都为零，因为该模由球向量生成。与 R03 式 (3) 同理，
\[
                     P_0\mathcal K_Z C_I\ \subset C_{<\mathcal O}.                  \tag{7.4}
\]
这里 \(P_0(t)\ne0\) 且 \(P_0\) 消去不在闭包中的轨道。

若 \(p_b^{\rm geom}\) 为坏旗投影，则
\[
               \epsilon\mathcal H' p_b^{\rm geom}
                                   \subseteq\mathcal K_Z\otimes_R R'.             \tag{7.5}
\]
取任一 \([u]\) 使 \([tu]\in Z\)，用半单元 \(u\) 作代表。由 \(\mathcal D_{\mathcal O}\) 的定义有 \(e'\in\mathcal O\) 满足 \(\operatorname{Ad}(tu)e'=Qe'\)。非共振部分的可逆性说明 \(e'\in E^u\)，且 R05 §4 给 \(e'\in E^\circ\)。球角经坏旗的复合在 \((u,e')\) 为零，由 GAE 定理 6.8 它作为标量只依赖于 \([u]\)，故在所有这些闭点上为零。étale 换底后的 \(Z\) 仍然约化，且 (7.3) 与此平坦换底相容，得 (7.5)。由 (7.4)，完备并取联合分量后有
\[
 \epsilon\mathcal H' p_b^{\rm geom}\widehat C_{I,\chi}
                       \subseteq \widehat{(C_{<\mathcal O})}_\chi .               \tag{7.6}
\]
这里层 \(I\) 上先在另一个好点做完备化再取中心分支，不能误用 \(I\) 处的球层有限性。经 (7.3) 表成原来有限行的线性组合后，(7.4) 在那个好点完备化下直接给出所需包含。

## 3　开轨道上的几何球模

以下只用《Iwahori 局部因子》（下称 SG04）第 1、2 节的几何性质，不用其关于全部局部增强的满性结论。记
\[
         F=\{B'\in\mathcal B^t:e\in\mathfrak n_{B'}\}
             =\coprod_b F_b .
\]
在开轨道上，\(P\) 为零次向量丛，且对 \(u\in J\cap U_H\) 半单，
\[
                     P(u,e)=HH_0(F^u).                                           \tag{7.7}
\]
这里可以在包含中心单位类的更小饱和邻域工作。简述所需证明。各 \(Z_b=\{(B',v):B'\in b,\ v\in E\cap\mathfrak n_{B'}\}\) 都是向量丛，向 \(E\) 的真映射在开轨道上为光滑的 \(H\)-相伴纤维丛，纤维是 \(F_b\)。GAE 旗的导出方程是该向量丛的相对导出不动点方程，故在 \((u,e)\) 处的导出纤维是 \(F\) 上 \(u\) 的导出不动点的结构层上同调。对 \(u=1\) 给 Hochschild 同调。\(F_b\) 是 \(Z_L(c)^\circ\) 的 Springer 纤维的 \(h\)-不动簇的开闭部分。Springer 纤维的代数循环生成及环面定位给 \(F_b\) 上同调为纯 Tate 型，具体见 SG04 §2。由 HKR，纤维集中于零次。\(Y^\circ=H\times^J(J\cap U_H)\) 光滑约化，所以 \(P\) 在该点邻域是向量丛。幺幂元轨道闭包含单位，且 \(J/\!/J\to H/\!/H\) 有限，允许按中心饱和缩小。若只在 \(J\) 中证明向量丛与映射消失，也可直接在单位的共轭稳定开邻域做，保留全部幺幂点。对半单 \(u\)，导出不动点是光滑不动簇 \(F^u\) 的导出环空间。对角线和图在 \(F^u\) 干净相交，法方向上 \(1-du\) 可逆，故自然映射在所有 Tor 层上分别给同构。由此得 (7.7)。

对 \(u\in J^\circ\) 的一个稠密半单子集，在上述邻域内有
\[
              D_u:=Z_L(tu)=Z_H(u)\ \text{连通},\qquad
              \mathcal B^{tu}=(\mathcal B^t)^u .
\]
第一个等式由强 étale 同构比较稳定子。取 \(J^\circ\) 的极大环面 \(S\) 并置于 \(H\) 的一个极大环面内，对 \(S\) 的一般元，\(Z_H(u)=Z_H(S)\) 为连通 Levi。可用有限根及 Weyl 元的固定方程验证。第二式可由 \(\mathcal B^{tu}\) 中每个 Borel 都包含 \(tu\) 所在的某个极大环面得到。该极大环面在 \(Z_L(tu)\subset H\) 内，因而含 \(t\) 和 \(u\)。另外，
\[
             \mathfrak l(\operatorname{Ad}(tu)=Q)=E^u,\qquad
             \pi_0 Z_{D_u}(e)=\pi_0 Z_J(u).
\]
\(e\) 在前一个空间中属于 \(D_u\) 的开轨道，因为 \(\operatorname{Lie} H\to E,\ X\mapsto[X,e]\) 在取半单 \(u\) 的不变量后仍满射。

写 \(J_u=Z_J(u)\)。由 R05 式 (5.2)，把 \(tu\) 的全部有序权相加，得到
\[
 \dim V_{[tu]}=\dim H^\bullet(F^u)^{J_u}
       =\dim\big(P(u,e)^\vee\big)^{J_u},                                        \tag{7.8}
\]
其中 \(V_{[tu]}\) 是相应的球简单模。具体地，\(\mathcal B^{tu}\) 的连通分支由不同有序点标记，因为 \(D_u\) 连通。每个分支与 \(F^u\) 的交正是 R05 的一件纤维。后一等式可用 (7.7) 以及 \(F^u\) 的 Hodge 分解。\(P\) 是零次向量丛，所以 Hochschild 同调集中在零次，即所有非对角 Hodge 群都消失，有限群作用与分解相容。

\(\mathcal H'\) 作用于 \(P(u,e)^\vee\)，与 \(J_u\) 交换。其球投影的像是平凡 \(J_u\) 直线，且中心值为 \([tu]\)。故不变部分有一个球简单组成因子。(7.8) 的维数相等说明整个不变部分就是该简单模。亦即
\[
                         \big(P(u,e)^\vee\big)^{J_u}\simeq V_{[tu]} .               \tag{7.9}
\]
这一步只比较总维数与球线，不需要知道 Bernstein 元在每条几何旗上的作用。

## 4　解析坏权在开轨道上消失

设 \(a=w(t)\notin\mathcal D_{\mathcal O}\)。在 (7.2) 的相应分支，可继续饱和缩小，使整个分支的有序值避开 \(\mathcal D_{\mathcal O}\)。这是因为该集闭且分支到中心有限，单位类上的唯一有序值为 \(a\)。于是
\[
              \left.\epsilon\mathcal H' p_a\right|_{Y^\circ}=0
   \qquad\text{作为从 }B\text{ 到 }P\text{ 的态射}.                               \tag{7.10}
\]
证明如下。取 §3 中一般的半单 \(u\)。由 (7.9) 及 R05 式 (5.2)，\(p_a\) 杀掉整个 \(J_u\)-不变部分。事实上若有该分支上的权出现，必有某个正旗包含开轨元素，即包含 \(L\)-轨道 \(\mathcal O\) 内的元素，这与避开 \(\mathcal D_{\mathcal O}\) 矛盾。这里不要求附近所有 \(tu\) 都是 Arthur 形，只要求 \(e\) 在 \(E^u\) 中是开轨元素，已经证明。任一 \(\epsilon h p_a\) 从 \(P(u,e)^\vee\) 映往平凡 \(J_u\) 直线，且 \(J_u\) 约化。所以它在不变部分为零便在全体为零。

这些半单 \(u\) 在 \(J^\circ\) 中稠密，向量丛映射的消失在约化概形上延拓。\(J\) 的其他连通分支不含幺幂元，故经中心有限映射去掉它们的闭像仍保留单位类。最后用 \(H\)-等变性，得 (7.10)。由相反代数约定，向量丛对偶上的行正对应于从球项到旗对象的箭头。两者都是零次向量丛，逐点消失给态射消失。

## 5　整体比较

记 \(r:\widehat C_\chi\to\mathscr T_\chi\) 为限制。SG02 引理 5 分别把源和靶读成 \(\operatorname{Hom}(B,\mathcal F^{\rm qc})\) 在切片和开轨道上的取值，后者仅取次数零。单点的 \(I\) 层由 \(\operatorname{Hom}(P,\mathcal F^{\rm qc})\) 给出。于是 (7.10) 给
\[
                  \widehat{(C_{<\mathcal O})}_\chi\subseteq\ker r
\]
这里由 R04 的 (4.2)、(4.5) 和 R06 §3 可知，用一个试验点就把左边写成所有 \(\epsilon\mathcal H' p_a\) 的像之和。对这个包含，只需知道限制的含义。

SG02 定理 1 用无限多个试验点的相继张量幂零证明 \(r\) 满射，且其核由各个试验点的几何坏旗像生成。每一个这样的像由 (7.6) 落在同一个 \(\widehat{(C_{<\mathcal O})}_\chi\) 中，使用 R06 §3 确保相同。两向包含得其核。完备处 \(\widehat C_\chi=\widehat{(C_{\le\mathcal O})}_\chi\) 由 R03 引理 1 的 \(P_0\) 可知。于是 (7.1) 第一式成立。第二式由 R03 定理 A 以及完备化保留剩余域上的核得到。对所有原坏点的相容性来自这些算子与比较中每个操作通勤。证毕。

**尚须解决之处。** (7.1) 把解析问题交给了一个几何截面空间。由此推出完整 Arthur 重数公式还需在非椭圆参数上证明没有联合特征向量，并在每个椭圆参数上分解分歧局部因子和整体字符。本稿没有在这两处作结论。
