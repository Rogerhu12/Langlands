# T318　紧源到可容表示的 Euler 字迹独立于系数位

保留 T317 的系数约定。固定普通内型 \(J_b\) 及次数格 \(\Xi\)，记 \(H=J_b/\Xi\)。左端取 \(D_{\rm sm}(G(E)/\Xi,L)\) 中紧对象 \(I\)。右端取 \(H\) 的可容光滑 \(L\) 表示 \(\Pi\)，或固定有界、可容上同调的复形。各自在 (317.5) 中张单位。置
\[
     X=i_b^*T_W i_{1,!}I,\qquad
     \Delta_\ell={\rm RHom}_{H}(r_\ell X,\Pi).
\]
\(\Delta_\ell\) 用 HP 系数换底的几何腿。源上的操作允许任意普通 \(L\) 箭头、(317.4)、外部矩阵、T317 §三的扭字比较，靶上允许普通 \(L\) 箭头。可对不同的 \(I,W,\Pi\) 组成有限回路，包括两端同时扭去一个公共字的 Hom 识别。记其合成为 \(D_\ell\)。

**命题。** 每个 \(\Delta_\ell\) 为完美 \(L\) 复形，且
\[
                  \sum_i(-1)^i{\rm Tr}\left(D_\ell\mid
                                       H^i\Delta_\ell\right)
 \tag{318.1}
\]
与 \(\ell\ne p\) 及 \(\iota_\ell\) 无关。比较时所有表示与箭头都是同一份 \(L\) 数据，经 \(\iota_\ell^{-1}\) 送回各自实现。若在一个回路中各处采用不同规范，此断言只在已经按规范变化乘回相应标量后适用。

**证明。** 令 \(\mathcal R=\mathcal B\otimes_{D(L)}D_{\rm sm}(H,L)\)。取富化 Hom
\[
          \Delta=[X,\mathbf1\boxtimes\Pi]_{\mathcal B}\in\mathcal B ,
\]
其定义为从 \(\mathcal B\) 到 \(\mathcal R\) 的函子 \(M\mapsto M\otimes X\) 的右伴随在 \(\mathbf1\boxtimes\Pi\) 之值。评价映射经实现给出
\[
                  r_\ell\Delta\longrightarrow\Delta_\ell.
 \tag{318.2}
\]
对两变量自然，且与两端同时施以 \(\mathcal B\) 线性等价的识别相容。

T317 保证 \(X\) 紧。对所有紧 \(X\)，(318.2) 是同构且 \(\Delta\) 在 \(\mathcal B\) 中可对偶。确紧对象是 \(M\boxtimes L[H/K]\) 的厚闭包，\(M\) 为 \(\mathcal B\) 的紧对象，\(K\subset H\) 取任意小的开紧子群。直接对生成元有
\[
       [M\boxtimes L[H/K],\mathbf1\boxtimes\Pi]_{\mathcal B}
                               \simeq M^\vee\otimes_L\Pi^K.
\]
可用开紧诱导与取不变的伴随换底，特征零的取不变正合且保余极限。右侧是可对偶对象，因 \(\Pi^K\) 完美，\(M\) 由 (317.2) 的证明可对偶。实现后即为普通 Hom，正给 (318.2)。论断对有限锥与直和项封闭，故一般成立。

T317 将所述回路提升为 \(\Delta\) 的自同态 \(D\)，(318.2) 将其像识别到 \(D_\ell\)。取 \(\mathcal B\) 中对称幺半迹
\[
             {\rm tr}_{\mathcal B}(D)\in
                      \pi_0{\rm End}_{\mathcal B}(\mathbf1)=L.
\]
两次实现对这个域同为恒等。对称幺半函子保持评价、余评价及换位，故此数在每个实现上等于 (318.1)。证毕。

这里没有把 \(X\) 在光滑表示张量下视为刚对象，也没有在丛叠上把相对紧性当作逐点对偶性。可对偶的是取完普通层的富化 Hom 后得到的**基点动机**。由此也看出，若改成全域目标直接在整叠上取 Hom，只知道各实现的上同调有限维尚不足以断言 (318.1)。
