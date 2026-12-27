# T213　超尖半单头的野惯性中央化 Levi 约束

令 $G$ 为分裂约化群，$K=\widehat G_{\rm der}$，先假定物理中心连通，即 $K$ 单连。取 $p>3$，$p\nmid |W|$，并满足下述文献条件。设任意普通超尖的 Frobenius 半单头为 $\beta$，令
\[
 D_0=C_{\widehat G}(\beta(P_k)),\qquad
 B_0=Z(D_0)^\circ/Z(\widehat G)^\circ.
\]
则 $D_0$ 为连通几何 Levi，且
\[
                      X_*(B_0)^{W_k}=0 .                       \tag{213.1}
\]
其中 $W_k$ 通过 $\beta$ 共轭作用。特别，若 $\beta$ 全像落在一个极大环面，则其野惯性像必在 $Z(\widehat G)$ 中。

## 1　野惯性、Yu 资料与根

取 [Cotner–Feng I §§6–7](https://arxiv.org/pdf/2609.16381v2) 正规化 Yu 资料 $\Psi$，$H=G^0$，以及所附任一 $(T,\theta)\in\mathcal T(\Psi)$。限制 $T(k)_{[x]}$ 上的字到有界子群，再延拓为整个 $T(k)$ 的字，记为 $\tilde\theta$。由 [CF I (7.2.7)](https://arxiv.org/pdf/2609.16381v2#page=37)、[CF II v2 Theorem 10.1.1(1)](https://arxiv.org/pdf/2609.16387v2#page=47) 及 [Li–Huerta Theorem C](https://math.mit.edu/~sdlh/papers/gl_fs.pdf)，有
\[
 \beta|_{I_k}\sim\gamma|_{I_k},\quad
           \gamma={}^{L}j_{T,G}\circ{}^L\tilde\theta .
\]


取代表使惯性相等。这里 $\gamma$ 即使延拓为全 Weil 参数，也只在惯性上同 $\beta$ 比较；没有要求两份 Frobenius 相同。按 [CF I Lemma 7.2.9(2) 及 Lemma 10.1.11(1) 证明](https://arxiv.org/pdf/2609.16381v2#page=36)，$D_0^\circ$ 在 $\widehat T$ 的根系恰为 $H$ 在 $T$ 下的对偶根系，$\gamma(P_k)\subset\widehat T$。

证明 $D_0=D_0^\circ$ 顺便给出为 Levi 的原因。记 $A=\beta(P_k)$，为 $\widehat T$ 的有限 $p$ 子群，指数 $p^a$。令 $W_A$ 为在 $A$ 上逐点恒等的 Weyl 子群。在格 $X=X_*(\widehat T)$ 上取 $X^{W_A}$。每个 $z\in A\subset X/p^aX$ 都可由该子格的向量提升。确对任一提升作 $W_A$ 和，再乘 $|W_A|$ 对 $p^a$ 的逆元。故一条根若在此子格为零，则在 $A$ 为一。反向，若根在 $A$ 为一，根反射属于 $W_A$，根在该子格必为零。取子格内一般向量 $d$，得
\[
               C_{\widehat G}(d)=D_0^\circ.
\]
任一 $D_0$ 元经其单位分量左乘可正规化 $\widehat T$，作用在 $W_A$ 中，故固定 $d$，证得连通性。此证也适用于 $K$ 不单连时的野部。

## 2　外作用

对每个 $w\in W_k$，$\beta(w)^{-1}\gamma(w)$ 中央化 $A$，因此在 $Z(D_0)$ 上作用平凡。


$\gamma$ 对 $\widehat T$ 的作用正是 $T$ 的对偶作用，限制到 $Z(D_0)^\circ$ 即给 $H$ 的对偶中心作用。具体在有理格上，$X_*(Z(D_0)^\circ)_\mathbf Q$ 是 $X^*(T)_\mathbf Q$ 中对 $H$ 全部协根为零的子空间，限制到 $Z(H)^\circ$ 给出同构。限制至 $Z(G)^\circ$ 时同理识别 $X_*(Z(\widehat G)^\circ)_\mathbf Q$。于是 $X_*(B_0)_\mathbf Q$ 与 $Z(H)/Z(G)$ 的有理字符空间为同一 Weil 模。后者各向异性是超尖 Yu 数据的定义条件，得 (213.1)。

若 $\beta$ 落在一个极大环面 $T'$，则 $T'\subset D_0$ 且 $\beta$ 在 $Z(D_0)$ 上作用平凡。由 (213.1)，$D_0$ 中心单位分量等于全群中心单位分量。真 Levi 必有更大的中心维数，故 $D_0=\widehat G$。于是 $A$ 在中心。此结论只用野部，没有用 $\mathcal T(\Psi)$ 的所有环面均椭圆这一过强命题。

## 3　去掉中央野部

若 $\beta$ 取值在 $T'$，则 $W_k^{\rm ab}=k^\times$。在局部互反的任一选定取向下，主单位群 $1+\mathfrak p$ 的像即 $A$。因 $p\nmid |W|$，$Z(\widehat G)$ 的分量群无 $p$ 挠，故 $A\subset Z(\widehat G)^\circ$。用积拆分
\[
          k^\times=\varpi^{\mathbf Z}\times\mathbf f^\times
                                       \times (1+\mathfrak p)
\]
延为取值在对偶连通中心的有限字。它通过 $G_{\rm ab}$ 对应普通一维字。扭逆字保持超尖性及有界性，半单头变为仅剩驯分歧的环面头。

