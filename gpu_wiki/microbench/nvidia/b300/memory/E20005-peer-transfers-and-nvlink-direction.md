# E20005 双卡 NVLink 读写方向

512 MiB 的 nvbandwidth CE read 中 GPU0 发起、GPU1 供数，即 GPU1→GPU0，测得 764.161 GB/s。peer write 的发起方是数据源。两向相加、较慢单向和 2 MiB 远端依赖链各有自己的分母。

**矩阵的行列怎样标出发起端、源、目的和对向吞吐？**

<a id="p2p"></a>

## 发起端、目标端与数据方向

**软件参数与选择条件**

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| memory system / nvlink / total bw gbps per dir | 956.25 GB/s，模型按 18 × 53.125 GB/s 推算 |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| nvlink controller | 作者以 18×53.125 推出单向 956.25 GB/s，原厂架构按 18×100 GB/s 双向标称。 CE、peer TMA 与 LD/ST 的有效载荷和并发各异，实际吞吐各归相应格。 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| GPU / nvlink controller / bw per mechanism gbps / copy engine | 775 GB/s 实测 | gpu=[gpu0, gpu1] |
| 并发大块传输与单发请求 | 多请求饱和的 copy engine/寄存器访问约 775/759 GB/s，单发 TMA 受时延影响。 | — |
| GPU / nvlink controller / bw per mechanism gbps / register level | 759.2 GB/s 实测 | GPU0 用 ld.global.cg 读 GPU1 的 2 GB 缓冲区 |
| 两卡间的 TMA 功能 | tile 搬运成功 | GPU0 与 GPU1；此项只记录能否搬运。 |
| GPU / nvlink controller / bw per mechanism gbps / tma per call gbps | 26.0 GB/s 实测 | workload=[tile 防缓存] |
| GPU / nvlink controller / bw per mechanism gbps / tma sustained gbps | 784 GB/s 实测 | 148 CTA，各有 2 个 TMA 在途，传输 4.3 GB |
| GPU / nvlink controller / encoding / copy engine | DMA 大块 P2P 可接近该测试的链路上限。 据规格推导 | — |
| GPU / nvlink controller / encoding / register-level | 此项描述由发起线程执行的细粒度 peer 访存。 据规格推导 | — |
| GPU / nvlink controller / encoding / TMA | 跨设备的张量搬运经 NVLink。 据规格推导 | — |
| GPU / nvlink controller / nccl overhead factor | 1.7 ratio 据规格推导 | — |
| GPU / nvlink controller / nvshmem overhead factor | 4.5 ratio 据规格推导 | — |
| GPU / nvlink controller / p2p available | True 实测 | gpu=[gpu0, gpu1] |
| GPU / nvlink controller / p2p copy engine bw gbps | 775 GB/s 实测 | — |
| GPU / nvlink controller / p2p small 4kb latency us | 8.3 µs 实测 | dimensions=[4KB] |
| GPU / nvlink controller / topology | GPU 之间走 NVLink，主机使用 PCIe 5。 实测 | 此项说明拓扑。实验机 device–device 约 775 GB/s、host–device 约 56 GB/s，分别走 NVLink 和 PCIe 5。 |
| GPU / nvlink controller / version | NVLink5 未确定 | — |

NVLink 5 单 GPU 双向额定 1.8 TB/s，18 链×100 GB/s。 假设两向对称才折成 900 GB/s/方向。 独立微测 模型以每链每向 53.125 GB/s 得 956.25 GB/s。 PCIe Gen6×16 额定双向 256 GB/s，HGX 八卡 NVLink 汇总 14.4 TB/s。 系统拓扑图解释标准 DGX。 gpu004 的 topo -m 退出 255，实测端点可达不提供完整交换路由。

