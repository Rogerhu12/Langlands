# P113　域扭的 Euler 内积与真实无零墙表

沿 [P112](P112-abelian-operator-model.md) 的假设。用 $J_\delta$ 作域实施者，可在每个 $\delta$ 轨道的 $I_\alpha$ 上统一调标量使 $J_\delta^d=1$。确 $\xi^d\in\lambda(W_L)$，其相对 Weyl 元为一，故 $J_\delta^d$ 在每个 $I_\alpha$ 上由母的标量同构诱上。这个标量在 $\delta$ 轨道上相同。乘一份固定逆 $d$ 次根即可，不改变与 $S$ 的合成等式。泛轨道本已为一，保持该处归一。对 P112 §四 的中间母也用相同标量。记

$$
 E=X_*(T)\otimes\mathbf C,\qquad h(s\delta)=|\det(1-s\delta\mid E)| .
$$

取固定中央字 $\omega_L$，即下端标记的中央字经范数提升。用 [P099](P099-cyclic-twisted-euler.md) 的扭椭圆内积，取第一变量共轭线性。

**定理。** 对 $\delta$-不动的 $\chi,\chi'\in\widehat S$，令 $\Theta_\chi$ 是 $V_\chi$ 按上述 $J_\delta$ 扭出的特征标。则

