# L224  不连通准支撑的复核和一处量词校正

本条补 L17 §§1、4 和 L194 §1。全在复代数群上。下文 KL 指 [Solleveld，定理 4.2 及附录 B](https://arxiv.org/pdf/2106.03196)，AMS 指 [Aubert–Moussaoui–Solleveld，§4](https://arxiv.org/pdf/1607.02713)，DS 指 [Dillery–Schwein，§§2.6、3.4–3.5](https://arxiv.org/pdf/2308.11752)。使用的是几何分级代数定理。KL 对实际局部群的定理 5.4 另有对应假设，这里不拿它证明该对应。

## 1  需区分两类母

L194 §1 第 3 项中「每个 \(C_R(T)\)」的 \(T\) 仅指第 1 项的
\(T=Z(L^\circ)^\circ\)，其中 \(L=C_R(T)\) 是超尖支撑中的准母。任意实 \(v\) 的 \(Q=C_R(v)\) 可能不满足
\(Q=C_R(Z(Q^\circ)^\circ)\)。
例如 \(R=\mathbf G_m\rtimes\langle i\rangle\)，\(i\) 为取逆，且 \(v=0\)，右侧只有环面。不能把所有中间母都称为准母。

取 \(A\) 为 \(\exp(\mathbf C v)\) 的 Zariski 闭包，\(Q=C_R(A)\)。由于 \(A\) 连通，
\[
 Q^\circ=Q\cap R^\circ,\qquad
 C_R(Z(Q^\circ)^\circ)\subseteq Q .
\]
第一式用连通约化群的环面中央化群连通，第二式用 \(A\subset Z(Q^\circ)^\circ\)。故它在 DS 定义 2.6.7 中容许的 qPar 范围内。若 \(L\) 是 \(Q\) 的准母，则 \(T=Z(L^\circ)^\circ\supseteq A\)，
\[
       L=C_Q(T)=C_R(T).
\]
故所有低准支撑进入高端仍是准支撑资料。反向对高端已定的 \(L\) 及 \(v\in\operatorname{Lie}T\)，有 \(L\subseteq Q\) 且 \(L=C_Q(T)\)。KL 定理 B.2 原文只要求
\(Q^\circ=R^\circ\cap Q\) 是 \(R^\circ\) 的 Levi，\(L\subseteq Q\)，另有半单对满足 \(\epsilon\ne0\)。它没有要求 \(Q\) 是准母。

## 2  幂零锥上的判据

DS 引言及注 3.4.6 提及其准支撑的参数化与早期 AMS 的比较问题。这里不需要假设两个参数化映射逐个标号一致。对满足 KL 条件 1.2 的资料 \((H,L,\mathcal E)\)，只用下列等价
\[
 \operatorname{IC}(y,\rho)
       \text{ 是 }\operatorname{Ind}^{H}_{L\subset P}
                   \operatorname{IC}(\mathcal E)\text{ 的直和项}
 \ \Longleftrightarrow\
 q\Psi_H(y,\rho)=[L,\mathcal E]_H.                           \tag{470}
\]
右端 \(q\Psi\) 用 KL 命题 4.1 的记法。确在 \((\sigma,r)=(0,0)\) 取 KL (2.15) 后的 \(K_{N,0,0}\)。其旗为
\[
 (y,gP),\qquad \operatorname{Ad}(g^{-1})y
                         \in\mathcal O_{\mathcal E}+\mathfrak u_P .
\]
幂零条件消去所加的中心 Lie 方向。系数由 \(\mathcal E\) 搬运再作紧支撑推前。超尖系数干净延拓，因为限制至 \(L^\circ\) 后是连通超尖之和，逐份用 [Rider–Russell 命题 4.2](https://arxiv.org/pdf/1409.7132)。
于是 \(j_!\mathcal E[\dim\mathcal O]\simeq\operatorname{IC}(\mathcal E)\)，\(K_{N,0,0}\) 与左侧归诱复形仅差整体移位。若保留 \(\mathbf C^\times\) 的平方缩放，三元组给同步稳定子在该环面上的截面，分量群不变。KL 定理 4.2(b) **允许 \(r=0\)**，此时 \(\sigma_0=0\)，恰得 (470)。左端也正是 DS 定理 2.6.3、引理 2.6.9 给出的准支撑判据。这里只比较属于某一组的条件，不比较两套 Springer 表示的选基。

## 3  有限指数步骤

以 \(R\) 为 L194 的完整紧部中央化群，\(L=C_R(T)\) 给定，设
\[
 R_N=R^\circ N_R(L^\circ),\quad R_B=R^\circ L,\quad
 R_*=R^\circ N_R(L,\mathcal E).
\]
有 \(R_B\triangleleft R_N\)。AMS (88)–(95) 中明确有
\(N_{R^\circ}(L^\circ)\subseteq N_R(L,\mathcal E)\)，
且相对 Weyl 群可分解为连通反射群及保室有限群。故 \(R_B\) 对同一准母上的各超尖系统、\(R_*\) 对 \(\mathcal E\) 满足 KL 条件 1.2 的第一种写法 \(H=H^\circ N_H(P,L,\mathcal E)\)。本论证不从「所有正规化子保系数」反推所有分量都保母类型。

令 \(v\in\operatorname{Lie}T,\ Q=C_R(v)\)，星号约化与取这一母相容
\[
        Q\cap R_*=Q^\circ N_Q(L,\mathcal E).
                                                               \tag{471}
\]
确若 \(g=g_0n\) 在左端，\(nv,v\in\operatorname{Lie}T\) 为 \(R^\circ\) 共轭。对任一连通超尖成分用 KL 引理 2.2(a)，取分级常数零，得 \(w\in N_{R^\circ}(L^\circ)\) 使 \(wnv=v\)。该 \(w\) 保 \(\mathcal E\)，故 \(g_0w^{-1}\in Q^\circ\)。同证 \(Q\cap R_N=Q^\circ N_Q(L^\circ)\)，直接有 \(Q\cap R_B=Q^\circ L\)。这也给每个 \(Q\cap R_*\) 所需的条件 1.2。取 \(v=\sigma_0\) 即可在 L17 (61) 的幂零群中用 (470)。

固定 \(\sigma\) 后，考虑各个轨道上的局部系统、简单 IC 及它们的茎上同调。先按忘至 \(C_{R^\circ}(\sigma)\) 的连通准母共轭类分组，再对所选组按忘至 \(C_{R_B}(\sigma)\) 的准支撑分组。第一步用连通情形的 KL 命题 4.1、定理 4.2，第二步用满足条件 1.2 的 \(R_B\) 版本。两步中所有茎均保组。准母从 \(L^\circ\) 恢复到 \(L\) 唯一，同一 \(L\) 上的不同超尖系统不会在 \(R_B\) 内被合并，因其正规化子在 \(R_B\) 内保各系统。两次惯性子群遂分别是 \(C_{R_N}(\sigma)\)、\(C_{R_*}(\sigma)\)。

具体地，一个大单纯对象限制到正规子群后，其小单纯组成按有限商共轭。取属于所选组的全部组成，得到惯性子群的不可约对象，否则将真子对象的各共轭作和就得到大对象的真子对象。反向作有限指数诱导，按各个组投影立即见其不可约。
该论证在整个轨道上进行，允许轨道在小群下分裂。在 \(y\) 取纤维时保留的陪集正是能把小轨道带到含 \(y\) 的陪集，故逐点为 L17 (62) 的有限群诱导。用 Hom 取茎重数时，各异组间 Hom 为零，保组部分又由惯性子群等变性唯一决定。因此全等变茎重数等于星号后的相应茎重数。若一份 \(R\) 的 \(\sigma\) 轨对应数个 \(R_*\) 的轨，分别取模型再作直和。

最后核定上述幂零准支撑与大群标签的关系。在 \(H=C_R(\sigma_0)\) 上取 \(H_*=H\cap R_*\)。两者的幂零归诱由同一 \(L\) 及同一 \(P\) 出发，且 \(P\subseteq H_*\)，上层旗按 \(H/H_*\) 为下层旗的有限个共轭。因而上层归诱恰是下层归诱的有限指数诱导，包含每个按 (62) 诱上的简单项。结合 DS 支撑唯一性及 (470) 即得大群的准支撑为指定的 \([L,\mathcal E]\)。这里不在不满足条件 1.2 的 \(H\) 上直接套 KL。

## 4  归诱和范围

当 \(Q=C_R(\sigma_0)\) 时，L17 (61) 的高低稳定子分量群相同，(471) 对星号版给相同结论。KL 引理 B.3、命题 B.4(b,c) 的符号按 \((\sigma,r)\leftrightarrow(-\sigma,-r)\) 同时换向选取，使 \(\sigma_0\) 在所用的闭负室，外旗上的方向严格。KL 命题 B.4 后的注释及其所引 AMS 命题 1.7 给 \(\sigma_0,\sigma-rh_0\in\mathfrak t\) 的相容代表。
取 \(\sigma_0=0\) 时 B.3 的弱不等式足以给非零性。B.2(c) 和 B.4(a) 给星号版的精确温分支。回至大群，若 \(S_Q^*\subseteq S^*\) 为星号版低高分量群，\(S_Q\subseteq S\) 为原群，则
\[
 [\,\rho|_{S_Q}:\operatorname{Ind}_{S_Q^*}^{S_Q}\eta^*\,]
   =[\,\rho|_{S_Q^*}:\eta^*\,]
   \ \ge [\,\rho^*|_{S_Q^*}:\eta^*\,]
\]
由 Frobenius 互反。没有先验地把其它双陪集项置零。之后需用 L18 与 L194 的普通端和几何端 End 维数相等，消去全部不等式的余量。正是为此保留实际温归诱 (408)、零扭处模型以及 L16 的母间相容性。

所以中间母的量词更正不损害 L17 和 L194 使用的归诱范围。仍待另行保证的是实际解析模型与几何模型的拼接。单看不连通准支撑或 (470) 无法推出普通端的 KL 矩阵。
