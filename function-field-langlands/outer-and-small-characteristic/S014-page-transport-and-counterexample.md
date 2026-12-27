# S014　纯内页的真实搬运与特征二非自由轨道实例

这里给出 (42) 的一个可直接检验的后果。后半构造真实尖表示，其局全核轨道大小为二、稳定子亦为阶二。对同一份全丛严格标记，不同的普通不可约上稳定子迹分别为 \(+1\) 与 \(-1\)。因而稳定子平均不能改为只对全丛维数除一个常数。无需假设任何一般群 Arthur 公式。

## 一　普通页的搬运公式

用 [S008](S008-central-cancellation.md) 的记号。给 \(a\in A_H=A_D\)，取一份全层 \(D\) 点 \(\mathfrak d_a\) 在此页。因 \(A_Q=0\)，\(q_D(\mathfrak d_a)\) 由一个阿代尔点代表。选 \(g_a\in B(\mathbb A)\) 使
\[
             q_B(g_a)=q_D(\mathfrak d_a)^{-1}
                       \quad\bmod Q(F).
\]
则对每一 \(\nu\in Y\)，
\[
              \nu(q_Bg_a)=\langle a,\kappa_\nu\rangle,
       \qquad
              m_{a,[\alpha]}(f)=m_{0,[\alpha]}(f^{g_a}),           \tag{70}
\]
其中 \(f^g(x)=f(g^{-1}xg)\)，重数分布指普通各项乘右迹后的和。

确按 (36)，\(\nu(q_D\mathfrak d_a)=\theta_{\delta_\nu}(\mathfrak d_a)=\langle a,\kappa_\nu\rangle^{-1}\)。又 (41) 给
\[
    R_\delta(f^g)=R_B(g)R_\delta(f)R_B(g)^{-1},\quad
    T_\nu(f^g)=\nu(q_Bg)^{-1}T_\nu(f).
\]
这里内共轭保 Haar，迹轮换用 S007 的有限秩。代入 (42) 即得 (70)。

在真实函数模型中也可看到该同构。在 \(B\times D\) 的全层空间先由 \((g_a,\mathfrak d_a)\) 右平移，经 \(D_0\) 下降到 \(J\)，再限制到 (23) 的中性纤维。它将支于 \(a\) 页的函数搬回中性页。该操作与通过 \(\operatorname{Ad}(g_a)\) 的 \(H\) 右作用相容。在 \(V_J[\beta]\) 的 (38) 模型中它就是 \(R_B(g_a)\theta_\delta(\mathfrak d_a)\)，保每个严格块，又因 \(\nu(q_Bg_a)=1\) 对 \(\nu\in X_\beta\) 成立，沿 (32) 下降到严格 \(V_H[\alpha]\)。对于 \(\nu\in Y\) 则按 (70) 改变页字等型。因此 (70) 的纯内页搬运在严格分块内已实现，未假设一般阿代尔伴随元保该块。

## 二　特征二的域及群

取
\[
   F=\mathbf F_2(t),\qquad u^2+u=\frac1{t^2+t+1},\qquad
                           L=\mathbf F_4(t,u).
\]
令 \(\epsilon,\eta\) 分别为常数二次和上式几何二次字，按 \(\mathbf F_2\) 值加法记。后者在二次素点有单极，故为非平凡 Artin–Schreier 扩张，且只在该处野分歧；常数字在该处局部为零。于是 \(\Gamma=\operatorname{Gal}(L/F)=\mathbf F_2^2\)，**每个**分解群循环。若要增大野导子，可将分母改为任意正奇数次幂；同一结论仍成立。

取
\[
  B=\mathrm{GL}_2\times\mathrm{GL}_2,\quad
  Q=\mathbf G_m^2,\quad q_B=(\det,\det),\qquad
  \lambda_1=(\epsilon,\eta),\quad
  \lambda_2=(\eta,\epsilon+\eta).
\]
将字用 \(a\mapsto(-1)^a\) 视为 \(\widehat Q\) 的类。记 \(W=\langle\lambda_1,\lambda_2\rangle\)。对任一非幺 \(g\in\Gamma\)，两个向量 \(\lambda_1(g),\lambda_2(g)\) 在 \(\mathbf F_2^2\) 成基，分别检查 \((1,0),(0,1),(1,1)\) 即可。故每个非零地方分解群上的限制生成全部二次字对。

应用 S009 引理 9.1 只取这两份字，**不作** §二 的全域饱和。得到
\[
    1\longrightarrow N^2\longrightarrow R\xrightarrow{r}Q\to1,
       \qquad N=\operatorname{Res}_{L/F}\mathbf G_m/\mathbf G_m,
        \qquad H=B\times_Q R .
\]
由 (44)，全域核为 \(W\)，地方核皆是各自分解群上全部二次字对。按 (47) 证明中同样的正合列，
\[
       \mathcal K_H=\mathcal K_R=
       \operatorname{Hom}(\Gamma,\mathbf F_2^2)/W
            \simeq\mathbf F_2^2,\qquad |A_H|=4.                    \tag{71}
\]
确任一局部在给定张成内的字对，在 \(\Gamma_L\) 上由 Chebotarev 平凡，反向由逐非幺元的成基。且 \(\mathcal K_N=0\)，没有额外项。

