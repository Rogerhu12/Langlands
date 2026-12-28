# P139　外图满导比较的中央次数格与范数核

令 $G/F$ 准分裂，$S=G_{\rm der}$ 单连，$D=Z(G)$、$A=G/S$ 均为诱导环面，$E/F$ 为有限可分循环扩张，$C=\langle\theta\rangle$ 阶 $d$。不要求 $G_E$ 分裂。记 $\mathcal G=\widehat G,\ K=\mathcal G_{\rm der}$。本篇将原 R215 和 [P103](P103-all-degree-local-cyclic-comparison.md) 的格比较扩展到外图。上域分裂中心秩可能增加，故不能只除底域的对角格。

设 $M=X_*(D)^{\Gamma_E}$，这是 $C$ 置换格。令 $\mathcal O$ 跑一份置换基的 $C$ 轨，

$$
                      I=\prod_{\mathcal O}d/|\mathcal O|.
$$

**命题。** 在一处全裂 Coxeter 支撑及下述规范下，实际普通和域扭迹的几何展开满足

$$
                         T_G(f)=I\,T_{E/F,\theta}(f').             \tag{139.1}
$$

上方取 $C$ 稳定的满中央次数格 $\Xi_E$，下方取 $\Xi_F=N\Xi_E$。对于几何像含 $K$ 的严格参数 $b$，限制到 $\Gamma_E$ 后与它相同的全部下方严格提升由

$$
                H^1(C,\widehat A^{\Gamma_E}),\quad
                         |H^1(C,\widehat A^{\Gamma_E})|=I           \tag{139.2}
$$

自由传递地参数化。故在 (139.1) 按这组参数取迹时，几何指数和谱上中央扭数精确相抵。

## 1　上域格及其展开

另取 $r$ 在 $E/F$ 和全部钉扎图上全裂。在 $r$ 上方选一支。对 $m\in M$ 把定义在 $E$ 上的余标 $m$ 作用到各支同一素元上，在其余点取幺，记 $\xi(m)$。$C$ 搬运此列即 $\xi(\theta m)$，并不逐点固定。对任一 $E$ 有理字 $\eta$，其在这一列的总次数是
$d\deg_E(r')\langle\eta,m\rangle$，所有 $r'|r$ 的上域次数相等。故取 $\Xi_E=\xi(aM)$ 即满次数格，$a$ 可取足够大倍数消去规定的有限中央字。其不动格是来自 $D(\mathbb A_F)$ 的 $\xi(aM^C)$，其中 $\Xi_F$ 对应 $a N_C M$，$N_C=\sum_{i=0}^{d-1}\theta^i$。在置换基的每轨上，范数把任一基向量送为轨和的 $d/|\mathcal O|$ 倍，故

$$
          \ker N_C=(1-\theta)M,\qquad
           [\Xi_E^C:\Xi_F]=I.                                    \tag{139.3}
$$


扭迹在商 $G(E)\backslash G(\mathbb A_E)/\Xi_E$ 的对角核为

$$
             \sum_{\xi\in\Xi_E}\sum_{\delta\in G(E)}
                           f'(g^{-1}\delta\,\xi\,\theta(g)).
$$

按 $(1-\theta)\Xi_E$ 的陪集求和，每个陪集的积分展开为一项 $\xi$ 在
$G(E)\backslash G(\mathbb A_E)/\Xi_E^C$
上的积分。确把 $g$ 左乘 $\zeta\in\Xi_E$，使 $\xi$ 乘 $\zeta^{-1}\theta(\zeta)$，核正是 $\Xi_E^C$。由 (139.3)，陪集无重复地由下方 $\xi_F=N\xi$ 编号。对紧支测试，取不动有理字的总次数，只能有有限多个 $\xi_F$ 有贡献。不能在展开以前把上方 $\xi$ 的总数直接判作有限。

## 2　逐轨相等

在 $w\ne r$ 要求图和 $E$ 全裂，测试用 [P006](P006-coxeter-test.md) 的 Coxeter 正则小片及上方的有序卷积。则所见轨投到伴随强正则椭圆。用 [N041](N041-outer-rational-frame.md) 给全群有理稳定代表 $x$，中央化环面 $T$ 模中心椭圆。因为 $K$ 单连，按 [P007 §六](P007-full-image.md) 的 Coxeter 计算，

$$
        \widehat T^{\Gamma_F}
           =Z(\mathcal G)^{\Gamma_F}=\widehat A^{\Gamma_F}.
$$

确在 $w$ 的 Coxeter 元已把不动部分限于 $Z(\mathcal G)$，在其上剩余作用只读图。最右端连通，因 $A$ 诱导。故 $H^1(F,X^*T)=0$。由原 R215 §二及 [Demarche–Harari 定理 5.7](https://www.numdam.org/item/JEP_2020__7__831_0.pdf#page=36)，

$$
           H^1(F,T)\twoheadrightarrow\bigoplus_v H^1(F_v,T),
                            \qquad \Sha^2(F,T)=0.
$$


普通与扭实际轨按 [N063 §二](N063-outer-cyclic-geometry.md) 的幂进位公式计算，改用当前完整群的 $T$。各地和全域的 $H^1(G)$ 及上域限制标量版本均为零，因为 $S$ 单连且 $A$ 诱导。扭轨存在的障碍是 $[x^{a_{\gamma,\tau}}]\in H^2(F,T)$，此处 $a_{\gamma,\tau}$ 是循环商的整数进位。上式保证逐地可达即全域可达，两端任一几乎处处整的实际地方轨列各有 $|\Sha^1(F,T)|$ 份全域提升。

两侧中央平移在 $r$ 的有序积下严格相同。以同一 $T$ 的 Haar 量算稳定子体积，普通端除 $\Xi_F$，扭端展开后除 $\Xi_E^C$，故前者为后者的 $I$ 倍。若逐地稳定轨积分匹配且不可达的普通类给零，即得 (139.1)。适用的伙伴包括 P103 §一在任意可达强正则片上的伙伴、[P138](P138-outer-cyclic-generic-test.md)、全裂处有序卷积和 [N022](N022-unramified-cyclic-origins.md) 的未歧单位。$r$ 处用有序卷积使对应平移后仍匹配。所有轨积分以未加判别式的稳定和读取。

对角展开绝对收敛可先对绝对值作上述陪集展开。投伴随后由原 R215 §三 的旗截断或 [N007](N007-wild-parabolic-geometry.md) 得有效域紧，因任何真旗命中均在 $w$ 的有序积保持真旗，违反 Coxeter 椭圆性。从伴随商提升时 $D$ 诱导故有理和地方点满射，几乎处处整点亦满。取有界升，剩下纯中央方向。对固定 $\xi$ 和紧支测试，$(\theta-1)$ 作用后的中心次数有界，由有理元次数为零和 $D\to A$ 等源即见。次数空间上模不动部已有界，不动部由 $\Xi_E^C$ 截尽。度零类群紧，故在已展开商上有效域仍紧。紧代表域内相交的有理元有限，足以逐项展开。

## 3　中央扭计数

固定一份严格延拓 $b$，在拆图域的每个有限扩域上仍有几何像闭包含 $K$。若另一份限制至 $\Gamma_E$ 后与之共轭，先对齐，则两者的差中央化 $K$，故是 $\widehat A$ 值余圈，在 $\Gamma_E$ 上平凡。即为 $Z^1(C,\widehat A^{\Gamma_E})$。保持对齐的共轭群是 $\widehat A^{\Gamma_E}$，于是得 (139.2) 的参数化。$X_*(A)^{\Gamma_E}$ 亦为 $C$ 置换格，且经 $D\to A$ 等源与 $M$ 在有理数上同构。每个 $\theta^j$ 的迹给长度整除 $j$ 的轨的总点数，故两边各长度的轨数相同。对 $\widehat A^{\Gamma_E}$ 逐轨用 Shapiro，其一阶上同调的阶正是相应稳定子阶。得到所称乘积。

这些类全给经 $A$ 的有限阶自守字，沿 $N_{E/F}$ 平凡，按诱导环面分轨即循环类域论。反过来该范数核中的字也全由这些类给出。不同类乘 $b$ 得不同严格参数，实际乘字在相应自守空间上互逆，沿任何范数支撑的测试给相同迹。上方中央字在 $\Xi_E$ 平凡，来自下方所选字与范数相容；下方各字均在 $\Xi_F$ 平凡。于是 (139.1) 可逐项除去 (139.2) 的数。
