# R40　整体对角中央化子一维的重数公式

**条件性候选定理。** 设 \(G\) 为分裂半单群，先限 \(G\) 与其对偶 \(L\) 都单连且无中心的范围。给定 \(X/\mathbb F_q\)，固定坏点集 \(D_0\)，允许这些点有任意幺幂惯性，取 Iwahori 层，其余取超特殊层。给定一个椭圆 Arthur 参数 \(\psi=(\tau,\phi)\)，对角来源 \(\sigma=\tau h(\sqrt q^{\,\deg})\)。设

* \(h\ne0\)，\(\dim Z_L(\sigma)=1\)。
* 存在好点 \(x\)，满足 [R36 §1](R36-rank-one-many-roots.md) 的次数及正则性条件。即 \(s_x=\sigma(F_x)\) 正则半单，\(c=\tau(F_x)\) 与 \(c^2\) 有相同中央化子。允许 \(J=\{\alpha:\alpha(s_x)=q_x\}\) 为多根。
* 采用 [R35 §2](R35-root-axis-multiplicity.md) 的解析、几何、局部标号和温普通重数输入，以及 [R36](R36-rank-one-many-roots.md) 至 [R39](R39-surplus-frame-sign.md) 的新比较。特别这里的温普通重数仍依赖未经验收的 cc9b 分支，几何图与 Hecke 对应亦需审校。

则本系列的推导给出下式。给定一个有上述层向量的不可约 \(\pi\)，好点球弱类为 \(\chi=\chi_\psi\)，有
\[
 \boxed{\displaystyle
          m_{\rm disc}(\pi)=
         \sum_{\psi'\in\mathcal E_\chi}
          \dim\operatorname{Hom}_{S_{\psi'}}
             \left(\epsilon_{\psi'},\ \bigotimes_{v\in D_0}
                                \mathcal M_{v,\psi',\pi_v}\right).}          \tag{40.1}
\]
这是尖点和剩余谱合计的**普通重数**，没有指定把一份多重出现的 \(\pi\) 按全局 excursion 作用分配到严格类的实际同构。符号见 [R23](R23-global-epsilon-and-tail.md)，局部正规 Morse 模见 [SG19](../spectral_geometry/SG19.md)、[SG38](../spectral_geometry/SG38.md)。严格来源的求和包括所有相同好点弱类的 \(L\) 共轭类。

**合并证明。** 整体对角实部的共轭类由任一好点的绝对值决定。伴随表示的平凡重数和 \(q^{\deg}\) 重数由弱类决定，均为一。故有增强的所有严格来源都椭圆，且在 \(x\) 满足同一共振条件。由 R36 (36.1) 该处升元坐标全部非零。用 R33 选取充分大系数处，按 R36 §4 同时对全部剩余严格类取一个辅助点 \(w\)。

若 \(m=1\)，回到 R35。若 \(m\ge2\)，在旧点每一组剩余有序权上，[R37 (37.4)](R37-automorphic-cube.md) 和 [R38 (38.4)](R38-integral-many-relations.md)、[R39 (39.9)](R39-surplus-frame-sign.md) 给
\[
 \begin{aligned}
     A_{\rm aut}(1)+(-1)^m D_{\rm aut}(1)
       &=A_{\rm aut}(\theta)+(-1)^m D_{\rm aut}(\theta),\\
     a_h(1)+(-1)^m d_x(1)
       &=a_h(\theta)+(-1)^m d_x(\theta).
 \end{aligned}
\]
后式先加总同余组内全部剩余严格类。在 \(x\) 的温开轨只有全负角，且在该角每个有序旗都是一点。故与 R35 §3 相同，使用 [SG41](../spectral_geometry/SG41.md) 在其它地方的旗迹，温输入使两端分别有 \(D_{\rm aut}=d_x\)。R32 §4 说明正则字使另两项都为零，得
\(A_{\rm aut}(1)=a_h(1)\)。
由 R36 §4，新增 \(w\) 不产生非温的新单值，贡献两侧同一正整数 \(b_J\)。删去它后，用 R33 的固定曲线有限表及 R34 §3 的见证点分离，得到原曲线每个有序权上 (35.3)。R35 §4 的权单射及局部正性给出 (40.1)。

**适用性。** \(x\) 的条件只要求在整个系数选择前找到一个闭点。若 \(\tau\) 的几何闭包的一个极大环面 \(T_0\) 在 \(Z_L(h)\) 内的中央化子为极大环面，则可以在该闭包的单位分量内选一般值，使 \(c,c^2\) 固定的根都恰为在 \(T_0\) 上平凡的根。取满足固定次数条件的闭点，使用 Chebotarev；有必要时再要求次数消掉算术分量群。对于 \(s_x=c h(\sqrt{q_x})\)，取值一的根也必须在 \(h\) 上为零，故不存在。此判据足以产生多根例子，详见 R41。

**未完成的范围。** 若 \(\dim Z_L(\sigma)>1\)，R37 §3 的单一增长射线及 R39 §5 的单一剩余周期都要重做。若所有 \(s_x\) 均奇异，(37.1) 的角代数亦须更换。原分歧的非 Iwahori 情形、一般内型和低特征并未由此推出。
