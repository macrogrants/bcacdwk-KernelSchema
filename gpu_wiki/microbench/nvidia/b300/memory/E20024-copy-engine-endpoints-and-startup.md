# E20024 拷贝引擎的端点与启动开销

一组 B300 的 H2D、D2H 分别为 55.8、57.4 GB/s，该 PCIe 5.0 ×16 路径的理论参考约为 64 GB/s，传输缓冲区大小未列。64 B、1 KB 的固定页内存小传输另有 10.33 µs 固定开销。对启动开销取时间截距，对稳态取大载荷的字节/时间。

**如何从 H2D、D2H、D2D 时间区分固定开销与稳态？**

<a id="endpoint-startup"></a>

## 拷贝端点、稳态带宽与启动开销

**软件参数与选择条件**

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| GPU / pcie / bw gbps per dir | 57 实测 |
| GPU / pcie / gen | 5 实测 |
| GPU / pcie / lanes | 16 实测 |
| GPU / pcie / note | 该项以 copy engine 的 H2D/D2H 拷贝作为主机 PCIe 路径的间接测量，具体速率须取相同缓冲类型和传输方向。 未确定 |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| copy engine | DMA 路径承担 host/device 和 peer 拷贝。 技术说明约 775 GB/s 属特定 P2P 拷贝，选行还需核 CE/SM、方向和载荷。 |

**实机观测，统计窗口见各列**

| 对象与单位 | 10-12 22:50:21 | 11-05 23:44:00 | 11-05 23:46:50 | 11-05 23:46:52 | 测量边界 |
| --- | --- | --- | --- | --- | --- |
| host_copy_gbps（GB/s） | 42.77159786055376 | 75.40448089667795 | 131.9043629025426 | 243.0746731987526 | 主机多线程复制，按读写之和，不代表 GPU 流量。 |
| h2d_gbps（GB/s） | 55.66764767332372 | 55.697940158641835 | 57.71819678611602 | 57.71598127011545 | 主机 pinned buffer 与 GPU0，CUDA-event，单向 payload |
| d2h_gbps（GB/s） | 57.392987472628555 | 57.0426788323657 | 57.365574642336334 | 57.395356152137516 | 主机 pinned buffer 与 GPU0，CUDA-event，单向 payload |
| h2d_latency_us（µs） | 13.3049 | 10.94195 | 9.7126 | 9.3881 | 主机 pinned buffer 与 GPU0，短拷贝和同步的 host wall timer |
| d2h_latency_us（µs） | 14.864199999999999 | 12.840499999999999 | 11.8966 | 11.99565 | 主机 pinned buffer 与 GPU0，短拷贝和同步的 host wall timer |
| d2h_gbps，ms，各列为最小 / 中位 / 最大 | 9.354051208496093 / 9.354294586181641 / 9.354579162597656 | 9.408985900878907 / 9.41174087524414 / 9.413006591796876 | 9.356011199951173 / 9.3587646484375 / 9.361540985107421 | 9.353652954101562 / 9.35390853881836 / 9.3583740234375 | 主机 pinned buffer 与 GPU0，CUDA-event，单向 payload |
| d2h_latency_us，ms，各列为最小 / 中位 / 最大 | 0.014691550000000001 / 0.0148642 / 0.015206 | 0.0127828 / 0.0128405 / 0.01302805 | 0.0113416 / 0.0118966 / 0.013569149999999999 | 0.011940599999999999 / 0.01199565 / 0.013763649999999999 | 主机 pinned buffer 与 GPU0，短拷贝和同步的 host wall timer |
| h2d_gbps，ms，各列为最小 / 中位 / 最大 | 9.643750762939453 / 9.644217681884765 / 9.646060943603516 | 9.637200164794923 / 9.63897247314453 / 9.639788818359374 | 9.299606323242188 / 9.301588439941407 / 9.307273864746094 | 9.301026916503906 / 9.30194549560547 / 9.303422546386718 | 主机 pinned buffer 与 GPU0，CUDA-event，单向 payload |
| h2d_latency_us，ms，各列为最小 / 中位 / 最大 | 0.012696300000000002 / 0.0133049 / 0.01361455 | 0.01078845 / 0.01094195 / 0.011876300000000001 | 0.0096671 / 0.0097126 / 0.0099946 | 0.0093206 / 0.0093881 / 0.0097431 | 主机 pinned buffer 与 GPU0，短拷贝和同步的 host wall timer |
| host_copy_gbps，ms，各列为最小 / 中位 / 最大 | 24.598361599999997 / 25.1040849 / 25.3465846 | 13.437953400000001 / 14.2397615 / 15.072443099999997 | 7.1240407 / 8.140305600000001 / 8.657452000000001 | 4.3023179 / 4.4173332 / 4.6849029 | 主机多线程复制，按读写之和，不代表 GPU 流量。 |

