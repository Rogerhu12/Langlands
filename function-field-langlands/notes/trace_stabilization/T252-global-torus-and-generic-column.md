# T252　全域乘字和一条实际泛列

沿 T251。取一份上算术椭圆来源 $\beta$，$Y_\sigma$ 是其全域自扭群。用 T247–250 于上分裂群 $B$ 及其实际内型 $J^+$，$\widehat B$ 的导群为 $K$。本条只处理分裂端全域算子，不涉及局部基本框的相对相位。

## 1　实际乘字

取一份 $Q$ 的有限阶自守字 $\chi$ 及对应的 $\widehat Q$ 值全域字，互反方向同 T193。取水平除子 $N\ne0$ 足深杀其主单位，$C_N$ 同 T251。设全域每腿的 $\widehat B$ 表限制到 $\widehat Q$ 为单一权 $\nu_i$，$\sum_i\nu_i=0$。$Q$ 在相应相对位置上只有这一组线丛修改。带腿 $Q$-shtuka 是腿基上的 $C_N$ 扭子，各次数片有限 étale。确按分裂坐标，末线丛是首丛张指定图除子，其沿 $N$ 有规范框。最终条件即带层 Picard 群的 $\operatorname{Fr}-1$ 方程，右端次数零。在每个次数片，Lang 映射有限 étale，因带层 $\operatorname{Pic}^0$ 连通。各次数片都有有理带层线丛，确普通 $\operatorname{Pic}^d$ 由 Lang 有点，有限域 Brauer 群零，沿 $N$ 可平凡化。核由泛平凡化与整框给出 $C_N$。每条腿固定一个几何图，故总次数不带剩余次数因子。

沿全部合腿取幺修改的幺点，按全域创生所用的相同余专门化送到联合几何泛点 $c^0$。定义字函数
\[
                        l_\chi(c^0 a)=\chi(a).
\]


按线丛张量，所有分腿、合腿、换层均可同时取相容基。只需固定有限批腿，余专门化统一取一份再作各投影。$l_\chi$ 在独立 Weil 作用下的特征为 $\prod_i\nu_i(\chi(\gamma_i))$。验证方向可先在 $Q$ 端独立完成。除以位于字核内的满次数格，无腿取自守函数 $a\mapsto\chi(a)$，沿对角创生正得这条函数线。带相反权的两腿对一个坐标作闭游程，在好处 Frobenius 由球相容即得所给值，因为相应平移在右字函数上作用为 $\chi$。Chebotarev 给一切单腿 Weil 元。多腿按张量乘法或附反权的静止腿归到单腿情形。不把点的搬运和函数的搬运混同。

沿投影 $q$ 拉回并逐点乘 $l_\chi$，得到带腿算子 $\mathcal M_{\chi,I}$，空腿即 $m_\chi$。它是有限 étale 字线的乘法；每个紧支截断、Hecke 换层及中心格的相应扇均可用。部分 Frobenius 同时作用于两张量因子，故有
\[
 \begin{aligned}
     R(g)\mathcal M_{\chi,I}
          &=\chi(qg)\mathcal M_{\chi,I}R(g),\\
     \mathcal M_{\chi,I}T_\gamma
          &=\left(\prod_i\nu_i(\chi(\gamma_i))^{-1}\right)
                            T_\gamma\mathcal M_{\chi,I}.
 \end{aligned}                                                     \tag{252.1}
\]
对任意有理 Satake 表先按各腿的 $\widehat Q$ 权分解，融合后任何交织都保合并权，故公式兼容所有插入。所取商投影只需在约化的支撑上定义，见 T251 §1。内型端同理，因模型有同一 $q$ 和相同外作用。


若 $X$ 是任意保留若干腿的实作全域列，即把一份等变正则矩阵列写成创生、附加腿 Weil 作用和收缩，则
\[
       \mathcal M_{\chi,I} C_X=C_{X^\chi}m_\chi,\qquad
       X^\chi(g_\bullet)=X(\chi(\gamma_\bullet)^{-1}g_\bullet).
                                                                 \tag{252.2}
\]
确把 (252.1) 每个因子移过附加腿，在代数矩阵系数上恰得逆代入。两头的静止反权腿因子为一。对闭游程这说明 $m_\chi$ 将 $\beta$ 严格广义块送往 $\chi\beta$，可用于 T251。不要求该全域列作为算子在任一带腿空间中只依赖它在 $\beta$ 的值。

