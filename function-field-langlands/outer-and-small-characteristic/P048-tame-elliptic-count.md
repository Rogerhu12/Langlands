# P048　驯椭圆纯 Weil 包的逐头精确计数

令 \(G/k\) 未歧准分裂，中心 \(Z_G\) 为环面，允许外图，\(k=\mathbf F_q((t))\)。置
\[
       D=\widehat G,\quad K=D_{\rm der},\quad Z=Z(D),\qquad
       X=X_*(T)=X^*(\widehat T),\quad L=\mathbf Z\Phi^\vee,\quad
       \Omega=X/L
\]
其中 \(T\) 为钉扎极大环面。物理中心为环面保证 \(K\) 单连。记 \(\delta\) 为算术 Frobenius 图作用。

**定理。** 设 \(\phi\) 为驯椭圆半单 Weil 标记，允许一般中央字，令 \(u=w\delta\) 为其 Frobenius 在惯性中央化环面上的作用。记
\[
           C=Z_D(\phi),\quad A=C/Z^\delta,\qquad
           X_\delta=\{x\in X:[x]\in\Omega^\delta\}.
\]
则 \(C=\widehat T^u\)，\(A\) 为有限对角化群。以一份超特殊顶点和对偶框固定原点后，有集合双射
\[
  \boxed{\quad
     \{\pi\in\operatorname{Irr}G(k):\phi_\pi\sim\phi\}
                           \ \longleftrightarrow\
              L/(1-u)X_\delta \ \simeq\ X^*(A).
       \quad}                                                     \tag{48.1}
\]
特别每个实际纤维逐头具有 \(\#\operatorname{Irr}A\) 个成员，均为深度零超尖。此处未声明中间的集合标号已经满足内窥归一。任意 \(q,p,\ell\ne p\)，包括坏素数。

## 1　惯性和中央字已决定标记

固定驯惯性生成元，写其像 \(s\in\widehat T\)。若 \(Z_D(s)^\circ\) 有导根，半单 Frobenius 保其一份 Borel 对，对一条简单协根作轨道和，得到导群中的非零固定方向，与椭圆性矛盾。故 \(s\) 正则。由 \(K\) 单连，半单中央化群连通，故 \(Z_D(s)=\widehat T\)。特别 \(s\) 的绝对 Weyl 稳定子平凡，条件
\[
                              u(s)=s^q
\]
唯一指定 \(w\)。\(u\) 在 \(L_\mathbf Q\) 上无不动方向。\(C=\widehat T^u\) 也随之成立。

若另一份半单标记有相同惯性共轭类和中央字，则摆齐 \(s\) 后 Frobenius 值只差 \(\widehat T\) 的左乘。投到 \(D/K=\widehat{Z_G}\)，中央字相容说明两者在商环面上差一份 \((1-\delta)\) 的像。由 \(\widehat T\to D/K\) 满射，先以 \(\widehat T\) 共轭消去此差。余差在 \(\widehat T\cap K\) 内。因 \(1-u\) 在该环面上为等源，仍可由共轭消去。因此这两份标记相同。这里没有把 \(C\) 分成导群不动点与中央不动点的乘积。

由 [P047](P047-unramified-outer-depth-zero.md)，实际纤维内每个成员均深度零。椭圆性与抛诱相容又迫其超尖。因而只须按有限约化上实有的系列计数，并在延拓时指定物理中央字 \(\omega_\phi\)。

## 2　有限配对及顶点

在约化绝对公寓内固定标准基室。记
\(W_a=L\rtimes W,\ \widetilde W=X\rtimes W\)。
在这两群中保留 \(X\) 的整个中央方向，只有作用到约化公寓时才商掉它。标准闭基室的一张相对开面 \(y\) 对应一张 \(\delta\) 稳定的绝对开面。其连通抛物型群及 pro-\(p\) 核记为 \(K_y,P_y\)，有限约化为 \(\mathbf H_y\)，绝对 Weyl 群 \(W_y\) 即 \(W_a\) 的逐点稳定子。

由 [Eteve 定理 4.1.6–7](https://webusers.imj-prg.fr/~jean-francois.dat/enseignement/memoires/theseArnaud.pdf#page=124)，\(\pi^{P_y}\) 中的任一有限不可约必须在环境几何系列 \([s]\) 上。用 [Deligne–Lusztig 几何共轭和正交](https://publications.ias.edu/sites/default/files/Number27.pdf#page=30)，相关的有限环面及其字对由
\[
             b\in W_y\delta,\qquad s'\in W s,\qquad
                         u_b(s')=(s')^q                              \tag{48.2}
\]
模 \(W_y\) 的同时作用给出，\(u_b\) 为线性部。采用算术图作用，有限环面对偶字的固定条件恰为 \(u_b(s')=(s')^q\)，由余格上 \(q u_b-1\) 的对偶商即得。因 \(s'\) 的 Weyl 稳定子平凡，对每份有限几何系列，(48.2) 的扭元唯一到该同轨。相应有限虚特征标平方范数一，取其次数正的符号得唯一不可约 \(\tau_{y,s'}\)。

若 \(s'=a(s)\)，则 \(u_b=a u a^{-1}\)。因此 \(b\) 在约化公寓上只有一个不动点。而相对开面 \(y\) 逐点被 \(b\) 固定，所以它是相对顶点。有限环面模中心各向异性，相应 \(\tau_{y,s'}\) 为尖表示。也可由传递性看出，若出现真有理 Levi 诱导，则同一正则系列能在该 Levi 的极大环面上实现，与 \(u_b\) 无不动方向矛盾。

