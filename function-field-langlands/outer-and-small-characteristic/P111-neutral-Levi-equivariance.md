# P111　中性谱作用对分裂母和域搬运的相干性

本篇处理分裂 $G/k$，中心为环面、导群单连，循环 $L/k$ 的一个域生成元 $\theta$。全部荷为零。在 [P095](P095-cyclic-elliptic-lifts.md) 的记号中令

$$
     D=\widehat G,\quad K=D_{\rm der},\quad Z=Z(K),\quad
       C=C_K(\lambda),\quad T=C^\circ,\quad
                 S=C/(TZ),\quad A=C_C(T)/(TZ),\quad R=S/A.
$$

设 $T$ 是环面，$S$ 交换，$\lambda$ 为有限像标记，来自下端限制。令 $u\in W_k$ 提升 $\theta$，$\xi$ 为下端标记在 $u$ 的值。下文用形式无穷循环生成元 $\delta$，作用由 $\xi$ 给出，组成 $S\rtimes\langle\delta\rangle$。实际应用有 $\theta^d=1$，但只在最后给单个不可约域实施者乘标量使其 $d$ 次幂为一。

置 $\widehat M=C_D(T)$，一份 Levi，令它标准。$Z(\widehat M)=Z(D)T$，因为任何 Levi 中心由环境中心和自身连通中心生成，且自身连通中心在 $C_D(\lambda)^\circ$ 内。故 $\lambda$ 在 $\widehat M$ 内椭圆，中央化群模中心正是 $A$。设在 $M(L)$ 已有

$$
 \{\text{全部 }\lambda\text{ 普通件}\}
       =\{\sigma_\alpha=\alpha^\vee*g:\alpha\in\widehat A\},        \tag{111.1}
$$

右边为无移位互异超尖，$g$ 为唯一泛件，泛维数一。此处 $\widehat A$ 表有限交换群的复字群。要把 $S$ 和域生成元共同作用于这份表，不能只以集合置换代替实施者。

## 1　实际搬运

$C$ 正规化 $T$，其在 $\widehat M$ 上的外作用精确通过 $R$，因为核是 $C_C(T)$。$\xi$ 也正规化 $T$。对 $\gamma=s\delta^j$，令 $w_\gamma$ 为相应实际相对 Weyl 元。固定与标准钉扎相容的 $M$ 钉扎，把 $w_\gamma$ 搬动为保持这份钉扎的群自同构 $\omega_\gamma$。具体地，先取相对 Weyl 类中在 $M$ 内保持正系的唯一环境 Weyl 元，取一 Tits 代表，再以整环面元校正简单根向量的常数。因 $Z(G)$ 为分裂环面，极大分裂环面在点上满到伴随极大环面，所有简单根的规定常数均可同时实现。可在 $k$ 上选取，得到 $n_w\in N_G(M)(k)$，令 $n_1=1$。保持钉扎的实际作用 $\omega_\gamma$ 是群同态，代表相乘的差

