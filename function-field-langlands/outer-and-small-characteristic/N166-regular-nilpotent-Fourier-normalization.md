# N166　零特征的带字余切积分与 Whittaker 归一

本篇只在零特征非阿基米德局部域 $K$ 上计算一个常数，允许任意剩余特征。后续仅传送正则开片和两份余切积分，不传送指数图、零轨胚的半径、表示或整个 Fourier 转移定理。

## 一　归一与结论

令 $G$ 准裂，取普通内窥资料 $H,s$ 和相应的有理 Borel 钉扎。允许 $s$ 的对偶导单连升有非幺中心交换差。对普通有序列取 [N165](N165-equivariant-leading-cotangent.md) 的字 $\eta$，具体以

$$
          \Delta_0(Y,\operatorname{Ad}(a)X)
                           =\eta(a)\Delta_0(Y,X),\qquad a\in G_{\rm ad}(K)
$$

规定方向。这里 $\Delta_0$ 是去掉判别式的 Lie 代数分裂因子，其在负简单根向量和的 Kostant 截面上为一。该字由单连交换差与 $G_{\rm ad}(K)$ 配对，平凡于 $G(K)$。这也可从分裂不变量的变换直接得到，见下文。若整体读倒数，以下用 $s^{-1}$ 及逆字。取

$$
 V=X^*(T_{G,0})_{\mathbb C}-X^*(T_{H,0})_{\mathbb C},\qquad
                    \Delta_\Psi=\epsilon_L(V,\psi)\Delta_0,
$$

$T_{\bullet,0}$ 为钉扎环面。加字、正简单根系数和负根余向量的约定与 N165 一致。

在 $\mathfrak g$ 取不变非退化对称型 $B_G$。在每个简单因子上规定

$$
  B_G(E_\alpha,F_\alpha)=d_\alpha,\qquad
  [E_\alpha,F_\alpha]=H_\alpha,\qquad
  d_\alpha=\|\text{长根}\|^2/\|\alpha\|^2 .
$$

在中心任取有理非退化型。把型沿共同 Cartan 传给 $H$，记为 $B_H$。用 $Q_\bullet(X)=B_\bullet(X,X)/2$ 及 $B_\bullet$ 自对偶量。归一轨积分为

$$
    I_X(f)=|D(X)|^{1/2}
            \int_{G_X(K)\backslash G(K)} f(\operatorname{Ad}(g^{-1})X)
                                      \frac{dg}{dg_X},
$$

群和环面量由各自 Lie 型给出，匹配环面量相同。函数 $f$ 对应密度 $F=f\,dX$，下端同理。若

$$
        SI_Y(f^H)=\epsilon_L(V,\psi)
                \sum_{[X]}\Delta_0(Y,X) I_X(f)                    \tag{166.1}
$$

在所有匹配强正则 $Y$ 成立，无匹配时为零，则

$$
                      \mathcal D_H^1(F^H)=\mathcal D_G^\eta(F).
                                                                    \tag{166.2}
$$

这里只需双方支在正则开集的情形。允许函数字面上已经乘了 Whittaker 归一因子。辅助中心若需要，可先在 Lie 代数上用其导方向及共同中心，普通辅助出射的光滑字在足小幺邻域为一。

## 二　零点的极限