单 GPU NVLink 1.8 TB/s 双向，PCIe Gen6 x16 双向 256 GB/s，DGX/HGX 8 GPU 的 14.4 TB/s，单向 900/128 GB/s 是对称折算 单卡 18 链、板级汇总、实验机 peer status。 标称与探测各按报告。 gpu004 topo -m exit 255，p2p n 双向 OK，完整实验机交换图未知

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| NVLink 5 | Value = 18 links × 100 GB/s = 1.8 TB/s (bidirectional) | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Memory Specifications |
| PCIe | Value = Gen 6 (architecture-analysis value，verify the deployed platform) | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Memory Specifications |
| PCIe | B300 (GB300 / sm_103) = Gen 6 (provisional) | B300 vs B200 Key Differences |
| PCIe generation | SM103 (B300 Blackwell Ultra) = Gen 6 (provisional) | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| Blackwell Ultra GPU | 每 GPU NVLink 5 共 18 链 × 100 GB/s（双向），总 1.8 TB/s 双向，PCIe Gen6 ×16 报 256 GB/s 双向。 GB/s，TB/s，链／方向 | Blackwell Ultra GPU，原厂架构互联口径，#nvlink_5_specifications，#host_connectivity，表 1 |
| Fifth-Generation NVLink，PCIe Gen6，HGX B300 | 单 GPU 标称 NVLink 1.8 TB/s、PCIe Gen6 256 GB/s，按厂商双向总值并假设两向相同，算术折合单向分别为 900 GB/s、128 GB/s。 整 HGX 的 14.4 TB/s 单列。 TB/s，GB/s，双向→对称单向 | Fifth-Generation NVLink，PCIe Gen6，HGX B300，原厂规格＋对称方向折算，#page=5，单 GPU Interconnect / 平台 Total NVLink Switch Bandwidth |
| DGX B300 | 10 RU 风冷、8 个 GPU，GPU 到 ConnectX-8 直接走 PCIe Gen6，NIC 标称 800 Gb/s，8 GPU 经第 5 代 NVLink Switch，整机总 14.4 TB/s。 RU，Gb/s，TB/s | DGX B300，原厂系统实现，#page=13，GPU tray、ConnectX-8，#page=14 Conclusion |
| DGX B300 System Topology | GPU0–3 一侧对应 CPU0，GPU4–7 对应 CPU1，图示每卡关联一个 ConnectX-8，八 GPU 各连接两颗 NVSwitch。 端口映射 | DGX B300 System Topology，原厂拓扑图，自写观察，源图（见 intro#dgx-b300-system-topology），实读图例 PCIe Gen6/5 与两色 NVLink 连接 |

Moral 的 00_ldgsts_s2_bif16 报告，NCU 2025.4.0.0。 34/34 份报告来自同一台机器；这些设备字段没有附单位。

**实机报告或工作负载**

| NCU 设备字段 | 报告值 |
| --- | --- |
| device__attribute_async_engine_count | 4.00 |
| device__attribute_dma_buf_supported | 1.00 |
| device__attribute_gpu_direct_rdma_flush_writes_options | 1.00 |
| device__attribute_gpu_direct_rdma_supported | 1.00 |
| device__attribute_gpu_direct_rdma_with_cuda_vmm_supported | 1.00 |
| device__attribute_gpu_direct_rdma_writes_ordering | 100.00 |
| device__attribute_gpu_pci_device_id | 830607582.00 |
| device__attribute_gpu_pci_ext_device_id | 12674.00 |
| device__attribute_gpu_pci_ext_downstream_link_rate | 16000.00 |
| device__attribute_gpu_pci_ext_downstream_link_width | 32.00 |
| device__attribute_gpu_pci_ext_gen | 5.00 |
| device__attribute_gpu_pci_ext_gpu_gen | 5.00 |
| device__attribute_gpu_pci_ext_gpu_link_rate | 64000.00 |
| device__attribute_gpu_pci_ext_gpu_link_width | 16.00 |
| device__attribute_gpu_pci_revision_id | 161.00 |
| device__attribute_gpu_pci_sub_system_id | 551948510.00 |
| device__attribute_host_numa_id | 数值未公开 |
| device__attribute_pci_bus_id | 数值未公开 |
| device__attribute_pci_device_id | 数值未公开 |
| device__attribute_pci_domain_id | 数值未公开 |

