# E10027 GeForce RTX 2080 Ti 的资源与双流计算

<a id="stream-overlap"></a>

## 两种执行单元并发的 45% 是怎样算出的？

《Exploiting Intra-SM Parallelism in GPUs via Persistent and Elastic Blocks》的设备表及表 II 使用 Turing GeForce RTX 2080 Ti，68 SM、544 个 Tensor Core，每 SM 有 65,536 个寄存器、64 KB shared、最多 1,024 threads。作者给出的平台为 driver 450.51、CUDA 10.0、cuDNN 7.5。

| stream A | stream B | A / B 单跑时间（归一） | 共跑总时间（归一） | 重叠率 |
| --- | --- | --- | --- | --- |
| Tensor GEMM | Tensor GEMM | 1 / 1 | 2 | 0% |
| 纯寄存器 CUDA Core 计算 | 同类计算 | 1 / 1 | 2 | 0% |
| Tensor GEMM | 纯寄存器 CUDA Core 计算 | 1 / 1 | 1.1 | 45% |

按论文式 1，以两项独立时长之和为分母，(1+1−1.1)/(1+1)=45%。两项都需 1 个单位时间时，完全重叠的上限是 50%。实际微秒数未列。

[这张卡在两个 CUTLASS 发行版的 GEMM 布局柱](../../microbench/nvidia/cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#rtx-2080-ti)

<a id="profiler-memory-tables"></a>

## Nsight Compute 示教图的四个计量层级

2025.4.1 Profiling Guide 的四张 RTX 2080 Ti 图分别给 L1 全局访问的 sectors/request、shared 的 wavefront/request、L2 的命中率与 device memory 的 32 B sectors。示例图未标明可共同配对的 action。

| 图中对象 | 可独立重算的量 |
| --- | --- |
| L1/TEX 全局 load | 2,097,152 sectors / 65,536 requests = 32 sectors/request；命中率 87.50% |
| shared load（store 有相同显示数） | 1,048,576 wavefronts / 32,768 requests = 32；1,015,808 conflicts / 32,768 = 31 |
| L2 的 L1/TEX Store 行 | 8,388,608 sectors × 32 B = 268,435,456 B，该行命中率 99.41% |
| device memory 的 load / store | 262,736 / 141,371 sectors，各乘 32 B；相加得 12,931,424 B |

- **不可跨图混算：** 按 L1 图自身分母，`2,097,152 × 32 = 67,108,864 B`，`(1 − 0.875) × 2,097,152 = 262,144` 个 miss sectors to L2；device 图单独给 load `8,407,552 B`、store `4,523,872 B`（共 `404,107` sectors，合计 `12,931,424 B`）。两图缺少同 action、同 kernel 或同输入身份，不能用 L1 图拆分 device 图。shared 每方向的 31 extra/request 与 32 wavefront/request 均以本方向 `32,768` requests 为分母。
- **L2 命中率与版本边界：** L2 图的 `99.41%` 按 L1/TEX Store 行查询 sectors 计；该行另列 `52,947` 个 Sector Misses to Device，直接套用 `100 × (1 − 52,947 / 8,388,608) ≈ 99.37%`，与 `99.41%` 未完全吻合，因截图未给出确切原计数或采集 pass，两项均原样保留。手册图题标 RTX 2080 Ti，发布手册版本 2025.4.1，**原采集 producer 和 build 未给**。[NVIDIA Profiling Guide §2.11 的 Memory Tables](https://docs.nvidia.com/nsight-compute/ProfilingGuide/index.html#memory-tables)
