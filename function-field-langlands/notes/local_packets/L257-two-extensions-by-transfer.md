# L257　纯内型下足够的两扩张比较，可直接由相对 Weil 群的一链得出

本条给 [Kaletha](https://arxiv.org/abs/1912.03274v2)（K）Prop 4.5.1 在 R199 中所需的特殊情形。可代替 [Dillery 2611.31675](https://arxiv.org/abs/2611.31675) Prop 4.1。只比较不可约数目，不声称给规范标号。与 [Kaletha 2210.02519](https://arxiv.org/abs/2210.02519) Prop 8.2.1 的证明相近，使用普通纯扭的一对互换元交换子。以下全为等特征亦成立的经典环面局部类域论。

## 1　相对 Weil 群的两个低次公式

局部域 \(k\)，\(S\) 为 \(k\)-环面，\(L/k\) 为分裂 \(S\) 的有限 Galois 扩张，群为 \(\Gamma\)。记
\[
  Y=X_*(S),\quad \widehat S=\operatorname{Hom}(Y,\mathbf C^\times),
 \qquad 1\to L^\times\to W=W_{L/k}\to\Gamma\to1.
\]
下文所有交换群都加性记。用归一截面 \(s_\sigma\) 和因子 \(u(\sigma,\tau)\in L^\times\)，使 \(s_\sigma s_\tau=u(\sigma,\tau)s_{\sigma\tau}\)。一链 \([w,y]\) 的边界取 \(w y-y\)，二链关系为
\[
           [ww',y]=[w,w'y]+[w',y].
\]
这是左模的一种写法。对 \(w=l s_\eta\)，令
\[
  F([w,y])=\sum_{\tau\in\Gamma}\tau\eta y\otimes
                         (\tau l+u(\tau,\eta))\in S(L).
\]

在一循环上，这就是到 \(H_1(L^\times,Y)=S(L)\) 的标准转移（分解 \(s_\tau w\)），其像在 \(S(k)\)。由环面局部类域论它给 \(H_1(W,Y)\simeq S(k)\)。若 \(\phi\in Z^1(W,\widehat S)\) 对应 \(\theta:S(k)\to\mathbf C^\times\)，则
\[
    E_\phi([w,y])=\langle w y,\phi(w)\rangle
\]
在循环上诱导 \(\theta\circ F\)。两式适用任意特征的局部域，参 Dillery §3.2 (4) 后及 §3.3。若互反归一换逆，最后整个交换子取逆，数目不变。

对 \(\lambda\in\ker(N:Y\to Y)\)，令
\[
           X_\lambda(\sigma)=
                 \sum_\tau\sigma\tau\lambda\otimes u(\sigma,\tau).
\]
则 \(X_\lambda\in Z^1(\Gamma,S(L))\)。直接代入 \(u\) 的余循环关系得
\[
    (\sigma-1)F(\mu)=X_{\partial\mu}(\sigma)                \tag{506}
\]
对任意一链 \(\mu\) 成立。确对生成元，含 \(l\) 的和为范数，另用
\[
          u(\sigma,\tau)-u(\sigma,\tau\eta)
                     =\sigma u(\tau,\eta)-u(\sigma\tau,\eta).
\]
因而 \(\lambda\mapsto[X_\lambda]\) 定义于
\(Y_{\Gamma,\rm tor}=\ker N/I_\Gamma Y\)。

这正是 Tate–Nakayama 同构，至多相差统一取负。可以用维数平移检查。嵌 \(Y\) 入诱导格 \(P\)，余格 \(Q\) 自由，取 \(i(y)=\sum_\sigma[\sigma]\otimes\sigma^{-1}y\) 即可。因 \(P_\Gamma\) 无挠，写 \(i\lambda=\partial\mu\)。在 \(Q\) 上 \(\bar\mu\) 是一循环，连结态射 \(H_1(\Gamma,Q)\to\widehat H^{-1}(\Gamma,Y)\) 将它的投影送到 \(\lambda\)。转移后 \(F(\bar\mu)\) 在 \(S_Q(k)\)，其提升 \(F(\mu)\) 的边界由 (506) 正给 \(X_\lambda\)。这就是用 \(H_1(\Gamma,Q)\to\widehat H^0(\Gamma,S_Q(L))\) 上的类域转移同构和两个连结态射定义的 Tate–Nakayama 同构。后一个低次转移也可由 \(H_1(W,Q)\simeq S_Q(k)\) 对 \(H_1(L^\times,Q)_\Gamma\) 和范数取商得到。故 \(x=[X_\lambda]\) 在 \(\widehat S^\Gamma\) 上的字为 \(\langle\lambda,-\rangle\)，至多统一取逆。

## 2　计算交换子

令 \(A\subset\operatorname{Aut}_k S\) 有限，保持 \(x\) 和 \(\theta\)。选
\[
   \partial\mu_a=(a-1)\lambda,\quad p_a=F(\mu_a),\qquad
       (a-1)\phi(w)=(w-1)q_a,\quad q_a\in\widehat S.
\]
由 (506)，\((a-1)X_\lambda(\sigma)=(\sigma-1)p_a\)。故在扭群 \((S\rtimes A)^{X_\lambda}\) 中 \(p_a\rtimes a\) 是 \(k\)-有理提升，\(q_a\rtimes a\) 亦为 \((\widehat S\rtimes A)^\phi\) 中的提升。

若 \(a,b\) 交换，物理侧交换子为
\[
       (1-b)p_a+(a-1)p_b=F((1-b)\mu_a+(a-1)\mu_b).
\]
括号内为循环。以对偶作用取 \(a\chi=\chi\circ a^{-1}\)，则
\[
 E_\phi((a-1)[w,y])
   =\langle w y,(a^{-1}-1)\phi(w)\rangle
   =-\langle\partial[w,y],q_{a^{-1}}\rangle.
\]
所以经 \(\theta\) 的物理交换子为
\[
 \begin{aligned}
   &\langle(a-1)\lambda,q_{b^{-1}}\rangle
                    -\langle(b-1)\lambda,q_{a^{-1}}\rangle\\
   &\qquad=\langle\lambda,(1-b^{-1})q_{a^{-1}}
                                      +(a^{-1}-1)q_{b^{-1}}\rangle .
 \end{aligned}                                                     \tag{507}
\]
右边正是经 \(x\) 的对偶侧交换子取 \(a^{-1},b^{-1}\)，至多取逆。在交换对生成的群上交换子为双字，同时取逆不改变其值。

## 3　由半直积回到 K 的两扩张

在 K §4.5 的最低母中，取 \(A\) 为稳定 \(\theta\) 和 \(x\) 的有理 Weyl 群。物理侧原来在 \(j_0\) 的正规化子有理提升存在，基扩张经 \(\theta\) 推出是分裂的（K Lemma 4.5.6）。对偶侧用不含 \(\phi\) 扭的第二个作用取提升，基扩张经 \(x\) 推出也是分裂的（K Lemma 4.5.3 和 Cor 4.5.5）。这些结论在等特征的适用见 Dillery Thm 4.2 前后。

在两侧既有的提升前分别乘 \(p_a,q_a\)，得到扭后的提升。对应二余循环等于原基扩张余循环乘上 §2 半直积的扭余循环，其原因是共轭在核上正作 \(a\)。原基扩张推出分裂，故交换子只剩 (507)。

最后，对有限群的任意乘子，扭群代数中心维数就是在每个中央化元下交换子为一的共轭类数。确每个共轭类张成一个单项表示，中心即其不变空间，沿稳定子检查给一维或零。复扭群代数半单，中心维数等于不可约数目。因此即使不追踪 (507) 的整体互反取逆，仍给 K (4.9)、(4.10) 所需的数目相等。这一步本身不要求 \(A\) 交换，也无需固定非中性刚性 \(\dot Z\)。
