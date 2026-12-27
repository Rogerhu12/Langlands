# N078　固定带图闭轨的 Frobenius 正规形

沿 [N076](N076-integral-parameter-index.md) 的参数指标。取一份满足好开条件的算术半单头 \(b\)。若来自稳定支撑，按 [N077](N077-stable-arithmetic-weights.md) 写
\[
 b=\tau B(a^{\deg}),\qquad a^2=q,\qquad
   B\in X_*(D)_{\mathbf Q},\qquad \tau\ \text{纯零}.
\]
也可先从任一有此分解、满足原剩余条件及有局部标记的闭轨开始。\(X\) 是光滑射影曲线，\(j:U\hookrightarrow X\) 去掉旧点和各辅助点，前缀中出现的新增点在以下计算暂列作旧点。所有计算在特征零进行。沿用原 R25、R57 的余圈及二阶障碍计算，说明图及精细换框需改之处。

## 1　全域与当地的权

令 \(\mathcal D=C_D(\tau)^\circ\)，\(G=J_b\) 用 [N069 (69.2)](N069-fixed-abelian-frames.md) 的全域换框。实际图投影用整个 \(\tau\)。它在 \(D\) 上作代数自同构，算术半单闭包约化，故 \(\mathcal D\) 约化。\(B\) 的整数倍在 \(G^\circ\) 中，且受到 \(G\) 逐点中央化。确 \(\mathcal J\) 的作用在 \(D\) 中由 \(\kappa\) 共轭，\(B\) 属算术像单位部的中心。于是
\[
 \begin{split}
         G^\circ &= C_{\mathcal D}(B),\\
         \mathfrak g &= H^0(U,\mathfrak d^b),\\
         E=H^0(U,\mathfrak d^b(1))&=\operatorname{Lie}(\mathcal D)(2,B).
 \end{split}                                                       \tag{78.1}
\]
这里 \(\mathfrak d^b\) 表带 \({\rm Ad}\,b\) 的局部系。各 \(B\) 权空间在 \(\tau\) 下不变，按纯零在一个好点比较绝对值即给后两式。\(G\) 的其余分量仍带实际的图不动补偿。

