# N082　精细有序行的外型 Aubert–Fourier 式

用 [N081](N081-self-adjoint-Euler-Fourier.md) 直接证明带图版原 L106 (286)。局部输入为 [N074 (74.4)、(74.6)](N074-outer-refined-Jacquet.md) 的有序旗与限制，以及按幺正温行加实扭归诱的标准行定义。从这两条旗等式到 Fourier 不再调用泛权检测的单射。保留实际有理旗和原高覆盖。此推导不要求有序列已经给出真不可约增强。

## 一　Aubert 和的旗表示

沿 N074 记 \(L=\widehat G,\ J\) 为实际群，\(b=(u,x)\) 表示有界图头乘几何 Frobenius 上的 \(Q^{-x}\)，记 \(b^-=(u,-x)\)。取
\[
 \begin{split}
   R_0=C_L(u)^\circ,\qquad a=\operatorname{rk}R_0,\qquad
   V^\pm=(\operatorname{Lie}R_0)_{[x,-]=\pm1},\\
   \widetilde H=\kappa^{-1} C_L(u,x),\qquad
   \Delta(\dot s)=\det({\rm Ad}\,\kappa\dot s\mid\operatorname{Lie}R_0).
 \end{split}
\]
\(\Delta\) 为二次字，因全图不变型在此非退化。\(P_{J,\dot s}(b,z)\) 采用 \({\rm tr}(\dot s^{-1},-)\) 约定。给 \(z\in V^+\)，取 \(\widetilde H_z\) 分量的有限阶代表 \(\dot s\)，\(s=\kappa\dot s\)。令
\[
                 R=C_L(u,s)^\circ,\qquad H=C_R(x).
\]
\(u,s\) 在 \(L\) 上的作用共同保持一个紧形，可令 \(x=x^\dagger\)。确先将 \(x\) 搬至实公寓，\(u,s\) 生成的紧群在其中央化群的有限扩张内，再以该中央化群搬到相容紧形。所选紧形的伴随反对合保持 \(\operatorname{Lie}R\)。在 \(R\) 中的正负分次就是 \((V^\pm)^s\)。

令
\(D_J=\sum_{P_J}(-1)^{\dim A^{\rm phys}_{M_J}} i_{P_J}r_{P_J}\)
按实际标准旗求和，\(A^{\rm phys}_{M_J}\) 为实际母最大分裂中心。\(H_{\rm lin}\) 为普通不可约基上的复线性 Hermitian 对偶，\(\mathcal D_J=H_{\rm lin}D_J=D_JH_{\rm lin}\)。最后等式由 Jacquet 取反旗、归诱的普通虚迹不依旗，以及反旗型的置换给出。

