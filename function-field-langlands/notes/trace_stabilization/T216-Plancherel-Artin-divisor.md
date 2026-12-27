# T216　Plancherel 除子由相反两份部分 Euler 积给出

承 T215 的分裂模板，取任意真实内型和实际抛物 $P=MN$，任意不可约普通 $M(k)$ 表示 $\pi$。记 $\bar P$ 为反向。令 $R=\operatorname{Lie}\widehat N$ 为按模板和同一旗型取得的 $\widehat M$ 表示，$z$ 为 $M$ 连通未歧字环面变量。记
\[
 V_z=R\circ(\phi^{\rm ss}_\pi z),\qquad
 C(V)=\frac{L(1,V)L(1,V^\vee)}
                  {L(0,V)L(0,V^\vee)} .
\]
在归一诱导上，双向**未归一**标准交织复合为 $\mu_P(\pi_z)^{-1}$。则
\[
 \boxed{\displaystyle
          \operatorname{div}\mu_P(\pi_z)
                    =\operatorname{div} C(V_z).}                 \tag{216.1}
\]
这就是 54db/R473 (473.1) 在本题环境下的形式，因 $\epsilon$ 因子为非零常数乘 Laurent 单项式。测度常数和参数倒向上的单位不影响等式。下证先用全超尖，再取所有组成。

## 1　无单值修正的局部除子

有完整几何 Frobenius 半单 WD 表示 $(r,N)$。写 $Q=r^I/(\ker N)^I$，$T$ 为其几何 Frobenius。由 $r(w)Nr(w)^{-1}=|w|N$ 有
\[
       (\operatorname{im}N)^I\simeq Q\otimes|\cdot|,
 \qquad Q_{\rm dual}\simeq Q^\vee\otimes|\cdot|^{-1}.
\]
使用有限惯性时取不变量正合，取对偶与取不变量交换。固定一个正中央权块，记未歧扭为 $X$。


用 $(r,N)$ 替代 $(r,0)$ 时，$L(1,V^\vee)/L(0,V)$ 的比值乘
\[
            \frac{\det(1-X^{-1}T^{-t})}{\det(1-XT)}
                         =\det(-XT)^{-1}.
\]
故除子不变，交换两向同理。如此比较只须半单局部相容，不要求重复的标记点单值相同。

## 2　两份全域函数方程

先取超尖 $\pi=\tau$。按 T215 作有限中央扭及重复整体化，最后平移复原。选 $\Pi$ 的任一严格算术来源 $\Sigma$，地方半单相容和抛诱导相容按 [Li–Huerta, Theorems A、C](https://arxiv.org/abs/2301.09711) 与 GLa 的环面、归诱相容。令 $V=R\circ\Sigma$，把 $z$ 改写为全域有理次数变量，各地按次数拉回。对每个中央权块用未扭的 lisse 系统取全域 $L$ 函数后再作形式变量代入，故不必先要求每个复数扭字是连续 Galois 字。每个权对抛物正方向配对严格正，不会将整个变量环面代入常值极点。

取有限 $S$ 含全部标记点及坏点，令
\[
 c^S(z)=\frac{L^S(0,V_z)L^S(0,V_z^\vee)}
                    {L^S(1,V_z)L^S(1,V_z^\vee)}.
\]
未歧球线的两向 Gindikin–Karpelevich 标量，分别在原室和反室识别后取亚纯延拓，其积就是 $c^S$。只在延拓后作乘积，不假设两个相反级数有共同绝对收敛域。


Mœglin–Waldspurger *Spectral decomposition and Eisenstein series*, IV.1.10 的两向交织复合恒等式在 $\Pi$ 上给
\[
       \sum_{w\in S}\operatorname{div}\mu_{P,w}(\Pi_{w,z})
                         =\operatorname{div} c^S(z).
\]
另一方面对 $V$ 和 $V^\vee$ 分权块各用一次全域函数方程，完整 Euler 积的同一算式仅余 $\epsilon$ 单位，故
\[
              \operatorname{div} c^S(z)
                  =\sum_{w\in S}\operatorname{div} C(V_{w,z}).
\]
相关函数方程及归一参见 [Gan–Lomelí, JEMS 2018, (5.3)、§6 及 (6.2)](https://pure.mpg.de/rest/items/item_3185258/component/file_3451109/content#page=26)。在原当地群即分裂时，该文 Theorem 6.1 已直接给极大抛物的更强标量式。这里的全域交织只需要实际尖资料，未在非拟分裂处使用分裂当地的根轨公式。

## 3　非标记处的核消与所有实际子商

$S$ 中非标记处是分裂群，$\Pi_w$ 为一份 Borel 主系组成，所给半单头就是该环面参数。所有这些点逐点有
\[
            \operatorname{div}\mu_{P,w}(\Pi_{w,z})
                         =\operatorname{div} C(V_{w,z})
\]
由 [Gan–Lomelí, §6, Theorem 6.1 之前的主系计算](https://pure.mpg.de/rest/items/item_3185258/component/file_3451109/content#page=26) 及 §1。任意抛物可沿相邻旗分解，所过每条半直线上的所有根空间各进一次，包含倍根。各向权均在同一开半空间。


于是仅余标记点。$v_i$ 的当地群、尖资料和剩余次数均相同，按 §1 都读同一半单参数。$u$ 为全域次数变量到任一 $v_i$ 的当地变量映射，它是同一满秩字符坐标中的有限满幂同源。得到
\[
               d\,u^*\operatorname{div}\mu_P(\tau_z)
                         =d\,u^*\operatorname{div} C(V_z).
\]
除子群无挠，满同源的除子拉回单射，故得到 (216.1)。

一般 $\pi$ 取超尖支撑 $(M_0,\tau_0)$。把超尖结果分别用于 $M_0\subset G$ 和 $M_0\subset M$。在 $M_0$ 的完整未歧字环面上，相邻旗分解将两份 Plancherel 标量之商写成仅含 $M$ 外根的乘积，以交织的传递性即为 $P$ 对整份 $M_0$ 到 $M$ 诱导的双向逆标量。参数侧亦按内外根直和相除。这样先在完整环面上消掉内根，余下的两份有理函数之比是 Laurent 环的单位。将参数再限制到固定内侧资料、只变 $M$ 外变量，每个外根在该方向仍有非零权，故限制有定义，单位仍是单位。各交织在收敛域由幺根积分对诱导资料的箭头自然，再取有理延拓。因此整诱导上的双向标量经正合诱导传给每个子商。可对固定内侧资料先取足远正室和足远反室，积分收敛域各自存在，不必在内根极点取两个未定式之商。合用半单头的归诱相容即得 (216.1)。

