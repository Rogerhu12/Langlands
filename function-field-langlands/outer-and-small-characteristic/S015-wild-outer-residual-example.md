# S015　导根系真外型、野分歧、特征二剩余谱中的非自由轨道

[S014](S014-page-transport-and-counterexample.md) 的第一例在导根系分裂时已是非自由轨道。以下将构造改为含真正的 \({}^2A_3\) 槽，并用与其中心相联的余圈形成稳定子。所得两种稳定子迹都在实际剩余离散谱出现。只使用矩阵群尖点对应和 S001–S009 的真实谱论。

## 一　三份二次扩张

取 \(F=\mathbf F_2(t)\)，令
\[
          P=t^2+t+1,\qquad Q_4=t^4+t+1 .
\]
\(Q_4\) 既无一次因子亦不被 \(P\) 整除，故不可约。取常数二次字 \(\epsilon\)，以及右端分别为 \(1/P,\ P/Q_4\) 的两个 Artin–Schreier 字 \(\eta,\sigma\)。因单极位置不同，三字独立。它们的共同拆域 \(L/F\) 有群 \(\Gamma=\mathbf F_2^3\)，每个分解群循环。确在 \(P\) 处，\(\epsilon,\sigma\) 都分裂，第二个因其右端属于极大理想。在 \(Q_4\) 处，\(\epsilon\) 分裂，且
\[
          (t^2+t)(t^2+t+1)=t^4+t\equiv1 \pmod {Q_4}.
\]
故 \(1/P\equiv t^2+t\) 模 \(Q_4\)，Hensel 引理给 \(\eta\) 分裂。其余位置三者都未歧。

## 二　带真图的联结

令 \(K/F\) 为 \(\sigma\) 的二次扩张，\(S_2=\mathrm{SU}_4(K/F)\) 取准裂群。取 S006 §一 的
\(B_2=(S_2\times D_{0,2})/Z(S_2)\)，置
\[
   B=\mathrm{GL}_2\times B_2,\quad
   Q=B/B_{\rm der},\quad D_0=Z(B),\quad
   E=\ker(\widehat Q\to\widehat D_0)
      =\mathbf Z/2\ \oplus\ (\mathbf Z/4)_{\sigma=-1}.
\]
这里 \(K\) 只是二次域。对偶导盖中心第二项由 \(\sigma\) 反号作用。取
\[
             \lambda_1=(\epsilon,2\eta),\qquad
             \lambda_2=(\eta,2(\epsilon+\eta)).
\]
它们是 \(E\) 值余圈，因第二项的二扭被图固定。经 \(H^1(F,E)\hookrightarrow H^1(F,\widehat Q)\) 视为真实字，记其张成为 \(W\)。用引理 9.1 取这两份字和 \(L/F\)，作
\[
       1\to N^2\to R\xrightarrow r Q\to1,\qquad
                 H=B\times_Q R,\quad j:H\to B .
\]
于是 \(H\) 准裂，导群 \(\mathrm{SL}_2\times S_2\)，且 \(Z(H)\simeq D_0\times N^2\)。第二槽的图在 \(Q_4\) 真正野分歧。

