# R199　把未知的 Frobenius 对应消去，椭圆 Weil 包的总容量

以下只用局部定理。固定 \(k=\mathbf F_q((t))\)，系数经 \(\overline{\mathbf Q}_\ell\simeq\mathbf C\) 比较，\(G\) 分裂中心连通，\(D=\widehat G,\ K=D_{\rm der}\) 单连，\(Z=Z(D)\)，\(B=D/K=\widehat {Z(G)}\)。令 \(p>2,\ p\nmid |W|\)。记 \(\lambda(\pi)\) 为 GLa 的完整**半单**同态类，椭圆指中央化群模 \(Z\) 有限。这里不含幺零算子。

## 1　所用论文的版本

[Li-Huerta，定理 C](https://math.mit.edu/~sdlh/papers/gl_fs.pdf) 给 \(\lambda=\rho_{\rm FS}\)。[Cotner–Feng II，2026-09-29 的 v2](https://arxiv.org/abs/2609.16387v2)，定理 10.2.1 给深度保持及有限纤维，适用于经驯扩张分裂且 \(p\nmid|W|\) 的群。这两项对分裂群的内型也成立，因局部内型经未歧扩张即分裂。该版 §4.1 的 Ansatz 只是对群和自同构的设定，用的是 [Feng v4，定理 9.1.1 及例 9.1.2](https://arxiv.org/abs/2312.12542v4)。不另加早版的模函子性假设。由保持深度，R185 的驯情形可直接在深度零开始。

若 \(\lambda(\pi)\) 椭圆，抛诱相容立即给出 \(\pi\) 超尖。按上述定理 10.2.1 证明所用 Fintzen 穷尽及正规化，任一超尖由正规不可约 Yu 数据 \(\Psi\) 给出。Cotner–Feng II 定理 10.1.1（分歧次数条件由其脚注 18）及 [I](https://arxiv.org/abs/2609.16381v2) Lemma 10.1.11 给
\[
 \lambda(\pi)\text{ 椭圆}\ \Longleftrightarrow\
      \Psi\text{ 非奇异},\qquad
   [\lambda(\pi)|_I]=[\rho^{\rm Kal}(\Psi)|_I]
   \quad\text{在非奇异情形}.
\]
特征零下非奇异数据的 \(\rho^{\rm Kal}\) 只依赖于 \(\pi\)，由 I Lemma 7.2.13、Remark 7.2.14。其向 \(B\) 的投影与 \(\lambda(\pi)\) 的相同。可由两个构造的中央字相容（I §7.2 及 §10.3 末、FS I.9.6）来看。具体地数据的环面字限制为中央字，根对应的修正及 Tits 代表投影至 \(B\) 均为一，环面的互反投到 \(B\) 即中央字的互反。此处不需要断言两个 Frobenius 在 \(D\) 中相配。

## 2　有限切片

给有限惯性同态的共轭类 \(\nu\) 和 \(b\in B\)。对商中固定生成元 \(\mathrm{Fr}\) 取同一个升。置
\[
 E(\nu,b)=\{[\lambda]\ \text{椭圆半单}\mid
         [\lambda|_I]=\nu,\ \lambda(\mathrm{Fr})_B=b\},\quad
 A_\lambda=C_D(\lambda)/Z .
\]
当 \(\nu\) 的投影在惯性不平凡时，换升须相应同时改 \(b\)。集合 \(E(\nu,b)\) 有限。若非空，固定一份 \(\lambda_0\)，把惯性同时摆齐，令 \(C=C_D(\nu)\)。\(C^\circ\) 为环面，可由 Kaletha Lemma 4.1.3，或用半单 Frobenius 保持 \(C^\circ\) 中的一对 Borel 和极大环面，若有导根则轨道和给非零固定方向，与椭圆性矛盾。各 Frobenius 选择在 \(C\lambda_0(\mathrm{Fr})\) 的有限个连通分量中。每个含椭圆选择 \(f\) 的分量内，给定 \(b\) 后只剩 \(\ker(C^\circ\to B)\) 的有限多个连通分量。共轭 \(f\) 的 \(C^\circ\) 轨道为
\[
      (1-\operatorname{Ad} f)C^\circ\cdot f
               =\ker(C^\circ\to B)^\circ f .
\]
确包含显然，且 \(1-\operatorname{Ad} f\) 的核的单位分量恰为 \(Z^\circ\)，其投到 \(B\) 等源。故结论。

## 3　把有限多个惯性切片一起计数

固定的 \(\kappa\) 为野限制共轭类，令 \(P_0\) 为其有限像。以 \(E_P(\kappa,b)\) 表示只规定此野限制和同一 \(b\) 的椭圆参数。它也是有限的。取驯生成元的同一个升，像记 \(t\)，按互反方向选 \(f\) 使 \(ftf^{-1}=u t^q\)，\(u\in P_0\)。取 \(a=|\operatorname{Aut}P_0|\) 则 \(t^a\) 中央化 \(P_0\)，故
\[
 f t^{a|P_0|} f^{-1}=t^{qa|P_0|}.
\]
共轭半单元在极大环面内由 Weyl 群比较，故 \(a|P_0|(q^{|W|}-1)\) 杀 \(t\)。固定 \(\kappa\) 并取同一个驯升后，惯性同态由 \(\kappa\) 与 \(t\) 决定。这些像都是同一个有限群 \(P_0\rtimes\mathbf Z/N\) 的商，动作为所选升给出，\(N\) 为上式的阶界。有限群到特征零约化群的同态模共轭只有有限个，因同态簇有限型而一阶变形群 \(H^1\) 由平均为零，各轨开。现在用第 2 节。

## 4　总容量

对 \(d_\lambda=\#\{\pi\in\operatorname{Irr}G(k):\lambda(\pi)\sim\lambda\}\)，有
\[
     \sum_{E_P(\kappa,b)}d_\lambda
          \le\sum_{E_P(\kappa,b)}\#\operatorname{Irr}A_\lambda .      \tag{199.1}
\]
引用的是 [Kaletha，Supercuspidal L-packets](https://arxiv.org/abs/1912.03274v2) §§3.3–4.5 的集合双射部分，绝不引用 §4.6 草图中的稳定性、泛标号或一般内窥等式。说明应用范围如下。

* 当 \(p\nmid|W|\) 时，所有这些椭圆参数皆 torally wild。由该文 §4.1 特别 Proposition 4.1.8，参数对应于一类环面数据 \((S,\widehat j,\chi_0,\theta)\)。在 §4.2 对可容许嵌入取的所有非奇异 Deligne–Lusztig 包正是非奇异 Yu 数据构造里的那些不可约组成。具体先对固定有理嵌入把 \(\theta\) 的正深部作 Howe 分解，最低项取极大未歧环面的有限 Deligne–Lusztig 成分，再由 §3.4 提到顶层。反向由 Cotner–Feng I §§6.5、7.1–2 的正规化及 \(\mathcal T(\Psi)\)，非奇异数据恰按此环面、字和 Deligne–Lusztig 成分计算 \(\rho^{\rm Kal}\)。两文使用 FKS 修正的 Yu 构造（Kaletha §3.4，Cotner–Feng I §6.5）。这里第 1 节的 \(\rho^{\rm Kal}\) 按 Cotner–Feng I Definition 7.2.12 定义。
* **正深类的统一选择，按 L255–256。** Cotner–Feng I §4.2 脚注 11 特别指出两种 \(\chi''\) 公式可能不同。对每个 \((S,\widehat j,\theta|_{S(k)_{0+}})\) 的稳定同构类任取一份 \(R(S^0,G)\) 的驯 \(\chi^0\)，\(S^0=Z(G^0)^\circ\)，并按同构搬运。搬运良定义，因保正深对的 Weyl 元中央化环面参数的野限制（在驯拆域用范数及主单位互反），故在 \(G^0\) 的 Weyl 群中，固定 \(S^0\)，详 L255。用 Kaletha Definition 4.1.4、Proposition 4.1.8 得一份用于计数的参数。若两份此类参数相同，Definition 4.1.6 的差数据驯，先给相同正深对，因统一选择该差数据遂为一，故给同一完整环面对。正深数据的野限制及中央投影与第 1 节相同，因环面驯裂、根修正在导群内。任取的计数参数不用于下文标号。最低母上的实际有限表示采用 [Cotner Proposition 2.6.2](https://arxiv.org/abs/2609.17060) 的广义 Deligne–Lusztig 组成，重分解只用 Cotner–Feng I Proposition 6.6.3 的正向，详 L256。

* 在 Kaletha (4.8) 取中性内扭，分裂群这一份恰取对偶中心作用平凡的表示。具体，固定 §4.4 所取 \(j_0\)。同一分裂群里的嵌入类由 \(\ker[H^1(k,S)\to H^1(k,G)]\) 给出。按 Tate–Nakayama 与局部 Kottwitz，这正是 \(\pi_0(\widehat S^{W_k})\) 上杀 \(Z\) 的字。再模保持环面字的有理 Weyl 群作用。由 Corollary 4.3.4 的正合列，及 §§4.4–5（特别 Proposition 4.5.1）的逐轨 Clifford 双射，每轨的 Deligne–Lusztig 成员数等于含该轨的 \(\pi_0(C_D(\lambda))\) 不可约表示数。因此总数为 \(\#\operatorname{Irr} A_\lambda\)。这里只取中性纤维，等特征的刚性与环面复形对偶分别用 [Dillery，局部刚性](https://arxiv.org/abs/2008.04472) 及 [Dillery，Proposition 4.1、Theorem 4.2](https://arxiv.org/abs/2611.31675)。后一定理取辅助有限中心为一，正给本处所需的纯内扭并补足 Kaletha §4.5 的扩张比较。即使只用向实际组成集的满射，总数上界仍然成立。

现在将左端的每个实际成员放入上述数据包中，按第 1 节和野部相容，所用数据包都在同一有限指标集。逐包使用上界即得 (199.1)。未用 GLa 对完整椭圆参数的满射，也没有用包内泛件个数。

**后续用法。** 若能对每个 \(\lambda\) 在实际纤维内做出 \(\#\operatorname{Irr}A_\lambda\) 条线性无关的虚特征标，则由 (199.1) 各项均取等。这些行是基，稳定子空间的维数可由其中非平凡的内窥行对稳定行的正交性决定。不需证明两份局部对应逐件相等，也不使用旧稿的泛紧型计数或谱轨分类。
