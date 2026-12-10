# 单 SM 和双 SM 的六次 UMMA launch 究竟测到什么

这六个刻意缩窄网格的探针每次只覆盖一或两个 SM。elapsed SM 时钟与整核运行时长来自同一 action，可解释这次采集的窗口。想答每条 UMMA 的周期，请接相应微测的热循环、每组条数和活跃 SM 分母。 [作者发布包](https://github.com/Antoniomv7/gb300-microbench/tree/b6d72b970142dbed778212e25b1e73cb0abf3a38/data)

<a id="campaign-1-ncu-00-umma-1sm-n256-d256"></a>

### campaign-1 · umma_1sm {n:256,depth:256}



原 action 用 **17,288.384 µs**，`sm__cycles_elapsed.avg.per_second` 为 **2,019,172,692 cycle/s**。网格 `(1, 1, 1)`、block `(128, 1, 1)`。A-high 的低 waves 提示与刻意限制 SM 数的目的相符。

在 `campaign-1/ncu/00_umma_1sm_n256_d256.ncu-rep`（SHA-256 `3b5b5201491a815c8af13f551efb684c48349d227e4ca4d97e297441d64c7727`）定位 action 0、context 1、stream 7，函数 `umma_1sm_m128n256k16_d256`，grid `(1, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 278 列。

同报告定位：`UTCHMMA` 有 1 个所选静态位置，首地址 `0x100055ddc00`；`tcgen05.mma.cta_group::1.kind::f16`，`umma_throughput/umma_1sm.cu` 第 67 行。`UTCHMMA` 有 255 个所选静态位置，首地址 `0x100055ddc60`；`tcgen05.mma.cta_group::1.kind::f16`，`umma_throughput/umma_1sm.cu` 第 70 行。`UTCBAR` 有 1 个所选静态位置，首地址 `0x100055e3c70`；`tcgen05.commit.cta_group::1.mbarrier::arrive::one.b64`，`umma_throughput/umma_1sm.cu` 第 71 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-97cd44699476b2-3b5b520"></a>`UTCHMMA` | 1 | `0x100055ddc00` … `0x100055ddc00` | `97cd44699476b29ce308` |
| <a id="pc-group-0eb7867afefdf7-3b5b520"></a>`UTCHMMA` | 255 | `0x100055ddc60` … `0x100055e3ba0` | `0eb7867afefdf7f6d4be` |
| <a id="pc-group-0baa000b5c425e-3b5b520"></a>`UTCBAR` | 1 | `0x100055e3c70` … `0x100055e3c70` | `0baa000b5c425e7cb253` |

<a id="campaign-1-ncu-01-umma-2sm-n256-d256"></a>

### campaign-1 · umma_2sm {n:256,depth:256}



原 action 用 **17,430.080 µs**，`sm__cycles_elapsed.avg.per_second` 为 **2,018,996,889 cycle/s**。网格 `(2, 1, 1)`、block `(128, 1, 1)`。A-high 的低 waves 提示与刻意限制 SM 数的目的相符。

在 `campaign-1/ncu/01_umma_2sm_n256_d256.ncu-rep`（SHA-256 `8d66bea05460aaad1932ae9b9a0ced5bcd454fe0580e62209ebaafe70ac8c0aa`）定位 action 0、context 1、stream 7，函数 `umma_2sm_m256n256k16_d256`，grid `(2, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 278 列。

同报告定位：`UTCHMMA.2CTA` 有 1 个所选静态位置，首地址 `0x100055dd7f0`；`tcgen05.mma.cta_group::2.kind::f16`，`umma_throughput/umma_2sm.cu` 第 79 行。`UTCHMMA.2CTA` 有 255 个所选静态位置，首地址 `0x100055dd850`；`tcgen05.mma.cta_group::2.kind::f16`，`umma_throughput/umma_2sm.cu` 第 82 行。`UTCBAR.2CTA.MULTICAST` 有 1 个所选静态位置，首地址 `0x100055e3830`；`tcgen05.commit.cta_group::2.mbarrier::arrive::one.shared::cluster.multicast::cluster.b64`，`umma_throughput/umma_2sm.cu` 第 83 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-294e505f5d7518-8d66bea"></a>`UTCHMMA.2CTA` | 1 | `0x100055dd7f0` … `0x100055dd7f0` | `294e505f5d751869fda3` |
| <a id="pc-group-a3374cc3ef5645-8d66bea"></a>`UTCHMMA.2CTA` | 255 | `0x100055dd850` … `0x100055e3790` | `a3374cc3ef56454295db` |
| <a id="pc-group-e68b38112894f1-8d66bea"></a>`UTCBAR.2CTA.MULTICAST` | 1 | `0x100055e3830` … `0x100055e3830` | `e68b38112894f1e397ac` |

<a id="campaign-2-ncu-00-umma-1sm-n256-d256"></a>

### campaign-2 · umma_1sm {n:256,depth:256}



原 action 用 **17,323.360 µs**，`sm__cycles_elapsed.avg.per_second` 为 **2,018,117,254 cycle/s**。网格 `(1, 1, 1)`、block `(128, 1, 1)`。A-high 的低 waves 提示与刻意限制 SM 数的目的相符。

在 `campaign-2/ncu/00_umma_1sm_n256_d256.ncu-rep`（SHA-256 `85a4f51958ecab8c1418948ea7dcd76cafeccdccc5200a3dc2912c97e284cb7f`）定位 action 0、context 1、stream 7，函数 `umma_1sm_m128n256k16_d256`，grid `(1, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 278 列。

同报告定位：`UTCHMMA` 有 1 个所选静态位置，首地址 `0x100055ddc00`；`tcgen05.mma.cta_group::1.kind::f16`，`umma_throughput/umma_1sm.cu` 第 67 行。`UTCHMMA` 有 255 个所选静态位置，首地址 `0x100055ddc60`；`tcgen05.mma.cta_group::1.kind::f16`，`umma_throughput/umma_1sm.cu` 第 70 行。`UTCBAR` 有 1 个所选静态位置，首地址 `0x100055e3c70`；`tcgen05.commit.cta_group::1.mbarrier::arrive::one.b64`，`umma_throughput/umma_1sm.cu` 第 71 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-97cd44699476b2-85a4f51"></a>`UTCHMMA` | 1 | `0x100055ddc00` … `0x100055ddc00` | `97cd44699476b29ce308` |
| <a id="pc-group-0eb7867afefdf7-85a4f51"></a>`UTCHMMA` | 255 | `0x100055ddc60` … `0x100055e3ba0` | `0eb7867afefdf7f6d4be` |
| <a id="pc-group-0baa000b5c425e-85a4f51"></a>`UTCBAR` | 1 | `0x100055e3c70` … `0x100055e3c70` | `0baa000b5c425e7cb253` |

<a id="campaign-2-ncu-01-umma-2sm-n256-d256"></a>

### campaign-2 · umma_2sm {n:256,depth:256}



原 action 用 **17,467.488 µs**，`sm__cycles_elapsed.avg.per_second` 为 **2,018,081,179 cycle/s**。网格 `(2, 1, 1)`、block `(128, 1, 1)`。A-high 的低 waves 提示与刻意限制 SM 数的目的相符。

在 `campaign-2/ncu/01_umma_2sm_n256_d256.ncu-rep`（SHA-256 `47158fb33d8ac26321e3e788a03d0db7a06ed31cb9b7bb21ffbf1538406d5b5d`）定位 action 0、context 1、stream 7，函数 `umma_2sm_m256n256k16_d256`，grid `(2, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 278 列。

同报告定位：`UTCHMMA.2CTA` 有 1 个所选静态位置，首地址 `0x100055dd7f0`；`tcgen05.mma.cta_group::2.kind::f16`，`umma_throughput/umma_2sm.cu` 第 79 行。`UTCHMMA.2CTA` 有 255 个所选静态位置，首地址 `0x100055dd850`；`tcgen05.mma.cta_group::2.kind::f16`，`umma_throughput/umma_2sm.cu` 第 82 行。`UTCBAR.2CTA.MULTICAST` 有 1 个所选静态位置，首地址 `0x100055e3830`；`tcgen05.commit.cta_group::2.mbarrier::arrive::one.shared::cluster.multicast::cluster.b64`，`umma_throughput/umma_2sm.cu` 第 83 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-294e505f5d7518-47158fb"></a>`UTCHMMA.2CTA` | 1 | `0x100055dd7f0` … `0x100055dd7f0` | `294e505f5d751869fda3` |
| <a id="pc-group-a3374cc3ef5645-47158fb"></a>`UTCHMMA.2CTA` | 255 | `0x100055dd850` … `0x100055e3790` | `a3374cc3ef56454295db` |
| <a id="pc-group-e68b38112894f1-47158fb"></a>`UTCBAR.2CTA.MULTICAST` | 1 | `0x100055e3830` … `0x100055e3830` | `e68b38112894f1e397ac` |

<a id="campaign-3-ncu-00-umma-1sm-n256-d256"></a>

### campaign-3 · umma_1sm {n:256,depth:256}



原 action 用 **17,289.632 µs**，`sm__cycles_elapsed.avg.per_second` 为 **2,019,220,537 cycle/s**。网格 `(1, 1, 1)`、block `(128, 1, 1)`。A-high 的低 waves 提示与刻意限制 SM 数的目的相符。

在 `campaign-3/ncu/00_umma_1sm_n256_d256.ncu-rep`（SHA-256 `44a6d7a59d8e999d1dd7d83fba41f12a80f17fbd3d182b999fe6b5bf2a5f056e`）定位 action 0、context 1、stream 7，函数 `umma_1sm_m128n256k16_d256`，grid `(1, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 278 列。

同报告定位：`UTCHMMA` 有 1 个所选静态位置，首地址 `0x100055ddc00`；`tcgen05.mma.cta_group::1.kind::f16`，`umma_throughput/umma_1sm.cu` 第 67 行。`UTCHMMA` 有 255 个所选静态位置，首地址 `0x100055ddc60`；`tcgen05.mma.cta_group::1.kind::f16`，`umma_throughput/umma_1sm.cu` 第 70 行。`UTCBAR` 有 1 个所选静态位置，首地址 `0x100055e3c70`；`tcgen05.commit.cta_group::1.mbarrier::arrive::one.b64`，`umma_throughput/umma_1sm.cu` 第 71 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-97cd44699476b2-44a6d7a"></a>`UTCHMMA` | 1 | `0x100055ddc00` … `0x100055ddc00` | `97cd44699476b29ce308` |
| <a id="pc-group-0eb7867afefdf7-44a6d7a"></a>`UTCHMMA` | 255 | `0x100055ddc60` … `0x100055e3ba0` | `0eb7867afefdf7f6d4be` |
| <a id="pc-group-0baa000b5c425e-44a6d7a"></a>`UTCBAR` | 1 | `0x100055e3c70` … `0x100055e3c70` | `0baa000b5c425e7cb253` |

<a id="campaign-3-ncu-01-umma-2sm-n256-d256"></a>

### campaign-3 · umma_2sm {n:256,depth:256}



原 action 用 **17,431.200 µs**，`sm__cycles_elapsed.avg.per_second` 为 **2,019,462,981 cycle/s**。网格 `(2, 1, 1)`、block `(128, 1, 1)`。A-high 的低 waves 提示与刻意限制 SM 数的目的相符。

在 `campaign-3/ncu/01_umma_2sm_n256_d256.ncu-rep`（SHA-256 `48e43308807621f228e15e56424ae6b782cdb6272fa4c2ff66e89a9573f3166c`）定位 action 0、context 1、stream 7，函数 `umma_2sm_m256n256k16_d256`，grid `(2, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 278 列。

同报告定位：`UTCHMMA.2CTA` 有 1 个所选静态位置，首地址 `0x100055dd7f0`；`tcgen05.mma.cta_group::2.kind::f16`，`umma_throughput/umma_2sm.cu` 第 79 行。`UTCHMMA.2CTA` 有 255 个所选静态位置，首地址 `0x100055dd850`；`tcgen05.mma.cta_group::2.kind::f16`，`umma_throughput/umma_2sm.cu` 第 82 行。`UTCBAR.2CTA.MULTICAST` 有 1 个所选静态位置，首地址 `0x100055e3830`；`tcgen05.commit.cta_group::2.mbarrier::arrive::one.shared::cluster.multicast::cluster.b64`，`umma_throughput/umma_2sm.cu` 第 83 行。这些 PC 的命中次数和各自字节数需要动态采样证据。



[返回单 SM 和双 SM 的六次 UMMA launch 究竟测到什么专题](b300-async-copy.md#umma) · [GPU Wiki 目录](../../../../README.md)

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-294e505f5d7518-48e4330"></a>`UTCHMMA.2CTA` | 1 | `0x100055dd7f0` … `0x100055dd7f0` | `294e505f5d751869fda3` |
| <a id="pc-group-a3374cc3ef5645-48e4330"></a>`UTCHMMA.2CTA` | 255 | `0x100055dd850` … `0x100055e3790` | `a3374cc3ef56454295db` |
| <a id="pc-group-e68b38112894f1-48e4330"></a>`UTCBAR.2CTA.MULTICAST` | 1 | `0x100055e3830` … `0x100055e3830` | `e68b38112894f1e397ac` |
