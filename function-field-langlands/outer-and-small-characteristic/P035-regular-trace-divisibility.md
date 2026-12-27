# P035　极正则迹不为零时的深度和形式度整除

令 \(k=\mathbf F_q((t))\)，\(q=p^f\)，\(\mathbf G\) 分裂半单单连。Haar 量令标准超特殊群体积为一。以下不限制 \(p\)。

**定理。** 设 \(\pi\) 是正深度不可约超尖，若 [P034](P034-elliptic-two-point-trace.md) 所用某个未歧椭圆极正则常值元 \(a\) 上 \(\Theta_\pi(a)\ne0\)，则
\[
              \operatorname{dep}(\pi)\ge1,\qquad
              v_p(d_\pi)\ge
                  \begin{cases} f,&p\ne2,\\ f-2,&p=2.\end{cases} \tag{35.1}
\]
第二个断言对所有深度至少一的超尖成立。

## 1　从椭圆常值迹产生非零环面协向量

记 \(x\) 为唯一不动顶点，\(T\) 为 \(a\) 所在未歧椭圆环面，\(T_j\) 为主单位层。记 \(V_n=\pi^{G_{x,n+}}\)，其中 \(n\ge0\) 为整数。取足大 \(n\)，按 P034 §2，\(a\) 在 \(V_n\) 的迹非零。沿 \(T_1/T_{n+1}\) 的字分开，可选 \(\chi\) 使 \(a\) 在 \(V_n[\chi]\) 的迹非零。令 \(j\ge0\) 最小使 \(\chi|_{T_{j+1}}=1\)。则
\[
              \operatorname{tr}(a\mid V_n[\chi])
                        =\operatorname{tr}(a\mid V_j[\chi]).
                                                                    \tag{35.2}
\]
确 \(a\) 阶素于 \(p\)，在 \(G_{x,j+}\) 上的不动子群恰为 \(T_{j+1}\)。在有限常数扩域中搬回分裂环面，按 P032 §2 正深度根格唯一分解即见此点。于是可对
\(T_1G_{x,j+}/G_{x,n+}\)
先扭去环面字，再用 [P029 §1](P029-split-very-regular-trace.md) 的有限 \(p\) 群平均，得 (35.2)。其中字延为 \(G_{x,j+}\) 上平凡，因交为 \(T_{j+1}\)。

深度正故 \(j\ne0\)。在 \(V_j[\chi]\) 中沿
\(G_{x,j}/G_{x,j+}\)
的字分解，所得分次为 \(\mathbf H_x\) 的 Lie 代数，按 \(t^j\) 缩放识别。这里先按该分次分解再取 \(T_1\) 字也可，因 \(T_1\) 作用在分次上平凡。由非零迹，必有一个 \(a\) 不动的字 \(Y\) 出现，其在 \(\operatorname{Lie}\mathbf T_{\mathbf F_q}\) 上由 \(\chi|_{T_j}\) 给出，故非零。用固定非平凡加字识别为协向量。因 \(a\) 正则，该协向量在代数闭包上杀掉其环面的各根空间。

此类非零纯环面协向量不能由余标收缩到零。给出不依赖好素数的证明。共轭使该环面成为标准环面。若能收缩，则由将收缩余标放到标准优势室，可得一份 \(g\in\mathbf H_x(\overline{\mathbf F}_q)\)，使 \(gY\) 只含正权。写 \(g=b\dot w n\) 为 Bruhat 分解，\(b\) 在正 Borel，\(n\) 在正幺根。则 \(\dot w nY\) 也只含正权，因 \(b^{-1}\) 保正权部分。但 \(nY\) 的零权部分仍为 \(Y\)，施以 \(\dot w\) 仍非零，矛盾。

若有 \(r<j\) 及 \(z\) 使 \(\pi^{G_{z,r+}}\ne0\)，则对某一份 \(g\in G\)，上述字 \(Y\) 在 \(G_{x,j}\cap G_{gz,r+}\) 上平凡。确某一 \(G_{z,r+}\) 不变非零向量的全部搬运张满 \(\pi\)，必有搬运在该字上的平均投影非零。取过 \(x,gz\) 的公寓。环面第 \(j\) 层整个在交内，根 \(\alpha\in\Phi_x\) 的第 \(j\) 层亦在交内，除非
\[
                         j+\alpha(gz-x)\le r .
\]
故 \(Y\) 的全部非零余伴随权 \(-\alpha\) 在 \(gz-x\) 上严格为正，取附近有理方向清分母即得收缩，矛盾。于是 \(\operatorname{dep}\pi=j\ge1\)。

## 2　小维数的 pro-\(p\) Iwahori 表