值与单位：5 PCIe generation。

| 属性或实验项 | 适用范围 |
| --- | --- |
| host_pcie_gen_max | NVIDIA B300 SXM6 AC，2026-10-12T22:50:21Z，driver 610.57.04，CUDA 12.9 |
| host_pcie_gen_max | NVIDIA B300 SXM6 AC，2026-11-05T23:46:50Z，driver 610.57.04，CUDA 12.9 |
| host_pcie_gen_max | NVIDIA B300 SXM6 AC，2026-11-05T23:46:52Z，driver 610.57.04，CUDA 12.9 |

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| 每 GPU NVLink 5 共 18 链 × 100 GB/s（双向），总 1.8 TB/s 双向，PCIe Gen6 ×16 报 256 GB/s 双向。 | HGX 单 GPU 的 1.8 TB/s 是芯片端口能力，单个 peer 拷贝的有效带宽由运行窗口决定。 |
| 单 GPU 标称 NVLink 1.8 TB/s、PCIe Gen6 256 GB/s，按厂商双向总值并假设两向相同，算术折合单向分别为 900 GB/s、128 GB/s。 整 HGX 的 14.4 TB/s 单列。 | 折算无 sender/receiver、工作集和拥塞保证，勿与 local TMA 138.71、remote TMA 30.24 GB/s 互代。 |
| 10 RU 风冷、8 个 GPU，GPU 到 ConnectX-8 直接走 PCIe Gen6，NIC 标称 800 Gb/s，8 GPU 经第 5 代 NVLink Switch，整机总 14.4 TB/s。 | 800 Gb/s 是适配器网络速率，不能和 GPU NVLink、host DMA 速率混用。 |
| GPU0–3 一侧对应 CPU0，GPU4–7 对应 CPU1，图示每卡关联一个 ConnectX-8，八 GPU 各连接两颗 NVSwitch。 | 仅 DGX 标准配置。 实验机 GPU 编号、NUMA、PCIe 链路协商与 peer 路由由该机运行时确定。 |
| P2P status OK/OK status | GPU0→GPU1 和回程 OK, topo -m exit 255，2×18 link status entries, 53.125 GB/s/link，状态不是复制实验的实传速率 / 完整主机拓扑未知，本部署方向由矩阵给出 |

<a id="peer-direction-matrix"></a>

## CE/SM 逐方向矩阵与独立测格的 sum

gpu004 的 nvbandwidth v0.10.0 在两张 B300 SXM6 AC 上逐格测试。双 GPU 矩阵 `[row][col]` 中行是发起 GPU、列是 peer。read 的载荷从列流向行，write 从行流向列。原输出中 8 个有效 P2P memcpy 格的文字箭头与代码实际载荷方向相反，以下按发起方和实际载荷解释。例如 read CE 的 `[0][1]` 是 GPU0 读 GPU1，GPU1→GPU0 得 **764.161 GB/s**。反方向 `[1][0]` 为 764.025 GB/s。

| 双 GPU 测试 | `[0][0]` | `[0][1]` GPU0 发起 | `[1][0]` GPU1 发起 | `[1][1]` | 单位 |
| --- | --- | ---: | ---: | --- | --- |
| `device_to_device_memcpy_read_ce` | N/A | 764.161 | 764.025 | N/A | GB/s |
| `device_to_device_memcpy_write_ce` | N/A | 774.426 | 774.426 | N/A | GB/s |
| `device_to_device_memcpy_read_sm` | N/A | 785.903 | 783.104 | N/A | GB/s |
| `device_to_device_memcpy_write_sm` | N/A | 717.147 | 717.387 | N/A | GB/s |
| `device_to_device_latency_sm` | N/A | 1614.82 | 1610.43 | N/A | ns/access |

