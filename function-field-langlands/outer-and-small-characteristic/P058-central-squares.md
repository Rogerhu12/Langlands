# P058　任意中心的平方和、准分裂尖点标号与基本层

沿 [P057](P057-stable-central-descent.md) 的正则嵌入，模板未歧准分裂，允许任一实际内型。记
\[
    C=Z_{\widehat G}(\phi),\quad A=C/Z(\widehat G)^\delta,
    \qquad \tilde C=Z_{\widehat B}(\tilde\phi),\quad
                   \tilde A=\tilde C/Z(\widehat B)^\delta .
\]
上方物理中心为环面。前两节也适用于野椭圆标记，只须有半单提升、上方稳定线唯一并有全正整数行 \(\tilde d\) 满足
\(\sum_i\tilde d_i^2=|\tilde A|\)。驯椭圆时这三条已由 P051、P052、P056 满足，取 \(\tilde d_i=1\)。

## 1　自扭群与真实中心

令 \(X\) 为 \(\tilde\phi\) 在 \(H^1(W_k,\widehat Q)\) 下的稳定子，按类域论也看作 \(Q(k)\) 的字。令 \(X_0\) 为在 \(qB(k)\) 上平凡的字。则
\[
                X_0\subset X,\qquad
                     1\longrightarrow\tilde A\longrightarrow A
                             \longrightarrow X/X_0\longrightarrow1 .
                                                               \tag{58.1}
\]
对偶中心有正合列
\(1\to\widehat Q\to Z(\widehat B)\to Z(\widehat G)\to1\)，
其对偶字格为
\(0\to\pi_1(G)\to\pi_1(B)\to X_*(Q)\to0\)。
确两边导群相同且 \(G\) 连通，对物理极大环面的余标正合列除以共同协根格即可。

取 \(c\in C\) 的任意升 \(\tilde c\)，以 \(\tilde c\) 共轭 \(\tilde\phi\) 产生的 \(\widehat Q\) 余圈给 \(C\to X\) 满射，核为 \(\tilde C\) 的像。\(Z(\widehat G)^\delta\) 在其中的像由中央升计算，是未歧字中
\[
      \ker\left[
         \widehat Q/(1-\delta)\widehat Q
                \longrightarrow Z(\widehat B)/(1-\delta) Z(\widehat B)
                \right].
\]
它按字格对偶正是 \(X_*(Q)^\delta\) 上杀掉 \(\operatorname{im}\pi_1(B)^\delta\) 的字。

验证这是 \(X_0\)。在最大未歧完备扩域上如 [P052 §2](P052-inner-tame-capacity.md) 取实际 Frobenius \(\tau\delta\)，\(\tau\) 长零。Iwahori 双陪集的 Kottwitz 类给
\(qB(k)\) 在 \(Q(k)/Q(\mathcal O_k)=X_*(Q)^\delta\)
的像包含于 \(\operatorname{im}\pi_1(B)^\delta\)。反之每个 \(\pi_1(B)^\delta\) 类的长零代表与 \(\tau\delta\) 在扩张 Weyl 群中交换，因为长零子群交换。升到实际正规化群后由 Iwahori 的 Lang 满射可右乘 Iwahori 元使其实际不动。该 Lang 满射先在连通约化上用 Lang，再在每级连通幺幂核上用 Lang，完备逆极限即得。最后 \(Q(\mathcal O_k)\subset qB(k)\)。确实际 Frobenius 保标准极大环面，嵌入在两边给未歧环面的正合列，核为连通未歧环面，整点满射由同一 Lang 论证得到。故上述中央升的像正是 \(X_0\)，证毕。

## 2　限制稳定行的精确平方和