拷贝方向以请求方和端点为准。 HBM 控制器、L2 分区、TLB、NVLink 与跨栏模型分别给出实例返回的数值、推导或缺项。

同一实例的 H2D 与 D2H 分别为 55.8、57.4 GB/s，其中约 64 GB/s 是 PCIe 5.0 ×16 单向理论参考。 固定页内存拷贝的 64B、1KB 小载荷另有 10.33 µs 开销。

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| GPU / copy engine / d2d bandwidth gbps | 3286 GB/s 实测 | — |
| GPU / copy engine / d2h bandwidth gbps | 57.4 GB/s 实测 | — |
| GPU / copy engine / h2d bandwidth gbps | 55.8 GB/s 实测 | PCIe 5.0 ×16，理论参考约 64 GB/s |
| GPU / copy engine / host interconnect | PCIe5 x16 实测 | 作者以 H2D/D2H 约 56 GB/s 辨别本机 PCIe 连接，另以约 450 GB/s 的 Grace C2C 链路作对照 |
| GPU / copy engine / tau memcpy h2d pinned us | 10.33 µs 实测 | dimensions=[64B, 1KB] |
| GPU / copy engine / tau memcpy us | 2.93 µs 实测 | dimensions=[1MB] |

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| host_to_device_memcpy_ce 55.7104 GB/s | 行 0，列 0，访问方 GPU0，载荷/端点 CPU0 → GPU0，512 MiB memcpy request，7 copy samples, median |
| host_to_device_memcpy_ce 55.7654 GB/s | 行 0，列 1，访问方 GPU1，载荷/端点 CPU0 → GPU1，512 MiB memcpy request，7 copy samples, median |
| device_to_host_memcpy_ce 57.0513 GB/s | 行 0，列 0，访问方 GPU0，载荷/端点 GPU0 → CPU0，512 MiB memcpy request，7 copy samples, median |
| device_to_host_memcpy_ce 57.0946 GB/s | 行 0，列 1，访问方 GPU1，载荷/端点 GPU1 → CPU0，512 MiB memcpy request，7 copy samples, median |
| host_to_device_memcpy_sm 51.5624 GB/s | 行 0，列 0，访问方 GPU0，载荷/端点 CPU0 → GPU0，512 MiB memcpy request，7 copy samples, median |
| host_to_device_memcpy_sm 51.5537 GB/s | 行 0，列 1，访问方 GPU1，载荷/端点 CPU0 → GPU1，512 MiB memcpy request，7 copy samples, median |
| device_to_host_memcpy_sm 52.6193 GB/s | 行 0，列 0，访问方 GPU0，载荷/端点 GPU0 → CPU0，512 MiB memcpy request，7 copy samples, median |
| device_to_host_memcpy_sm 52.547 GB/s | 行 0，列 1，访问方 GPU1，载荷/端点 GPU1 → CPU0，512 MiB memcpy request，7 copy samples, median |
| host_device_latency_sm 1364 ns/access | 行 0，列 0，访问方 GPU0，载荷/端点 load requester GPU0, target host buffer，2 MiB fixed pointer array, 1,000,000 nominal accesses，per target block CUDA events，sum elapsed ns / 1,000,000 (no testSamples loop) |
| host_device_latency_sm 1293.02 ns/access | 行 0，列 1，访问方 GPU1，载荷/端点 load requester GPU1, target host buffer，2 MiB fixed pointer array, 1,000,000 nominal accesses，per target block CUDA events，sum elapsed ns / 1,000,000 (no testSamples loop) |