在每个 \(v\) 的实际框，记 \(s_v=b(F_v)_{\rm ss}\)，\(\xi_v\) 为有限惯性，\(N_v\) 为惯性对数。用 \(\tau\) 的地方纯性取单值三元组 \((e_{D,v},h_{D,v},N_v)\)，令
\[
  H_v=Z_D(\xi_v,s_v),\quad
  V_v=\mathfrak d^{\xi_v,{\rm Ad}(s_v)=Q_v^{-1}},\qquad
                 U_v=V_v\cap\ker{\rm ad}(e_{D,v}).
\]
\(s_v\) 可在图分量。其在忠实线性实现的正实部给 \(B+h_{D,v}\)，这里以 \(\sqrt{Q_v}\) 为单位，\(B\) 由路径搬到该处。对 \(\tau\) 取幺幂对数和正实部分，有限惯性及正实部分的分解同时被所有张量保持，故 \(h_{D,v}\) 给 \(D\) 内的整数余标。更具体地，正实部分属于半单返回生成的对角化闭包，因该闭包的一切单项式关系可取绝对值。其权按 [Weil II 1.8.4](https://publications.ias.edu/sites/default/files/Number40.pdf#page=39) 为整数，且在交换投影上为零。在伴随表示上 \(N_v^j\) 以 \(({\rm ad}N_v)^j\) 理解，它给相反的 \(j,-j\) 权同构。故 \(h_{D,v}\) 确为 \(N_v\) 的相伴中性元。可先取与此分级相容的三元组，单值同构使其对角在伴随表示中等于 \(h_{D,v}\)，\(D\) 半单给实际相等。固定降元和中性元后升元唯一。\(B\)、\(\mathcal D\) 均交换地方三元组，因中央化纯零头即中央化其地方有限惯性、单值、返回半单部及正实部分。

\(s_v\) 除以正实部分后的紧元和有限惯性生成线性约化群，其不动 Lie 代数约化。对单值链逐串分解给
\[
         V_v=[\mathfrak h_v,N_v]\oplus U_v,\qquad
     B\text{ 在 }U_v\text{ 上的点权为 }-2-j\quad(j\ge0),              \tag{78.2}
\]
其中 \(j\) 是所取串的最高权。实际 \(G\) 在各点经紧头中央化群和同带提升作用。\(E\) 中的元在各处均在单值平凡串中，取值于 \(V_v^\vee\)，因而用全图不变非退化型配对给满射 \(U_v\to E^\vee\)。确限制 \(E\) 到一处为单射，平凡串的对偶仍在平凡串。全图不变型可取各简单因子的 Killing 型，特征零下有限图交换因子也保持。

辅助处 \(\xi_i=1,\ s_i=t_i u_i^0\)，令 \(\delta_i=\log |u_i^0|/\log\sqrt{Q_i}\)。由无新共振及 (76.1)，
\[
 B+h_{D,i}=h_i+\delta_i,\qquad
          \delta_i\in\operatorname{Lie} Z(Z_{K_i}(u_i^0)^\circ)_{\mathbf R}.
                                                                    \tag{78.3}
\]
升降元所在的根原已取 \(Q_i^{\pm1}\)，故在 \(u_i^0\) 上为一，\(h_{D,i}\) 与 \(\delta_i\) 正交，\(h_i\) 也与之正交，因为 \(R_i\) 中央化原三元组。特别 (78.2) 没有要求 \(\delta_i=0\)。

## 2　共同框的半单切片

在形成同一局部算术对角以后，旧点及新增点的独立首框用 [N069 §三](N069-fixed-abelian-frames.md) 的自由 \(D\) 作用消去，留路径及其作用。保留所有辅助循环的首框，设其数为 \(m\)。以 \(\mathcal J_m\) 表具有同一有限分量的换框群，令
\[
      \mathcal H'=\{(\widetilde j_i)\in\mathcal J_m:
               \kappa(\widetilde j_i)\in C_L(s_i)\ (\forall i)\}.
\]
它的单位部为 \(\prod_i H_i^\circ\)。因 \(D\) 单连，各 \(C_L(s_i)\) 与 \(C_D(s_i)\) 连通，也可按 T312 (312.1) 的反射条件检验。各辅助点的全域精细稳定子按首框同时评价，给单射 \(G\to\mathcal H'\)，共同的有限分量在此只出现一次。将 \(L\) 框减至 \(D\) 框不丢所需共轭位置，因在辅助处分裂且 \(Z(L)\) 映满 \(L/D\)。

令 \(n_i=\deg x_i\)，参考真实返回为 \(s_i r_i\)，\(r_i\) 幺幂。按 R63 (63.1)，在一个半单分支写为
\[
                      s_i\rho_i^{n_i},\qquad
       \rho_i\in H_i,\quad \rho_i\text{ 在 }\hat r_i=r_i^{1/n_i}
                                    \text{ 的形式邻域}.
\]
不需为 \(s_i\) 取根或对全域 \(\eta\) 取提升。共轭法方向由 \(1-{\rm Ad}(s_i r_i)\) 消去，余下取 \(n_i\) 次幂的导数是可逆的幺幂和。把变化均摊到全部几何分支，前 \(n_i-1\) 步图坐标和交换坐标为一，末步也无图。故补偿的几何自同构 \(F_b\) 在同时框上满足
\[
             F_b^a(jy)=\hat r^a j\hat r^{-a} F_b^a(y)
                       \qquad(a\in\mathbf Z,\ j\in\mathcal H').
\]
对底由 \(\kappa\) 计算，对有限升的分量不作改变。包括旧处路径时，在各有限阶局部代数自同构、路径框、图作用、有限惯性置换和对数的 Tate 缩放组成的代数群中同时取 Jordan 分解。过渡同态保两部，图及其它有限分量全在半单部。与参考点的 \(G\) 同时平凡化路径框可逐层解一次余圈，因为特征零 \(G\) 约化且与 \(F_b\) 通勤，另加的半单部的闭包为对角化群。旧点的局部几何源这时已是 (75.2) 的实际固定源，作用经同带升。

在几何无旗切空间先用原 (25.1)。带图时系数 \(\mathcal L=\mathfrak d^b\)，框项为
\[
 {\rm coker}\big(H^0(\bar U,\mathcal L)\to
                         \bigoplus_{\bar x_i}\mathcal L_{\bar x_i}\big).
\]
取半单不动后为 \(\mathfrak h'/\mathfrak g\)。确几何不变量上 Frobenius 经算术像闭包对几何闭包的交换约化商作用，故半单，循环框的半单不动由首份决定。群层面亦无额外的几何稳定子。若一份同时框稳定几何点，其参考矩阵在忠实表示的几何不动代数内，次数作用在此代数上半单。但它的历次返回又按 \({\rm Ad}(\hat r^a)\) 的多项式变化。两者相等迫其恒定，故它稳定整个算术点。提升差在每步保持同一有限坐标，矩阵相等即给 \(\mathcal J_m\) 中相等。

## 3　精确的二次方程

令
\[
   P_b=H^1(\bar X,j_*\mathfrak d^{\tau}_{-1})_{F_{\rm ss}=a}.
\]
下标 \(-1\) 取 \(B\) 的点权，允许有理分级。设 \(Z_v\to V_v\) 为旧点实际半单切片的光滑射影源，记
\[
   Z_v'= Z_v\times_{V_v}(N_v+U_v),\qquad
                    Y_0=P_b\times\prod_{v\ {\rm 旧}}Z_v'.
\]
这些拉回光滑，因局部轨道切向在 \(N_v\) 已覆盖 \(V_v/U_v\)，用 \(B\) 的反向收缩和 (78.2) 得整个正规片上满。该论证也适用于 [S071](S071-graph-flag-integral.md) 中未歧图的新旗，只要用其实际半单固定源。

取双线性型 \(\langle,\rangle\) 如 §一。半单不动部分沿无旗闭轨的光滑模型是
\[
 \begin{split}
 Y&=\{(y,(u_i))\in Y_0\times\prod_i U_i:
                                g(y)=\textstyle\sum_i p_i(u_i)\},\\
 \langle e,p_i(u_i)\rangle&=c_i\langle e_i,u_i\rangle,\qquad
 \langle e,g(y)\rangle=
       \tfrac{c_0}{2}\int_{\bar X}\langle e,[p\cup p]\rangle+
                  \sum_{v\ {\rm 旧}}c_v\langle e_v,u_v\rangle,\\
 \widetilde Y&=\mathcal H'\times^G Y,\qquad
   m([j,y,(u_i)])=\big({\rm Ad}(\kappa j_i)(N_i+u_i)\big)_i .
 \end{split}                                                       \tag{78.4}
\]
这里 \(p\in P_b,\ u_v\) 为 \(Z'_v\) 的边界坐标，\(e\in E\)，\(c_0,c_v,c_i\) 均非零，取决于对偶、驯生成元和符号约定。\(m\) 的底为 \(\bigoplus_i V_i\)。若不加旧旗，将 \(Z'_v\) 改为 \(U_v\)，所得 \(Y^{\rm aff}\) 可解出任意一处的一份 \(E^\vee\) 补坐标，故为仿射空间。它的非恒定线性坐标有严格正函数权。

证明。对原 R25 (25.2) 带图系数的正合列取 \(F_{\rm ss}=1\)，即完整广义特征一。中间延拓一次上同调的纯性给 \(P_b\)。在野处先将 \(\mathfrak d\) 取有限惯性不动，驯对数再给
\[
       H^1(I_v,\mathcal L)
          =\big(\mathfrak d^{\xi_v}/[N_v,\mathfrak d^{\xi_v}]\big)(-1).
\]
由 (78.2) 及几何分支循环，所需的半单不动坐标正是 \(U_v\)。顶次为 \(E^\vee\)，因对偶于几何不变量的次数作用半单。旧点的限制先用独立路径框，在这一阶段辅助边界尚自由。由 §一 的满射可取任一辅助处的 \(E^\vee\) 补坐标为待解坐标，剩下的坐标切向满且独立。取特征零 \(G\) 等变横截面，按 (78.2) 将每份惯性搬入 \(N_v+U_v\)，再用形式逆函数定理。辅助点的搬运采用 \(\mathcal H'^\circ\)，旧点则是各自的路径框。二者的改动都只加框方向，\(G\) 的全部有限分量同时搬运。

待解坐标的函数权为二。其余坐标权为 \(1,2+j\)，故只能有边界的一次和 \(P_b\) 的二次。一次项为留数，各分支相加得到每个闭点的非零次数因子，因 \(e\) 在其实际返回的幺幂部下固定。二次项在一阶固定所有惯性类时计算。写平方零延长前后的余链为 \(A,C\)，几何箭头采用左乘指数坐标。则
\[
 d C=-\tfrac12[A\cup A],\qquad
 C(g)|_{I_v}=Y'_v-{\rm Ad}(b(g))Y'_v
                 -\tfrac12[Y_v,{\rm Ad}(b(g))Y_v],
\]
其中 \(A(g)|_{I_v}=Y_v-{\rm Ad}(b(g))Y_v\)。带图乘法在每次移动 Lie 元时恰给上述整个伴随作用。紧支提升 \((A,-Y_v)\) 的杯括号边界项为 \([Y_v,{\rm Ad}(b(g))Y_v]\)，消掉第二式的括号。余下留数在 \(E^\vee\) 的类就是积分的半杯括号，得 (78.4)。这一求解保留全域同一 \(e\) 的各处取值，绝无逐处取不同升元的自由。

**结论。** 外图改变 \(\mathcal D,G,P_b,E,V_v\) 的具体值，改变幺幂返回在路径上的作用。带图相对二次方程仍为 (78.4)。尚需对幺幂作用变形后在稳定商取指标，并计算由此所得的 Euler 和。
