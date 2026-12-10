# E21008 B200 上 4096³ FP16 GEMM 的分块与 consumer 计时

<a id="full-problem"></a>

## 相邻两步的时间差量了什么？

在 NVIDIA B200 上固定时钟（具体频率未给），同一 M=N=K=4096 FP16 GEMM 计时 1,000 次。作者给出全问题朴素基线约 70 ms；图用对数轴，以下取绘图数组的原始毫秒值。

| 实现 | 全问题耗时（ms） | 条件 |
| --- | --- | --- |
| 同步分块，step 3 | 53.642159 | 空间 tile 与 K 循环 |
| TMA 异步搬运，step 4 | 0.493814 | 单线程发 tile 传输 |
| warp specialization，step 7 | 0.226613 | producer 与 consumer 分工 |
| 2-CTA cluster，step 8 | 0.103529 | 合作 MMA、复用 B tile |
| 多个 consumer，step 9 | 0.094139 | 两个 MMA warp |
| cuBLAS 参考 | 0.094139 | 与上行出自同一绘图数组 |

step 8→9 的同问题加速为 0.103529/0.094139≈1.100×，时间下降约 9.07%。按 2MNK 计，step 9 的整核有效算力约为 1,460 TFLOP/s。数组中 cuBLAS 与多 consumer 同值，未给两份独立原始计时记录。70/0.493814≈142× 含分块、并行和搬运方式等改动。

<a id="persistent-tiles"></a>

## 怎样将全问题的 tile 数与 CTA 数对应？

128×128 输出 tile 将 4096² 输出分成 32²=1,024 块。课程 step 5 为每个 tile 发一个 CTA；step 6 的示例把 SM_COUNT 设为 148，仅发 148 个持久 CTA，平均每个处理 1,024/148≈6.92 个 tile。这是调度配置的算术量，实际各 CTA 驻留与完工次序要单独测量。step 2、5、6 没有单独全问题时长。演示用单个 128×128 tile 或 256³ smoke，而 70 ms 行是把朴素算法扩至完整 4096³ 后的基线。

[B200 设备与额定精度](../../../hardware/nvidia/E10002-b200-hardware-specifications.md) · [同机双 CTA 的驻留和 TMEM 预算](E21007-cluster-residency-and-tensor-memory-budget.md)
