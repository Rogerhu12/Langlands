# N034　坏素数也成立的楼上幺幂余不变量恒等式

设 \(L=\mathbf F_Q((t))\)，\(G=\mathbf G(L)\) 分裂半单单连，\(\mathcal U\subset G\) 为几何幺幂元的有理点。以下构造一列紧支光滑函数 \(E_m\)，使
\[
 \begin{gathered}
          E_m(1)=e_G\ne0,\qquad \sup_m\|E_m\|_\infty<\infty,\\
      \operatorname{supp}E_m\subset K_{m-c},\qquad
           E_m\ \text{双边 }K_{m+c}\text{ 不变},\\
              [E_m|_{\mathcal U}]=[E_{m+1}|_{\mathcal U}]
                           \quad\text{于 }C_c^\infty(\mathcal U)_G .
 \end{gathered}                                                       \tag{34.1}
\]
\(K_i\) 是一份超特殊整模型的主同余群，\(m>c\)。余不变量按代数余不变量取，即两者之差是**有限个**共轭差之和。各层只用同一有限份胞腔稳定子作分母。此处允许 \(p\) 为坏素数，不假定 \(\mathcal U\) 只有有限多条有理轨。用两层非空凸集之间的有限距离比较，连幺元也包括在同一计算中。

## 1　由矩阵范数定义一族凸集

