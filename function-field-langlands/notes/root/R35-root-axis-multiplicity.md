# R35　根 \(\mathrm{SL}_2\) 的 Iwahori 层绝对重数

**有条件的研究结论，尚未独立审定。** 这是 R22–34 的目标公式。它把有非零局部 Deligne 单值的非温重数，归到同群的温计数及若干几何输入。计算保留整个有限层离散谱，包括可能的剩余项。没有使用“已存在至少一份非温表示”作下界。

## 1　参数及公式

令 \(G\) 分裂半单，先取同时无中心和单连的情形，例如简单型 \(G_2,F_4,E_8\)。记 \(L=\widehat G\)。\(F=\mathbb F_q(X)\)。固定有限集 \(D_0\)，在这些点取 Iwahori，其余取超特殊层。固定来自椭圆 \(\psi=(\tau,\varphi_\alpha)\) 的好点弱类 \(\chi\)，其中

* \(\tau\) 在 \(D_0\) 外未歧，纯权零且算术半单，在 \(D_0\) 允许任意幺幂惯性。
* \(\varphi_\alpha\) 是一条根的 \(\mathrm{SL}_2\)，\(h=\alpha^\vee\)，对角来源为 \(\sigma=\tau h(q^{\deg/2})\)。
* 存在 [R34 §1](R34-one-new-point.md) 的固定好点 \(x\)，即只有一个共振根，且去掉 \(h\) 后的紧部分平方没有额外固定根。

设 \(\mathcal E_\chi\) 为所有给出同一好点弱类的严格增强的 \(L\) 共轭类。\(x\) 的实部确定根三元组的共轭型，唯一共振根确定标记。伴随表示中平凡线与次数一线的重数相同，均为一，见 R09 (9.5)。因此同一弱类的每个全局增强都椭圆，且正则 \(x\) 中心化子为环面。这也说明 (29.1) 没有漏掉同一弱类中另一种 Arthur 轨道。各处球值确定的是弱类，切勿将 \(\mathcal E_\chi\) 预设为单点。

