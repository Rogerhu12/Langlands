# L351　\(!\) 几何归诱经过高中心商仍保紧关系

沿 L350。取高端任一基本层 \(b\)，不要求母对象所在分支的 Newton 映到该基本层。固定 \(\pi\) 为 \(G_b(k)/\Xi_G\) 上不可约可容光滑模。对任一 \(Y\in\mathcal C_{M,\Xi_M}^\omega\) 置
\[
 \mathcal L_\pi(Y)=
    {\rm RHom}_{G_b/\Xi_G}
        \bigl(i_b^*{\rm Eis}_{P,!}\,{\rm Tw}_A Y,\pi\bigr).
\]
则 \(\mathcal L_\pi(Y)\) 是完美 \(L\) 复形，带作用环 \(A\)。故
\[
       \mathcal E_\pi(Y)=
         \sum_i(-1)^i\dim_L H^i(\mathcal L_\pi(Y))_{\mathfrak m}
                                                                    \tag{713}
\]
在**所有**紧对象的 Grothendieck 群上为同态。这里下标为 \(A\) 的幺点广义分量，也可取惯常局部化。若 \(Y\) 带额外自同态，则在相容三角形中相应交错迹也可加。本文不假设 \({\rm Eis}_{P,!}\) 在丛叠的所有分支上保可容，只用保紧。

## 1　不除格的保紧定理和系数

使用 [Hamann–Hansen–Scholze, *Geometric Eisenstein series I*, Theorem 3.1.2](https://arxiv.org/abs/2409.07363)，以及同文 Notation、Definition 2.1.7 与 §§2.2、3.1。这一定理对 \({\rm Eis}_{P,!}\) 断言保紧，主定理 1.2.1 (1) 亦有表述。其假设为非阿基米德局部域，适用于等特征；分裂 \(G\) 只用其 quasi-split 证明。

文中脚注 1 说明撰写时一般 \(\mathbf Z_\ell[\sqrt q]\) 代数的六函子形式等待后续动机工作。此处具体取 [Li-Huerta, B.1–4](https://math.mit.edu/~sdlh/papers/hp.pdf) 的 Berkovich 动机基点 étale 实现后换至 \(L\)，与 HHS Notation 所指定的换底一致。有关丛叠的动机结构取 [Scholze, *Geometrization of local Langlands, motivically*, Theorem 3.1](https://people.mpim-bonn.mpg.de/scholze/MotivicGeometrization.pdf)，基点的紧性及层换底见 L315 §2。无需先认同任意钻石上的朴素 \(\ell\)-进 sheaf 范畴，或以取模 \(\ell^n\) 检验有理紧性。

为说明所引范围，可在此换底理论中逐步读 HHS §3.1 的证明。它只需每个 Newton 层的紧对象由开紧诱导生成，有限支持的逐层紧性准则，以及 §2.2 对基本层和 Newton 母的几何归诱公式。前两项由 MG Theorem 3.1 与 L315 §2；后者在基本层是 HHS Proposition 2.2.12，在 Newton 母用 Corollary 2.2.5 的开延拓和图册左伴随公式。后者的图册光滑性是 MG Theorem 3.1 (o)，规范化为模量字和移位不改变紧性。实际群的归诱保紧由 [DHKM Corollary 1.3](https://arxiv.org/abs/2203.04929)。各次换旗的锥只用开闭切除及 HHS Lemma 3.1.5 的支撑下降。因而这些步骤使用的是同一换底后的形式，不用一般非扭系数上尚未证明的任意 \(*\) 推前与换底相容性。

特别该证明不只处理已在母基本层上的可容对象。HHS Claim 3.1.4 以任意 \(b_M\in B(M)\) 及任一同母抛物开始，用 Newton 母把 \(b_M\) 先变为基本，再改变旗；改变旗的误差严格下降。故不能在这一点先删去非基本层，亦无此必要。

## 2　高端中心格

原始 \({\rm Eis}_{P,!}\) 为 \(D(L[\Xi_G])\)-线性。确 \(Z_G(k)\) 同时作用在 \(P,M,G\) 丛的恒等自同构上，两个脚都相容；IC 归一中模量字在 \(Z_G\) 平凡，移位不影响这一作用。L316 §1 的相干作用及逐项 bar 构造给所需线性。因而该函子施于增广模后得到
\[
                     \mathcal C_{M,\Xi_G}\to\mathcal C_{G,\Xi_G}.
\]
它仍保紧。确若 \(q_M,q_G\) 为两边增广自由函子，则新函子将每个 \(q_M(Q)\) 送到 \(q_G({\rm Eis}_{P,!}(Q))\)，此处 \(Q\) 表未换底的紧生成元。两自由函子保紧且把紧生成元送成紧生成元，因为遗忘右伴随保余极限且保守。由厚性即得。这个论证不要求这里的右伴随在母的每个中心方向都保持可容。

合 L350 和 \(i_b^*\) 保紧，(713) 的第一变量在 \(D(G_b/\Xi_G)\) 紧。目标 \(\pi\) 可容，故 \(\mathcal L_\pi(Y)\) 完美。有限维 \(A\) 模的幺点广义分量是正合函子，故交错和给所述同态。特别
\[
       \sum_j a_j[Y_j]=0 \ \text{于 }K_0^\omega(\mathcal C_{M,\Xi_M})
                                      \otimes\mathbf C
            \ \Longrightarrow\quad
                   \sum_j a_j\mathcal E_\pi(Y_j)=0.                 \tag{714}
\]
凡所用中央字在预选格上平凡，目标可换成固定中央字范畴中的 EP，因为剩余中央群紧。上述证明没有在 \(A\) 上先作完备化；在整族上得到有限维后再取幺点才是 (714) 使用的运算次序。
