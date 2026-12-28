# N148　把齐次 Whittaker 积分的专化误差放到主部射影空间

以下用紧支版本的系数。相较于要求微茎本身是一条线，此处保留全部可能的专化误差，便于沿移动腿检测。[N147](N147-G2-meromorphic-Whittaker.md) 使特征二 $G_2$ 的误差有具体载体。

## 一　齐次积分

设 $S$ 为 Hensel 离散赋值谱，$\ell$ 在 $S$ 上可逆，系数 $\Lambda=\overline{\mathbf Q}_\ell$。令 $A/S$ 光滑，$V\to A$ 局部为正权仿射空间，有缩放作用、零截面 $o$ 及权一的光滑函数 $\chi:V\to\mathbf A^1$。所称局部可在 $A$ 的 étale 覆盖上取。写

$$
  H=V(\chi),\quad V^\circ=V-o,\quad
  {\mathbb P}_w V=[V^\circ/\mathbf G_m],\quad
  {\mathbb P}_w H=[(H-o)/\mathbf G_m].
$$

有强等变的有界可构造层 $K$ 对 $S$ 为 ULA。对 $j:\operatorname{pt}\to[\mathbf A^1/\mathbf G_m]$ 的非零开点，取
$\mathscr L=j_*\Lambda$，暂不加移位。记

$$
 W(K)= R\pi_!\big(\bar K\otimes\bar\chi^*\mathscr L\big),\qquad
   \pi:[V/\mathbf G_m]\longrightarrow A .                        \tag{148.1}
$$

横线指下降。它是权一的齐次积分，可在几何两端分别定义。约定
$\Delta(M)=\operatorname{Cone}(M_s\to R\Psi M_\eta)$，$\eta,s$ 在该记号内均取几何点，并相应地对支撑所在总空间施行。用通常 $!$-基变后，有自然三角

$$
 \boxed{\quad W(K_s)\longrightarrow R\Psi_A W(K_\eta)
       \longrightarrow R\pi_{H,!}\big(
                  \overline{\Delta_H(K|_H)}|_{\mathbb P_w H}
                               \big)[-1](-1)\longrightarrow .\quad} \tag{148.2}
$$

$\pi_H:\mathbb P_w H_s\to A_s$ 是投影。此式不需限制 $p$ 与正权的公因数。所有构造对 $K$ 自然，且与保持作用和 $\chi$ 的有限置换相容。

## 二　证明