取标准 Bruhat–Tits 楼 \(X\)，用其欧氏 CAT(0) 度量。取分裂 Chevalley 模型的忠实闭表示 \(\rho\) 到 \(GL(V)\)，可直接从剩余有限域选定再扩张至等特征赋值环。取权基，权记为 \(\lambda_i\)。令标准公寓的根群号为 \(x_\alpha(a)\) 在 \(x\) 处属于固定群的条件 \(v(a)+\alpha(x)\ge0\)。在该公寓定义格值函数
\[
               w_x\Big(\sum_i c_i e_i\Big)
                       =\min_i(v(c_i)+\lambda_i(x)).
\]
沿 \(G\) 作用延到全楼，使 \(w_{gx}(\rho(g)v)=w_x(v)\)。确整环面保持格值，根群矩阵中由 \(\lambda_j\) 到 \(\lambda_j+b\alpha\) 的项为整系数乘 \(a^b\)，所以相应固定根群及其逆保格值。它们和整环面生成点稳定子，这里用分裂单连群的标准仿射根群描述。正规化环面的平移和整 Weyl 代表满足同一等变律。在标准公寓内同轨的两点由正规化群搬运，故定义无歧义。所用楼的根群与固定子约定亦可与 [Meyer–Solleveld §5](https://www.math.ru.nl/~solleveld/traces.pdf#page=15) 对照。

对 \(y\in G\)，置
\[
       X_m(y)=\{x\in X:\ w_x((\rho(y)-1)v)\ge w_x(v)+m
                                             \text{ 对一切 }v\in V\}.
\]
约定零向量格值为无穷。在标准公寓，这等价于
\[
      v\big((\rho(y)-1)_{ij}\big)
                          +(\lambda_i-\lambda_j)(x)\ge m
                                      \qquad(\text{所有 }i,j).       \tag{34.2}
\]
在其它公寓对共轭后的 \(y\) 作同一检验。故 \(X_m(y)\) 闭且测地凸，因为任意两点同在一个公寓。并且 \(X_{m+1}(y)\subset X_m(y)\)，\(X_m(gyg^{-1})=gX_m(y)\)。

将每个公寓按原仿射根墙和全部非零权差取整数值的超平面共同细分，再作一次重心细分。该划分在仿射 Weyl 群下不变，公寓交上的过渡沿仿射 Weyl 同构，故给全楼的一份相容、局部有限、有限轨的单纯细分 \(\mathcal B\)。于是每个 \(X_m(y)\) 为闭子复形。对闭单形 \(\sigma\)，令
\[
         K_{\sigma,m}=\{y:\sigma\subset X_m(y)\},\qquad
         G_\sigma=\{g:g\sigma=\sigma\}.
\]
由顶点上的有限个矩阵条件，\(K_{\sigma,m}\) 是紧开子群。确矩阵增量提升格值至少 \(m>0\) 的条件对乘积及逆保持，逆可用收敛的几何级数。闭嵌入保证紧性。固定有限个轨代表后，对它们一致有
\[
                   K_{m+c}\subset K_{\sigma,m}\subset K_{m-c}
\]
由固定范数等价及闭整嵌入。\(G_\sigma\) 紧开并正规化 \(K_{\sigma,m}\)。

## 2　幺幂元使每层都非空

由 [Gille，Unipotent subgroups of reductive groups，定理 2](https://www.math.uni-bielefeld.de/LAG/man/087.pdf#page=5)，因 \([L:L^p]=p\) 且 \(\mathbf G\) 半单单连，每个 \(y\in\mathcal U\) 生成的幺幂子群都包含于某有理抛物的幺根。有理余标收缩该幺根，故可把 \(y\) 共轭进任意深的 \(K_i\)。因此
\[
                 X_m(y)\ne\varnothing\quad(y\in\mathcal U).
\]
这一步是单连性发挥作用的地方。对于某些非单连群，纯不可分现象会给出不能如此收缩的有理幺幂元。

固定 \(m\)。存在一个有限实数 \(R\)，使对每一 \(y\in\mathcal U\) 及每个 \(x\in X_m(y)\) 都有
\[
                           d(x,X_{m+1}(y))\le R .                   \tag{34.3}
\]
确先在每个代表单形 \(\sigma\) 上作。紧集 \(\mathcal U\cap K_{\sigma,m}\) 由开集 \(K_{\tau,m+1}\) 覆盖，\(\tau\) 在全楼顶点中变化。取有限子覆盖，将 \(\sigma\) 内各点到这些顶点的距离一起取界。再对有限个代表取最大，用共轭等变性即可。反方向距离本来为零。无须让 \(R\) 独立于 \(m\)。

## 3　两个单形的整数权

对一对闭单形写
\[
  a_{\sigma\tau}=
       \sum_{\substack{\varnothing\ne\sigma'\le\sigma\\
                        \varnothing\ne\tau'\le\tau}}
       (-1)^{\dim\sigma-\dim\sigma'+\dim\tau-\dim\tau'}
                           \mathbf1_{d(\sigma',\tau')\le R} .        \tag{34.4}
\]
距离取两集合间的最短距离。权对称且 \(G\) 不变。只有 \(d(\sigma,\tau)\le R\) 才可能非零，每一行和每一列均有限。固定 \(y\in\mathcal U\)，则
\[
 \begin{aligned}
   \sum_{\tau\subset X_{m+1}(y)}a_{\sigma\tau}
        &=(-1)^{\dim\sigma} &&(\sigma\subset X_m(y)),\\
   \sum_{\sigma\subset X_m(y)}a_{\sigma\tau}
        &=(-1)^{\dim\tau} &&(\tau\subset X_{m+1}(y)).
 \end{aligned}                                                       \tag{34.5}
\]

先证第一式。固定一张非空闭面 \(\sigma'\le\sigma\)。集合
\[
               C=X_{m+1}(y)\cap\{z:d(z,\sigma')\le R\}
\]
非空由 (34.3)，紧由楼的真性，凸由 CAT(0) 空间中到凸集距离的凸性。因此 Euler 示性数为一。把 \(C\) 按第二变量的开单形切分。每个闭单形 \(\tau'\subset X_{m+1}(y)\) 与 \(C\) 的交在同一公寓中是一个紧凸集或空集，其 Euler 数为 \(\mathbf1_{d(\sigma',\tau')\le R}\)。对开单形 \(\tau^\circ\) 用面格容斥，得到
\[
     1=\sum_{\tau\subset X_{m+1}(y)}
          \ \sum_{\varnothing\ne\tau'\le\tau}
               (-1)^{\dim\tau-\dim\tau'}\mathbf1_{d(\sigma',\tau')\le R}.
\]
这里对开片取紧支撑 Euler 数。也可不使用开集测度，有限个相关闭单形与 \(C\) 的交给一份紧凸集覆盖，有限交均为相应公共面与 \(C\) 的交，逐面容斥即得同一公式。细节上可把两张单形置于一个欧氏公寓，距离邻域与单形之交为半代数集，有限个相关单形可相容三角化。再对 \(\sigma'\) 按 (34.4) 的符号求和，非空面带符号总和是 \((-1)^{\dim\sigma}\)。即得第一式。第二式交换两层，此时非空性直接由包含给出。这一计算从未对无界的 \(X_m(y)\) 取 Euler 数。

## 4　从逐单形等式到有限个共轭差

定义
\[
           E_m=\sum_{[\sigma]\in G\backslash\mathcal B}
                     \frac{(-1)^{\dim\sigma}}{\operatorname{vol}G_\sigma}
                                       \mathbf1_{K_{\sigma,m}} .
\]
其支撑、范数和双边层已由 §1 控制。在 \(\mathcal U\) 上用 (34.5) 第一式展开，得到
\[
 E_m|_{\mathcal U}=\sum_{[\sigma]}\sum_\tau
      \frac{a_{\sigma\tau}}{\operatorname{vol}G_\sigma}
                 \mathbf1_{K_{\sigma,m}\cap K_{\tau,m+1}}|_{\mathcal U}.
\]
在共轭余不变量中，固定 \(\sigma\) 后按 \(G_\sigma\) 在 \(\tau\) 上的轨合并，每份贡献的分母恰变成
\(\operatorname{vol}(G_\sigma\cap G_\tau)\)，因为轨长为其指数。故
\[
  [E_m|_{\mathcal U}]=
     \sum_{[(\sigma,\tau)]}
       \frac{a_{\sigma\tau}}{\operatorname{vol}(G_\sigma\cap G_\tau)}
                 [\mathbf1_{K_{\sigma,m}\cap K_{\tau,m+1}}|_{\mathcal U}] .
                                                                    \tag{34.6}
\]
按第二式从 \(m+1\) 层展开给完全相同的右边。代表的选择不影响分母，因为 \(G\) 幺模。整个和只用有限多个**有序对轨**，从而给出所求代数余不变量等式。

## 5　幺元值与非消失

在 \(1\) 的每一项的指标值都为一。上述体积加权 Euler 和与细分无关。原楼上的单形或乘积胞腔的集合稳定子在分裂单连群中逐点固定它；其内部各新开单形的稳定子恰为原稳定子，符号和等于原开胞腔的紧支撑 Euler 数。按简单因子分解，只须计算一个秩 \(l\) 的单因子。记仿射 Weyl 系统为 \((W_a,S_a)\)，基室的 Iwahori 为 \(I\)。因群在室上传递并保型，原面按真子集 \(B\subsetneq S_a\) 编号，维数为 \(l-|B|\)，稳定子体积为
\(\operatorname{vol}(I)P_B(Q)\)，其中 \(P_B(z)=\sum_{w\in W_B}z^{\ell(w)}\)，由仿射 Bruhat 分解即得。所以
\[
               e_G=\frac{(-1)^l}{\operatorname{vol}(I)}
                          \sum_{B\subsetneq S_a}\frac{(-1)^{|B|}}{P_B(Q)}
                   =\frac{(-1)^l}{\operatorname{vol}(I)P_{W_a}(Q^{-1})}
                       \ne0 .                                      \tag{34.7}
\]
确仿射 Weyl 群为有限群按平移格的扩张，增长至多多项式，故 \(P_{W_a}(Q^{-1})\) 收敛。对每个 \(w\) 在右下降集的全部子集上取符号和，只有 \(w=1\) 给一。右下降集总生成有限抛物，含 \(B\) 为下降的元素恰为各 \(W_B\) 右陪集族 \(w W_B\) 中的最长者。它们在 \(z=Q^{-1}\) 的长级数之和为 \(P_{W_a}(z) z^{\ell(w_B)}/P_B(z)\)，\(w_B\) 为最长元。用 \(P_B(z^{-1})=z^{-\ell(w_B)}P_B(z)\) 即得第二等号。多因子时按乘积测度相乘，其它 Haar 只变正比例。

因此 (34.1) 全部成立。特别 \(E_m/e_G\) 可用于 N032 §3 的最后一个版本，且余不变量类恒定，连有限维提取都只须一个固定层。

