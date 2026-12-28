# N157　试旋及 $E_6$ 对合的扭迹主项

用 [N156](N156-diagram-Cartan-bound.md) 的群及全部测度记号。取导子为 $\mathcal O$ 的加法字 $\psi$，$\Psi(n)=\psi(\sum_i n_i)$ 取高群全部简单根坐标和。设 $F_0\,dY=P_*(F\,dX)$ 为余不变上的密度，$H=J^\delta$，$c_H=q^{-d}|(H/B_H^-)(\mathbf F_q)|$。则

$$
 \boxed{\quad
 \lim_{m\to\infty}q^{-md}\operatorname{tr}(\pi(f_m)A)=
     \operatorname{tr}(A\mid\pi_{N^+,\Psi})\
          c_H\int_{K_H}\int_{P(\mathfrak b^-)}
                      F_0(h\cdot Y)\,dY\,dh .\quad}               \tag{157.1}
$$

$K_H$ 取概率，右侧内量按轨道坐标的整数环体积一。此处 $h\cdot Y$ 是余不变上的真实作用，若 $p$ 整除图阶，它尤其不能用 $1/\operatorname{ord}\delta$ 的平均投影表示。证明适用任意有限长容许表示，不要求超尖性。

## 一　主室上的精确换元

写 $\mathcal D$ 为简单根的轨道集。在 N156 的余下区域，每轨 $o\in\mathcal D$ 唯一写成

$$
             \lambda_i=m+\nu_o+\varepsilon_i\quad(i\in o),
       \qquad \min_{i\in o}\varepsilon_i=0,\quad \nu_o\ge-\kappa m .
$$

$\varepsilon$ 只取有限多值，且 $a_\lambda^{-1}\delta(a_\lambda)=b_\varepsilon$ 固定。按 P070 (70.2) 的回缩论证，截断指标在这个区域为

