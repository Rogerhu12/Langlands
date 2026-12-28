# P303　连续右伴随与全分支传播的独立核验

核 [N249](N249-elliptic-geometric-neighborhood.md)–[N250](N250-retract-rigidity-over-closed-orbit.md)。取 $\mathcal Q=\mathrm{QCoh}(Z)$ 及 $U,R$ 的**模收缩** $UR\simeq1$。在 N250 的紧生成、保紧及形式仿射等假设下，(250.1) 成立。可用下列更短的局部论证明传播，不必先构造内射包。

## 一　取右伴随后再验点

[AGKRRV I 定理 7.9.13 及备注 7.9.14](https://arxiv.org/pdf/2010.01906v2#page=95) 给相应分支的紧生成元 $F\otimes p^*V$，其中 $F$ 是单位的有限余极限，$V$ 为紧表示。张量为正合，取对偶把有限余极限变成有限极限，故这些生成元可对偶。该处还明确提醒单位本身可以不紧。

若 $U$ 保紧，则 $V=U^{\rm R}$ 连续。确用任一紧生成元 $q$ 取映射，$V$ 与余和的交换归结为 $Uq$ 紧；稳定范畴的正合函子保持余和即保持全部小余极限。对每个可对偶 $a\in\mathcal Q$ 和任意 $b\in\mathcal Q,c\in C$，有

$$
 \operatorname{Map}(b,a\otimes Vc)
 \simeq\operatorname{Map}(U(a^\vee\otimes b),c)
 \simeq\operatorname{Map}(Ub,a\otimes c).
$$

这两个等价诱导的箭头就是模伴随的松约束。按连续性从生成元传到所有 $a$。故该伴随为 $\mathcal Q$-模伴随，单位为张以 $u:\mathbf1\to VU(\mathbf1)=A$，基变时单位和余单位保持三角恒等式。

对域纤维，记收缩同构为 $\alpha:UR\to1$，在 $RU$ 上给乘法 $R\alpha U$。因 $\alpha$ 自然，作用在 $URU R$ 的两种缩并与随后 $\alpha$ 的复合相同。约去这个同构得乘法结合。于是 $B=RU(\mathbf1)$ 的任何域纤维要么零，要么为单位。直接证明如下。取同调为分次向量空间，Künneth 给结合的乘法同构 $m$。结合律及 $m$ 单射给

$$
                     m(x,y)\otimes z=x\otimes m(y,z).
$$

若有非零齐次 $x,y,z$，张量非零，故 $m(x,y)$ 与 $x$ 成比例，$m(y,z)$ 与 $z$ 成比例。任意 $y$ 必为零次。再对任意两非零向量可取两种角色，得其乘积同时与两个因子成比例，故维数一。于是 $U_y=0$ 或 $U_y$ 是等价，真伴随单位 $u_y$ 分别映到零或为同构。这里 $RU$ 并未预设单位。

## 二　完备化给出一般化传播

令 $(S,\mathfrak m)$ 为任意 Noether 局部环，$u_0:S\to A_0$ 为到任意无界复形的箭头，设其剩余域纤维为同构。有限长度分解给每个 $n$ 上

$$
        S/\mathfrak m^n \xrightarrow{\sim}
                   A_0\otimes_S^{\mathbf L}S/\mathfrak m^n.
$$

取同伦逆极限，左边为普通完备化，因为过渡映射满。由 $A_0$ 到右侧逆极限的自然箭头，得到分解

$$
                 S\xrightarrow{u_0}A_0\longrightarrow\widehat S
$$

其复合恰为完备化箭头。由 [Stacks 10.97.3](https://stacks.math.columbia.edu/tag/00MC)，$\widehat S$ 忠实平坦，故张任一 $\kappa(\mathfrak p)$ 后复合仍非零。于是 $A_0$ 在每个素点的纤维非零。全过程没有交换无界张量与逆极限。

回到 $Y_{\rm red}$。每一闭点轨闭包的泛点是指定闭轨上一点的一般化，故上式给该泛点 $A$ 非零。由于轨映射支配这个泛点，拉回常值的等变性使原闭点处也非零，因而 $u$ 在每个闭点为同构。再作一次一般化即及全部素点。用 N250 §四 的有限素过滤，全部域纤维保守；再在带框形式图的每个有界导出项按 N249 §二 用有限 Postnikov 及根基过滤，张约化底仍保守。因此 $u$ 在全部 $Z$ 上为同构。由伴随全忠实和 $UR=1$ 得 $U$ 等价。

## 三　为何保紧不能直接去掉

即使 $Y_{\rm red}$ 有唯一闭轨也有反例。取 $Z=[\mathbf A^1/\mathbf G_m]$，用通常伸缩，唯一闭轨是原点。令 $C$ 为在去掉原点后为零的等变拟凝聚复形，$R$ 为包含，$U$ 为带支撑的局部上同调，则 $UR=1$。记 $S=E[t]$ 带标准分次，作用对象

$$
              B=\operatorname{fib}(S\to S[t^{-1}])
$$

满足 $B\otimes B\simeq B$，在原点纤维为 $E$，开轨纤维为零。可是 $U$ 不保紧。确 $S$ 在分次模中紧，$B$ 是 $S[t^{-1}]/S$ 的移位，后者为 $t^{-n}S/S$ 的滤过并。若 $B$ 在 $C$ 紧，则其恒等态射经某一同移位有限项分解，强迫某个 $t^n$ 在该模上作用为零，与含 $t^{-n-1}$ 矛盾。

因此不能以 $UR=1$ 和闭轨道的一维性直接证明 N250 的全分支结论。实际应用还须另证专化函子在正则分支保紧，或者直接构造连续的模右伴随。
