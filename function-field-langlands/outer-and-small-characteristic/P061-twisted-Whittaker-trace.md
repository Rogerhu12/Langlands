# P061　超尖的扭 Whittaker 迹由可积矩阵系数读出

设 \(L\) 为任意局部函数域，\(G/L\) 分裂连通约化，中心 \(Z\) 为环面。选 \(B=TN\) 及相反 \(B^-\)，\(K=G(\mathcal O_L)\) 来自钉扎整模型。令 \(\theta\) 为有限阶域自同构，按分裂模型作用于 \(G(L)\)，允许阶被底特征整除。记 \(\Psi\) 为 \(\theta\) 不变的非退化光滑字，由简单根坐标给出。

设 \(\pi\) 幺正超尖，\(A\) 为有限阶幺正实施者
\[
                    A\pi(g)=\pi(\theta g)A .
\]
在 \(\operatorname{Hom}_{N(L)}(\pi,\Psi)\) 上用 \(\lambda\mapsto\lambda\circ A\) 的取向。令 \(v\) 为光滑单位向量，内积对第一变量线性。在 \(\bar G=G(L)/Z(L)\) 取 \(\bar K\) 体积为一，\(N(L)\) 取 \(N(\mathcal O_L)\) 体积为一，\(\bar T=T(L)/Z(L)\) 取 \(\bar T(\mathcal O_L)\) 体积为一。记 \(d_\pi\) 为相应形式度，令
\[
       c_A(y)=d_\pi\langle\pi(y)Av,v\rangle,\qquad
       c_{A,K}(y)=\int_{\bar K}c_A(h^{-1}y\theta(h))\,dh.
\]
第二式的被积函数对 \(h\) 的中央选择无关，因中央字 \(\omega\) 是 \(\theta\) 不变的。下面所有模中心式均按这一约定。

## 1　两个积分

对 \(f\in C_c^\infty(G(L))\)，有
\[
      \operatorname{tr}(\pi(f)A)
       =\int_{\bar G}\left(\int_{G(L)} f(x)c_A(g^{-1}x\theta(g))\,dx\right)
                  d\bar g .                                       \tag{61.1}
\]
确内层是 \(d_\pi\langle\pi(f)A\pi(g)v,\pi(g)v\rangle\)，由有限秩及模中心 Schur 正交得式。外层对内层绝对可积。没有交换原来的两层积分。

还有
\[
 \begin{split}
     w_A&=\operatorname{tr}\left(\lambda\mapsto\lambda\circ A
                        \mid\operatorname{Hom}_{N(L)}(\pi,\Psi)\right)\\
        &=\int_{N(L)\backslash\bar G}
             \left(\int_{N(L)}
                     c_A(g^{-1}n\theta(g))\Psi(n)^{-1}\,dn\right)d\dot g\\
        &= \int_{\bar T}\int_{N(L)}
                  c_{A,K}\bigl(n a^{-1}\theta(a)\bigr)
                     \Psi(ana^{-1})^{-1}\,dn\,da .                  \tag{61.2}
 \end{split}
\]
第二行中内层在 \(N(L)\backslash\bar G\) 上良定，因为 \(\Psi\) 在 \(\theta\) 下不变。末式由 Iwasawa 分解
\(d\bar g=\delta_B(a)^{-1}dn\,da\,dh\)，再将内层 \(n\) 换为 \(ana^{-1}\)。这些是迭代积分，内层均为紧支积分，外层实际支撑紧。

## 2　紧诱导读数

先说明 Whittaker 泛函所给的 \(W_{\lambda,w}(g)=\lambda(\pi(g)w)\) 模 \(ZN\) 紧支。令 \(g=a h\) 用 Iwasawa 代表。\(h\in K\) 只使 \(w\) 取有限多个值。在每条正简单根 \(\alpha\) 上，\(w\) 的固定开子群给 \(v_L(\alpha(a))\) 统一下界，否则在该子群内可找到共轭后 \(\Psi\) 非平凡的元，故取值为零。对每条简单根，沿删除它的极大标准抛物幺根，超尖性使某个足大紧开群的平均杀掉全部 \(\pi(h)w\)。若 \(v_L(\alpha(a))\) 充分大，按 \(a\) 共轭后 \(\Psi\) 在这个平均群上平凡，因为该幺根内只有这条简单根被 \(\Psi\) 看见。于是得到统一上界。各简单根是 \(\bar T\) 的坐标，证毕。用一个生成向量，所有这些函数均在同一有限个模 \(ZN\) 的右紧开陪集上决定，故泛函空间有限维。

在 \(\mathcal W=\mathrm{c\!-\!Ind}_{ZN}^{G}(\omega\Psi)\) 上考虑
\[
            (SW)(g)=\int_{\bar G} W(h)c_A(h^{-1}\theta(g))\,d\bar h .
\]
被积函数对 \(h\) 的选择无关。它是右卷积 \(c_A^\vee(y)=c_A(y^{-1})\) 后把 \(g\) 换成 \(\theta(g)\)。由 Schur 正交，
\[
               S W_{\lambda,w}
                      =\langle w,v\rangle W_{\lambda\circ A,v}.
\]
且 \(S\) 的像包含于这份 \(v\) 对应的有限维空间。说明后一条。对任意 \(W\in\mathcal W\)，映射
\[
              u\longmapsto\int_{\bar G} W(h)\,
                     d_\pi\langle\pi(h^{-1}g)u,v\rangle\,d\bar h
\]
是从 \(\pi\) 至 \(\mathcal W\) 的 \(G\) 同态。积分因系数模中心紧支存在，所得函数由 \(W\) 与该系数的支撑乘积知模 \(ZN\) 紧支。评价于幺元给一个 \(\Psi\) 泛函。取 \(u=Av\) 后换成 \(\theta(g)\) 即 \(SW\)。故 \(S\) 有所称有限秩，迹为 \(w_A\)。

其核在商上对角取值为
\[
           \int_{N(L)}\Psi(n)c_A(g^{-1}n^{-1}\theta(g))\,dn .
\]
可在同时固定 \(v,Av\) 的 \(\theta\) 稳定小紧开层取迹。右陪集的核为局部常值矩阵，每个对角块用商 Haar 体积加权，若稳定子字非平凡则该块为零。像的支撑模 \(ZN\) 紧，故只有有限多非零对角项，核迹正是 (61.2)。这也给出内层积分作为 \(\dot g\) 的函数有紧支撑。

## 3　各简单根的 Fourier 支撑

记 \(N_{\ge2}\) 为高度至少二的全部根群的乘积，取根坐标乘积量。对 \(b\in T(\mathcal O_L)\)，定义
\[
 E_b(y)=\int_{N_{\ge2}(L)} c_{A,K}(n(y)n' b)\,dn',
               \qquad y\in L^\Delta ,
\]
\(n(y)\) 为任一简单坐标升。\(E_b\) 为紧支光滑函数，随 \(b\) 只取有限多值。对任一简单坐标 \(i\)，沿 \(y_i\) 积分恒为零。确连同 \(N_{\ge2}\) 中涉及 \(i\) 的各根就是该极大抛物幺根，先在此幺根上积分，超尖矩阵系数给零。这里 Chevalley 坐标乘积和 Haar 量在任意特征均适用，不需要把 \(N_{\ge2}\) 等同于抽象交换子群。

取任一非平凡加法字作 Fourier 变换，所有 \(\widehat E_b\) 的支撑均在同一个 \((L^\times)^\Delta\) 的紧子集。确零坐标时取值为零，再用局部常值及紧支撑。这条有限支撑也直接验证 (61.2) 末行的外层紧性。