局部依赖群
\[
  \Lambda=\{\lambda\in H^1(F,\widehat Q):
   \lambda_v\in\langle\lambda_{1,v},\lambda_{2,v}\rangle\ \forall v\}
\]
恰为
\[
           \{(x,2y):x,y\in\langle\epsilon,\eta\rangle\}.            \tag{71'}
\]
确在 \(D_0\) 上逐处为零，故来自 \(H^1(F,E)\)；再由拆域上的 Chebotarev 从 \(H^1(\Gamma,E)\) 膨胀。写 \(\Gamma=A\times\langle s\rangle\)，\(A=\ker\sigma,\ \epsilon(s)=\eta(s)=0\)。在 \(A\) 上必为同态，第二坐标只能取二扭。取一处 Frobenius 为 \(s\)，由两个给定字在 \(s\) 为零，余圈在 \(s\) 上必为余边界。故可修正为零而不改 \(A\) 上的值。这给所列形式。反向在每个循环分解群生成元上，若 \(\epsilon,\eta\) 同为零无须检验，否则给定两向量已张满 \(\mathbf Z/2\oplus 2(\mathbf Z/4)\)，故所列余圈在该循环群上是两者之和或其中之一或零。于是
\[
               \mathcal K_H=\Lambda/W,\qquad |A_H|=4.
\]
同 S014，\(\nu=(\epsilon,0)\notin W\)。

## 三　严格剩余块

在第一槽取 S014 的 \(\Pi_1,\beta_1\)，自扭群恰为 \(\langle\epsilon\rangle\)。在 \(B_2\) 取实际常数函数。其右平移等型恰为一条线，因为 \(A_{B_2}=0\)。准裂非环面的常数函数有非零真常数项，故在剩余部分。记其实际严格标记为 \(\beta_2\)，由 S001 及 S003 得到。

\(\beta_2\) 没有非幺中央自扭。确在几乎所有好点，它的球 Satake 值为
\[
                 q_v^{\rho}\rtimes\vartheta_v
\]
至统一正负约定，其中 \(\rho\) 是对偶群上的正则半和方向，\(\vartheta_v\) 为图元。若中央有限阶扭后仍共轭，取正幂杀掉图和余圈，搬运者必须中央化一个正则环面元，故属于对偶极大环面。于是该中央差在极大环面上为余边界。它也在 \(\widehat Q_2\) 上为余边界。确 \(1\to\widehat Q_2\to\widehat T_{B_2}\to\widehat T_{S_2}\to1\) 的末环面为伴随对偶的极大环面，特征格有简单根置换基，不动部连通，故不动部末箭头满。遂得几乎处处的局部自扭字均为一；\(Q_2\) 诱导，Chebotarev 给全域为一。任何保持该标记的自扭都有限阶，因沿 \(\widehat Q_2\to\widehat D_{0,2}\) 的像为零。

取 \(\beta_B=(\beta_1,\beta_2),\ \alpha=\widehat j\beta_B\)，次数格按 S014 选取。(71') 和引理 9.1 给
\[
        X_B=Y=\langle\nu\rangle,\qquad X_\beta=1.
\]
故 \(\alpha\) 的局全核轨道和稳定子各有两个元素。S007 的 (32) 将 \(H\) 的全丛严格剩余总空间识别为相应 \(B\) 严格剩余总空间的拉回，\(U_{\kappa_\nu}\) 由 \(M^B_\nu\) 实现。

在该拉回中只取 \(S_2(\mathbb A)\) 平凡的部分。这部分恰为
\[
                        (\Pi_1\otimes 1)|_{H(\mathbb A)}.          \tag{72'}
\]
确任何 \(B_2\) 不可约若对整个 \(S_2(\mathbb A)\) 平凡，因 \(B_2\to Q_2\) 在有理及阿代尔点满，必为 \(Q_2\) 的一份自守字。它的严格标记由常数标记扭该字给出，所以上段迫使该字平凡。第一槽 \(\beta_1\) 的离散来源则只有尖点 \(\Pi_1\) 一份，因为 \(\mathrm{GL}_2\) 的剩余是行列式字，球值不会给不可约二维参数。也可在 (72') 只取第一槽的尖点投影，再由同一理由知无重叠。

在任一地方，\(jH(F_v)\) 是两个槽内子群的直积，第一槽为全群或指数二的行列式核。若 \(\epsilon,\eta\) 在分解群都平凡则显然；否则在循环生成元上两个给定向量张满前述二扭对，故两槽的零条件分离，第二槽可能因反号而给零类。于是 (72') 的限制无重，理由同 S014 §四。\(M_\nu^B\) 的两种符号由第一槽的一个右平移交换。在各符号空间任取一份不可约，因任何额外副本也必对 \(S_2(\mathbb A)\) 平凡，(72') 已经取齐。故仍得到 S014 最后一张表，现在两行均在**特征二、任意 \(\ell\ne2\)、真外型、野分歧和剩余离散谱**的交叉处。
