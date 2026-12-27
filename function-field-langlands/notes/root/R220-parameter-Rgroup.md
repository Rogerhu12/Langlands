# R220　有界 Weil 头的实际相对群与分量扩张

沿 R217–219、T213–220，特征依各篇取界。本条与 R221 复核 旧稿 R2964–66、2969。设 \(G/k\) 分裂，允许任意中心；\(\lambda:W_k\to D=\widehat G\) 有界、惯性有限、Frobenius 半单。记
\[
 C=C_D(\lambda),\quad U\subset B_C\subset C^\circ,\quad
 \widehat N=C_D(U),\quad
 A=C/(C^\circ Z(D)),\quad K=C_C(U)/Z(\widehat N),
\]
其中 \(U,B_C\) 是极大环面与 Borel 对。令 \(N\) 为相应分裂 Levi。

## 1　全部实际来源

T219–220 给有界超尖的头椭圆。因而按半单头与抛诱相容，
\[
 \Pi_{G,\lambda}=\bigcup_{\rho\in\operatorname{Irr} K}
                  \operatorname{JH}(i_N^G\sigma_\rho).             \tag{220.1}
\]
细节如下。任一超尖支撑的母头在闭 Levi 中亦有界，故椭圆，母对偶中心单位分量即为 \(C^\circ\) 的极大环面，否则含它的更大环面落在该母中，与椭圆性矛盾。以 \(C^\circ\) 搬到 \(U\)，母即为 \(\widehat N\)。反向 \(Z(\widehat N)^\circ=U\)，确它包含 \(U\) 且中央化 \(\lambda\)；又 \(C_{C^\circ}(U)=U\)，故母头椭圆，R218 给其实际成员 \(\sigma_\rho\)。任一组成按半单相容都在给定纤维。所有 \(\sigma_\rho\) 有共同的幺正中央字，记 \(\chi\)。连通中心部分由中央参数给，有限中心部分可把母放在同导的分裂补全中，按 R207 全母成员都在同一提升的各个实际超尖的限制内，故共同字亦成立。母为幺正超尖，归一诱导温、有限长且完全可约。不同抛物给同一表示，先在未歧一般扭时用交织同构，再在各紧开层上以 Laurent 多项式迹专化即可。

## 2　群扩张及零壁

标准 Levi 的对偶中心为 \(Z(\widehat N)=UZ(D)\)。证明是模整份中心后在伴随根格中标准 Levi 的中心连通，且中心元素可逐根检验。取
\[
 W_\lambda=N_C(U)/C_C(U),\qquad W_0=W(C^\circ,U),\qquad
 R=N_C(U,B_C)/C_C(U).
\]
则 \(W_\lambda=W_0\rtimes R\)，并有
\[
              A=N_C(U,B_C)/Z(\widehat N),\qquad
               1\to K\to A\to R\to1.                              \tag{220.2}
\]
每个分量乘 \(C^\circ\) 可保持所选对，\(N_{C^\circ}(U,B_C)=U\)，\(W_0\) 对正系单传递，给以上描述。\(W_\lambda\) 是相对 Weyl 群中保持母标记的子群，因为对偶代表可以乘母元素调到逐点中央化 \(\lambda\)。

每个 \(r\in R\) 取保母正系的唯一绝对 Weyl 代表。在给定泛资料的针定中取整 Tits 升 \(n_r\)，对偶上同样取 \(\widehat n_r\)。整模型可由所选针定定义。两者对母的作用都保针定。确若母简单根 \(i\) 被送到 \(j\)，则有 \(n_w n_i=n_j n_w\)，由长度加一和辫关系。先在导单连盖中，若根坐标改变比例为 \(c\)，反根变为 \(c^{-1}\)，\(n_i\) 的像应为 \(\alpha_j^\vee(c)n_j\)，协根本原迫 \(c=1\)，再投下。因而两侧母上的作用分别构成真作用，\(d_{r,s}=n_r n_s n_{rs}^{-1}\in Z(N)(\mathcal O_k)\)，对偶误差也在母中心。R219 的群 \(\mathcal A\) 就是 (220.2) 的 \(A\)，映射为 \((h,r)\mapsto [h\widehat n_r]\)。确其逐点中央化参数并在 \(U\) 上作用为 \(r\)，反向取正规化该对的代表，与 \(\widehat n_r\) 之差在 \(\widehat N\)；所有误差均恰模 \(Z(\widehat N)\)。

由 T216–218，在每一母的幺正点，\(\mu\) 的零壁就是 \(C^\circ\) 的根壁。沿每个相邻秩一扩大，零阶为对应正射线上对偶外根空间的 \(\lambda\)-不动维数的两倍，正是 \(\operatorname{Lie} C^\circ\) 的相应非零权空间之维数的两倍。T217 的两层 Jacquet 计算给零壁反射实际稳定母表示；以同一 Weyl 不变内积识别外根与协根所在射线，故这些反射生成 \(W_0\)。据 R219，母 \(\sigma_\rho\) 的实际稳定子为 \(W_0\rtimes R_\rho\)，其中 \(R_\rho\) 按 (220.2) 作用在 \(\operatorname{Irr}K\)。

对 \(I_\rho=i_N^G\sigma_\rho\) 由 [Silberger 维数定理及勘误，见 Solleveld §3.4 式 (3.18)–(3.19) 后](https://arxiv.org/pdf/2512.18685#page=12) 得
\[
             \dim\operatorname{End}_{G(k)}I_\rho=|R_\rho|.           \tag{220.3}
\]
相同 \(R\) 轨给同一诱导，异轨组成不交，后者由超尖支撑唯一性。此处尚需真正确认 (220.3) 的乘法，维数等式本身不足以数出不可约组成。
