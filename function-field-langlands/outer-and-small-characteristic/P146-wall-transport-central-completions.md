# P146　用两份诱导中心补全搬运极大 Levi 的真实零墙

本篇证明一个换群引理。它把一个实际极大 Levi 上的反射等价搬到具有同一单连导群的另一份补全上，并精确记录交换商字。后文要用到中央余圈，若只在共同导群上比较，两边的字会一起消失。

## 1　共同群和双向换字

以下群均在局部域 $k$ 上准分裂。令 $M,P$ 有同一钉扎的单连导群 $S$，其物理中心及交换商均为诱导环面。置

$$
   B=M\times_{S_{\rm ad}}P,\qquad
       p:B\to P,\quad m:B\to M,\qquad A_X=X/X_{\rm der}.
$$

则 $B$ 连通，导群为对角 $S$，中心为 $Z(M)\times Z(P)$。确在几何点上同一伴随像可用一份共同导元表达，群概形上从 $S\times Z(M)\times Z(P)$ 模反对角 $Z(S)$ 得 $B$，也可直接对 $S\to S_{\rm ad}$ 作平坦局部提升验证。两核均为诱导环面，两投影在 $k$ 点满。交换商上的

$$
      1\to Z(P)\to A_B\to A_M\to1
$$

按 [P101 §二](P101-induced-centres-all-graphs.md) 的置换格扩张分裂，交换 $P,M$ 亦然。对偶嵌入记为 $j_P,j_M$，它们在导部识别出共同的单连对偶导群 $K=(\widehat B)_{\rm der}$，即 $\widehat{S_{\rm ad}}$。两边的中心 $Z(\widehat X)=\widehat A_X$ 都是环面。特别

$$
 H^1(W_k,\widehat A_P)\longrightarrow H^1(W_k,\widehat A_B)
 \quad\text{及交换两边的映射均单}.                                  \tag{146.1}
$$


给 $P(k)$ 上的幺正离散件 $\rho$，与其 FS 标记相合的完整温参数记为 $\Phi_P$。可取幺正字 $\xi$ 于 $A_B(k)$，使

$$
          p^*\rho\cdot\xi=m^*\sigma,\qquad
          j_P\Phi_P\cdot\hat\xi=j_M\Phi_M .                         \tag{146.2}
$$

这里和下文在每个 $L$ 群的连通部写嵌入，Weil 部分照搬。第二式可换中央余边界后在余圈上取等号。

确在 $\ker m=Z(P)$ 上取 $\xi=\omega_\rho^{-1}$ 并延拓。第一式给不可约 $\sigma$，因模中心为同一伴随群，它仍离散。第二式右边所需参数直接从左边读出。到 $\widehat{Z(P)}$ 的投影在 $SL_2$ 平凡，在 Weil 上按中央字相容是余边界，因此改代表后可落入 $j_M\widehat M$。它有界，半单化的相合性由 FS 的中央商拉回、交换商扭及中央字相容给出。若先只知两份拉回参数共轭，在 $\widehat B=K\widehat A_B$ 中把共轭者拆为两因子，前者已在 $\widehat M$ 中，后者对应中央余边界，再用环面分裂即可。此处并未要求一般半单参数都有温提升，只对给定 $\Phi_P$ 实施。仍可同时把 $\sigma,\Phi_M$ 按 $A_M(k)$ 的任意幺正字改扭，在 $\xi$ 上乘其拉回即可。

## 2　从共同作用读出自扭

令 $w_M,w_P$ 为两群的钉扎自同构，在 $S$ 上诱导相同作用，给出 $w_B$。把表示上的作用取为逆拉回，对偶取相应作用。假设

$$
                 w_M\sigma\simeq\sigma,\qquad
          {\rm Ad}(a)\widehat w_M(\Phi_M)=\Phi_M,\quad a\in K .
$$

若原来 $a\in\widehat M$，可先在 $Z(\widehat M)$ 方向移去一份中央余边界，以下也允许相差这样的余边界。则存在 $A_P(k)$ 的字 $\eta$ 满足

$$
       (w_P\rho)\eta\simeq\rho,\qquad
     {\rm Ad}(a)\widehat w_P(\Phi_P)\cdot\hat\eta=\Phi_P
                        \quad\text{模中央余边界}.                  \tag{146.3}
$$

更精确地，$p^*\eta=w_B\xi/\xi$。确在 (146.2) 第一式施 $w_B$，由等价可知此商字在 $\ker p=Z(M)$ 上平凡，故给出 $\eta$，同时给出第一条等价。第二式施对偶作用及 $a$ 的共轭，消掉 $\hat\xi$ 得 (146.3)，其中 (146.1) 保证没有额外的中央字误差。若相差一份中央余边界，可以直接在 $\widehat A_B=\widehat A_P\times\widehat{Z(M)}$ 上投到第一因子。

多个这样的操作可在 $P$ 上依次复合，不必来自同一份 $M$。每次的扭字按后续自同构搬运。若合成时 $w_P$ 的积在所考察的简单因子补全 $G$ 上为恒等，且对偶合成在该导因子上为 ${\rm Ad}(s)$，$s\in(\widehat G)_{\rm der}$，则所给 $G(k)$ 的实际件被

$$
                    [\,s\Phi_G s^{-1}\Phi_G^{-1}\,]              \tag{146.4}
$$

对应的交换商字固定。这里取逆不影响固定性。将 $s$ 改为同一伴随元的任一升，不改变该类。

## 3　产生第一条等价的判据

令 $M$ 恰为另一准分裂模板 $H$ 的标准极大 Levi，删一枚图固定的绝对简单根 $\alpha$。此时 $w_M$ 取相对反射在 Levi 上的钉扎版本，假设该反射存在。由 $Z(M)$ 诱导，实有理代表和钉扎版本相差 $M(k)$ 内共轭。在 $\operatorname{Lie}\widehat N$ 中考虑 $\alpha$ 系数为一的空间 $W_1$，设其在共同导部不可约。若某个 $P$ 的 $L$ 群表示 $R$ 限于导部与 $W_1$ 同构，则可在 (146.2) 中选取额外的 $A_M(k)$ 字，使

$$
                           W_1\circ\Phi_M \simeq R\circ\Phi_P       \tag{146.5}
$$

只要 $R\circ\Phi_P$ 在 Weil 部分也有界。确将两份导部模识别后，两边实施的导部自同构完全相同，故两种 Weil 作用只差一份幺正字，轴的作用相同。它可通过 $Z(\widehat M)$ 上 $\alpha$ 的取值补偿，因为

$$
                 1\to Z(\widehat H)\to Z(\widehat M)
                                    \xrightarrow{\alpha}\mathbf G_m\to1
$$

分裂。满性见伴随环面中的简单根基，核连通诱导，分裂再用置换格。故若右边含平凡子模，按 [P145 §三](P145-unitary-selftwist-wall.md) 的原链 Plancherel 除子及平方可积零墙判据，必有 $w_M\sigma\simeq\sigma$。这里仍需分别构造第二条对偶等价及其实施者，不能从第一条自动指定实施者。

**使用范围。** 引理容许任意底特征及任意有限图。只用上述原链的交织、FS 相容以及实际给定的温参数，没有对 $H$ 作离散包分类假设。
