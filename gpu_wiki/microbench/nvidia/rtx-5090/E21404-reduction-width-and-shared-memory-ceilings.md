# E21404 RTX 5090 的归约宽度与 shared 上限

RTX 5090 的 BF16 变换模型每行 N=2ᴸ，读写张量共 4N B，每次 staged shared 交换另计 8N B。8K/16K 需要 2 轮，32K 需要 3 轮；取 GMEM、SM-local 等屋顶的最小值再与整核实测比。

**哪个归约宽度接近 shared 上限，何时整核仍受别处限制？**

<a id="hadamard-ceiling"></a>

## 片上存储

作者对 `N = 2ᴸ` 的每行计 `N×L` 次加减，BF16 输入输出共搬 `4N B`，并假定 SM-local 屋顶为 128 B/clk/SM。每轮 staged shared 交换消耗 `8N B`：8K/16K 尾部直接写回使 `S = 2`，32K 下 `S = 3`；旧 shuffle-heavy 路径需 `48N B`。模型对 RTX 5090 取 170 SM、2.41 GHz、GMEM 1.792 TB/s（即 4.37 B/clk/SM），全设备 SMEM 估为 52.44 TB/s（`SMEM/GMEM = 29.26×`）。各点预测取 GMEM 与 SM-local 等上界的最小值，括号内标注限制该点的资源：

| 归约宽度 N | staged-SMEM (op/clk/SM) | 旧 shuffle-heavy (op/clk/SM) | 预测速度比 |
| --- | --- | --- | ---: |
| 8K | 14.2（GMEM） | 14.2（GMEM） | 1.00× |
| 16K | 15.3（GMEM） | 15.3（GMEM） | 1.00× |
| 32K | 16.4（GMEM） | 16.4（GMEM） | 1.00× |

以上为分析模型结果，真实耗时仍受驻留、数据依赖与末段可行性影响。

<a id="reduction-width"></a>

## QuACK 的 RTX 5090 reduction 何时受 shared memory 限制？

作者的 SM120 实例标明 170 SM、32 GB GDDR7（约 1.8 TB/s）、每 block 99 KB shared；cluster 尺寸为 1/2/4/8 时，实查 `max_active_clusters` 依次为 170 / 85 / 41 / 19。该库的 warp MMA 采用 32 线程与 `16×8×16` 的 `MmaF16BF16Op`，经 `ldmatrix` 从 SMEM 读入寄存器。选型时先按每 CTA 动态 shared 核对目标路径，再调整 FP32 的 cluster 阈值（各算子在 FP32/BF16 下的最大支持 N 见下节）。

<a id="shared-ceiling"></a>

## RTX 5090 的归约在什么宽度会达到 shared 上限？

固定 `M = 4096`，用 `triton.testing.do_bench` 计时 QuACK reduction 并换算算法有用 GB/s。以 `b` 表示每元素字节数：softmax 前向/反向分别计 `2MNb` / `3MNb`；RMSNorm 前向、加残差前向、反向分别计 `2MNb+4N`、`4MNb+4N`、`3MNb+4N`；交叉熵前向/反向分别计 `MNb+12M`、`2MNb+16M`。表中 `SMEM` 表示即使 `cluster_n=8` 也超出 99 KB/block 上限。

| dtype、N | RMSNorm 前向 / 含残差 / 反向 (GB/s) | softmax 前向 / 反向 (GB/s) | 交叉熵 前向 / 反向 (GB/s) |
| --- | --- | --- | --- |
| BF16 4096 | 1477 / 1480 / 1292 | 1552 / 1473 | 1289 / 1485 |
| BF16 8192 | 1531 / 1512 / 1441 | 1527 / 1542 | 1402 / 1482 |
| BF16 16384 | 1539 / 1480 / 1474 | 1504 / 1555 | 1453 / 1495 |
| BF16 32768 | 1520 / 1521 / 1370 | 1523 / 1568 | 1517 / 1466 |
| BF16 65536 | 1521 / 1524 / 1387 | 1528 / 1572 | 1579 / 1487 |
| BF16 131072 | 1524 / 1528 / SMEM | 1531 / 1577 | 1617 / 1497 |
| FP32 4096 | 1488 / 1500 / 1324 | 1481 / 1526 | 1373 / 1471 |
| FP32 8192 | 1522 / 1521 / 1436 | 1500 / 1554 | 1463 / 1501 |
| FP32 16384 | 1521 / 1524 / 1396 | 1513 / 1567 | 1517 / 1517 |
| FP32 32768 | 1523 / 1523 / 1468 | 1523 / 1572 | 1575 / 1515 |
| FP32 65536 | 1525 / 1526 / SMEM | 1525 / 1575 | 1610 / 1504 |
| FP32 131072 | 1530 / SMEM / SMEM | 1530 / SMEM | 1642 / 1512 |

FP32 的调度阈值按 `(N, cluster_n)` 配对，作者的 32K、64K 等写法按原表保留：

| 算子 | 默认阈值 | SM12x 阈值 | shared 用途 |
| --- | --- | --- | --- |
| CE / Softmax fwd | (32K,1) (64K,2) (128K,4) (256K,8) | (16K,1) (32K,2) (64K,4) (128K,8) | 1 SMEM tensor |
| Softmax bwd | (16K,1) (32K,2) (64K,4) (128K,8) | (8K,1) (16K,2) (32K,4) (64K,8) | 2 SMEM tensors |
| RMSNorm fwd | (32K,1) (64K,2) (128K,4) (256K,8) | (8K,1) (16K,2) (32K,4) (64K,8) | conservative for residual |
| RMSNorm bwd | (8K,1) (16K,2) (32K,4) (64K,8) | (1K,1) (8K,2) (16K,4) (32K,8) | 2 tensors x 2 stages |

本实现在 FP32 / BF16 下的最大支持 N：1 张量归约（CE、softmax 与 RMSNorm 前向）为 `131072 / all`（原表另作 `unlimited`，仅指原表测试范围）；2 张量归约（softmax 反向与带残差 RMSNorm 前向）为 `65536 / 131072`；双张量双 stage 的 RMSNorm 反向为 `32768 / 65536`。

## 相关实验与规格

[RTX-5090 的硬件规格与适用条件](../../../hardware/nvidia/E10014-rtx-5090-hardware-specifications.md)
