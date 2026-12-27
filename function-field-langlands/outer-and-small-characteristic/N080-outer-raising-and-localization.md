# N080　外型的合格升元和逐标记的 Weyl 定位

本条计算 [N079 (79.4)](N079-outer-stable-Euler-index.md) 的特征零值。用原 R66–68 的权多项式和扇、R70 的吸引定位、R73 的扭 Weyl 恒等式。这些步骤是对特征零代数群作用的计算。以下核对所用群、局部系统、实次数和行列式，给出带图情形。按前文在指定的粗中心扇中工作，辅助点在图域分裂，旧点及全域不假定分裂。

## 一　扇展开的输入

用 [N078 (78.1)–(78.4)](N078-outer-Frobenius-normal-form.md) 的 \(G=J_b,\mathcal D,B,E,Y_0\)。对应每个有序标记，辅助处以 \(\widehat U_i\) 表在 \(N_i+U_i\) 上保留母旗和完整细化旗的空间，\(\widehat W_i\) 为开轨部分。不固定有序标记时取它们的并。记
\[
 X_0=Y_0\times\prod_i\widehat W_i,\qquad
 f=g-\sum_i p_i:X_0\longrightarrow E^\vee,\qquad
 \mathscr D=\mathscr D_{\rm old}\boxtimes_i\mathscr D_i .
\]
旧系数在等变光滑射影源上展开，允许有限甲板投射。均以同一全域群取商。分裂辅助处的光滑性可按 R71 §一 由
\([\mathfrak h_i,N_i+u_i]+U_i=V_i\)
推得。确在 \(N_i\) 时由 (78.2)，全片由反向 \(B\) 收缩。沿开轨，\(\widehat W_i\to \{u_i:N_i+u_i\in\mathcal O_i\}\) 光滑，因为在拉回以前是齐性底上的等变光滑旗族。故 \(f\) 为浸没。

在 \(G^\circ\) 的极大环面取扇，按所有权、作用分量和标记位置作无反折细分。令
\[
 \theta(\lambda)=\sum_i(h_i,\lambda),\quad
 G_\lambda=Z_G(\lambda),\quad E_\lambda=E^\lambda,\quad
 Z_\lambda=(X_0^\lambda)_{\nu(\lambda)\ge0}.
\]
\(\nu\) 是完整旗的扰动，逐旗分支读取。由 [N076 (76.3)](N076-integral-parameter-index.md)，每项 \((h_i,\lambda)\) 都相同。又 \(G\to C_L(s_i)\) 的像交换各 \(h_i\)，因辅助点的根禁集，故这个线性式在全群共轭下不变。R51 §四 的开轨判据在每处仍在分裂群上应用。先在每个极端射线上定小扰动，余标只需跑 \(\ker\theta\) 的扇，正如 R68 §一。在此每个 \((h_i,\lambda)=0\)，吸引极限不丢开条件。有限成分不增加余标。

用 \([Z,\mathscr V:H]_t\) 表 R66 的商权多项式，即对 \(H/H^\circ\) 平均带代表 \(s\) 的紧支权多项式除以 \(P_{{\rm Ad}s}(H^\circ;t)\)，仿射直线给 \(t\)。\(\partial(a)\) 取标量函数的零层减一层。R67–68、R71 给
\[
 [f^{-1}(0)^{\rm st},\mathscr D:G]_t
  =\sum_{[\sigma]}(-1)^{\dim\sigma}
    \sum_{[e]\in E_\lambda/G_\lambda}
       [\partial(f_e) Z_\lambda,t^{k_\lambda}\mathscr D:(G_\lambda)_e]_t,
 \qquad f_e=\langle e,f\rangle ,                                      \tag{80.1}
\]
\[
 k_\lambda=\dim(TX_0)_{\lambda>0}-\dim(E^\vee)_{\lambda>0}
                    -\dim\operatorname{Lie}R_uP_G(\lambda)-\dim E_\lambda .
\]
外求和按共轭取扇的相对开锥，\(\lambda\) 取其内部整数点。此处 \(E_\lambda=\operatorname{Lie}(C_{\mathcal D}(\lambda)^\circ)_{2,B}\)，作用的单位部是该群的 \(B\) 中央化群，故分级轨仍有限。最后一项移位来自在 \(Z_\lambda\times E_\lambda\) 上沿 \(e\) 取零层减一层。\(f\ne0\) 时两层为同秩仿射丛而抵消，\(f=0\) 时只有零层给 \(t^{\dim E_\lambda}\)。该步没有把总函数的差逐变量相乘。