置 \(r=D\tilde d\)，\(D\) 为限制重数矩阵。由 [N005 定理 2](N005-local-restriction.md) 及 (58.1)，有
\[
     (D^{\mathsf t}D)_{ii'}
       =\#\{\chi\in X/X_0:\Pi_i\otimes\chi\simeq \Pi_{i'}\}.        \tag{58.2}
\]
任何出现扭字均由 \(Q(k)\) 的字给出，且因标记不变属于 \(X\)。若存在共同组成，两限制等价，故该项为自扭数，正好是右边。每个这样的字都是稳定类上的常值乘子，故置换上方稳定线，保持正行 \(\tilde d\) 的范数，因而逐点固定该向量。于是
\[
                 \boxed{\quad \sum_\sigma r_\sigma^2
                          = |X/X_0|\sum_i\tilde d_i^2=|A| .\quad}   \tag{58.3}
\]
由 P057 唯一稳定线和 [P022](P022-finite-elliptic-blocks.md)，下方正则表示作用忘偶移位后的矩阵恰为 \(rr^{\mathsf t}\)。若 \(g=\gcd_\sigma r_\sigma\)，则其互素规范下 \(d_\sigma=r_\sigma/g,\ c_B=g^2\)。这给每个实际内型上的精确平方和，尚不能由平方和单独判断任意非基本内扭的精细增强个数。

## 3　准分裂的泛件与所有基本升

现在在准分裂群取驯椭圆标记，固定一份 Whittaker 数据。由 [P049](P049-tame-generic-label.md) 及 [P051](P051-tame-generic-all-centres.md)，上方全包的泛维数之和为一，下方也为一。限制不改变同一极大幺根及其字，所以在下方唯一泛件 \(\pi_0\) 上有 \(r_{\pi_0}=1\)。特别 \(c_B=1\)，正则矩阵在此对角元为一。

现给任意基本荷 \(\kappa\in X^*(Z(\widehat G)^\delta)\)。允许 \(C\) 非交换，记 \(\operatorname{Irr}(C,\kappa)\) 为相应中央字的不可约代数表示。每个荷都有此类不可约。确对角化中心的字可在 \(\widehat G\) 的极大环面上延拓，取 Weyl 支配搬运和对应最高权表示，在 \(C\) 上任取一个不可约组成。由 [P021 §1](P021-elliptic-neutral-trace.md) 及 [N042](N042-elliptic-outer-fibre.md) 的真纤维作用，以下给双射
\[
       \operatorname{Irr}(C,\kappa)
           \longrightarrow I_{G_b},\qquad
                \rho\longmapsto\rho*\pi_0\ \text{忘移位},           \tag{58.4}
\]
其中 \(b\) 为对应基本类，按逆次数约定时全体荷取反。确正则矩阵的对角元一及 P022 偶性给
\[
     \operatorname{Hom}^*(\pi_0,\lambda*\pi_0)=
        \begin{cases}
          \overline{\mathbf Q}_\ell[0]&\lambda=\mathbf1,\\
          0&\mathbf1\ne\lambda\in\operatorname{Irr}A .
        \end{cases}
\]
故由刚性，\(\rho*\pi_0,\rho'*\pi_0\) 间的分次 Hom 是
\(\operatorname{Hom}_C(\rho,\rho')[0]\)。每一项只能为一份普通成员的某个移位且两两不同。中性层由 \(rr^{\mathsf t}\) 的严格正性知已穷尽。任一第 \(\kappa\) 层成员 \(\pi\)，任取 \(\rho\in\operatorname{Irr}(C,\kappa)\)，有 \(\rho^\vee*\pi\ne0\)，因 \(\mathbf1\) 是 \(\rho\otimes\rho^\vee\) 的直和项。其在中性层分解为 \(\lambda*\pi_0\) 的移位，故 \(\pi\) 是若干 \((\rho\otimes\lambda)*\pi_0\) 移位之和的直和项。这就证明满射。

同时，第 \(\kappa\) 层的中性正则作用矩阵为
\((\dim\rho\,\dim\rho')_{\rho,\rho'}\)，因
\(\operatorname{Reg}(A)\otimes\rho\)
的 \(\rho'\) 重数等于 \(\rho^\vee\otimes\rho'\) 的总维数。因此 (58.3) 的 \(r\) 正是 (58.4) 的维数行。这里的标号按谱作用给出，尚未核实其所有内窥转移归一。对中心不连通的 \(G\)，并非任一实际内型都有基本升，故 (58.4) 本身只写在基本升上。前两节及 P057 的稳定线仍涵盖任一实际内型。

