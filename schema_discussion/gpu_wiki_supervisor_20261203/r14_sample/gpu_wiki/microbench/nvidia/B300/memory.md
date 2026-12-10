# B300 的访问延迟、拷贝吞吐与双卡方向

单线程查表时，每个地址依赖上一条 load 的返回值，先看[指针链](#pointer-chase)。一次要把整片数据搬入 shared memory 时，先看[流水拷贝](#ldgsts-tma)的工作集、并发和在途字节。ATH 读数面向原授权读者，Moral、CycleScope 和 gpu004 各有独立公开原件。访问远端显存再核[哪块 GPU 发请求、数据往哪走](#p2p)。[卡页容量与额定带宽](../../../hardware/nvidia/B300_hardware_datasheet.md#memory) · [目录](../../../README.md)

<a id="pointer-chase"></a>

## 一次依赖 load 多久？

ATH 的 B300 探针让一个线程遍历随机、覆盖整个工作集的 `void**` 单环。每个自然对齐的槽含一个 8 B 指针，下一跳用这一跳的地址值，默认 cache policy；`clock64` 计 SM 时钟，多次重复取最小。下表的命中层级沿用作者对工作集的分类。gpu004 单独测了一条 32 位索引环，其 CUDA event 以壁钟计时。

| 工作集 | cycles（每 load） | ns（每 load） | 命中层级 / 地址表示 | 原卡、步数、逐行出处 |
|---|---:|---:|---|---|
| 32 KiB | 48.30 | — | L1 / 64-bit 指针 | ATH B300，16,384 步。读 `get c:latency/0427abf3`。 |
| 64 MiB | 293.30 | — | L2 / 64-bit 指针 | ATH B300，16,384 步。读 `get c:latency/0e365d67`。 |
| 256 MiB | 664.89 | — | DRAM / 64-bit 指针 | ATH B300，33,554,432 步。读 `get c:latency/0ee2ba97`。 |
| 1 GiB | — | **346.230** | 大工作集 HBM 指针链 / 32-bit 索引 | gpu004 的 B300 SXM6 AC，2026-10-12 22:50:21 UTC；1,000,000 步。读 `hbm_latency_ns` 与 `samples_ms.hbm_latency_ns`。[主快照][nap] |

gpu004 用 Sattolo 洗牌构造单环，从 0 出发，预热 3 次，每轮用 event 测 3 次 kernel 的单次平均，7 轮取中位。主快照的中位数是 346.230021 ms/次 kernel，每次做 1,000,000 个 load，折为 346.230021 ns/load。该快照驱动 610.57.04、CUDA 12.9。三次复采均使用各自快照的 `measured` 字段，无法从另一台机器的标称 GHz 得到相应的 cycles/load。[建环、计时与换算 L1353–1395][napcode]

| gpu004 同型号复采（UTC） | 原结果（ns/load） | 原 JSON 路径 |
|---|---:|---|
| 2026-11-05 23:44:00 | 352.010 | [measured.hbm_latency_ns、七次原样本][rep1] |
| 2026-11-05 23:46:50 | 350.454 | [measured.hbm_latency_ns、七次原样本][rep2] |
| 2026-11-05 23:46:52 | 357.994 | [measured.hbm_latency_ns、七次原样本][rep3] |

CycleScope 的另一份 B300 r2 作者摘要登记 L1/L2/DRAM 为 **38.47/320.7/894.4 cyc/load**。L2 是 experimental，DRAM 的 spread 为 6.2%，超过协议 5% 门槛。复核时要同时看三处：协议预设 4 KiB / 2 MiB / 1 GiB、1,024 hops；固定 runner 传 `--samples 32 --warmup 4`；该版探针实际走 L1 8 KiB、L2 2 MiB，各 128 hops，DRAM 2 GiB、64 hops，另 scrub 512 MiB。发布树缺对应 r2 原跑 JSONL，因此这三个摘要值只能按作者原报的层级引用，精确工作集、运行版本与 near/far 分组仍不可配对。[作者注册行 L1122–1131][cyreg] · [协议][cyproto] · [runner L30–32][cyrun] · [L1/L2 源码 L424–450][cysrc] · [DRAM 源码 L238–298][cydram]

<a id="ldgsts-tma"></a>

## 同样四级流水，LDGSTS 与 TMA 要比较哪些量？

下面都从 global 搬到 shared。ATH 以一个 tile 为 8 KiB 选择两行，源日志给出各自 `moved` 字节和整次 `ms`。Moral 以同一组在途字节数选择两条路径，记录的是整个 kernel 的逻辑载荷除以 CUDA-event 时长。两套实验都能回答各自路径在该配置下搬得多快。[Moral 的字节定义与工作集][work]

| 访问模式 | 形状、模式、并发与工作量 | 实测（GB/s，十进制） | 原记录 |
|---|---|---:|---|
| ATH `cp.async.cg.shared.global` | 冷 DRAM、连续；每线程 16 B、2 chunks、16 B 对齐，L1 bypass。592 CTA × 256 threads，4 stages，64 tiles/CTA | **6,181.85** | `get c:cp_async/25652efd`，`provenance.clean_raw` 给 310,378,496 B / 0.05021 ms（印值已舍入）。 |
| ATH `cp.async.bulk.tensor.2d.tile` | 冷 DRAM；64×64 个 2 B 元素、128 B 对齐，连续 2D box。592 × 256，4 stages，221 tiles/CTA | **6,319.43** | `get c:tma_bulk/b042b10b`，同字段 1,071,775,744 B / 0.16960 ms。 |
| Moral LDGSTS / 单播 2D TMA | 148 SM 的 B300 SXM6 AC，148 CTA × 128 threads，目标工作集 512 MiB、32 passes，4 stages、**64 KiB 在途/SM** | **7,024.05 / 6,961.02** | `analysis/memory_paths.csv` 行 12、13，`mean_gbps`；三批各 30 个样本，先各取中位，再平均。[原始研究包][moral] |
| Moral LDGSTS / 单播 2D TMA | 同一原机、同 64 KiB 在途/SM，改为 8 stages | **6,698.81 / 4,801.07** | 同表行 18、19，统计相同。TMA 每个 box 的载荷随 stage 分配改变。[原始研究包][moral] · [作者测法][work] |

以 Moral 的 4 stages TMA 为例，三个 campaign 的中位为 6,953.327489、6,965.338509、6,964.392601 GB/s，平均为 6,961.019533 GB/s。要估真实总线流量，在该研究独立的 NCU 捕获中选定报告指纹与 launch，再以 `(dram__bytes_read.sum + dram__bytes_write.sum) / gpu__time_duration.sum` 计算，byte/ns 数值等于十进制 GB/s。不同 stage 的 event 样本和 NCU 捕获各有自己的工作与时长。[同 launch 原计数与复算](../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#traffic-window) · [HGX 额定分母](../../../hardware/nvidia/B300_hardware_datasheet.md#memory)

<a id="copy-group-metrics"></a>

<details>
<summary>18 个拷贝配置的载荷、整核 event 时长和逻辑 GB/s</summary>

每个 method/stages/在途量各有 3×30 个样本。每列独立取每批中位后平均；GB/s 按原样本的 `effective_gbps` 分组，等于样本的有用字节除以同次 event 时长，汇总见 `analysis/memory_paths.csv`（行 2–19 的 `mean_gbps`）。有用字节和 ms 两列为本页分别据 `useful_bytes` 与 `kernel_time_ms` 复算。[作者数据包][moral]

| 方法 | stages | 在途 KiB/SM | 逻辑载荷（B） | 整核 event（ms） | 实测（GB/s） |
|---|---:|---:|---:|---:|---:|
| <a id="ldgsts-2-16"></a>ldgsts | 2 | 16 | 17,226,006,528 | 5.518459 | 3,121.525 |
| <a id="tma-2-16"></a>tma | 2 | 16 | 17,226,006,528 | 5.679712 | 3,032.902 |
| <a id="ldgsts-2-32"></a>ldgsts | 2 | 32 | 17,226,006,528 | 3.339573 | 5,158.146 |
| <a id="tma-2-32"></a>tma | 2 | 32 | 17,226,006,528 | 3.416677 | 5,041.742 |
| <a id="ldgsts-2-64"></a>ldgsts | 2 | 64 | 17,226,006,528 | 2.478133 | 6,951.204 |
| <a id="tma-2-64"></a>tma | 2 | 64 | 17,226,006,528 | 2.477061 | 6,954.211 |
| <a id="ldgsts-4-16"></a>ldgsts | 4 | 16 | 17,226,006,528 | 5.341301 | 3,225.058 |
| <a id="tma-4-16"></a>tma | 4 | 16 | 17,226,006,528 | 7.196437 | 2,393.686 |
| <a id="ldgsts-4-32"></a>ldgsts | 4 | 32 | 17,226,006,528 | 3.363061 | 5,122.121 |
| <a id="tma-4-32"></a>tma | 4 | 32 | 17,226,006,528 | 3.688411 | 4,670.307 |
| <a id="ldgsts-4-64"></a>ldgsts | 4 | 64 | 17,226,006,528 | 2.452432 | 7,024.053 |
| <a id="tma-4-64"></a>tma | 4 | 64 | 17,226,006,528 | 2.474640 | 6,961.020 |
| <a id="ldgsts-8-16"></a>ldgsts | 8 | 16 | 17,226,006,528 | 8.608672 | 2,001.007 |
| <a id="tma-8-16"></a>tma | 8 | 16 | 17,226,006,528 | 14.333707 | 1,201.783 |
| <a id="ldgsts-8-32"></a>ldgsts | 8 | 32 | 17,226,006,528 | 4.687307 | 3,675.033 |
| <a id="tma-8-32"></a>tma | 8 | 32 | 17,226,006,528 | 7.177269 | 2,400.078 |
| <a id="ldgsts-8-64"></a>ldgsts | 8 | 64 | 17,226,006,528 | 2.571504 | 6,698.806 |
| <a id="tma-8-64"></a>tma | 8 | 64 | 17,226,006,528 | 3.587952 | 4,801.070 |

</details>

<a id="p2p"></a>

## 双卡矩阵中，谁读谁？

gpu004 的两块 B300 SXM6 AC 运行 nvbandwidth v0.10.0。在 device-to-device copy 测试中，行表示发起的 GPU，列表示 peer。**GPU0 发起 read[0][1] 就是 GPU1→GPU0 的数据**。以下三条 CE（copy engine）使用 512 MiB memcpy 请求，CUDA events，分别跑 7 样本取中位；两方向逐格测试。[原运行参数][nvrun] · [v0.10.0 的 read/write 实现][nvimpl] · [两个 GPU 的拓扑探测][topo]

| 操作 / 行列 | 发起者与载荷 | 原结果 | 固定 JSON 位置 |
|---|---|---:|---|
| CE read [0][1] | GPU0 发起，GPU1 → GPU0 | **764.161 GB/s** | [testcases/4/bandwidth_matrix/0/1，L77][matrixread] |
| CE read [1][0] | GPU1 发起，GPU0 → GPU1 | **764.025 GB/s** | [testcases/4/bandwidth_matrix/1/0，L80][matrixread] |
| CE write [0][1] | GPU0 发起，GPU0 → GPU1 | **774.426 GB/s** | [testcases/5/bandwidth_matrix/0/1，L94][matrixwrite] |
| latency SM [0][1] | GPU0 逐地址访问 GPU1，读取请求依赖前一个结果 | **1,614.82 ns/access** | [testcases/9/bandwidth_matrix/0/1，L158][matrixlat]。本分支固定 2 MiB，对每个 target block 用 event，累计时长除以名义 1,000,000 次访问，未使用 7 样本中位。[计数代码][nvlat] |

原矩阵的 `sum` 是分开测得的各格相加。`nvidia-smi topo -m` 在该原机返回 255；探测另报两向 peer 可达。把这些行与单卡 1.8 TB/s 双向标称联系起来时，需保留实际方向、路由与时窗。[卡页互联参数](../../../hardware/nvidia/B300_hardware_datasheet.md#interconnect)

<a id="local-peer-tma"></a>

若代码是由 CTA 发起 TMA，ATH 另有一对可比路径：同为 1 CTA × 128 threads、64 KiB（128×128）tile、1 个在途、200 tiles。本地 DRAM→本 CTA SMEM 为 **138.71 GB/s、472.5 ns/call**；从 peer 读为 **30.24 GB/s、2,167.5 ns/call**。本地源行 D8 写成 peer，但同一行的 D1、`mode=tmalocal`、`peer=0` 均标本地。回查 `get c:nvlink_p2p/105a39bd`（本地）、`get c:nvlink_p2p/a7903131`（peer）。这两个数的并发和发起端都与 CE 矩阵不同。

<a id="tma-issue"></a>

### 附表 · TMA 的发起与完成

ATH 对 4 KiB **二维 tensor** load 给 **44.8 cyc/条**的发起占用。另一 **1 KiB linear bulk** 试验扫 R=2…16，65.5 cyc 为斜率，319.8 cyc 为截距。旧来源对尾部的等待位置有两种描述，缺原探针中两个 clock 与最后一次 wait 的位置。分别回查 `get q:arch/issue_cost.tma_load.default.issue_occupancy_cyc`、`get q:arch/issue_cost.bulk_load.default.issue_occupancy_cyc`、`get q:arch/issue_cost.bulk_load.default.fixed_overhead_cyc`。

<a id="multicast"></a>

CycleScope 的 4 KiB **linear** 热 L2 探针进一步区分了发起斜率与本地完成。单目的以 U≥1 扫量拟合服务间隔 **68.93 cyc/op**；校正计时开销后，用单发相对空发得到的完成差为 **422.65 cycles**，作者标 experimental。多播 dc=2/4 的服务间隔 **67.02 cyc/op**（experimental），完成差 **419.83 cycles** 只等 rank 0 自己的 barrier。其他 CTA 的确认另记。若问题在最后一个 peer 何时可读，需其对应时间戳。若问题在节省多少 HBM 流量，还要同一运行的实际 DRAM 字节。[发布测量登记 L1462 起][tmaforms] · [rank 0 的三个取时点与各 CTA 的等待][multicode]

### 附表 · 怎么回到原行

ATH 数据为原授权受众选读。在 `4b36474c3b9525e96d13427d5a241792c306bb60` 指定检出执行下列命令即可替换为任一表内键。cell 的 `claim` 含 `D4_shape,D5_pattern,D8_resid,D9_conc`、每次测得的字段，以及源日志残存的计时条件。

```bash
ath() { bash "$HOME/athanor/b300kb/tools/query.sh" "$@"; }
ath get c:latency/0427abf3
ath get c:tma_bulk/b042b10b
```

Antonio Moral 的固定发布包内共同前缀为 `runs/study-20261021T202311Z/`。各 campaign 的原始样本在 `campaign-{1,2,3}/raw/memory_paths.csv`。取 `method=tma,stages=4,bytes_in_flight_per_sm=65536` 的 30 个 `sample_index`，按该组 `effective_gbps` 列取中位。原始 CSV 的在途量按 byte，汇总表的 `bytes_in_flight_kib` 按 KiB。原汇总在 `analysis/memory_paths.csv` 行 13，三批依次列出。[研究包][moral] · [作者聚合代码][aggregate]

[nap]: https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/b300.measured.json
[napcode]: https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/crates/napkin-bench/src/cuda.rs#L1353-L1395
[rep1]: https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/repeats/b300/2026-11-05T234400Z-ta-01M6Q1BPGET0ETMDBH4WR5Q56R.json
[rep2]: https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/repeats/b300/2026-11-05T234650Z-ta-01M6Q1HEMPAX3R3FWZM43NG4KR.json
[rep3]: https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/repeats/b300/2026-11-05T234652Z-ta-01M6Q1HFDMYN52R84H4Y878ARR.json
[cyreg]: https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/sources.json#L1122-L1131
[cyproto]: https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/tools/microbench/memlat/protocol.json
[cyrun]: https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/tools/microbench/memlat/run_ncu.sh#L30-L32
[cysrc]: https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/tools/microbench/memlat/probe/stage27_memlat_memory.cu#L424-L450
[cydram]: https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/tools/microbench/memlat/probe/stage27_memlat_memory.cu#L238-L298
[moral]: https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz
[work]: https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/docs/methodology.md#validation-and-work
[aggregate]: https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/analysis/analyze.py
[nvrun]: https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/nvbandwidth/b300x2/run.json
[nvimpl]: https://github.com/NVIDIA/nvbandwidth/blob/82fc4e8c6afa0babb8687793678f615b3b8d793e/testcases.cpp#L309-L374
[topo]: https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/nvbandwidth/b300x2/topo.txt
[matrixread]: https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/nvbandwidth/b300x2/nvbandwidth.json#L69-L85
[matrixwrite]: https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/nvbandwidth/b300x2/nvbandwidth.json#L89-L100
[matrixlat]: https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/nvbandwidth/b300x2/nvbandwidth.json#L150-L164
[nvlat]: https://github.com/NVIDIA/nvbandwidth/blob/82fc4e8c6afa0babb8687793678f615b3b8d793e/kernels.cu#L317-L347
[tmaforms]: https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/sources.json#L1462-L1472
[multicode]: https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/tools/microbench/tma_forms/probe/tma_forms.cu#L279-L337
