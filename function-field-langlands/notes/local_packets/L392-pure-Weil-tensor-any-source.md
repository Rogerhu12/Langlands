# L392　纯 Weil 同头的所有普通输入及有限表的张量规则

沿 L388。令 \(r\) 为有界纯 Weil 头，取 \(R=C_D(r)=C Z(D)\)，\(C=C_K(r)\)，\(S=\pi_0 C\)。记
\[
   \mathcal R_r=\{E\in\operatorname{Rep}_{\rm alg} R:
                                      E|_{C^\circ}=1\}.
\]
它是半单刚性张量范畴，逐个中央权 \(\omega\) 即 \(\operatorname{Rep}(S,\omega|_Z)\)。下述规则取几何方向的 \(T_E^r\)。

## 1　插入的张量与比较

取足够多个 Weil 元同时生成惯性像和一份 Frobenius，允许添任意有限个别的元。对 \(D\) 表 \(W,W'\) 及同时共轭等变的正则矩阵
\[
              f:D^I\longrightarrow {\rm Hom}(W,W')
\]
用 L274 的辅助腿、锚腿、分合腿插入，记所得箭头为 \(\mathcal F_f:T_W\to T_{W'}\)。插入满足
\[
   \mathcal F_{f'f}=\mathcal F_{f'}\mathcal F_f,\qquad
   \mathcal F_{f\otimes f'}=\mathcal F_f\star\mathcal F_{f'},
                                                               \tag{798}
\]
其中 \(\star\) 表 Hecke 函子的卷积，按 Satake 识同。第一式是 L318 §2 的矩阵乘法，非方阵并入直和即可。第二式可由 [MG，定理 6.1–2](https://people.mpim-bonn.mpg.de/scholze/MotivicGeometrization.pdf) 取普适 Weil 参数上两个向量丛同态的张量积。亦可直接给两组插入分配不交辅助腿，在张量积上各自做原分腿算子。对应的 Weil 元重复时取同一元，各自张量相乘，其余箭头由融合自然性在同一修改对应上合成，正得第二式。改变元组时先都拉到并元组上，未用的元以平凡腿补齐。

对具有纯量游程头 \(r\) 的 \(A\) 和 \(E\in\mathcal R_r\)，用 L388 的一份矩阵实现 \(E\subset W\)。记
\[
        T^r_E A=\mathrm{im}\big(p(\mathcal F_f)\mid T_W A\big)
\]
为取广义一，\(p\) 同 L318。若 \(A\) 本是这种直和项，中心标量仍为 \(r\)，因中心作用在 \(T_W A\) 上可先于输入作。两次截取的合成就是一份 \(W\otimes W'\) 上的截取，其闭轨投影像是 \(E\otimes E'\)。确由 (798) 两个幂等的水平合成仍幂等，且其闭轨矩阵正是两个幂等之张量积。

## 2　从泛件出发

置 \(A_0=i_{1,!}g\)。对 \(E\) 不可约，L388 给 \(T_E^r A_0=i_{b,!}\pi_E\)。若同一个 \(E\) 有两份实现，给闭轨上 \(R\) 等变的像之间互逆箭头，延拓后在两端用幂等夹住。两复合与恒等的差都由在闭轨为零的方阵给出。按 L318 §2 的 Cayley–Hamilton，其在几何作用后幂零。两端均为零次不可约的基本开延拓，故标量幂零必为零，得到互逆同构。同理，两种箭头提升给同一个箭头，因其差与逆箭头复合在闭轨为零。

更一般地，对任意截取 \(E\)，将另一份实现取为它不可约直和的实现。互逆箭头提升后的两复合仍为恒等加幂零，故可逆，从而两实现同构。直和模型中闭轨为零的箭头逐个不可约块为零，确异型的普通表示不同或基本层不同，等型就用前段；经这对可逆比较输回即知原实现也如此。得到不依赖实现的全忠实加性函子
\[
            \mathscr A_r:\mathcal R_r\longrightarrow
                        D(\operatorname{Bun}_G,L),
          \qquad E\longmapsto T_E^r A_0 .
\]
全忠实在零次箭头上理解，不是说高次 Ext 为零。标量身份及复合皆由 (798) 降下。结合张量规则，上面的比较给自然同构
\[
          T_E^r\,\mathscr A_r(E')\simeq\mathscr A_r(E\otimes E').
                                                                     \tag{799}
\]
对三次及以上张量，所有结合与置换图在闭轨相同，故在截取像上相同。

## 3　任意普通同头输入

令 \(\pi\) 为分裂 \(G(k)\) 上具有该半单头的任一普通不可约模。它必温和。确按 Langlands 分类从一份温和母件和正实指数作商。母的完整温和参数存在由温结论及 R226。其半单头是有界部分乘权轴，正实扭在母中心，与权轴交换。若高端半单头有界，忠实表中 Frobenius 各权绝对值均为一。每条 \(\mathrm{SL}_2\) 串的两端绝对值相等，故每串平凡，继而由忠实性实扭也平凡。这也说明有界纯 Weil 头下只有零 Deligne 轴的完整温和完成。

于是 L388 给唯一 \(\eta\in\operatorname{Irr}(S,1)\)，使
\(\mathscr A_r(\eta)=i_{1,!}\pi\)；这里 \(\eta\) 延至 \(R\) 用零中央权。对 \(\rho\in\operatorname{Irr}(S,\omega_b|_Z)\) 取 \(R\) 上的中央权 \(\omega_b\) 延拓，则
\[
 \boxed{\quad
   T^r_{\rho,\omega_b}(i_{1,!}\pi)
      \simeq i_{b,!}\left(
          \bigoplus_{\theta\in\operatorname{Irr}(S,\omega_b|_Z)}
             \pi_{\theta,b}\otimes
                  {\rm Hom}_S(\theta,\rho\otimes\eta)\right)[0].
 \quad}                                                             \tag{800}
\]
这就是 (799)。以任一基本层同头不可约为输入也成立，只需在 (799) 将其中央权与 \(\omega_b\) 相加以指定输出层。它是全叠 \(!\) 支撑和零次半单的结论。不需要假定整份 \(T_W\) 对所有 \(W\) 保持基本层或零次，关键是 \(E,E'\) 属于 \(\mathcal R_r\)。
