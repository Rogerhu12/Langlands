# P128　由 Euler 重数一恢复带轴标号的射影乘子

沿 [P127](P127-WD-Euler-frequencies.md)。本篇只在已经完成该篇推论的一份分裂模板的椭圆完整温标记上工作，将群记为 $M/L$，$D_M=\widehat M$，$Z_M=Z(D_M)$。置

$$
     A=C_{D_M}(\Phi)/Z_M,\qquad
     R=C_{D_M}(r)/Z_M,\qquad
      V=\mathfrak d_M(r=|\cdot|),\qquad R_N=A.
$$

可取 $u$ 有限像。假设在全部中性荷上 $M_\rho e_g=e_{\sigma_\rho}$ 与 (127.2) 的选择无关，$\rho\in\operatorname{Irr}A$，且所有普通成员已由此逐一标号，$g=\sigma_{\bf1}$ 为唯一泛件。**不假定某一几何对象等于 $\sigma_\rho$ 的单个移位。**

## 1　搬运群及结论

令 $\Gamma$ 通过有限群作用于 $M$ 的钉扎，同时通过循环域扩张 $L/k$ 的自同构作用于 $L$。域的 Weil 提升按一份 $j:\Gamma\to\mathbf Z$ 取 $b^{j(\gamma)}$，其中 $b\in W_k$ 提升域生成元。纯钉扎搬运取 $j=0$。记对偶钉扎为 $\omega_\gamma$。假设每个 $\gamma$ 都有 $m_\gamma\in D_M/Z_M$ 使

$$
   {\rm Ad}(m_\gamma)\omega_\gamma
          \Phi(b^{-j(\gamma)} w b^{j(\gamma)},a)=\Phi(w,a)
                  \quad(w\in W_L,\ a\in SL_2).                     \tag{128.1}
$$

等式在 $D_M$ 内判断。取 $m_1=1$，写

$$
         k_{\gamma,\eta}=m_\gamma\omega_\gamma(m_\eta)
                                            m_{\gamma\eta}^{-1}\in A .
$$

在 $\Phi$ 的像、其对角及 $N$ 上这些数据可经一个有限商 $\Gamma_0$ 选取。确域生成元的 $[L:k]$ 次幂是 $W_L$ 元，共轭 $u$ 的像只有有限多个，绝对值不变。只对代数表示降至这一有限商，实际几何搬运始终在 $\Gamma$ 上做。

对 $\gamma\rho=\rho\circ({\rm Ad}(m_\gamma)\omega_\gamma)^{-1}$ 有

$$
                     {}^\gamma\sigma_\rho\simeq\sigma_{\gamma\rho}.
$$

在稳定子 $\Gamma_\rho$ 上取 $\rho$ 空间的实施者 $D_\gamma$，沿有限商取值，满足

$$
                D_\gamma D_\eta=
                    c(\gamma,\eta)\rho(k_{\gamma,\eta})D_{\gamma\eta}.
$$

则在 $\sigma_\rho$ 上可取实施者 $U_\gamma$ 使

$$
                     U_\gamma U_\eta=c(\gamma,\eta)^{-1}
                                                  U_{\gamma\eta}. \tag{128.2}
$$

逆号对应 (127.2) 的出发表示为 $\rho^\vee$。实际群的作用取逆预合成，泛字由 $k$ 的字沿迹拉回，故不变。泛件恒可取保泛线的实施者。

先约定中央格。取 $Z(M)(L)$ 内由所有中央余标在 $k$ 的同一素元充分大幂上取值生成的格 $\Xi$。它为满次数格且受搬运保持。格商的计算 (12.2)–(12.7) 只用这两项与中央字在其上平凡，P127 也可自始在 $L$ 上用这个格。若先作幺正未歧扭才使 $u$ 有限像，在保持 (128.1) 的情形可取对所有搬运不变的扭。确 Frobenius 的适当正幂同时杀惯性上的共轭、且 $u$ 在该幂的值中央，因椭圆性使其模中央阶有限。再取包含域作用周期的幂，使值在 $Z_M^{\omega(\Gamma)}$ 内。取更高幂落在其单位环面中，即可在同一环面取根。搬回时中央字扭在每个实际搬运下不变，实施者乘子不改。

## 2　开轨上的等变虚提升

先将 $\Gamma_0$ 换为 $\rho$ 的稳定子。在
$(D_M/Z_M)\rtimes\Gamma_0$ 内，取满足 (128.1) 中 **$r$ 的等式** 的全部 $(m,\gamma)$ 组成 $\widetilde R$。它以 ${\rm Ad}(m)\omega_\gamma$ 作用于 $V$，其 $N$ 稳定子为 $\widetilde A$，即满足 (128.1) 全部条件的群。两群各自为 $R,A$ 对 $\Gamma_0$ 的扩张。两者共用截面 $a_\gamma=(m_\gamma,\gamma)$。因为 $r$ 的 Frobenius 实权恢复对角，$\widetilde R$ 保持对角，特别保留负对角给多项式环的分次。