$$
                  z(w,w')=n_w n_{w'} n_{ww'}^{-1}\in Z(M)(k)
$$

留到后文处理。设 $\sigma\mapsto{}^\gamma\sigma$ 表沿 $\omega_\gamma\theta^j$ 逆向预合成。选 $\psi_k\circ\operatorname{Tr}_{L/k}$ 定义标准泛字，在简单根上均取此字，因而受所有这些自同构固定。域扩张可分使迹非零，即使 $p\mid d$。

相应对偶钉扎自同构记为 $\widehat\omega_\gamma$。取 $s$ 在 $C$ 中的升 $\dot s$。把对偶实施者写成

$$
       {\rm Ad}(\dot s\,\xi^j)|_{\widehat M}
                           ={\rm Ad}(m_\gamma)\widehat\omega_\gamma,
           \qquad m_\gamma\in\widehat M .
$$

确二者的根数据作用相同，差为内作用。对 $a\in A$ 可取 $m_a=\dot a$。因为 $TZ\subset Z(\widehat M)$，有

$$
 \begin{split}
 {\rm Ad}(m_\gamma)\widehat\omega_\gamma
       \lambda(u^{-j}hu^j)&=\lambda(h),\\
        m_\gamma\widehat\omega_\gamma(m_{\gamma'})
                     m_{\gamma\gamma'}^{-1}&\in Z(\widehat M).
 \end{split}                                                       \tag{111.2}
$$

第一式为逐元值，第二式只需要模中心。故所有实际搬运保持 $\lambda$ 的共轭类。对 $g$ 取保持泛线所选向量的实施者，唯一性给出真正的合成等式。

## 2　矩阵在这一搬运下的自然性

以下只用原 R374 §二 的加性矩阵作用。记 $\mathcal F_\gamma$ 为由 §一 自同构给出的搬运。说明所用的相容性来自何处。

取一份中性 $\widehat M$ 表 $W$，给它所需有限钉扎自同构群的等变结构。使用 [Fargues–Scholze VI、IX.1](https://arxiv.org/pdf/2102.13459#page=317) 的局部 Hecke 对应与 [Scholze 定理 6.2](https://arxiv.org/pdf/2501.07944#page=25) 的 Hecke 作用换底。改变群或域的同构把源丛、靶丛、修改及其界一起搬运，因此给出两投影、并腿映射全部交换的对应图。丛在域同构下由相应的系数域变换拉回，平凡基本层上的搬运即表示沿逆同构预合成。取几何腿的基点时用所选提升 $u^j$ 同时搬动，因而分腿 Weil 算子按 $h\mapsto u^jhu^{-j}$ 变换。两次搬动用相乘的提升。这里没有要求改变 $u$ 的升时给出同一个几何腿同构。

具体核的相容可在分裂 Satake 范畴检验。Schubert 轨道按根数据搬运，规范化交叉复形在开轨道上的常系数及 Tate 扭都随之搬运，域同构不改变剩余域阶。卷积、交换约束和并腿由同一修改图的卷积及融合给出，故这些搬运给张量同构。若在选择复数系数的 Satake 识别时检查钉扎，搬运给出的张量自同构按最高权置换，故与 $\widehat\omega_\gamma$ 只差内自同构。确遗忘纤维函子的同构由代数闭域上的约化群挠子有点给出，所得群自同构的外类由不可约最高权的置换决定。调为钉扎作用后，两次调整与一次调整间的张量自然自同构为中心元，在中性 $W$ 上为一。独立辅助腿上可取同一调整，所用添腿及收腿均经过总中央权为零的部分，故同一中心差也消去。这一论证用的是分裂的规范化核，不能把任意另扭局部系统的几何腿也视为相同的搬运。

在 $\lambda$ 的标量中心真作用对象上，原 R374 (374.2) 把矩阵化为
$\operatorname{End}_{C_{\widehat M}(\lambda)} W$。上述搬运在这一代数上的作用为

$$
          e\longmapsto D_\gamma eD_\gamma^{-1},\qquad
                       D_\gamma=W(m_\gamma)\widehat\omega_\gamma .
                                                                    \tag{111.3}
$$

确将 $e$ 提升为有限元组上的等变正则矩阵。按原 L274 §一 用添腿、分腿 Weil 作用和收腿把它展开。搬运后 Weil 元被共轭，群矩阵按钉扎搬运。在新元组代值，再用 (111.2) 搬回原标架，得到 (111.3)。矩阵只需在当前标量中心的对象上实现，不需在整个广义块上代值。由 (111.2) 和中性，$D_\gamma D_{\gamma'}=D_{\gamma\gamma'}$。


## 3　真正相干的标号实施者

$A$ 嵌入 $\widehat M/Z(\widehat M)$，可取一个中性 $W$ 含所有 $A$ 的字。确代数群的坐标环限制到有限子群是满射，有限维矩阵系数张满坐标环。再将所取表对有限群 $\{\widehat\omega_\gamma\}$ 作诱导，得到所需等变结构。对每个 $\alpha$ 在 $W$ 取非零向量 $v_\alpha$，张成一条 $\alpha^\vee$ 线，选一份相应 $A$ 等变秩一投影 $e_\alpha$。于是 $\sigma_\alpha$ 是 $e_\alpha T_W g$ 的像。对 $\gamma$ 令

$$
                  \gamma\alpha(a)=\alpha(\gamma^{-1}a\gamma)
                               \qquad(a\in A).
$$

由 (111.3)，$\mathcal F_\gamma(e_\alpha T_W g)$ 在搬回的 $T_Wg$ 中对应直线 $D_\gamma v_\alpha$，其字为 $(\gamma\alpha)^\vee$。用从这条线到目标线、送 $D_\gamma v_\alpha$ 到 $v_{\gamma\alpha}$ 的矩阵给出

$$
            E_{\gamma,\alpha}:{}^\gamma\sigma_\alpha
                                 \xrightarrow{\sim}\sigma_{\gamma\alpha}.
$$

矩阵在余下部分先用源投影，取逆同理，故为直和项的真同构。任两次搬运后的线映射与一次搬运相同，因为二者都把 $D_\gamma D_{\gamma'}v_\alpha$ 送到 $v_{\gamma\gamma'\alpha}$。于是

$$
 E_{\gamma,\gamma'\alpha}\circ{}^\gamma E_{\gamma',\alpha}
          = E_{\gamma\gamma',\alpha},\qquad
                         E_{a,\alpha}=\alpha(a)\,{\rm id}
                        \quad(a\in A).                              \tag{111.4}
$$

第二式取 $\gamma=a$，实际群自同构为幺，$D_a v_\alpha=\alpha(a)^{-1}v_\alpha$。对 $\alpha=1$ 可用平凡表的直和项取 $v_1$，使这些映射正是 §一 的泛归一映射。由于 $S$ 交换，所有 $s\in S$ 真正保持每个 $\sigma_\alpha$。

**范围。** 本篇是从给定的 (111.1) 和原中性矩阵作用推出的相干搬运。它还没有处理代表相乘的实际 $Z(M)(k)$ 差，也没有把 $\delta^d$ 归一为一。前者由下一篇统一在诱导的泛线上消去，后者在单个域不动件上任取一次标量即可。
