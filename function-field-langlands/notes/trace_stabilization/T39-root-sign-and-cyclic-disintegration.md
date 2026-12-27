# T39　任意轴的根数、循环延拓和非交换稳定权

本条对任意有限惯性独立成立。只假定上域参数有给定的下域延拓，不要求上域处处未歧、不要求有 Arthur 包及普通重数。给出 T38 的预言端如何沿全裂球筛求和，说明哪一个真正的扭谱迹需要计算。

## 一　根数的正交降维

固定分裂群的对偶 $\widehat G$、参数 $\psi=(\tau,\iota)$，记 $h=\iota|_{\rm diag}$、$t_A=h(-1)$，$K=\widehat G_{\rm der}$。使用 [R23 (23.1–2)](../root/R23-global-epsilon-and-tail.md) 的正交空间
$$
       W=\mathfrak k_{-1},\qquad
       P_X=H^1(\bar X,j_* W_\tau)_{F_{\rm ss}=\sqrt q},
       \qquad\epsilon_\psi(s)=\det(s|P_X).
$$
若 $s$ 是三元组与 $\tau$ 的有限阶中央化元，$\psi$ 在 $K'=C_K(s)^\circ$ 与共同中心中因子化，记该低参数为 $\psi_s$。则
$$
                       \epsilon_{\psi_s}(t_A)=\epsilon_\psi(st_A).      \tag{1}
$$
确因低端的 $W$ 是 $W^s$，取 $s$ 不变量是幂等直和，故低端空间是 $P_X^s$。任一正交空间 $P$ 上的有限阶正交元 $u$ 都满足
$$
                (-1)^{\dim P^u}=(-1)^{\dim P}\det(u|P),               \tag{2}
$$
由非实本征值成对得到。而 $t_A$ 在 $P$ 上为负一。低端取导单连正规补全不改 $\operatorname{Ad}$ 和所用全部空间。

## 二　循环字的准确符号

令 $\pi:Y\to X$ 是几何连通、循环群 $\langle\theta\rangle$ 阶 $n$ 的曲线覆盖，允许野分歧。给一个下域延拓 $\psi$。上域 $P_Y$ 以这份延拓作用 $\theta$。若 $c$ 是任一与 $\psi$ 交换、$c^n=1$ 的元，$\lambda:\Gamma_F\to\mathbf Z/n$ 为该循环字，置 $\psi_c=(\tau c^\lambda,\iota)$。则
$$
                  P_{X,c}=P_Y^{c\theta},\qquad
   \boxed{\epsilon_{\psi_c}(t_A)=
                 \epsilon_\psi(t_A)\epsilon_{\psi|_E}(c).}             \tag{3}
$$
第一式可能按拉回约定把 $c$ 换成 $c^{-1}$，不影响第二式。证明是先沿无分歧开集下降，再用通常 $j_*$ 延伸。有限映射直像无高阶，与通常开嵌入直像交换，特征零下取不变量为直和因子。上同调及 Frobenius 广义特征空间均可取同一因子。对两次下降代入 (2)，比值就是 $\det(c|P_Y)$。特别，若上域未歧，则上域全部辛 Weil 因子的根数一，故所有延拓的 $\epsilon(t_A)$ 相等。若 $n$ 为奇，第二因子也必为一。

更一般，对与 $c$ 交换的 $s$，按 $P_Y$ 中的 $s$ 不变量重复此法，得到
$$
 \epsilon_{\psi_c}(st_A)=\epsilon_\psi(st_A)
                              \det(c|P_Y^s).                           \tag{4}
$$
若 $\psi_s$ 实际可定义且 $c\in K'$，末因子就是 $\epsilon_{\psi_s|_E}(c)$。这些式子也给出了有非平凡上域 Arthur 符号时的准确抵消。

## 三　按严格来源求和，无需在普通迹上先分离严格来源

在 T38 (4) 的一个方向、一个限制球弱块中，任取一份上域严格来源 $\beta$。给定该条的 $\delta$，用在 $\delta$ 上取一的延拓 $\psi$ 固定线性化。令 $S=C_K(\beta)$，$Z=Z(K)$，均有限，$S$ 中每元的阶除 $n$。下域固定中心字的全部延拓由 $[c]\in S/\!\operatorname{Ad}S$ 给出，中央化群 $C_S(c)$。于是
$$
 \begin{split}
 \sum_{[\alpha]:\,\alpha|_E=\beta}
      {|Z|\over |C_K(\alpha)|}\epsilon_\alpha(t_A)
     &= {|Z|\over |S|}\sum_{c\in S}\epsilon_{\psi_c}(t_A)\\
     &= |Z|\epsilon_\psi(t_A)\,
                         1_{\epsilon_\beta|_S=1}.                     \tag{5}
 \end{split}
$$
当 $\epsilon_\beta$ 非平凡时右侧零，与延拓选择无关。平凡时也与选择无关，见 (3)。这里比较的是主稳定项。普通项还须加真低的各个 $s$，其符号为 (1)。例如所有位置都取局部恒等增强的理想端件，则完整普通答案是
$$
           |S_\alpha|^{-1}\sum_{s\in S_\alpha}\epsilon_\alpha(st_A)
                                 =1_{\epsilon_\alpha|_{S_\alpha}=1}.  \tag{6}
$$
特别注意理想端件要求局部极端分量由泛母给出，同时要核实所有 $s$ 对该分量取值一。此最后条件在一般局部头上须直接由规范温转移给出，不能仅从主稳定行的首项读数推出。

T38 的 $x_{\mathcal C}$ 可以取该弱块实际主稳定端点减去 (5) 左侧按 $\mathcal C$ 的各份之和。只要比较给出 $ST_F=|Z|T_E^\theta$，且上域真实扭谱的端点总读数等于
$$
          \sum_{[\beta]\in\mathcal C'}\epsilon_{\psi(\beta)}(t_A)
                                             1_{\epsilon_\beta|_{S_\beta}=1},\tag{7}
$$
便有 T38 (1)，故原弱块端点成立。上域处处未歧时 T35 和 R03 给 (7) 的球严格线候选证明。上域有分歧时 (7) 是应证的域作用迹，并非普通维数的推论。

