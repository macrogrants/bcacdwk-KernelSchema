# 三种 BF16 实现各在哪些形状值得复测

固定同一组输入逐个运行两种 persistent kernel 和 cuBLASLt 的第一个支持算法。每个输入先看输出 PASS，再在同一个报告取物理 DRAM 读写和 GPU 时长。热缓存、5 次普通预热、application replay、NVTX 指定范围。graph 均值取另一次计时。更换形状会改变算法、缓存复用和分块，选最短 kernel 后还要在应用的调用序列重测。 [作者发布包](https://github.com/Antoniomv7/gb300-microbench/tree/b6d72b970142dbed778212e25b1e73cb0abf3a38/data)

<a id="gemm-profile-hot-00-4096x4096x4096-persistent-2cta"></a>

### 4096x4096x4096x1 · persistent_2cta



一次 launch 用 **84.864 µs**。DRAM 读 43,549,696 B、写 67,417,088 B，合计除以 84,864 ns 得 **1,307.584 GB/s**。单独的 global TMA load 计数为 1,610,612,736 B。

保持作者输入不变时，另窗 graph 均值 **81.970 µs**；该形状三项中的最小值是 77.417 µs（`heuristic_first_supported`）。worker 在首次、profile 后均通过同一参考。

在 `gemm-profile-hot/00_4096x4096x4096_persistent_2cta.ncu-rep`（SHA-256 `3c8caae60919e5d4ef2843789778a7eecd519de63368e8d1325bf6f8a89dd6ec`）定位 action 0、context 1、stream 7，函数 `kernel_cutlass_kernel_gb300_dense_gemm_persistentPersistentDenseGemmKernel_object_at__TiledMMA_ThrLayoutVMNK21111000_PermutationMNK____MMAAtom_ThrID21_ShapeMNK25612816_TVLayoutA2128161281_0`，grid `(2, 1, 74)`、block `(192, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 292 列。

同报告定位：`UTMALDG.3D.2CTA` 有 2 个所选静态位置，首地址 `0x10012b43e40`；`未返回`，原报告未提供可归属源码行。`UTCHMMA.2CTA` 有 12 个所选静态位置，首地址 `0x10012b44b20`；`未返回`，原报告未提供可归属源码行。`UTCBAR.2CTA.MULTICAST` 有 4 个所选静态位置，首地址 `0x10012b44ba0`；`未返回`，原报告未提供可归属源码行。这些 PC 的命中次数和各自字节数需要动态采样证据。

本次 launch 的 `sm__cycles_elapsed.avg.per_second` 为 1822162359.62 Hz。用独立时钟估算计算量时先检查此平均 SM 时钟与所用窗口相容。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-91cf10a118800c-3c8caae"></a>`UTMALDG.3D.2CTA` | 2 | `0x10012b43e40` … `0x10012b43e80` | `91cf10a118800cbb5632` |
| <a id="pc-group-863cd53b6b22be-3c8caae"></a>`UTCHMMA.2CTA` | 12 | `0x10012b44b20` … `0x10012b45120` | `863cd53b6b22be6e32db` |
| <a id="pc-group-c5ca4c1fff0b05-3c8caae"></a>`UTCBAR.2CTA.MULTICAST` | 4 | `0x10012b44ba0` … `0x10012b45190` | `c5ca4c1fff0b05c30392` |

<a id="gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256"></a>

### 4096x4096x4096x1 · persistent_2cta_256x256



一次 launch 用 **84.608 µs**。DRAM 读 61,414,400 B、写 67,848,448 B，合计除以 84,608 ns 得 **1,527.785 GB/s**。单独的 global TMA load 计数为 1,073,741,824 B。

保持作者输入不变时，另窗 graph 均值 **80.603 µs**；该形状三项中的最小值是 77.417 µs（`heuristic_first_supported`）。worker 在首次、profile 后均通过同一参考。

在 `gemm-profile-hot/01_4096x4096x4096_persistent_2cta_256x256.ncu-rep`（SHA-256 `545a802da475843030ef80ad23a3f2059170e524639d7c989e10a8d57fb23528`）定位 action 0、context 1、stream 7，函数 `kernel_cutlass_kernel_gb300_dense_gemm_persistentPersistentDenseGemmKernel_object_at__TiledMMA_ThrLayoutVMNK21111000_PermutationMNK____MMAAtom_ThrID21_ShapeMNK25625616_TVLayoutA2128161281_0`，grid `(2, 1, 74)`、block `(192, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 292 列。

同报告定位：`UTMALDG.3D.2CTA` 有 2 个所选静态位置，首地址 `0x10012b43dd0`；`未返回`，原报告未提供可归属源码行。`UTCHMMA.2CTA` 有 12 个所选静态位置，首地址 `0x10012b44970`；`未返回`，原报告未提供可归属源码行。`UTCBAR.2CTA.MULTICAST` 有 4 个所选静态位置，首地址 `0x10012b449f0`；`未返回`，原报告未提供可归属源码行。这些 PC 的命中次数和各自字节数需要动态采样证据。

本次 launch 的 `sm__cycles_elapsed.avg.per_second` 为 1830701109.34 Hz。用独立时钟估算计算量时先检查此平均 SM 时钟与所用窗口相容。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-8a5528f9627118-545a802"></a>`UTMALDG.3D.2CTA` | 2 | `0x10012b43dd0` … `0x10012b43e10` | `8a5528f9627118783253` |
| <a id="pc-group-23915324969848-545a802"></a>`UTCHMMA.2CTA` | 12 | `0x10012b44970` … `0x10012b44f70` | `23915324969848d1742c` |
| <a id="pc-group-37dbf7e4aa5891-545a802"></a>`UTCBAR.2CTA.MULTICAST` | 4 | `0x10012b449f0` … `0x10012b44fe0` | `37dbf7e4aa5891ef5c2a` |

<a id="gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported"></a>

### 4096x4096x4096x1 · heuristic_first_supported



一次 launch 用 **82.496 µs**。DRAM 读 59,276,544 B、写 67,763,456 B，合计除以 82,496 ns 得 **1,539.953 GB/s**。单独的 global TMA load 计数为 1,073,741,824 B。

保持作者输入不变时，另窗 graph 均值 **77.417 µs**；该形状三项中的最小值是 77.417 µs（`heuristic_first_supported`）。worker 在首次、profile 后均通过同一参考。

在 `gemm-profile-hot/02_4096x4096x4096_heuristic_first_supported.ncu-rep`（SHA-256 `62aa786e4a22a70a526ba6911af5ed9d1358727f84008a18383e3914db8db8e0`）定位 action 0、context 1、stream 7，函数 `nvjet_sm103_tss_128x256_64x6_2x2_2cta_h_bz_TNT`，grid `(512, 1, 1)`、block `(256, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 292 列。

同报告定位：`UTMALDG.3D.MULTICAST.2CTA` 有 2 个所选静态位置，首地址 `0x10012b47450`；`未返回`，原报告未提供可归属源码行。`UTMALDG.3D.2CTA` 有 2 个所选静态位置，首地址 `0x10012b47460`；`未返回`，原报告未提供可归属源码行。`UTCHMMA.2CTA` 有 8 个所选静态位置，首地址 `0x10012b48670`；`未返回`，原报告未提供可归属源码行。`UTCBAR.2CTA.MULTICAST` 有 3 个所选静态位置，首地址 `0x10012b48730`；`未返回`，原报告未提供可归属源码行。这些 PC 的命中次数和各自字节数需要动态采样证据。

本次 launch 的 `sm__cycles_elapsed.avg.per_second` 为 1835075869.36 Hz。用独立时钟估算计算量时先检查此平均 SM 时钟与所用窗口相容。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-95f4130952220a-62aa786"></a>`UTMALDG.3D.MULTICAST.2CTA` | 2 | `0x10012b47450` … `0x10012b47c80` | `95f4130952220a9bd337` |
| <a id="pc-group-af95b8cb270eed-62aa786"></a>`UTMALDG.3D.2CTA` | 2 | `0x10012b47460` … `0x10012b47c90` | `af95b8cb270eedd3ad10` |
| <a id="pc-group-44ab08ec7d3c0f-62aa786"></a>`UTCHMMA.2CTA` | 8 | `0x10012b48670` … `0x10012b48ba0` | `44ab08ec7d3c0f8db879` |
| <a id="pc-group-08abea07692fe1-62aa786"></a>`UTCBAR.2CTA.MULTICAST` | 3 | `0x10012b48730` … `0x10012b48bd0` | `08abea07692fe1d68386` |

<a id="gemm-profile-hot-03-8192x8192x8192-persistent-2cta"></a>

### 8192x8192x8192x1 · persistent_2cta



一次 launch 用 **771.648 µs**。DRAM 读 3,501,944,320 B、写 272,498,432 B，合计除以 771,648 ns 得 **4,891.405 GB/s**。单独的 global TMA load 计数为 12,884,901,888 B。

保持作者输入不变时，另窗 graph 均值 **761.378 µs**；该形状三项中的最小值是 519.218 µs（`heuristic_first_supported`）。worker 在首次、profile 后均通过同一参考。

在 `gemm-profile-hot/03_8192x8192x8192_persistent_2cta.ncu-rep`（SHA-256 `1afbeb5f3f6651827110c59b992da64f0ea157096a59a745c46b85dad8f405be`）定位 action 0、context 1、stream 7，函数 `kernel_cutlass_kernel_gb300_dense_gemm_persistentPersistentDenseGemmKernel_object_at__TiledMMA_ThrLayoutVMNK21111000_PermutationMNK____MMAAtom_ThrID21_ShapeMNK25612816_TVLayoutA2128161281_0`，grid `(2, 1, 74)`、block `(192, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 292 列。

同报告定位：`UTMALDG.3D.2CTA` 有 2 个所选静态位置，首地址 `0x7034ffdaa340`；`未返回`，原报告未提供可归属源码行。`UTCHMMA.2CTA` 有 12 个所选静态位置，首地址 `0x7034ffdab020`；`未返回`，原报告未提供可归属源码行。`UTCBAR.2CTA.MULTICAST` 有 4 个所选静态位置，首地址 `0x7034ffdab0a0`；`未返回`，原报告未提供可归属源码行。这些 PC 的命中次数和各自字节数需要动态采样证据。

本次 launch 的 `sm__cycles_elapsed.avg.per_second` 为 1877975379.90 Hz。用独立时钟估算计算量时先检查此平均 SM 时钟与所用窗口相容。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-ccb07b2c1ec2dd-1afbeb5"></a>`UTMALDG.3D.2CTA` | 2 | `0x7034ffdaa340` … `0x7034ffdaa380` | `ccb07b2c1ec2ddd7822c` |
| <a id="pc-group-b00ae0c717eb2f-1afbeb5"></a>`UTCHMMA.2CTA` | 12 | `0x7034ffdab020` … `0x7034ffdab620` | `b00ae0c717eb2f62f5ae` |
| <a id="pc-group-b7ef270d8d623d-1afbeb5"></a>`UTCBAR.2CTA.MULTICAST` | 4 | `0x7034ffdab0a0` … `0x7034ffdab690` | `b7ef270d8d623d64eb3e` |

<a id="gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256"></a>

### 8192x8192x8192x1 · persistent_2cta_256x256



一次 launch 用 **557.536 µs**。DRAM 读 2,053,920,000 B、写 273,749,760 B，合计除以 557,536 ns 得 **4,174.923 GB/s**。单独的 global TMA load 计数为 8,589,934,592 B。

保持作者输入不变时，另窗 graph 均值 **564.107 µs**；该形状三项中的最小值是 519.218 µs（`heuristic_first_supported`）。worker 在首次、profile 后均通过同一参考。

在 `gemm-profile-hot/04_8192x8192x8192_persistent_2cta_256x256.ncu-rep`（SHA-256 `4e42ed8572794f09187377ec21219899c2f4ea9b44b7268d9c79ba020da15b61`）定位 action 0、context 1、stream 7，函数 `kernel_cutlass_kernel_gb300_dense_gemm_persistentPersistentDenseGemmKernel_object_at__TiledMMA_ThrLayoutVMNK21111000_PermutationMNK____MMAAtom_ThrID21_ShapeMNK25625616_TVLayoutA2128161281_0`，grid `(2, 1, 74)`、block `(192, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 292 列。

同报告定位：`UTMALDG.3D.2CTA` 有 2 个所选静态位置，首地址 `0x7e2d1fdaa2d0`；`未返回`，原报告未提供可归属源码行。`UTCHMMA.2CTA` 有 12 个所选静态位置，首地址 `0x7e2d1fdaae70`；`未返回`，原报告未提供可归属源码行。`UTCBAR.2CTA.MULTICAST` 有 4 个所选静态位置，首地址 `0x7e2d1fdaaef0`；`未返回`，原报告未提供可归属源码行。这些 PC 的命中次数和各自字节数需要动态采样证据。

本次 launch 的 `sm__cycles_elapsed.avg.per_second` 为 1836132797.05 Hz。用独立时钟估算计算量时先检查此平均 SM 时钟与所用窗口相容。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-fa25e63eb793fb-4e42ed8"></a>`UTMALDG.3D.2CTA` | 2 | `0x7e2d1fdaa2d0` … `0x7e2d1fdaa310` | `fa25e63eb793fb9f5a9f` |
| <a id="pc-group-bb483191042c81-4e42ed8"></a>`UTCHMMA.2CTA` | 12 | `0x7e2d1fdaae70` … `0x7e2d1fdab470` | `bb483191042c8186d8fc` |
| <a id="pc-group-27b5a712c0c410-4e42ed8"></a>`UTCBAR.2CTA.MULTICAST` | 4 | `0x7e2d1fdaaef0` … `0x7e2d1fdab4e0` | `27b5a712c0c4108a3b45` |

<a id="gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported"></a>

### 8192x8192x8192x1 · heuristic_first_supported



一次 launch 用 **512.480 µs**。DRAM 读 1,163,942,912 B、写 272,312,832 B，合计除以 512,480 ns 得 **2,802.560 GB/s**。单独的 global TMA load 计数为 8,589,934,592 B。

保持作者输入不变时，另窗 graph 均值 **519.218 µs**；该形状三项中的最小值是 519.218 µs（`heuristic_first_supported`）。worker 在首次、profile 后均通过同一参考。

在 `gemm-profile-hot/05_8192x8192x8192_heuristic_first_supported.ncu-rep`（SHA-256 `67096417d20bf3658d795fa7faf4a63596f66cc214ab7c63e35fa83aac2f09a7`）定位 action 0、context 1、stream 7，函数 `nvjet_sm103_tss_128x256_64x6_2x1_2cta_v_bz_TNT`，grid `(2048, 1, 1)`、block `(256, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 292 列。

同报告定位：`UTMALDG.3D.2CTA` 有 4 个所选静态位置，首地址 `0x76583fdae310`；`未返回`，原报告未提供可归属源码行。`UTCHMMA.2CTA` 有 8 个所选静态位置，首地址 `0x76583fdaf520`；`未返回`，原报告未提供可归属源码行。`UTCBAR.2CTA.MULTICAST` 有 3 个所选静态位置，首地址 `0x76583fdaf5e0`；`未返回`，原报告未提供可归属源码行。这些 PC 的命中次数和各自字节数需要动态采样证据。

本次 launch 的 `sm__cycles_elapsed.avg.per_second` 为 1842309548.27 Hz。用独立时钟估算计算量时先检查此平均 SM 时钟与所用窗口相容。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-3366bd5baa7d8b-6709641"></a>`UTMALDG.3D.2CTA` | 4 | `0x76583fdae310` … `0x76583fdaeb40` | `3366bd5baa7d8b2e9632` |
| <a id="pc-group-225639fa6dfac4-6709641"></a>`UTCHMMA.2CTA` | 8 | `0x76583fdaf520` … `0x76583fdafa50` | `225639fa6dfac496edca` |
| <a id="pc-group-4c6ccd9ba362e3-6709641"></a>`UTCBAR.2CTA.MULTICAST` | 3 | `0x76583fdaf5e0` … `0x76583fdafa80` | `4c6ccd9ba362e3e97ad0` |

<a id="gemm-profile-hot-06-32768x512x4096-persistent-2cta"></a>

### 32768x512x4096x1 · persistent_2cta



一次 launch 用 **193.408 µs**。DRAM 读 1,077,597,184 B、写 72,055,552 B，合计除以 193,408 ns 得 **5,944.184 GB/s**。单独的 global TMA load 计数为 1,610,612,736 B。

保持作者输入不变时，另窗 graph 均值 **183.684 µs**；该形状三项中的最小值是 90.231 µs（`heuristic_first_supported`）。worker 在首次、profile 后均通过同一参考。

在 `gemm-profile-hot/06_32768x512x4096_persistent_2cta.ncu-rep`（SHA-256 `c2b25bdad678e671c1efc2c0a2a47d2f285dba1aa336f76c9a54699632bc37d6`）定位 action 0、context 1、stream 7，函数 `kernel_cutlass_kernel_gb300_dense_gemm_persistentPersistentDenseGemmKernel_object_at__TiledMMA_ThrLayoutVMNK21111000_PermutationMNK____MMAAtom_ThrID21_ShapeMNK25612816_TVLayoutA2128161281_0`，grid `(2, 1, 74)`、block `(192, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 292 列。

同报告定位：`UTMALDG.3D.2CTA` 有 2 个所选静态位置，首地址 `0x765947943e40`；`未返回`，原报告未提供可归属源码行。`UTCHMMA.2CTA` 有 12 个所选静态位置，首地址 `0x765947944b20`；`未返回`，原报告未提供可归属源码行。`UTCBAR.2CTA.MULTICAST` 有 4 个所选静态位置，首地址 `0x765947944ba0`；`未返回`，原报告未提供可归属源码行。这些 PC 的命中次数和各自字节数需要动态采样证据。

本次 launch 的 `sm__cycles_elapsed.avg.per_second` 为 1896799386.15 Hz。用独立时钟估算计算量时先检查此平均 SM 时钟与所用窗口相容。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-bc488bdd7aafc2-c2b25bd"></a>`UTMALDG.3D.2CTA` | 2 | `0x765947943e40` … `0x765947943e80` | `bc488bdd7aafc29c1368` |
| <a id="pc-group-e34b3f0e57886b-c2b25bd"></a>`UTCHMMA.2CTA` | 12 | `0x765947944b20` … `0x765947945120` | `e34b3f0e57886bda399f` |
| <a id="pc-group-31065f7e573156-c2b25bd"></a>`UTCBAR.2CTA.MULTICAST` | 4 | `0x765947944ba0` … `0x765947945190` | `31065f7e5731562b3cad` |

<a id="gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256"></a>

### 32768x512x4096x1 · persistent_2cta_256x256



一次 launch 用 **121.792 µs**。DRAM 读 545,787,392 B、写 68,279,552 B，合计除以 121,792 ns 得 **5,041.932 GB/s**。单独的 global TMA load 计数为 1,073,741,824 B。

保持作者输入不变时，另窗 graph 均值 **115.253 µs**；该形状三项中的最小值是 90.231 µs（`heuristic_first_supported`）。worker 在首次、profile 后均通过同一参考。

在 `gemm-profile-hot/07_32768x512x4096_persistent_2cta_256x256.ncu-rep`（SHA-256 `802a251b29c2cd63bb9b719f854b61c872fca8be71478fe287c2fd439223b6ef`）定位 action 0、context 1、stream 7，函数 `kernel_cutlass_kernel_gb300_dense_gemm_persistentPersistentDenseGemmKernel_object_at__TiledMMA_ThrLayoutVMNK21111000_PermutationMNK____MMAAtom_ThrID21_ShapeMNK25625616_TVLayoutA2128161281_0`，grid `(2, 1, 74)`、block `(192, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 292 列。

同报告定位：`UTMALDG.3D.2CTA` 有 2 个所选静态位置，首地址 `0x78f747943dd0`；`未返回`，原报告未提供可归属源码行。`UTCHMMA.2CTA` 有 12 个所选静态位置，首地址 `0x78f747944970`；`未返回`，原报告未提供可归属源码行。`UTCBAR.2CTA.MULTICAST` 有 4 个所选静态位置，首地址 `0x78f7479449f0`；`未返回`，原报告未提供可归属源码行。这些 PC 的命中次数和各自字节数需要动态采样证据。

本次 launch 的 `sm__cycles_elapsed.avg.per_second` 为 1880973964.47 Hz。用独立时钟估算计算量时先检查此平均 SM 时钟与所用窗口相容。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-25d818378464ac-802a251"></a>`UTMALDG.3D.2CTA` | 2 | `0x78f747943dd0` … `0x78f747943e10` | `25d818378464acc9a8f1` |
| <a id="pc-group-791df072e5c629-802a251"></a>`UTCHMMA.2CTA` | 12 | `0x78f747944970` … `0x78f747944f70` | `791df072e5c629e53acf` |
| <a id="pc-group-47600d3eccbd6b-802a251"></a>`UTCBAR.2CTA.MULTICAST` | 4 | `0x78f7479449f0` … `0x78f747944fe0` | `47600d3eccbd6b16200f` |

<a id="gemm-profile-hot-08-32768x512x4096-heuristic-first-supported"></a>

### 32768x512x4096x1 · heuristic_first_supported



一次 launch 用 **95.872 µs**。DRAM 读 277,057,280 B、写 68,609,792 B，合计除以 95,872 ns 得 **3,605.506 GB/s**。单独的 global TMA load 计数为 1,342,177,280 B。

保持作者输入不变时，另窗 graph 均值 **90.231 µs**；该形状三项中的最小值是 90.231 µs（`heuristic_first_supported`）。worker 在首次、profile 后均通过同一参考。

在 `gemm-profile-hot/08_32768x512x4096_heuristic_first_supported.ncu-rep`（SHA-256 `242243809ce5534f88daac363b134a349aa6d6c1795f80be6d97f0928eeab862`）定位 action 0、context 1、stream 7，函数 `nvjet_sm103_tss_256x128_64x5_2x2_2cta_h_bz_TNT`，grid `(512, 1, 1)`、block `(256, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 292 列。

同报告定位：`UTMALDG.3D.MULTICAST.2CTA` 有 2 个所选静态位置，首地址 `0x7be6079474d0`；`未返回`，原报告未提供可归属源码行。`UTMALDG.3D.2CTA` 有 2 个所选静态位置，首地址 `0x7be6079474e0`；`未返回`，原报告未提供可归属源码行。`UTCHMMA.2CTA` 有 16 个所选静态位置，首地址 `0x7be6079486f0`；`未返回`，原报告未提供可归属源码行。`UTCBAR.2CTA.MULTICAST` 有 3 个所选静态位置，首地址 `0x7be607948890`；`未返回`，原报告未提供可归属源码行。这些 PC 的命中次数和各自字节数需要动态采样证据。



[返回三种 BF16 实现各在哪些形状值得复测专题](b300-bf16-gemm.md#one-launch) · [GPU Wiki 目录](../../../../README.md)

本次 launch 的 `sm__cycles_elapsed.avg.per_second` 为 1853457340.64 Hz。用独立时钟估算计算量时先检查此平均 SM 时钟与所用窗口相容。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-bae2a1be462673-2422438"></a>`UTMALDG.3D.MULTICAST.2CTA` | 2 | `0x7be6079474d0` … `0x7be607947d00` | `bae2a1be4626733848f2` |
| <a id="pc-group-698587456a95c3-2422438"></a>`UTMALDG.3D.2CTA` | 2 | `0x7be6079474e0` … `0x7be607947d10` | `698587456a95c3e61ac3` |
| <a id="pc-group-c4e4b9e246020c-2422438"></a>`UTCHMMA.2CTA` | 16 | `0x7be6079486f0` … `0x7be607948de0` | `c4e4b9e246020c02ff57` |
| <a id="pc-group-998f77f205131f-2422438"></a>`UTCBAR.2CTA.MULTICAST` | 3 | `0x7be607948890` … `0x7be607948e10` | `998f77f205131fb292a3` |
