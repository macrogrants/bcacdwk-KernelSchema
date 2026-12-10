# E20026 硬件解压格式与字节口径

批量 DEFLATE 解压可按压缩输入或解压输出来计算 GB/s。例如 165,920 B 输入解出 4,194,304 B，其比值为 25.28，两个带宽应相差同一比值。此驱动接口开放 DEFLATE、SNAPPY、LZ4，ANS 的其他读数有自己的方法。

**输入压缩率和 chunk 长度改变哪一个吞吐分母？**

<a id="formats"></a>

## 解压引擎、支持格式与口径边界

| 模型内标识 | 组件的技术作用与取证边界 |
| --- | --- |
| `gpu.gpc.tpc.sm.decompression_engine` | 独立微测 汇报 nvCOMP 5.1 九种格式，ANS 数据通路约 747 GB/s。 输入压缩和输出解压字节不同，文中实验标识与 B200 论文应分别引用。 |

| 起点 | 关系和全部具名端点 |
| --- | --- |
| `gpu.gpc.tpc.sm.decompression_engine` | 数据流向 gpu.gpc.tpc.sm.smem、gpu.gpc.tpc.sm.tmem。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| decompression engine | 独立微测 汇报 nvCOMP 5.1 九种格式，ANS 数据通路约 747 GB/s。 输入压缩和输出解压字节不同，文中实验标识与 B200 论文应分别引用。 |

| 失败原因、输入与证据边界 |
| --- |
| 该驱动 batch 解压接口仅开放 DEFLATE/SNAPPY/LZ4，ANS 的旧带宽非本方法实得，D1_pair=DRAM→DRAM，D2_instr=cuMemBatchDecompressAsync，D3_fmt=ans，D5_pattern=batch-decompress，D6_align=engine，D7_hint=default，D8_resid=DMA/engine，D10_dir=decompress，D11_unit=HW-decompression-engine，D12_sparse=dense，负对照 |

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| memory | 硬件解压的 GB/s 以输出字节计，算法、batch、每块输出大小与压缩比均影响结果。 该 Driver API 无 ANS。 |
| gap spec | F10 约定按输出字节衡量批解压，ANS 的独立接口依赖另记。 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / decompression engine / highest throughput format | "ans" 未确定 | — |
| SM / decompression engine / highest throughput gbps | 747 实测 | — |
| SM / decompression engine / lowest latency format 100mb ms | 0.187 实测 | — |
| SM / decompression engine / output bandwidth bound | true 据规格推导 | — |
| SM / decompression engine / supported formats | [lz4, snappy, zstd, gzip, cascaded, bitcomp, ans, deflate, gdeflate] 实测 | — |

<a id="decompression-engine-conditions"></a>

## decompression engine · 测量与输入条件

解压吞吐按输出字节计，另列输入压缩量、算法、块大小和驱动支持。

共同输入：访问模式=batch-decompress，对齐=engine，执行单元=HW-decompression-engine，稀疏性=dense，page_gpu=GPU3。

