# P294　全体交换差的同一地方角色与全域 Morse 模

在 [N240](N240-Shapiro-for-ordered-rows.md) (240.3) 的比较中，地方刚性修正可同时写成群的一个角色。由此得到真模比较，适用于非对角的全部精细升。采用 [N191](N191-elliptic-dimension-all-p.md) §二 的逆迹方向。局部真模和 IC 的输入与 N191 一致。只比较全域椭圆参数的有限群在地方的限制。

## 一　先取同一份环面

记上域 $k$ 和下域 $F$ 的 [S013](S013-refined-centralizers.md) (63) 群为 $P_k,P_F$，导盖中心为 $E_k,E_F$。用同一全域 Shapiro 框，

$$
   \Delta:P_k\longrightarrow P_F,\quad s\mapsto(s)_i,\qquad
   P_F=E_F\Delta P_k,\quad \Delta P_k\cap E_F=\Delta E_k.
$$

选**一个固定全域槽** $i_0$，坐标投影给满同态
$\rho:P_F\to P_k$，且 $\rho\Delta=1$ 为恒等映射。对每个与 (63) 相容的有效群 $S_k=b_k^{-1}(Z)$ 取 $S_F=\rho^{-1}(S_k)$。特别允许在上域先按 [S009](S009-torus-for-one-twist.md) 饱和再限制标量的群，如 [S011](S011-one-simple-slot.md) §四。未把下域各地方作用在全部上方分量上同时为幺的条件误作逐分量为幺。

在 $k$ 上用 [P290](P290-preserving-global-class.md) 同时处理全部

$$
     c_s(\gamma)=s\Phi(\gamma)s^{-1}\Phi(\gamma)^{-1},
                                     \qquad s\in P_k .
$$

因 $c_s$ 中心，$c_{sr}=c_s c_r$ 逐余圈成立。用同一格、同一生成元和同一提升 $A_L$；以下记辅助环面为 $P'$。由
$b_s(gm_j)=c_s(g^{-1})(l(m_j))$
在所用**全部**生成元上的公式，$b_{sr}=b_s b_r$ 且 $c_s=1$ 时 $b_s=1$。仍记 $\Delta b_s$ 为诱导框中的各槽同值。由 [P291](P291-pairing-and-Shapiro.md)，逆配对给的地方因子为

$$
 a_v(s)=
 \frac{\langle y_{F,v},\Delta b_s\rangle}
      {\prod_{w\mid v}\langle y_{k,w},b_s\rangle}.
                                                               \tag{294.1}
$$

分子分母的刚性类均与 $s$ 无关。故 $a_v$ 是 $P_k$ 的角色，在严格交换的 $C_B^+$ 上平凡，对一切 $v$ 的乘积为一，几乎处处为平凡角色。它未必经 $H^1(k,E_k)$ 下降，因为余边界仍能给非平凡的地方荷。

## 二　在导盖中心上的值

用 $h_{F,v},h_{k,w}$ 记 S013 (68) 的地方中心荷，真模在 $z\in E$ 上作用为 $h(z)$，带逆迹的行以 $h(z)^{-1}$ 变换。对所有 $z\in E_k$ 有

$$
        a_v(z)=h_{F,v}(\Delta z)^{-1}
                           \prod_{w\mid v}h_{k,w}(z).
                                                               \tag{294.2}
$$

该式不需有一处非零的实际行。

证明时先看任一域的一处。按 [N239](N239-rigid-pairing-by-ordinary-tori.md) 保留带 $C_{\rm diag}\to D\times P'$ 的纤积刚性类。在对偶商里
$[z,1]=[1,z]$，因核是 $(z,z^{-1})$ 型反对角。两个坐标的函子性立即给
$h(z)=\langle y,z\rangle$。在上域取 $d_z=b_z z\in\widehat{\bar P'}$，此处 $z$ 由 $E_k$ 嵌入。由
$c_z(\sigma)=z\,\sigma(z)^{-1}$，$d_z$ 真不动。下域对应的真不动元是 $\Delta d_z$。$y$ 投到普通 $\bar P'$-挠子就是 $A_L$ 沿 $L\to\bar P'$ 的像。故按普通环面 Shapiro，

$$
       \langle y_{F,v},\Delta d_z\rangle
                   =\prod_{w\mid v}\langle y_{k,w},d_z\rangle .
$$

将 $d_z$ 展开即得 (294.2)。这也独立检验了 (294.1) 中取逆的次序。

令 $e\in E_F,\ s\in P_k$。用 (294.2) 可定义

$$
   A_v(e\Delta s)=h_{F,v}(e)^{-1}
         \left(\prod_{w\mid v}h_{k,w}(\rho e)\right)a_v(s).
                                                               \tag{294.3}
$$

右侧在 $(e,s)\mapsto(e\Delta z,z^{-1}s)$ 下不变，故为 $P_F$ 的角色。按 S013 (68) 及 (294.1)，$\prod_v A_v=1$，且几乎处处为平凡角色。这里 $\rho e=e_{i_0}$ 在所有 $w$ 上用同一个坐标。若为各 $w$ 随意分别取 $e_{i(w)}$，则 (68) 本身不保证这些取值相乘为一。对角比较已在 [P291](P291-pairing-and-Shapiro.md) 逐轨使用各自的返回槽，故 (294.3) 只是按全域固定投影对非对角升补上中心荷。

## 三　由带号行比较真模

将真模约束到上述有效 $S_F,S_k$ 上，记局部化的 $t=\iota_A(-1)$ 仍为 $t$。有 $t_F=\Delta t_k,\ A_v(t_F)=1$，因为 $t_k$ 在严格交换的 $C_B^+$ 中。由 [P292](P292-quasisplit-Shapiro-factors.md)、[P293](P293-Shapiro-two-axis-Euler.md) 在对角升上的比较及地方中心作用，对 $r\in S_F$ 得

$$
       X_{F,v}(r)= A_v(r)
                        \prod_{w\mid v}X_{k,w}(\rho r).
$$

只需用 N191 §二，在 $r=t_F$ 读

$$
    \delta_{F,v}\dim\mathcal M_{F,v}
       =\Big(\prod_{w\mid v}\delta_{k,w}\Big)
                        \prod_{w\mid v}\dim\mathcal M_{k,w}.
$$

因此两边张量模同时为零或同时非零。若非零，轨维数符号相同。在 $r=t_F x^{-1}$ 读得 $x$ 的正向角色，因 $r^{-1}t_F=x$。有限群在特征零上的角色判据给

$$
   \left.\mathcal M_{F,v}\right|_{S_F}
        \simeq A_v^{-1}\otimes
              \rho^*\!\bigotimes_{w\mid v}
                         \left.\mathcal M_{k,w}\right|_{S_k}.
                                                               \tag{294.4}
$$

零模时此式同样成立。取受限张积后

$$
                   W_{\pi_F}|_{S_F}\simeq
                                    \rho^* (W_{\pi_k}|_{S_k}).
$$

没有假定 $t$ 在任一模上是标量。也没有给出地方所有精细群上的典范同构。局部因子的角色只用在全域有效群的像上。全域真模的同构不保留逐处特选基，足以传递普通、严格和指定陪集的迹。