## 二　所有辅助点同时排除不合格升元

在 \(C_{\mathcal D}(\lambda)^\circ\) 中取与 \(B\) 兼容的三元组 \((e,h_e,f_e^{\rm low})\)，设
\[
          \mu=B-h_e,\qquad d_i=\mu-\delta_i=h_i-h_{D,i}-h_e .
\]
零升元取零三元组。此处 \(\mu\) 是 \(G^\circ\) 中的有理余标，交换 \(\lambda,e\)。令 \(K_i'=Z_{K_i}(u_i^0)^\circ\)。全域三元组与地方 Deligne 三元组通勤，两者均在 \(\mathfrak k_i'\) 中。确其升降元在 \(s_i\) 上的权为 \(Q_i^{\pm1}\)，各根由无新共振条件原已在 \(t_i\) 上有同一权，故在 \(u_i^0\) 上平凡，并由括号得到中性元。于是 \(\delta_i\) 正交于两中性元，\(d_i\) 交换两三元组。由 \(h_i=d_i+h_e+h_{D,i}\) 及 \((h_i,\delta_i)=0\)，
\[
              (h_i,\mu)=(h_i,d_i)=\|d_i\|^2 .                       \tag{80.2}
\]
由 (76.3) 作用于 \(\mu\)，这些数同时为零或同时严格正。全图伴随迹在实余标上给正定型，允许图交换简单因子。

若严格正，每份 \(\widehat W_i\) 均无 \(\mu\) 固定点。否则其向量在开轨且同时有两个相反方向的极限，开轨判据给 \((h_i,\mu)=0\)。清分母后可在 \(Z_\lambda\) 的每一辅助因子独立作用一份 \(\mu\) 环面，它保持 \(f_e\)，因为 \(e\) 不动且 \(p_i\) 等变。它亦保持旗选择、切向维数和系数。每个 \((G_\lambda)_e\) 的分量可在三元组中央化群中取有限阶代表，因 \({\rm Ad}(h_e)\) 收缩的核为连通幺群，此收缩在附加的有限换框分量上亦定义。所取代表与全部这些环面交换。由 R66 (66.5)，分子的零阶至少是辅助点数，分母零阶至多 \({\rm rk}\,G^\circ\)。故这些项逐锥、逐分量在一正则且为零。

