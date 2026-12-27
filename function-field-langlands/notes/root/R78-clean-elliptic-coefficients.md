# R78　旧点母系数的干净延拓与全部余权方向

与 SG91 配合。沿用 R77 的 \(G,L\)，把其中母 \(M\) 改名为 \(D\)。在一个固定严格半单头上，任意普通迹泛函由
\[
                           d=\delta\,r_{P_D}
\]
张成。这里 \(\delta\) 消去 \(D\) 上所有真母的诱导，只取 SG91 的 (91.2)，即它支在去掉 \(D\) 的一份环境中央实扭后幺正的超尖支撑 \((C,\tau)\)，且
\[
      W_D^0=1,\qquad
        R^\circ:=Z_{\widehat D}(u)^\circ\subset\widehat C .                  \tag{78.1}
\]
所用 \(u\) 是 \(\tau\) 的有界 Weil 部分。第一式及张成性用 SG91 的实际证明。第二式用 L12 §1 在母 \(D\) 中的结论。若 \(Z(\widehat C)^\circ\) 在 \(\operatorname{Lie} R^\circ\) 有非零权，则该方向的实际秩一 \(\mu\) 有正实极点，故在原点有零点，矛盾。可见 (78.1) 用了 Plancherel 除子输入。下文所要证明的是这种 \(\delta\) 在参数端的行为，不用一般 KL 矩阵。

## 1　只占开轨，且开轨系统超尖

在 \(\delta\) 的固定头上取坐标 \((u,x)\)，令
\[
 h=2(x-y), \qquad V_D=(\operatorname{Lie}R^\circ)_{h=2},
        \quad H_D=Z_{\widehat D}(u,x).
\]
其中 \(y\) 是上述外加的 \(D\) 中央实扭。\(h\) 为超尖 \(\tau\) 的 Deligne 对角（用 R77 的正二权方向），相应升元为 \(z_0\)。令 \(j:O=H_D^\circ z_0\hookrightarrow V_D\)。由三元组的权空间分解，\([(\operatorname{Lie}R^\circ)_0,z_0]=V_D\)，故 \(O\) 开且唯一。其余 \(z\) 的标准行全来自真母，因 \(2x-h_z\) 若在 \(\widehat D\) 中央，则该 \(z\) 的轨切也满。因此
\[
                        \mathcal F^D_\delta=j_!\mathcal E_\delta              \tag{78.2}
\]
在 R77 的未分次类中成立。给右端开轨系统的各不可约分量赋权零，取此混合提升。

在 \(O\) 上取开轨系数非零的实际不可约组成。它在去扭后出现于 \(i_C^D\tau\)，这是超尖支撑定义与归一诱导的旗无关性。由 L02 的温分支公式，它的开轨增强限制到 \(C\) 的分量群含超尖增强。再看 \(R^\circ\)。由 (78.1) 及 \(\widehat C\subset\widehat D\)，有
\(R^\circ=Z_{\widehat C}(u)^\circ\)。
故 L09 (46) 表明限制到 \(Z_{R^\circ}(z_0)\) 的分量群至少含一个广义 Springer 超尖成分；完整三元组和幂零稳定子的分量相同。因正规子群上的各成分由全稳定子共轭，全部都是超尖的。若严格采用导群记号，此论证可先在导群与中心的直积上作，中心等变作用平凡，中央等源不改变幺根和抛物的超尖消失检验。于是每份 \(\mathcal E_\delta\) 的构成系统，在连通分次群上均来自 \(R^\circ\) 的普通超尖幂零对。

## 2　从普通超尖的干净性到分次干净性

