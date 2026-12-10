# B300 访存与数据搬运

[B300 总目录](../README.md) › 访存与数据搬运（17 篇）

按访存层级快速定位：**缓存与地址转换延迟**看 `E20002`、`E20018`、`E20038`–`E20040`；**全局、shared 与原子**看 `E20017`、`E20019`、`E20020`；**异步搬运、TMA、DSMEM 与压缩载荷**看 `E20004`、`E20021`–`E20023`、`E20025`–`E20026`、`E20032`；**PCIe 与跨卡 NVLink**看 `E20005`、`E20024`。对应的模拟器参数表在 [E20105 缓存与 DRAM](../models/E20105-cache-dram-capacity-residency-and-service.md) 和 [E20106 数据搬运](../models/E20106-data-movement-issue-completion-and-visibility.md)。

| 条目或数据 | 读者问题 | 关键词或适用条件 |
| --- | --- | --- |
| [E20002 随机指针与索引链](E20002-pointer-chase-latency-by-working-set.md) | 怎样按地址宽度、工作集和计时器选择每次加载的延迟？ | 8 B 地址、clock64，4 B 索引、CUDA event |
| [E20004 LDGSTS 与 TMA 流水](E20004-ldgsts-and-tma-pipeline-bandwidth.md#ldgsts-tma) | 整核从 global 搬到 shared 时，能在同一在途预算下比较哪两路？ | 64 KiB/SM、4 stages、CUDA event。[改问单条 TMA 发起至等待完成](../scheduling/E20027-asynchronous-resource-occupancy-and-interference.md#bulk-tile-windows) |
| [E20005 双卡 NVLink](E20005-peer-transfers-and-nvlink-direction.md#peer-direction-matrix) | peer CE/SM 的 512 MiB 矩阵中，哪张卡发起读写？ | [同窗双向 aggregate、每方向 GB/s](E20005-peer-transfers-and-nvlink-direction.md#nvlink-p2p-conditions) · [两向较慢者](E20005-peer-transfers-and-nvlink-direction.md#gpu004-transfer) |
| [E20017 全局顺序读与向量跨距](E20017-global-vector-access-and-alignment.md#global-ld-conditions) | HBM 连续读、stride 改变后，缓冲区和有效载荷各有多大？ | [标量 FP32 warp 合并与 32 B sector 地址覆盖](E20017-global-vector-access-and-alignment.md#warp-sector-coverage) · [v8 自然对齐与 sector-group](E20017-global-vector-access-and-alignment.md#v8-align-conditions) |
| [E20018 缓存驻留与驱逐](E20018-cache-persistence-eviction-and-partitions.md) | 复用和容量不同，怎样读取 persisting L2 的两个峰值？ | 82,837,504 B 复用 8 次，64 MiB 复用 32 次 · [逐次提示、PTX 缓存策略与 stream 窗口](E20018-cache-persistence-eviction-and-partitions.md#l2-policy-comparisons) |
| [E20019 shared 的 bank 与向量读写](E20019-shared-memory-bank-service-and-vector-access.md) | 同一 bank 的广播、不同字冲突与宽向量怎样区分？ | 每 lane 地址，ldmatrix 依赖下一行 |
| [E20020 原子返回值与争用](E20020-atomic-contention-returned-values-and-reductions.md#atomic-contention-curve) | histogram 热点 bin 有 C 个线程争用一地址时，每秒几次原子加？ | [atomicAdd 消费旧值的延迟](E20020-atomic-contention-returned-values-and-reductions.md#atomic-return) · [RED 丢弃返回值](E20020-atomic-contention-returned-values-and-reductions.md#atomics-variants) |
| [E20021 TMA bulk 与预取](E20021-tensor-memory-accelerator-bulk-and-prefetch.md#issue-and-completion) | 改变 tile、预取距离和在途数，哪些值衡量带宽或完成？ | [单条 32/64 KiB bulk 完成](../scheduling/E20027-asynchronous-resource-occupancy-and-interference.md#bulk-tile-windows) · [同为四级流水，单 SM / 整卡](../scheduling/E20027-asynchronous-resource-occupancy-and-interference.md#bulk-four-stages) |
| [E20022 TMA gather4 与 scatter](E20022-tensor-memory-accelerator-gather-and-scatter.md#tma-gather4-conditions) | 四个离散行怎样排列，何种流水下能达到所报带宽？ | random4，grid 148，按行宽和 stages 配对 · [另一次冷 gather 与持续带宽](E20022-tensor-memory-accelerator-gather-and-scatter.md#tma-gather-scatter-variants) |
| [E20023 同 GPU 的 cluster shared / DSMEM](E20023-cluster-shared-memory-and-multicast.md#local-and-remote) | 同 cluster 的远端 CTA shared 延迟是否按两个 SM 的距离分档？ | [簇内多播的读写分母](E20023-cluster-shared-memory-and-multicast.md#multicast) · [跨 GPU peer DRAM→本 CTA SMEM](E20005-peer-transfers-and-nvlink-direction.md#nvlink-p2p-conditions) |
| [E20024 主机与设备拷贝](E20024-copy-engine-endpoints-and-startup.md) | 如何把小拷贝启动开销和单向 PCIe 稳态带宽分开？ | H2D/D2H、固定页内存，64 GB/s 理论参考 |
| [E20025 低精度载荷与 scale](E20025-packed-payload-scale-and-transfer-bytes.md) | MXFP4 的 scale 占 payload 的多少，应该算哪些字节？ | 每 32 元素一个 scale，有效字节、元素率 |
| [E20026 硬件解压](E20026-hardware-decompression-format-and-bytes.md) | 同一个 DEFLATE chunk 用压缩前后哪一边计 GB/s？ | 输入 165,920 B、输出 4,194,304 B，驱动格式 |
| [E20032 每线程 cp.async](E20032-asynchronous-per-thread-global-to-shared-copy.md#moved-bytes-and-time) · [四种冷 cp.async 的字节和计数](E20032-cold-load-counts.tsv) | 相同四级 .cg 两个带宽各用了多少字节和时间？ | 16 B/lane、8 KiB tile、LDGSTS 计数。[另一个 1 GiB 的同步/ca/cg/TMA 对照](E20032-asynchronous-per-thread-global-to-shared-copy.md#cp-async-legacy-variants) |
| [E20038 指令缓存拐点](E20038-instruction-cache-capacity-and-loop-size.md) | FFMA 循环展开到多大时每条静态指令开始变慢？ | 四累加器，16 B/指令、16–256 KiB |
| [E20039 常量地址广播](E20039-constant-cache-broadcast-and-divergent-addresses.md#constant-cache-conditions) | LDC/LDCU 与 LDG.E.CONSTANT 查同一工作集，广播与分歧的 cyc/load 各多少？ | [模拟器的 issue、return_chain / interval](../models/E20103-instruction-service-result-and-completion.md#constant-load-service) |
| [E20040 TLB 页转换](E20040-tlb-reach-page-size-and-address-translation.md) | 每页只放一个链节点时，哪个拐点与地址转换有关？ | 2 MiB 页、约 3–4 GB，页数与数据驻留 |

## 可复现实例

E20002 用 clock64 测 4 B 的 .cg 索引环。[源码](../../../../examples/memory/pointer_chase.cu) · [运行方法与输出](../../../../examples/memory/README.md)