固定条件：工况未给具体计时边界。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，固定开销 · 受时延限制 · batch=1，outBytesPerBlk=4194304，compBytes=165920，ratio=25.28，格式=deflate，逐位一致=True | 事务大小=4194304 B，带宽=22.25 GB/s，latency_ms=0.18848 ms | GB/s_out=22.25 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，接近平稳吞吐 · batch=256，outBytesPerBlk=4194304，compBytes=165920，ratio=25.28，格式=deflate，逐位一致=True | 事务大小=1073741824 B，带宽=654.81 GB/s | GB/s_out=654.81 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，接近平稳吞吐 · batch=64，outBytesPerBlk=1048576，compBytes=42029，ratio=24.95，格式=deflate，逐位一致=True | 事务大小=67108864 B，带宽=581.57 GB/s | GB/s_out=581.57 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，固定开销 · 受时延限制 · batch=1，outBytesPerBlk=1048576，compBytes=213622，ratio=4.91，格式=snappy，逐位一致=True | 事务大小=1048576 B，带宽=9.48 GB/s，latency_ms=0.11066 ms | GB/s_out=9.48 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，接近平稳吞吐 · batch=64，outBytesPerBlk=1048576，compBytes=192715，ratio=5.44，格式=lz4，逐位一致=True | 事务大小=67108864 B，带宽=416.1 GB/s | GB/s_out=416.10 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，接近平稳吞吐 · batch=256，outBytesPerBlk=4194304，compBytes=859379，ratio=4.88，格式=snappy，逐位一致=True | 事务大小=1073741824 B，带宽=322.03 GB/s | GB/s_out=322.03 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，接近平稳吞吐 · batch=256，outBytesPerBlk=1048576，compBytes=192715，ratio=5.44，格式=lz4，逐位一致=True | 事务大小=268435456 B，带宽=427.1 GB/s | GB/s_out=427.10 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测 · batch=16，outBytesPerBlk=1048576，compBytes=213622，ratio=4.91，格式=snappy，逐位一致=True | 事务大小=16777216 B，带宽=144.11 GB/s | GB/s_out=144.11 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，固定开销 · 受时延限制 · batch=1，outBytesPerBlk=4194304，compBytes=769401，ratio=5.45，格式=lz4，逐位一致=True | 事务大小=4194304 B，带宽=13.96 GB/s，latency_ms=0.30054 ms | GB/s_out=13.96 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，接近平稳吞吐 · batch=256，outBytesPerBlk=4194304，compBytes=769401，ratio=5.45，格式=lz4，逐位一致=True | 事务大小=1073741824 B，带宽=449.73 GB/s | GB/s_out=449.73 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测 · batch=16，outBytesPerBlk=1048576，compBytes=192715，ratio=5.44，格式=lz4，逐位一致=True | 事务大小=16777216 B，带宽=198.82 GB/s | GB/s_out=198.82 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，固定开销 · 受时延限制 · batch=1，outBytesPerBlk=1048576，compBytes=42029，ratio=24.95，格式=deflate，逐位一致=True | 事务大小=1048576 B，带宽=20.18 GB/s，latency_ms=0.05197 ms | GB/s_out=20.18 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测 · batch=16，outBytesPerBlk=4194304，compBytes=769401，ratio=5.45，格式=lz4，逐位一致=True | 事务大小=67108864 B，带宽=221.36 GB/s | GB/s_out=221.36 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，固定开销 · 受时延限制 · batch=1，outBytesPerBlk=4194304，compBytes=859379，ratio=4.88，格式=snappy，逐位一致=True | 事务大小=4194304 B，带宽=10.03 GB/s，latency_ms=0.41821 ms | GB/s_out=10.03 GB/s output |
| cuMemBatchDecompressAsync · DRAM→DRAM / DMA/engine / decompress / default，阻塞或无有效目标数，当前 driver API 无 ANS · 接口不能直接读出几何信息 · 含旧结果重引 · 受阻，保留 成否/错误与具体压缩格式、路径，copy 和 TMA 原件未考察该解压过程。 无本组同操作 探针 · 格式=ans | 仅有执行状态或计数，未给该性能量 | — |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，接近平稳吞吐 · batch=64，outBytesPerBlk=4194304，compBytes=165920，ratio=25.28，格式=deflate，逐位一致=True | 事务大小=268435456 B，带宽=641.87 GB/s | GB/s_out=641.87 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，接近平稳吞吐 · batch=256，outBytesPerBlk=1048576，compBytes=42029，ratio=24.95，格式=deflate，逐位一致=True | 事务大小=268435456 B，带宽=608.53 GB/s | GB/s_out=608.53 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测 · batch=16，outBytesPerBlk=4194304，compBytes=165920，ratio=25.28，格式=deflate，逐位一致=True | 事务大小=67108864 B，带宽=352.34 GB/s | GB/s_out=352.34 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，接近平稳吞吐 · batch=64，outBytesPerBlk=4194304，compBytes=769401，ratio=5.45，格式=lz4，逐位一致=True | 事务大小=268435456 B，带宽=445.92 GB/s | GB/s_out=445.92 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测 · batch=16，outBytesPerBlk=1048576，compBytes=42029，ratio=24.95，格式=deflate，逐位一致=True | 事务大小=16777216 B，带宽=306.24 GB/s | GB/s_out=306.24 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，接近平稳吞吐 · batch=64，outBytesPerBlk=4194304，compBytes=859379，ratio=4.88，格式=snappy，逐位一致=True | 事务大小=268435456 B，带宽=320.11 GB/s | GB/s_out=320.11 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测 · batch=16，outBytesPerBlk=4194304，compBytes=859379，ratio=4.88，格式=snappy，逐位一致=True | 事务大小=67108864 B，带宽=158.5 GB/s | GB/s_out=158.50 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，接近平稳吞吐 · batch=64，outBytesPerBlk=1048576，compBytes=213622，ratio=4.91，格式=snappy，逐位一致=True | 事务大小=67108864 B，带宽=307.77 GB/s | GB/s_out=307.77 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，固定开销 · 受时延限制 · batch=1，outBytesPerBlk=1048576，compBytes=192715，ratio=5.44，格式=lz4，逐位一致=True | 事务大小=1048576 B，带宽=13.08 GB/s，latency_ms=0.08019 ms | GB/s_out=13.08 GB/s output |
| cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，接近平稳吞吐 · batch=256，outBytesPerBlk=1048576，compBytes=213622，ratio=4.91，格式=snappy，逐位一致=True | 事务大小=268435456 B，带宽=312.42 GB/s | GB/s_out=312.42 GB/s output |

状态：核验。

<a id="decompression-engine-missing-fields"></a>

## decompression engine · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| cuMemBatchDecompressAsync | conflict、latency_cyc、occupancy_pct、sector_util_pct 为 null | 6 |
| cuMemBatchDecompressAsync | conflict、latency_cyc、latency_ms、occupancy_pct、sector_util_pct 为 null | 18 |
| cuMemBatchDecompressAsync | D4_shape、D9_conc、bw_gbps、conflict、latency_cyc、occupancy_pct、sector_util_pct、txn_bytes 为 null | 1 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md)
