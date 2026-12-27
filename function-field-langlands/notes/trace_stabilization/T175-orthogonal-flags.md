# T175　对称矩阵的一族伴随算子给出正交完整旗的余法重数

本条与函数域无关，给出 SG39 的另一条证明。可直接接在 L218 §2 使用，既不用实群局部化，也不用辅助域的 Arthur 分类。只用 [Schmid–Vilonen，定理 4.2](https://www.math.utah.edu/~ptrapa/math-library/schmid/schmid-vilonen-cycles-of-constructible-sheaves-Inv-124-1996.pdf#page=16) 的开嵌入特征循环公式和 [BBD，推论 4.1.3](https://www.numdam.org/issue/AST_1982__100__1_0.pdf#page=104) 的仿射开嵌入正合性。

设 $E=\mathbf C^b$ 有非退化对称型，$K=\mathrm O(E)$ 作用在完整旗簇 $X$ 上，$Q$ 为自对偶旗闭轨。对任意轨道 $j:\mathcal O\to X$ 上的 $K$ 等变局部系统 $\mathcal L$，有
\[
 \operatorname{mult}_{T^*_Q X}
     CC\bigl(Rj_*\mathcal L[\dim\mathcal O]\bigr)
                         = \operatorname{rk}\mathcal L.                    \tag{175.1}
\]
$Q$ 不连通时在每个连通分支分别作此读数。因所有轨道的等变不可约局部系统均为秩一，且 $Rj_*$ 这里为 perverse 正合，对任意等变简单 IC 的相应重数至多一。

## 1　对称矩阵轨道的一条开方程

经 $\mathrm{GL}(E)$ 上的两份光滑满映射
\[
  X\ \xleftarrow{\;g\mapsto gB\;}\ \mathrm{GL}(E)\
         \xrightarrow{\;g\mapsto g^t g\;}\ 
    S=\{\text{可逆对称矩阵}\}
\]
把旗换成对称矩阵。固定正交基，$B$ 为可逆上三角群，在 $S$ 上以 $A\mapsto b^t A b$ 作用。
两份挠子上可局部取解析截面，故每份等变延拓只差光滑积，含余法重数的所有局部读数保持。按 L217 §1 的同一证明，$B$ 轨由一条对合排列 $w$ 给出
\[
    \operatorname{rk} A_{[i],[j]}
             =\#\{k\le i:w(k)\le j\},\qquad [i]=\{1,\ldots,i\}.
\]
确上述秩给非负对称的二重差分矩阵，各行列和一，故是对合排列矩阵。两份型有同一秩表，则其正交补旗可同时按标准旗搬运，余下相对算子的多项式平方根是保旗等距。稳定子在每个非对角配对上有一个 $\mathbf G_m$，各固定位置有一个 $\mathrm O_1$，余核方向为保型幺幂群，连通。这由按两旗同时适配的基写出偏序上三角矩阵可见。故分量群初等二群。$Q$ 对应逆序排列 $w_0$。

取 $S$ 上该轨道 $\mathcal O_w$，令
\[
  D_i(A)=\det A_{[i],w([i])},\qquad 
  f(A)=\prod_{i=1}^b D_i(A)^{3^i}.
\]
列标按递增排列。在 $\overline{\mathcal O_w}$ 内有
$\mathcal O_w=\{f\ne0\}$。确左上 $i$ 行的列秩表给出的主元列正是 $w([i])$。在闭包上每项秩至多为原值；若对应主元列式非零，任何列初段就至少保留该段内所有主元的秩。故每项恰为原值。于是 $\mathcal O_w$ 闭嵌入主开集 $S_f$，继以仿射开嵌入到 $S$。按 BBD，所取 $Rj_*$ 仍为 perverse 层。


## 2　平移余法即伴随算子的三角条件

在轨道上有
\[
     f(g^tAg)=f(A)\prod_{k=1}^b g_{kk}^{\,2d_k},\qquad g\in B,
     \quad
     2d_k=\sum_i3^i
       \bigl(\mathbf1_{k\le i}+\mathbf1_{w(k)\le i}\bigr).               \tag{175.2}
\]
确对前 $i$ 行作行变换乘上前 $i$ 个对角元，主元列所张的旗受列上三角作用时分别乘上这些主元上的对角元。非主元列是它之前主元列的线性组合，不改变此计算。三进制数字给出
\[
                         d_k=d_l\ \Longleftrightarrow\ 
                            l\in\{k,w(k)\}.
\]

用 $\operatorname{tr}(\xi\,dA)$ 识别余向量为对称矩阵 $\xi$，置 $X=\xi A$，故 $AX=X^t A$。无穷小上三角元 $a$ 给
\[
              \operatorname{tr}\xi(a^t A+Aa)=2\operatorname{tr}(X a).
\]
因此当 $A\in\mathcal O_w$ 时
\[
 \xi\in T^*_A(S;\mathcal O_w)+s\,d\log f
 \ \Longleftrightarrow\
       X\text{ 为上三角矩阵},\qquad X_{kk}=s d_k .                         \tag{175.3}
\]
$T^*_A(S;\mathcal O_w)$ 指轨道余法纤维。限制到循环矩阵的开集，即每个特征值只有一个 Jordan 块。断言当 $s\ne0$ 时，$AX=X^t A$ 与右侧三角条件已自动保证 $A\in\mathcal O_w$。


确不同广义特征空间关于 $A$ 互相正交，标准旗保 $X$，故也按这些空间分解。每个一维块在它自己的位置给一个固定点。每个二维块只有一个二阶 Jordan 块，在旗中该块第一次出现时给唯一的本征线。它是迷向的，因为此线既为 $X-sd_k$ 在该块上的像，又为其核。第二次出现时给整个非退化平面。因此这一块贡献对应两下标的互换。依 (175.2) 得到的秩表正是 $w$。

同理 $s=0$ 且 $X$ 循环时只有一条幂零 Jordan 串。其唯一不变完整旗由 $\ker X^i$ 给出，且
\[
               (\ker X^i)^\perp=\operatorname{im}X^i=\ker X^{b-i}.
\]
故 $A\in\mathcal O_{w_0}$。反之该轨道的余法丛含循环开集，取 $A$ 为反单位矩阵，$X$ 为严格上三角单 Jordan 串即可。该余法丛不可约，因 $B$ 连通，故循环开集稠密。

## 3　特殊纤维重数

让 $s$ 变动，在循环开集只保留上三角、对角为 $sd_k$ 的矩阵 $X$。这是 $\mathbb A^{1+b(b-1)/2}$ 的开集。对每个这样的 $X$，满足 $AX=X^t A$ 的所有对称矩阵 $A$ 是 $b$ 维向量空间。确取循环向量 $v$，即把 $E$ 识别为 $\mathbf C[z]/(p_X)$，任一解恰是一份
\[
                            (u,v')\longmapsto h(u v')
\]
其中 $h$ 为商代数上的线性泛函。取次数 $b-1$ 的系数即有可逆解。线性方程秩恒定，故可逆解给一份秩 $b$ 向量丛中的开集。


这就给出在循环开集上 (175.3) 对 $s\ne0$ 的整个族及其到 $s=0$ 的闭包，因 $\xi=X A^{-1}$ 且所得空间对 $s$ 光滑。故特殊纤维在 $\mathcal O_{w_0}$ 余法稠密开集的重数为一。

现在对 $S_f\hookrightarrow S$ 应用上述开嵌入公式。主开集上层的特征循环为 $\operatorname{rk}\mathcal L$ 倍轨道余法，因为该轨道在此处光滑闭。用实形式定理可取正函数 $|f|^2$，其对数微分为 $2\operatorname{Re}(d\log f)$，在实部识别下只改变 $s$ 的尺度。循环开集上的光滑极限正给一份余法，取复 perverse 有效号即得 (175.1)。中间延拓为该 perverse 直像的组成，故其有效重数至多为一。

若取 $\mathrm{SO}(E)$ 等变简单层，先沿至 $\mathrm O(E)$ 的有限指数诱导再取一份限制后包含该层的简单组成，重数仍受同一界控制。

该计算还给出比单纯层上界更直接的读数。任一轨道上秩一局部系统的同向标准或反标准延拓，在每个闭轨余法分支恰贡献一次。这里不声称这一次必由同一支撑的中间延拓贡献。
