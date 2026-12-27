# T152　任意有限阶母搬运的 Euler 商和对偶轨

本条推广 SG132、157 到任意有限阶相对正规化元。保留 T89 的母记号，$L$ 对偶，$J=Z_L(\psi)$，$T=J^\circ$ 为环面，$M=Z_L(T)$，$q\in Q=N_J(T)/Z_J(T)$，$n\in J$ 一份代表。使用 SG129、135 和 R114 的换旗坐标、测度和 $\gamma$ 归一。此处 $q$ 不指有限域大小。允许母导群上非平凡的外图。用任一严格相对正室，在 $\mathfrak l$ 非零 $T$ 权中取
\[
       \mathcal B(q)=\{\lambda>0:q\lambda<0\},\qquad
       V_\lambda=\mathfrak l_\lambda,\qquad
       L_\lambda(s)=L(s,V_\lambda\circ b),\quad
       b=\tau h_A(|\cdot|^{1/2}).
\]
若沿相反物理旗，全部权用同一相反约定。特别不把一条线上的多个不同权合成一个。

\[
 p_{q,v}=\sum_{\lambda\in\mathcal B(q)}
             \left(\dim (\mathfrak r_v)_{\lambda,H=2}-
                   \dim [(\mathfrak r_v)_{H=0},X_D]_\lambda\right),
       \quad \mathfrak r_v=\mathfrak l^{u_v},\qquad H=h_D+h_A .
\]
沿 T135 的大有限集 $S$，把全域实际 $q$ 算子写成 $S$ 内的 $\gamma J$、$S$ 外的母球线以及实际母实施。余标量记 $E_\psi(q,S)$。


**结论。** 令 $\epsilon_{0,\psi}(n)$ 为 R23 (23.2) 限于 $T$ 零权部之行列式，所有 $a\in Z_J(T)$ 均有
\[
        E_\psi(q,S)
          =\frac{\epsilon_\psi(na)}{\epsilon_{0,\psi}(na)}
                                \prod_{v\in S}(-1)^{p_{q,v}}.             \tag{152.1}
\]
若以 $T^q$ 值有限中心字扭母头，保持 $J^\circ$，则 $n$ 仍保持新头且零权部作用不变，故新旧 $\epsilon$ 商与 $a$ 无关，并对 $q,q^{-1}$ 相同。这里以同一代表 $\dot q$ 取两份母的针定搬运。母外图本身的实际实施在 $E$ 外。

## 1　反根按轨计数

由 SG129 (129.2) 和 R114 的复合，令 $z_\lambda$ 为相应权在外扭处的指数，有
\[
 E_\psi(q,S)=\lim_{z\to0}
       \prod_{\lambda\in\mathcal B(q)}
            \frac{L_{-\lambda}^S(1-z_\lambda)}
                 {L_{\lambda}^S(1+z_\lambda)} .                          \tag{152.2}
\]
取任意一般一参数方向。$V_{-\lambda}$ 与 $V_\lambda$ 对偶；由 $n$ 的作用，同一 $q$ 轨上的表示彼此同构，故 $L$ 函数相同。注意分子用负权。

写 $\mathcal O$ 为一个权轨，$c(\mathcal O)=\#(\mathcal O\cap\mathcal B(q))$。若 $\mathcal O=-\mathcal O$，则长度为偶数 $2l$，第 $l$ 步恰把每份权送到负权。


沿前半圈每次正负变化在后半圈反向重现，恰一份计入 $c$。首尾相反，故 $c(\mathcal O)$ 为奇数。若 $\mathcal O\ne-\mathcal O$，则
\[
                        c(\mathcal O)=c(-\mathcal O)
\]
为相应圈的正到负及负到正次数，并不要求等于一。

## 2　极阶相等

对任意权，记 SG132 中
\[
      P_\lambda =
         H^1(\bar X,j_*(V_\lambda)_{h_A=-1})
                       _{F_{\rm ss}=\sqrt{\# k}} .
\]
则 $\dim P_\lambda=\dim P_{-\lambda}$，因为 R23 的正交型在这两份上给完美对偶。按 SG132 §2，$s=1$ 时完整 $L_\lambda$ 的阶等于
\[
        \dim P_\lambda
         -\dim (V_\lambda)_{h_A=-2}^{\Gamma}
         -\dim (V_\lambda)_{h_A=0}^{\Gamma}.
\]
两个末项对负权也分别相同，由半单性与 Arthur 轴上的对称权。其和为偶数，因为差为 $V_\lambda^{\Gamma,A}$ 之维数，它由 $J^\circ=T$ 为零。

各处本地 $L_\lambda$ 的极阶按 SG132 (132.1) 为上式 $p_{q,v}$ 的对应单权贡献。对偶下这份贡献相同：紧部不动数在对偶下不改，Deligne 和 Arthur 的各不可约串自对偶。几何商的 $H=2$ 项亦然，因 $H$ 的正负二权等维。由此


\[
             \operatorname{ord}_1 L_\lambda^S
                      =\operatorname{ord}_1 L_{-\lambda}^S .
\]
所以 (152.2) 每一份商单独都有非零有限极限。若阶为 $b_\lambda$，记两份 Laurent 首项为 $c_\lambda,c_{-\lambda}$，极限就是
$(-1)^{b_\lambda} c_{-\lambda}/c_\lambda$，与该权沿所选直线的斜率无关。自对偶轨上首项之比为一。两条互为对偶的不同轨上按 §1 出现次数相等，故首项商与所有符号全部抵消。

## 3　行列式

在 $\bigoplus P_\lambda$ 上，$na$ 的作用为正交，置换同一 $q$ 轨内各权空间。对于两条不同对偶轨，其和上的作用是某矩阵与其逆转置，行列式一。对一条自对偶轨，取对面各两份互为对偶的基。每股箭头与它对面的箭头矩阵互为逆转置，故在整轨相乘的行列式只余一个 $2l$ 圈的置换号
\[
                     (-1)^{\dim P_\lambda}.
\]
这正是 §1 中 $c(\mathcal O)$ 次同一符号之积。由 §2 得 (152.1)。换逆元时，$c$ 不变，故所称对称性成立。

## 4　本地半单商及球读数

对于 SG130 的半单商
\[
 \mathscr D_q(x_H+z)=
    \prod_{\lambda\in\mathcal B(q)}
      \frac{L_v(1-z_\lambda,V_{-\lambda}\circ b_{\rm ss})}
           {L_v(1+z_\lambda,V_\lambda\circ b_{\rm ss})},
\]


逐权极阶为 $\dim(\mathfrak r_v)_{\lambda,H=2}$，因为此处未保留 Deligne 幂零，使用 $H$ 的完整权分解。相对负权同维。按 §1 同一计算得
\[
          \lim_{z\to0}\mathscr D_q(x_H+z)
             =(-1)^{\sum_{\lambda\in\mathcal B(q)}
                           \dim(\mathfrak r_v)_{\lambda,H=2}} .           \tag{152.3}
\]
在新位置及旧球位置 $X_D=0$，右边正是 $(-1)^{p_{q,v}}$。特别在原球线上母实施保球，导数零加法字给 $\gamma J$ 球值恰为该号。确未歧积分的 $L_v(z_\lambda)/L_v(1+z_\lambda)$ 乘 $\gamma$ 等于此 $L_v$ 商，沿一般扭再取极限即可。

以上允许某轨没有任何过墙，即 $c=0$，也允许互为对偶的不同轨。在 $E_8:D_5$ 的四阶搬运中，半整根的相对权在二阶幂下只翻两坐标，故不能将每一份都视为自对偶。