对每个这样的系统 \(\mathcal E\) 有
\[
                 j_!\mathcal E\xrightarrow{\sim}Rj_*\mathcal E.              \tag{78.3}
\]
给出证明以明确这里无需正特征系数的干净性猜想。用普通复数系数的 Lusztig 超尖干净性，见 [Achar–Henderson–Juteau–Riche §5.1](https://arxiv.org/pdf/1507.06581)，对分次限制的论证亦参照 [Chatterjee §4](https://arxiv.org/pdf/2007.12638)。

置 \(\mathfrak r=\operatorname{Lie} R^\circ,\ \mathscr O=R^\circ z_0\)，取 \(\mathscr O\) 上一份超尖系统 \(\mathscr E\)。有
\(\mathscr O\cap V_D=O\)。确若 \(b\) 在此交中，取与 \(h\) 相容的三元组 \((b,h_b,f_b)\)。\(h-h_b\) 中央化三元组，故与 \(h_b\) 正交，而 \(h_b\) 共轭于 \(h\)，两者在共同实 Cartan 的正定不变型下长度相同，故 \(h=h_b\)。这使 \(b\) 的分次轨切满。

对任意 \(b\in V_D\setminus O\) 仍取相容三元组，用横截片
\[
   S=b+\mathfrak r^{f_b},\quad S_2=S\cap V_D,\quad
          c(t)=t^2{\rm Ad}(h_b(t)^{-1}).
\]
在 \(b=0\) 取零三元组。\(c\) 正权收缩 \(S\) 和 \(S_2\) 到 \(b\)。作用图 \(R^\circ\times S\to\mathfrak r\) 在 \((1,b)\) 光滑，由收缩故沿全片光滑。分次版 \(H_D^\circ\times S_2\to V_D\) 同样，因为取分次二的横截分解仍满。普通超尖干净性用于 \(\mathscr E\) 及对偶。平滑换底和收缩将
\(R\Gamma(S\cap\mathscr O,\mathscr E^\vee)\)
识为普通星延拓在 \(b\) 的茎，因而为零。交簇光滑，故由对偶
\[
                         R\Gamma_c(S\cap\mathscr O,\mathscr E)=0 .
\]
\(t^{-2}\operatorname{Ad} h(t)\) 保持 \(S,\mathscr O\)，其不动部分恰为 \(S_2\cap O\)。因 \(\mathscr E\) 等变且平方标量缩放在三元组上由对角给出，沿此作用也等变。环面局部化给
\[
                R\Gamma_c(S_2\cap O,\mathscr E|_O)=0 .
\]
具体地，普通紧支上同调为零推出沿环面同伦商到分类空间的紧支推前为零。在取不动部分的补集上，各稳定子有限，等变上同调在反演通用一阶陈类后消失，这可按有限权坐标是否为零分层逐一验证。固定集上作用平凡，所用为等变局部系统，故等变上同调是普通上同调张量多项式环。这一步得逐次为零，强于 Euler 为零。将系统换成对偶，分次横截和收缩给 (78.3)。可分别对每个构成系统使用。提升到自然混合 Hodge 模后仍为同构，因遗忘函子保守。

## 3　任意非中央环面的消失

设 \(A_D\subset H_D^\circ\) 为环面，取 \(\gamma\in X_*(A_D)\) 一般，在所用权上一切非零权都不为零。以 \(i_+,p_+\) 表示吸引空间到 \(V_D\) 的嵌入及到不动空间的极限，置
\(\mathsf H_\gamma=(p_+)_!i_+^*\)。
在带 \(Z_{H_D}(A_D)\) 等变的混合类中有
\[
       \boxed{\quad
         [\mathsf H_\gamma(j_!\mathcal E_\delta)]
          =\begin{cases}
               [j_!\mathcal E_\delta],&A_D\subset Z(\widehat D),\\
               0,&\text{否则}.
             \end{cases}\quad}                                              \tag{78.4}
\]
第一种情形显然。若 \(A_D\not\subset Z(R^\circ)\)，则 \(O\) 上任一点的连通稳定子均为 \(Z(R^\circ)^\circ\)。确 \(\tau\) 超尖，其完整头在 \(\widehat C\) 椭圆，且 (78.1) 给 \(Z(\widehat C)^\circ=Z(R^\circ)^\circ\)，这里用完整头的中央化子在连通部分上恰为前者。故 R51 §4 的正定型检验应用于 \(R^\circ\) 及 \(h\) 时，开轨点若沿 \(\gamma\) 有极限，就有 \((h,\gamma)>0\)，因为这里用升元。沿 \(-\gamma\) 有极限则反号。至少一面在开轨内没有点。若为正面，直接由延零得 \(\mathsf H_\gamma=0\)。若为负面，(78.3) 给负面上的惊叹限制为零，再由 [Braden 双曲局部化](https://arxiv.org/pdf/1308.3786) 的 \((p_+)_!i_+^*\simeq(p_-)_*i_-^!\) 得零。逐个系统的复形均消失，故混合版本也消失。

余下 \(A_D\subset Z(R^\circ)\) 但 \(A_D\not\subset Z(\widehat D)\)。吸引空间就是全空间，作用平凡。对 \(z\in O\) 和 \(Z_{H_D}(A_D)_z\) 的任意有限阶代表 \(s\)，可将完整三元组取在真母 \(Z_{\widehat D}(A_D)\) 中并与 \(s\) 交换。由 L02 (13) 的温情形，或其 (14) 及对应的有序转移，\(P_{D,s}(u,x,z)\) 是从此真母的诱导，因 \(y\) 在 \(D\) 中央可直接扭回。故其 \(\delta\) 取值为零。各稳定子分量的迹全为零，整个虚局部系统在 \(Z_{H_D}(A_D)\) 的等变类中为零；各系统均同取权零有限单值 Hodge 型 \((0,0)\)，所以混合类也为零。若 \(H_D\) 不连通，只要求限制到上述中央化群后为零。此为虚等式，不声称每个实际组成分别为零。
