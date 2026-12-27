# T349　Fourier 格陪集的有限归约

本条和 T350–351 给出普通容许特征标局部可积性的直接证明。目标是在等正特征可用明确界 \(p>2h\)，\(h\) 为各绝对不可约根系的最大 Coxeter 数，环面取一。T352 给出对有向内窥匹配的推论。本条只处理一个几何归约，不需特征标。

## 一　格的选择

设 \(k\) 为等正特征局部域，\(\mathcal O\) 为整数环，\(\varpi\) 为一致化元，\(q\) 为剩余域大小。令 \(H\) 为连通半单 \(k\) 群，\(V=\operatorname{Lie}H(k)\)，\(\mathcal N\subset V\) 为幂零锥。取 \(p>2h\)。固定极大分裂环面 \(A\) 及其公寓的一个特殊顶点，取其在 \(H(k)\) 的稳定子 \(K\)。对每个含 \(A\) 的抛物 \(P\) 均有
\[
                      H(k)=K P(k)
\]
见 [Waldspurger，I.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FF540ECB59B31AFC0A7874C87F54EE0A/S1474748003000082a.pdf#page=6)。

取 \(V\) 上一份 \(K\) 稳定且按 \(A\) 权分解的 \(\mathcal O\) 格 \(\Lambda\)。这也可由特殊顶点的 Lie 格得到。以下详证存在性，免去整模型选择。令 \(H_{\rm ad}\) 的极大分裂环面 \(A'\) 为 \(A\) 的像，取同一点在 \(H_{\rm ad}(k)\) 的稳定子 \(K'\)。这是紧群，含 \(K\) 的像及 \(A'(\mathcal O)\)，因为中心等源在相应建筑上给同一公寓和同一特殊顶点，而后者的紧环面逐点固定该公寓。取任一格在 \(K'\) 下的轨道之和，轨道因紧性有限。


证明 \(A'\) 在 \(V\) 上的不同权在 \(A'(\mathbf F_q)\) 上仍不同。选含 \(A'\) 的有理极大环面和相对于 \(A'\) 的一个正室，以对应的极小有理抛物选择绝对简单根。记 \(\Delta_0\) 为在 \(A'\) 上消失的简单根。\(X_*(A')_\mathbf Q\) 的一组基是 \(\Delta\setminus\Delta_0\) 上每一星作用轨对应基本余权之和。确在 \(X_*(T)_\mathbf Q\) 上取 Galois 不动即得 \(X_*(A')_\mathbf Q\)。在消去 \(\Delta_0\) 的空间上，Galois 作用与保持所定正根的星作用相同，两者只差 \(\Delta_0\) 的 Weyl 群；反之 Galois 不动向量都被 \(\Delta_0\) 消去。因群为伴随，这些基向量为整余标。任何绝对根或零与这些余标的配对绝对值至多 \(h-1\)，故不同限制之差与某一余标的配对非零且绝对值至多 \(2(h-1)<q-1\)。由 \(A'(\mathbf F_q)\) 上的有限平均，所有权投影保格。得到所需 \(\Lambda\)。

写 \(\|x\|\le1\) 表示 \(x\in\Lambda\)，用该格定义离散极大范数，并令
\[
             \Sigma=\Lambda\setminus\varpi\Lambda .
\]

## 二　幂零方向的压缩

给 \(e\in\mathcal N\cap\Sigma\)。由 [McNinch，命题 6、13、18 和定理 26](https://arxiv.org/pdf/math/0209151) 及 T337 的特征界，有 \(k\) 上的伴随余标 \(\lambda_0\)，使 \(e\) 权为二，且
\[
           \mathfrak h_e\subset\operatorname{Lie}P(\lambda_0).
\]
这里用轨可分及 \(P(\lambda_0)\) 为不稳定抛物，取非负权的约定。以 \(k\) 有理共轭把 \(\lambda_0\) 写成 \({}^g\mu\)，\(\mu\) 在 \(A\) 内。
取 \(g=k_0 p_0\) 为相对于 \(P(\mu)\) 的 Iwasawa 分解。令 \(\lambda={}^{k_0}\mu\)。于是 \(\Lambda\) 按 \(\lambda\) 权直和分裂，且
\[
        e\in V_{\ge2}(\lambda),\qquad
                   V_{>0}(\lambda)\subset [V,e].               \tag{349.1}
\]
确 \(P(\mu)\) 保持权过滤，故有第一式。又 \(P(\lambda)=P(\lambda_0)\)，用非退化 Killing 型取正交补即得第二式。此处没有要求改变后的 \(\lambda\) 仍把 \(e\) 放在纯二次权。

令 \(a=\operatorname{Ad}(\lambda(\varpi))\)，\(\Lambda'=a\Lambda\)，\(L=\Lambda+\Lambda'\)。则 \(\|ae\|\le q^{-2}\)，且 \(L/\Lambda'\) 的一组有限代表可取在 \(V_{>0}(\lambda)\) 中。每个这样的 \(v\) 均能写成
\[
                          v=[u_v,ae].
\]
这是 (349.1) 经 \(a\) 搬运的结果。取 \(\Sigma\) 中 \(e\) 的开邻域 \(B_e\) 足小，使
\[
   \|ax\|<1,\qquad [u_v,ax]\equiv v\bmod\Lambda'
                      \quad(x\in B_e,\ \text{一切 }v).
\]
在 \(H(k)\) 幺点附近取微分为恒等的解析坐标逆 \(b\)。给 \(X=\varpi^{-r}x\)，当 \(r\) 充分大，元 \(g_{v,r}=b(\varpi^r u_v)\) 满足
\[
 \operatorname{Ad}(g_{v,r})\Lambda'=\Lambda',\qquad
 \operatorname{Ad}(g_{v,r})aX\equiv aX+v\bmod \Lambda'.          \tag{349.2}
\]
第一式由格的开稳定子得，第二式由一阶展开，误差在乘 \(\varpi^{-r}\) 后仍为 \(O(\varpi^r)\)。界在 \(B_e\) 上一致，所有 \(g_{v,r}\) 在一个固定紧集。


## 三　对共轭不变泛函的恒等式

设线性泛函 \(U\) 可用于下列有限类型格陪集指标，其值对以上 \(a\) 和 \(\operatorname{Ad}(g_{v,r})\) 的搬运不变。无需预设它在全部 \(V\) 或全部群元上适用。由 (349.2)，
\[
\begin{split}
 U(\mathbf1_{X+\Lambda})
 &= U(\mathbf1_{aX+\Lambda'})
  =\frac1{[L:\Lambda']} U(\mathbf1_{aX+L}) \\
 &=\frac1{[L:\Lambda']}
               \sum_{w\in L/\Lambda} U(\mathbf1_{aX+w+\Lambda}).
                                                               \tag{349.3}
\end{split}
\]
当 \(r\) 充分大，右边各中心范数都严格小于 \(q^r=\|X\|\)。确 \(a x\) 已在 \(\varpi\Lambda\) 内，\(w\) 可在一固定有界集中选择。

在紧集 \(\mathcal N\cap\Sigma\) 取有限子覆盖，记其并的补为 \(E\subset\Sigma\)。则 \(E\) 紧且与幂零锥不交。上述全部压缩只需有限多种 \(a,\Lambda',L\) 和同一大数 \(r_0\)。若另有
\[
         U(\mathbf1_{\varpi^{-r}x+\Lambda})=0
               \qquad(x\in E,\ r\ge r_0),                       \tag{349.4}
\]
增加 \(r_0\) 使 (349.3) 生效，则任一 \(U(\mathbf1_{X+\Lambda})\) 都由有限个 \(\|X\|\le q^{r_0}\) 的陪集值线性给出。只须在每个陪集固定一个代表和一条归约路径，所有系数就与 \(U\) 无关。

特别要注意 (349.3) 中先压缩，再把变小的正权格通过**小有理共轭**恢复到原格，放大的非正权部分最后分拆为原格陪集。由此即使经过任意多步，也始终只需原先这一个格的精度。

