# T09　分裂正平移直接匹配循环基变换及有限权

设 $k$ 为有限剩余域的非万有局部域，$K/k$ 为常数扩张给的未分歧循环代数，总次数 $n$，可有多支，$\theta$ 为轮换生成元。$G=F_4,E_8$ 分裂，$T$ 分裂极大环面，$m=|W|$，$p\nmid nm$。固定与所选正根相容的 Iwahori $I$。取严格正余权 $\lambda$，写 $a=\lambda(\varpi)$，$\ell_\lambda=\langle 2\rho,\lambda\rangle$，$q=|\mathbf k|$。在上下两侧分别令各 Iwahori 体积为一，$T(\mathcal O_k)$ 体积一。取测试
$$
    f=q^{-n\ell_\lambda/2}1_{Ia^n I},\qquad
    f'=q^{-n\ell_\lambda/2}1_{I_K a I_K}.                              \tag{1}
$$
上侧 $a$ 对角放置，指数中的 $n$ 已含各槽剩余次数。结论为，二者普通与扭轨积分按范数相等，在 $\lambda\in mX_*(T)$ 时，cc9b/R1986 的每个有限字的权也相同。$f,f'$ 在 Iwahori 模上正是正向 Bernstein 元，故可直接比较特征根的最高实指数项。

## 一　整个陪集都在小群共轭内

断言
$$
 \begin{split}
    Ia^n I &= \{h\,a^n u\,h^{-1}:\ h\in I,\ u\in T(\mathcal O_k)\},\\
    I_KaI_K&=\{h\,a u'\,\theta(h)^{-1}:\ h\in I_K,\ u'\in T(\mathcal O_K)\}.
 \end{split}                                                         \tag{2}
$$
下行的参数空间取 $(I_K\times T(\mathcal O_K))/T(\mathcal O_K)$，其中右作用为
$(h,u')\mapsto(ht,t^{-1}u'\theta(t))$，用概率商量。该映射单射。若两像相同，取 $n$ 次扭乘积即得 $a^n N u'$ 与 $a^n N u''$ 共轭。两者强正则且赋值严格在同一室内，故搬运者只能在 $T(K)$ 中，交 $I_K$ 得上述等价。第一行同理。

该商映射在根空间方向的 Jacobian 是
$$
 \prod_{\alpha\in\Phi}
   |\det\nolimits_k(1-\alpha(a u')\theta:K\to K)|
       =\prod_\alpha |1-\alpha(a^n N u')|_k
       =q^{n\ell_\lambda}.
$$
首个等式可在可分闭包上把 $K$ 分成 $n$ 个槽，取带标量的循环置换行列式。环面方向全部由 $u'$ 供给，取 $h$ 的切空间模环面，不出现任何附加的 $n$ 次幂因子。商测度的归一可在单位处用 Iwahori 三角分解与同一环面量消去。普通映射 Jacobian 也为 $q^{n\ell_\lambda}$。而两个陪集的测度恰为 $q^{n\ell_\lambda}$，由 Iwahori 长度公式。故两幅紧开像均占满对应陪集，得 (2)。

## 二　逐轨积分

每个 $a^nu$ 均有上方 $au'$，因未分歧环面的单位范数满。普通和扭侧各只有一条实际轨，可直接用 Hilbert 90。对于此一对代表，普通共轭者使像在第一行的集合为 $T(k)I$。扭共轭者对应的集合为 $T(k)I_K$，因为若像在第二行，与某 $h$ 比较得到的环面元 $t\in T(K)$ 满足 $t^{-1}\theta(t)\in T(\mathcal O_K)$。它在各槽的赋值相同，故 $t\in T(k)T(\mathcal O_K)$。选定左商或右商时将集合顺序同步反转，测度相同。两侧除去中央化群 $T(k)$ 的商测度都为一。因此
$$
              O_{a^nu}(f)=TO_{au'}(f')=q^{-n\ell_\lambda/2}.           \tag{3}
$$
其余轨道积分为零。

## 三　有限字权

在 (1) 只取 $\lambda\in mX_*(T)$，则 $\gamma=a^nu$ 的赋值部分为 $b^{nm}$，其中 $b\in T(k)$。在 cc9b/R1986 式 (2) 的记号中令 $d=n$，$i,l$ 为循环字及其 $\mathbf Z/(nm)$ 提升的整数代表，$j=(l-i)/n$，$A=\partial l/(nm)$，令 $L$ 为未分歧的 $\widehat{\mathbf Z}$ 提升。写 $u=u_0u_1$ 为有限素于 $p$ 部与主单位部分。取
$$
   c=b^{-mi}u_0^{(L-i)/n}u_1^{-i/n},\qquad
   h=b^{-l}u_0^{(L-l)/(nm)}u_1^{-l/(nm)} .
$$
于是 $\partial c=\gamma^{-\partial i/n}$，$h^m=c\gamma^{-j}$，$(\partial h)\gamma^A=1$。故唯一扭轨的 $B_v=0$，普通轨的页差因 $H^1(k,T)=1$ 为零。特别 (3) 在有限 Fourier 和逐字成立。这一步不能由各自只有一条轨就省掉，因为扭侧的原点在一般赋值上可以有非平凡常数相位。
