# L415　有界纤维上带一次自扭的 Euler 算子

沿 L409–414。记号改用 \(h\) 表示**相对位置**，内荷写 \(h_J\)。令 \(K\) 为 \(E_6\) 或 \(E_7\) 单连，\(e=|Z(K)|,\ Z=Z(K)\)。本条亦适用于其后用到的实际母，只须 \(Z\subset K_M\)。固定有界完整头 \(\Phi\) 以及一份非平凡的 \(\nu:W_k\to Z\)，令
\[
  U=C_K(\Phi)^\circ\text{ 是环面},\qquad
  N=\pi_0 C_K(\Phi),\qquad
  S_\nu=\pi_0\{s\in K:[s,\Phi]\in\langle\nu\rangle\}.
\]
假定 \(S_\nu/N=\langle\nu\rangle\)，\(y=\nu^{-1}\)，\(\chi=\chi_y\)。按 L367，\(N\) 是严格群。用 \(N_\nu\subset S_\nu\) 表示交换差为 \(\nu\) 的陪集。取
\[
    Q={\rm im}(N\longrightarrow{\rm Aut}(U)),\quad
 \widehat Q={\rm im}(S_\nu\longrightarrow
                 {\rm Aut}(U)\times\langle y\rangle),\quad
           Q_y=\{h=(w,y)\in\widehat Q\}.
\]
以 \(t\in N_\nu\) 表示迹列，\(h\in Q_y\) 表示实施。两者在互逆的商方向。假定 \(h_J|_{Z\cap U}=1\)。母中条件为母荷在相应的中心交上平凡。

## 1　各普通重数空间