这个 \(H\) 为准裂连通约化群，导群 \(\mathrm{SL}_2^2\)，中心
\(D_0\times_QR\simeq D_0\times N^2\)
连通，其中 \(D_0=\mathbf G_m^2\) 经平方映到 \(Q\)，故引理 9.1 末项可用。其中央导交为非光滑 \(\mu_2^2\)。本例图的非平凡作用在中心环面，导根系分裂。

## 三　一个真实尖点严格块

另取一份与 \(\epsilon,\eta\) 独立的二次字 \(\tau\)，例如 \(z^2+z=t\) 所给的字，因无穷处的单极而独立。由 [N003](N003-wild-matrix-probes.md)，取两个二维有限像不可约参数 \(\beta_1,\beta_2\)，自扭群分别恰为 \(\langle\epsilon\rangle,\langle\tau\rangle\)。其标准线性对应给 \(\mathrm{GL}_2\) 的尖表示 \(\Pi_i\)。采用 [L. Lafforgue 的函数域对应](https://www.laurentlafforgue.org/math/fulltext.pdf) 及 [Jacquet–Langlands 的 \(\mathrm{GL}_2\) 重数一](https://link.springer.com/book/10.1007/BFb0058988)。各标记在任意 \(\ell\ne2\) 的实际严格块唯一，因几乎处处迹已由 Chebotarev 和半单性唯一确定线性参数。选足小的自由中央格 \(\Xi_0\) 使中央字平凡，并同 S010 选择 \(H\) 的次数格。令
\[
       \beta_B=(\beta_1,\beta_2),\quad
       \alpha=\widehat j\beta_B,\qquad
       \nu=(\epsilon,0).
\]
\(\nu\) 不在 \(W\)，因为 \(W\) 的三个非零元素在每个非幺 \(g\) 上均非零，\(\nu\) 则有核。S010 的 \(B\times R\) 证明在不饱和时仍原样给
\[
   X_B=\langle(\epsilon,0),(0,\tau)\rangle,\qquad
   X_\beta=X_B\cap W=1,\qquad
   Y=X_B\cap\operatorname{Hom}(\Gamma,\mathbf F_2^2)
                                  =\langle\nu\rangle.              \tag{72}
\]
确 \(B\times R\) 的标记为 \((\beta_B,1)\)。投到 \(R\) 的字全域为零即落在 \(W\)，逐地为零即来自 (71) 分子。因此 (32) 给出真正的光滑表示同构
\[
          V_{H,\mathrm{cusp}}[\alpha]=
             (\Pi_1\otimes\Pi_2)|_{H(\mathbb A)}
                \quad\text{按 }j:H\to B\text{ 拉回}.
\]
\(\mathcal K_H\) 轨道有两份标记，稳定子由 \(\kappa_\nu\) 生成，作用是上面的 \(M_\nu^B\)，由 (33) 或 (40) 直接得到。

## 四　两种相反的真实稳定子迹

右边限制无重。逐处若分解群为一，\(jH(F_v)=B(F_v)\)；否则令 \(\epsilon_v'\) 为该分解群唯一非平凡字，(45) 给
\[
 jH(F_v)=
      \ker(\epsilon_v'\circ\det)
          \ \times\ \ker(\epsilon_v'\circ\det).
\]
每个因子均为指数二正规子群。任一局部不可约到它的限制半单无重。确 Clifford 理论给半单性，交换代数在与非幺陪集共轭下的两个特征空间分别是恒等交织和二次自扭交织，各至多一维，故不可能有重数二。几乎处处该像含 \(B(\mathcal O_v)\)，且可取 \(H(\mathcal O_v)\) 映满它的球层子群 \(B(\mathcal O_v)\)。故原球向量落在唯一一个限制组成中。光滑受限张积恰为在有限多个位置改变这些组成的直和，各张量互异而无重。

在右端 \(M_\nu^B\) 是一个对合。取 \(g\in B(\mathbb A)\) 使 \(\nu(q_Bg)=-1\)，则 \(R_B(g)\) 交换它的两个特征空间。故两空间均非零，且由无重性，可各取一份不可约 \(\pi_+,\pi_-\)。在同一个严格 \(\alpha\) 上，
\[
 \begin{array}{c|ccc}
   &m^{\rm full}_{\alpha}&
       \operatorname{tr}(U_{\kappa_\nu}\mid\mathscr H_\alpha(\pi))&
       m_{0,[\alpha]}\\ \hline
       \pi_+&1& 1&1\\
       \pi_-&1&-1&0
 \end{array}
\]
恰由 (17) 或 (42) 得到。对任一 \(\langle a,\kappa_\nu\rangle=-1\) 的页，最后两项普通重数交换。两个 \(\pi_\pm\) 都是真实全丛上的尖点组成。这里只说指定轨道的普通重数，未排除 \(\pi_-\) 在另一轨道上出现。

本例同时显示严格轨道非自由、单个严格块不能直接落在普通页、稳定子两种迹都实际出现。这里的证据来自严格算子及自守表示的限制，纯有限群的轨长计算本身给不出最后一张表。
