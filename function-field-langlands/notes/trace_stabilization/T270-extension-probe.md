# T270　用一个已知张量块辨认所有超尖延拓

补 R250 的末项。这里允许 R252 的 $U\ne1$。仅使用 R251 在当级已识别的非超尖支撑行、R255 的普通酉性和 R266 的三次整性。在椭圆情形可改用 R247。不需要非负融合。

记 $L=C_K(u)^\circ$，$C=C_K(\Phi)$，$S=\pi_0 C$，处于 $C^\circ=Z(L)^\circ=U$ 情形，$\iota$ 在 $L/U$ distinguished。记
\[
 B=C_L(\iota)/U\lhd S,\qquad D_0=Z(L)/U\subset Z(B).
\]
把对偶特征标仍记为普通特征标。设全体实际行是 $\operatorname{Cl}(S)$ 的正交规范基，幺值正，三次内积整。设除去一部分尚待识别的行后，已知行是互异的真实不可约特征标，余下的候选不可约集合为 $\mathcal X$。假定某一 $S$ 共轭轨 $\mathcal O$ 上的 $D_0$ 字的候选，限制到 $B$ 时都只在某个 $\xi\in\operatorname{Irr}(B)$ 的 $S$ 轨道上，且该 $\xi$ 的惯性群 $I$ 等于其 $D_0$ 字的稳定子。这个假设在各连通因子每个中心字至多一个广义 Springer 超尖标签时自动满足。只对 $\mathcal O$ 要求它。

## 1　识别原理

设有 $S$ 的一个已知不可约表 $T$，在 $D_0$ 上为幺，及 $b\in\operatorname{Irr}(B)$ 满足

* $b$ 在 $\xi\otimes T|_B$ 中重数恰一，且 $b\not\simeq \xi$；
* $b$ 被 $I$ 固定；
* 所有 $S$ 的不可约表中含 $b$ 者均已知。

则 $\mathcal X$ 中在 $\mathcal O$ 上的每列均为实际一行。

证明。$b$ 的 $D_0$ 字仍是 $\xi$ 的，故其惯性群也恰为 $I$。对任一候选 $\lambda$ 在 $S$ 上取实现。按 Clifford 理论，等型 $(\lambda|_B)_\xi$ 为真正不可约 $I$ 表。给 $I/B$ 的各陪集选作用在 $\xi$ 上的实施后，此等型写成 $\widetilde\xi\otimes M_\lambda$，后者是 $I/B$ 的不可约射影表，余循环和 $\widetilde\xi$ 相逆。在 $\widetilde\xi\otimes T|_I$ 取 $b$ 等型。由于重数一，这就是 $b$ 的射影实施 $\widetilde b$，余循环与 $\widetilde\xi$ 相同。因此
\[
              \lambda'=\operatorname{Ind}_I^S
                          (\widetilde b\otimes M_\lambda)
\]
为已知不可约表，且每个候选 $\lambda_1$ 满足
\[
        [\bar T\lambda':\lambda_1]=[T\lambda_1:\lambda']
                  =\mathbf1_{\lambda_1=\lambda}.
                                                               \tag{270.1}
\]
确其它 $D_0$ 轨由 $T$ 的条件排除，相同轨只需取 $\xi,b$ 等型，那里正是 $[M_{\lambda_1}:M_\lambda]$。

右侧投影到未识别行空间，正好是一份范数一的真实不可约特征标。三次整性说明投影在未知实际正交基中的各坐标均为整数，故只有一个非零坐标 $\pm1$。幺值正排除负号。证毕。若 $T$ 只是已知虚特征标，也可用在 $\xi\otimes T|_B$ 上出现一次、负部不出现的 $b$，只要正部构成一份实际 $S$ 表。上述探测不需要在低群上先定每个延拓的标号。