<a id="copy-engine-conditions"></a>

## copy engine · 测量与输入条件

区分 CE 与 SM 发起拷贝、host 与 device 端点、pinned 与 pageable、单向与双向载荷。

共同输入：格式=bytes，访问模式=contiguous，对齐=page，执行单元=copy-engine/DMA，稀疏性=dense，page_gpu=GPU3。

固定条件：工况未给具体计时边界，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| cudaMemcpyAsync · DRAM→DRAM / DMA / d2d / default · nstreams=1，bytes=1048576，host_mem=pinned | 事务大小 (B) = 1048576；带宽 (GB/s) = 85.56 | — |
| cudaMemcpyAsync · DRAM→Host / DMA / d2h / default，接近平稳吞吐 · nstreams=1，bytes=8388608，host_mem=pinned | 事务大小 (B) = 8388608；带宽 (GB/s) = 52.86 | — |
| cudaMemcpyAsync · DRAM→Host / DMA / d2h / default，接近平稳吞吐 · nstreams=1，bytes=1073741824，host_mem=pinned | 事务大小 (B) = 1073741824；带宽 (GB/s) = 56.85 | — |
| cudaMemcpyAsync · Host→DRAM / DMA / h2d / default，接近平稳吞吐 · nstreams=1，bytes=8388608，host_mem=pinned | 事务大小 (B) = 8388608；带宽 (GB/s) = 50.29 | — |
| cudaMemcpyAsync · DRAM→Host / DMA / d2h / default，固定开销 · nstreams=1，bytes=65536，host_mem=pageable | 事务大小 (B) = 65536；带宽 (GB/s) = 2.26；固定开销 (µs) = 28.96 | — |
| cudaMemcpyAsync · DRAM→DRAM / DMA / d2d / default，接近平稳吞吐 · nstreams=4，bytes=268435456，host_mem=pinned | 事务大小 (B) = 268435456；带宽 (GB/s) = 2876.75 | — |
| cudaMemcpyAsync · DRAM→DRAM / DMA / d2d / default，接近平稳吞吐 · nstreams=1，bytes=67108864，host_mem=pinned | 事务大小 (B) = 67108864；带宽 (GB/s) = 1991.6 | — |
| cudaMemcpyAsync · DRAM→Host / DMA / d2h / default，接近平稳吞吐 · nstreams=1，bytes=8388608，host_mem=pageable | 事务大小 (B) = 8388608；带宽 (GB/s) = 11.86 | — |
| cudaMemcpyAsync · DRAM→Host / DMA / d2h / default · nstreams=1，bytes=1048576，host_mem=pinned | 事务大小 (B) = 1048576；带宽 (GB/s) = 33.4 | — |
| cudaMemcpyAsync · DRAM→Host / DMA / d2h / default，接近平稳吞吐 · nstreams=1，bytes=67108864，host_mem=pinned | 事务大小 (B) = 67108864；带宽 (GB/s) = 56.73 | — |
| cudaMemcpyAsync · DRAM→DRAM / DMA / d2d / default，固定开销 · nstreams=1，bytes=65536，host_mem=pinned | 事务大小 (B) = 65536；带宽 (GB/s) = 5.75；固定开销 (µs) = 11.392 | — |
| cudaMemcpyAsync · Host→DRAM / DMA / h2d / default，接近平稳吞吐 · nstreams=1，bytes=67108864，host_mem=pageable | 事务大小 (B) = 67108864；带宽 (GB/s) = 12.94 | — |
| cudaMemcpyAsync · Host→DRAM / DMA / h2d / default，固定开销 · nstreams=1，bytes=4096，host_mem=pageable | 事务大小 (B) = 4096；带宽 (GB/s) = 0.39；固定开销 (µs) = 10.4 | — |
| cudaMemcpyAsync · DRAM→DRAM / DMA / d2d / default，接近平稳吞吐 · nstreams=2，bytes=268435456，host_mem=pinned | 事务大小 (B) = 268435456；带宽 (GB/s) = 2908.67 | — |
| cudaMemcpyAsync · Host→DRAM / DMA / h2d / default，固定开销 · nstreams=1，bytes=65536，host_mem=pinned | 事务大小 (B) = 65536；带宽 (GB/s) = 4.79；固定开销 (µs) = 13.696 | — |
| cudaMemcpyAsync · DRAM→Host / DMA / d2h / default，接近平稳吞吐 · nstreams=1，bytes=1073741824，host_mem=pageable | 事务大小 (B) = 1073741824；带宽 (GB/s) = 10.38 | — |
| cudaMemcpyAsync · Host→DRAM / DMA / h2d / default，接近平稳吞吐 · nstreams=1，bytes=268435456，host_mem=pinned | 事务大小 (B) = 268435456；带宽 (GB/s) = 55.66 | — |
| cudaMemcpyAsync · Host→DRAM / DMA / h2d / default，接近平稳吞吐 · nstreams=1，bytes=268435456，host_mem=pinned | 事务大小 (B) = 268435456；带宽 (GB/s) = 55.62 | — |
| cudaMemcpyAsync · Host→DRAM / DMA / h2d / default · nstreams=1，bytes=1048576，host_mem=pageable | 事务大小 (B) = 1048576；带宽 (GB/s) = 11.14 | — |
| cudaMemcpyAsync · DRAM→Host / DMA / d2h / default，接近平稳吞吐 · nstreams=1，bytes=268435456，host_mem=pinned | 事务大小 (B) = 268435456；带宽 (GB/s) = 57.19 | — |
| cudaMemcpyAsync · Host→DRAM / DMA / h2d / default，接近平稳吞吐 · nstreams=1，bytes=1073741824，host_mem=pinned | 事务大小 (B) = 1073741824；带宽 (GB/s) = 55.45 | — |
| cudaMemcpyAsync · DRAM→DRAM / DMA / d2d / default，固定开销 · nstreams=1，bytes=4096，host_mem=pinned | 事务大小 (B) = 4096；带宽 (GB/s) = 0.35；固定开销 (µs) = 11.68 | — |
| cudaMemcpyAsync · DRAM→DRAM / DMA / d2d / default，接近平稳吞吐 · nstreams=1，bytes=268435456，host_mem=pinned | 事务大小 (B) = 268435456；带宽 (GB/s) = 2918.79 | — |
| cudaMemcpyAsync · DRAM→Host / DMA / d2h / default，接近平稳吞吐 · nstreams=1，bytes=268435456，host_mem=pageable | 事务大小 (B) = 268435456；带宽 (GB/s) = 10.96 | — |
| cudaMemcpyAsync · DRAM→DRAM / DMA / d2d / default，接近平稳吞吐 · nstreams=1，bytes=8388608，host_mem=pinned | 事务大小 (B) = 8388608；带宽 (GB/s) = 625.64 | — |
| cudaMemcpyAsync · Host→DRAM / DMA / h2d / default，接近平稳吞吐 · nstreams=1，bytes=67108864，host_mem=pinned | 事务大小 (B) = 67108864；带宽 (GB/s) = 55.2 | — |
| cudaMemcpyAsync · Host→DRAM / DMA / h2d / default，接近平稳吞吐 · nstreams=4，bytes=268435456，host_mem=pinned | 事务大小 (B) = 268435456；带宽 (GB/s) = 55.41 | — |
| cudaMemcpyAsync · DRAM→DRAM / DMA / d2d / default，接近平稳吞吐 · nstreams=1，bytes=268435456，host_mem=pinned | 事务大小 (B) = 268435456；带宽 (GB/s) = 2898.62 | — |
| cudaMemcpyAsync · Host→DRAM / DMA / h2d / default，固定开销 · nstreams=1，bytes=4096，host_mem=pinned | 事务大小 (B) = 4096；带宽 (GB/s) = 0.41；固定开销 (µs) = 10.08 | — |
| cudaMemcpyAsync · DRAM→Host / DMA / d2h / default，接近平稳吞吐 · nstreams=1，bytes=67108864，host_mem=pageable | 事务大小 (B) = 67108864；带宽 (GB/s) = 11.11 | — |
| cudaMemcpyAsync · DRAM→Host / DMA / d2h / default，固定开销 · nstreams=1，bytes=4096，host_mem=pageable | 事务大小 (B) = 4096；带宽 (GB/s) = 0.23；固定开销 (µs) = 18.048 | — |
| cudaMemcpyAsync · DRAM→Host / DMA / d2h / default，固定开销 · nstreams=1，bytes=65536，host_mem=pinned | 事务大小 (B) = 65536；带宽 (GB/s) = 4.62；固定开销 (µs) = 14.176 | — |
| cudaMemcpyAsync · Host→DRAM / DMA / h2d / default，固定开销 · nstreams=1，bytes=65536，host_mem=pageable | 事务大小 (B) = 65536；带宽 (GB/s) = 3.01；固定开销 (µs) = 21.792 | — |
| cudaMemcpyAsync · DRAM→Host / DMA / d2h / default · nstreams=1，bytes=1048576，host_mem=pageable | 事务大小 (B) = 1048576；带宽 (GB/s) = 9.14 | — |
| cudaMemcpyAsync · Host→DRAM / DMA / h2d / default，接近平稳吞吐 · nstreams=1，bytes=8388608，host_mem=pageable | 事务大小 (B) = 8388608；带宽 (GB/s) = 12.51 | — |
| cudaMemcpyAsync · Host→DRAM / DMA / h2d / default · nstreams=1，bytes=1048576，host_mem=pinned | 事务大小 (B) = 1048576；带宽 (GB/s) = 33.61 | — |
| cudaMemcpyAsync · Host→DRAM / DMA / h2d / default，接近平稳吞吐 · nstreams=1，bytes=1073741824，host_mem=pageable | 事务大小 (B) = 1073741824；带宽 (GB/s) = 11.16 | — |
| cudaMemcpyAsync · DRAM→Host / DMA / d2h / default，固定开销 · nstreams=1，bytes=4096，host_mem=pinned | 事务大小 (B) = 4096；带宽 (GB/s) = 0.31；固定开销 (µs) = 13.056 | — |
| cudaMemcpyAsync · DRAM→DRAM / DMA / d2d / default，接近平稳吞吐 · nstreams=1，bytes=1073741824，host_mem=pinned | 事务大小 (B) = 1073741824；带宽 (GB/s) = 3193.53 | — |
| cudaMemcpyAsync · Host→DRAM / DMA / h2d / default，接近平稳吞吐 · nstreams=1，bytes=268435456，host_mem=pageable | 事务大小 (B) = 268435456；带宽 (GB/s) = 12.56 | — |
| cudaMemcpyAsync · Host→DRAM / DMA / h2d / default，接近平稳吞吐 · nstreams=2，bytes=268435456，host_mem=pinned | 事务大小 (B) = 268435456；带宽 (GB/s) = 55.58 | — |

<a id="copy-engine-missing-fields"></a>

## copy engine · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| cudaMemcpyAsync | conflict、fixed_us、latency_cyc、occupancy_pct、sector_util_pct 为 null | 25 |
| cudaMemcpyAsync | conflict、latency_cyc、occupancy_pct、sector_util_pct 为 null | 16 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md)
