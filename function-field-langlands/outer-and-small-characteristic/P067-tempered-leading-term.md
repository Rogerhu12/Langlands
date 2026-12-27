# P067　分裂群任意温表示的普通 Whittaker 主项

设 \(G/k\) 分裂、中心为环面，底特征及剩余域任意。沿 [P063](P063-twisted-supercuspidal-leading-term.md) 的普通测试
\[
          f_m(x)\,dx=(X\mapsto z(\varpi^m X))_*(F(X)dX),
                    \qquad F\in C_c^\infty(\mathfrak g(k)).
\]
令 \(I=i_{P^-}^G\sigma\) 如 [P066](P066-induction-frequency-averages.md)，\(\sigma\) 幺正平方可积模中心，允许 \(P=G\)。\(T_0\) 为任一有界自交织。记
\[
      d=\#\Phi_G^+,\quad d_M=\#\Phi_M^+,\quad d_U=d-d_M,\qquad
            c_G=q^{-d}|(G/B^-)(\mathbf F_q)|.
\]
各简单坐标取导子 \(\mathcal O\) 的同一非平凡字，给 \(\Psi\)。记 \(B_{\mathbf1}\) 为 \(T_0\) 在 \(I_{N,\Psi}\) 上的作用。

**定理。** 有
\[
 \boxed{\displaystyle
        \lim_{m\to\infty}q^{-md}\operatorname{tr}(T_0 I(f_m))
            =\operatorname{tr}(B_{\mathbf1})\,
                  c_G\int_K\int_{\mathfrak b^-(k)}
                          F(\operatorname{Ad}(h)X)\,dX\,dh .}       \tag{67.1}
\]
特别作用到每个普通温组成的一个副本的正交投影，得到逐不可约的公式，系数正是其 Whittaker 维数。这里用温表示为平方可积模中心的幺正规一归诱之组成，按实际群的温分类，如原 R172–174 中使用。下面直接证明式 (67.1)，不涉及模型唯一性或特征标展开。

## 1　有限层的迹与母群积分

对 \(F\) 先按 \(\operatorname{Ad}(K)\) 平均，不改右边，也不改左边充分大 \(m\) 的迹。确坐标乘法的一阶项为 Lie 加法，共轭在伸缩坐标上偏离线性作用为统一 \(O(\varpi^m)\)，各 Haar 因子对大 \(m\) 常值，故可用局部常值性。现在令 \(F\) 已经平均。取固定 \(b\ge0\) 充分大，使 \(F\) 在 \(\mathfrak p^b\mathfrak g(\mathcal O)\) 下平移不变，\(f_m\) 在 \(K_s,\ s=m+b\) 下双边不变并且 \(K\) 共轭不变。

令 \(j_s:\sigma^{K_s^M}\to I^{K_s}\) 为 \(P^-K_s\) 支撑的等距嵌入。在 P066 的开胞腔模型中
\[
          j_s w=\operatorname{vol}(U\cap K_s)^{-1/2}
                                  \mathbf1_{U\cap K_s}\otimes w .
\]
这是由 \(P^-K_s=P^-(U\cap K_s)\) 直接得到，且 \(j_s\) 与 \(K_M=M\cap K\) 等变。各 \(K\) 搬运的像按有限旗集正交直和分解整个 \(I^{K_s}\)。由 \(K\) 共轭不变性，
\[
    \operatorname{tr}(T_0 I(f_m))
      =c_{G,P} q^{s d_U}
         \operatorname{tr}_{\sigma^{K_s^M}}(j_s^* T_0 I(f_m)j_s),
       \qquad c_{G,P}=q^{-d_U}|(G/P^-)(\mathbf F_q)|.
\]
平滑旗簇的整坐标每增加一层贡献 \(q^{d_U}\)。\(c_{G,P}c_M=c_G\)。

取 \(\sigma\) 的光滑单位向量 \(w\)。按母群的模中心 Schur 正交，右边的内迹等于
\[
        d_\sigma\int_{M/Z_M}
                \langle T_0 I(f_m)j_s w_g,j_s w_g\rangle\,dg,
                    \qquad w_g=e_{K_s^M}\sigma(g)w.
\]
外层 Cartan 分解中可吸收左 \(K_M\) 因子。按
\(\lambda_i=s+\nu_i,\ i\in\Delta_M\)
求和。每个偏移在乘 \(q^{-md}c_{G,P}q^{s d_U}\) 后，绝对值由 [P064 式 (64.4)](P064-square-integrable-estimates.md) 控制为可和的指数尾，因 \(T_0\) 有界且 \(\|f_m\|_1\) 有界。若 \(M\) 为环面，此和只有一项。

## 2　移动到幺根平均

