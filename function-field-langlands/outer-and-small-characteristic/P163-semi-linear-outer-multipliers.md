# P163　外图变换时半线性作用与中性标号上的射影乘子

取 $M/L$ 为 P101 模板，$L/k$ 可分循环，$\theta$ 为生成元，$b\in W_k$ 为其升。$M$ 不必是 $k$ 上某个母的基变。给 $M(L)$ 一份完整椭圆温头 $\Phi=(u,\iota)$，假设该头已有 [P162 (162.1)](P162-outer-Euler-centre-products.md) 的完整标号和泛唯一。用 $D=\widehat M,\ Z=Z(D),\ \Gamma_L$ 为当地钉扎作用，$\epsilon(h)$ 为 $h\in W_L$ 的图作用，$r$ 为半单化。写

$$
          A=C_D(\Phi)/Z^{\Gamma_L},\qquad
          R=C_D(r)/Z^{\Gamma_L}.
$$


## 一　搬运数据

取一个群 $\mathcal B$，给同态 $j:\mathcal B\to\mathbf Z$。对每个 $\gamma\in\mathcal B$ 有 $M$ 的保钉扎 $\theta^{j(\gamma)}$ 半线性自同构，按群律复合。根数据变换经过有限群，对偶钉扎变换为 $\omega_\gamma$，故

$$
              \omega_\gamma\epsilon(b^{-j(\gamma)}h b^{j(\gamma)})
                      =\epsilon(h)\omega_\gamma .
$$

取 $\Phi(h,x)=d(h,x)\epsilon(h)$。假定有 $m_\gamma\in D/Z^{\Gamma_L}$，使

$$
  m_\gamma\omega_\gamma(d(b^{-j(\gamma)}h b^{j(\gamma)},x))
                     \epsilon(h)(m_\gamma)^{-1}=d(h,x).            \tag{163.1}
$$

这是 $D$ 内的等式，允许 $m_\gamma$ 取任意代表。于是

$$
                  k_{\gamma,\eta}=m_\gamma\omega_\gamma(m_\eta)
                                         m_{\gamma\eta}^{-1}\in A.
$$

设这些数据在作用于 $\Phi$ 的轨、以及 $m_\gamma$ 和 $\omega_\gamma$ 上经一有限商选取。这一假设只对代数模型提出，实际腿的搬运一直按 $b^{j(\gamma)}$ 真正相乘。后文用到的母实施者满足该假设。

在实际表示上作用取逆预合成。由 (163.1) 作用于 $A$ 得 $\rho\mapsto\gamma\rho=\rho\circ({\rm Ad}(m_\gamma)\omega_\gamma)^{-1}$，同构类不依赖 $m_\gamma$ 的选择。在 $\rho$ 的稳定子上取实施者 $D_\gamma$，使

$$
                  D_\gamma D_\eta
                       =c(\gamma,\eta)\rho(k_{\gamma,\eta})D_{\gamma\eta}.
$$

则

$$
   {}^\gamma\sigma_\rho\simeq\sigma_{\gamma\rho},\qquad
                 U_\gamma U_\eta=c(\gamma,\eta)^{-1}U_{\gamma\eta}
                                                                    \tag{163.2}
$$

可由实际 $\sigma_\rho$ 的实施者在该稳定子上实现。对于泛件直接取保泛线的实施者，字用 $k$ 上一份非平凡加性字与 ${\rm Tr}_{L/k}$ 合成，按绝对简单根求和。保钉扎域搬运保持此字。

## 二　等变提升与矩阵代值

补足 [P128](P128-WD-projective-transport.md) 在外图中的变动。取上述有限商 $\mathcal B_0$，把 $j$ 模所需的有限周期纳入其中，先限于 $\rho$ 的稳定子。在 $(D/Z^{\Gamma_L})\rtimes\mathcal B_0$ 内，分别取满足 (163.1) 中 $r$ 或 $\Phi$ 条件的群 $\widetilde R,\widetilde A$。它们是 $R,A$ 对该有限商的扩张。它们同时嵌入

$$
                         (D/Z)\rtimes\mathcal B_0 .
$$

确在恒等分量方向的核是满足 $\epsilon(h)(z)=z$ 的中央元模 $Z^{\Gamma_L}$，即幺。像为闭子群，特征零下即闭嵌入。这里先用不动中心作商才能把 (163.1) 写成逐值等式。