取图稳定的对偶旗型 \(P\)，令
\[
 \mathscr Q_{P,z}^{s}=\{Q'\in L/\widehat P:
        {\rm Ad}(u)Q'=Q',\quad sQ's^{-1}=Q',\quad x,z\in\mathfrak q'\}.
\]
每一旗有唯一与其紧反旗相交的 Levi \(L_{Q'}\)，为 \(u\) 保持，\(s\in L_{Q'}\)，且 \(x\in\mathfrak l_{Q'}\)。确 \(x\) 自伴，\(s\) 酉且在抛物内，均在反抛物内。将 \(z\) 投到该 Levi 得 \(z_{Q'}\)。先对实际型用 (74.4)，再归诱并用 (74.6) 得
\[
    i_{P_J}r_{P_J}P_{J,\dot s}(b,z)
       =\int_{\mathscr Q_{P,z}^s}
                     P_{J,\dot s}(b,z_{Q'})\,d\chi_c .                \tag{82.1}
\]
母商上的 \(\dot s\) 由同一升给出。在 \(L_{Q'}\) 的中心取 \(u\) 不动、对旗幺根严格正的方向即可用 (74.6)。这样的方向由图平均得到，沿有限等源可升起一个环面，升与 \(\dot s\) 交换，因为交换差在有限核且在幺元处为幺。该环面也固定 \(z_{Q'}\)。若 \(P\) 无实际旗，(74.6) 给被积函数逐点为零。故可把这类 \(P\) 一起加入求和。

对 \(z'\in(V^+)^s\) 有
\[
       H_{\rm lin}P_{J,\dot s}(b,z')
                  =P_{J,\dot s}(b^-,(z')^\dagger).                   \tag{82.2}
\]
取 \(R\) 中相容三元组 \((z',h,f)\)。实扭 \(x-h/2\) 反号，温行中的普通件幺正而在 \(H_{\rm lin}\) 下不变，复系数原样保留。反向三元组的中性元为 \(-h\)，可按三元组内的 Weyl 元搬运，\(\dot s\) 不变。由 N081 §一，\(f\) 与 \((z')^\dagger\) 在 \(H\) 中共轭，搬运升与 \(\dot s\) 的有限中央交换差在连通群 \(H\) 上平凡。这证明 (82.2)。

## 二　外型的面维数

对 \(b_1\in\mathfrak h_{\rm sa}\) 用 \({\rm ad}(b_1)\) 的非负权在整个 \(L\) 中定旗 \(Q_{b_1}\)。它自动被 \(u,s\) 保持且含 \(x\)。条件 \(z\in\mathfrak q_{b_1}\) 为 \(z_{b_1,<0}=0\)，商向量为 \(z_{b_1,0}\)。反向给定上节的 \(Q'\)，给此旗的 \(b_1\) 正好为
\[
 \left\{b_1\in(\operatorname{Lie}Z(L_{Q'}))^{u}_{\rm sa}:
        \alpha(b_1)>0 \ \text{对全部幺根权 }\alpha\right\}.           \tag{82.3}
\]
这里指中心 Lie 代数上 \(u\) 不动的自伴实部。因 \(s\in L_{Q'}\) 且 \(x\in\mathfrak l_{Q'}\)，余下两个中央化条件自动成立。每个 \(b_1\) 的零权 Levi 由自伴性就是 \(L_{Q'}\)。该开凸锥非空，在标准框内 \(u\) 对母中心的作用恰为实际图，因母的内因子作用平凡。因此其实维为
\[
     \dim_{\mathbf R} X_*(Z(\widehat M))_{\mathbf R}^{\Omega}
                   =\dim A_{M_J}^{\rm phys}                           \tag{82.4}
\]
在有实际母时成立，其余型取相同的模板数。右端等式由中心有理格对偶和内扭在中心上平凡给出。故纤维的紧支 Euler 数正是 Aubert 符号。此处高型开面上的图可以置换遗漏节点，不能用绝对母的中心维数替换 (82.4)。

由 (82.1)–(82.4) 和半代数 Euler 换序，
\[
  \mathcal D_J P_{J,\dot s}(b,z)
     =\int_{\substack{b_1\in\mathfrak h_{\rm sa}\\ z_{b_1,<0}=0}}
           P_{J,\dot s}(b^-,(z_{b_1,0})^\dagger)\,d\chi_c^{\mathbf R}.
\]
被积函数由 \(F(y)=P_{J,\dot s}(b^-,y)\) 给出，它是 \((V^-)^s\) 上 \(H\) 不变构造函数。由 N081 (81.1) 得
\[
 \boxed{\displaystyle
    \mathcal D_J P_{J,\dot s}(b,z)
      =(-1)^{\operatorname{rk}R}
          \left(P_{J,\dot s}(b^-,0)-
              \int_{\substack{y\in(V^-)^s\\ \langle z,y\rangle=1}}
                       P_{J,\dot s}(b^-,y)\,d\chi_c\right).}          \tag{82.5}
\]
低出射及低图未参与这一段 Euler 计算。

## 三　所有分量的提升

在 \(V^\pm\) 的 \(\widetilde H\) 等变构造类上，令
\(\ell_{z,\dot s}(\mathcal F)=\operatorname{tr}(\dot s^{-1},\mathcal F_z)\)
为茎的交错迹，\(\mathcal J_\pm\) 将这些泛函送到相应有序标准行。按分量表示环取复化及指定刚性荷。用原 L08 §三 的保 perverse Fourier–Sato 约定 \(\mathfrak F:V^-\to V^+\)。在茎迹公式中有限阶 Lefschetz 把对偶变量限到 \((V^-)^s\)，移位给 \((-1)^{\dim V^+}\)。另一方面
\[
  (-1)^{\operatorname{rk}R}
   =(-1)^{\dim\operatorname{Lie}R_0^s}
   =(-1)^a\Delta(\dot s),
\]
因为不变型使非 \(\pm1\) 特征值互逆配对。故
\[
 \boxed{\displaystyle
   \mathcal D_J\mathcal J_+(\ell_{z,\dot s})
       =(-1)^{a+\dim V^+}\Delta(\dot s)\,
                     \mathcal J_-(\ell_{z,\dot s}\circ\mathfrak F).}   \tag{82.6}
\]
每个稳定子分量都可取有限阶代表，等式由线性性给全部所需泛函。原高覆盖的中央作用全部穿过该式，\(\Delta\) 在单位部及中央核上平凡。低数据的正规补全、\(\ell\) 是否整除图阶及分裂域的分歧均不影响该特征零计算。

**使用范围。** (82.6) 是两条有序旗等式的形式与几何后果。若再有 [O046](O046-general-tempered-column-basis.md) 的温列基和通常 Langlands 标准模性质，可把 \(\mathcal J_\pm\) 限到相应荷的全部等变构造类对偶，沿原 L106 §一 得同构。下一条处理所需的这个附加步骤，及原 L107 的干净系数。

