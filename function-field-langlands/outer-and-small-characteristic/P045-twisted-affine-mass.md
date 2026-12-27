# P045　外图作用下的椭圆环面质量公式

沿 [P044](P044-outer-two-point-traces.md) 的常数域外型。令 \(W_a=L\rtimes W\) 为**绝对**仿射 Weyl 群，\(L\) 为单连余格。取有限阶元
\[
                  b\in W_a\delta,\qquad u_b\in W\delta
\]
分别为仿射元和它的线性部。设 \(\mathcal A^b\) 为其在绝对公寓中的不动集。称 \(b\) 椭圆若 \(\det(1-u_b)\ne0\)。

**定理。** 对 \(Q\) 充分大，Haar 量取超特殊体积一，任意超尖 \(\pi\) 有
\[
            d_\pi=(-1)^{r_0}|\mathbf G(\mathbf F_Q)|_{p'}
                 \sum_{[b]\ {\rm 椭圆}}
                   \frac{A_b}{|C_{W_a}(b)|\det(Q-u_b)}.             \tag{45.1}
\]
这里按 \(W_a\) 共轭取和，\(r_0\) 为相对秩。整数 \(A_b\) 是相应相对顶点上的有限 Deligne–Lusztig 内积和，定义如下。注意回文分母次数是**绝对秩** \(r\)。

## 1　绝对开面与扭元的有序对

在绝对标准基室的闭包中，取一张 \(\delta\) 稳定的绝对开面 \(\sigma\)。它与相对公寓的交记为 \(\sigma_0\)，是一张相对开面，令
\(\mathbf H_\sigma\)
为此面的未歧有限约化，绝对 Weyl 群为 \(W_\sigma\)，即绝对仿射群中的逐点稳定子。Frobenius 在其基根数据上按 \(\delta\) 作用。对 \(b=w\delta\in W_\sigma\delta\) 取该型有理极大环面 \(\mathbf T_b\subset\mathbf H_\sigma\)。记
\[
        \Theta_\sigma=\operatorname{tr}\mathscr H_\pi^{P_{\sigma_0}},
       \qquad
        A_{\sigma,b}=
             \sum_{\chi\in T_b^\vee}
                    \langle\Theta_\sigma,R_{\mathbf T_b}^{\mathbf H_\sigma}
                                  (\chi)\rangle .
\]
这里 \(T_b=\mathbf T_b(\mathbf F_Q)\)，所以 \(|T_b|=\det(Q-u_b)\)。有限 Deligne–Lusztig 理论给
\[
 \frac{1}{|H_\sigma|}\sum_{a\ {\rm 幺幂}}\Theta_\sigma(a)
    =\frac1{|W_\sigma|}\sum_{b\in W_\sigma\delta}
                    \frac{A_{\sigma,b}}{\det(Q-u_b)} .              \tag{45.2}
\]
证明同 [P036 §1](P036-elliptic-mass.md)，只需以扭共轭类代替普通类。确 \(R_{\mathbf T}(1)\) 之间的正交与平方范数按扭中央化群计算，每项含平凡一次，故按 \(W_\sigma\delta\) 取均值仍为平凡特征标。对固定环面全部字求和，支撑在幺幂集，即得 (45.2)。此处的分母是 \(|W_\sigma|\)，不可改成 \(|W_\sigma^\delta|\)。

更一般地，取绝对公寓中任意开面与扭元对 \((\sigma,b)\)，条件是 \(b\) **集合保持** \(\sigma\)。由 \(W_a\) 保持类型，开面类型集 \(\delta\) 稳定，把 \(\sigma\) 搬到标准基室闭包后，\(b\) 即落在对应 \(W_\sigma\delta\)。两种搬运差一份 \(W_\sigma\)，故上述 \(A_{\sigma,b}\) 定义良好，且 \(W_a\) 不变。并有
\[
                   \dim\sigma^b=\dim\sigma_0
\]
指搬回标准室后，因为 \(W_\sigma\) 在面上逐点平凡。

## 2　非椭圆部分的相消

若 \(\sigma\subset\overline\tau\) 且二者均由 \(b\) 集合保持，把这对面同时搬入标准室闭包。便有 \(b\in W_\tau\delta\subset W_\sigma\delta\)。两个相对开面相邻，\(\mathbf H_\tau\) 是 \(\mathbf H_\sigma\) 中真有理抛物的一份 Levi，有限约化表示按其幺根取不变量，即为 \(\Theta_\tau\)。二者所取环面在这一嵌入下是同一份。故由 Deligne–Lusztig 诱导与通常有限抛诱导的传递性，
\(A_{\sigma,b}=A_{\tau,b}\)。

不动仿射空间 \(\mathcal A^b\) 的开胞腔，正是每张由 \(b\) 集合保持的绝对开面上的不动部分。确固定点所在绝对开面必被保持，每个集合保持面有不动重心，各面上的仿射顶点置换给一份按顶点轨分组的单形。因而这些胞腔通过相邻关系连通。故 \(A_{\sigma,b}\) 仅依赖于 \(b\)，记作 \(A_b\)。所有有限阶元都有不动点，反向集合保持开面也已保证有限阶。

将 (45.2) 代入 P044 的相对楼交错和。同一对 \((\sigma,b)\) 的稳定子为 \(C_b\cap W_\sigma\)，其中 \(C_b=C_{W_a}(b)\)。固定 \(b\) 后，乘在 \(A_b/\det(Q-u_b)\) 上的系数为
\[
                  \sum_{\sigma^b\in C_b\backslash\mathcal A^b}
                      \frac{(-1)^{\dim\sigma^b}}{|C_b\cap W_\sigma|}.
\]
平移格 \(L^{u_b}\) 在 \(C_b\) 中有限指数，在不动仿射空间内满秩且自由作用。故该系数等于实环面
\(L^{u_b}\backslash\mathcal A^b\)
的 Euler 数除以 \([C_b:L^{u_b}]\)。正维时为零。零维时为 \(1/|C_b|\)，且相应唯一不动点在搬回标准室后是一份相对顶点。此相消并没有把不动仿射空间误认为原相对公寓中的一份仿射子空间。

## 3　校准常数

选一份超特殊顶点上的有限不可约尖表示 \(\tau\)。对 \(Q\) 充分大可取一份椭圆有理极大环面的正则字作有限 Deligne–Lusztig 诱导并取符号，参见 [Deligne–Lusztig 第 6–8 节](https://publications.ias.edu/sites/default/files/Number27.pdf)。所需椭圆型可直接构造。每个图轨选一个单反射，令 \(w\) 为这些单反射的有序乘积。若 \(w\delta v=v\)，则 \(v-\delta v\) 为这些简单协根的线性组合。在图余不变商中这些根像为基，故全部系数零。由乘积逐次作反射的差分解，\(v=\delta v\) 且被每个所选单反射固定，从而 \(v=0\)。至于正则字，在有限环面对偶上按 [P026 §2](P026-single-series-degree.md) 的字格估计避去比例 \(O(1/Q)\) 的点即可。

紧诱导此 \(\tau\) 给不可约超尖，形式度为 \(\dim\tau\)。交织的排除用相对公寓中连接两超特殊点的方向，相关真抛物幺根整个在另一端约化核中有提升，故有限尖性给零。对这份紧诱导，P036 §3 的两点计算在未歧情形仍使无穷处的非零面只有原超特殊点类型，且所得有限表示为 \(\tau^\vee\)。具体地，把零处超特殊点 \(x\) 搬入标准相对公寓，无穷处面内点为 \(y\)。若 \(x+y\ne0\)，在常数分裂扩域中满足 \(\alpha(x+y)>0\) 的所有绝对根群
\(x_\alpha(t^{-\alpha(x)}c)\)
共同给出相应真抛物的幺根，且在无穷处进 \(P_y\)。整个常值幺根的提升与 \(D\) 相容，故有理幺根也全部提起。若 \(x+y=0\)，相反点同构与 P044 §4 给唯一轨及上述对偶表示。

对有限尖表示只有各向异性环面贡献，故以 (45.2) 和 [P026 (26.1)](P026-single-series-degree.md) 得
\[
          \frac1{|\mathbf G(\mathbf F_Q)|}
                  \sum_{a\ {\rm 幺幂}}\tau^\vee(a)
               =\frac{(-1)^{r_0}\dim\tau}
                          {|\mathbf G(\mathbf F_Q)|_{p'}} .
\]
与 P044 的 Euler 迹比较，常数即为
\((-1)^{r_0}/|\mathbf G(\mathbf F_Q)|_{p'}\)。结合 §2 证明 (45.1)。

