# N165　带中心交换差的主项是带字余切积分

**问题。** [P173](P173-arbitrary-centre-mixed-stability.md) 已知真固定方向的泛读数。对有非平凡中心交换差的方向，需要恢复 [O042 (42.3)](O042-elliptic-count-integral-products.md)。这里先证明其局部渐近工具。只用 [P135](P135-quasisplit-congruence-Whittaker.md)–[P138](P138-outer-cyclic-generic-test.md) 的普通部分及 [N005](N005-local-restriction.md)。以下为任意底特征，幺根坐标用钉扎及各简单根域的迹。

## 一　命题

令 $G/k$ 准裂，有理 Borel 为 $B=TN$，取非平凡加性字 $\psi$，指定泛字为 $\Psi=\psi\circ l$，其中 $l$ 为正简单坐标之和。令 $F$ 是 $\mathfrak g(k)$ 上紧支局部常值密度，令 $F_m$ 为沿 $X\mapsto z(\varpi^m X)$ 的群推前，$z(0)=1,dz=1$。取

$$
  \widehat F(\xi)=\int\psi(\xi(X))F(X),\qquad
  \mathcal X_G=T^*(G/B^-)(k),\quad
  \mu_G:\mathcal X_G\to\mathfrak g^*(k).
$$

$d\Omega$ 是规范余切量，局部旗坐标和对偶坐标用相互对偶的加性 Haar。这个定义在小特征不取 $d!$ 的倒数，$d=\dim N$。

给定平凡于 $G(k)$ 像的光滑有限阶字
$\eta:G_{\rm ad}(k)\to\mathbb C^\times$。在余切的简单频率皆非零开集上定义 $e_\eta$。基旗处选 $t\in T_{\rm ad}(k)$ 使所给余切向量与 $\operatorname{Ad}^*(t)l$ 有相同简单频率，令其值为 $\eta(t)$，忽略全部高根坐标。再以 $\eta$ 协变延拓到其它旗。因 $T_{\rm ad}$ 为简单根域乘法群之积，$B^-$ 的幺部保持简单频率，且 $\eta$ 在各幺根上平凡，这一定义良好。最后一点也可由伴随环面对正负简单根的缩放及收缩得出。置

$$
              \mathcal D_G^\eta(F)
                 =\int_{\mathcal X_G} e_\eta\,\widehat F(\mu_G)\,d\Omega .
                                                               \tag{165.1}
$$

补集零测，积分绝对收敛，因余切嵌在旗乘对偶 Lie 空间内且旗紧。

**命题 165.1。** 令 $X=\sum c_\pi\Theta_\pi$ 为有限个普通不可约迹的线性组合，且
$X((\operatorname{Ad}g)_*f)=\eta(g)X(f)$。则

$$
 \lim_{\substack{m\to\infty\\ {\rm ord}(\eta)\mid m}}
       q^{-md} X(F_m)
      =W_\Psi(X)\mathcal D_G^\eta(F),\qquad
 W_\Psi(X)=\sum c_\pi\dim \pi_{N,\Psi}.                             \tag{165.2}
$$

对多个字取共同倍数即可。这里 $q$ 为剩余域阶数。若 $\eta=1$，右边为普通主系的首项乘 $W_\Psi(X)$。

## 二　先在诱导中心补全上作带字迹

暂设群为 $J$，中心诱导，固定一个有限长表示 $V$ 和实施者

$$
        A\pi(g)=\eta(g)\pi(g)A,\qquad g\in J(k),
$$

其中 $\eta$ 现在是 $J_{\rm ad}(k)$ 上任意平凡于导单连像的光滑有限阶字。记 $X_A(f)=\operatorname{tr}(\pi(f)A)$，$W_A=\operatorname{tr}(A\mid V_{N,\Psi})$。主张 (165.2) 以这两个量代入后成立。逐项说明普通主项证明中的改变。

* 取 P136 的 $L=k,\theta=1$。先取楼系深度足够大，使所有 $U_\sigma$ 在此字的核内。只需有限个胞腔代表。$A$ 因而保相应系数空间。将 $g\sigma$ 的迹搬回 $\sigma$，(136.1) 的积分中多出 $\eta(g)$。换代表 $g\mapsto g u$ 时内项乘 $\eta(u)^{-1}$，刚好相消。近墙估计取绝对值不变。
* 主室上写 $g=h a_\lambda k'$，所多的紧变量字符并入 P137 §二 的分片函数。对各简单根轨取简单值为 $\varpi$ 的平移 $t_O$。在 P136 的有限偏移外，$\lambda_O=m+\nu_O$。因 $m$ 是字阶的倍数，剩余权恰为 $\prod_O\eta(t_O)^{\nu_O}$。P137 §三 中 $\mu=\nu+j$ 后，此权为只读 $j$ 的周期函数乘只读 $\mu$ 的周期函数。有限盒及无界尾均可按共同周期再分，尾的几何级数分母由 $1-x^b$ 换成 $1-x^{b\,{\rm ord}(\eta)}$。增大半径公倍数后同样得到关于截断长度的多项式，误差一致为 $o(1)$。截断无关性消去全部正次。
* 因此 Fourier 反演仍给 P137 (137.4) 型余切密度 $D$，在简单频率非零处局部常值，且不读高根。$X_A$ 对伴随群按 $\eta$ 协变。对固定共轭元，缩放坐标中的非线性误差最终不改给定紧开密度，故 $\mu_{J,*}(D\,d\Omega)$ 按同一字协变。依 P137 §四 的唯一负 Borel 论证，$\mu_J$ 在该开集单射。由紧集上的同胚和测度唯一性，$D$ 逐点协变。在基旗用简单坐标可独立缩放，得 $D=C_A e_\eta$。

