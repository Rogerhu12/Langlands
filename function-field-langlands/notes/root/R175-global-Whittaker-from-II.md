# R175　直接从第二篇的非零迹得到每个分裂算术椭圆块的全域 Whittaker 系数

设 \(X/\mathbb F_q\) 如题，\(G\) 分裂连通约化，\(p\nmid |W_G|\)。本条以胡伯阳 [I](https://hexagonmath.org/2611.00398v1)、[II](https://hexagonmath.org/2611.00399v1) 两篇中的构造及证明为输入。正文以两篇 v1 源文件的命题标题定位。做法改自 cc9b/R2207。原稿在光滑曲线的边界框上处理四种例外群。这里直接在 II 的奇异特殊纤维上计算，适用于全部根型，包括 \(G_2\)，不要求两分支横截。

**命题。** 在 I 的椭圆参数及相容中心格范围内，\(\sigma\) 的严格尖点块含一个全域泛的不可约自守表示。若 \(Z(G)\) 连通，可取任一指定有理非退化字。这里先在 I 的 Galois 参数上陈述，另有幺正次数字时按 I 的中央正规化扭回。此结论给全泛部分的下界一，重数上界须另证。

## 1　非零点所在的轨道

先设 \(G\) 半单单连且非平凡。用 II 的 “Geometric realization” 和其中选取的 \(\sigma^\dagger\)。记 \(k=\mathbb F_q\)，
\[
     C=X\cup_D C_2,\qquad \Omega=\omega_C,\qquad
     L^2=\Omega,\qquad E_*=(2\rho^\vee)(L)\times^T G .
\]
各几何分支上 \(\Omega\) 的次数严格正，\(D\ne0\)。给 \(E_*\) 加 II 中的 \(Q\) 框，记此点为 \(c\)，其中 \(Q\) 位于光滑部分，避开 \(D\)。取 “An equivariant chart through the canonical point” 和 “A transverse homogeneous test function” 中的等变 étale 图，并包含所有稳定化向量空间及可能附加的平方变量，记为
\[
             (Y,x_*)\longrightarrow(\mathscr X_{\rm fr}\times Z,(c,0)).
\]
图在有限域上仿射，\(x_*\) 有齐次 étale 坐标。作用方向使高度 \(h\) 根在有框丛的切空间权为 \(2h\)。确 \(\theta_*\) 由负简单根给出，它与简单正根方向对偶；II 选的齐次函数在该点的微分就是 \(\theta_*\)，且 \(f(t\cdot y)=t^2f(y)\)，故这个方向由微分确定。

II “A rational bundle with nonzero trace” 可取一点 \(y\in Y(k)\) 延拓为等变弧 \(\mathbb A^1\to Y\)，在零点为 \(x_*\)。这比只保留命题结论多用了一步。确看 II 的 “A nonzero microstalk trace gives a rational point” 证明第 4、5 步。其非零数是吸引集内开部在 \(u=1\) 的纤维上的负特征部分的迹。因而通常 Frobenius 或与二次对合复合的 Frobenius 的某个不动点有非零相应茎迹。后一种按原证明用 \(a^{q-1}=-1\) 缩放，得到 \(k\) 点和通常非零茎迹。吸引集稳定，忘掉 Kummer 坐标后仍吸引到 \(x_*\)。轨道弧从几何点延到零点后唯一，因 \(Y\) 仿射，故也在 \(k\) 上定义。

## 2　全部吸引方向由幺根粘合和换框实现

在 \(D,Q\) 上各选 \(L\) 的框，两侧丛取固定的 \(E_*|_X,E_*|_{C_2}\)。只改变沿 \(D\) 的粘合同构和 \(Q\) 的框。用来自同一 \(L\) 的框，可写成
\[
                N(D)\times N(Q)\longrightarrow\mathscr X_{\rm fr},
\]
源指相应的 Weil 限制，单位映到 \(c\)。保留所需开邻域。粘合在 \(D\) 非约化时仍有效，II “The curve and its square root of the dualizing line” 的推挤恒等式在任意换底下成立。也可在两侧沿 \(D\) 取局部平凡化，将粘合元借光滑性在一侧 étale 局部提升，化约为恒等粘合并下降。此图等变，因固定的环面自同构在两侧同时作用，在这些坐标上即 \(2\rho^\vee\) 的共轭，换框按相同方向选取。含原点的稳定开在正权源上包含整源。

有框丛切空间为 \(H^1(C,\operatorname{ad} E_*(-Q))\)。对每一高度 \(h>0\) 的正根，微分到该分量为
\[
 H^0(D,\Omega^h|_D)\oplus H^0(Q,\Omega^h|_Q)
                \longrightarrow H^1(C,\Omega^h(-Q)).
\]
这是下列正合列的边界映射，按选择的换框方向各差一个符号，
\[
 0\longrightarrow\Omega^h(-Q)\longrightarrow
    \Omega^h|_X\oplus\Omega^h|_{C_2}
  \longrightarrow\Omega^h|_D\oplus\Omega^h|_Q\longrightarrow0.
\]
右箭头为 \(D\) 上之差及 \(Q\) 上的值，均用闭嵌入推前。两分支 \(Y_i=X,C_2\) 上 \(\Omega|_{Y_i}=\omega_{Y_i}(D_i)\)，其中 \(D_2=(w=0)\)，由 II 给出的 Cartier 方程和伴随公式。它们 Gorenstein，且 \(D_i\) 与每一分量相交，因 \(C_2\to X\) 有限平坦、\(h_2^*D=dD_2\)。因此
\[
 H^1(Y_i,\Omega^h|_{Y_i})^\vee
      =H^0\big(Y_i,(\Omega|_{Y_i})^{1-h}(-D_i)\big)=0 .
\]
即使第二分支奇异也成立，各分量上次数为负且曲线几何约化。故微分满到全部正权方向。

在有序根坐标中逐权取线性截面，并加上 \(Z_{>0}\)，得等变图
\(P\to \mathscr X_{\rm fr}\times Z\)，其中 \(P\) 为正权向量空间，微分到正权部同构。沿 \(Y\) 唯一提升到 \(x_*\) 的形式邻域，所得形式映射等变。它实际给出 \(P\to Y\)。确齐次函数在正权有限个变量内只有有限个给定加权次数的单项式，故仿射 \(Y\) 的每个坐标拉回为多项式。两张到 \(\mathscr X_{\rm fr}\times Z\) 的图在任一点 \(p_0\in P(k)\) 给出同一点，可在 \(t\cdot p_0\) 的形式弧上比较，利用等变性在 \(k((t))\) 上搬回 \(p_0\)，再忠实平坦下降。形式相等给 \(k[[t]]\) 上相等也可由仿射对角逐阶取极限看出。

在 \(Y\) 的齐次 étale 坐标内，第 1 节的弧非正权坐标为零，正权 \(a\) 的坐标为 \(c_a t^a\)。将这些正权坐标拉回 \(P\)，线性部逐权可逆，非线性项只含更低权变量。因此逐权求解得到 \(p_0\in P(k)\) 给出同一组 \(c_a\)。两弧在零点的完成上相同，因坐标 étale，遂在 \(\mathbb A^1\) 上相同。故 \(y\) 忘掉稳定化和 \(Q\) 框，正是上述某个幺根粘合。

## 3　从非零值到非退化积分

取 \(C_2\) 上固定的 \(E_*|_{C_2}\) 和来自 \(L\) 的框作 II “Restriction with a trivialization on the boundary” 中的被动丛。第 2 节给出的非零粘合在 \(X\) 上是一个有 \(B\) 约化、且 \(D\) 框来自 \(B\) 的点，其 \(T\) 丛固定为 \((2\rho^\vee)(L|_X)\)。II “The family on bundles on \(X\)” 和 “Geometric realization” 于是给 \(\sigma\) 的尖函数 \(\varphi\)，在该点非零。

记 \(\mathcal L=\omega_X(D)\)，以上 \(T\) 丛用 \(t\in T(\mathbb A)\) 表示，使高度 \(h\) 的根线为 \(\mathcal L^h\)。沿 \(B\to T\) 提升整框，得
\[
              n\longmapsto\varphi(nt)
\]
在 \(N(F)\backslash N(\mathbb A)/tN(\mathcal O;-D)t^{-1}\) 不恒零。这里 \(N(\mathcal O;-D)\) 为模 \(D\) 约化为一的群。高度 \(h\) 加性根在此双陪集的商由
\[
       H^1(X,\mathcal L^h(-D))^\vee=H^0(X,\mathcal L^{1-h})
              =\begin{cases} k&h=1,\\0&h>1\end{cases}
\]
控制。简单根坐标给到 \(\bigoplus_{\alpha\text{ 简}}H^1(X,\omega_X)\) 的双射。给定简单根任意提升即可满。两个代表的简单根同像时，先用左右各群调到高度一相同，继而差在第 \(h>1\) 层可分解为有理坐标和整格，分别在左右消去，交换只升高度，故得单射。

有限 Fourier 展开必有一份系数非零。将概率 Haar 推前到简单根商给均匀测度，故这是
\[
         \int_{N(F)\backslash N(\mathbb A)}\varphi(nt)
                                         \psi(n)^{-1}\,dn\ne0 .
\]
若 \(\psi\) 在一根上平凡，取所有非平凡根所张的真 Levi，先对其抛物幺根积分，由尖性为零。故 \(\psi\) 非退化，按留数配对是有理 Whittaker 字。

## 4　任意分裂中心及准确用途

先由 I “Transfer to a central quotient” 传给分裂半单群，再由 “Genericity is preserved” 传给给定分裂约化群和指定严格提升。投影到单连导盖的对偶后仍椭圆，因中央化群的恒等分支提升时交换差落有限中心，因而恒一；导群投影只去中央环面。中央字和格按 I 的中心定理，取非零积分的不可约组成。若中心连通，分裂中心满足 \(H^1(F,Z(G))=1\)，故任意有理非退化字都在同一 \(T(F)\) 轨上。环面约定积分为原函数的值，直接用类域论。

于是只要另有每处给定半单头的指定局部泛件唯一性，全泛张量的逐严格重数 \(a_\sigma\ge1\)。所用非零结论是**全域**积分，因而也给每一处的指定局部泛泛函。没有从一维局部泛泛函推出 \(a_\sigma=1\)。本条统一替代 cc9b/R3264 §一 的分型下界部分。II 的微茎、提升和算术迹仍是此证明的上游输入。