零截面的普通拉回与专化交换。确对反向缩放作用，不动点为 $A$，吸引集正是零截面，吸引方向双曲局部化为 $o^*$。用 [Richarz 定理 3.3](https://arxiv.org/pdf/1611.01669#page=26)。先在有限系数使用，取等变整格再取极限。若只取几何泛点等变对象，可在有限扩张和有限系数上下降；对有界可构造的 $\ell$ 进对象，取等变叠上的整模型，或沿 [GR §6.2](https://arxiv.org/pdf/2508.02237v1) 的连续版本作此步。故 $o^*K$ 对 $S$ 亦为 ULA。

在 $[o/\mathbf G_m]=A\times B\mathbf G_m$ 上，$\mathscr L$ 的限制为

$$
 \operatorname{Cone}\big(\Lambda[-2](-1)\xrightarrow{c_1}\Lambda\big).
$$

这由通用线丛的零截面 Gysin 得到。这个锥为标架映射
$r:\operatorname{pt}\to B\mathbf G_m$ 的 $r_!\Lambda[1]$，由同一线丛去零后沿丛作紧支推前即知。因此 (148.1) 的零截面贡献正是 $o^*K[1]$，与专化相容。这里没有将 $B\mathbf G_m$ 的全上同调当作有界复形。

再看去零部分。加权射影叠的推前在此与附近圈交换。给出有限抵消的验证。局部写成正权 $w_1,\dots,w_N$ 的仿射坐标，取

$$
    r_V:\mathbf P^{N-1}\to\mathbb P_w V,
          \quad(x_i)\mapsto (x_i^{w_i}).
$$

拉回到去零仿射图是有限平坦满射。设 $D=\prod_i\mu_{w_i}$。泛点或特殊点的每个几何纤维都由 $D$ 的相应几何点传递作用。可在有限扩张后把泛点的根全取齐，取该有限抽象群在整模型上的作用。即使某些根在闭点重合，作用仍传递。于是
$M\simeq(r_{V,*}r_V^*M)^D$
由单位箭头诱导，可按两端的几何茎检查，取不变使用特征零系数。经这个直和项，射影叠上的紧支推前及普通推前一致，且与附近圈交换。具体地先在叠上写该直和项，再用有限态射的固有基变
$R\Psi r_{V,\eta,*}=r_{V,s,*}R\Psi$，
最后用射影空间的固有基变。没有要求 $r_V^*$ 与附近圈交换。对 $\mathbb P_w H$ 也可用闭嵌入后在同一个 $\mathbb P_w V$ 计算。

在 $\mathbb P_w V$ 上由常层 Gysin 三角，张 $\bar K$，得到

$$
   i_{H,*}(\bar K|_{\mathbb P_w H})[-2](-1)
         \longrightarrow\bar K
         \longrightarrow\bar K\otimes\bar\chi^*\mathscr L
         \longrightarrow .
$$

可在光滑图上检查，$\chi$ 光滑保证各纤维的 Gysin 约定相同。中项的专化缺陷为零，第一项由闭嵌入的固有基变控制。故第三项的专化缺陷正是第一项的缺陷移位一。先作射影推前，再用零截面的定位三角及前段的同构，就得到 (148.2)。

## 三　与通常加性字的比较

在正特征取非平凡 Artin–Schreier 字层 $\mathcal L_\psi$，置
$a:\mathbf A^1\to[\mathbf A^1/\mathbf G_m]$。有

$$
                     a_!\mathcal L_\psi\simeq\mathscr L[-1].
                                                               \tag{148.3}
$$

确其在开点上为 $\Gamma_c(\mathbf G_m,\mathcal L_\psi)=\Lambda[-1]$，在整个商叠上紧支上同调为零。另一方面 $\Gamma_c([\mathbf A^1/\mathbf G_m],j_*\Lambda)=0$。例如由反向缩放的收缩公式，沿通用线丛取紧支推前等于零截面 $!$ 限制，后者为零。这里在丛底的光滑图上用收缩即可。故向 $j_*j^*$ 的自然箭头的锥支在 $B\mathbf G_m$ 且紧支上同调为零。这个条件使锥消失，因为对 $B\mathbf G_m$ 上的复形 $M$，

$$
     r^*M[1]\simeq R\Gamma_c(B\mathbf G_m,
                  M\otimes\operatorname{Cone}(c_1)).
$$

右端由 $R\Gamma_c(M)$ 得到，左端的 $r^*$ 保守。于是 (148.3) 成立。按 $a$ 换底即

$$
              W(K_s)\simeq
        R(V_s\to A_s)_!(K_s\otimes\chi_s^*\mathcal L_\psi)[1] .
$$

这一比较只在特殊端用加性字。泛端可用齐次核，或对照原 II 的权二约定计入移位和群核。

## 四　对 N147 的推论

取曲线在 $S$ 上光滑射影，特殊端特征二、泛端特征零。$A=\mathcal S$ 为 N147 的移动除子基，$V=\mathcal Z$，$\chi=\boldsymbol\chi$。按根高取坐标时可在仿射开上取等变坐标。确各逐级加法挠子在仿射基上平凡，取一份截面后其缩放差为一余圈，$\mathbf G_m$ 线性约化故可调成等变。或者将零截面相对余切的齐次基提升到分次函数代数，按权递推，得到同一结论。权一的 $\boldsymbol\chi$ 在相对纤维上为非零线性式，故光滑。

取符合 [P088](P088-relative-Hecke-any-p.md) 条件的族 $\mathcal F$，设 $K=\mathcal q^*\mathcal F$，则 (147.7) 及根标架搬运给 ULA、强等变。由 (147.2) 和 (148.2)，任意齐次 Whittaker 积分的专化误差来自

$$
        \mathbb P_{4,5}(\mathcal P_a\oplus\mathcal P_b)
             \longrightarrow A_s,\qquad
        \mathcal P_a=H^0_{D_a}(\text{至多一阶的 }L_e\text{ 主部}),
        \quad\mathcal P_b=H^0_{D_b}(\text{至多一阶的 }L_h\text{ 主部}).
                                                               \tag{148.4}
$$

这些是 (147.2) 的向量丛。更准确地说，误差是 (148.2) 右端的系数先限制到 (148.4) 再作固有推前。零主部没有任何额外项。此处只用支撑，未假设相对微茎对这些主部局部常值。

若给两个除子的各点排序，令 $y$ 为几何点，先将 $A_s$ 缩小至一个稠密开，使按所有零坐标模式分层的推前上同调局部常值。置换与基底路径复合给这些纤维上的映射。取两色各一个全循环，则在误差的交替迹中，只有以下三种模式可以有贡献

$$
 \begin{array}{c|cc}
        &D_a\text{ 上的主部}&D_b\text{ 上的主部}\\ \hline
       1&\text{处处非零}&0\\
       2&0&\text{处处非零}\\
       3&\text{处处非零}&\text{处处非零}
 \end{array}
$$

确按非零坐标总数作闭过滤，同一层是有限不交和，路径保各模式，置换搬动模式的项迹零。这一论证只用专化和有限置换，适用于任意指定的 $\ell\ne2$。将其用来证明下界，还要计算这三种模式携带的真实系数。
