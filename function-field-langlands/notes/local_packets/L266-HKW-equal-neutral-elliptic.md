# L266　平凡层椭圆迹公式的等特征证明

承 L264–265，\(i:B^1\to\operatorname{Bun}_G\) 是平凡开层，取 \(V=\operatorname{Lie}\widehat G_{\rm der}\) 或任一过伴随商的可整表示。所有 Hecke 作用取一个几何腿，忘掉 Weil 作用。令 \(i_!\) 为开延拓，非扭系数写 \(i_\natural\) 亦可。若超尖 \(\pi\) 有可容整格，在强正则椭圆图上的迹分布有
\[
  \operatorname{tr.dist}\bigl(i^* T_V i_!\pi\bigr)_d
      =\sum_{\lambda}\dim V[\lambda]\,
                   \operatorname{tr.dist}(\pi)_{d+[\lambda]} .      \tag{525}
\]
图和标号同 L265 (524)，若交换 Hecke 两脚则 \([\lambda]\) 取逆。对所需伴随表示两式完全相同。这里左边先是导出交错迹。若 \(\pi\) 参数椭圆，L267 的精确纤维给 \(i_!\pi\simeq i_*\pi\) 且该迹为有限个超尖迹的整数线性组合，于是 (525) 同时给通常 HKW 的 \(*\)-版本和逐点函数式。以下先作 \(!\)-版本，省去 \(i_*\) 的整系数基变换。

## 1　逐有限层计算

