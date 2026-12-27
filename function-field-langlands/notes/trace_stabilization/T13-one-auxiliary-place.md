# T13　提升循环字时只增加一个全分歧好点

以下扩张使每步保留原参数的完整像，给出 cc9b/R1986 的更高次数循环字，在新分歧点满足 cc9b/R2899 允许的当地类型。若只用一般合数循环逼近，出现的额外分歧点可能不满足末项。本稿直接证明所需的选点引理。

设 $F$ 为全常数域 $\mathbf F_Q$ 的全局函数域，$r\ne p$ 为素数，$d=r^A$。设 $r$ 为奇素数，或 $r=2$ 且 $A>v_2(Q^2-1)$。给有限点集 $S$ 和任意连续局部字
$$
                 a_v:F_v^\times\longrightarrow \mathbf Z/d,\qquad v\in S .
$$
则有任意远离指定有限集的一处 $w\notin S$ 和全局 idele 类字
$$
                 a:F^\times\backslash\mathbb A_F^\times\to\mathbf Z/d
$$
在 $S$ 取指定局部值，在 $w$ 惯性满，且在 $S\cup\{w\}$ 外未分歧。**$w$ 的局部惯性阶恰为 $d$**，其剩余域含 $\mu_d$。

## 一　常数域的 Kummer 核

置 $F_0=F(\mu_d)$。自然映射
$$
              F^\times/F^{\times d}\to F_0^\times/F_0^{\times d}
$$
单射。其核是 $H^1(\mathbf F_{Q^f}/\mathbf F_Q,\mu_d)$，$f=\operatorname{ord}_d Q$，由 Hilbert 90。若 $r\nmid Q-1$，则 $(Q-1)$ 在 $\mu_d$ 上可逆，该群为零。若 $r\mid Q-1$，置 $a=v_r(Q-1)$。当 $A\le a$ 不需扩域。否则奇素数或 $Q=1\bmod4$ 时 $f=r^{A-a}$ 且 $v_r(Q^f-1)=A$；$r=2,\ Q=3\bmod4$ 时按所取大 $A$，有 $f=2^{A-v_2(Q^2-1)+1}$，同样 $v_2(Q^f-1)=A$。故范数指数 $(Q^f-1)/(Q-1)$ 的 $r$ 进阶为 $A-a$，在 $\mu_d$ 上的核正是 $(Q-1)\mu_d$。循环上同调公式给出单射。

## 二　指定全局字

设
$$
        V=\{x\in F^\times:v(x)=0\bmod d\quad(v\notin S)\}/F^{\times d}.
$$
由 $S$ 单位和 $S$ 理想类群的有限生成性，$V$ 有限。规定 $c(x)=-\sum_{v\in S}a_v(x)$。由第一节，Kummer 扩张 $F_1=F_0(\sqrt[d]V)$ 在 $F_0$ 上的 Galois 群为 $\operatorname{Hom}(V,\mu_d)$。选定 $\mu_d\simeq\mathbf Z/d$。$F_1/F$ 仍为有限 Galois，故 Chebotarev 可取 $w$ 及上方点使 $w$ 完全分裂于 $F_0$，其算术 Frobenius 在 $F_1/F_0$ 上即 $c$。避开所有固定代表的零极点。于 $w$ 的单位群取字
$$
       u\longmapsto \bar u^{(q_w-1)/d}\in\mu_d\simeq\mathbf Z/d.
$$
此处使用所选上方点给的根的识别。这个字满射，它在 $V$ 上给出的值恰为 $c$，因为算术 Frobenius 在 $d$ 次根上除以原根的值正是该幂剩余符号。

在 $\prod_{v\in S}F_v^\times\times\prod_{v\notin S}\mathcal O_v^\times$ 上，取所有已指定字的和，$S\cup\{w\}$ 外取零。它在与 $F^\times(\mathbb A_F^\times)^d$ 的交上为零，因为这样的主元素必来自 $V$，且各 $d$ 次幂不影响指定值。故可降至 $\mathbb A_F^\times/F^\times(\mathbb A_F^\times)^d$ 的相应开子群。先用 $\mathbf Q/\mathbf Z$ 的可除性延拓到整个商群，该商指数整除 $d$，所以像仍在 $\mathbf Z/d$ 中，连续性由已有开核得到。按全局互反即为所求字。

## 三　杀掉给定有限素于 p 的惯性

取任一有限分歧 $\tau:\Gamma_F\to D$，其中 $D$ 为有限群，$p>|D|$，并给定 $m$ 素于 $p$ 及界 $B$。要构造逐级循环塔，每步真实扩张阶 $n$，且

* $p\nmid n$，有 $\Lambda:\Gamma\to\mathbf Z/(mn)$，模 $n$ 为该实际扩张的字；
* 该步实际域及 $\ker\Lambda$ 对应的更大域限制后，$\tau$ 的算术像和几何像均不变；
* 每步仅在指定的原坏处的上方，以及一处新好点可有分歧。分歧处的支扩张均为完全驯分歧、阶 $>B$；
* 塔顶 $\tau$ 处处未歧。

对原坏处的剩余域可先作若干次未分歧局部扩张。确给定所需局部未分歧度 $r^b$，取 $n=r^a$，$a\ge b$，令 $d=n r^{v_r(m)}$，取 $a$ 使 $n>B$ 且满足第一节的指数条件。在 $\mathbf Z/d$ 上给该点的算术 Frobenius 值 $r^{a-b}$，模 $n$ 得所要未分歧度。在其余指定坏处取零，或逐处指定不同的 $b$。由第二节取全域字，按中国剩余令 $m$ 的素于 $r$ 部字零，得 $\Lambda$。新 $w$ 在 $\ker\Lambda$ 对应域的惯性满，故其惯性已生成全部该域的 Galois 群。$\tau$ 在 $w$ 未歧，故每个 $\Gamma$ 的元与某个 $\ker\Lambda$ 中的元有相同 $\tau$ 值，且可只用 $w$ 的惯性作调整，因此几何像也保留。$w$ 在实际扩张完全驯分歧，阶 $n>B$。新点的剩余域含所需单位根，可挑选当地一致化元使扩张由取 $n$ 次根得到。

对每个需要杀掉的惯性素因子 $r$，取 $b_r$ 使 $r^{b_r}>B$ 且 $v_r(|D|)\le b_r$。在全部原坏处先作未分歧步骤，使所有上方剩余域含 $\mu_{r^{b_r+v_r(m)}}$。所需度是对应剩余基数的乘法阶，它整除 $r^{b_r+v_r(m)-1}(r-1)$，故可由上一段实现。接着逐个 $r$，取 $a\ge b_r$ 仍可任意大，在原坏处的上方统一指定**单位**群满到 $\mathbf Z/d$ 的阶 $r^{b_r+v_r(m)}$ 子群，一致化元取零。模 $n$ 后得完全驯分歧阶 $r^{b_r}$ 的支扩张。其他点如前处理。后续完全驯分歧不改变已安排的剩余域。因 $\tau$ 的惯性像阶素于 $p$，过驯循环商，这些步骤把全部惯性杀尽，新增好点始终未歧于 $\tau$。以上每步的 $\Lambda$ 不要求满到 $\mathbf Z/(nm)$，所需只是其模 $n$ 满及该提升存在。