固定 \(\nu\)，令 \(a_s\in T(k)\) 所有简单根值为 \(\varpi^s\)，\(a_\nu\) 的母简单根值为 \(\varpi^{\nu_i}\)，其它简单根值为一。母群 Cartan 代表可取 \(a_s a_\nu\)。写 \(g=a_s a_\nu h,\ h\in K_M\)，\(w'=\sigma(a_\nu h)w\)。记
\[
      V_s=a_s^{-1}(K_s\cap N)a_s,\quad
      V_s^M=V_s\cap M,\quad V_s^U=V_s\cap U,\qquad
      v=\mathbf1_{U(\mathcal O)}\otimes w'.
\]
则对充分大的 \(s\) 有
\[
                  I(a_s^{-1})j_s w_g
                       =\operatorname{vol}(V_s^U)^{1/2}\, e_{V_s}v .
                                                                   \tag{67.2}
\]
确左边为体积归一的 \(V_s^U\) 指标乘
\(e_{a_s^{-1}K_s^M a_s}w'\)。由 Iwahori 分解，后者是
\(e_{V_s^M}w'\)，因相反 Borel 的缩小部分已固定 \(w'\)。右边先取 \(V_s^U\) 平均，原体积一的 \(U(\mathcal O)\) 包含于其中，给
\(\operatorname{vol}(V_s^U)^{-1}\mathbf1_{V_s^U}\otimes w'\)。
再取 \(V_s^M\) 平均，该群正规化 \(V_s^U\)，故即所求。这里 \(w'\) 随 \(h\) 只取有限多值。

代回被积迹，把 \(x=z(\varpi^m X)\) 搬成 \(a_s^{-1}x a_s\)。其正根部分 \(z_s\) 高度 \(l\) 坐标为
\(\varpi^{-(l-1)s-b} X_\alpha\)。
若 \(F\) 支撑未在整格内，P066 §2 对 \(z_s\) 的界取 \(b\) 再加固定分母即可，不改变 \(s=m+b\) 的定义。相反 Borel 部分在极限中可删。确
\(e_{V_s}v=e_{a_s^{-1}K_s a_s}v\)，
因 \(a_s^{-1}(K_s\cap B^-)a_s\) 最终固定 \(v\)。而搬后的相反 Borel 部分正规化 \(a_s^{-1}K_s a_s\) 且最终固定 \(v\)，由正负根、环面顺序可先作用此因子，得断言。

由 P066 (66.2) 将此项乘 \(\operatorname{vol}(V_s)\) 后取极限。若某个非简单正根的 \(X_\alpha\notin\mathfrak p^b\)，其极限为零；其余给
\[
     \int_{\mathcal O^\Delta}\psi\left(\varpi^{-b}
                        \sum_i\xi_i X_{\alpha_i}\right)
       H_{\sigma,\xi_M}\left(B_\xi[w'],[w']\right)\,d\xi .          \tag{67.3}
\]
确 \(q_\xi(v)=[w']\) 对这些频率成立。逐 \(X,h\) 取极限后可积分，因为
\(\operatorname{vol}(V_s)\|e_{V_s}v\|^2
 \le\int_N |c_{v,v}(n)|dn\)
一致有界。外部 Cartan 项各因子按 (67.2) 简化为
\[
 q^{-md}c_{G,P}q^{s d_U}
     c_M q^{\sum_{\alpha\in\Phi_M^+}\alpha(\lambda)}
                \frac{\operatorname{vol}(V_s^U)}{\operatorname{vol}(V_s)}
      = c_G q^{bd}\delta_{B_M}(a_\nu)^{-1}.
\]
另保留母群形式度 \(d_\sigma\)。

## 3　频率积分的精确常数

对所有 \(\xi_i\ne0\)，选 \(t_\xi\) 如 P066 §1。由 §1 的搬运说明，(67.3) 中去掉加法字的因子，乘 \(\delta_{B_M}(a_\nu)^{-1}\) 后等于
\[
   \delta_{B_M}(t_\xi a_\nu)^{-1}
      H_{\sigma,\mathbf1}\left(
            B_{\mathbf1}[\sigma(t_\xi a_\nu h)w],
                         [\sigma(t_\xi a_\nu h)w]\right).
\]
确在 \(N_M\) 上按 \(t_\xi\) 共轭，积分体积乘 \(\delta_{B_M}(t_\xi)\)。不在 \(\Delta_M\) 内的简单坐标只产生母中央标量，单位化后相消。将此式对 \(h\in K_M\) 积分并对 \(\nu\) 求和，正好是
\[
             \int_{N_M\backslash M/Z_M}
                     H_{\sigma,\mathbf1}
                       (B_{\mathbf1}[\sigma(g)w],[\sigma(g)w])\,d\dot g .
\]
确 \(t_\xi a_\nu\) 在 \(M/Z_M\) 环面上遍历全部赋值，每个单位部分可吸收入 \(h\)。由 [P065 式 (65.1)](P065-square-integrable-Whittaker.md)，再乘 \(d_\sigma\) 后是 \(\operatorname{tr}(B_{\mathbf1})\)。绝对积分和求和可交换，因为 \(H\) 正定，取 \(B_{\mathbf1}\) 的算子范数后，由同一式对恒等算子给统一有限界。

余下的 \(\mathcal O^\Delta\) 频率积分给
\(\mathbf1_{X_{\alpha_i}\in\mathfrak p^b\ \forall i}\)，
结合非简单坐标条件，正好要求全部正根坐标落在 \(\mathfrak p^b\)。对 \(F\) 的这些坐标积分只留下 \(q^{-bd}\) 倍全零的值，抵消 §2 中的 \(q^{bd}\)。恢复开头的 \(K\) 平均，即得 (67.1)。

## 4　核验

* \(G\) 为环面时 \(d=0,c_G=1\)，幺邻域上光滑字取一，直接给公式。
* \(F=\mathbf1_{\mathfrak g(\mathcal O)}\) 时，(67.1) 给每个普通温组成
\[
             \dim\pi^{K_m}
                    = q^{md}\bigl(c_G\dim\operatorname{Wh}(\pi)+o(1)\bigr).
\]
若取完整的幺正主系，不先分解，则深度足大时各球旗陪集贡献一，维数恰为 \(c_G q^{md}\)。秩一 \(A_1\) 为 \((q+1)q^{m-1}\)。不可约或可约均与上式相合。
* 对 \(P=G\)，P066 用的是平方可积表示本身，(64.4)–(65.1) 提供超尖情形以外真正需要的收敛性，原 P063 普通结论因此扩至平方可积。
* 证明不要求归诱的 \(R\) 群无乘子，亦不要求先有参数包标号。若 \(T_0\) 投到无泛组成，其主项为零；没有断言其全部有限层维数为零。