求 $C_A$ 时，先用平凡字主系 $I=i_{B^-}^J1$。其普通主项恰为 $\mathcal D_J^1(F)$，系数一。确在旗坐标取光滑局部截面，靠近单位的群元不把一份不交紧开旗片移往另一份。在单位处，对固定旗 $u$，群元作用于旗的位移微分正是
$\mathfrak j\to\mathfrak j/\mathfrak b^-_u$。将位移除以 $\varpi^m$ 后，映射及一阶导数在固定紧支上一致趋于这个满射。旗线的归一模字局部为一。故对角核乘 $q^{-md}$ 后，在每片上等于该满射推前密度在零的值，按旗坐标积分。这里用固定互补方向上的逆函数定理，有限分片后零值在充分大 $m$ 精确相同。对该满射的靶作 Fourier 反演，恰得到 (165.1)，没有剩余的旗空间体积常数。

按 P135 §一 取充分大的格 $\Lambda$。在

$$
        F_0=\operatorname{vol}(\Lambda)^{-1}
                        {\bf1}_{\Lambda}(X)\psi(-l(X))\,dX
$$

上，$\widehat F_0$ 支在 $l+\Lambda^\perp$。可令其在余切上的原像位于 $e_\eta=1$ 的开部，因为 $\mu_J^{-1}(l)$ 只有基旗且 $\mu_J$ 真。故
$\mathcal D_J^\eta(F_0)=\mathcal D_J^1(F_0)>0$。在 P135 (135.4) 的同余投影中，$A$ 与 $N$、充分深的开群及 $a_m$ 交换，分别因字在幺根上平凡、光滑及 $\eta(a_m)=1$。因此在每个 $J_0/U_m$ 陪集上正作用为 $A_Q$。对 $V$ 和 $I$ 的同一投影取比，得 $C_A=W_A$。此处格取得更大只会提高充分大 $m$ 的门槛。

## 三　限制到原群

取 $Z(G)\hookrightarrow P$ 嵌入诱导环面，置 $J=(G\times P)/Z(G)$，中心为 $P$，$J/G=Q=P/Z(G)$ 为环面，显然 $J_{\rm ad}=G_{\rm ad}$。由 N005，给定有限组普通迹可写作
$\operatorname{tr}(\Pi(f)A_0)$，其中 $\Pi$ 是有限多个 $J(k)$ 不可约之和，$A_0$ 是限制到 $G(k)$ 后的交织，在每个普通等型的重数空间取给定迹。可让 $A_0$ 保每一份上方不可约。共轭作用在这些有限维自同态空间上经紧群 $J(k)/G(k)P(k)$。将 $A_0$ 投到满足
$\Pi(g)^{-1}A\Pi(g)=\eta(g)A$ 的分量，所得普通迹仍为 $X$。这里 $J(k)\to G_{\rm ad}(k)$ 满。每个普通组成是自同态空间的独立迹坐标，故同一 $A$ 在共同幺根余不变量上的迹就是 $W_\Psi(X)$。

说明 [P073 (73.2)](P073-restriction-leading-term.md) 在此适用的细节。取 $J(k)$ 的一列同余群 $K_{J,j}$，$K_{G,j}=G(k)\cap K_{J,j}$。由有理 Borel 环面到 $Q$ 是环面核的光滑满射，在幺邻域取解析截面 $s$，微分取任意相应线性截面。对商环面在深度 $j+C$ 的小球 $Q_{j+C}$，有

$$
          s(Q_{j+C})\text{ 逐点固定 }\Pi^{K_{G,j}}
                                   \qquad (j\gg1).                \tag{165.3}
$$

确按 P136 的 Cartan 分解，模中心任一 $g=h a k'$，$h,k'$ 取固定紧集，$a$ 取在 Borel 环面内。特殊点紧群在伴随群内取后可用有限个局部截面提升。对 $t\in s(Q_{j+C})$，有 $tg=[t,h]g(k'^{-1}t k')$。由紧性统一增大 $C$ 使 $t\in K_{J,j},[t,h]\in K_{G,j}$。最后因子对有限组生成向量平凡。取 $K_{G,j}$ 平均后即得 (165.3)。此处 $s$ 无须为同态。

取 $j=m+C_0$，使 $F_m$ 右 $K_{G,j}$ 不变。卷上 $s(Q_{j+C})$ 的光滑概率推前不改算子，因 (165.3) 也适用于逆元，且 $t$ 正规化 $K_{G,j}$。以群图 $z_J(X,Y)=z_G(X)s(z_Q(Y))$ 计算，所得为固定 Lie 密度 $F\otimes F_Q$ 的缩放，$F_Q$ 为原点附近任意足够小的概率小球。限制

$$
          \mathfrak j^*\supset(\mathfrak b_J^-)^\perp
                         \longrightarrow(\mathfrak b_G^-)^\perp
$$

在每面旗上为同构，沿共同幺根和简单频率取恒等。若余切上的 $\widehat F$ 非零，所涉协向量在紧集内，故可取 $C$ 使 $\widehat F_Q$ 在全部额外坐标上为一。两余切量是同一旗簇的规范量，故
$\mathcal D_J^\eta(F\otimes F_Q)=\mathcal D_G^\eta(F)$。代入第二节即得 (165.2)。

这给出一个不依赖具体温头的比例函数。要用它确定 $W_\Psi(X)$，还须有一份强正则测试使 (165.1) 非零，并算出转移后的同一常数。
