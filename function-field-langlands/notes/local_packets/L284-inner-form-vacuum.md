# L284　指定基本层上的 \(\operatorname{loc}_!\) 真空是实际内型的普通真空

目标是用分裂群 HP 比较读任意平衡的实际内型成员。保留 L271 的 \(D,K,Z\) 及物理中心连通模板，取 \(Y\ne\emptyset\)，其它层全部记在 \(Z_0\supset Y\)。此处点集写 \(Z_0\)，避免和 \(Z=Z(K)\) 混淆。设
\[
          b_v\in B(F_v,G)_{\rm bas}=\pi_1(G)=X^*(Z(D)),
                \qquad\sum_{v\in Y}b_v=0 .
\]
在 \(Y\) 外取 \(b_v=0\)。令 \(J_v=G_{b_v}\)，相应实际内类为 \(h_v\)。\(h_v\) 视作 \(Z\) 上的字，按从中性层送往 \(b_v\) 的表示的中央权读出。若与 T222 的反向约定差全体同时取逆，则对谱作用名字也全体同时取对偶。\(Z\) 上 \(h_v\) 的积为一，反过来任意这样一组 \(h_v\) 都能取上述平衡升。确 \(X^*(Z(D))\to X^*(Z)\) 满射，先随意延拓，再在一处减总和。这里的总和**不乘**点的剩余度数。

## 1　整体基本类

[Kottwitz, Proposition 15.6](https://arxiv.org/abs/1401.5728) 正给这样一组基本类来自 \(b\in B(F,G)_{\rm bas}\) 的充要条件，即总和零。对分裂模板还给唯一性，因为其 (15.12) 可取分裂域本身，增广核 \(X_3(F)\hookrightarrow X_2(F)\) 是交换群直和项，张 \(\pi_1(G)\) 保持单射。对任何内型同一结论也成立，因内作用在 \(\pi_1\) 上平凡。

取 [HP §2.9](https://math.mit.edu/~sdlh/papers/hp.pdf) 的 \(b\) 的一个 Frobenius 共轭代表，缩小 \(U=X-Z_0\) 使其在 \(U_{\bar{\mathbf F}_q}\) 上处处整。记 \(J=G_b\)，则每个完成域上的内型正是 \(J_v\)。在 \(U\) 上是原分裂模型的内扭，逐剩余整盘由 Lang 及光滑提升成为分裂整模型。所得全域内型与用实际伴随内类构造的内型相同，因为伴随群的全局局部核也平凡。这由上段用于其任一内扭即得。改变局部同构只给实际内共轭，按内扭框对齐。

HP §2.9 及其局部版本给交换平方
\[
\begin{array}{ccc}
     \operatorname{Bun}_{G,U}&\xrightarrow{\sim}&
                                      \operatorname{Bun}_{J,U}\\
     \downarrow\operatorname{loc}_{Z_0} &&
                                      \downarrow\operatorname{loc}_{Z_0}\\
     \prod_{v\in Z_0}\operatorname{Bun}_{G,F_v}
            &\xrightarrow{\sim}&
                        \prod_{v\in Z_0}\operatorname{Bun}_{J,F_v}.
\end{array}
\]
下横把指定基本层 \(i_{\boldsymbol b}\) 送到 \(J\) 的中性层。相容性可由 HP 中 \(\operatorname{Isom}\) 双挠子限制到每个盘的外环带直接看出，再作 Frobenius 延拓。对 \(U\) 内任一额外有限点同样适用，故与球 Hecke 相容。这里调整的仅为内扭，物理中心和盘外两端的相对位置均未改变。

于是按 HP Example 2.3、Lemma 2.6 与 Corollary 5.12，得到
\[
       i_{\boldsymbol b}^* \operatorname{loc}_{Z_0,!} L
          \simeq C_c^\infty\bigl(
                       J(F)\backslash J(\mathbb A)/J(\mathcal O_U),L
                              \bigr)[0].                              \tag{563}
\]
实际 \(\ker^1(F,J)=1\) 已由 (15.12) 的局部核描述给出。和 L273 一样在 \(Z_0-Y\) 支持次数格。因为 \(J_{\rm ab}=G_{\rm ab}\)，次数仍有自由平移，取余不变无高次。对 \(Y\) 在中心格以外的地方取椭圆幂等元后，此真空全在实际尖点谱，因一个超尖地方已足够。

## 2　局部谱名字不依基本升

记 \(\omega_v\in X^*(Z(D))\) 为从中性送到 \(b_v\) 的 \(D\) 表所需中央权。它与 \(b_v\) 只差统一的 Kottwitz 方向，记 \(h_v=\omega_v|_Z\)。T225 给
\[
       \widetilde\eta*g_v=\pi^{J_v}_\eta[n_{v,\eta}],
          \quad \eta\in\operatorname{Irr}(S_v,h_v),
          \qquad S_v=C_K(\varphi_v),
\]
其中 \(\widetilde\eta\) 延至 \(C_D(\varphi_v)\) 并取中央权 \(\omega_v\)。若更改 \(\omega_v\) 保持 \(h_v\)，则差来自 \(D/K\) 的一维字。其几何 Hecke 是中心余标的修改，即给原基本丛张一份固定中央丛。此修改可逆、几何纤维为点、无根方向，故不产生平移，且在两边识别实际自同构群。

所以在自然的内型识别下 \(\pi^{J_v}_\eta\) 和 \(n_{v,\eta}\) 都不变。改变所选基本丛同构只作实际有理内共轭，不影响普通名字。该结论也说明逐次改变 \(Y\) 与平衡升时可以使用同一个地方表。

L272 的动机与通常 FS 比较同样适用于 \(b_v\) 至中性的任一央权腿。直接将 (540) 改为
\[
       \operatorname{RHom}_{J_v(F_v),\mathcal O}
          (i_{b_v}^* T_{V^\vee} i_{1!}P_{J_0},(\pi^{J_v}_\eta)^\circ).
\]
首项紧、后项可容由 T225 §3，且这两层都开。逐模层比较仍只用扭系数核，最后在有理椭圆分量上用 \(i_{b_v*}=i_{b_v!}\)。故 L272 (541) 识别这一指定方向下全部实际 \(T_V\) 分次普通重数及局部插入。未依赖内型的任一全球游程分解。