| 主机端点测试 | `[0][0]` GPU0 发起 | `[0][1]` GPU1 发起 | 端点与单位 |
| --- | ---: | ---: | --- |
| `host_to_device_memcpy_ce` | 55.7104 | 55.7654 | CPU0→GPU，GB/s |
| `device_to_host_memcpy_ce` | 57.0513 | 57.0946 | GPU→CPU0，GB/s |
| `host_to_device_memcpy_sm` | 51.5624 | 51.5537 | CPU0→GPU，GB/s |
| `device_to_host_memcpy_sm` | 52.6193 | 52.547 | GPU→CPU0，GB/s |
| `host_device_latency_sm` | 1364 | 1293.02 | GPU 读取 host buffer，ns/access |

30 个矩阵格含 16 个有效 memcpy、4 个有效 latency 和 10 个对角 N/A。memcpy 每个请求 512 MiB，CUDA events 计时，每格单独取 7 样本中位。latency 使用 2 MiB 依赖链，对每个 target block 用 CUDA events 计时，以累计 ns 除以名义 1,000,000 次访问。这个分支没有七样本中位。原 `sum` 是逐格相加，不能推断同时双向传输的速率。`nvidia-smi topo -m` 在该机退出 255，另测两向 peer 可达，完整交换路径未知。

| 失败原因、输入与证据边界 |
| --- |
| 指定的两张卡位于同一 NUMA 节点，缺跨 NUMA 设备对，D3_fmt=raw-bytes，D6_align=256B(cudaMalloc)，D7_hint=default，D8_resid=peer-DRAM(NVLink)，D12_sparse=dense，D1_pair=peerDRAM→DRAM(cross-NUMA)，D2_instr=cudaMemcpyPeerAsync(copy-engine)，D5_pattern=contiguous，D10_dir=copy，D11_unit=copy-engine(DMA)，负对照 |

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| memory | GPU4/6 同 NUMA1、NV18。 DMA、寄存器 peer 访问及单 CTA TMA 分三路径，两向相加与单向吞吐另记。 跨 NUMA 无本次对照。 |
| gap spec | F2 设计多 GPU 单向、双向和跨 NUMA 对照，已执行实例使用 GPU4 与 GPU6。 |

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| device_to_device_memcpy_read_ce 764.161 GB/s | 行 0，列 1，访问方 GPU0，载荷/端点 GPU1 → GPU0，512 MiB memcpy request，7 copy samples, median |
| device_to_device_memcpy_read_ce 764.025 GB/s | 行 1，列 0，访问方 GPU1，载荷/端点 GPU0 → GPU1，512 MiB memcpy request，7 copy samples, median |
| device_to_device_memcpy_write_ce 774.426 GB/s | 行 0，列 1，访问方 GPU0，载荷/端点 GPU0 → GPU1，512 MiB memcpy request，7 copy samples, median |
| device_to_device_memcpy_write_ce 774.426 GB/s | 行 1，列 0，访问方 GPU1，载荷/端点 GPU1 → GPU0，512 MiB memcpy request，7 copy samples, median |
| device_to_device_memcpy_read_sm 785.903 GB/s | 行 0，列 1，访问方 GPU0，载荷/端点 GPU1 → GPU0，512 MiB memcpy request，7 copy samples, median |
| device_to_device_memcpy_read_sm 783.104 GB/s | 行 1，列 0，访问方 GPU1，载荷/端点 GPU0 → GPU1，512 MiB memcpy request，7 copy samples, median |
| device_to_device_memcpy_write_sm 717.147 GB/s | 行 0，列 1，访问方 GPU0，载荷/端点 GPU0 → GPU1，512 MiB memcpy request，7 copy samples, median |
| device_to_device_memcpy_write_sm 717.387 GB/s | 行 1，列 0，访问方 GPU1，载荷/端点 GPU1 → GPU0，512 MiB memcpy request，7 copy samples, median |
| device_to_device_latency_sm 1614.82 ns/access | 行 0，列 1，访问方 GPU0，载荷/端点 load requester GPU0, target GPU1，2 MiB fixed pointer array, 1,000,000 nominal accesses，per target block CUDA events，sum elapsed ns / 1,000,000 (no testSamples loop) |
| device_to_device_latency_sm 1610.43 ns/access | 行 1，列 0，访问方 GPU1，载荷/端点 load requester GPU1, target GPU0，2 MiB fixed pointer array, 1,000,000 nominal accesses，per target block CUDA events，sum elapsed ns / 1,000,000 (no testSamples loop) |

