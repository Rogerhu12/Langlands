# T68　普通全域散射中的局部有序 Iwahori 行列式

承接 T67。固定分裂半单根系，中心同源用全部 Bernstein 格。局部残数 \(Q\)。用正 Bernstein 关系
\[
 T_s f-s(f)T_s=(Q-1){f-s(f)\over 1-\theta_{-\alpha}},
        \qquad (T_s-Q)(T_s+1)=0,\quad f\in A .
\]
\(A\) 为群环，\(H\) 为仿射 Hecke 代数。以这个约定的标准根定正负；若以相反 Bernstein 约定表示，需同时改变有序页。给定标准 Levi \(M\)，\(W^M\) 取 \(W/W_M\) 最短代表。用一条中性次数变量 \(z\) 扭有限维 \(H_M\) 模 \(V\)，扭方向对全部 \(\Phi_N=\Phi^+\smallsetminus\Phi_M^+\) 非零。按 \(V\) 的广义 \(A\) 权 \(\eta\) 记扭后权 \(\eta(z)\)，重数 \(m_\eta\)。\(p\) 取一组 Hensel 有序权，可为特征零中心特定权的整条广义簇，也可为同一剩余权上全部特征零分支。整个普通点上相同的权绝不拆开。

## 1　公式

记 \(w_*=w_0w_{0,M}\)，令 \(M'=w_* M\)。采用从标准归诱到相反归诱再用 \(w_*\) 搬回的未单位化交织 \(J(z)\)。在 \(z_0\ne0\) 记
\[
 \begin{split}
 d(x)&=\mathbf 1_{x=Q}+\mathbf 1_{x=Q^{-1}}-2\mathbf 1_{x=1},\\
 L_p(V;z_0)&=\sum_{\eta\in{\rm wt}(V)}\sum_{w\in W^M}
    m_\eta\,\mathbf 1_{p}(w\eta(z_0))
       \sum_{\substack{\alpha\in\Phi_N\\w\alpha<0}}
                                    d\!\left(\eta(z_0)^\alpha\right).
 \end{split}
\]
则
\[
                  \boxed{ {\rm ord}_{z_0}\det(pJ(z))=L_p(V;z_0). }       \tag{1}
\]
行列式用两侧自然的有序投影像格。公式在特殊点根值一、两根碰撞和 \(V\) 非半单时仍适用。

## 2　计算

在分式群环中取
\[
       \tau_s=T_s-{Q-1\over1-\theta_{-\alpha}},\quad
       j_\alpha=\frac{(Q-\theta_\alpha)(Q-\theta_{-\alpha})}
                        {(1-\theta_\alpha)(1-\theta_{-\alpha})}.
\]
则 \(\tau_s f=s(f)\tau_s,\ \tau_s^2=j_\alpha\)。沿最短表示取积记 \(\tau_w\)。它不依最短表示，因为在分式代数上交叉作用的各个图分别秩一，且 \(T_w\) 首系数均为一。除以 \(Q\) 的 \(\tau_s\) 在右侧给一个简单根上的普通交织。可用球线直接核对归一：\((T_s+1)\tau_s=(T_s+1)(1-Q\theta_{-\alpha})/(1-\theta_{-\alpha})\)。在目标权 \(s\eta\) 上除 \(Q\) 后给
\[
                        {1-Q^{-1}\eta^{-\alpha}\over1-\eta^{-\alpha}},
\]
即 Gindikin–Karpelevich 的球因子，根变量按本条约定取 \(\eta^{-\alpha}\)。对泛环面字，标准与相反主系间交织空间一维，此定标足以定出算子。其它参数沿有理族成立。对一般 \(V\) 的母内诱导传递，右乘 \(\tau_{w_*^{-1}}\) 的式子只倒转非母根；在普遍母 Hecke 模上可由分式群环的忠实正则模型验证，再特化。故不要求 \(V\) 在母的根墙外。换未歧代表、Haar 量或长度归一至多多出常数及 Laurent 单项式，于非零处无阶数。这里采用正 Bernstein 的抛物诱导同构；若采用以相反 Borel 的 Jacquet 为正，则以下 \(w\alpha<0\) 相应反向。

在源采用分式基 \(\tau_w\otimes v\)，\(w\in W^M\)，\(v\) 取 \(V\) 的通常基，靶采用相同构造。所有被倒转的分母均对应非母根，因扭方向假设，在系数参数的分式域可逆。可由最短代表逐层添加简单反射，只有每步新增的反根在 \(V\) 上的取值进入分母。若 \(w'=ww_*^{-1}\)，则 \(w'\in W^{M'}\)，且
\[
          \ell(w_*^{-1})=\ell(w^{-1})+\ell(w'),\qquad
  \tau_w\tau_{w_*^{-1}}=
        \Big(\prod_{\gamma>0,\;w^{-1}\gamma<0}j_\gamma\Big)\tau_{w'} .
\]
故对应 \(w,\eta\) 的对角块除单位外为
\(\prod_{\alpha\in\Phi_N,\,w\alpha<0}j_\alpha(\eta(z))\) 加可能的严格上三角项。对 \(z\ne0\)，非母根参数沿非零整幂变化，交叉每个指定值均为单零。其阶之和即 (1) 的内和。

还需核验分式基在有序投影像上的格行列式。普通 Bruhat 过滤各层的广义 \(A\) 权是 \(w\eta(z)\)，且 \(\tau_w\otimes v\) 到该层模较低项恰为 \(T_w\otimes v\)。有序幂等的投影保过滤，对每一层恰按指定的全部广义权选取，所选层的格可取 \(V\) 的相应广义权基。先用自然投影 \(p(T_w\otimes v)\) 提升，再换成分式基 \(\tau_w\otimes v\)，相应转换上三角且对角全一，纵使低阶元素有极点也不影响行列式。靶亦同。证得 (1)。

## 3　给全旗的加权版本

设 \(k_\alpha=|\{w\in W^M:w\alpha<0\}|\)，则
\[
                  L_1(V;z_0)=\sum_{\eta,\alpha}m_\eta k_\alpha
                                               d(\eta(z_0)^\alpha).      \tag{2}
\]
一般 \(k_\alpha+k_{w_{0,M}\alpha}=|W^M|\)，由配对 \(w\leftrightarrow w_0 w w_{0,M}\) 得到。例如 \(A_2\) 的标准 \(A_1\) 母，幺根两条，\(k_\alpha\) 为一和二。不能直接把 \(k_\alpha\) 换成 \(|W^M|/2\)。若 \(V\) 是母平方可积，往往带重权表正好不是 \(W_M\) 不变。以上 (1)、(2) 对母虚模可逐项线性延拓。
