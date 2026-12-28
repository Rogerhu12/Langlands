# N096　实际恒等项的有向系数与整钻石迹

合并 [N087](N087-integral-outer-words.md)–[N095](N095-old-graded-walls.md)，在原 T300–312 的任意系数位格上计算特征零实际读数。当前群及所经有理母满足 [S022](S022-conditional-multiplicity-theorem.md) 输入 A 的群结构条件。这里用到 S001、S003、N018 的实际增强，N073 的测试和原链的普通地方 Plancherel–Artin、实角及辅助分裂计算。若要配对旧处几何类，另需 N074、N083。暂不假设要证的实际重数等式。

## 一　球因子及局部位置

在 (94.4) 先取内部返回的特征空间，令合并母为 \(M\)，母件为 \(\Pi\)。令
\[
   V=V_M\ominus V_J,\quad r=\dim V,\quad O=O_V,\qquad
             d=-\mu,\quad\beta=d+0^+b .
\]
未加实扭的母有一份由内部实际资料推入的 Arthur 头 \(b_M\)。幺正内部扭并入此头。对 \(z\in V_{\mathbf C}\) 取次数 \(q^{\langle d+z,H_M\rangle/2}\)，球点参数受 \(\mu-z\) 的相应乘法。设
\[
  I_\rho=\{\gamma\in\Phi_L:
                     \gamma(\beta)>0,\ \gamma(\rho)<0\}.
\]
在 \(\rho\preceq\rho'\) 时倒根增加，新增根在 \(\rho\) 上为零。因 \(\beta,\rho\) 在 \(V\)，每个 \(I_\rho\) 对 \(L_M\) 根系的 Weyl 群及整个图稳定。相应根空间和是完整 \(L\)-母模。

按迭代归诱，外箭头不反转内部根，故对 \(\Pi\) 分别计算普通全域积分即可。在充分正的收敛域先逐处积分，例外集 \(\Sigma\) 外，由 [N058](N058-unramified-outer-scattering.md) 读取
\[
       \frac{\det(1-Q_v^{-1}\operatorname{Ad}(s_v)
                         \mid \mathfrak n_{\rho'/\rho})}
            {\det(1-\operatorname{Ad}(s_v)
                         \mid \mathfrak n_{\rho'/\rho})},\qquad
          \mathfrak n_{\rho'/\rho}=\bigoplus_{\gamma\in I_{\rho'}\setminus I_\rho}
                                                \mathfrak l_\gamma .
\]
\(s_v\) 含真实图 Frobenius 及上述外扭。球组成可先在未歧主系上算，再用球线正合性限制。沿 \(V\) 把相同有向射线同时收集，曲线 \(L\) 函数给有理延拓及
\[
            \prod_{\alpha(\rho)=0,\ \alpha(\rho')<0}
                     \alpha(z)^{g_\alpha^\Sigma}u_\alpha(z),
                              \qquad u_\alpha\in O^\times ,       \tag{96.1}
\]
其中 \(g_\alpha^\Sigma\) 暂按相应非完整球比值的阶数定义。若至少有一份合格的可见辅助位置，(92.2) 排除母外增长方向的三种特殊根值，故 [N059](N059-duality-and-oriented-divisors.md) (59.2) 适用。若一个位置不满足此条件，下面在其消失判据以前只用实际阶数。由初室到各面的累计单位同时换基，球部分位移为 \(\sum_{\alpha(\rho)<0}g_\alpha^\Sigma\)。

旧处按 N095 (95.5)，在指定普通支上取
\(P_{v,w}(t)t^{\sum_{\alpha(\rho)<0} L_{v,w,\alpha}}\)，\(t\) 为 Hilbert 变量。全分裂辅助处记小母 \(B'_i=Z_{K_i}(R_i)\)，母普通值为 \(\eta_i\)。在一份合格位置 \(g_i\) 上定义
\[
    C_i=Z_{B'_i}(g_iV),\quad R'_i=Z(C_i)^\circ,\quad
    k_i=\dim(R'_i/R_i),\quad V_i=\{\rho\in V:g_i\rho\in X_*(R_i)_{\mathbf R}\}.
\]
这里 \(g_iV\subset X_*(R'_i)_{\mathbf R}\)，故 \(\operatorname{codim}_V V_i\le k_i\)。位置是否出现仍由
\[
              g_i d=d_i,\qquad \rho\in V_i,\quad x^{(i)}=g_i\rho       \tag{96.2}
\]
连同原有的有序中心轨条件判别。确从任一达到此式的位置，\(w_i^x g_i y_\rho^{-1}\) 固定 \(d_x\)，故在面母 Weyl 群中；反向按 (92.6) 及原 P6 的交母分解即得。实际性由 N089 (89.1)，局部位置自身不受图不动限制。

## 二　实际的共同分次

在每个辅助处用原 P4–P8 的齐次基。于普通页写 \(\theta_\gamma=\eta_i^\gamma\exp Z_\gamma\)，\(Z_\gamma\) 一次，纯 Weyl 搬运零次。记
\[
       m(x)=\mathbf1_{x=Q_i}-\mathbf1_{x=1},\qquad
                    d_{Q_i}(x)=m(x)+m(x^{-1}).
\]
值一处按差分生成元 \(Z_\gamma^{-1}(s_\gamma-1)\)，其它处按 \(Z_\gamma^{m(\eta_i^\gamma)}s_\gamma\)。这与局部完成角及归诱的母嵌入相容。普通交织在母端给新增根的 \(m(\eta_i^\gamma)\) 之和。双陪集齐次首项按完整归诱位置计次数，再扣去面内未经过的根。由 T308 与 T312 (312.1)，(92.5) 的实际格修正使两项相加后的位移为
\[
 \sum_{\substack{\gamma\in I_\rho\\g_i\gamma>0}}
            d_{Q_i}(\eta_i^\gamma)
       +n\,c_i(\rho),\qquad
 c_i(\rho)=\sum_{\gamma(\rho)>0}
                        \mathbf1_{(\eta_i^\gamma)^a=1}.           \tag{96.3}
\]
核对如下。在倒根中若 \(g_i\gamma<0\)，完整位置的移位少一份原来的 \(m(\eta_i^\gamma)\)，与母端位移相消。若 \(g_i\gamma>0\)，完整位置添一份 \(m(\eta_i^{-\gamma})\)，给第一项。用格中纯交织时分母本来就是 \(1-\theta_{-\gamma}\)，补齐面内外位置之差后只剩全部母外根的 \(D_{(a)}^n\)。每个 \(a\) 次单位根在特征零均为单根，故给第二项。这里取 T309 的全部外根格，外插点为 **\(n=0\)**。

这些度数在同一格上成立。球单位在 \(O\) 上；辅助点普通交织的累计单位在最内母中心，格算子的累计单位在小母中心；旧点按 N095 在实际母角的中心。各单位按从初室到该面的倒根集合取积，在对应作用上相互通勤。先在各母的通用投射上计算，再清分母传到有限阶，最后在自由格的分式域中比较。N093 已给整个箭头在原格正则，故分式格上的零次等式在原格成立。全体局部算子都用同一 \(V\) 的对数，不在不同地方独立取局部次数再相乘。

剩余中心 \(R'_i/R_i\) 给 \(k_i\) 个变量。原 P8 的 Koszul 计算在这里给
\[
           (1-t)^{k_i}P_i(t),\qquad
 P_i(1)=
   \begin{cases}
       0& k_i>0,\\
       d_{g_i}(\Pi_{x_i}\otimes\chi_{\mu,x_i})& k_i=0 .
   \end{cases}                                                    \tag{96.4}
\]
具体地，沿 \(R_i\) 的自由变量先求值，额外中心的幂零理想按幂过滤，分次张其 Koszul 解消，交错和为 \((1-t)^{k_i}\)，无需 \(V\) 至额外中心满射。若 \(k_i>0\)，相应 \(C_i\subsetneq B'_i\)。中性元与 \(g_i\beta\) 正交，因为原中性元在内部离散母的导代数中，\(\beta\) 在合并母的中心；故原 N2.1 的零配对使整个虚源限制为零，忘去额外中心后仍为零，给出第一行。此处**先作全部增强的虚和**。若 \(k_i=0\)，则 \(C_i=B'_i\)，伴随读数为 [N085 (85.2)](N085-outer-parameter-expansion.md) 的 \(d_{g_i}\)。

## 三　截到半空间和有限差分

合并全部位置为 \(\mathbf a\)。令 \(U=\bigcap_i V_i,\ k=\sum k_i,\ s=\dim U\)，则 \(k+s\ge r\)。置 \(l_{\mathbf a}(\rho)=l((g_i\rho)_i)\)。由 (96.2) 对应标记恰在 \(U\) 的线性图上，每个标记向下唯一限制。按原 SG84 的胞腔交错和，该位置给
\[
     \frac{(1-t)^k P_{\mathbf a}(t)}{(1-t)^r}
        \int_{\substack{\rho\in U\\l_{\mathbf a}(\rho)\ge0}}
           t^{\sum_{\alpha(\rho)<0}m_{\mathbf a,\alpha}
                                      +n\sum_i c_i(\rho)}
                    d\chi_c^{\mathbf R}.                          \tag{96.5}
\]
\(P_{\mathbf a}\) 含全部普通分子与初室位移。分母只有一份。\(m_{\mathbf a,\alpha}\) 取 (96.1)、(95.5)、(96.3) 同射线的次数和。各局部长度层只用于计算分次迹。由 N094 有限性，整个零次复形的同调在有限多个次数上非零，故求总迹可在 \(t=1\) 进行。

把指数写作有限个有理开半空间的指示函数之和。每份 \(t^{m\mathbf1_H}\) 展成 \(1+(t^m-1)\mathbf1_H\)。若所取法向不张成 \(U^*\)，沿公共核内有理直线积分，非空纤维为闭半线，紧支 Euler 数零。故积分至少消去 \(s\) 阶。由 \(k+s\ge r\)，每份位置本身在一正则。若 \(k>0\)，再由 (96.4) 消失。若 \(k=0\)，\(U=V\)，恰余 \(r\) 条独立形式，每份关于 \(n\) 的次数至多 \(r\)。取 \(n=0\)，此时 (96.2) 给可见位置，按 (59.4) 及辅助处的根计算，
\[
            m_{\mathbf a,\alpha}
                       =g_\alpha^\Sigma+\sum_{v\in\Sigma}
                         L_{v,\mathbf a,\alpha}
                       =\Delta_{\mathbf a,\alpha}.
\]
对一组基取 \(y_\alpha=-\alpha(\rho)>0\)，当 \(-l_{\mathbf a}\) 是基的严格正组合时，积分为 \((-1)^r\)，抵消分母符号；全负时为空，混号时按两组加权和积分得闭半线纤维而消失。所得系数正是 (85.4) 的 \(\mathcal V_{\mathbf a}\)，\(r=0\) 取空基。若一份母先因无同调删去而右边出现非零乘积，可取一般 \(\rho\) 使 \(l_{\mathbf a}(\rho)=1\)，在面母已经是所取 \(M\) 的位置特化。每个辅助处可选一份非零增强，闭点张量非零，与可缩性矛盾。\(r=0\) 直接用原点。故没有少计。

## 四　实际有权迹

取 \(h\) 为 T301 的共同可用起点，\(D_0\) 为绝对半单秩。乘一份固定 \(C\in\mathcal O\setminus\{0\}\)，清 N088 的层、旧字、固定 Laurent 因子和局部虚系数分母。令 \(T_n(e)\) 为 N090 (90.8) 上带相同整字及此倍数的交错迹，按需要保留严格剩余块。则
\[
     \mathcal T_{\rm aut}(e)=
       \sum_{a'=0}^{D_0}(-1)^{a'}\binom{h+a'-1}{a'}
                                \partial^{a'}T_h(e)
           \in\mathcal O[\mathscr D],\qquad
                 \partial T_j=T_{j+1}-T_j .                       \tag{96.6}
\]
这是在同一群环内的整数线性组合。每个钻石特征零值上等于 \(C\) 乘 \(n=0\) 的外插读数。可先把 \(h,\ldots,h+D_0\) 的有限同调支撑合并，对缺失点补零。一般字在坏位置由共同筛选因子消去；其余点由 (96.5) 的多项式证明。元组及辅助 Laurent 字减普通值的误差在有限同调上幂零，且与返回通勤。

更明确地，以 \(\mathcal B\) 表所合并的严格表，保留满足 (92.2)、(96.2) 及所有固定测试的标记，普通位置的数值同 (85.5) 记为 \(c_{\mathbf a}\)。设 \(d_{\mathbf a}\) 是各母测试 \(d_{\mathbf a,v}\) 的乘积，含外扭、球层和新增点。按 (94.4) 对母的实际迹延拓线性泛函。则
\[
 \boxed{\displaystyle
 C^{-1}\mathcal T_{{\rm aut},\zeta}(e)
   =\sum_{[M]_F}\frac1{|W_F(J,M)|}
      \sum_{\substack{[b_M],\,\mu\\
             [i_M(b_M\mu)]\in\mathcal B}}
            e_0(i_M(b_M\mu))\sum_{\mathbf a}
               c_{\mathbf a}\mathcal V_{\mathbf a}\,
                          T_{M,b_M}(d_{\mathbf a}).}               \tag{96.7}
\]
这里 \(b_M\mu\) 表加入实次数的头，\(\mu=-d\)。同一有理母关联类只按 (94.5) 计一次。若有几份模型以不同局部截面表示同一普通字，用 N091 的真实乘法认同。公式先就当前有限支撑并给出，允许将满足该批计算条件的整点添入作整份补零。与 (85.5) 相比，每份合格位置的外层系数已经相同。还须核对两表的联合支撑、严格标签和回到无钻石字时的归纳；此处没有因系数相同就令两个群环元素相等。