<a id="gpu004-transfer"></a>

## 不同测量窗的原次结果

**实机观测，统计窗口见各列**

| 对象与单位 | 10-12 22:50:21 | 11-05 23:44:00 | 11-05 23:46:50 | 11-05 23:46:52 | 测量边界 |
| --- | --- | --- | --- | --- | --- |
| g2g_gbps（GB/s） | 765.2914417806638 | 764.722839291111 | 768.5235989750997 | 768.4760746483373 | 两个各自计时方向的较慢者。 |
| g2g_forward_gbps（GB/s） | 765.2914417806638 | 765.3350353758452 | 769.2300749257238 | 769.030891112569 | GPU0→GPU1 cuMemcpyPeerAsync，dst 的 stream/event，单向 payload。 |
| g2g_reverse_gbps（GB/s） | 765.5218990293081 | 764.722839291111 | 768.5235989750997 | 768.4760746483373 | GPU1→GPU0 cuMemcpyPeerAsync，dst 的 stream/event，单向 payload。 |
| g2g_latency_us（µs） | 18.3379 | 12.803599999999998 | 11.0291 | 12.215650000000002 | 4 B GPU0→GPU1 peer copy + stream sync，wall timer，5 次预热/每轮 20 次。 |
| g2g_forward_gbps，ms，各列为最小 / 中位 / 最大 | 0.7006559848785401 / 0.7015247821807862 / 0.7020415782928466 | 0.7011040210723877 / 0.7014848232269287 / 0.7015999794006348 | 0.6976528167724609 / 0.6979328155517578 / 0.6982751846313476 | 0.6979695796966553 / 0.6981135845184326 / 0.6982992172241211 | GPU0→GPU1 cuMemcpyPeerAsync，dst 的 stream/event，单向 payload。 |
| g2g_latency_us，ms，各列为最小 / 中位 / 最大 | 0.018128250000000002 / 0.0183379 / 0.01862145 | 0.012660549999999998 / 0.012803599999999998 / 0.012943850000000002 | 0.0106966 / 0.0110291 / 0.0119936 | 0.011592149999999999 / 0.012215650000000002 / 0.01352215 | 4 B GPU0→GPU1 peer copy + stream sync，wall timer，5 次预热/每轮 20 次。 |
| g2g_reverse_gbps，ms，各列为最小 / 中位 / 最大 | 0.7007455825805664 / 0.701313591003418 / 0.701798391342163 | 0.7017471790313721 / 0.7020463943481445 / 0.7022751808166504 | 0.6982480049133301 / 0.6985743999481201 / 0.6986464023590088 | 0.6977583885192871 / 0.6986176013946533 / 0.698851203918457 | GPU1→GPU0 cuMemcpyPeerAsync，dst 的 stream/event，单向 payload。 |

<a id="on-chip-links"></a>

## on chip links

**软件参数与选择条件**

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| GPU / xbar / observability | 缺实测 | — |

<a id="nvlink-p2p-conditions"></a>

## 两卡的 peer DRAM→SMEM 与同时双向 CE 拷贝

