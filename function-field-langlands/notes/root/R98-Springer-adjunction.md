# R98　整体幂零锥上的伴随给出分级 Hecke 归纳

沿 R97 的 \(R,T,R_0,\lambda\)，\(\lambda\) 取一般，使 \(P=P_R(\lambda)\) 的 Levi 为 \(R_0\)。在幂零锥上保留 \(R\) 及额外缩放 \(\mathbb G_m\) 的等变性，缩放作用是 \(z^{-2}\)。用 [Dillery–Schwein §§2.4–2.6](https://arxiv.org/pdf/2308.11752#page=13) 的商栈约定。对
\[
 [\mathcal N_{R_0}/R_0]\ \xleftarrow{\,p\,}
 [(\mathfrak p\cap\mathcal N_R)/P]\ \xrightarrow{\,i\,}
 [\mathcal N_R/R]
\]
令 \(I=i_!p^*\)，\(D=p_* i^!\)，故 \(I\dashv D\)。附加缩放在每个栈上相同。下文使用的是**整个幂零锥**上的函子，尚没有取 \(H\) 的分次空间。

## 1　准确的有限位置集

固定一份广义 Springer 准超尖资料 \(c=(D_c,\mathcal O,\mathcal E)\)。记 \(A_c=Z(D_c^\circ)^\circ,\ \mathfrak a_c=\operatorname{Lie} A_c\)，\(D_c=Z_R(A_c)\)，故 \(Z(D_c)^\circ=A_c\)。置
\[
 W=N_R(D_c,\mathcal O,\mathcal E)/D_c,\qquad
 K=I_{D_c}^R{\rm IC}(\mathcal O,\mathcal E)
\]
其中抛物先在 \(A_c\) 的余特征空间选一正室。取商栈上的 perverse 移位。按 [Solleveld，定理 1.1](https://arxiv.org/pdf/2106.03196#page=7)，
\[
             \mathbb H=\operatorname{End}^{\bullet}(K)
\]
为有 \(r\) 变量和可能扭群代数的分级 Hecke 代数。\(W\) 在 \(\mathfrak a_c\) 忠实。这里保留 \(R\) 的全部分量。解读取不动部分的构造时，若用该文 Condition 1.2，采用 L17 §1 的有限指数搬运。

令 \(\alpha\) 跑遍 \(R_0\) 内各自一份 \(R_0\)-共轭准超尖资料，其送到 \(R\) 后为 \(c\) 的共轭。它们正由 \(W\) 在 \(A_c\) 中与给定 \(\lambda\) 在 \(R\) 共轭的余特征上的轨道给出。确 \(T\) 在 \(R_0^\circ\) 的中心内，位于任一低准母的连通中心。故低准母也是高准母，低资料搬到 \(c\) 后相应的 \(\lambda_\alpha\) 在 \(A_c\) 内。反过来可用 \(\lambda_\alpha\) 的中央化子读回低群。搬运选择仅差 \(N_R(c)\)，两次搬运把 \(\lambda\) 送到同一个余特征则相差 \(R_0\)。有限性可在一份极大环面上取有限 Weyl 轨道验证。若为空，以下直和取零。

取 \(\lambda_\alpha\) 在连通相对 Weyl 群的闭正室，取低群相容的旗，先取 \(\lambda_\alpha\)，再在其零权根中用相同的正室分开。该相对室取广义 Springer 准支撑的相对根室，连通部分的正规化群在此给完整相对 Weyl 群，见 L12–14 的根资料输入。以 \(K_\alpha\) 记低群相应诱导，\(\mathbb H_\alpha=\operatorname{End}^{\bullet}(K_\alpha)\)。由旗传递性
\[
          I K_\alpha\simeq K,\qquad
          W_\alpha=W_{\lambda_\alpha}\subset W.                            \tag{98.1}
\]
第一式是两级旗合并的几何同构。在搬运后，两级使用的总旗即定义 \(K\) 的旗。利用此同构记
\(j_\alpha:\mathbb H_\alpha\to\mathbb H\) 为 \(I\) 在态射上的作用。

## 2　代数嵌入

在一致的几何约定下，\(j_\alpha\) 是普通分级抛物嵌入，图群基允许逐线重标。以下说明包含的识别。

* 多项式部分 \(\mathbb C[\mathfrak a_c,r]\) 来自最底旗上超尖轨的等变上同调。参见 [Solleveld，式 (1.2) 及定理 1.1](https://arxiv.org/pdf/2106.03196#page=6)。它是最底对象的等变乘法再施以诱导。两级诱导保同一乘法，故在 (98.1) 后是原来的多项式，不加线性扭。此处取两边同一几何生成元，同步缩放在超尖轨的提升也相同。
* 对低群的连通简单反射 \(s\)，它在高群仍为简单反射，对应的交叉关系常数相同，因为相应秩一准母一样。若记对应生成元为 \(N_s\)，则 \(j_\alpha(N_s)-N_s\) 与多项式满足纯 \(s\) 交换关系。它在零次扭群代数内。比较 PBW 各项的最高多项式次数，忠实性表明它只能是 \(aN_s\)。但 \(N_s\) 的交叉关系有非零 \(r\) 项，故 \(a=0\)。
* \(W=W^0\rtimes\Omega\) 中 \(\Omega\) 保所选正室。保持 \(\lambda_\alpha\) 的元素分为 \(W^0_{\lambda_\alpha}\rtimes\Omega_{\lambda_\alpha}\)，由闭室代表唯一性。图元满足纯交换关系，同一比较表明其像是对应基元的非零倍数，非零性由可逆性给出。这也说明**同一个几何模型中**低群二余循环由高群限制，差基元标量。未把这里的重标用于断言物理与几何二余循环同调。

因此 \(\mathbb H\) 作为右 \(\mathbb H_\alpha\) 模是自由的，基为 \(W/W_\alpha\) 一组代表的 \(N_w\)，均在零次。

## 3　有作用的直和分解

取伴随的单位
\[
     u_\alpha:K_\alpha\longrightarrow D K
\]
对应于 (98.1)。令 \(F\) 为从低群导出范畴取值在模中的加法分次函子，移位在取值中按次数平移。则有
\[
 \boxed{\displaystyle
  \bigoplus_\alpha \mathbb H\otimes_{\mathbb H_\alpha} F(K_\alpha)
      \ \xrightarrow{\;\sim\;}\ F(DK),\qquad
        a\otimes v\longmapsto F(Da)F(u_\alpha)v .}                          \tag{98.2}
\]
两端按全部次数求和时可忘掉分次。右边的 \(\mathbb H\) 由 \(D\) 作用。可以在取值后沿公共中心特征完成。

**证明。** 伴随单位自然性给 \(D j_\alpha(b)\,u_\alpha=u_\alpha b\)，包括全部次数，故映射定义良好。现证零次映射
\[
  \bigoplus_{\alpha,\ w\in W/W_\alpha} K_\alpha
            \longrightarrow DK,\qquad
             (D N_w)\,u_\alpha                                              \tag{98.3}
\]
为同构。两边均为半单 perverse 层。对 \(D\) 可用 Verdier 对偶和左伴随的半单正合性，见上述 Dillery–Schwein 引理 2.4.6。附加缩放连通，忘掉它保且反映本处的 perverse 性和半单性。具体地，心中态射的等变条件在连通群上按单位纤维检验，既有等变结构的两个对象间的分裂等变；对直和项也可直接用这一点提升幂等元。

\(DK\) 的每个简单直和项都在某一份 \(K_\alpha\) 中出现。确取该直和项在低群的准超尖支撑，由该支撑的诱导经伴随有非零映射到 \(K\)，再用传递性和高群支撑唯一性，得到该低支撑在表内。不同 \(\alpha\) 的 \(K_\alpha\) 没有共同简单直和项。故可逐个施加 \({\rm Hom}(K_\alpha,-)\) 检验 (98.3)。目标按伴随是 \({\rm Hom}(I K_\alpha,K)=\mathbb H^0\)，所给映射就是
\[
    \bigoplus_{w\in W/W_\alpha} \mathbb H_\alpha^0
                    \longrightarrow\mathbb H^0,\qquad
           (b_w)\longmapsto\sum_w N_w j_\alpha(b_w).
\]
由 §2 同构。对 (98.3) 施行 \(F\)，再用 §2 的自由基即得 (98.2)。

## 4　适用的双曲方向

令 \(\mathfrak n\) 是 \(\mathfrak p\) 的幺根，\(n=\dim\mathfrak n\)。把商栈对象直接拉到通常幂零锥，不补 perverse 移位。左伴随 \(p_!i^*\) 在这个约定下为通常吸引子紧推前加 \([2n]\)。这是因为把 \([\mathfrak p/P]\) 拉到低群底后仍要除去幺根群，沿相对维数 \(n\) 的幺根挠子紧推前常值层给 \([-2n]\)。对偶时商栈图表还要分别修正 \(2\dim R\) 及 \(2\dim R_0\)。因此右伴随为通常 \(p_*i^!\) 的向量空间版本加 \([2n]\)，也就是由 [Braden 的双曲局部化](https://arxiv.org/abs/math/0202251) 得到的 \(\Phi_{-\lambda}[2n]\)。可直接验证第二个移位。旗投影的光滑部分相对维数 \(\dim R/P=n\)，由它的非寻常拉回给 \([2n]\)，遗忘幺根的普通推前没有移位。此处只需差一个统一的偶移位，后文均按总次数计算。取值到 \(V\) 的分次空间时不能先将 \(n\) 改成 \(H\) 的零权秩再误用原来的伴随。
