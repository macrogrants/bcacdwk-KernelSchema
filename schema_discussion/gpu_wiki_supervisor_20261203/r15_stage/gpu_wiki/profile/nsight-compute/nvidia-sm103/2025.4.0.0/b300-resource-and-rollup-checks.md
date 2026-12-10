# B300 · 资源约束、硬件实例间的分布与计时窗口

同一份 NCU 报告可同时包含设备能力、kernel 配置、理论资源模型、采到的计数和多实例结果。先决定比较哪一项，再选单位和分母。以下把值完全相同的配置合并，独立实测仍保留其报告身份。

<a id="identities"></a>

### 怎样逆查每个工况

G 是 gemm-profile-hot，C1–C3 是各独立 campaign 的 ncu 子目录。短名最后的数字是该目录的原报告前缀，cal 是 TMA 流读校准。点击短名可回本次 launch 的读数与工况。原包文件、SHA、grid/block 和采集模式另有 [报告清单](b300-report-provenance.md)。

<a id="resources"></a>

### 报告的 53 个寄存器怎样对应 56 个已分配寄存器

registers_per_thread 与 allocated 不是同一列；分配给 warp/CTA 的资源有粒度。六个 persistent BF16 工况均是 53 / 56 registers/thread，动态 shared 229,632 B/block，加 driver 预留后分配 230,656 B/block。此条件相同但两种 tile 用时不同，不能用寄存器数独自解释差异。以下九组按完整资源元组逐件验证。

