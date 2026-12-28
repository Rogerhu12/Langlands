# N170　酉群幺邻域与域扭矩阵群的同一泛读数

令 $L/k$ 为局部函数域二次可分扩张，$U=U_n/k$ 准裂，$U(L)=GL_n(L)$ 用相应的一个标架识别。记 $\theta$ 为该 $k$ 形式的域作用，在所选标架上即域共轭与保钉扎反演的合成。取 $U$ 的有理 Borel 环面 $T$。泛字在 $k$ 取一份钉扎和加性字，在 $L$ 用同一资料合成迹。允许 $p=2$ 和野二次。

**命题。** 有强正则小片测试 $f_m,f'_m$，使

$$
 \begin{split}
     SO_t(f_m)&=\sum_{[\delta]_\theta:\,N\delta\sim_{\rm st}t}
                                        TO_{\delta,\theta}(f'_m),\\
   L_U(f_m)&\longrightarrow W(L_U),\\
   \operatorname{tr}(\pi(f'_m)A)&\longrightarrow
                   \operatorname{tr}(A\mid\pi_{N(L),\Psi_L}).       \tag{170.1}
 \end{split}
$$

第一式为裸轨积分，按同一中央化环面量。$L_U$ 为稳定有限普通行。$\pi$ 是 $U(L)$ 有限长光滑容许表示，实施者满足 $A\pi(g)=\pi(\theta g)A$，其共同中央字 $\omega$ 在 $k^\times$ 平凡。特别适用 [N169 §二](N169-unitary-sign-isolation.md) 的矩阵归诱。测试不依赖这些行。普通测试可避开预定的有限个额外标架的非自由集。

## 一　只比较稳定和

按 [P138 §二](P138-outer-cyclic-generic-test.md) 在 $\mathfrak t(k)$ 取固定紧开小片，根微分非零。确绝对环面字格是 $\mathbf Z^n$，根是 $e_i-e_j$。对 Weyl 自由性该文的选择也只须在绝对字格对差字尽除 $p$ 幂，留下有非零微分的字。在环面小片向幺缩放，沿 $W_0=W^\Gamma$ 平均得光滑概率 $d\mu_m(t)$。令 $u$ 沿 $U(k)/T(k)$ 幺附近小片取光滑概率，置

$$
             dP_m(t,u)= |D_U(t)|^{1/2}|W_0|^{-1}
                                         d\mu_m(t)d\eta(u).
$$

普通测试为沿 $utu^{-1}$ 的推前。扭测试用范数截面 $r(t)\in T(L)$，在幺处微分为 $Y\mapsto cY,\ {\rm Tr}_{L/k}c=1$，以及 $\mathfrak u(k)$ 的 $k$ 线性补 $M\subset\mathfrak u(L)$ 上一份固定光滑紧支概率。按 $v_m(Z)=z(\varpi^m Z)$，将乘积密度沿

$$
           (t,u,Z)\longmapsto v_m(Z)^{-1}\,u r(t)u^{-1}\theta(v_m(Z))
$$

推前。这里 $z$ 取幺处一阶为恒等的解析坐标。

两图的 Jacobian 及其缩放后解析极限均由 P138 §§二三 的线性计算给出。特别在环面块上用迹截面及 $\theta-1$ 在商上的同构，正规基下联合行列式绝对值一，在根块上用两槽有序积，故两边裸轨的横向因子均为 $|D_U(t)|$。归一环面原像均为 $W_0t$，因在 Weyl 自由点把一个有理环面值搬到另一个有理值的 Weyl 元必不动。每片的有理页可能不同，把所有同一稳定不变量的有理轨的读数相加，均为
$|D_U(t)|^{-1/2}d\mu_m(t)/dt$。
不在管内两边都零。未假设 $H^1(k,T)=1$。

## 二　用相似酉群给扭侧主项

两测试缩放回 Lie 坐标后均为 $q^{-m\dim N}$ 乘固定光滑密度，由 P138 §三 在小片上逐球应用逆函数定理。对下侧稳定行，伴随有理作用不变。由 [N165 (165.2)](N165-equivariant-leading-cotangent.md)，极限为其指定泛读数乘整主系上的极限。

上侧取 $B=GU_n$。有 $B_{\rm der}=SU_n$，$Z(B)={\rm Res}_{L/k}\mathbf G_m$，所以 P135–138 的诱导中心假设成立。$U(L)$ 为倍率的核，且

$$
  Z(B)(L)=L^\times\times L^\times,\qquad
      \theta(a,b)=(\bar b,\bar a),\quad \nu(a,b)=ab,\quad
      Z(U)(L)=\{(z,z^{-1})\}.
$$

按 Hilbert 90，$z\mapsto z/\bar z$ 使 $L^\times/k^\times\simeq L^1$。由中心字假设可延拓相应的 $L^1$ 字到 $L^\times$ 的光滑字 $\chi$，确先模一份足小紧开，再用圆群或 $\mathbf C^\times$ 的可除性。令

$$
             \tilde\omega(a,b)=\chi(a)\chi(\bar b).
$$

其 $\theta$ 不变，且在交上限制为 $\omega$。因 $B(L)=U(L)Z(B)(L)$，以这份中心字延拓 $\pi$ 到 $\tilde\pi$，实施者仍为 $A$。有限长、光滑性和可容性均由分解及其乘法开映射保持，泛余不变不变。

用解析直积分解
$(x,z)\mapsto x(1,z)$
把 $f'_m$ 乘上倍率方向按同一指数缩放的幺附近概率，得 $B(L)$ 上的测试。其同样是固定 Lie 密度缩放乘 $q^{-m\dim N}$，可用 [P138 (138.2)](P138-outer-cyclic-generic-test.md)。倍率片充分小时 $\tilde\omega(1,z)=1$，故带实施者的迹恰为原扭迹。对 $B(L)$ 的整主系 $i_{B^-}^B1$ 做同一件事，其限制是 $U(L)$ 相应主系，因为旗及模量相同。自然实施者亦按旗对应。这里 $z\mapsto(1,z)$ 不必与 $\theta$ 交换，实际扭迹已经先在整群上用同一个 $A$ 比较。

## 三　两份主系均精确读一

普通主系在 $t$ 的旗迹为 $|W_0||D_U(t)|^{-1/2}$。扭主系在 $r(t)\theta$ 的固定旗先被 $t$ 固定，所以在几何上含 $T$。于是还须恰为 $\theta$ 不动，也给 $|W_0|$ 份。切空间按两槽乘积，纤维模量为一，故扭迹同值。积分正好消去 §一 的横向权。由两次主项比例即得 (170.1)。若 $L=k\times k$，选一支用上述普通原理在 $GL_n(k)$ 的测试，另一支用足小的同余概率，按有序积取扭迹即可。

此计算只给域扭第一层 $s=1$ 的读数。其它方向的强正则伙伴仍须构造，但在 [N169 §三](N169-unitary-sign-isolation.md) 的球筛后无需计算它们的泛读数。
