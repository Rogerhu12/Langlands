# T69　旧 Iwahori 旗的散射阶数等于正负移动切维差

本条给出 T67 (4) 末项与 T68 (1) 的几何合并。它是单一非幺正次数方向的逐旗恒等式，允许任意 Deligne 单值、奇偶轴、局部非正则 Frobenius 和重复权。先用无分量作用的形式，再于 §四说明怎么保留分量迹。

## 1　方向

在对偶群取一个母 \(\widehat M\) 和一条中央余权 \(\mu\)。令 \(\mathfrak n\) 为 \(\mu\) 的**正权**幺根，\(\mathfrak n^-\) 为相反。统一约定，在 \(\mathfrak n_a\) 上，正增长参数 \(s\) 的 Frobenius 值有因子 \(Q^{-as}\)，\(a>0\)，\(\Re s>0\)。因此在 T68 的正 Bernstein 约定里，\(\mathfrak n\) 的根正好是 \(-\Phi_N\)，球因子的变量为 \(\eta^{-\alpha}\)。用 \(B\) 表几何旗，令其有序值为实际 Bernstein 权。于是对 \(\alpha\in\Phi_N\)，
\[
        w\alpha<0\ \Longleftrightarrow\
                 \text{根 }-\alpha\text{ 在相应几何旗 }B\text{ 中}.        \tag{1}
\]
若采用另一正幂约定，所有方向必须同时搬运。检验是秩一的正参数可约主系：相反归诱交织在球商给非零值，在 Steinberg 核给一次零；后者正是含下降元的旗。

记总半单返回 \(t=b_s(F_v)_{\rm ss}\)，\(\mathfrak h=\mathfrak l^{t=1}\)，\(V=\mathfrak l^{t=Q^{-1}}\)。取母内单值降元 \(N\in V\)，升元 \(e_D\) 及正规片 \(U=V\cap\ker\operatorname{ad} e_D\)。记 \(Z_B\) 是实际旗在 \(\mathcal B_L^t\) 的一份有序分支所给的 incidence 向量丛，令
\[
              Y_B=Z_B\times_V (N+U).
\]
在任一 \(\mu\) 不动点 \((B,Z)\) 记 \(r_\pm\) 为 \(T_{(B,Z)}Y_B\) 的严格正、负 \(\mu\) 权维数，容许正权有不同大小。这里 \(Y_B\) 的光滑横截及等变性用 SG19 的相容片，或先在 \(N\) 用轨向商，再按收缩传递。在整个相同相对位置的分支，以下切向维差相同。

## 2　对根的计算

对 \(\mathfrak n\) 的根 \(\beta\) 写 \(x_\beta=\beta(t)\)，以 \(\beta\in B\) 表示根线包含在旗的幺根中，可取包含 \(t,\mu\) 的共同环面。记
\[
         d(x)=\mathbf1_{x=Q^{-1}}+\mathbf1_{x=Q}-2\mathbf1_{x=1},
 \qquad   L_B=\sum_{\beta\in\mathfrak n,\ \beta\in B}d(x_\beta).
\]
则
\[
 \boxed{\quad
           r_+-r_-=L_B+\dim(\mathfrak n^N)^{t=1}
                              -\dim(\mathfrak n^N)^{t=Q}.
             \quad}                                                       \tag{2}
\]
证明令 \(n^{\pm}_b\) 为 \(\mathfrak n,\mathfrak n^-\) 各自的 \(t=b\) 维数。旗切向给根不在旗、\(x=1\) 的项，向量丛给根在旗、\(x=Q^{-1}\) 的项，横截扣去 \(V/U\)。所以
\[
\begin{split}
 r_+&=\sum_{\beta\notin B}\mathbf1_{x_\beta=1}
         +\sum_{\beta\in B}\mathbf1_{x_\beta=Q^{-1}}
                         -n^+_{Q^{-1}}+\dim U_+,\\
 r_-&=\sum_{\beta\in B}\mathbf1_{x_\beta=1}
         +\sum_{\beta\notin B}\mathbf1_{x_\beta=Q}
                         -n^-_{Q^{-1}}+\dim U_- .
\end{split}
\]
两式中求和均只在 \(\mathfrak n\) 的根上。用 \(n^-_{Q^{-1}}=n^+_Q\) 得
\[
          r_+-r_-=L_B+n^+_1-n^+_{Q^{-1}}+\dim U_+-\dim U_- .
\]
因 \(V/U=[\mathfrak h,N]\)，中间三项为 \(\dim(\mathfrak n^N)^{t=1}\)。用不变型将 \((V/[\mathfrak h,N])_-^\vee\) 识别为 \((\mathfrak n^N)^{t=Q}\)，得 (2)。

