# T81　允许正维全局稳定子的新增 Iwahori 点公式

本条用 R08 §1–3、R09、SG04 及 SG05 (1)。SG05 (2) 在原文只为有限稳定子。这里保留一般约化稳定子，关注实际离散部分，允许有嵌入连续谱的原子。给定有限个保持当前严格参数的针定自同构，还保留它们的作用。此后在 T82–84 用于实际孤立 Weyl 返回。

## 1　约定

令 $M$ 为全域函数域上的分裂群，双侧满足上述输入，$\widehat M$ 的导群单连。若有中心，先固定离散中心格使中心商紧，用真正的模中心离散谱。固定弱类及一份严格参数 $\sigma=\tau h(a^{\deg})$，相容 Arthur 轴 $\phi$，$\tau$ 纯权零。令
\[
        S=Z_{\widehat M}(\tau,\phi),\quad
  \Gamma_\sigma=\{(k,\delta):\delta\in\Delta,\
      {\rm Ad}(k)\delta(\tau,\phi)=(\tau,\phi)\}
              \subset\widehat M\rtimes\Delta .
\]
$\Delta$ 是一份有限针定自同构群，可以取一份固定相对 Weyl 元的循环群；假定它保所用中心格，且只取稳定该严格参数的元素。中心扭的有限等源按 R08 切片先分枝。以下自同构用标准群代表运输，若有有理内共轭，按球局部紧固定向量的常规识别。$\Gamma_\sigma$ 约化，其单位分量为 $S^\circ$。


固定原层 $D$，记 $T$ 为有限多个新增好点，所有 $v\in T$ 上 $\sigma$ 未歧。在这些点从超特殊层改成 Iwahori，取原半单球中心。记
\[
 c_v=\tau(F_v)_{\rm ss},\quad t_v=c_v h(\sqrt{q_v}),\quad
 e=d\phi(E_{12}),\quad J_v=Z_{\widehat M}(c_v,\phi),\quad
 \mathcal P_v^\vee=\mathrm{HH}_0
       \{B:t_v\in B,\ e\in\mathfrak n_B\}^\vee .
\]
此处 $\mathcal P_v^\vee$ 表 SG04 的实际 Iwahori 左模，$J_v^\circ$ 在其上平凡。若 $\Gamma_\sigma$ 包含外算子，$c_v$、$h$、$e$ 均稳定。其作用是旗的自然搬运，配合物理针定自同构对 Hecke 代数的作用。这里采用 GAE/SG05 的自同构自然性：针定自同构作用于原全层的丛、修改、卫星标签及路径泛函，层映射、融合和各腿一同搬运。局部旗对应在同一搬运下是原几何对应，标准 IC 的运输用开 Schubert 胞的常值归一。若用图元的两个提升相差内变换，几何侧按随框架的同时共轭，物理侧按相同内变换搬运。相应的局部自交织规范仅需按新增球线定标。


选点另要求 SG05 使用的好点条件，可用 T82 的合格点。对分裂约化群母的 GAE 扩展，以下单列为输入；半单 GAE 原文没有写中心正维版。

## 2　等变平凡化只需在单位取值

在 R08 §1 的切片上，真实局部幺幂变量为
\[
                        u_v(u)=\tau(F_v)_{\rm unip}\ u^{\deg v}.
\]
二者交换，且 $\tau(F_v)_{\rm unip}\in J_v$ 中央化 $\Gamma_\sigma$。SG04 的开轨向量丛沿 $u_v$ 拉回，在 $S$ 的幺幂纤维完备化上是一份有限秩 $\Gamma_\sigma$-等变向量丛 $\mathscr P_v^\vee$。这里对 $S$ 用共轭作用，$\Gamma_\sigma$ 也按共轭延拓。SG05 §1 的剪切次数给局部丛沿对角次数零。取其在 $u=1$ 的纤维 $P_v^0$，暂不要求固定全部局部 Hecke 算子。则
\[
                    \mathscr P_v^\vee\simeq \mathcal O\otimes P_v^0
                                  \qquad\Gamma_\sigma\text{ 等变}.            \tag{81.1}
\]
证明先在幺幂锥用约化群不变量正合性选取一份等变的纤维基提升，即一份从常向量丛的等变映射。其非同构集闭而不变，若非空必含单位，矛盾。因任一幺幂元在 $S^\circ$ 内可收缩至单位。再沿每阶增厚等变提升，模原锥已同构，立即处处同构。取逆极限。原层作用在正则腿而非此丛，故 (81.1) 保原层作用。