$$
          \mathbf1_{\beta(\lambda)\le R-\gamma(k'\sigma)}
$$

其中 $\beta=\sum_i b_i\alpha_i$ 为最高根，$\gamma$ 只取有限多个整数。确取每个 $k'\sigma$ 的各顶点，向正室无穷远回缩到标准公寓，所需的有限多个正幺根经 $a_\lambda$ 一致收缩，故顶点距均按优势向量的最高根计算。按 $\gamma$ 分片，将 $c_\sigma(k'^{-1}y\delta(k'))$ 对 $k'$ 积成 $c_{\sigma,\gamma}(y)$。它对 $t^{-1}y\delta(t)$，$t\in T(\mathcal O)$ 不变，因 $t$ 与全部 $a_\lambda$ 交换。亦对 $t\in a_\lambda^{-1}B^-(\mathcal O)a_\lambda$ 不变，因负根部分一致趋幺。可吸收旗坐标的右 $B^-(\mathcal O)$ 因子。

N156 §三 的必要条件迫所有贡献旗趋近不动旗，故可取该条 §一 的残余胞腔。每个正根轨道在坐标中选一项，令 $L_o$ 为所选项为零的补空间，$L=\bigoplus L_o$。则

$$
       n(y)=n(y_0)n(\varpi^m Z),\qquad
         y_0\in\mathfrak p^d\text{ 逐轨重复},\quad Z\in L,\qquad
                     dy=q^{-m(d_J-d)}dy_0\,dZ.                    \tag{157.2}
$$

确逐高度先扣除已知的混合项，再分解为常向量和补空间，整行列式为单位。由于 $(1-\delta)|_L$ 整同构到根坐标的逐轨和零部分，必要条件又使 $Z\in\varpi^{-\lceil\kappa m\rceil-O(1)}L(\mathcal O)$。这里用 $n(y_0)$ 不动后在第二因子上逐根高归纳。

置 $h=h_0 n(y_0)\in K_H$，换元

$$
       n(\varpi^m Z)^{-1}h^{-1}x h\,\delta(n(\varpi^m Z))
                       =z(\varpi^m Y),\qquad
                         u_\alpha=\varpi^{m-\alpha(\lambda)}Y_\alpha
                                               \quad(\alpha>0).
$$

在 $F$ 内精确可用 $X=\operatorname{Ad}(h)(Y+(1-\delta)Z)$ 代替，因两变量均至多在上述放大格中，误差深度至少 $m-2\lceil\kappa m\rceil-O(1)$。固定 $Z$ 的 Jacobian 绝对值为一。系数内 $u$ 有界，余下负根及环面因子趋幺，故该项成为 $c_{\sigma,\gamma}(n(u)b_\varepsilon)$。非简单正根的 $Y_\alpha$ 一致趋零，亦可在 $F$ 内取零。反向若此近似积分有贡献，$u$ 有界，简单项 $Y_i=\varpi^{\nu_o+\varepsilon_i}u_i$ 在同一放大格内，故 $F$ 的支撑和上述差分同构使 $Z$ 也在该格内，非正根的 $Y$ 有界。因而换元没有漏掉扩大的积分域。所有 Jacobian 合并为

$$
   q^{-md}\, c_Jq^{s_\lambda}\,c_J^{-1}
               q^{-m(d_J-d)}q^{md_J-s_\lambda}=1.
$$


## 二　有限截断的常数项

令 $E_{\sigma,\gamma,\varepsilon}(u)$ 为上面系数沿所有较高正根积分，以下 $u$ 只记简单坐标。定义

$$
     H_h(v)=\int_{P(\mathfrak b^-)}
                     F_0(h\cdot(v+Y))\,dY ,
$$

其中 $v\in k^{\mathcal D}$ 作为简单坐标，高正根为零。积分 $Z$ 恰等于对正根的 $P$ 纤维积分，其余 $P$ 纤维由对 $Y$ 的非正根及环面坐标积分完成。该式也用到 $h$ 在 $\mathfrak j,\mathfrak c$ 上保整格。因而归一迹在 N156 的误差内为

$$
  \sum_{\sigma,\gamma,\varepsilon,h_0}\int_{\mathfrak p^d}
       \sum_{\substack{\nu_o\ge-\kappa m\\
       B(\nu)\le R-m\operatorname{ht}\beta-\gamma-\beta(\varepsilon)}}
         \int H_h\!\left(
             \left(\varpi^{\nu_o}\sum_{i\in o}\varpi^{\varepsilon_i}u_i\right)_o
                         \right)
                 E_{\sigma,\gamma,\varepsilon}(u)\,du\,dy_0 ,       \tag{157.3}
$$

其中 $B(\nu)=\sum_o(\sum_{i\in o}b_i)\nu_o$。

对 $H_h$ 作 Fourier 反演，正变换取负号。写 $z_o=\varpi^{j_o}t_o\ne0$，$t_o$ 为单位。按 $T^\delta(\mathcal O)$ 换元可消所有 $t_o$，因其在各简单轨上可任意独立取值，且与 $b_\varepsilon$ 交换。于是内层余下

$$
    \widehat H_h(z)\,C_{\sigma,\gamma,\varepsilon}(\nu+j),\qquad
    C(\mu)=\widehat E\!\left(
                      (-\varpi^{\mu_o+\varepsilon_i})_{i\in o,o}\right).
$$

$C$ 在某个 $\mu_o<-M$ 时为零，在 $\mu_o>M$ 时该坐标再增大不改。$M$ 对有限表统一。$h$ 所涉 $\widehat H_h$ 只取有限多个紧支函数，故 $j_o\ge-C_0$。按 [P071](P071-truncation-polynomials.md) 的求和可得

$$
      \lim_m q^{-md}\operatorname{tr}(\pi(f_m)A)=
              \sum_{h_0}\int_{\mathfrak p^d}
                 \int_{(k^\times)^{\mathcal D}}
                    \widehat H_h(z)\,D(j(z))\,dz\,dy_0               \tag{157.4}
$$

其中 $D$ 不依赖 $F$，当各 $j_o$ 有共同下界时至多多项式增长。

详言之，删去 $\nu_o$ 的下界仅添 $j_o>\kappa m-M$ 的指数衰减尾，逐 $j$ 只有 $O((1+m+\|j\|)^{|\mathcal D|})$ 项。剩下按 $\mu_o$ 固定在有限段或任取大值分盒，对 $B(\mu)\le b$ 的和是 $b$ 的最终拟多项式，分母因子仅为 $1-x$ 和 $1-x^{\sum_{i\in o}b_i}$。取共同周期 $d_0$，
$R=m\operatorname{ht}\beta+d_0 n$，$C_3m\le n\le2C_3m$，则归一迹等于一份与 $m$ 无关的 $n$ 多项式加一致 $o(1)$。各系数按 $j$ 多项式增长，故绝对可积。由精确迹不依赖 $R$，此多项式是常数。逐 $j$ 的多项式取常数项后按有限表相加即 $D$。

## 三　余不变对偶上的唯一性

置 $U=P(\mathfrak b^-)^\perp\subset\mathfrak c^*$，$U^\times$ 为各简单轨道坐标都非零的开部。对 (157.4) 作较高坐标的 Fourier 反演，如 [P072](P072-twisted-character-leading-term.md)。得到

$$
   \int_{\mathcal X^\times}\widehat F_0(\rho(x))\,a(x)d\Omega,\quad
      \mathcal X^\times=H(k)\times^{B_H^-(k)} U^\times,\quad
         \rho([h,Y])=hY,\quad a([h,Y])=D(j(Y))\ (h\in K_H).
                                                                  \tag{157.5}
$$

这里 $d\Omega$ 在 §一 的不动残余胞腔用 $dy_0\,dY$。这是一份 $H(k)$ 不变量。确 $U$ 在 $T^\delta$ 上的权是全部正限制根各取负号一次，恰抵消 $H/B_H^-$ 的切权行列式，幺根的行列式为一。故在齐空间上有不变密度，以上大胞腔的坐标量由三角平移给出。$a$ 的定义良好，因为 $B_H^-(\mathcal O)$ 在各简单坐标上只作单位缩放。此处**只比较行列式**，未要求 $U\simeq(\mathfrak h/\mathfrak b_H^-)^*$ 为模同构。

把 $U^\times$ 拉回 $\mathfrak j^*$ 后是高群负 Borel 的湮没子且所有正简单坐标非零。所以 $\rho$ 在这个开部的 $k$ 点上单射。确任何第二个旗都给 $J$ 的第二个被湮没的 Borel。按高群 Bruhat 分解，非幺 Weyl 元的一条左下降会使这份 Borel 含有非零简单坐标对应的正根线，矛盾。余下旗相差 $B^-\cap H=B_H^-$。这也说明不能先把不变泛函限制到 $\mathfrak h$，当 $p$ 整除轨道长时这种限制可能在简单坐标为零。

(157.5) 给一份局部有限测度，因 $h\in K_H$ 且各赋值尾的加性量指数衰减。原迹对 $H(k)$ 共轭不变，在线性化极限中保持此不变性。$F\mapsto F_0$ 满射，用线性截面及核上紧支概率即可，所以 $\rho_*(a\,d\Omega)$ 在 $H(k)$ 下不变。由单射，开部内任一紧集的像是紧 Borel 集，原测度亦不变。故局部常值的 $a$ 逐点不变。$T^\delta(k)$ 任意独立缩放各简单值，$a$ 只读这些赋值，故 $a$ 为常数。逆 Fourier 变换给 (157.1) 右边的积分乘此常数。系数 $c_H$ 来自 $dy_0$ 与 $K_H$ 旗概率的比。

## 四　校准为实际 Whittaker 迹

令 $l(X)=\sum_i X_i$ 取所有高简单根坐标的和，用

$$
      F(X)=
      \frac{\mathbf1_{\varpi^{-1}\mathfrak j(\mathcal O)}(X)}
         {\operatorname{vol}(\varpi^{-1}\mathfrak j(\mathcal O))}
                                       \psi(-l(X)).
$$

这里 $l$ 由余不变的各简单坐标和给出。由 §三 同一 Borel 唯一性，$c_H$ 倍积分为 $q^{-2d}$。确 $F_0$ 为余不变相同小球上的带字概率，内层在 $h\bmod\varpi\in B_H^-$ 时给 $q^{-d}$，否则零，前者所占旗概率为 $1/|(H/B_H^-)(\mathbf F_q)|$。

另一方面 $f_m=e_{K_s,\xi_s}$，$s=m-1$，以 $\psi_0(x)=\psi(\varpi^{-1}x)$ 取 [P068 (68.1)](P068-regular-congruence-module.md) 的正则模。其构造与图相容。确各简单值同为 $\varpi^s$ 的 $a_s$ 在 $T^\delta$ 中，简单频率的常值提升在 $A$ 作用后与按余不变矩阵搬运的提升之差，在所有频率上的类皆零。P068 §二 的消失引理使这些差在充分深的投影后为零。因此 (68.3) 上 $A$ 对陪集作 $\delta$ 置换并在 $Q$ 上作实际实施者，正如 P069 §一。陪集按正根坐标为
$(\mathfrak p/\mathfrak p^s)^{d_J}$，图逐轨轮换，故固定陪集数为 $q^{(s-1)d}$。一维字本身不变。把 $\Psi_0$ 与 $\Psi$ 用 $T^\delta$ 搬运，得

$$
      \operatorname{tr}(\pi(f_m)A)
                        =q^{(m-2)d}\operatorname{tr}(A\mid\pi_{N^+,\Psi}).
$$

比较后常数正是所需者，证毕。
