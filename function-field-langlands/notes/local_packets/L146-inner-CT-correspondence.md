# L146  内型上从腿到母的迹态射

保持 L144–145 的设定。在系数域 \(E\) 上，按每个母自由次数 \(\nu\) 构造与原文 I 所用记法一致的 \({\rm CT}^{\rm geo}_\nu\)。

## 1  光滑性

对 \(H=\mathcal J,\mathcal P,\mathcal M\)，取在好开集上的有界局部修改，目标平凡化约定，在 \(D=d\sum\Gamma_{x_i}\) 上令对应 jet 群为 \(H_D\)，\(d\) 统一取得足够大。Loc 表示有界局部模型按该群作商。定义修正的母栈
\[
 \widetilde{\operatorname{Cht}}_{\mathcal M}=
      \operatorname{Cht}_{\mathcal M}
      \times_{\operatorname{Loc}_{\mathcal M}}\operatorname{Loc}_{\mathcal P}.
\]
则有
\[
 \operatorname{Cht}_{\mathcal P}\xrightarrow{\ \pi_d\ }
        \widetilde{\operatorname{Cht}}_{\mathcal M}
   \longrightarrow\operatorname{Cht}_{\mathcal M},\qquad
   \pi_d\ \text{光滑，维数 }m=\dim\mathcal U_D .                     \tag{352}
\]
给出 [Xue §3.1](https://arxiv.org/pdf/1802.01362) 的论证为何适用。固定局部数据后，\(\operatorname{Cht}_H\to\operatorname{Loc}_H\) 的纤维由带额外 \(D\)-框的目标丛描述。要求其忘 \(D\)-框后等于先按该数据改成源丛再拉回 Frobenius 所得目标丛。前一映射是 \(H_D\)-挠子，后一映射沿局部数据的相对微分为零。
直接作平方零提升更清楚。底上局部数据已提升时，原源丛的 Frobenius 拉回已有规范提升，因为 Frobenius 杀平方零理想。用它作目标，提升目标的 \(D\)-框即得到所需源丛，新源丛的 Frobenius 拉回规范等于目标。框在这里指局部数据的 jet 挠子到目标框挠子的同构。若再给母提升，则取提升框时指定它在 \(\mathcal M_D\) 中的像。由 (348) 这是光滑提升问题，余下的一阶差正是 \(\operatorname{Lie}\mathcal U_D\) 的扭曲。此证也适用于碰撞腿的总除子，不要求逐腿分别有框。由有限表示给 (352)。

## 2  Satake 下降

好处在 étale 局部把 \((\mathcal J,\mathcal P,\mathcal M)\) 同时分裂。过渡函数可取为分裂 \(M/Z(J)\) 的值，因为模板的内作用保持 \(P,M\)。在局部圆盘提升过渡到 \(M\) 后，它就是通常的正环群换框。提升的歧义为 \(Z(J)\)，在两边 Grassmannian 上作用平凡，在相应 Satake 系数及限制同构上也作用平凡。具体可在每个 Schubert 开轨上用常值等变层检查，它的等变结构由普通平凡化给出，中央元作用为恒等；中间延拓后依旧如此。用特征零 Satake 半单性、外积及融合即足够。故 [原文 I 引理 7.3](https://hexagonmath.org/pdf/2611.00398v1) 的限制同构，含 Frobenius 与融合相容及每份母中心权 \(\mu\) 的位移
\[
                     [-n_\mu](-n_\mu/2),\qquad
                n_\mu=\langle\mu,a_P\rangle,
\]
由内下降定义在整个好开集上。对给定母 shtuka，所有位移的 \(n_\mu\) 之和为零，因为 \(\deg a_P\) 的起末值相同。这已足以消除总位移，不需另证任给总权为零的母修改都非空。

## 3  对应与极限

按 Xue (3.21)–(3.23)，先用圆盘模型与 (352) 的光滑迹，再用第二节的局部限制同构，得到
\[
                 \pi_!i^*\mathcal F_{\mathcal J,V}
                   \longrightarrow\mathcal F_{\mathcal M,i^*V}.
\]
此处 \(\pi\) 忘幺根，系数下标中的 \(i:\widehat M\hookrightarrow\widehat J\) 表示对偶包含。光滑迹的 \([-2m](-m)\) 恰与局部模型按 jet 作商引入的幺根维数相配。L145 允许在 \(\Omega(m')\) 上沿大群侧用真拉回在紧支上定义对应。为免符号混淆，\(m'\) 是 (351) 的 Frobenius 界，不是 (352) 的维数。固定母次数时 L144 的有界性给有限型截断，过渡与开延零相容。具体可只在大群侧取增长的有界开部，母像落进某个有界开部后再往极限映；两次换界的相容由真基变换及光滑迹的开限制给出。

修正栈及局部限制对加深 jet 阶数相容。增厚在忘局部框前多出一个光滑幺根 jet 层，(352) 的光滑迹按合成分解，局部商的纯性同构取同一层的逆移位。对应不改。合并腿时在总除子上取足够大阶数，拉回总修改、(352) 和局部限制即为融合后的对应，故与融合相容。

只在几何一般点和一般对角点取这些极限。任一有限个截断只需取有限多个 \(\Omega(m')\) 的交，它们都含这两点及其特化路径。由对应定义在相应开部，故与特化、几何一般点的 Galois 群及对角融合通勤。由 L143 引用的 ind-smoothness 可取特化逆。这既不需要每个有限截断光滑于腿底，也没有取所有 \(m'\) 的无限开交作有限型对应。