$r$ 的实权恢复轴对角，故 $\widetilde R$ 保持该对角和升元的权空间，$\widetilde A$ 是 $N$ 的稳定子。按 P128 §二 取根值乘子 $c$ 的中心扩张 $\mathcal B_0^*$。相应拉回的 $\widetilde R^*,\widetilde A^*$ 仍闭嵌入 $(D/Z)\rtimes\mathcal B_0^*$。用 [S054 (208)](S054-outer-orbit-lift.md) 的开轨分次自由解消，等变地虚整提升 $\rho^\vee$ 及其 $D_\gamma^\vee$，新增中心取逆字。各项 $E_i$ 嵌为后一大群表示 $W_i$ 的直和项。取闭值投影 $e_i$，由 S054 (209) 实施几何矩阵。

实际群及域同构搬运修改图和融合核，方式与 [P111 §二](P111-neutral-Levi-equivariance.md) 相同。这里锚腿只取绝对中央字零的表示，按 S054 用诱导表示的几何直和项。对辅助腿的 $(h_i)$ 及相应分量 $(D\epsilon(h_i))$，搬运后改用 $b^{j}h_i b^{-j}$ 和相应的新分量。设 $f$ 为矩阵，则搬运后的闭值为

$$
  W_i(m_\gamma,[\gamma])\ f((r(h_i)))\
                           W_i(m_\gamma,[\gamma])^{-1}.
$$

确先由腿的几何基点沿 $b^j$ 搬动，Weil 作用按上述共轭，绝对核用 $\omega_\gamma$ 搬动，最后将 (163.1) 代入矩阵的 $D$-等变式。此处 $D$ 对 $(d_h)$ 的共轭是 $d_h\mapsto a d_h\epsilon(h)(a)^{-1}$。若把搬运核的张量识别调为钉扎时差一个中央元 $z$，相应的各腿调整正是这份同时共轭，矩阵的绝对中央字零使该调整消去。辅助腿按 [S048 (189)](S048-finite-excursion-algebra.md) 在同一锚上创造与收缩，故调整在所有分量上来自同一 $z$。两次几何搬运与一次的张量自然同构之差也只是中央元，在锚上平凡。此处不将 $b^{[L:k]}$ 作为几何基点的恒等提升。

于是任一整提升搬到 $\gamma\rho$ 的整提升。取 P162 的 Euler 单列即得 (163.2) 第一式。对稳定子取上段的等变提升，矩阵搬运与原投影的差在闭值为零。

## 三　行列式

可取受 $\mathcal B$ 保持的中央满次数格。用 $Z(M)$ 的 $L$ 有理余标在 $k$ 的同一素元的高幂上取值；它们在分裂中心给满格。若中央字不在任一满格平凡，可先用一份受搬运保持的未歧字抵消。确幺正中央字在次数格上的无限部分取在幺正未歧字环面的不动点，选高幂后落在其单位部。由物理中心格到交换商格为有限指数，幺正未歧字在不动 Lie 代数仍满，故先选不动字再取高幂格即可。调整后的对偶次数字也可选在 $(Z^{\Gamma_L})^\circ$ 的搬运不动单位部，由特征零平均。这不改 (163.1) 的 $m_\gamma$ 和实际乘子。

固定实际稳定子的任一初始实施者，乘子为 $d(\gamma,\eta)$。在

$$
          {\rm Ext}^a_{M(L)/\Xi}
                      (i^*T_{W_i}i_!g,\sigma_\rho)
$$

上用源的逆搬运、靶的正搬运。源的乘子为 $c^{-1}$，因 $g$ 保泛、$W_i$ 新中心取逆字。因此 Ext 乘子为 $dc$。在每个有限维 Ext 上以闭值零矩阵的理想按幂过滤，如 P162 §一，过滤有限且受搬运保持。相伴分次上广义一幂等的像保持该乘子。按整系数及次数交错取行列式，所得乘子为

$$
                 (dc)^{(M_\rho e_g)_{\sigma_\rho}}=dc .
$$

一维射影作用说明 $dc$ 是余边界。这给 (163.2) 第二式。若须酉实施者，先取模一的 $c$，按标量模调整不改该等式。此步只使用几何对象在普通目标上的 Euler 重数一。