唯一需保留的条件为
\[
 \boxed{\quad B=h_e+\mu,\qquad h_i=h_{D,i}+h_e,\qquad
                 \mu=\delta_i\in\operatorname{Lie}Z(K_i')_{\mathbf R}
                       \quad(\forall i).\quad}                        \tag{80.3}
\]
任两份合格三元组的中性元在同一局部框均等于 \(h_i-h_{D,i}\)，故全域相同。每处 \(C_L(s_i)\) 连通，且其根在 \(K_i'\) 中，故 \(\mu\) 在 \(G\) 的全部分量作用下不动，也在 \(E\) 上作用平凡。这里通勤可在 \(\kappa\) 的像内检查，再由有限中央核和环面连通性返回。于是
\[
 J=G_e=J_{(\tau,\phi_e,\mu)},\qquad
 0\longrightarrow\mathfrak j\longrightarrow\mathfrak g
                     \xrightarrow{[-,e]} E\longrightarrow0 .          \tag{80.4}
\]
确在 \(C_\mathcal D(\mu)^\circ\) 内按 \(h_e\) 取零、二权就是 \(\mathfrak g,E\)。逐个三元组表示给满射。全群中固定 \(e\) 者已固定 \(h_e\)，故固定降元。\(J\) 约化，合格 \(e\) 在 \(E\) 中为唯一开轨。对 \(J\) 余标 \(\lambda\)，各 \((h_i,\lambda)=0\)，可用完整余标空间。把 (80.4) 代入 (80.1)，按原 R68 §三 同时重排 \((\lambda,e)\)，所余在一的值为
\[
 \left.t^{-\dim E}\sum_{[\sigma]_J}(-1)^{\dim\sigma}
     [\partial(f_e)Z_\lambda,\ t^{\dim(TX_0)_{\lambda>0}}\mathscr D:
                   P_J(\lambda)]_t\right|_{t=1},                       \tag{80.5}
\]
这里先求和再取值。没有合格轨时为零。

## 三　定位与不可见标记

令 \(T\subset J^\circ\) 为极大环面，\(\mathfrak t=X_*(T)_{\mathbf R}\)，\(\widetilde W=N_J(T)/T\)。对 \(\omega\in\widetilde W\) 取有限阶代表 \(s\)，写
\[
 A=A_\omega=(T^\omega)^\circ,\qquad
 \mathfrak a=\mathfrak t^\omega,\qquad
 \varepsilon_0(\omega)=(-1)^{\#\{\alpha\in\Phi_J^+:\omega\alpha<0\}} .
\]
在 (80.5) 中先用 R73 (73.1) 展开 \(Z_J(\lambda)^\circ\) 的权多项式分母。把保持正室的分量代表乘上这个连通群的 Weyl 元，分子在取 \(A\) 不动以前不变，因为连通群对原等变紧支上同调作用平凡。于是如 R73 §二，求和变为除以 \(|\widetilde W|\) 对每个 \(\omega\) 及 \(\mathfrak a\) 的全部锥求和，分母为 \(t^{|\Phi_J^+|}\det(t-\omega\mid\mathfrak t)\)。此处保正室的外分量元给正号。\(A\) 含 \(\mu\) 的环面并与 \(s\) 通勤，无需它在 \(Z_J(\lambda,s)\) 中极大。

为了在分子中使用 R70 (70.4)，把各 \(\widehat W_i\) 扩为 \(\widehat U_i\)，系数由 \(j_{i,!}\) 延拓。取 \(\lambda\) 不动且旗扰动非负的部分。所得光滑空间真于其仿射坐标，\(-B\) 在仿射坐标上正权，\(f_e\) 齐次。消没支撑必满足
\[
               [e,p]=0,\qquad [e_v,u_v]=0\quad(\text{全部 }v).         \tag{80.6}
\]
一次项及旧点光滑源的论证同 N079 §五。确 \(\lambda\) 固定 \(e\)，故不变泛函在不动切空间上为零就处处为零。对 \(j_{i,!}\) 的边界用如下检验。轨切和片切之和满，取 \(\lambda\) 不动仍满。若 \(\langle e_i,-\rangle\) 在
\[
            ([\mathfrak h_i,N_i+u_i]\cap U_i)^\lambda
\]
上非零，就可选固定群 Lie 元作代表，局部减去补足片的轨方向，使附近的基本向量场组合与片处处相切。系数由可逆子式解出，故解析。沿其局部流同时搬旗，开轨及其延拓系数都等变，函数导数非零给解析乘积，消没循环为零。故在消没支撑上该泛函杀掉整个交，可延成杀掉轨切的 \(\xi\)，按 N079 §五 的最高权论证得 (80.6)。

由 (80.6)，所有非零仿射坐标的 \(h_e\) 权非负，其 \(B\) 权严格负，故 \(\mu\) 权严格负。对每个 \(\omega\) 一次性取
\(\beta=-\mu+\epsilon b'\in\mathfrak a\)，在保留严格符号下作一般有理扰动并清分母。全部消没支撑被吸引到 \(A\) 不动。旗的极限由真性给出，辅助开条件与极限的开条件等价，因为 \((h_i,\beta)=0\)。应用 R70 后，只在 \(\lambda\) 上为零的切权再按 \(\beta\) 读正负。记这一顺序为 \(\gamma=\lambda+0^+\beta\)。分子中得到 \(X_0^A\) 及权
\(t^{\dim(TX_0)_{\gamma>0}}\)，并保留 \(\nu(\lambda)\ge0\)。没有先把切空间取 \(s\) 不动。

再看 \(A\) 在第 \(i\) 个标记的抛物上至母的投影。母开轨连通稳定子为 \(S_i\) 的共轭。实际使用的 SG68 选择包括 \(R_i=S_i\) 和 \(R_i=(S_i^{s_i'})^\circ\)，其中 \(s_i'\) 保持局部三元组中央化群单位部的一对 Borel 和极大环面。后一种在稳定正室内平均一条内点余标就得到该群正则余标，故 \(C_{J_i^\circ}(R_i)=S_i\)。在向低秩传递时小母不变。若采用更广的 \(R_i\)，这里至少要求同一中央化性质。

在母开轨的帧下，\(A\) 的余标投影落在 \(X_*(S_i)\)。换帧只差有限分量作用，故给 \(\mathfrak s_i/\mathfrak r_i\) 的局部系统上平坦截面。它与 \(s\) 相容。若投影不落在 \(R_i\)，某条截面非零，给一条等变平凡线。因此
\(\lambda_{-1}((\mathfrak s_i/\mathfrak r_i)^\vee)=0\)
为该层上的虚局部系统，整份权多项式消失。其余称为可见标记。对它们，母细化旗的切权全为零，搬运在同调平凡，留下因子
\(\prod_i\sum_{w\in W(H_{M_i})}t^{\ell(w)}\)。
这一步保留整个因子直至消去极点。

## 四　取常数项

在可见的 \(X_0^A\) 上忘去细化旗，按不动连通分量、切权和标记分支取 \(s\) 稳定的 \(C\)。令
\[
 b_{\omega,C}={\rm Tr}_c(s,\partial(f_e)C,\mathscr D),\qquad
 \ell_C=\sum_i\nu_i|_{\mathfrak a},\qquad
 D_C=\text{下式的全部非零 }A\text{ 权表}
\]
\[
 P_b\ \oplus\ \bigoplus_{v\ {\rm 旧}}TZ_v'\
       \oplus\ \bigoplus_i\big(U_i\oplus T\mathcal B_{J_i'}\big).      \tag{80.7}
\]
最后一项为辅助开轨上的部分旗纤维切空间，所列直和按切向正合列取类即可。余标投影在各标记中经共轭读取。每一辅助处在实余标上的评价单射，故 \(\ell_C\) 可同时选一般。所需有限性按 N079 (79.2) 的证明把 \(b\) 改为 \((\tau,\phi_e,\mu)\)，再取有限正规化作用的不动环面。局部权来源于固定有限型射影源和分裂旗，向量部分仅重数会随闭轨变动。

在每条权直线上取 \(\alpha(\beta)>0\) 的代表，令 \(m(\pm\alpha)\) 是两个开射线上所有权的重数和。定义
\[
 \mathcal V(D_C;\ell_C,\beta)
  =\sum_{\substack{S\text{ 为 }\mathfrak a^*\text{ 的代表基}\\
               -\ell_C\in\sum_{\alpha\in S}\mathbf R_{>0}\alpha}}
                         \prod_{\alpha\in S}\big(m(\alpha)-m(-\alpha)\big).
\]
维数零时取一。由原 R74 (74.1)，实紧支 Euler 积分
\[
 \int_{\ell_C(\lambda)\ge0} t^{\#\{\zeta\in D_C:\zeta(\lambda+0^+\beta)>0\}}
                  d\chi_c^{\mathbf R}
\]
被 \((t-1)^{\dim\mathfrak a}\) 整除，除后在一即为 \(\mathcal V\)。先逐 \(C\) 消此极点，再对其它因子取值，母细化旗多项式此时抵消 (79.4) 外的旗分母。乘上 EP 规范化的闭轨值为
\[
 \boxed{\displaystyle
 \mathcal I_b=\frac{\prod_i(-1)^{r_i}}{|\widetilde W|}
     \sum_{\omega\in\widetilde W}
       \frac{\varepsilon_0(\omega)}{\det(1-\omega\mid\mathfrak t/\mathfrak a)}
           \sum_C b_{\omega,C}\,\mathcal V(D_C;\ell_C,\beta) .}        \tag{80.8}
\]
同一 \(\omega\) 的所有 \(C\) 使用同一 \(\beta\)。有限换框中央核在总张量上平凡。按 [N069 (69.2)–(69.3)](N069-fixed-abelian-frames.md)，可换用 [N056](N056-outer-elliptic-Levi-grouping.md) 的共同高覆盖计算，删掉当前母已规范化的全域连通中心。两者到同一商的扩充 Weyl 群映射的有限核各自抵消，不改 \(\mathfrak t/\mathfrak a\)。因 \(C_J(A)^\circ\) 保持权表和系数并在等变紧支上同调平凡，内和在其陪集上恒定。因此可用 N056 的有理 Levi 重组。若母无实际旗，需在取完旧点的局部系数后按 N054–055 检验消失。

式 (80.8) 已保留实次数项 \(\mu\ne0\) 及 \(\mu=0,\dim J>0\) 的全部项。将 \(b_{\omega,C}\) 与局部标准迹，以及 \(\mathcal V\) 与交织除子对应，是下一步独立的计算。