| 原报告（同一组字段全部相同才并行） | 请求/分配寄存器每线程 | 动态 / 静态 / driver 预留 B/block | 实际分配 B/block |
|---|---|---|---|
| <a id="alloc-1"></a>[C1-01](b300-async-copy.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-async-copy.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-05](b300-async-copy.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-01](b300-async-copy.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-async-copy.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-05](b300-async-copy.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-01](b300-async-copy.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-async-copy.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-05](b300-async-copy.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-bf16-gemm.md#gemm-profile-hot-calibration-tma-stream) | 16 / 16 | 116864 / 0 / 1024 | 117888 |
| <a id="alloc-2"></a>[C1-03](b300-async-copy.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C2-03](b300-async-copy.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C3-03](b300-async-copy.md#campaign-3-ncu-03-ldgsts-s4-bif32) | 23 / 24 | 116864 / 0 / 1024 | 117888 |
| <a id="alloc-3"></a>[G-02](b300-bf16-gemm.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-05](b300-bf16-gemm.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) | 255 / 256 | 205120 / 0 / 1024 | 206208 |
| <a id="alloc-4"></a>[G-08](b300-bf16-gemm.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) | 255 / 256 | 213288 / 0 / 1024 | 214400 |
| <a id="alloc-5"></a>[C1-04](b300-async-copy.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C2-04](b300-async-copy.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C3-04](b300-async-copy.md#campaign-3-ncu-04-ldgsts-s8-bif64) | 26 / 32 | 116864 / 0 / 1024 | 117888 |
| <a id="alloc-6"></a>[C1-00](b300-async-copy.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C2-00](b300-async-copy.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C3-00](b300-async-copy.md#campaign-3-ncu-00-ldgsts-s2-bif16) | 32 / 32 | 116864 / 0 / 1024 | 117888 |
| <a id="alloc-7"></a>[G-00](b300-bf16-gemm.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-gemm.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-gemm.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-gemm.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-gemm.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-gemm.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) | 53 / 56 | 229632 / 0 / 1024 | 230656 |
| <a id="alloc-8"></a>[C1-01](b300-async-copy.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-01](b300-async-copy.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-01](b300-async-copy.md#campaign-3-ncu-01-umma-2sm-n256-d256) | 54 / 56 | 8192 / 128 / 1024 | 9344 |
| <a id="alloc-9"></a>[C1-00](b300-async-copy.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C2-00](b300-async-copy.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C3-00](b300-async-copy.md#campaign-3-ncu-00-umma-1sm-n256-d256) | 56 / 56 | 12288 / 128 / 1024 | 13440 |

<a id="limits"></a>

### 哪些资源先限制 block 驻留，怎样与实际活跃 warp 区分

同一 launch 对 barrier、block 上限、寄存器、shared、warp 容量各算一个允许驻留的 block 数，取最小值定位理论限制。其后两列为理论每 SM/SMSP 的 warp 和理论百分比，实际 achieved occupancy 仍需另外采键。单/双 SM 的 UMMA probe 有意只发 1 或 2 CTA；显示的 waves/SM 经 raw 四舍五入后可能接近零。

| 原报告（同一组字段全部相同才并行） | 各上限（barrier / blocks / regs / shared / warps） | waves/SM | 理论 warps/SM、warps/SMSP | 理论 % |
|---|---|---|---|---|
| <a id="limit-1"></a>[G-00](b300-bf16-gemm.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-gemm.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-gemm.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-gemm.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-gemm.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-gemm.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) | 21 / 32 / 6 / 1 / 10 | 1 | 6 / 1.5 | 9.38 |
| <a id="limit-2"></a>[G-05](b300-bf16-gemm.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) | 32 / 32 / 1 / 1 / 8 | 13.84 | 8 / 2 | 12.5 |
| <a id="limit-3"></a>[G-02](b300-bf16-gemm.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-08](b300-bf16-gemm.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) | 32 / 32 / 1 / 1 / 8 | 3.46 | 8 / 2 | 12.5 |
| <a id="limit-4"></a>[C1-00](b300-async-copy.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-04](b300-async-copy.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C2-00](b300-async-copy.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-04](b300-async-copy.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C3-00](b300-async-copy.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-04](b300-async-copy.md#campaign-3-ncu-04-ldgsts-s8-bif64) | 32 / 32 / 16 / 1 / 16 | 1 | 4 / 1 | 6.25 |
| <a id="limit-5"></a>[C1-03](b300-async-copy.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C2-03](b300-async-copy.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C3-03](b300-async-copy.md#campaign-3-ncu-03-ldgsts-s4-bif32) | 32 / 32 / 21 / 1 / 16 | 1 | 4 / 1 | 6.25 |
| <a id="limit-6"></a>[C1-01](b300-async-copy.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-async-copy.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-05](b300-async-copy.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-01](b300-async-copy.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-async-copy.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-05](b300-async-copy.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-01](b300-async-copy.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-async-copy.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-05](b300-async-copy.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-bf16-gemm.md#gemm-profile-hot-calibration-tma-stream) | 32 / 32 / 32 / 1 / 16 | 1 | 4 / 1 | 6.25 |
| <a id="limit-7"></a>[C1-00](b300-async-copy.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C2-00](b300-async-copy.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C3-00](b300-async-copy.md#campaign-3-ncu-00-umma-1sm-n256-d256) | 32 / 32 / 9 / 10 / 16 | 0 | 36 / 9 | 56.25 |
| <a id="limit-8"></a>[C1-01](b300-async-copy.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-01](b300-async-copy.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-01](b300-async-copy.md#campaign-3-ncu-01-umma-2sm-n256-d256) | 32 / 32 / 9 / 14 / 16 | 0 | 36 / 9 | 56.25 |

<a id="dimensions"></a>

### 原始 grid、block 和 cluster 字段分别以什么为单位

grid 各分量数 CTA，block 各分量数线程，cluster 各分量数 CTA。原字段 0/0/0 不能直接当成每簇零个正在运行的 CTA。cluster_max_active 和 max_potential_size 是这次启动的资源模型值，cluster 与全 GPU 的百分比分母也不同。

| 原报告（同一组字段全部相同才并行） | grid | block | cluster 原分量 | 最大 active / 潜在规模 | cluster 全 GPU / cluster % |
|---|---|---|---|---|---|
| <a id="geom-1"></a>[C1-00](b300-async-copy.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C2-00](b300-async-copy.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C3-00](b300-async-copy.md#campaign-3-ncu-00-umma-1sm-n256-d256) | 1×1×1 | 128×1×1 | 0×0×0 | 0 / 8 | 0 / 0 |
| <a id="geom-2"></a>[C1-00](b300-async-copy.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-01](b300-async-copy.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-async-copy.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-async-copy.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-async-copy.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-async-copy.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-async-copy.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-01](b300-async-copy.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-async-copy.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-async-copy.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-async-copy.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-async-copy.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-async-copy.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-01](b300-async-copy.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-async-copy.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-async-copy.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-async-copy.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-async-copy.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-bf16-gemm.md#gemm-profile-hot-calibration-tma-stream) | 148×1×1 | 128×1×1 | 0×0×0 | 0 / 8 | 0 / 0 |
| <a id="geom-3"></a>[C1-01](b300-async-copy.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-01](b300-async-copy.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-01](b300-async-copy.md#campaign-3-ncu-01-umma-2sm-n256-d256) | 2×1×1 | 128×1×1 | 2×1×1 | 74 / 8 | 1.76 / 3.12 |
| <a id="geom-4"></a>[G-00](b300-bf16-gemm.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-gemm.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-gemm.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-gemm.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-gemm.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-gemm.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) | 2×1×74 | 192×1×1 | 2×1×1 | 74 / 16 | 0.29 / 3.12 |
| <a id="geom-5"></a>[G-05](b300-bf16-gemm.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) | 2048×1×1 | 256×1×1 | 2×1×1 | 74 / 16 | 0.39 / 3.12 |
| <a id="geom-6"></a>[G-02](b300-bf16-gemm.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-08](b300-bf16-gemm.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) | 512×1×1 | 256×1×1 | 4×1×1 | 33 / 16 | 0.35 / 2.79 |

<a id="traffic"></a>

### 如何复算各个 copy campaign 的物理速率

每格依次是同一 action 的 **(DRAM 读 B + 写 B) / GPU ns**。例如 C1 的 LDGSTS S2 / 16 KiB，可直接把两项字节相加再除最后一项。不要用某一轮 NCU 字节除另外一次 event 窗的时长。

| stages / 在途 KiB / 方法 | C1 | C2 | C3 |
|---|---|---|---|
| 2 / 16 / ldgsts | <a id="traffic-c1-00"></a>17,226,318,080 + 5,102,848 / 5,534,048 | <a id="traffic-c2-00"></a>17,227,313,152 + 5,296,128 / 5,531,744 | <a id="traffic-c3-00"></a>17,226,469,632 + 5,347,072 / 5,529,024 |
| 2 / 16 / tma | <a id="traffic-c1-01"></a>17,226,060,032 + 5,372,672 / 5,695,040 | <a id="traffic-c2-01"></a>17,227,451,136 + 5,337,600 / 5,693,792 | <a id="traffic-c3-01"></a>17,226,168,832 + 5,159,936 / 5,688,960 |
| 4 / 32 / ldgsts | <a id="traffic-c1-03"></a>17,226,031,872 + 5,133,824 / 3,359,680 | <a id="traffic-c2-03"></a>17,226,151,680 + 5,175,296 / 3,369,664 | <a id="traffic-c3-03"></a>17,226,024,192 + 5,261,312 / 3,372,928 |
| 4 / 32 / tma | <a id="traffic-c1-02"></a>17,226,200,064 + 5,270,784 / 3,688,288 | <a id="traffic-c2-02"></a>17,226,046,464 + 5,128,192 / 3,688,992 | <a id="traffic-c3-02"></a>17,226,027,264 + 5,314,048 / 3,689,696 |
| 8 / 64 / ldgsts | <a id="traffic-c1-04"></a>17,227,116,288 + 5,175,552 / 2,573,280 | <a id="traffic-c2-04"></a>17,226,024,960 + 5,131,776 / 2,572,608 | <a id="traffic-c3-04"></a>17,226,169,856 + 5,331,456 / 2,576,160 |
| 8 / 64 / tma | <a id="traffic-c1-05"></a>17,226,094,336 + 5,213,440 / 3,594,720 | <a id="traffic-c2-05"></a>17,227,416,832 + 5,303,552 / 3,591,072 | <a id="traffic-c3-05"></a>17,227,416,576 + 5,345,792 / 3,591,328 |

<a id="clock"></a>

### 为何 298 GHz 的 sum 不能当作这块 GPU 的芯片时钟

Moral 的 15 份时钟采集保留所有 SM 实例的 min/avg/max/sum；把 Hz 除 10⁹ 得 GHz。单个 SM 的时钟可在约 2 GHz，而各 SM 速率相加的 sum 可达数百 GHz。选择平均 SM 时钟换算模型时，还要核时钟来自所用负载。另一方面，对同时给四个 gpu__time_duration rollup 的 15 份报告，min/avg/max/sum 在各自报告内完全相等；那是同一次采集，不是四次重复。

| 原 action | 最低 GHz | 平均 GHz | 最高 GHz | 各实例相加 GHz |
|---|---|---|---|---|
| <a id="clock-c1-00"></a>[C1-00](b300-async-copy.md#campaign-1-ncu-00-umma-1sm-n256-d256) | 1.920013 | 2.019173 | 2.032489 | 298.837558 |
| <a id="clock-c1-01"></a>[C1-01](b300-async-copy.md#campaign-1-ncu-01-umma-2sm-n256-d256) | 1.919895 | 2.018997 | 2.032491 | 298.811540 |
| <a id="clock-c2-00"></a>[C2-00](b300-async-copy.md#campaign-2-ncu-00-umma-1sm-n256-d256) | 1.916086 | 2.018117 | 2.030400 | 298.681354 |
| <a id="clock-c2-01"></a>[C2-01](b300-async-copy.md#campaign-2-ncu-01-umma-2sm-n256-d256) | 1.915785 | 2.018081 | 2.030378 | 298.676015 |
| <a id="clock-c3-00"></a>[C3-00](b300-async-copy.md#campaign-3-ncu-00-umma-1sm-n256-d256) | 1.919865 | 2.019221 | 2.032493 | 298.844640 |
| <a id="clock-c3-01"></a>[C3-01](b300-async-copy.md#campaign-3-ncu-01-umma-2sm-n256-d256) | 1.919751 | 2.019463 | 2.032490 | 298.880521 |
| <a id="clock-g-00"></a>[G-00](b300-bf16-gemm.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) | 1.801871 | 1.822162 | 1.840898 | 269.680029 |
| <a id="clock-g-01"></a>[G-01](b300-bf16-gemm.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) | 1.809238 | 1.830701 | 1.849849 | 270.943764 |
| <a id="clock-g-02"></a>[G-02](b300-bf16-gemm.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) | 1.817070 | 1.835076 | 1.851593 | 271.591229 |
| <a id="clock-g-03"></a>[G-03](b300-bf16-gemm.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) | 1.867608 | 1.877975 | 1.885567 | 277.940356 |
| <a id="clock-g-04"></a>[G-04](b300-bf16-gemm.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) | 1.826174 | 1.836133 | 1.844432 | 271.747654 |
| <a id="clock-g-05"></a>[G-05](b300-bf16-gemm.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) | 1.830592 | 1.842310 | 1.853547 | 272.661813 |
| <a id="clock-g-06"></a>[G-06](b300-bf16-gemm.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) | 1.891287 | 1.896799 | 1.903603 | 280.726309 |
| <a id="clock-g-07"></a>[G-07](b300-bf16-gemm.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) | 1.871765 | 1.880974 | 1.890362 | 278.384147 |
| <a id="clock-g-08"></a>[G-08](b300-bf16-gemm.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) | 1.844209 | 1.853457 | 1.863328 | 274.311686 |

<a id="distribution"></a>

### 读写总字节相似时，计量实例之间分布也均匀吗

min / avg / max 在原报告的硬件计量实例间聚合，而不是在多次 kernel 执行间取统计值。三项同单位 B；比较同一条路径的最大与平均值可发现偏斜，再结合源地址、步长和工作集判断。某份报告未采 TMA 时留空，不能补成零。

| 原 report | DRAM 读 min / avg / max（B） | DRAM 写 min / avg / max（B） | global TMA load min / avg / max（B） |
|---|---|---|---|
| <a id="distribution-c1-00"></a>[C1-00](b300-async-copy.md#campaign-1-ncu-00-ldgsts-s2-bif16) | 143558144 / 269161220 / 287119872 | 38912 / 79732 / 90624 | 未采 |
| <a id="distribution-c1-01"></a>[C1-01](b300-async-copy.md#campaign-1-ncu-01-tma-s2-bif16) | 143557120 / 269157188 / 287115008 | 45056 / 83948 / 96768 | 未采 |
| <a id="distribution-c1-02"></a>[C1-02](b300-async-copy.md#campaign-1-ncu-02-tma-s4-bif32) | 143557632 / 269159376 / 287117312 | 43264 / 82356 / 91136 | 未采 |
| <a id="distribution-c1-03"></a>[C1-03](b300-async-copy.md#campaign-1-ncu-03-ldgsts-s4-bif32) | 143556608 / 269156748 / 287114496 | 41984 / 80216 / 91904 | 未采 |
| <a id="distribution-c1-04"></a>[C1-04](b300-async-copy.md#campaign-1-ncu-04-ldgsts-s8-bif64) | 143565312 / 269173692 / 287139584 | 40448 / 80868 / 93440 | 未采 |
| <a id="distribution-c1-05"></a>[C1-05](b300-async-copy.md#campaign-1-ncu-05-tma-s8-bif64) | 143557120 / 269157724 / 287115008 | 41728 / 81460 / 94464 | 未采 |
| <a id="distribution-c2-00"></a>[C2-00](b300-async-copy.md#campaign-2-ncu-00-ldgsts-s2-bif16) | 143566336 / 269176768 / 287140096 | 39936 / 82752 / 94720 | 未采 |
| <a id="distribution-c2-01"></a>[C2-01](b300-async-copy.md#campaign-2-ncu-01-tma-s2-bif16) | 143567872 / 269178924 / 287141632 | 43776 / 83400 / 94208 | 未采 |
| <a id="distribution-c2-02"></a>[C2-02](b300-async-copy.md#campaign-2-ncu-02-tma-s4-bif32) | 143556608 / 269156976 / 287114752 | 39936 / 80128 / 90880 | 未采 |
| <a id="distribution-c2-03"></a>[C2-03](b300-async-copy.md#campaign-2-ncu-03-ldgsts-s4-bif32) | 143557120 / 269158620 / 287117056 | 43008 / 80864 / 93696 | 未采 |
| <a id="distribution-c2-04"></a>[C2-04](b300-async-copy.md#campaign-2-ncu-04-ldgsts-s8-bif64) | 143556608 / 269156640 / 287114496 | 39424 / 80184 / 94464 | 未采 |
| <a id="distribution-c2-05"></a>[C2-05](b300-async-copy.md#campaign-2-ncu-05-tma-s8-bif64) | 143567360 / 269178388 / 287141632 | 42752 / 82868 / 93952 | 未采 |
| <a id="distribution-c3-00"></a>[C3-00](b300-async-copy.md#campaign-3-ncu-00-ldgsts-s2-bif16) | 143558656 / 269163588 / 287124992 | 42496 / 83548 / 97024 | 未采 |
| <a id="distribution-c3-01"></a>[C3-01](b300-async-copy.md#campaign-3-ncu-01-tma-s2-bif16) | 143557120 / 269158888 / 287116800 | 39424 / 80624 / 93952 | 未采 |
| <a id="distribution-c3-02"></a>[C3-02](b300-async-copy.md#campaign-3-ncu-02-tma-s4-bif32) | 143556608 / 269156676 / 287114240 | 44032 / 83032 / 94208 | 未采 |
| <a id="distribution-c3-03"></a>[C3-03](b300-async-copy.md#campaign-3-ncu-03-ldgsts-s4-bif32) | 143556608 / 269156628 / 287114240 | 43264 / 82208 / 91904 | 未采 |
| <a id="distribution-c3-04"></a>[C3-04](b300-async-copy.md#campaign-3-ncu-04-ldgsts-s8-bif64) | 143557632 / 269158904 / 287118080 | 40704 / 83304 / 94720 | 未采 |
| <a id="distribution-c3-05"></a>[C3-05](b300-async-copy.md#campaign-3-ncu-05-tma-s8-bif64) | 143567872 / 269178384 / 287142656 | 42752 / 83528 / 95488 | 未采 |
| <a id="distribution-g-00"></a>[G-00](b300-bf16-gemm.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) | 260864 / 680464 / 760064 | 445952 / 1053392 / 1149952 | 9437184 / 10882518.49 / 11010048 |
| <a id="distribution-g-01"></a>[G-01](b300-bf16-gemm.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) | 358912 / 959600 / 1082880 | 448256 / 1060132 / 1165568 | 6291456 / 7255012.32 / 8388608 |
| <a id="distribution-g-02"></a>[G-02](b300-bf16-gemm.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) | 331776 / 926196 / 1036544 | 408320 / 1058804 / 1167616 | 0 / 7255012.32 / 8388608 |
| <a id="distribution-g-03"></a>[G-03](b300-bf16-gemm.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) | 23610880 / 54717880 / 59428096 | 2272000 / 4257788 / 4549376 | 84934656 / 87060147.89 / 88080384 |
| <a id="distribution-g-04"></a>[G-04](b300-bf16-gemm.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) | 15272960 / 32092500 / 34472960 | 2275072 / 4277340 / 4569344 | 54525952 / 58040098.59 / 58720256 |
| <a id="distribution-g-05"></a>[G-05](b300-bf16-gemm.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) | 7953152 / 18186608 / 19679488 | 2260736 / 4254888 / 4558592 | 54525952 / 58040098.59 / 58720256 |
| <a id="distribution-g-06"></a>[G-06](b300-bf16-gemm.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) | 8477952 / 16837456 / 18046464 | 598784 / 1125868 / 1208320 | 9437184 / 10882518.49 / 11010048 |
| <a id="distribution-g-07"></a>[G-07](b300-bf16-gemm.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) | 4399616 / 8527928 / 9120000 | 574208 / 1066868 / 1155328 | 6291456 / 7255012.32 / 8388608 |
| <a id="distribution-g-08"></a>[G-08](b300-bf16-gemm.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) | 2258944 / 4329020 / 4642304 | 574976 / 1072028 / 1154048 | 0 / 9068765.41 / 10485760 |
| <a id="distribution-g-cal"></a>[G-cal](b300-bf16-gemm.md#gemm-profile-hot-calibration-tma-stream) | 143556608 / 269157864 / 287117056 | 44288 / 86064 / 97536 | 116391936 / 116391936 / 116391936 |

<a id="structure"></a>

### 哪些原始字段不能直接读成 occupancy 或链路速率

launch__occupancy_per_block_size 等 occupancy_per_* 是扫描曲线的数据结构；raw 无单位字段的标量不能读作可驻留 CTA/warp 数或 occupancy 百分比，需用 Report API 的相应实例/相关 ID。34 份原报告内并无带 PC sampling 语义的原始 stall 样本，可解码成指令的数字 ID 也不自动是 PC。

互连字段同理：本批 nvlink__enabled_mask 的 raw 为 262143，18 个置位是掩码；同页的 count_physical 汇总标量为 0，单靠这组输出不能还原端点矩阵或带宽。主机、PID、主机 NUMA 亲和性只在原环境定位，报告内的函数完整名以 Kernel Name/IAction.name() 为准。已有 P2P 带宽另按发起端、远端和方向读。[原 P2P 工况](../../../../microbench/nvidia/B300/memory.md#p2p)。

<a id="settings"></a>

### 哪些启动选项在这批报告中没有变化

本批所有报告返回相同值的字段，分为几何/资源配置与功能开关。它们本身没有生成独立测时。组成维度与派生规模逐报告对过：可复算的 grid/block/线程数按上面的具体几何使用。

| 具名启动属性 | 这 34 个 action 共同返回的原值 |
|---|---|
| `launch__cluster_scheduling_policy` | `PolicySpread` |
| `launch__execution_model` | `SIMT` |
| `launch__func_cache_config` | `CachePreferNone` |
| `launch__persisting_l2_cache_size` | `24870912` |
| `launch__preferred_cluster_dim_x` | `0` |
| `launch__preferred_cluster_dim_y` | `0` |
| `launch__preferred_cluster_dim_z` | `0` |
| `launch__preferred_cluster_size` | `0` |
| `launch__sm_count` | `148` |
| `launch__stack_size` | `1024` |
| `launch__tpc_count` | `74` |
| `launch__tpc_enabled` | `all` |
| `launch__user_grid_dim_y` | `1` |
| `launch__uses_blocks_as_clusters` | `0` |
| `launch__uses_cdp` | `0` |
| `launch__uses_green_context` | `0` |
| `launch__uses_mps` | `0` |
| `launch__uses_vgpu` | `0` |

| 会变化的其余配置 | 逐值的原 action |
|---|---|
| `launch__barrier_count` | `1`：C1-00, C1-00, C1-01, C1-01, C1-02, C1-03, C1-04, C1-05, C2-00, C2-00, C2-01, C2-01, C2-02, C2-03, C2-04, C2-05, C3-00, C3-00, C3-01, C3-01, C3-02, C3-03, C3-04, C3-05, G-cal；`3`：G-00, G-01, G-03, G-04, G-06, G-07；`2`：G-02, G-05, G-08 |
| `launch__shared_mem_config_size` | `135168`：C1-00, C1-00, C1-01, C1-01, C1-02, C1-03, C1-04, C1-05, C2-00, C2-00, C2-01, C2-01, C2-02, C2-03, C2-04, C2-05, C3-00, C3-00, C3-01, C3-01, C3-02, C3-03, C3-04, C3-05, G-cal；`233472`：G-00, G-01, G-02, G-03, G-04, G-05, G-06, G-07, G-08 |
| `launch__shared_mem_per_block` | `117888`：C1-00, C1-01, C1-02, C1-03, C1-04, C1-05, C2-00, C2-01, C2-02, C2-03, C2-04, C2-05, C3-00, C3-01, C3-02, C3-03, C3-04, C3-05, G-cal；`13440`：C1-00, C2-00, C3-00；`9344`：C1-01, C2-01, C3-01；`230656`：G-00, G-01, G-03, G-04, G-06, G-07；`206144`：G-02, G-05；`214312`：G-08 |

[返回B300 专题](b300-bf16-gemm.md#occupancy) · [GPU Wiki 目录](../../../../README.md)
