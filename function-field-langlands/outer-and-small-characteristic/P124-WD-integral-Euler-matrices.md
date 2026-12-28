# P124　一个泛基向量、整数 Euler 矩阵和全表

本条是有限维计算。取一有限集合 $\Pi$ 及一有限群 $A$。令 $s$ 遍历 $A$ 的共轭类代表，$c_s=|C_A(s)|$，以 $e_\pi$ 表一般坐标基。假设 $\mathbf C^\Pi$ 中有正交列 $X_s$，满足

$$
      \|X_s\|^2=c_s,\qquad X_s(g)=1,\qquad
      X_1>0,\qquad e_g=\sum_s X_s/c_s                              \tag{124.1}
$$

对某固定 $g\in\Pi$。尚未假设这些列为基。令 $F$ 为类集的一个双射，保持 $c_s$，且 $F(1)=1$。

**引理。** 对每个 $\rho\in\operatorname{Irr}A$，假定有整矩阵 $M_\rho$ 使

$$
                      M_\rho X_s=\overline{\chi_\rho(F(s))}\,X_s.
                                                                    \tag{124.2}
$$

则 $M_\rho e_g=e_{\pi_\rho}$ 给出双射

$$
             \operatorname{Irr} A\xrightarrow{\ \sim\ }\Pi ,
             \qquad X_s(\pi_\rho)=\chi_\rho(F(s)).
$$

特别全部 $X_s$ 是一组基，$X_1(\pi_\rho)=\dim\rho$，且 $M_\rho^\mathsf{t}$ 在各 $X_s$ 上的特征值为 $\chi_\rho(F(s))$。还可将原假设中的整矩阵换成一份整列 $v_\rho=\sum_s\overline{\chi_\rho(F(s))}X_s/c_s$。

**证明。** 由 (124.1) 和 (124.2)，$v_\rho=M_\rho e_g$。按类函数正交，

$$
      v_\rho^*v_{\rho'}=
            \sum_s \chi_\rho(F(s))
                \overline{\chi_{\rho'}(F(s))}/c_s
                 =\mathbf1_{\rho=\rho'} .
$$

各整列范数一，故为不同的正负坐标。正则特征标给

$$
                      X_1=\sum_\rho(\dim\rho)v_\rho .
$$

左端逐坐标严格正，迫使所有符号为正，且穷尽 $\Pi$。再算
$
 e_{\pi_\rho}^*X_s=v_\rho^*X_s=\chi_\rho(F(s))
$
即得。正交基下 $M_\rho$ 的伴随为共轭特征值，因矩阵为整，伴随即转置。证毕。

**两个应用细节。**

1. 若实得的是整数矩阵 $B_\rho^\mathsf t X_s=\chi_\rho(F(s))X_s$，可直接以 $M_\rho=B_{\rho^\vee}^\mathsf t$ 应用引理。取满后再得 $M_\rho=B_\rho$。这允许先只证明 Euler 矩阵作用于全域重数的一侧，无须交换两个可能落在不同层上的几何伴随。
2. 若 (124.1) 来自 [P123](P123-WD-noncentral-bound.md) 的等号情形，非单位列均与椭圆稳定行正交，故取满后椭圆稳定空间只余 $X_1$。若同时有有限多个不同椭圆头，则任一混合稳定行也与每份非单位列正交，故逐头稳定。此处所需的整性只在 Euler 交错和，不要求几何对象已集中在零次。

**类置换的弱条件。** 更一般，可把 $\chi_\rho(F(s))$ 换成 $b_\rho(s)$，只须 $(b_\rho(s)/\sqrt{c_s})_{\rho,s}$ 是酉矩阵且 $b_\rho(1)=\dim\rho$。列正交给出加权正则特征标的同一等式。