给 \(\psi'\in\mathcal E_\chi\) 记 \(S_{\psi'}=Z_L(\tau',\varphi')\)。\(v\in D_0\) 有实际 Deligne 降元 \(N_v\) 和 Arthur 升元 \(e_v\)。在 \(t_v=\sigma'(F_v)_{\rm ss}\) 的下降共振空间中，以 \(N_v\) 为点，\(e_v\) 为余法协向量，记
\(\mathcal M_{v,\psi',\pi_v}\)
为 [SG38](../spectral_geometry/SG38.md) 和 [SG19](../spectral_geometry/SG19.md) 的普通 Springer 系列**正规** Morse 模，标签对应实际 Iwahori 简单模 \(\pi_v^{I_v}\)。若中心值不合，取零。将局部分量作用按 \(\psi'\) 限制至 \(S_{\psi'}\)。当 \(\pi=\bigotimes'_v\pi_v\) 有上述层向量、球值为 \(\chi\)，候选等式为
\[
 \boxed{\displaystyle
   m_{\rm disc}(\pi)=
         \sum_{\psi'\in\mathcal E_\chi}
         \dim\operatorname{Hom}_{S_{\psi'}}
             \left(\epsilon_{\psi'},\
                         \bigotimes_{v\in D_0}\mathcal M_{v,\psi',\pi_v}\right).
       }                                                                      \tag{35.1}
\]
这里 \(\epsilon_{\psi'}\) 为包含原分歧的真正全局符号，可直接用 [R23 (23.2)](R23-global-epsilon-and-tail.md) 计算。等式没有额外未知的正整数或全局表示因子。

## 2　实际使用的输入

1. R03–09 的解析比较、严格增强和分歧处的半单相容性。对未歧额外点使用 [SG05](../spectral_geometry/SG05.md)，特别对 \(x,w\) 两个单根点只需要正则环面切片。这些工作引用 [GAE](https://github.com/openai/math/blob/main/preprints/Global-Arthur-Enhancements-of-Cuspidal-Excursion-Parameters-October-5-2026/manuscript.pdf) 等新预印本。这里没有调用 R21 对一般非椭圆消失的结论。
2. 温计数的整体输入为 cc9b 固定研究分支 R3432、R3430 (19)、R3333–35。它们是未独立验收的研究稿，不作为公认定理。局部标号采用本轮 [SG41](../spectral_geometry/SG41.md) 的温有序旗比较，见第三节。不能只用温全泛张量重数一。
3. 本轮 [R22](R22-periodic-wall.md) 至 [R29](R29-arithmetic-index.md) 的积分图计算，特别是辅助根的关系同伦、负开集消去高周期尾和特征零的局部化。这三处的新推导需要核验。其余同余比较用 [Xue 的整有限性定理](https://arxiv.org/pdf/2001.05805)、[Drinfeld 的比较定理](https://arxiv.org/pdf/1509.06059) 及 R27、R33 列出的系数输入。
4. 对真正非负的局部增强，使用 SG19、SG33–38 对普通旗的奇偶、分次及标号比较。若暂不用正性，以下证明给出 R29 (29.1) 中的超 Euler 版本。只为得到有序权公式，无需全部 Hecke 模的识别。

本稿按以上输入适用的群、特征及系数范围陈述；特别没有声称一切小特征已经处理。

## 3　温补偿恰为同一项

温普通公式按真正的算术椭圆来源求和，每个来源在全局有限中央化群上作有序平均。在原 \(D_0\) 每个 Iwahori 点及 \(x\)，SG41 (1) 取 \(e=0\) 给出每个分量元、每个有序权的迹等于 \(N_v\) 上相应固定旗的上同调迹。这里的旗是光滑真的，Euler 计算用交错类即可。\(x\) 的单根下，唯一的负权旗满足 \(N_x\in\mathfrak n_B\)，其迹为一。若 \(w\) 取平凡的全旗层，同样用 SG41 并加总所有权。

若 \(w\) 取正则字，则半单惯性中央化子是环面，Frobenius 与之交换，Deligne 轴必平凡。实际 Iwahori 字唯一命中相应的正则惯性主系，且该字重数一。可由 R32 §4 的 Jacquet 比较及有限 Bruhat 分解验证：剩余环面字的 Weyl 稳定子平凡，只有单位陪集匹配；归一化主系的每个组成有同惯性轨道中的 \(I^+\) 字，按可逆墙元可搬回指定字，故只能有一个组成。这是泛成员，有序温系数为一。反向相同参数给该主系，使用温输入的未歧环面诱导相容性。全局平均中这些点给平凡线。将所有地方同时对偶不改变不变量维数。故两端的温普通项恰分别为 \(d_x\)，包括端点中不止一个严格来源的情形。

## 4　证明

在 R34 所选的一份充分大系数处上，同时对原 \(D_0\) 的全部有序 Bernstein 权取分支。原层的所有候选特征零权已由 R33 的有限表分离。取新增 \(w\) 的正则字 \(\theta\)。由 [R31 (31.2)](R31-integral-automorphic-index.md) 和 [R32](R32-retained-ramification.md)，实际指标在全旗和正则字层相同。由 [R29 (29.2)](R29-arithmetic-index.md) 和 R32，Galois 指标也相同。写 \(p\) 为固定的一组原有序权，省略其它共同条件，有
\[
 \begin{aligned}
 A_{\rm aut}(1;p)-D_{\rm aut}(1;p)
                  &= A_{\rm aut}(\theta;p)-D_{\rm aut}(\theta;p),\\
 a_h(1;p)-d_x(1;p)&= a_h(\theta;p)-d_x(\theta;p).
 \end{aligned}
\]
第二式已经在全部严格剩余类上求和。两式中的 \(D_{\rm aut}=d_x\) 由第三节。正则惯性字不能中央化非平凡的 Arthur 轴，故 \(A_{\rm aut}(\theta;p)=a_h(\theta;p)=0\)。消元得
\[
                                  A_{\rm aut}(1;p)=a_h(1;p).                 \tag{35.2}
\]
全局轴非零时，在 \(w\) 的实际惯性单值由 R34 (34.4) 必为零，故两边同除 \(|W_L|/2\)。余下固定原层上的同余组恰为所求 \(\chi\)。于是 R23、R25 在每组有序权上给出
\[
 \dim p\, L^2_{{\rm disc},\chi}{}^{K}=
      \sum_{\psi'\in\mathcal E_\chi}
      \dim\operatorname{Hom}_{S_{\psi'}}
            \left(\epsilon_{\psi'},\bigotimes_{v\in D_0} A_{v,\psi',p_v}\right),        \tag{35.3}
\]
其中 \(A_{v,\psi',p_v}\) 是对应旗分支的 R25 正规函数上同调，使用 (23.4)。

由 SG38 (2)–(3)，右边是在每个地方按
\[
        [A_{v,\psi',p_v}]
          =\sum_{\pi_v}\dim(p_v\pi_v^{I_v})\,
                                       [\mathcal M_{v,\psi',\pi_v}]
\]
展开后的值，允许同时对偶。若该处没有给定有序权则该项为零。对固定的无序中心，实际 Iwahori 不可约模块的广义权特征线性无关，见 [Barbasch–Ciubotaru 定理 4.4.2](https://arxiv.org/pdf/1312.3316) 及 SG38 从连通中心化子到实分级角的约化。对不同无序中心先按权轨道区分。各处这些单射的张量积仍为单射。左边展开的系数是各个实际不可约表示的重数，因为其余地方的超特殊固定线均为一维。比较 (35.3) 两边的系数得 (35.1)。

## 5　限度

这个推导针对单根共振分支的归一化问题，条件见第二节。它不借用“整个弱类的正误差都同号”的假设。它尚不包含无此好点的退化参数、一般 Arthur 轨道、原坏处无 Iwahori 向量的表示，亦没有按普通总式分出可能的多个严格 excursion 副本。特别不能把 (35.1) 称为所有群和分歧的完整重数定理。