$$
    e_\theta(\Theta_\chi,\Theta_{\chi'})
        =\frac1{|S|}\sum_{s\in S}
                 h(s\delta)\chi(s)\overline{\chi'(s)}.             \tag{113.1}
$$

因而

$$
       \Theta_\chi\longmapsto
                          f_\chi(s\delta)=\chi(s)^{-1}              \tag{113.2}
$$

将整份扭虚行表送到 $S$ 共轭不变的陪集函数，扭椭圆内积恰为加权内积。椭圆限制的维数是椭圆共轭类数。此处用逆字的原因是 P112 的 $S$ 作用直接在诱导模型上，下面 Ext 的第一个变量是来源。

## 1　母超尖的固定中央字 Ext

全部母范畴只固定环境的 $\omega_L$，不固定更大的 $Z(M)(L)$ 字。对母超尖 $\sigma,\sigma'$，有

$$
 \operatorname{Ext}^i_{M,\omega_L}(\sigma,\sigma')
             =\operatorname{Hom}_M(\sigma,\sigma')\otimes\bigwedge^i E .
                                                                    \tag{113.3}
$$

先在幺正超尖上用，所有指定者都是这种。具体地取 $M^0$ 为全部有理次数的核，在 $Z(M)(L)$ 的赋值格中取模 $Z(G)(L)$ 方向的自由补格 $\Lambda$，可为整格有限指数。$M^0 Z(G)(L)\Lambda$ 是有限指数开正规子群。次数核上超尖限制为有限半单且模紧中心投射，见原 L441 (919) 的矩阵系数论证。环境中心已固定，格 $\Lambda$ 上用 Laurent 环的 Koszul 分解，再取有限商不动。共轭在格上平凡，故得到 (113.3)，其中

$$
   \operatorname{Hom}(\Lambda,\mathbf C)=
       \{ \text{$M$ 的未歧字切向，在 $Z(G)(L)$ 上平凡}\}
                                  \simeq E .
$$

末同构在有理格上由 $Z(\widehat M)^\circ=Z(D)^\circ T$ 和交换化给出。此同构对相对 Weyl 搬运等变。乘法为外积，可以在补格的 Koszul 分解上计算。一次类恰由一阶未歧字形变得到，因限制至 $\Lambda$ 是通常的首项导数。

## 2　诱导 Ext 中的两个作用

固定 $\alpha$，写 $\sigma=\sigma_\alpha,\ I_0=I_\alpha$。按归一第一伴随

$$
          \operatorname{Ext}^i_{G,\omega_L}(I_0,I_0)
                  =\operatorname{Ext}^i_{M,\omega_L}(r_P I_0,\sigma).
$$

确两边函子在相应固定字范畴正合，左伴随保投射。几何引理在 $r_P I_0$ 中给 $\sigma$ 恰 $|R|$ 次，其余均为不同的母超尖。按 (113.3) 不同超尖之间全部次数 Ext 为零，故不同同构类的子商组分裂为直和。同名 $\sigma$ 组亦半单，因为其到 $\sigma$ 的 Hom 维数已经是 $|R|$，见 P112 §三 的交织独立性。

设 $i(e)$ 表把 $e\in\bigwedge^i E$ 的超尖扩张逐项归诱所得的扩张。于是

$$
  \bigwedge\nolimits^i E\otimes \operatorname{End}_G(I_0)
         \longrightarrow\operatorname{Ext}^i_{G,\omega_L}(I_0,I_0),
              \qquad e\otimes B\longmapsto i(e)\circ B             \tag{113.4}
$$

是线性同构。确经伴随对应到 $e\circ q_B$，其中 $q_B:r_P I_0\to\sigma$ 为 $B$ 的伴随，遍历全部幺点评价。由同样的几何引理及 (113.3)，不同 $\alpha$ 之间各阶 Ext 全零。

对保持 $\alpha$ 的 $\gamma=s\delta^j$ 有

$$
               J_\gamma\,i(e)\,J_\gamma^{-1}=i(w_\gamma e),       \tag{113.5}
$$

左边含域搬运。先看一次类。在一份未歧参数邻域作标准交织 $J_{Q|P}$，无零墙所以各秩一交织在原点邻域正则可逆。P112 用的正平方根只须在原点取值，在邻域把该值当作常数即可。把这个族在双数点特化，就在两份一阶形变之间给出同构，它在子、商都为同一个 $J_\gamma$，而形变参数按 $w_\gamma$ 改变。域作用本身不改赋值。故 (113.5) 在一次成立，任意次数由 Yoneda 乘法得到。这里不需要任何平方根在全扭环面上单值。


## 3　计算域迹

若 $\chi|_A=\chi'|_A=\alpha$，在 $\operatorname{End}_G(I_0)$ 中以 $p_\chi$ 记 $V_\chi$ 的投影。来源为 $V_\chi$ 的 Ext 在 (113.4) 中等于

$$
                           i(\bigwedge^i E)\,p_\chi .
$$

其靶的 $S$ 作用为

$$
                   J_s\,i(e)p_\chi
                        = \chi(s)i(w_s e)p_\chi .
$$

因此靶再投至 $V_{\chi'}$ 得 $\bigwedge^i E$ 的 $\chi'/\chi$ 等型。两字均域不动，(113.5) 表明 $\theta$ 在该等型上的作用恰是 $w_\delta$。故

$$
  \operatorname{tr}(\theta\mid
          \operatorname{Ext}^i_{G,\omega_L}(V_\chi,V_{\chi'}))
     =\frac1{|S|}\sum_{s\in S}
            \chi(s)\overline{\chi'(s)}
                       \operatorname{tr}(s\delta\mid\bigwedge^i E).
$$

若两字在 $A$ 上不同，左侧为零，右侧在 $A$ 上平均也为零。取交错和并用 P099 即得 (113.1)。作用经有限实正交群，实特征值为 $\pm1$，其余成对，所以行列式已非负。

因为 $S$ 交换，$S$ 共轭类恰是 $S/(1-\delta)S$ 的陪集，不动字给全部 Fourier 基。故 (113.2) 在形式行与整份不变函数间为同构。由 (113.1) 及 P099，椭圆限制的核对应于在 $h>0$ 处为零的函数。局部常值使积分零与点点为零等价。最后，若 $F=\sum c_\chi\Theta_\chi$ 且 $f=\sum c_\chi f_\chi$，则

$$
                 W_\theta(F)=c_1=|S|^{-1}\sum_{s\in S}f(s\delta).
                                                                    \tag{113.6}
$$

由 P112 的泛归一及普通 Fourier 正交即得。此处求和在**全部**陪集上。只有另证 $f$ 在非椭圆点全零后，才能把右边替换为椭圆和。
