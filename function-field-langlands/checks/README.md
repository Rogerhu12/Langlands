# 本书所用的有限计算

本目录收录四卷正文直接调用的有限计算、入口程序及所读的证书。正文与这些材料合用。它们检查根系、格、群作用和有限表。由一般问题归约到这些表以及从数据推出命题的理论证明仍须另核。

在此目录用 Python 3.12、NumPy 和 SymPy 运行下列命令。一次重算时各子进程启用断言，标准输出及版本信息写入 calculations。程序会覆写该目录中的同名结果。每项都在其自身所在目录启动，路径与源码包一致。

~~~text
python -X utf8 recheck.py
python -X utf8 recheck.py R322
~~~

第一条执行全部核算，第二条仅执行谱几何卷第 99 章的两份计算。第二份直接从对偶格及逐素数饱和重算，并与随附的 R322-certificate.json 比较。输入相同的程序两次用时可能不同。核验程序的退出状态和数学输出，不比较用时。

| 位置 | 程序 | 作用 |
|---|---|---|
| 主卷第 8、9 章 | R363-check-pdet.py | 在 52 个偶数情形和 36 个奇数情形中检验乘子与正特征值积的递推，作为示例核算 |
| 主卷第 11 章 | bridge_cert.py、bridge7_levi_cert.py | 例外根系的幂作用比较及中心格 |
| 主卷第 13 章 | R296-relative-determinants.py、R297-four-A1.py、R298-check-ratios.py | 相对行列式，四个 A₁ 及其余例外情形 |
| 主卷第 56 章 | Rbook56-root-walls.py、triality_plane.py | 扩图、根面及三重对称 |
| 主卷第 91 章 | check_91.py | 剩余例外母群和返回元 |
| 局部卷第 52 章 | check-relative.py | 相对作用的行列式及其极值 |
| 谱几何卷第 99 章 | R322-cyclic-tori.py、verify_R322_dual.py | 循环作用的格与挠点 |

pair_enum.py 提供 Cartan 矩阵、根列与整数运算。它是被导入的依赖，未作为第十三项任务计数。SHA256SUMS 记录随包初始文件，核验应在重算之前进行。