纤维 $P_v^0$ 中 $\Gamma_\sigma^\circ$ 作用平凡，且连同局部实际 Hecke 和实现群自同构的算子，半单化与 $\mathcal P_v^\vee$ 相同。确在 $J_v$ 中 $\Gamma_\sigma$ 的中央化群约化，$\tau(F_v)_{\rm unip}$ 可在其中收缩到一。收缩曲线上的向量丛沿去零点等变同构。因此每个局部 Hecke 元与任一 $\gamma\in\Gamma_\sigma$ 的乘积的迹在两端相同。取 Hecke 元为一，先用约化群有限维表示的特征标及 SG04 (1) 得连通部作用平凡，再用有限群半直积代数的有限维像得到所述半单化。此处如 $\gamma$ 属外分量，它在局部 Hecke 上同时作针定搬运。

## 3　取实际离散

在固定的 $\sigma$ 形式分支上，按 R08 §2 对齐框架，并先取升元的对角次数零。对原层得到形式模 $\mathscr B$，有 $S$ 共轭作用和 $\Gamma_\sigma$ 搬运，且
\[
                 T_{D,T,\sigma}
               \simeq \left(\mathscr B\otimes
                                \bigotimes_{v\in T}P_v^0\right)^S.           \tag{81.2}
\]
这是 SG05 (1) 和 (81.1)。若 $\mathscr B$ 只按其有限型子模及中心完成给出，下式直接在有限等型上理解。因为 $P_v^0$ 在 $S^\circ$ 上平凡，只需要
\[
         B=\mathscr B^{S^\circ}[\mathfrak n^\infty],
\]
其中 $\mathfrak n$ 是 R08 的 $k[[\mathfrak s]]^S$ 不变量极大理想。它由有限多个等变函数生成。


由 R08 (8.5)–(8.6) 及好点系数的 Hilbert 正规性，实际离散是 (81.2) 中的 $\mathfrak n$ 幂挠子。取有限群不变量正合，幂挠子与张量常向量空间交换，故得到原层及搬运算子的等式。保留新增局部 Hecke 时，(81.1) 后每个局部算子的系数是 $S^\circ$ 不变量。$k[[\mathfrak s]]^{S^\circ}$ 有限于 $k[[\mathfrak s]]^S$ 且在本分支上只在一个极大理想处，故此极大理想的幂也杀掉参与的有限维空间。沿该理想的零化子滤过取类，各层上的局部算子只在 $u=1$ 取值。注意某个 $S$ 等型的空间可能不预知有限，但被 $\bigotimes P_v^0$ 检测的等型一定有限，由 (81.2) 的离散部分有限性可知。对有限个 $T$ 统一取这些等型及其 $\Gamma_\sigma$ 轨道，或在无限组允许点中每个等型选一份检验见证。$\pi_0 S$ 有限，所以总共只要有限个见证。于是有
\[
 \boxed{\quad
 [\,L^2_{{\rm disc},D,T,\sigma}\,]
   =\left[\left(B\otimes\bigotimes_{v\in T}
                   \mathcal P_v^\vee\right)^{\pi_0 S}\right].\quad}          \tag{81.3}
\]
等号是保留原层、新层及 $\Delta$ 算子的 Grothendieck 等式，包括原层和地方 Hecke 组合的扭迹。尚未用任何 $L^2_{\rm disc}$ 只含全局椭圆参数的假设。

