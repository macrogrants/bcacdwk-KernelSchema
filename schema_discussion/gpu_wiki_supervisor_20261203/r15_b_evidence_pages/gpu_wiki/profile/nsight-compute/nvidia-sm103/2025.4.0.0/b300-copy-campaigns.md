# 18 次拷贝测量如何按方法和轮次比较

固定 B300 SXM6 AC，每轮交错采 LDGSTS 与 TMA，不能把三个 campaign 当作一次更长的 launch。对同一 stage 与 in-flight KiB 的配对比较，按 (DRAM read + write)/duration 得十进制 GB/s；保留源地址、double-buffer 协议，再以作者的独立 event 窗判断程序有用字节吞吐。 [作者发布包](https://github.com/Antoniomv7/gb300-microbench/tree/b6d72b970142dbed778212e25b1e73cb0abf3a38/data)

<a id="campaign-1-ncu-00-ldgsts-s2-bif16"></a>

### campaign-1 · ldgsts {stages:2,bytes_in_flight_kib:16}



一次 launch 用 **5,534.048 µs**。DRAM 读 17,226,318,080 B、写 5,102,848 B，合计除以 5,534,048 ns 得 **3,113.710 GB/s**。此报告仅请求该组 DRAM 字节与时间。

在 `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep`（SHA-256 `43c79fe885c083ff00763403f845e0b6ec32ff630418217768baf81c7176616f`）定位 action 0、context 1、stream 7，函数 `ldgsts_benchmark_kernel`，grid `(148, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 279 列。

同报告定位：`LDGSTS.E.BYPASS.128` 有 12 个所选静态位置，首地址 `0x100055df970`；`cp.async.cg.shared.global`，`memory_paths/ldgsts.cu` 第 20 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-20a33375b655a5-43c79fe"></a>`LDGSTS.E.BYPASS.128` | 12 | `0x100055df970` … `0x100055e01c0` | `20a33375b655a59e1c39` |

<a id="campaign-1-ncu-01-tma-s2-bif16"></a>

### campaign-1 · tma {stages:2,bytes_in_flight_kib:16}



一次 launch 用 **5,695.040 µs**。DRAM 读 17,226,060,032 B、写 5,372,672 B，合计除以 5,695,040 ns 得 **3,025.691 GB/s**。此报告仅请求该组 DRAM 字节与时间。

在 `campaign-1/ncu/01_tma_s2_bif16.ncu-rep`（SHA-256 `7828ca7d3c239de560970c4994aea4990450bb20fc8326662c1a3a73b7903232`）定位 action 0、context 1、stream 7，函数 `tma_benchmark_kernel`，grid `(148, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 279 列。

同报告定位：`UTMALDG.2D` 有 1 个所选静态位置，首地址 `0x100055dfe00`；`cp.async.bulk.tensor.2d.shared::cta.global.tile.mbarrier::complete_tx::bytes`，`cccl/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h` 第 260 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-854878a807b259-7828ca7"></a>`UTMALDG.2D` | 1 | `0x100055dfe00` … `0x100055dfe00` | `854878a807b2592f8e5b` |

<a id="campaign-1-ncu-02-tma-s4-bif32"></a>

### campaign-1 · tma {stages:4,bytes_in_flight_kib:32}



一次 launch 用 **3,688.288 µs**。DRAM 读 17,226,200,064 B、写 5,270,784 B，合计除以 3,688,288 ns 得 **4,671.943 GB/s**。此报告仅请求该组 DRAM 字节与时间。

在 `campaign-1/ncu/02_tma_s4_bif32.ncu-rep`（SHA-256 `976ca549881f6b4851d87ad0a7ea0ed3988c0d69c7702d44511fb90e98132c75`）定位 action 0、context 1、stream 7，函数 `tma_benchmark_kernel`，grid `(148, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 279 列。

同报告定位：`UTMALDG.2D` 有 1 个所选静态位置，首地址 `0x100055dffc0`；`cp.async.bulk.tensor.2d.shared::cta.global.tile.mbarrier::complete_tx::bytes`，`cccl/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h` 第 260 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-3e2412f2e9525d-976ca54"></a>`UTMALDG.2D` | 1 | `0x100055dffc0` … `0x100055dffc0` | `3e2412f2e9525d95d3c5` |

<a id="campaign-1-ncu-03-ldgsts-s4-bif32"></a>

### campaign-1 · ldgsts {stages:4,bytes_in_flight_kib:32}



一次 launch 用 **3,359.680 µs**。DRAM 读 17,226,031,872 B、写 5,133,824 B，合计除以 3,359,680 ns 得 **5,128.812 GB/s**。此报告仅请求该组 DRAM 字节与时间。

在 `campaign-1/ncu/03_ldgsts_s4_bif32.ncu-rep`（SHA-256 `62df5f93a2a9fd159a9c8987319ce9404998076bcf9b091114d07e4ddeaac954`）定位 action 0、context 1、stream 7，函数 `ldgsts_benchmark_kernel`，grid `(148, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 279 列。

同报告定位：`LDGSTS.E.BYPASS.128` 有 12 个所选静态位置，首地址 `0x100055dfce0`；`cp.async.cg.shared.global`，`memory_paths/ldgsts.cu` 第 20 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-73a34be6004888-62df5f9"></a>`LDGSTS.E.BYPASS.128` | 12 | `0x100055dfce0` … `0x100055e06b0` | `73a34be6004888258bf3` |

<a id="campaign-1-ncu-04-ldgsts-s8-bif64"></a>

### campaign-1 · ldgsts {stages:8,bytes_in_flight_kib:64}



一次 launch 用 **2,573.280 µs**。DRAM 读 17,227,116,288 B、写 5,175,552 B，合计除以 2,573,280 ns 得 **6,696.625 GB/s**。此报告仅请求该组 DRAM 字节与时间。

在 `campaign-1/ncu/04_ldgsts_s8_bif64.ncu-rep`（SHA-256 `dce0e0de99342c2e58fabf26d927af97013731742ac57025632ca55a32686e9d`）定位 action 0、context 1、stream 7，函数 `ldgsts_benchmark_kernel`，grid `(148, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 279 列。

同报告定位：`LDGSTS.E.BYPASS.128` 有 12 个所选静态位置，首地址 `0x100055dfd90`；`cp.async.cg.shared.global`，`memory_paths/ldgsts.cu` 第 20 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-601658bb379616-dce0e0d"></a>`LDGSTS.E.BYPASS.128` | 12 | `0x100055dfd90` … `0x100055e0770` | `601658bb379616f04994` |

<a id="campaign-1-ncu-05-tma-s8-bif64"></a>

### campaign-1 · tma {stages:8,bytes_in_flight_kib:64}



一次 launch 用 **3,594.720 µs**。DRAM 读 17,226,094,336 B、写 5,213,440 B，合计除以 3,594,720 ns 得 **4,793.505 GB/s**。此报告仅请求该组 DRAM 字节与时间。

在 `campaign-1/ncu/05_tma_s8_bif64.ncu-rep`（SHA-256 `b069737b29d1e787750945d96cf53a559b6abcccfabb7e2a59dfc2c999fbcfae`）定位 action 0、context 1、stream 7，函数 `tma_benchmark_kernel`，grid `(148, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 279 列。

同报告定位：`UTMALDG.2D` 有 1 个所选静态位置，首地址 `0x100055e0010`；`cp.async.bulk.tensor.2d.shared::cta.global.tile.mbarrier::complete_tx::bytes`，`cccl/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h` 第 260 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-40af70ec37cf2a-b069737"></a>`UTMALDG.2D` | 1 | `0x100055e0010` … `0x100055e0010` | `40af70ec37cf2a408e15` |

<a id="campaign-2-ncu-00-ldgsts-s2-bif16"></a>

### campaign-2 · ldgsts {stages:2,bytes_in_flight_kib:16}



一次 launch 用 **5,531.744 µs**。DRAM 读 17,227,313,152 B、写 5,296,128 B，合计除以 5,531,744 ns 得 **3,115.222 GB/s**。此报告仅请求该组 DRAM 字节与时间。

在 `campaign-2/ncu/00_ldgsts_s2_bif16.ncu-rep`（SHA-256 `dd7a2f3c9e5098f983f65416070b54e9f638c7bead7d9e8635a2f2f3cd48052a`）定位 action 0、context 1、stream 7，函数 `ldgsts_benchmark_kernel`，grid `(148, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 279 列。

同报告定位：`LDGSTS.E.BYPASS.128` 有 12 个所选静态位置，首地址 `0x100055df970`；`cp.async.cg.shared.global`，`memory_paths/ldgsts.cu` 第 20 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-20a33375b655a5-dd7a2f3"></a>`LDGSTS.E.BYPASS.128` | 12 | `0x100055df970` … `0x100055e01c0` | `20a33375b655a59e1c39` |

<a id="campaign-2-ncu-01-tma-s2-bif16"></a>

### campaign-2 · tma {stages:2,bytes_in_flight_kib:16}



一次 launch 用 **5,693.792 µs**。DRAM 读 17,227,451,136 B、写 5,337,600 B，合计除以 5,693,792 ns 得 **3,026.593 GB/s**。此报告仅请求该组 DRAM 字节与时间。

在 `campaign-2/ncu/01_tma_s2_bif16.ncu-rep`（SHA-256 `c04f6903746ef4429308d9b5ed39f172337a0c969699b38bc9c64d1f5dee7d01`）定位 action 0、context 1、stream 7，函数 `tma_benchmark_kernel`，grid `(148, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 279 列。

同报告定位：`UTMALDG.2D` 有 1 个所选静态位置，首地址 `0x100055dfe00`；`cp.async.bulk.tensor.2d.shared::cta.global.tile.mbarrier::complete_tx::bytes`，`cccl/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h` 第 260 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-854878a807b259-c04f690"></a>`UTMALDG.2D` | 1 | `0x100055dfe00` … `0x100055dfe00` | `854878a807b2592f8e5b` |

<a id="campaign-2-ncu-02-tma-s4-bif32"></a>

### campaign-2 · tma {stages:4,bytes_in_flight_kib:32}



一次 launch 用 **3,688.992 µs**。DRAM 读 17,226,046,464 B、写 5,128,192 B，合计除以 3,688,992 ns 得 **4,670.971 GB/s**。此报告仅请求该组 DRAM 字节与时间。

在 `campaign-2/ncu/02_tma_s4_bif32.ncu-rep`（SHA-256 `187e6679b525821d44bff16af1e73329133b27c9a6c07fb51f0e12eae90c40b7`）定位 action 0、context 1、stream 7，函数 `tma_benchmark_kernel`，grid `(148, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 279 列。

同报告定位：`UTMALDG.2D` 有 1 个所选静态位置，首地址 `0x100055dffc0`；`cp.async.bulk.tensor.2d.shared::cta.global.tile.mbarrier::complete_tx::bytes`，`cccl/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h` 第 260 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-3e2412f2e9525d-187e667"></a>`UTMALDG.2D` | 1 | `0x100055dffc0` … `0x100055dffc0` | `3e2412f2e9525d95d3c5` |

<a id="campaign-2-ncu-03-ldgsts-s4-bif32"></a>

### campaign-2 · ldgsts {stages:4,bytes_in_flight_kib:32}



一次 launch 用 **3,369.664 µs**。DRAM 读 17,226,151,680 B、写 5,175,296 B，合计除以 3,369,664 ns 得 **5,113.663 GB/s**。此报告仅请求该组 DRAM 字节与时间。

在 `campaign-2/ncu/03_ldgsts_s4_bif32.ncu-rep`（SHA-256 `2a0b8f0c09d42eda5f734eb37e07b51540b9c4af665c9641f367169ac6a538a1`）定位 action 0、context 1、stream 7，函数 `ldgsts_benchmark_kernel`，grid `(148, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 279 列。

同报告定位：`LDGSTS.E.BYPASS.128` 有 12 个所选静态位置，首地址 `0x100055dfce0`；`cp.async.cg.shared.global`，`memory_paths/ldgsts.cu` 第 20 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-73a34be6004888-2a0b8f0"></a>`LDGSTS.E.BYPASS.128` | 12 | `0x100055dfce0` … `0x100055e06b0` | `73a34be6004888258bf3` |

<a id="campaign-2-ncu-04-ldgsts-s8-bif64"></a>

### campaign-2 · ldgsts {stages:8,bytes_in_flight_kib:64}



一次 launch 用 **2,572.608 µs**。DRAM 读 17,226,024,960 B、写 5,131,776 B，合计除以 2,572,608 ns 得 **6,697.933 GB/s**。此报告仅请求该组 DRAM 字节与时间。

在 `campaign-2/ncu/04_ldgsts_s8_bif64.ncu-rep`（SHA-256 `31d90015e502acd2811bec67ea6e69636659abc70be0cde43a4476e12c1f7586`）定位 action 0、context 1、stream 7，函数 `ldgsts_benchmark_kernel`，grid `(148, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 279 列。

同报告定位：`LDGSTS.E.BYPASS.128` 有 12 个所选静态位置，首地址 `0x100055dfd90`；`cp.async.cg.shared.global`，`memory_paths/ldgsts.cu` 第 20 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-601658bb379616-31d9001"></a>`LDGSTS.E.BYPASS.128` | 12 | `0x100055dfd90` … `0x100055e0770` | `601658bb379616f04994` |

<a id="campaign-2-ncu-05-tma-s8-bif64"></a>

### campaign-2 · tma {stages:8,bytes_in_flight_kib:64}



一次 launch 用 **3,591.072 µs**。DRAM 读 17,227,416,832 B、写 5,303,552 B，合计除以 3,591,072 ns 得 **4,798.768 GB/s**。此报告仅请求该组 DRAM 字节与时间。

在 `campaign-2/ncu/05_tma_s8_bif64.ncu-rep`（SHA-256 `8dc98e7d10f53b293a3d3fe542b661a094552a317c0a775ae722111cbb9e54a4`）定位 action 0、context 1、stream 7，函数 `tma_benchmark_kernel`，grid `(148, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 279 列。

同报告定位：`UTMALDG.2D` 有 1 个所选静态位置，首地址 `0x100055e0010`；`cp.async.bulk.tensor.2d.shared::cta.global.tile.mbarrier::complete_tx::bytes`，`cccl/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h` 第 260 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-40af70ec37cf2a-8dc98e7"></a>`UTMALDG.2D` | 1 | `0x100055e0010` … `0x100055e0010` | `40af70ec37cf2a408e15` |

<a id="campaign-3-ncu-00-ldgsts-s2-bif16"></a>

### campaign-3 · ldgsts {stages:2,bytes_in_flight_kib:16}



一次 launch 用 **5,529.024 µs**。DRAM 读 17,226,469,632 B、写 5,347,072 B，合计除以 5,529,024 ns 得 **3,116.611 GB/s**。此报告仅请求该组 DRAM 字节与时间。

在 `campaign-3/ncu/00_ldgsts_s2_bif16.ncu-rep`（SHA-256 `5b2a9ec0a04edc9cb0b48db9c7e558354b93b6b6e2ffdc1dd7277fbc2557274b`）定位 action 0、context 1、stream 7，函数 `ldgsts_benchmark_kernel`，grid `(148, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 279 列。

同报告定位：`LDGSTS.E.BYPASS.128` 有 12 个所选静态位置，首地址 `0x100055df970`；`cp.async.cg.shared.global`，`memory_paths/ldgsts.cu` 第 20 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-20a33375b655a5-5b2a9ec"></a>`LDGSTS.E.BYPASS.128` | 12 | `0x100055df970` … `0x100055e01c0` | `20a33375b655a59e1c39` |

<a id="campaign-3-ncu-01-tma-s2-bif16"></a>

### campaign-3 · tma {stages:2,bytes_in_flight_kib:16}



一次 launch 用 **5,688.960 µs**。DRAM 读 17,226,168,832 B、写 5,159,936 B，合计除以 5,688,960 ns 得 **3,028.907 GB/s**。此报告仅请求该组 DRAM 字节与时间。

在 `campaign-3/ncu/01_tma_s2_bif16.ncu-rep`（SHA-256 `4e2078230ca47ef5793de34b851eca8d370237621e784095cfe00af523bc2d45`）定位 action 0、context 1、stream 7，函数 `tma_benchmark_kernel`，grid `(148, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 279 列。

同报告定位：`UTMALDG.2D` 有 1 个所选静态位置，首地址 `0x100055dfe00`；`cp.async.bulk.tensor.2d.shared::cta.global.tile.mbarrier::complete_tx::bytes`，`cccl/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h` 第 260 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-854878a807b259-4e20782"></a>`UTMALDG.2D` | 1 | `0x100055dfe00` … `0x100055dfe00` | `854878a807b2592f8e5b` |

<a id="campaign-3-ncu-02-tma-s4-bif32"></a>

### campaign-3 · tma {stages:4,bytes_in_flight_kib:32}



一次 launch 用 **3,689.696 µs**。DRAM 读 17,226,027,264 B、写 5,314,048 B，合计除以 3,689,696 ns 得 **4,670.125 GB/s**。此报告仅请求该组 DRAM 字节与时间。

在 `campaign-3/ncu/02_tma_s4_bif32.ncu-rep`（SHA-256 `92a36b82bfcf94e723505dcd33803bf689170872926dccb6a17f28adb4ac3f19`）定位 action 0、context 1、stream 7，函数 `tma_benchmark_kernel`，grid `(148, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 279 列。

同报告定位：`UTMALDG.2D` 有 1 个所选静态位置，首地址 `0x100055dffc0`；`cp.async.bulk.tensor.2d.shared::cta.global.tile.mbarrier::complete_tx::bytes`，`cccl/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h` 第 260 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-3e2412f2e9525d-92a36b8"></a>`UTMALDG.2D` | 1 | `0x100055dffc0` … `0x100055dffc0` | `3e2412f2e9525d95d3c5` |

<a id="campaign-3-ncu-03-ldgsts-s4-bif32"></a>

### campaign-3 · ldgsts {stages:4,bytes_in_flight_kib:32}



一次 launch 用 **3,372.928 µs**。DRAM 读 17,226,024,192 B、写 5,261,312 B，合计除以 3,372,928 ns 得 **5,108.702 GB/s**。此报告仅请求该组 DRAM 字节与时间。

在 `campaign-3/ncu/03_ldgsts_s4_bif32.ncu-rep`（SHA-256 `69c46ae80e0e45654505287e6f4d457c06e3cd7ff770736c2a04907fd913fca3`）定位 action 0、context 1、stream 7，函数 `ldgsts_benchmark_kernel`，grid `(148, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 279 列。

同报告定位：`LDGSTS.E.BYPASS.128` 有 12 个所选静态位置，首地址 `0x100055dfce0`；`cp.async.cg.shared.global`，`memory_paths/ldgsts.cu` 第 20 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-73a34be6004888-69c46ae"></a>`LDGSTS.E.BYPASS.128` | 12 | `0x100055dfce0` … `0x100055e06b0` | `73a34be6004888258bf3` |

<a id="campaign-3-ncu-04-ldgsts-s8-bif64"></a>

### campaign-3 · ldgsts {stages:8,bytes_in_flight_kib:64}



一次 launch 用 **2,576.160 µs**。DRAM 读 17,226,169,856 B、写 5,331,456 B，合计除以 2,576,160 ns 得 **6,688.832 GB/s**。此报告仅请求该组 DRAM 字节与时间。

在 `campaign-3/ncu/04_ldgsts_s8_bif64.ncu-rep`（SHA-256 `d70e9d647dc69f6c9fbce57c6f4c3ae7d859e1be126902f1afb377dd1229a2dc`）定位 action 0、context 1、stream 7，函数 `ldgsts_benchmark_kernel`，grid `(148, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 279 列。

同报告定位：`LDGSTS.E.BYPASS.128` 有 12 个所选静态位置，首地址 `0x100055dfd90`；`cp.async.cg.shared.global`，`memory_paths/ldgsts.cu` 第 20 行。这些 PC 的命中次数和各自字节数需要动态采样证据。

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-601658bb379616-d70e9d6"></a>`LDGSTS.E.BYPASS.128` | 12 | `0x100055dfd90` … `0x100055e0770` | `601658bb379616f04994` |

<a id="campaign-3-ncu-05-tma-s8-bif64"></a>

### campaign-3 · tma {stages:8,bytes_in_flight_kib:64}



一次 launch 用 **3,591.328 µs**。DRAM 读 17,227,416,576 B、写 5,345,792 B，合计除以 3,591,328 ns 得 **4,798.437 GB/s**。此报告仅请求该组 DRAM 字节与时间。

在 `campaign-3/ncu/05_tma_s8_bif64.ncu-rep`（SHA-256 `a30f273ff60654ff58fbb7b421aa4d73e795eb91dbfd89425c850643f09d57e8`）定位 action 0、context 1、stream 7，函数 `tma_benchmark_kernel`，grid `(148, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 279 列。

同报告定位：`UTMALDG.2D` 有 1 个所选静态位置，首地址 `0x100055e0010`；`cp.async.bulk.tensor.2d.shared::cta.global.tile.mbarrier::complete_tx::bytes`，`cccl/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h` 第 260 行。这些 PC 的命中次数和各自字节数需要动态采样证据。



[返回18 次拷贝测量如何按方法和轮次比较专题](b300-async-copy.md#traffic-window) · [GPU Wiki 目录](../../../../README.md)

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-40af70ec37cf2a-a30f273"></a>`UTMALDG.2D` | 1 | `0x100055e0010` … `0x100055e0010` | `40af70ec37cf2a408e15` |