用 [Kottwitz, *Harmonic analysis on reductive p-adic groups and Lie algebras*, 17.1、17.7](https://www.claymath.org/library/proceedings/cmip04.pdf#page=472) 的 Lie 代数 Shalika 胚与平方缩放。固定强正则 $Y_0$ 和它的各个相配稳定类，取 $Y_r=\varpi^{2r}Y_0$。分裂转移相位在此缩放不变。每份未归一胚的次数为负的轨维数之半，乘上 $|D|^{1/2}$ 后，非正则幂零轨一律在 $r\to\infty$ 消失。以下说明正则幂零项的系数及所用的量。

用 $B_G$ 识别 Lie 和余对偶。轨上以辛形式

$$
        ([u,X],[v,X])\longmapsto B_G(X,[u,v])
$$

的自对偶量取幂零测度。在半单正则点，拉回 $G_X\backslash G$ 正好给 $I_X$ 的量，因为该形式相对于 $B_G$ 的行列式绝对值是 $|D(X)|$。在正则幂零点的一个小片上，伴随商映射光滑，取局部截面穿过该点。群共轭给出沿纤维的固定小坐标球，辛形式无退化。因此对支在该片的测试，固定趋零的半单不变量恰有一个有理轨命中此片，轨积分趋于同一片的幂零积分。每个有理正则幂零轨都有这种片，取每片积分一即可读出系数。

每个有理正则幂零元在唯一一个相反 Borel 的幺根代数中，按 $G_{\rm ad}(K)$ 作用都是
$X_-=\sum_{\alpha\ {\rm simple}} F_\alpha$
的搬运。确先对齐有理旗，再以伴随环面对齐各简单系数，余下由幺部共轭消去，零特征的主三元组按高度给所需满射。取上述截面为相应搬运的 Kostant 截面。按 [Kottwitz, *Transfer factors for Lie algebras*, Theorem 5.1](https://citeseerx.ist.psu.edu/document?doi=682ce937a644d23371917c578d9bd875674fb871&repid=rep1&type=pdf#page=10)，在原截面 $\Delta_0=1$，故在搬运 $a$ 的片上正则幂零系数为 $\eta(a)$。升到单连群后，改变分裂的标架给 $a$ 的中心连接余圈在所用环面中的像，其 Tate 配对就是此字。与 $a$ 的选择无关，因为正则幂零的伴随中央化群是幺群。下端稳定和的系数均为一。

在余切模型，正则开集到正则幂零余轨同构，轨辛量就是规范余切量。可由矩映射对基本向量场的公式直接见，因开轨切空间由这些向量场张成。每旗内缺失的简单频率零超面是零测集。令 $a_d\in T_{G,0,{\rm ad}}(K)$ 有简单值 $d_\alpha$。则 $l$ 由 $B_G$ 对应于

$$
                     \sum_\alpha d_\alpha^{-1}F_\alpha
                              =\operatorname{Ad}(a_d)X_- .
$$

故在正则幂零余轨上，上面的权为 $\eta(a_d)e_\eta$。符号在这里取负简单根和，正 Fourier 核为 $\psi(B_G(X,Y))$，从未借最长 Weyl 元将两种简单根和互换。

## 三　Fourier 及根长

使用 [Kazhdan–Varshavsky (4.1.1)–(4.1.3) 所列的 Waldspurger 定理](https://arxiv.org/pdf/0902.3426#page=18)。这里使用的是零特征上的 Fourier 转移，不使用该文 §4.2 的剩余特征限制下的计算。按该定理
$(\gamma_H/\gamma_G)\widehat f^H$
是 $\widehat f$ 的同规范转移，$\gamma_\bullet=\gamma_\psi(Q_\bullet)$。对这对函数应用第二节得

$$
          \mathcal D_H^1(F^H)=
             \epsilon_L(V,\psi)\frac{\gamma_G}{\gamma_H}
                         \eta(a_d)\mathcal D_G^\eta(F).           \tag{166.3}
$$

若由测度表示函数，$\widehat f$ 用 $B_G$ 自对偶量，恰是 N165 的 $\widehat F$ 通过 $B_G$ 识别后的函数。式中没有两群 Lie 体积之比。

取低 Borel 环面 $T_{H,0}$ 和高群中相配的环面 $R$。后者存在由正则半单 Lie 不变量的 Kostant 截面。两份 Cartan 型相同。根补型若逐根对一律取 $x_\alpha x_{-\alpha}$，按 [Kottwitz, *Reductive groups, epsilon factors and Weil indices*, §§1.3–1.4](https://arxiv.org/pdf/1612.05550#page=3)，两份 Weil 指数比恰为 $\epsilon_L(V,\psi)^{-1}$。因此单长槽已经完成。

说明非单长槽的差。先在其返回域计算。没有外图，每个辅助中心在共同 Cartan 中相消。实际型在短根对上应乘 $d=2$ 或 $3$。若根和负根不共轭，该组是双曲型，指标不变。否则在根对的定义域上是二次范数型乘常数，指标比为该二次字在 $d$ 上的值。这也直接由二次范数的 Gaussian 积分作 $d$ 倍缩放得到。限制标量时 Fourier 积分按迹恢复原域的积分。所有这些二次字相乘正是 Galois 作用使高端正短根变负的符号字在 $d$ 上的值，低端因保正不贡献。这里的符号是带符号置换中各符号的乘积，不包括置换自身的奇偶。

写 $w_\sigma$ 为在高群的 Weyl 群中保持低正根的代表。它将单连对偶升 $t$ 变为 $z_\sigma t$，$z_\sigma$ 为中央差。给定 $z_\sigma$ 时保正代表唯一，因 $t$ 在该单连群中的中央化群连通。故 $G_2,F_4$ 两槽代表为幺。余下有以下两种。

* 物理 $B_n$，对偶导盖 $\mathrm{Sp}_{2n}$。若 $z_\sigma=-1$，按标准坐标把 $t$ 的特征值按逆配对。两组 $1,-1$ 等长，可直接交换。其余不同的逆对若在乘负号下两两置换，可选坐标使两组有序互换。只有 $\{i,-i\}$ 自配的一组须翻号并反序，以保持该组 $A$ 型正根。其长度与 $n$ 同奇偶。短根为 $e_j$，故符号为 $(-1)^n$。变换坐标的 Weyl 共轭不改此字。另一方面短简单根的基本余权为 $\sum e_j$，在余权格模余根格中的类恰为 $n\bmod2$。故此处修正为 $\eta(a_d)$。
* 物理 $C_n$，对偶导盖 $\mathrm{Spin}_{2n+1}$。非平凡交换差在正交投影中是中央化元的非连通分量。向量上的 $-1$ 等型为正偶维，在该 $D$ 块取最后一条坐标反号并以 $+1$ 等型的一条线调行列式。它保持 $D$ 正根，在 $+1$ 等型可取中央反射 $-1$ 调整，故也保持该块的 $B$ 正根。其余逆配对块不动。此代表的旋升交换差为 $-1$，由负空间体积元的变号可见。对 $e_i\pm e_j$ 的短根，一次坐标反号使偶数个正短根变负。故符号为一。短简单根基本余权和为 $(n-1,n-2,\ldots,1,0)$，属于余根格，$\eta(a_d)=1$。

综上
$\gamma_G/\gamma_H=\epsilon_L(V,\psi)^{-1}\eta(a_d)$，且 $\eta(a_d)^2=1$。代入 (166.3) 得 (166.2)。此处 $d_\alpha$ 只在零特征域取值，下一步比较两个余切积分时完全不用把这些数作为正特征中的非零标量。