本节 TMA 的源地址在本卡或另一 GPU 的 **DRAM**，目的均是发起 CTA 的 SMEM。两条流同时运行的 copy engine 另在两卡的 DRAM 之间拷贝。若 peer 指的是同一 GPU 上另一 CTA 的 **shared**，查[同 cluster 的 DSMEM 依赖加载与距离边界](E20023-cluster-shared-memory-and-multicast.md#local-and-remote)。

两条 stream 同时用 copy engine 搬运同样大小的载荷，aggregate 以两向字节合计除同一时间窗，per-direction 列是这个合计的一半。它是按单向字节数折合的均值，没有分别计两条流的速度。例如每向 128 MiB 是 711.38/1422.76 GB/s。逐向分开计时的 [512 MiB 矩阵的 sum](E20005-peer-transfers-and-nvlink-direction.md#peer-direction-matrix) 与 [两向取较慢者的 g2g_gbps](E20005-peer-transfers-and-nvlink-direction.md#gpu004-transfer) 各有独立分母。

共同输入：对齐=256B(cudaMalloc)，稀疏性=dense，page_gpu=GPU4↔GPU6, NUMA1 NV18。

固定条件：工况未给具体计时边界。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| cp.async.bulk.tensor.2d(TMA) · ["UTMALDG.2D"] · local DRAM → CTA SMEM，原 D8=peer-DRAM 与 D1/mode=tmalocal/peer=0 冲突，实测 · grid=1，block=128，in_flight=1，tile=128x128，tilebytes=65536，dim=2D，格式=fp32(4B)，访问模式=tile，执行单元=TMA(dedicated) | 事务大小=65536 B，带宽=138.71 GB/s | per_call_ns (ns/call) = 472.5 |
| cudaMemcpyPeerAsync(copy-engine) · peerDRAM→DRAM / peer-DRAM(NVLink) / copy(A→B) / default，实测，固定开销 · bytes=4096，dim=1D，格式=raw-bytes，访问模式=contiguous，执行单元=copy-engine(DMA) | 带宽=0.7 GB/s | — |
| cudaMemcpyPeerAsync(copy-engine) · peerDRAM→DRAM / peer-DRAM(NVLink) / copy(A→B) / default，实测，接近平稳吞吐 · bytes=134217728，dim=1D，格式=raw-bytes，访问模式=contiguous，执行单元=copy-engine(DMA) | 带宽=740.65 GB/s | — |
| cudaMemcpyPeerAsync x2 (copy-engine) · peerDRAM<→DRAM / peer-DRAM(NVLink) / bidir / default，实测 · nstreams=2，dirs=2，bytes=268435456，dim=1D，格式=raw-bytes，访问模式=contiguous，执行单元=copy-engine(DMA) | 带宽=1486.68 GB/s | GB_per_dir/s (GB/s per direction) = 743.34；GB_agg/s (GB/s bidirectional aggregate) = 1486.68 |
| ld.global.cg(__ldcg f4) · ["LDG.E.128.STRONG.GPU"] · peerDRAM→reg / peer-DRAM(NVLink) / load(peer read) / default，实测，接近平稳吞吐 · grid=592，block=256，bytes=268435456，dim=1D，vec=128-bit，格式=raw-bytes，访问模式=contiguous(streaming)，执行单元=LSU | 事务大小=128 B，带宽=726.22 GB/s | — |
| cudaMemcpyPeerAsync(copy-engine) · peerDRAM→DRAM / peer-DRAM(NVLink) / copy(A→B) / default，实测，接近平稳吞吐 · bytes=16777216，dim=1D，格式=raw-bytes，访问模式=contiguous，执行单元=copy-engine(DMA) | 带宽=578.68 GB/s | — |
| cudaMemcpyPeerAsync x2 (copy-engine) · peerDRAM<→DRAM / peer-DRAM(NVLink) / bidir / default，实测 · nstreams=2，dirs=2，bytes=1048576，dim=1D，格式=raw-bytes，访问模式=contiguous，执行单元=copy-engine(DMA) | 带宽=135.69 GB/s | GB_per_dir/s (GB/s per direction) = 67.84；GB_agg/s (GB/s bidirectional aggregate) = 135.69 |
| st.global.cg(__stcg f4) · ["STG.E","STG.E.128.STRONG.GPU"] · reg→peerDRAM / peer-DRAM(NVLink) / store(peer write) / default，实测，接近平稳吞吐 · grid=592，block=256，bytes=268435456，dim=1D，vec=128-bit，格式=raw-bytes，访问模式=contiguous(streaming)，执行单元=LSU | 事务大小=128 B，带宽=702.98 GB/s | — |
| cudaMemcpyPeerAsync(copy-engine) · peerDRAM→DRAM / peer-DRAM(NVLink) / copy(A→B) / default，实测，接近平稳吞吐 · bytes=1048576，dim=1D，格式=raw-bytes，访问模式=contiguous，执行单元=copy-engine(DMA) | 带宽=138.26 GB/s | — |
| cudaMemcpyPeerAsync x2 (copy-engine) · peerDRAM<→DRAM / peer-DRAM(NVLink) / bidir / default，实测 · nstreams=2，dirs=2，bytes=16777216，dim=1D，格式=raw-bytes，访问模式=contiguous，执行单元=copy-engine(DMA) | 带宽=903.94 GB/s | GB_per_dir/s (GB/s per direction) = 451.97；GB_agg/s (GB/s bidirectional aggregate) = 903.94 |
| st.global.cg(__stcg f4) · ["STG.E","STG.E.128.STRONG.GPU"] · reg→peerDRAM / peer-DRAM(NVLink) / store(peer write) / default，实测，接近平稳吞吐 · grid=592，block=256，bytes=134217728，dim=1D，vec=128-bit，格式=raw-bytes，访问模式=contiguous(streaming)，执行单元=LSU | 事务大小=128 B，带宽=684.45 GB/s | — |
| ld.global.cg(__ldcg f4) · ["LDG.E.128.STRONG.GPU"] · peerDRAM→reg / peer-DRAM(NVLink) / load(peer read) / default，实测，接近平稳吞吐 · grid=592，block=256，bytes=1048576，dim=1D，vec=128-bit，格式=raw-bytes，访问模式=contiguous(streaming)，执行单元=LSU | 事务大小=128 B，带宽=112.22 GB/s | — |
| st.global.cg(__stcg f4) · ["STG.E","STG.E.128.STRONG.GPU"] · reg→peerDRAM / peer-DRAM(NVLink) / store(peer write) / default，实测，接近平稳吞吐 · grid=592，block=256，bytes=16777216，dim=1D，vec=128-bit，格式=raw-bytes，访问模式=contiguous(streaming)，执行单元=LSU | 事务大小=128 B，带宽=550.14 GB/s | — |
| cudaMemcpyPeerAsync x2 (copy-engine) · peerDRAM<→DRAM / peer-DRAM(NVLink) / bidir / default，实测 · nstreams=2，dirs=2，bytes=134217728，dim=1D，格式=raw-bytes，访问模式=contiguous，执行单元=copy-engine(DMA) | 带宽=1422.76 GB/s | GB_per_dir/s (GB/s per direction) = 711.38；GB_agg/s (GB/s bidirectional aggregate) = 1422.76 |
| cudaMemcpyPeerAsync x2 (copy-engine) · peerDRAM<→DRAM / peer-DRAM(NVLink) / bidir / default，实测 · nstreams=2，dirs=2，bytes=65536，dim=1D，格式=raw-bytes，访问模式=contiguous，执行单元=copy-engine(DMA) | 带宽=9.97 GB/s | GB_per_dir/s (GB/s per direction) = 4.98；GB_agg/s (GB/s bidirectional aggregate) = 9.97 |
| cp.async.bulk.tensor.2d(TMA) · ["UTMALDG.2D"] · peerDRAM→SMEM / peer-DRAM(NVLink) / load / default，实测，单请求在途 · 受时延限制 · grid=1，block=128，in_flight=1，tile=128x128，tilebytes=65536，dim=2D，格式=fp32(4B)，访问模式=tile，执行单元=TMA(dedicated) | 事务大小=65536 B，带宽=30.24 GB/s | per_call_ns (ns/call) = 2167.5 |
| cudaMemcpyPeerAsync(copy-engine) · peerDRAM→DRAM / peer-DRAM(NVLink) / copy(A→B) / default，实测，接近平稳吞吐 · bytes=268435456，dim=1D，格式=raw-bytes，访问模式=contiguous，执行单元=copy-engine(DMA) | 带宽=760.73 GB/s | — |
| ld.global.cg(__ldcg f4) · ["LDG.E.128.STRONG.GPU"] · peerDRAM→reg / peer-DRAM(NVLink) / load(peer read) / default，实测，接近平稳吞吐 · grid=592，block=256，bytes=16777216，dim=1D，vec=128-bit，格式=raw-bytes，访问模式=contiguous(streaming)，执行单元=LSU | 事务大小=128 B，带宽=538.28 GB/s | — |
| cudaMemcpyPeerAsync(copy-engine) · peerDRAM→DRAM / peer-DRAM(NVLink) / copy(A→B) / default，实测，固定开销 · bytes=65536，dim=1D，格式=raw-bytes，访问模式=contiguous，执行单元=copy-engine(DMA) | 带宽=10.56 GB/s | — |
| cudaMemcpyPeerAsync(copy-engine) · peerDRAM→DRAM(cross-NUMA) / peer-DRAM(NVLink) / copy / default，阻塞或无有效目标数，未取得跨 NUMA 设备 · 受阻，cudaMemcpyPeerAsync(copy-engine), peerDRAM→DRAM(cross-NUMA), axes={}，nvbandwidth separate tool/run/paths, memcpy 512 MiB request / latency fixed 2 MiB · memcpy or latency by endpoint, direction, method · 格式=raw-bytes，访问模式=contiguous，执行单元=copy-engine(DMA) | 仅有执行状态或计数，未给该性能量 | — |
| ld.global.cg(__ldcg f4) · ["LDG.E.128.STRONG.GPU"] · peerDRAM→reg / peer-DRAM(NVLink) / load(peer read) / default，实测，接近平稳吞吐 · grid=592，block=256，bytes=134217728，dim=1D，vec=128-bit，格式=raw-bytes，访问模式=contiguous(streaming)，执行单元=LSU | 事务大小=128 B，带宽=697.77 GB/s | — |
| st.global.cg(__stcg f4) · ["STG.E","STG.E.128.STRONG.GPU"] · reg→peerDRAM / peer-DRAM(NVLink) / store(peer write) / default，实测，接近平稳吞吐 · grid=592，block=256，bytes=1048576，dim=1D，vec=128-bit，格式=raw-bytes，访问模式=contiguous(streaming)，执行单元=LSU | 事务大小=128 B，带宽=134.3 GB/s | — |

<a id="nvlink-p2p-missing-fields"></a>

## nvlink p2p · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| cp.async.bulk.tensor.2d(TMA)、ld.global.cg(__ldcg f4)、st.global.cg(__stcg f4) | conflict、latency_cyc、occupancy_pct、sector_util_pct 为 null | 10 |
| cudaMemcpyPeerAsync(copy-engine)、cudaMemcpyPeerAsync x2 (copy-engine) | conflict、latency_cyc、occupancy_pct、sector_util_pct、txn_bytes 为 null | 11 |
| cudaMemcpyPeerAsync(copy-engine) | bw_gbps、conflict、latency_cyc、occupancy_pct、sector_util_pct、txn_bytes 为 null | 1 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [启动几何、共享内存与可驻留块数](../../../../programming/cuda-cpp/E50012-occupancy-and-launch-geometry.md#copy) · [cluster 本地、远端 shared 与多播](E20023-cluster-shared-memory-and-multicast.md#local-and-remote)