取 \(\Lambda=\mathcal O/\ell^n\mathcal O\)，\(\pi_n=\pi^\circ/\ell^n\pi^\circ\)。对 pro-\(p\) 开紧子群的固定向量是有限自由 \(\Lambda\)-模，因为取不变正合且与扩标交换。故 \(i_!\pi_n\) 是 ULA，按 [FS](https://people.mpim-bonn.mpg.de/scholze/Geometrization.pdf) I.5.1(v) 检各层即可。

在 \(S=\operatorname{Spd} C\) 上固定单个有界支撑，\(Y,J\) 如 L264。第一脚 \(h_1\) 的 Beauville–Laszlo 框给
\[
 \mathcal H=\operatorname{Bun}_{G,S}\times_{BJ}[Y/J],\qquad
 \mathcal A=h_1^* i_!\pi_n\otimes\mathcal S_{V,n}.
\]
\(h_1,h_2\) 都 proper 且代表维数有限，因拉回盘平凡化后为 FS VI.2 的有界 Grassmannian 或其逆图。两边均取截断 \(J\)，不是在未截断 \(BL^+G\) 上使用绝对光滑性。这里 \(\operatorname{Bun}_{G,S}\) 为 [GHW](https://arxiv.org/abs/2202.12467) 意义的 decent v-stack，结构态射 fine，见该文 Definition 1.2 后的说明、FS 对 \(\operatorname{Bun}_G\) 的光滑图和可表分离对角。[HKW](https://arxiv.org/abs/1709.06651) §6.1 对有界图的检查只用这些性质。\(BJ\) 和其对角上同调光滑，由 \(J\) 的光滑性；两边至 \(BJ\) 是 fine。确取 \(BJ\) 的图 \(S\)，一边的图是 \(Y\)，另一边可用 Bun 的光滑图再取盘截断框的 \(J\)-挠子。故 HKW Theorem 4.5.3 适用，给 \(\mathcal A\) 的 ULA 性及其特征类的相对 Künneth 乘法。这里亦可全程在 \(h_2^{-1}B^1\) 的开限制上算。

由 HKW Corollary 4.3.9 和 Lemma 4.3.7，\(i^*T_Vi_!\pi_n\) 的特征类是 \(\mathcal A\) 的特征类沿 \(\operatorname{In}(h_2)\) 推前再作开限制。此处用 FS VII.5.2、IX.2 的扭系数翻译 \(T_V=(h_2)_!(h_1^*(-)\otimes\mathcal S_{V,n})\)。按 L265 §2，取第二脚的椭圆开集后，第一脚也全在 \(B^1\) 的椭圆开集。于是被积类可直接从
\[
          B^1\times_{BJ}[Y/J]=[Y/G(k)]
\]
计算，在这里第一因子只见 \(\pi_n\)。其特征类由 HKW Proposition 4.4.3 正是 \(\operatorname{tr.dist}(\pi_n)\)。

进一步说明 Künneth 配对没有未算的标量。惯性图中，向 \(\operatorname{In}(BJ)_{\rm sr}\) 的第二因子是 L264 (521) 的有限 étale 映射。此底及第二因子的对偶化都取 HKW Lemma 4.5.2 所给的平凡化及其 étale 拉回。按该文 (4.5.2)，在这张开图上相对 Künneth 就是第一因子的 étale 拉回乘第二因子的函数。确可在 étale 局部把有限覆盖拆成恒等支，此时 (4.5.2) 在每支是以 \(\operatorname{cc}_{BJ/S}(\Lambda)\) 为单位的乘法；再按下降胶合。L264 的 (522) 已给第二因子的各个函数值。

现在在 (524) 上两腿逐支都是恒等，所以推前正好给 (525) 模 \(\ell^n\)。整层无需取 Weyl 群平均，\(\ell\) 可除有限轨数。

## 2　整格与系数

对于 R199 适用的分裂群和有限中央字超尖，可直接选有限 \(\ell\)-进域及稳定可容格。由其 §1 所用 Fintzen 穷尽，表示为有限维光滑型从模中心紧开群的紧诱导。型中中心作用有限，开核模中心指数有限，故它经有限群，可取有限域扩张上的模型及稳定格。在紧诱导中取相应格。每一 pro-\(p\) 紧开群的固定向量仅涉及有限多份有非零固定空间的双陪集，这是因为原诱导表示可容；每项为有限维格的直和项，故格可容。

也可在已知有限域模型后完全不用紧型。取任一非零 \(v\)，用全部 \(g v\) 的 \(\mathcal O\)-张成。对 pro-\(p\) 紧开 \(K\)，投影 \(e_Kg v\) 在有限维空间中。用其有限个对偶基向量经 \(e_K\) 拉回得到光滑对偶向量，故全部坐标是模中心紧支的矩阵系数。有限中央字及局部常值性使取值集合有限。于是该格在 \(K\) 下的固定向量为有限自由模。

由 FS I.5.1(v)、IX.0.1，在 \(\mathcal O\) 上
\[
            B_K=\left(i^*T_{V^\circ}i_!\pi^\circ\right)^K
\]
是 perfect \(\mathcal O\)-复形。与模 \(\ell^n\)、扩至 \(\operatorname{Frac}\mathcal O\) 及其代数闭包的系数相容，由构造可逐项看出。开延拓是开浸入的左伴随，\(i^*\) 为拉回。FS IX.2 用整系数的 \(\mathcal S'_V\) 线性扩张，在全局 Hecke 图作 \(h_{2\natural}(h_1^*(-)\otimes\mathcal S'_V)\)，这些操作均与系数扩张相容。取 pro-\(p\) 不变是平均直和项，也与系数扩张相容。故积分测试的导出迹在 \(\mathcal O\) 中，模所有 \(\ell^n\) 等式给整等式，扩标得 (525)。具体对紧测试选双边固定的 \(K\)，Haar 取一 pro-\(p\) 群的体积为一，乘非零标量可使测试取整值。由有限覆盖的图 (524) 可在对侧选同样的整测试，或先将开图缩小，以各个商图中 pro-\(p\) 小片的积分一函数提升。这里没有对 \(i_*\) 与非平坦基变换作任何假设。

## 3　轨上分布等式给通常函数式

为使 (525) 的点值含义明确，取 \(U\) 如 (524)，各页上给 \(G(k)\) 同一 Haar、\(T(k)\) 同一 Haar。轨积分沿 \(T(k)\backslash G(k)\) 取商量。按
\[
     G(k)\times^{T(k)} U\longrightarrow G(k),\qquad
                     [g,u]\mapsto g j_d(u) g^{-1}
\]
作坐标（在 \(U\) 上环面作用平凡），试验函数沿第一变量纤维积分，给图 \([U/T(k)]\) 的测试。这是 HKW §4.4 的特征类与分布识别在图的等价下的换元。直接检查可在 \(G(k)\times U\) 上分别沿 \(T(k)\) 积分再沿 \(G(k)\) 取平移余不变，及先沿 \(G(k)\) 积分再作 \(T(k)\)-平移余不变；两者由 Haar 的迭代积分相同，pro-\(p\) 片上的积分一函数给逆，正是 HKW Lemma 6.3.1 的计算。故对由特征函数 \(\Theta\) 给出的分布，图的坐标就是
\[
                  |D_G(j_du)|\,\Theta(j_du)\,du,
\]
由局部 Weyl 积分得，没有有理 Weyl 除数，因为 \(U\) 内不含两个稳定同类点。判别在各页相同，非零，故当两边具普通特征函数时 (525) 即给
\[
  \Theta_{i^* T_V i_!\pi}(j_d u)
      =\sum_{\lambda}\dim V[\lambda]\,
                           \Theta_\pi(j_{d+[\lambda]}u) .           \tag{526}
\]
用到的超尖普通特征函数可由 R213 局部常值论证。只取强正则椭圆开集，未用跨奇异集的局部可积性。