## 2　选定一条分裂泛线

取 $Y$ 如 T230，进一步包括 $\chi\in Y_\sigma$ 的全部分歧、$\beta$ 的全部坏处、下面的基本资料及全域 Whittaker 字的非标准处。用 $\beta$ 的局部化作上头 $r_v^+$，并与指定下头对齐。取分裂端的反标准泛源 $I_0$。令
\[
                   a_0:I_0\longrightarrow\mathscr H_\beta(B)
\]
为 T248 (248.4) 的非零箭头，$Y$ 外取球线。R198 保证该实际副本有非零全域 Whittaker 积分。可增大 $Y$ 使球层上的这一泛函非零，因为所需向量固定几乎处处球层。对 $\chi\in Y_\sigma$，在 $I_0$ 上取各处保泛函的自扭同构
\[
                     L_\chi:\mathcal T_\chi I_0\longrightarrow I_0
\]
的积，$\mathcal T_\chi$ 表张上 $\chi\circ q$。则
\[
                        m_\chi a_0=a_0 L_\chi.                   \tag{252.3}
\]


两边都是从同一扭源到同一严格块，维数一。全域 Whittaker 积分在 $m_\chi$ 下不变，因为 $q$ 在幺根平凡。右端保此积分，因它在 $I_0$ 上的拉回是各处局部泛线的外积，且非零。归一是对真实反标准源作的。它也是 T243 的母保泛同构经归诱，因开胞遗传的代表可在单连导部取，商值为幺。故得 (252.3)。在未歧好处的幺正整主系上，自扭同构保球线的归一亦与之相合，可按球 Whittaker 在幺点非零直接检查。只需有限个字，另可将任何例外处都置入 $Y$。

## 3　全域列的取值

取 $\alpha_v\in\operatorname{Irr}(A_v,h_v)$，其中 $A_v$ 为下头的带荷分量群，$Q_\alpha=\boxtimes\alpha_v$。令
\[
        V_v=\alpha_v|_{N_v},\qquad N_v=\pi_0 C_K(r_v^+).
\]
按 T243 §2 及 T239 选 $W_v^\vee$ 上的 $E_v Z(\widehat B)$ 等变幂等，使像为 $\alpha_v$ 延到指定基本权。确该乘积为约化闭子群，群上正则函数限制满，取有限维 $ \widehat B$ 表再用半单性取直和项，最后按单一中央权取投影即可。T239 的补空间同样取该群稳定，见 T235。令 $W=\boxtimes W_v$，在同一框把 $Q_\alpha^\vee$ 看作 $W$ 的直和项。利用基本权配平，给
\[
                       z\in(Q_\alpha^\vee)^{\mathcal A}.
\]
它还被 $C_{\widehat B}(\beta)=SZ(\widehat B)$ 固定。


取有限批全域 Weil 元组 $\gamma$ 使 $\beta(\gamma)$ 的轨闭且稳定子正为 $C_{\widehat B}(\beta)$。可在一个忠实线性表示中取 $\beta$ 像的矩阵线性包的一组基，元素取于 Weil 像，因后者稠密。所取元生成的代数与全体相同，故保存全部不变子空间和中央化子。原表示半单，所取群的闭包在该忠实表示中也约化，得所需闭轨。延拓轨上的等变正则列
\[
       h\beta(\gamma)h^{-1}\mapsto h z
\]
为环境正则列 $X$，用取不变量正合性。按矩阵系数将它实现为 (252.2) 的一列；静止锚腿可加入 Weil 单位元。令
\[
                         f_z=C_X a_0 .
\]
在 LZ 的分裂 $\beta$ 块上，$f_z$ 即 $a_0\otimes z$，故已在 T247 (247.2) 的投影片中，且所给 $z$ 线性无关时 $f_z$ 也线性无关。对 $\chi=[a,\beta]$，
\[
           X^\chi(\beta(\gamma))
                   =X(a^{-1}\beta(\gamma)a)=a^{-1}z=z .
\]
所以由 (252.2)、(252.3) 和 LZ 的实际取值
\[
                       \mathcal M_{\chi,I} f_z=f_z L_\chi.      \tag{252.4}
\]
用的是 $z$ 在更大的 $\mathcal A$ 上不变，不仅在 $S$ 上不变。式 (252.4) 不必证明一切其它增强等型上的自扭谱约定。

