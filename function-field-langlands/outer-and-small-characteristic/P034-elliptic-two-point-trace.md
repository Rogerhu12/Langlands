# P034　两点谱在未歧椭圆环面上的精确值

沿 [P033](P033-two-point-euler.md)，取无穷处的一个顶点 \(y\)，记 \(H_y=\overline G_y\) 为有限约化群，其代数群写 \(\mathbf H_y\)。令
\[
                   R_y(\pi)=\mathscr H_\pi^{P_y},\qquad
                  \Theta_y=\operatorname{tr}R_y(\pi).
\]
\(\mathbf H_y\) 分裂，根系为
\(\Phi_y=\{\alpha\in\Phi:\alpha(y)\in\mathbf Z\}\)。
它是满秩根系，因 \(y\) 为顶点。取 \(\mathbf H_y\) 的任意有理极大环面 \(\mathbf T\)，令其 Frobenius 类型为 \(w\in W_y=W(\Phi_y)\)。假设 \(w\) 在整个公寓上无不动方向，即 \(\mathbf T\) 各向异性。令 \(T=\mathbf T(\mathbf F_q)\)，取 \(T_{\rm reg}\) 为在**环境**根系中正则的元。可再删去环境 Weyl 群在模中心环面上非平凡元素的固定集。

**定理。** 对 \(a\in T_{\rm reg}\)，有
\[
                      \Theta_y(a)=\Theta_\pi(\widetilde a^{-1}) , \tag{34.1}
\]
其中 \(\widetilde a\) 是 \(a\) 在零处的相反顶点 \(-y\) 的常值提升，以下给出定义。右边是局部超尖的普通特征标在强正则元的值。采用相反左右约定会同时取逆。

## 1　相反顶点

令 \(\Gamma_y\) 如 P033，用 Laurent 多项式有理点并在无穷处要求固定 \(y\)。有
\[
         \operatorname{Stab}_{\Gamma_y}(-y)\xrightarrow{\ \sim\ } H_y
\]
由无穷处的约化给出。事实上对 \(\mathbf G\) 取忠实闭表示及权基，任一 Laurent 矩阵项 \(b_{\lambda\mu}\ne0\) 满足
\[
       v_0(b_{\lambda\mu})\ge(\lambda-\mu)(y),\qquad
       v_\infty(b_{\lambda\mu})\ge-(\lambda-\mu)(y).
\]
因此必为 \(\mathbf F_q^\times t^{(\lambda-\mu)(y)}\) 中的一项，且该幂次为整数。把 \(y\) 分母清除后沿 \(y(t)\) 的逆共轭，矩阵变为常值。这种分数共轭仅在取素元根的扩域中用来检验，允许纯不可分。

说明这里与有限约化的对应。无穷处 \(K_y\) 由整环面和各根格 \(v_\infty(u)+\alpha(y)\ge0\) 生成，\(P_y\) 由环面主单位与严格不等号的根格生成。经上述共轭在扩域上整化后约化，恰剩常值环面及 \(\Phi_y\) 各根群，给出 \(\mathbf H_y\) 在 \(\mathbf G\) 中的常值实现。确 \(\Phi_y\) 是对根和封闭的对称子系，取同一极大环面及这些根群即其相应连通约化子群。约化映射在该环面和根群上是标准同构，按 Bruhat 分解核恰为 \(P_y\)。其全部有理点可由这些根群的有理点和环面有理点生成。分别以 \(x_\alpha(t^{\alpha(y)}u)\)、常值环面提升即在两端固定 \(y,-y\)。上段又证明核平凡。

于是每个 \(a\in H_y\) 唯一提升到该稳定子，记为 \(\widetilde a\)。同一计算在零端给出 \(H_{-y}\) 的常值实现。对上述各向异性环面，取有限常数扩域在 \(\mathbf H_y\) 内使其共轭到标准环面，将共轭者按相同根坐标提升。便见零端 \(\widetilde a\) 所在环面为未歧且 Frobenius 类型为 \(w\)，故椭圆。对 \(a\in T_{\rm reg}\)，判别模长为一。其在楼上的不动集只有 \(-y\)。否则由凸性固定出发于此点的某一严格上面，有限约化 \(a\) 将落在 \(\mathbf H_y\) 的一个真有理抛物内，与椭圆正则矛盾。