## 3　与去掉局部 Euler 因子的合并

仍写 T67 的有界 \(V_{a,d}\) 及母 Arthur 升元 \(e_A\)。在 \(\mathfrak n^N\) 的一条 \(\mathrm{Sym}^d A\) 串上，\(t\) 值为 \(y Q^{-d/2+j},\ 0\le j\le d\)，其中 \(y\) 是 \(V_{a,d}^{I_v}\) 的一个 Frobenius 特征值乘 \(Q^{-as}\)。因此
\[
  \sum_{j=0}^d
    \big(\mathbf1_{y Q^{-d/2+j}=1}
                  -\mathbf1_{y Q^{-d/2+j}=Q}\big)
             =\mathbf1_{y=Q^{-d/2}}-\mathbf1_{y=Q^{1+d/2}}.
\]
纯零和 \(\Re s>0\) 使第二项为零，即使旧 Deligne 单值非平凡，因为惯性不变量的权不大于零。第一项正是 T67 (4) 在该串的局部加项。于是
\[
      \boxed{\quad
              r_+-r_- =
                  L_B+\sum_{a,d}
              \dim(V_{a,d}^{I_v})_{F_{v,\rm ss}=Q^{as-d/2}} .
                       \quad}                                              \tag{3}
\]
其中 \(L_B\) 是未单位化局部有序交织的贡献。全域球因子按**完整** \(L\) 函数书写时的修正与局部散射格的修正合在一起，正是一正一负的移动切维差，不另有 \(\dim U\) 的常数。

## 4　分量迹与正权锥的有限稳定子

在一条中心次数线，若有额外有限分量 \(\gamma\) 中央化这条线并保持所用旗位置，(2)、(3) 的维数仍应取**完整**维数，而不是只取 \(\gamma\) 不动维数。说明如下。

取一份由固定底及其上正权向量丛 \(U=\bigoplus_{a>0}U_a\) 构成的局部模型，\(\mathbf G_m\) 逐块按 \(a\) 作用。令 \(\gamma\) 有限阶、保底及各块，考虑 \((U-0)/\mathbf G_m\) 粗商。对每个固定底点，
\[
         \chi_c\!\left(((U-0)/\mathbf G_m)^\gamma\right)=\dim U .
\]
确可逐个同时本征方向选择对角环面，对固定点再作该环面定位，只余全部坐标线。也可在惯性栈上先取 \(\gamma z\) 不动，然后对所有 \(z\in\mathbf G_m\) 作带稳定子分母的求和。每份权 \(a\) 的 \(\gamma\) 本征线恰有 \(a\) 个 \(z\) 使之固定，每个分母为 \(a\)，总计仍为一。负权同理。故对底上有构造权的情形，逐分层取迹时只在底上取 \(\gamma\) 不动，移动的额外一次项仍取所有方向。若选择的是某一个固定 \(\gamma z\) 而没有求和，不能作此替换。

对于母内有界增强的有序 Iwahori 行，SG38、41 将 \(m_\eta\) 的带字版本给为母局部旗正规 Morse 的迹。母旗中的每一个有序 \(\eta\) 及外部位置 \(w\) 对应环境固定旗簇中的一个分支，分支上 \(L_B,r_+-r_-\) 不变。若实际使用与该字相同的固定底迹，则在 (3) 上乘这个迹再求和，右端第一项按 T68 正是母虚行的有序局部行列式阶数，第二项为去掉该处完整 Euler 因子的共同标量乘该行的有序维数。这里声明的是移动维差的比较；正权锥如何由完整的稳定性与方程消去得到，及域内自关联的反射分量，还须用相应的全域计算。