## 3　紧诱导与交织

固定一份 (48.2) 及对应的 \(\tau\)。若 \(y,z\) 为不同的相对顶点，把它们放入同一相对公寓。\(K_y\cap P_z\) 在有限约化 \(H_y\) 中包含方向 \(z-y\) 所给真抛物的整个幺根。确在未歧分裂模型中，\(\alpha(y)\in\mathbf Z,\ \alpha(z-y)>0\) 的各根群按 \(t^{-\alpha(y)}\) 取常值提升，整个映射对图相容。该方向在相对满秩根系上非中央，故抛物为真。由有限尖性，不同顶点的尖类型没有交织。

对同一顶点，满稳定子模 \(K_y\) 可用 \(\widetilde W^\delta\) 在该点的稳定子模 \(W_y^\delta\) 表示。说明这一描述。用相对仿射 Bruhat 分解，把稳定顶点的元左右乘含于 \(K_y\) 的 Iwahori 元后放入标准正规化群。其作用为 \(X^\delta\rtimes W^\delta\)，有理代表可用不动余标的素元值和有限有理正规化群的升，后者由 Lang 定理于环面给出。模 \(K_y\) 再除去有限约化的相对 Weyl 群 \(W_y^\delta\)。这也适用于在同一标准闭室中搬运两个不同顶点。

若一份满稳定子代表保 \(\tau\)，其线性部必将 \(s'\) 搬到 \(W_y s'\)，故线性部在 \(W_y\) 的线性像内。这里一般正规化群对有限约化的作用在环面上就是该线性部，根群标量的改变不改变有限对偶点。因 \(W_y\) 到线性部单射，相应 \(W_y\) 元本身为 \(\delta\) 固定。除去它后只剩约化公寓上平凡的纯平移，即 \(X_*(Z_G)^\delta\) 的中央素元值。因此 \(\tau\) 在 \(G(k)\) 的全部交织恰为
\[
                                  Z_G(k)K_y .
\]

将 \(\tau\) 在 \(Z_G(k)\cap K_y=Z_G(\mathcal O_k)\) 上的字先任意延拓为中央光滑字。这给 \(Z_G(k)K_y\) 上的一份延拓 \(\tilde\tau\)，其紧诱导不可约超尖。确 Mackey 分解给整个诱导中的 \(\tau\) 等型正是原来一份，任一非零子模有向量经搬运在幺元取值非零，投到这一等型后仍在幺元非零，故生成全模。超尖性也可先取幺正中央字，由支撑模中心紧的矩阵系数看出，其他延拓差未歧中央字，可由环境未歧字实现。

由正向系列相容及中央字相容，这份延拓给出的中央字与 \(\omega_\phi\) 在惯性上相同，所以在 \(Z_G(\mathcal O_k)\) 上相同。这里用了未歧环面的整点是未歧字共同的核。故可改取恰为 \(\omega_\phi\) 的延拓。由 §1 此时紧诱导的标记正是 \(\phi\)。反向每个实际成员含某份上述 \(\tau\)，由 Frobenius 互反即为这一紧诱导。不同数据给相同成员恰在两对被 \(G(k)\) 同时搬运时，由前述交织计算即知。

## 4　仿射共轭计算

先把 (48.2) 放宽为 \(b\in W_a\delta\) 且 \(s'\in Ws\)，仍有同一幂关系，按 \(W_a\) 共同共轭，平移在 \(s'\) 上作用平凡。每个 \(b\) 的线性部椭圆，故有唯一绝对约化不动点。把此点搬入标准闭基室，其中的 \(\delta\) 像也在同一闭基室且在同一个 \(W_a\) 轨。因此该点为 \(\delta\) 不动，且 \(b\in W_y\delta\)。余下搬运恰为 \(W_y\)。故此商已经给出标准闭室内的全部有限配对。

再作 \(G(k)\) 搬运等于除以 \(\Omega^\delta\)。确 \(\widetilde W\) 中保持标准基室的长零子群映至 \(\Omega\) 为同构，因 \(W_a\) 在约化公寓的基室上单传递。该同构对图相容，故每个 \(\Omega^\delta\) 元有 \(\widetilde W^\delta\) 中的长零升，且由 §3 可有理实现。任一有理正规化群搬运都分为此升及一份 \(W_a\) 搬运。因此合并后就是按
\[
                       X_\delta\rtimes W\subset\widetilde W
\]
共同共轭。这个群正规化 \(W_a\delta\)，因为 \((1-\delta)X_\delta\subset L\)。这里未用 \(X^\delta\to\Omega^\delta\) 对任意抽象格的满性，而是由长零升得到所用的实际代表。

最后用 \(W\) 把 \(s'\) 搬回 \(s\)。由 Weyl 自由性，余下只有 \(X_\delta\) 平移。此时 \(b=\lambda u,\ \lambda\in L\)，平移共轭使 \(\lambda\) 加上 \((1-u)X_\delta\)。这给 (48.1) 左边的双射。右边的同构是对角化群的整字格计算
\[
 \begin{aligned}
       X^*(C/Z^\delta)
        &=\ker\bigl[X/(1-u)X\longrightarrow
                                    \Omega/(1-\delta)\Omega\bigr]\\
        &\simeq L/\bigl(L\cap(1-u)X\bigr)
          =L/(1-u)X_\delta .
 \end{aligned}
\]
公式保留全部有限分量，即使 \(Z^\delta\) 不能与导群不动点一起生成 \(C\) 也成立。它给出了原 R199 对野限制平凡切片的逐头等式，且覆盖未歧准分裂外型。

