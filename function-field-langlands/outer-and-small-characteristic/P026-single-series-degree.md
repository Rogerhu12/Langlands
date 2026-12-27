# P026　有限约化群上单系列普通诱导的次数障碍

本篇给一个独立的有限群引理。它用 Deligne–Lusztig 的正则元公式恢复表示次数，既不要求良特征，也不限制系列中半单元的阶。它适用于 \(q\) 充分大而 \(p\) 任意小的情形。

令 \(\mathbf G\) 为 \(\mathbf f=\mathbf F_q\) 上连通约化群，\(F\) 为 Frobenius，\(G=\mathbf G^F\)，绝对 Weyl 群阶 \(m\)。令 \(\mathbf H\subset\mathbf G\) 为同绝对秩的连通约化子群，\(H=\mathbf H^F\)。

**定理。** 若 \(\lambda\) 为 \(H\) 的非零表示，所含几何 Lusztig 系列至多 \(b\) 个，而通常有限群诱导
\(\Theta=\operatorname{Ind}_H^G\lambda\)
所含几何 Lusztig 系列至多 \(a\) 个，则 \(q>Q(\mathbf G,a,b)\) 时必有 \(\mathbf H=\mathbf G\)。其中 \(Q\) 只依赖绝对根数据和 \(a,b\)，与表示次数、重数及特征无关。这里不用把 \(\mathbf H\) 假定为 Levi。

## 1　逐环面的 Fourier 延拓

对每个 \(F\) 稳定极大环面 \(\mathbf T\) 和 \(G\) 的类函数 \(\Theta\)，令 \(T=\mathbf T^F\)，
\[
       \Theta_{\mathbf T}(t)=
               \sum_{\chi\in T^\vee}
                    \langle\Theta,R_{\mathbf T}^{\mathbf G}(\chi)\rangle_G
                         \chi(t) .
\]
内积对第一项线性。置 \(\epsilon_{\mathbf G}=(-1)^{\mathrm{rk}_{\mathbf f}\mathbf G}\)。由 [Deligne–Lusztig，Proposition 7.5](https://personal.utdallas.edu/~nxw170830/docs/SLC93/papers/1976%20-%20Deligne%2C%20Lusztig%20-%20Representations%20of%20Reductive%20Groups%20Over%20Finite%20Fields.pdf) 有两个等式
\[
 \begin{aligned}
     \Theta_{\mathbf T}(t)&=\Theta(t) &&(t\text{ 正则半单}),\\
     \Theta(1)&=\frac{\epsilon_{\mathbf G}}{|G|_p}
             \sum_{\mathbf T}\epsilon_{\mathbf T}\,
                             \Theta_{\mathbf T}(1).              \tag{26.1}
 \end{aligned}
\]
第二式为对**全部** \(F\) 稳定极大环面求和。第一式因正则半单元只在一个极大环面内，Steinberg 值为 \(\epsilon_{\mathbf G}\epsilon_{\mathbf T}\)。第二式因 Steinberg 次数为 \(|G|_p\)。本篇不需要这些等式在非半单元处的版本。

若 \(\Theta\) 只含 \(a\) 个几何系列，则 \(\Theta_{\mathbf T}\) 的 Fourier 支撑大小不超过 \(am\)。确各个 \(\chi\) 在对偶环面中对应一个半单点，一份几何系列只允许其中一个绝对 Weyl 轨，同见上文 §5 的几何共轭和 §6 的正交性。

## 2　普通诱导在正则环面上的等式延拓至幺点

若 \(t\in T\) 在 \(\mathbf G\) 中正则，且 \(g^{-1}tg\in H\)，则 \(g^{-1}\mathbf T g\subset\mathbf H\)。因为 \(\mathbf H\) 与 \(\mathbf G\) 同秩，前者包含此元的一份极大环面就是后者的唯一一份。因此普通诱导公式和 (26.1) 给
\[
 \Theta_{\mathbf T}(t)=\frac1{|H|}
   \sum_{\substack{g\in G\\g^{-1}\mathbf T g\subset\mathbf H}}
              \lambda_{g^{-1}\mathbf T g}(g^{-1}tg) .              \tag{26.2}
\]
右式作为整个 \(T\) 上的函数，Fourier 支撑大小不超过 \(bm\)。为看这一点，对 \(\mathbf H\) 中任意一个所用环面作几何对齐。每个系列在所对齐的格中给出一个 \(W_{\mathbf H}\) 轨。把不同 \(g\) 的对齐继续搬到 \(\mathbf T\) 的格，任意两份搬运之差属于 \(W_{\mathbf G}\)。故来自同一 \(\mathbf H\) 系列的字符，全部搬运后至多 \(m\) 个。这里使用同一特征零的素于 \(p\) 幺根识别。也可用较粗计数，每个系列在一份 \(H\) 有理环面共轭类上至多 \(m\) 个选择，同一环面类搬运至多差 \(m\) 个正规化子作用，且 \(H\) 中有理环面共轭类至多 \(m\) 个，得到 \(bm^3\) 的上界。

非正则点在 \(T\) 中的比例不超过 \(C/(q-1)\)。具体在 \(\mathbf T\) 的字格实空间中投影至根张成空间，沿中心方向取核。这是有理的，投影格最短非零长度记为 \(d>0\)，范数取绝对根系自同构群不变。\(F^*\) 在此空间为 \(q\) 乘等距变换。若根 \(\alpha\) 在 \(T\) 上的阶为 \(n\)，则 \(n\alpha\in(F^*-1)X^*(\mathbf T)\)，故
\[
                    n\|\alpha\|\ge(q-1)d .
\]
根超平面的比例即 \(1/n\)。可取 \(C=\sum_\alpha\|\alpha\|/d\)。

在有限交换群上，非零函数若 Fourier 支撑至多 \(M\) 项，则普通支撑比例至少 \(1/M\)，由 Parseval 和 Cauchy–Schwarz 即得。故只要
\(q-1>C(am+bm^3)\)，
(26.2) 两侧的差必恒为零。这一步尤其恢复**非正则**幺点的等式。

## 3　次数矛盾

将 \(t=1\) 的 (26.2) 代入 (26.1)，对每个固定 \(g\) 以 \(\mathbf S=g^{-1}\mathbf T g\) 换标，恰遍历 \(\mathbf H\) 的全部 \(F\) 稳定极大环面。于是
\[
 \Theta(1)=
 \frac{|G|}{|H|}
     \frac{\epsilon_{\mathbf G}\epsilon_{\mathbf H}|H|_p}{|G|_p}
                       \lambda(1).
\]
通常诱导的真实次数却是 \(|G|\lambda(1)/|H|\)。因此 \(|H|_p=|G|_p\)，即正根数相同。同秩连通约化子群有相同维数只能等于原群。定理得证。

这也说明，对任何支撑于有界多个几何系列的非零实际表示，充分大 \(q\) 下必有正则半单元上的迹非零。否则每个 \(\Theta_{\mathbf T}\) 均由同一支撑界恒为零，又由 (26.1) 得次数为零。