在同一严格头的 \(\chi\)-稳定普通温件向量空间上取不可约正交基。每个基元选一次 \(T_\pi:\pi\to\chi\pi,\ T_\pi^e=1\)。定义矩阵
\[
 \mathcal E^y_{\pi\pi'}=
   \sum_i(-1)^i\operatorname{Tr}
            (T_{\pi'}(-)T_\pi^{-1}\mid{\rm Ext}^i_{J,\eta}(\pi,\pi')) ,
                                                                    \tag{854}
\]
\(\eta\) 为共同完整中央字。取 \(Z_\pi\) 为 T321 的 \(e\) 个实际图件的带相位和。映射 \(Z_*:\mathbf e_\pi\mapsto Z_\pi\) 满足
\[
    Z_*^* Z_*=eI,\qquad
        \mathcal E^y=e^{-1}Z_*^*\mathcal E_H Z_* .
\]
第二式由 (321.3)。这里 \(\mathcal E_H\) 为联结群的普通 Euler 算子。故 \(\mathcal E^y\) 自伴。

给 \(h=(w,y)\)，令 \(V=(U^w)^\circ\)，设 \(D_V=C_D(V)\)，\(J_V\) 为相应实际母。有关中心及相关性由 T326 §二 和 R253。特别 \(\chi|_{J_V}\) 在 \(Z(J_V)(k)\) 平凡。给母的 \(\chi\)-稳定件 \(\xi\) 定义
\[
     \mathcal I^y_{V;\pi\xi}
       =\operatorname{Tr}\big((iT_\xi)(-)T_\pi^{-1}
                    \mid{\rm Hom}_J(\pi,i_{J_V}^J\xi)\big).
\]
实施 \(iT_\xi\) 按 (851)。沿共同分解的同一处幺正归诱取值。

因 \(Z_*\mathcal I_V^y=i_{H_V}^H Z_{*,V}\)，\(\mathcal I_V^y\) 与抛物的选择无关。确在图中张矩阵伙伴 \(\tau\) 后，两份字在 \(H\) 上相消，按 T321 各特征空间归诱。若有组成被 \(\chi\) 作长度 \(e\) 轮换，限制于 \(H\) 的每个特征空间为同构的表示，带相位和为零。稳定组成上用重数空间取迹即上式。普通温归诱的特征标在各个抛物相同，且 \(Z_*\) 单射。

同样定义弱 Jacquet 上实施的重数迹矩阵 \(\mathcal R_V^y\)。在该母的头 \(\Phi\) 上有
\[
                  \mathcal R_V^y=(\mathcal I_V^y)^* .            \tag{855}
\]
确弱部按 R254 §一 亦半单。用第二伴随
\({\rm Hom}_{J_V}(\xi,r_{\bar P}\pi)
  ={\rm Hom}_{J}(i_P\xi,\pi)\)，
目标端 \(T_\pi\) 与源端 \((iT_\xi)^{-1}\) 对应，故与上述 Hom 的算子为彼此逆转置。这可直接在第一伴随取对偶后按相反抛物做，因 (851) 在单位陪集即 \(T_\xi\)。由有限阶，迹为共轭。图上同样有
\(Z_{*,V}\mathcal R_V^y=r_{H_V}^{\,w}Z_*\)
在指定母纤维上的版本。未限定母头时，右端各普通下件都按相应上端母头取数并合并。

## 2　谱的一个直接计算

有
\[
      \operatorname{Spec}(\mathcal E^y)\subset
          \{\det(1-w\mid\mathfrak u):(w,y)\in Q_y\},
             \qquad \mathfrak u={\rm Lie}(U).                    \tag{856}
\]
为免在非连通物理中心上重证算子公式，这里只在原来的 \(J\) 上计算。取一个包含 \(\chi\)-稳定件的实际平方可积支撑轨，由 R239 可写成 \(I=i_{J_0}^J\delta,\ D_0=C_D(U)\)。记保持 \(\delta\) 的实际 Weyl 稳定子为 \(W\subset Q\)。因 \(\chi\)-稳定性及支撑唯一性，存在实际位置 \(a\) 使 \({}^a\delta\simeq\chi\delta\)。按母头经扭及共轭搬运，再经母内的共轭对齐，在 \(\mathfrak u\) 上 \(a\) 的作用来自 \(Q_y\)。取对应的归一箭头
\[
              J_a:I\longrightarrow\chi I .
\]
在 \(W\) 上取 R255 的归一交织 \(J_r\)。这些箭头在同一诱导空间可取幺正，若需要可将初始 \(\delta\) 的交织乘标量使其幺正。由 R253 此处没有零墙。故 \(J_a\) 正规化 \(A={\rm End}(I)=\mathbf C_\kappa[W]\)，且
\(J_aJ_rJ_a^{-1}\) 是 \(J_{ara^{-1}}\) 的单位模倍数。后者可在一般未歧参数上用同一条秩一交织路径得出，按 R255 §一 正则可逆性专门化。

在 \({\rm Ext}(I,I)\) 上以 \(J_a\) 共轭后消去公共 \(\chi\)。由 (255.2) 及同一双数计算，这在
\[
                     \bigwedge{}^*\mathfrak u\otimes A
\]
两因子上分别为 \(\bigwedge a,{\rm Ad}(J_a)\)。确 \(J_a\) 把初始参数 \(z\) 送到 \(az\) 和同一固定字 \(\chi\)，该固定字在变形切空间上没有微分项。对稳定组成取
\[
      W_\pi={\rm Hom}_J(\pi,I),\qquad
          D_{\pi,a} f=J_a f T_\pi^{-1},\qquad
                   D_{\pi,ra}=J_r D_{\pi,a}.
\]
\(D_{\pi,a}\) 交织 \(A\) 与 \({\rm Ad}(J_a)A\)。取构成所有 \(\pi\) 的 Hilbert 结构时各自有限阶 \(T_\pi\) 均幺正，因其模平方为正标量且 \(e\) 次幂为一。在 \(A\) 的两端按 \(W_\pi,W_{\pi'}\) 抽取，得到
\[
 {\rm Ext}_{J,\eta}^i(\pi,\pi')
   \simeq{\rm Hom}_{A}
            (W_{\pi'},\bigwedge{}^i\mathfrak u\otimes W_\pi).
\]
在右侧 (854) 的算子为
\(F\mapsto(\bigwedge{}^i a\otimes D_{\pi,a}) F D_{\pi',a}^{-1}\)。
可在两端保留 \(W_{\pi'}\otimes W_\pi^\vee\) 复查，此因子恰承载 \(D_{\pi',a}\otimes (D_{\pi,a}^{-1})^t\)，剥去后即为所写算子。

令 \(v_\pi(ra)={\rm tr}(D_{\pi,ra})\)。先在全部 Hom 上按 \(W\) 平均再取迹，遂得
\[
 \mathcal E^y_{\pi\pi'}=|W|^{-1}\!\!\sum_{r\in W}
       \det(1-ra\mid\mathfrak u)\, v_\pi(ra)\overline{v_{\pi'}(ra)} .
                                                                    \tag{857}
\]
不同支撑不交，R255。各行 \(v_\pi\) 按归一计数正交范数一，且张成 \(Wa\) 上具有这些共轭相位的函数空间。具体取自由基 \(J_rJ_a\) 的空间 \(A J_a\)，令 \(A\) 的左、右作用分别为普通左乘及经 \({\rm Ad}(J_a)\) 的右乘。矩阵分解表明其交换子商每一稳定矩阵块给一维，以 \(D_{\pi,a}\) 收迹，轮换块给零。普通扭群代数的矩阵元正交及 \(D_{\pi,a}\) 幺正给所述范数。乘任何在 \(W\) 共轭下不变的普通函数保持此空间，特别可乘 (857) 的行列式。由此得 (856)，并且
\[
    \mathcal E^y v(ra)=\det(1-ra\mid\mathfrak u)\,v(ra).           \tag{858}
\]
列等式在相应支撑块内读。若该列全零则等式仍成立。

在分裂泛平方可积支撑上用 L370、T326 §一 的幺点真归一，\(W=Q\)，\(Wa\) 可标为 \(Q_y\)。对母 \(D_V\) 同理，\(W=Q_V\) 为 \(Q\) 中逐点固定 \(V\) 的子群，实施位置为 \(Q_{V,y}=Q_y\cap\operatorname{Fix}(V)\)。记 \(v_V(h)\) 为这些泛支撑列。

对其中的泛件 \(g_V\) 取泛实施，则
\[
     \sum_{h\in Q_{V,y}}v_{\alpha,V}(h)
                =|Q_V|\mathbf1_{\alpha=g_V}.                    \tag{859}
\]
确 \(Q_V\) 在 \(W_\alpha\) 上不变者只有平凡模，对应唯一泛件，重数一，所有泛归一的箭头同时在这条线上为一。泛支撑是 \(V\) 母上的一个完整实际支撑块。

## 3　椭圆与非椭圆两边

在 \(N_\nu\) 中按 \(N\) 共轭及 \(Z\) 平移取代表。仅留 \(h_J\)-正则者，即若 \(n t n^{-1}=z t\) 于 \(S_\nu\)，其中 \(n\in N,\ z\) 来自 \(Z\)，则 \(h_J(z)=1\)。设 \(\bar N=N/{\rm im}(Z)\)，
\[
     b(t)=(c_\pi(t))_\pi,\quad b^0(t)=
       b(t)\, |C_{\bar N}(\bar t)|^{-1/2},\qquad
       d(t)=\det(1-t\mid\mathfrak u).
\]
中心律由 T322、L373，系数用 L414 的约定。则各 \(b(t)\) 为一组基，而且
\[
    (b^0(t))^*\mathcal E^y b^0(t')=\mathbf 1_{t=t'}d(t),\qquad
   d(t)>0\Longrightarrow b(t)\in{\rm im}\,\mathcal E^y .
                                                                    \tag{860}
\]

在 T321 的矩阵联结群上，模去全部导盖中心后的分量群是 \(S_\nu/{\rm im}(Z)\)。确矩阵伙伴的严格中央化群只有该槽中心，允许的交换差为恰好相反的循环幂。其余升相差矩阵中心，所取荷在矩阵中心平凡。\(t\) 自己生成商，故其在这个较大群的共轭类已是一份 \(\bar N\) 共轭类，中央化群的阶是 \(e|C_{\bar N}(\bar t)|\)。正则条件同样。由 L104 (283)、\(Z_* b(t)=X^H_t\) 和 (854) 得 (860) 的第一式。列独立性由 L105 §§二三，那里只用弱 Jacquet 及椭圆配对。件数也可单独说明。L371 §一 或 T327 给 \(\chi\)-稳定普通件与对应荷的 \(y\)-稳定严格名字的双射。陪集上的有限群 Schur 计算，或上节在 \(N\) 的指定中心权代数上作同一交换子商，说明这些名字的数目恰为题首正则类数。故成基。这里没有调用旧 L105 §一 的余圈分类。

对 \(W=(U^t)^\circ\ne1\)，由 L97 和 cc9/R3638 (BC3)，
\[
                 b(t)=\mathcal I_W^y b_W(t) .                     \tag{861}
\]
\(t\) 在母中按 \(C_K(W)=K_W W\) 剥 \(W\) 读取，核荷平凡。母端方向椭圆。故 \(\mathcal E^y b(t)=0\)，可在图群上用真归诱的 Euler 消失。这些列张成核，由 (860) 第一式及基数即知。

当 \(d(t)>0\) 时，图上的 \(X^H_t\) 对任何实际真母弱 Jacquet 为零。可由 L105 (285) 读出，因为若有真旗容纳 \(\Phi_H,t\)，该旗的 Levi 连通中心会给非平凡的不动方向。也可用 R254 §二 的远移证明。于是 \(b(t)\) 与 (861) 的每列普通正交。确按 (855) 只需对相应母上各稳定 \(\xi\) 检测，图端弱 Jacquet 的零已足够。联结图中固定矩阵伙伴的两份母上件若限制有公共组成，则相差一个 \(\chi\) 的幂，见 T321 §一。因 \(\xi\) 自身稳定，这只可能是原来的同一上件。故无其它母头产生抵消。由自伴性知 \(b(t)\) 属于像，得 (860) 第二式。

以上最后一点还给任一 \(\mathcal E^y\) 像中的向量，沿 \(Z_*\) 在图中是普通椭圆有序列的线性组合，因此在**全部**真母上无弱 Jacquet。这里可对所有满足中心相关性的母重复使用，不要求其非严格相位已被一次字校准。