改在任一基室工作。设 \(I^+\) 为 pro-\(p\) Iwahori，\(S\) 为这份公寓的分裂极大环面。置
\[
            n_\alpha=0\ (\alpha>0),\quad n_\alpha=1\ (\alpha<0),
        \qquad X_{\alpha,n}=x_\alpha(t^n\mathcal O).
\]
设 \(\tau\) 是 \(I^+\) 的有限维光滑复表示，满足
\[
            \dim\tau<q\quad(p\ne2),\qquad
            \dim\tau<q/4\quad(p=2).
\]
则
\[
           \tau(S_1)=1,\qquad \tau(X_{\alpha,n_\alpha+1})=1
                                            \quad(\alpha\in\Phi).   \tag{35.3}
\]

先限制在一根群 \(X_{\alpha,n_\alpha}\) 上。任选出现的字。若 \(\alpha\) 在 \(X^*(S)\) 中非 \(p\) 倍，取一余标 \(\lambda\) 使 \(\langle\alpha,\lambda\rangle\) 模 \(p\) 非零，置 \(b=1\)。若是 \(p\) 倍，则由 \(\langle\alpha,\alpha^\vee\rangle=2\) 必有 \(p=2\)，置 \(\lambda=\alpha^\vee,b=2\)。在两种情形，\(\alpha(\lambda(1+ct))\) 的第一可能增量在第 \(b\) 层，其系数随 \(c\in\mathbf F_q\) 双射。若字的最深非平凡层为 \(n_\alpha+j\)，\(j\ge b\)，就在 \(n_\alpha+j-b\) 层检验这 \(q\) 份搬运的字各不相同，与维数界矛盾。故 \(\tau\) 杀掉 \(X_{\alpha,n_\alpha+b}\)。由同一主单位增量界，\(S_1\) 与全部根群在像中交换。

取任一正根 \(\alpha\)，在其秩一子群内用参数 \(x_\alpha(u),x_{-\alpha}(tv)\)。若 \(b=1\)，秩一换序的根群误差已被杀掉，只留中央的 \(\alpha^\vee(1+tuv)\)，符号或取逆不影响结论。在该中央群的任一字等型内，若其最深非平凡层为 \(j\ge1\)，取 \(u\in\mathbf F_q,v\in t^{j-1}\mathbf F_q\)，得两份加法群的非退化交换配对。维数至少为 \(q\)，因一群搬运另一群的任一字即有 \(q\) 个不同字。故 \(\alpha^\vee(1+t\mathcal O)\) 全被杀掉。

在 \(b=2\) 的情形，同一论证先杀掉 \(\alpha^\vee(1+t^2\mathcal O)\)，因 \(j\ge2\) 时换序误差分别在正根第 \(j\) 层和负根第 \(2j\) 层。于是正根第一层、负根第二层的像在该秩一紧子群中都中央。在这三份中央作用的共同字等型上，对 \(u,v\in\mathbf F_q\) 换序，除 \(1+tuv\) 外的根群增量分别为 \(tu^2v,t^2uv^2\) 模已杀层，故交换配对为
\[
     (-1)^{\operatorname{Tr}_{\mathbf F_q/\mathbf F_2}
                                  (cuv+d u^2v+e uv^2)} .
\]
若 \((c,d,e)\ne(0,0,0)\)，其左根基满足
\(d^2u^4+c^2u^2+eu=0\)，至多四元，故此等型维数至少 \(q/4\)，矛盾。这同时杀掉了三份中央作用。取所有正根，因单连性使简单协根为极大环面整余格基，得到 (35.3)。

## 3　形式度

对基室一般内点 \(z\)，\(G_{z,1}\) 恰由 (35.3) 的群生成，因每个正根值严格介于零和一。因此当 \(\operatorname{dep}\pi\ge1\) 时，所有在 \(\pi\) 中出现的 \(I^+\) 不可约维数均达到 §2 的下限。它们来自有限 \(p\) 群，维数是 \(p\) 的幂，因而都被 \(p^f\) 或 \(p^{\max(0,f-2)}\) 整除。

取 P008 的楼 Euler 公式
\[
                  d_\pi=\sum_{[\sigma]}
                       (-1)^{\dim\sigma}
                          \dim V_\sigma/\operatorname{vol}K_\sigma .
\]
可令各面落在该基室闭包中，故全部 \(V_\sigma\) 均为 \(I^+\) 表。每个 \(\operatorname{vol}K_\sigma\) 是两份有限 Weyl 长多项式在 \(q\) 的取值之比，分子分母常数项均一。于是每一项均具有所需的 \(p\) 进整除性，证明 (35.1)。

