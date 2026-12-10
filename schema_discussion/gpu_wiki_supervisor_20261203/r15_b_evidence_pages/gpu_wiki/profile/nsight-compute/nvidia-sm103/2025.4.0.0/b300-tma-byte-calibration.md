# TMA 读量校准怎样辨认计数器所在路径

只流读一条已知有效载荷的 TMA 路径，把请求的 global TMA read 与程序的有效字节直接对齐，再与 DRAM 读写分别核。该对照校验了这一路径的单位和方向；将它套到 GEMM 时仍须区分片上流量、DRAM 流量和缓存命中率的分母。 [作者发布包](https://github.com/Antoniomv7/gb300-microbench/tree/b6d72b970142dbed778212e25b1e73cb0abf3a38/data)

<a id="gemm-profile-hot-calibration-tma-stream"></a>

### gemm-profile-hot · tma {section:memory_paths,method:tma,stages:4,bytes_in_flight_kib:64,kernel_name:tma_benchmark_kernel}



一次 launch 用 **2,486.048 µs**。DRAM 读 17,226,103,296 B、写 5,508,096 B，合计除以 2,486,048 ns 得 **6,931.327 GB/s**。单独的 global TMA load 计数为 17,226,006,528 B。

应用计算的有效读量 17,226,006,528 B；同窗 TMA read / 有效字节 = 1.000000，而 DRAM read / 有效字节 = 1.000006。对新 tile 重做分子定义，避免把 L2→L1TEX 重复载入当作 DRAM 必须访问的字节。

在 `gemm-profile-hot/calibration_tma_stream.ncu-rep`（SHA-256 `ad7d8a9a7cf7937efb079152faad08e1bb20fcca766ed9a123646cd3a7286c49`）定位 action 0、context 1、stream 7，函数 `tma_benchmark_kernel`，grid `(148, 1, 1)`、block `(128, 1, 1)`。采集 2025.4.0.0，复导 2025.4.1.0 build 37053803；原表 283 列。

同报告定位：`UTMALDG.2D` 有 1 个所选静态位置，首地址 `0x100055ecbc0`；`cp.async.bulk.tensor.2d.shared::cta.global.tile.mbarrier::complete_tx::bytes`，`cccl/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h` 第 260 行。这些 PC 的命中次数和各自字节数需要动态采样证据。



[返回TMA 读量校准怎样辨认计数器所在路径专题](b300-bf16-gemm.md#one-launch) · [GPU Wiki 目录](../../../../README.md)

选定静态位置按同一报告、同一条源/机器操作分组。首末地址之间可有无关指令，不能据极值填入中间 PC；以下指纹来自该组实际取出的有序地址。

| 同报告静态指令 | 选中位置数 | 最小/最大地址 | 有序 PC 摘要（SHA-256 前缀） |
|---|---|---|---|
| <a id="pc-group-da7bf2a5d2c5de-ad7d8a9"></a>`UTMALDG.2D` | 1 | `0x100055ecbc0` … `0x100055ecbc0` | `da7bf2a5d2c5de489468` |
