# T07　几何变形上加旗的 Frobenius 相交数

本稿和 T08 的目标是去掉 T05 的正则单幺假设。设 $U=X-\Sigma$ 为有限域 $k_0=\mathbf F_Q$ 上几何连通光滑仿射曲线，$X$ 射影光滑，$\Sigma$ 为非空有限闭点集。$H$ 为分裂 $G_2,F_4,E_8$ 之一，$\ell\ne p$ 充分大，$\mathcal O$ 是有限扩张的系数整数环，剩余域 $k$。取算术剩余参数
$$
 \bar r:\pi_1(U)\to H(k),\qquad
 \bar r(\pi_1(\bar U))=H(\mathbf F_\ell),
$$
各坏处为任意单幺惯性（可取一）。以下结论只需要伴随剩余几何绝对不可约，中央化群概形为一，以及 [BHKT Th.5.14](https://arxiv.org/pdf/1609.03491) 的条件。取足够大的 $\ell$ 即可。这里**不用** T04 的 Selmer 群消失。局部驯 $\ell$ 生成元选定后，对每个闭点取一份有序字
$$
             \eta_v\in\widehat T[\ell^\infty](\mathcal O),
             \qquad \eta_v^{q_v-1}=1,\qquad q_v=Q^{\deg v}.
$$
其中 $\widehat T$ 为 $H$ 的抽象 Cartan。可以加大 $\mathcal O$。记 $\mathcal D$ 为所有在 $\Sigma$ 外未分歧的特征零严格提升的共轭类（固定系数代数闭包）。本稿给一个**整数守恒式**
$$
                    \sum_{r\in\mathcal D} d_{\boldsymbol\eta}(r)
              =     \sum_{r\in\mathcal D} d_{\boldsymbol1}(r).      \tag{1}
$$
权 $d$ 定义为下文的局部相交数，实际数值见 T08。该守恒式在 Galois 侧定义，与自守、重数、内窥、迹公式和任何 Whittaker 归一均无关。

## 一　忘掉算术 Frobenius

记 $\mathfrak X=\operatorname{Spf}R$ 为剩余几何表示 $\bar r|_{\pi_1(\bar U)}$ 模严格共轭的变形空间。因剩余中央化群概形为一，可表且有普遍表示 $\rho$，按小扩张归纳，任何严格交织元若存在则唯一。这里可用 [BHKT §5.1](https://arxiv.org/pdf/1609.03491) 的同一可表性论证，几何基本群的开子群仍有有限一次 $\ell$ 上同调。所有变形的惯性都过 $\mathbf Z_\ell(1)$，因为剩余像为 $\ell$ 群而严格核亦为 $\ell$ 群。用
$$
    M=\mathfrak h_k(\operatorname{Ad}\bar r).
$$
切空间为 $H^1(\bar U,M)$。障碍在 $H^2(\pi_1(\bar U),M)=0$，因其注入仿射曲线的 $H^2$。从而 $R$ 为 $\mathcal O$ 上有限变元幂级数环。选定每个几何坏点 $i\in\bar\Sigma$ 的局部道路和生成元 $\tau_i$，令 $t_i=\rho(\tau_i)$，则
$$
  \mathfrak X\times\prod_i\widehat H_1\longrightarrow
       \prod_i\widehat H_{\bar t_i},\qquad
       (x,(a_i))\longmapsto(a_it_i(x)a_i^{-1})_i                 \tag{2}
$$
形式光滑。确因额外各 $a_i$ 补的是共轭方向，余下的切映射正是
$$
 H^1(\bar U,M)\longrightarrow
 \bigoplus_i H^1(I_i,M)\longrightarrow H_c^2(\bar U,M).
$$
最后一项由对偶与剩余几何绝对不可约为零。故切满射，源靶皆光滑即得 (2)。

取 $g$ 为几何 Frobenius 的任一算术提升，$B$ 为 $\bar r(g)$ 的某整提升。把 $\rho$ 变为
$$
             a\mapsto B\rho(g^{-1}ag)B^{-1}.
$$
这在 $\mathfrak X$ 上诱导自同构 $\Phi$。选择的普遍代表与其变换间有唯一严格交织元。变形类为不动点等价于实际有唯一提升 $r(g)$ 使 $\rho$ 延为算术表示。连续性由有限 Artin 商逐层成立，因为 $g$ 给常数域商的连续截面。因而 $\mathfrak X^\Phi$ 是**不加局部条件**的算术变形环的形式谱。依 [BHKT Th.5.14](https://arxiv.org/pdf/1609.03491)，这是有限平坦约化的 $\mathcal O$ 代数。该引理可直接用于 $i=\operatorname{Ad}$，$\ell>2(\dim H-1)$。特别地不需对带旗条件猜测另一个有限性定理。特征零上有限 étale，故在每个算术点 $r$ 有
$$
                      1-d\Phi_r\quad\text{可逆}.                  \tag{3}
$$
最后一步也由 [BHKT Prop.5.12](https://arxiv.org/pdf/1609.03491) 的纯性直接得到。

## 二　带有序 Cartan 字的旗

每个闭点上方的道路按 Frobenius 轮换排列。逐次选择生成元，使每一步的惯性变换为 $Q$ 次幂后共轭，走完一个循环的总幂为 $q_v$。这由局部几何 Frobenius 逆向共轭在驯商上为 $q_v$ 次幂得到。具体说，变换 $\Phi$ 在 $t_i$ 上形为
$$
        t_{i+1}(\Phi x)=C_i(x)t_i(x)^Q C_i(x)^{-1},               \tag{4}
$$
其中 $C_i$ 是普遍交织元与道路变化矩阵的乘积。选取道路的循环乘积对应指定的局部几何 Frobenius $g_v$；在固定点 $r$，循环乘积为 $r(g_v)$，至多差一份惯性，对下文含惯性的旗没有影响。按 $\eta_{i+1}=\eta_i^Q$ 将每个 $\eta_v$ 延至一圈上的字。

令 $\mathfrak Y_{\boldsymbol\eta}$ 为 $\mathfrak X\times\prod_i\mathcal B_H$ 的闭子形式概形，由
$$
                t_i(x)\in B_i,\qquad
                [t_i(x)]_{B_i}=\eta_i                               \tag{5}
$$
定义，$\mathcal B_H$ 为 Borel 旗簇，$[\,]_{B_i}$ 取其抽象 Cartan 像。它在 $\mathfrak X$ 上射影，在 $\mathcal O$ 上形式光滑。后一断言可加上 (2) 的额外变量后验证，此时为光滑映射拉回
$$
            \{(t,B):t\in B,\ [t]_B=\eta_i\}\longrightarrow H.
$$
这里 incidence 空间本身光滑，因其在旗簇上是幺根的扭丛。额外变量只作直积，故可去掉。由 (4)，
$$
                B_i\longmapsto C_i(x)B_iC_i(x)^{-1}
$$
并轮换指标给出 $\Phi$ 在 $\mathfrak Y_{\boldsymbol\eta}$ 上的提升，记 $\Phi_{\boldsymbol\eta}$。所有字都剩余为一，故不同字所给的**整个剩余形式空间及其自映射逐字相同**，这比闭点集相同强。

## 三　取整相交数

在 $\mathfrak Y=\mathfrak Y_{\boldsymbol\eta}$ 与其 $\mathcal O$ 上的自身完备积中，取
$$
        K_{\boldsymbol\eta}
        = L(1,\Phi_{\boldsymbol\eta})^*\Delta_*\mathcal O_{\mathfrak Y}.        \tag{6}
$$
对角因形式光滑是正则嵌入，故 (6) 局部是坐标差的有限自由 Koszul 复形。其同调的支撑落在 $\mathfrak X^\Phi$ 上方且被其定义理想杀死。容易直接看出，任一基底坐标差在图与对角的导出交上零伦。故每个同调层均在有限 $\mathcal O$ 代数上射影的概形的形式完备上相干。由射影形式 GAGA 与相干上同调有限性，$R\Gamma(K_{\boldsymbol\eta})$ 为有界有限 $\mathcal O$ 复形，从而完美。对 $\varpi$ 相乘取锥，因空间平坦及对角的局部相对坐标描述，得到
$$
 R\Gamma(K_{\boldsymbol\eta})\otimes^\mathbf L_\mathcal O k
       = R\Gamma\!\left(L(1,\bar\Phi)^*\bar\Delta_*
                            \mathcal O_{\bar{\mathfrak Y}}\right),            \tag{7}
$$
右端与字无关。这里右端沿 $\varpi$ 取特殊纤维，仍保留 $R/\varpi$ 所有形式方向。不能只取旗簇的闭纤维。

有限完美复形在 DVR 上特征零与剩余域的 Euler 数相等，故 (6) 的特征零 Euler 数作为**整数**与字无关。扩系数分裂一切算术点，特征零支撑按有限 étale 的基底不动点正交分解。记 $d_{\boldsymbol\eta}(r)$ 为对应 $r$ 的 Euler 数，即得 (1)。同样可只改若干字，固定其余各处，再在固定字集上求和。

为后文的特征零计算说明一次完备化细节。取 $r$ 的有限系数域 $L$ 和其整环 $\mathcal O'$，$R$ 中变量在该点的值均落在 $\mathfrak m_{\mathcal O'}$。平移变量后 $R\widehat\otimes\mathcal O'$ 仍为整幂级数环。$\mathfrak Y$ 的图交 Koszul 复形可先在 $\operatorname{Spec}(R\widehat\otimes\mathcal O')$ 上的射影旗簇中由形式 GAGA 代数化，再局部化到特征零点并对平移变量完备化。坐标差的有界自由局部分解在这些操作下仍计算同一导出交，因为平移后变量差仍为相对坐标差，形式局部 Jacobian 可逆的图表覆盖射影模型的闭纤维，因射影性亦覆盖其总空间。由形式函数定理和 (3)，支撑在 $r$ 上的同调及其 Euler 数在此完备化下不变。换言之，可以在 $L[[z_1,\ldots,z_D]]$ 上算局部贡献，其中 $z=0$ 为原算术提升。下稿只用这个局部版本。

## 四　避免误读

固定点 $r$ 上的普通旗交可能是正维甚至奇异。用闭旗的个数替换 (6) 一般会错。上述论证也没有声称整变形环与 Hecke 环同构。所需的只有 [BHKT Th.5.14](https://arxiv.org/pdf/1609.03491) 对不加条件的环，以及忘掉算术后 (2) 的相对光滑性。