可使 $c$ 取有限根值，确 $D_\gamma$ 取行列式一，则 $\rho(k)$ 行列式有限阶，按行列式公式即得。取相应有限中心扩张 $\Gamma_0^*$ 使乘法截面满足 $[\gamma][\eta]=c(\gamma,\eta)[\gamma\eta]$，对上述三群作拉回。$A$ 上的 $\rho^\vee$ 用 $D_\gamma^\vee$ 扩张到 $\widetilde A^*$，新增中心以逆字作用。由原第十二章引理 12.4 的分次解消，改用 $\widetilde R^*$ 而非 $R$，得

$$
      [\rho^\vee]=\sum_j a_j[E_j|_{\widetilde A^*}].
$$

确 $\widetilde R^*$ 是约化群的有限扩张，齐性丛的开推前、有限生成子模、极小分次自由解消都可保等变及新增中心逆字。逐个 $E_j$ 嵌为
$(D_M/Z_M)\rtimes\Gamma_0^*$ 有限维代数表示 $W_j$ 的 $\widetilde R^*$ 直和项。可用大群坐标环到闭子群坐标环的满射，取有限维子模并取逆字部分。选 $\widetilde R^*$ 等变投影 $e_j$，以原 (127.2) 作几何矩阵 $P_j=p_j(\mathcal F_j)$。这样取的 $E_j$ 仅在闭值处保搬运，不先要求 $P_j$ 在实际几何 Hecke 对象上严格不变。

## 3　实际矩阵的幂零差

先不扭开轨投影，只看未切的

$$
      H_j^i=\operatorname{Ext}^i_{M(L)/\Xi}
                     (i^*T_{W_j}i_!g,\ \sigma_\rho).
$$

它们总维有限，由原 (12.2)–(12.7) 的紧性、可容性。固定 $W_j$，考虑所有有限 Weil 元组上的 $D_M$ 等变 $\operatorname{End}(W_j)$ 值正则函数生成的矩阵作用。把两个元组拼到一起，和与积仍是同类矩阵，作用复合律照原 (12.12)。为避免评价依赖于某一几何作用的核，先在形式矩阵代数中记 $J$ 为在 $r$ 代值为零的双边理想。它在每个 $H_j^i$ 上的像是幂零理想。确任一代值为零的矩阵满足其在零值处的 Cayley–Hamilton 关系，故自身幂零。理想的像在有限维代数中全由幂零元组成，因 $1-ab$ 对任一代数元 $a$ 和任一理想元 $b$ 可逆，理想包含于 Jacobson 根基。有限维根基幂零。预合成只把代数换成相反代数。

按 [P111 §二](P111-neutral-Levi-equivariance.md) 及原 R219 §一 的对应图，用幺正泛归一的 $g$ 实施者和 $W_j(1,[\gamma])$ 给 $i^*T_{W_j}i_!g$ 的搬运。实际乘子为 $c^{-1}$，因为 Satake 的中央调整在中性表示上为一，且域基点按 $b^{j(\gamma)}$ 真正复合。预合成矩阵在此搬运下仍为矩阵，其闭值为原闭值被

$$
                    W_j(m_\gamma,[\gamma])
$$

共轭，按 (128.1) 逐个腿作用代入可见。故 $J$ 在搬运下保持，且搬运 $P_j$ 与原 $P_j$ 之差落在 $J$，因为 $e_j$ 对 $\widetilde R^*$ 等变。这里没有把原 R374 在纯椭圆半单头上的真纤维公式应用到 $r$。

任意搬运 $\gamma$ 即使不固定 $\rho$，也将一份 (127.2) 的开轨提升搬到 $\gamma\rho$ 的一份提升。特征标号与泛件均按搬运相容，格保留，故其 Euler 整列在普通目标上被同样搬运。由假设整列唯一，得到标号置换结论。以下在稳定子上取任意初始实际实施者 $U_\gamma^0$，乘子记为 $d(\gamma,\eta)$。

## 4　取交错行列式

在 $H_j^i$ 上由靶的 $U_\gamma^0$ 和源的逆搬运给出的算子乘子为 $dc$。它保持 $J$ 各次幂过滤。故在相伴分次上，$P_j$ 的像各有同一乘子 $dc$ 的真正射影作用。幂等保过滤，其在相伴分次上之像的总维正是原像的维数，即

$$
              \dim\operatorname{Ext}^i(i^*A_j(g),\sigma_\rho).
$$

取全部这些分次像的行列式，按 $(-1)^i a_j$ 作乘积。所得一维射影作用的乘子是

$$
              (dc)^{\sum_j a_j\,{\rm EP}(i^*A_j(g),\sigma_\rho)}
                            =(dc)^1 ,
$$

末等号正是 $M_\rho e_g=e_{\sigma_\rho}$。因此 $dc$ 是余边界，以该行列式的一维标量逆乘 $U_\gamma^0$，便得 (128.2)。若需要单位算子，先取单位实施者并在最后除去标量模，即可保持给定单位根乘子。

**要点。** 用到的幂零过滤只在有限维 Ext 空间上，不要求全局几何层上存在一个有限统一幂次。对 $\Gamma$ 没有强加域提升的有限周期，这允许 $\Gamma$ 含形式无穷循环作用。
