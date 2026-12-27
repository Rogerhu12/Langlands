# R176　含分裂中心的无分歧底层，按严格来源总数给上界

记 [Gaitsgory–Lafforgue–Raskin，《The unramified Arthur-Ramanujan conjecture》v1](https://arxiv.org/abs/2612.29494) 为 GLR，使用 §§1.1–1.3、2.3.3、2.4.2–3。只用其 Remark 1.1.2 允许的带撇分支上界。特别不依赖该文所引全部几何局部系统都在等价像内的加强。沿该文的特征假设，另取 \(p>5,\ p\nmid |W|\)。

取分裂 \(G\)，中心 \(Z=Z(G)\) 连通，\(D=\widehat G\)，故 \(D_{\rm der}\) 单连。取度数单射的中央格 \(\Xi\)，及一份处处未歧、算术椭圆、中央投影有限的好点弱类 \(\mathscr E\)，给定完整中心字，和 \(\Xi\) 相合。标签按 Galois 同态的严格 \(D\) 共轭类计数。由 R172 §2 的纯性证明，好处在任一代数表示上纯零。则
\[
 \boxed{\quad
  \dim C_{\rm cusp}(G(F)\Xi\backslash G(\mathbb A)/K)_{\mathscr E}
              \le |\mathscr E|,\qquad K=\prod_v G(\mathcal O_v).
       \quad}                                                        \tag{176.1}
\]
并且结合分裂群椭圆存在性或 R175，每个严格来源在此给恰一维，所有地方只可能为指定的同一球件，处处泛。这个上界独立于把 GLR 的游程与 V. Lafforgue 的严格游程逐算子认同。只在最后一步对**后者**的实际块使用各自非零及和的维数。

## 1　先在全体紧支函数上取球支撑

设 \(A=\operatorname{Exc}(X,D)\) 为 GLR 的坐标环，\(M=C_c(\operatorname{Bun}_G(k))\) 取代数闭系数。GLR §2.4 给每一球代数 \(\mathcal H_v\to A\) 有限，作用就是通常 Hecke 作用。令 \(\mathcal H'\subset A\) 由好点球代数生成，至少包含一个 \(\mathcal H_v\)，故 \(A\) 在它上面也有限。给定系统 \(\chi\) 若未在此因子化就没有这样的特征向量，下设它已有作用。上方的极大理想集合有限。

对每个上方点 \(\beta\)，GLR 的算术局部系统解释给处处未歧半单 Weil 系统。它确能连续延伸到 Galois。几何像是紧的，在任一好点的 Frobenius 在忠实实现中所有特征值为 \(\ell\) 进单位，因与给定 Galois 标记相同。其全部整次幂相对紧，按一次有限系数 Jordan 分解即得。这个次数子群在 \(\mathbf Z\) 有限指数，故整个像相对紧，按 Weil 群的有限商完备化即延到算术基本群。如此 \(\beta\) 属 \(\mathscr E\)。若全套约定差一次 Chevalley 的交换，先对整个表作同一变换，计数相同。沿同一好点弱类的任一半单标记，在伴随表示及中央投影上由 Chebotarev、半单性与原标记线性同构，故亦椭圆且中央投影相同。

GLR 的有限幂零轨道过滤在 \(A_{\mathfrak m_\beta}\) 上只剩零轨。实际上非零轨 \(\mathcal O\) 的分次通过
\(H_\mathcal O=Z_D(\phi_\mathcal O)\)
的算术环作用，映射由半 Tate 中性元移位，GLR (1.10)–(1.14)。这个环在 \(A\) 上有限，见该文 Lemma 2.3.3。若 \(\beta\) 在其像，单个好点的伴随谱就在 \(\mathfrak{sl}_2\) 升降线含 \(q_v,q_v^{-1}\)，违反纯零。对零轨，\(H_0=D\)，系数线平凡，GLR §1.2.2 和 Theorem 1.2.6（或直接用 \(\operatorname{QCoh}\) 的迹）给
\[
               M_{\mathfrak m_\beta}=0\quad\text{或}\quad
               M_{\mathfrak m_\beta}\simeq A_{\mathfrak m_\beta}.
\]
带撇约定至多删掉一整个连通分支。


## 2　模格并不增加这一点的长度

由 GLR §1.3.2 及 [Gaitsgory–Lin–Reeves](https://arxiv.org/abs/2602.11343) §6.3.5，令
\[
              H=Z_D(\beta_{\rm geom}),\qquad
              \alpha=\operatorname{Ad}(\beta(\mathrm{Fr})).
\]
该点所在粗分支是 \(H^\circ\) 模 \(H^1\) 的 \(\alpha\) 扭共轭商，这里 \(H^1\) 指 \(\alpha\) 保持的连通分支的并。\(H^\circ\) 是环面。否则其导群的自同构必有正维不动群，违反 \(Z_D(\beta)^\circ=Z(D)^\circ\)。可在半单自同构情形取稳定 Borel 对，再对简单余根的轨取和。这里可取 Frobenius 的半单代表，因为粗点为半单 Weil 系统，其分量上的闭扭轨有半单代表；或用本题椭圆有限中央投影时算术像闭包对几何像闭包的有限商及 Jordan 分解。

令 \(T=H^\circ\)。先商 \(T\) 给环面
\[
                      A_0=T/(1-\alpha)T .
\]
自然映射 \(Z(D)^\circ\to A_0\) 是等源。确 \(\alpha\) 在 \(T\) 上有限阶（经 \(N_D(T)/C_D(T)\)），且 \(T^{\alpha,\circ}=Z(D)^\circ\)。其余分支作用于 \(A_0\) 均为平移。它们与 \(Z(D)^\circ\) 的乘法可交换，而后者传递。因此粗分支为 \(A_0\) 模某个有限平移群，仍是环面的挠子。

中央平移 \(\xi\in\Xi\) 是有限处中央球 Hecke 元的乘积，故来自 \(A\)，在中心度数扭 \(z^{\deg}\)、\(z\in Z(D)^\circ\) 下，其值乘以
\[
                      (\deg_Z \xi)(z).
\]
式中 \(X_*(Z)=X^*(D)\)，在 \(Z(D)^\circ\) 上的限制格有有限指数。若普通平移取逆，右边也统一取逆。取 \(\Xi\) 的基，由上段的等源性和 \(\deg_Z\Xi\) 满秩，所得粗分支到 \(\operatorname{Hom}(\Xi,\mathbb G_m)\) 的映射是平移后的等源，在特征零有限 étale。故在 \(\mathfrak m_\beta\) 处用 \((\xi-1)_{\xi\in\Xi}\) 取商，其长度至多一。

按中心格取普通余不变得到全体原模格紧支函数，因基向量沿格求和就是商集的基向量。只要上界，即使另取有限中心投影或单个自守平凡扭子部分，也只能减少相应球特征空间。先在 \(\chi\) 局部化，\(A\) 为有限半局部代数，各极大点的模格商为零或长一，故总维数至多上方点数。这里可用模的局部消失判据，或直接把商映到各极大点局部化的直和，该映射单射。尖点的相应球向量在其中，得 (176.1)。这个步骤没有把尖点函子与取余不变相交换。

## 3　达到上界

在任一真实尖点严格块，地方半单相容给同一纯零未歧参数。按 [Gan–Harris–Sawin–Beuzart-Plessis，刊本 Theorem 7.12](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/local-parameters-of-supercuspidal-representations/10EEB98855332F11F5555C45665BBA5F)，地方件为未歧主系的组成。此主系不可约。实际上无根取 \(q_v^{\pm1}\)，而 \(D_{\rm der}\) 单连使半单元中央化群连通，Weyl 稳定子由取值一的根反射生成，应用 Kato 不可约判据。这给唯一球线及唯一指定泛泛函。R175 或 I 的椭圆存在性使每一严格块至少贡献一条球线。有限层尖点空间有限维，亦得这些标签的有限性。上界遂处处取等。用真母中心和伴随不变量排除同弱类真剩余，即得普通离散谱的相同读数。

本条只处理全未歧底层。后续沿次数塔使用的应是这项上界；在顶层之外不把纯幺惯性（容许 \(N\ne0\)）等同于未歧。
