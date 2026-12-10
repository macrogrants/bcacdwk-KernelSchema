# E10028 Ampere RTX A6000 的可见资源与 FP32 SGEMM

<a id="rtx-a6000"></a>

## 一个 block 和一个 SM 各能用多少 shared？

Simon Boehm 的 FP32 SGEMM 工作记录（2022 年 12 月，第 8–9 页）给出 NVIDIA RTX A6000，CC 8.6，84 SM。另一份 Graphene 的实验环境也将该型号列为 SM86。

| 实验设备字段 | 报告值 |
| --- | --- |
| 设备可见全局内存 | 48,685 MB（沿用作者显示单位） |
| 线程 | 32/warp、最多 1,024/block、1,536/SM（48 warps/SM） |
| shared | 每 block 表列 48 KB，每 SM 102,400 B，运行时开销 1,024 B/block |
| 寄存器 | 65,536 个/block、65,536 个/SM |

<a id="sgemm"></a>

## 哪些 FP32 优化逼近同机 cuBLAS？

工作记录首页表 1 汇总 C=αAB+βC 的 FP32 算力，表内 cuBLAS 参考为 23,249.6 GFLOP/s。作者在朴素核的段落明确点名 A6000，第 21 页却把 19.7→21.7 TFLOP/s 的改进归到 A100，脚注 56 另说该页的尺寸曲线采于 A100。表 1 没有逐行列设备或尺寸，不能把九行全都归为同一块已辨识的卡。

| 实现 | FP32 GFLOP/s |
| --- | --- |
| 朴素 | 309.0 |
| 全局合并访问 | 1,986.5 |
| shared 分块缓存 | 2,980.3 |
| 一维 block tile | 8,474.7 |
| 二维 block tile | 15,971.7 |
| 向量访存 | 18,237.3 |
| 自动调参 | 19,721.0 |
| warp tile | 21,779.3 |
| cuBLAS | 23,249.6 |

同一汇总表的显示数之比为 21,779.3/23,249.6≈93.68%。物理第 3 页以 4092² 的三块 FP32 矩阵解释朴素核，汇总表没有逐行给出尺寸。第 18 页的调参实验在该 A6000 取 BM=BN=128、BK=16、TM=TN=8，约 20 TFLOP/s。同配置在作者写作 “A100 SMX4 40GB” 的设备上约 12 TFLOP/s，改 BM=BN=64、TM=TN=4、保持 BK=16 后约 12.6 TFLOP/s。

[A100 厂规的 SXM4 40 GB 板型](E10026-a100-sxm4-40gb-hardware-specifications.md#sxm4-40gb)

<a id="cublas-shape-trace"></a>

## 方阵 N=256 时，要给 cuBLAS 的哪些 kernel 计时？

Boehm 工作记录的第 21–22 页另追踪了 cuBLAS 为不同方阵选择的实现。相邻曲线注明 A100；逐 kernel 表未给板型或原报告，不能与 A6000 单核计时串成同一实验。N=128、512 的 32×32 sliced1x4 kernel 分别为 15.295、41.728 µs。N=256 先用 64×32 sliced1x4，12.416 µs，接着调用 splitKreduce，6.912 µs，两段 kernel duration 的和为 19.328 µs。N=1024、2048、4096 改为 128×64，时长分别为 165.953 µs、1.247 ms、9.290 ms。两段 kernel duration 的和只计设备执行，调用间隙和主机开销另计。