## 2　排除其它面轨

在 P033 §2 先取 \(U\subset P_y\) 正规且足小。再沿 \(P_y/U\) 取余不变，正合性保留。Haar 平均将有限群余不变等同不变量。于是计算 \(\Theta_y(a)\) 时，可在 P033 的有限商链上对 \(\Gamma_{P_y}\) 取面轨并按 \(a^{-1}\) 取迹。

若有贡献，存在一份 \(\gamma\in\Gamma_y\) 在无穷处约化为 \(a^{-1}\)，零处固定该面的内点 \(x\)。由 P033 §3 的 \(\Gamma_I\) 搬运，可使 \(x\) 在标准公寓内，无穷处的类只改有限群共轭。此时必有
\[
                                 x+y=0 .
\]
确用 P033 §3 的两个格值不等式，这次取忠实闭表示。每个非零 Laurent 矩阵项都满足
\[
                         \lambda(x+y)\ge\mu(x+y).
\]
因此无穷处整化后约化所得的有限群元素也保持 \(x+y\) 所定权滤过。可取内点为有理点并清除分母。若 \(x+y\ne0\)，这使有限群元素属于 \(\mathbf H_y\) 的真有理抛物。因权滤过保持即余标共轭在零处有极限，忠实闭嵌入使极限仍在 \(\mathbf H_y\) 中，而满秩性保证该余标非中央。矛盾。

对同一开面可在一整份标记室上作同一搬运，故只可能是顶点。又因 §1 中稳定子满到 \(H_y\)，\(\Gamma_y\) 下的该顶点轨已经是一份 \(\Gamma_{P_y}\) 轨，且后者的顶点稳定子平凡。因此有限链中只余
\[
                  \operatorname{tr}\bigl(\widetilde a^{-1}
                                         \mid V_{-y}\bigr).
\]
可取楼系深度 \(e\) 任意足大。由 §1 的唯一不动点及 [P010](P010-elliptic-pairing.md) 的椭圆公式，恰为 \(\Theta_\pi(\widetilde a^{-1})\)。这就证明 (34.1)。

## 3　一个与 \(q\) 无关的均值界

设 \(T_{\rm reg}\) 同时要求模中心强正则。则
\[
             \frac1{|T|}\sum_{a\in T_{\rm reg}}|\Theta_y(a)|
                                  \le |W| .                        \tag{34.2}
\]
记零处所用未歧椭圆环面的局部点群为 \(T_0\)，主单位为 \(T_1\)，\(T_0=\widetilde T\,T_1\) 直积。确在未歧分裂扩域中，赋值共字符不动群为零，单位中常值剩余与主单位分解沿 Frobenius 下降。对各 \(a\) 在 \(\widetilde a T_1\) 作 Fourier 展开
\[
                \Theta_\pi(\widetilde a z)=
                     \sum_\chi b_{a,\chi}\chi(z).
\]
如 [N029](N029-uniform-elliptic-characters.md)，系数是代数整数。由 P010 椭圆正交，在任一标量搬运 \(\iota\) 下有
\[
                 \sum_{a\in T_{\rm reg},\,\chi}|\iota b_{a,\chi}|^2
                             \le |W|\,|T| .
\]
此处只积上述全部判别模长为一的片。对单个代数整数 \(b\)，在共同有限 Galois 域取平均，若非零，则 \(\mathbb E|\iota b|^2\ge1\) 由范数给出，故
\(\mathbb E|\iota b|\le\mathbb E|\iota b|^2\)，零时也成立。因此
\[
              \mathbb E_\iota\sum_{a\in T_{\rm reg}}
                       |\iota\Theta_\pi(\widetilde a)|
                                  \le |W|\,|T| .
\]
最后 (34.1) 将左边改为有限群特征标。其 Galois 搬运只按互素幂置换 \(T_{\rm reg}\)，故可去掉平均。得到 (34.2)。此处关键是先在有限环面上求和，不能直接从单点的 N029 估计得到与 \(q\) 无关的单点界。

