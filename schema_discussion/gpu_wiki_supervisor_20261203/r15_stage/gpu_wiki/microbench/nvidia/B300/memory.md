# B300 的访问延迟、拷贝吞吐与双卡方向

单线程查表时，每个地址依赖上一条 load 的返回值，先看[指针链](#pointer-chase)。一次要把整片数据搬入 shared memory 时，先看[流水拷贝](#ldgsts-tma)的工作集、并发和在途字节。ATH 读数面向原授权读者，Moral、CycleScope 和 gpu004 各有独立公开原件。访问远端显存再核[哪块 GPU 发请求、数据往哪走](#p2p)。[卡页容量与额定带宽](../../../hardware/nvidia/B300_hardware_datasheet.md#memory) · [目录](../../../README.md)

<a id="pointer-chase"></a>

[查看此题的其他工况与出处](#details-pointer-chase)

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

[查看此题的其他工况与出处](#details-ldgsts-tma)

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

[查看此题的其他工况与出处](#details-p2p)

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

[查看此题的其他工况与出处](#details-local-peer-tma)

若代码是由 CTA 发起 TMA，ATH 另有一对可比路径：同为 1 CTA × 128 threads、64 KiB（128×128）tile、1 个在途、200 tiles。本地 DRAM→本 CTA SMEM 为 **138.71 GB/s、472.5 ns/call**；从 peer 读为 **30.24 GB/s、2,167.5 ns/call**。本地源行 D8 写成 peer，但同一行的 D1、`mode=tmalocal`、`peer=0` 均标本地。回查 `get c:nvlink_p2p/105a39bd`（本地）、`get c:nvlink_p2p/a7903131`（peer）。这两个数的并发和发起端都与 CE 矩阵不同。

<a id="tma-issue"></a>

[查看此题的其他工况与出处](#details-tma-issue)

### 附表 · TMA 的发起与完成

ATH 对 4 KiB **二维 tensor** load 给 **44.8 cyc/条**的发起占用。另一 **1 KiB linear bulk** 试验扫 R=2…16，65.5 cyc 为斜率，319.8 cyc 为截距。旧来源对尾部的等待位置有两种描述，缺原探针中两个 clock 与最后一次 wait 的位置。分别回查 `get q:arch/issue_cost.tma_load.default.issue_occupancy_cyc`、`get q:arch/issue_cost.bulk_load.default.issue_occupancy_cyc`、`get q:arch/issue_cost.bulk_load.default.fixed_overhead_cyc`。

<a id="multicast"></a>

[查看此题的其他工况与出处](#details-multicast)

CycleScope 的 4 KiB **linear** 热 L2 探针进一步区分了发起斜率与本地完成。单目的以 U≥1 扫量拟合服务间隔 **68.93 cyc/op**；校正计时开销后，用单发相对空发得到的完成差为 **422.65 cycles**，作者标 experimental。多播 dc=2/4 的服务间隔 **67.02 cyc/op**（experimental），完成差 **419.83 cycles** 只等 rank 0 自己的 barrier。其他 CTA 的确认另记。若问题在最后一个 peer 何时可读，需其对应时间戳。若问题在节省多少 HBM 流量，还要同一运行的实际 DRAM 字节。[发布测量登记 L1462 起][tmaforms] · [rank 0 的三个取时点与各 CTA 的等待][multicode]

### 附表 · 怎么回到原行

ATH 数据为原授权受众选读。在 `4b36474c3b9525e96d13427d5a241792c306bb60` 指定检出执行下列命令即可替换为任一表内键。cell 的 `claim` 含 `D4_shape,D5_pattern,D8_resid,D9_conc`、每次测得的字段，以及源日志残存的计时条件。

```bash
ath() { bash "${ATHANOR_ROOT:?请设为获准的 athanor 工作树}/b300kb/tools/query.sh" "$@"; }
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

## 按原拼法查指令

| 指令或特定变体 | 作者 SASS | 原返回的字段与单位 | 工况与回证 |
|---|---|---|---|
| <a id="atom-global-add-f32"></a>`atom.global.add.f32` | ATOMG.E.ADD.STRONG.GPU | 判词 latency=298-720 [cyc] | [原测窗口与静态条件](opcode-atomics.md#v-5571bff12eaf) |
| <a id="atom-global-add-f64"></a>`atom.global.add.f64` | REDG.E.ADD.F64.RN | 判词 correctness=native [verdict] | [原测窗口与静态条件](opcode-atomics.md#v-225216243763) |
| <a id="atom-global-warp-aggregate"></a>`atom.global-warp-aggregate` | 作者未给 | speedup=14 x [x] | [原测窗口与静态条件](opcode-atomics.md#v-b712d8ceae1f) |
| <a id="atom-shared-add-f32"></a>`atom.shared.add.f32` | ATOMS.CAST.SPIN | 判词 note=cas-spin [verdict] | [原测窗口与静态条件](opcode-atomics.md#v-3253f12947fe) |
| <a id="cp-async"></a>`cp.async` | 作者未给 | bandwidth-deep=6953 GB/s [GB/s] | [原测窗口与静态条件](opcode-cp-async-legacy.md#v-80e4e691e028) · [异步 global→shared](probe-cp-async.md#missing-cef34eef45cf) |
| <a id="cp-async-bulk-linear"></a>`cp.async.bulk-linear` | 作者未给 | bandwidth=3966 GB/s [GB/s] | [原测窗口与静态条件](opcode-tma-gather-scatter.md#v-523487f519ab) |
| <a id="cp-async-bulk-prefetch-tensor-2d"></a>`cp.async.bulk.prefetch.tensor.2d` | 作者未给 | latency-hit=795 cyc [cyc] | [原测窗口与静态条件](opcode-cp-async-bulk-tensor.md#v-08421a01b2e9) |
| <a id="cp-async-bulk-tensor-2d"></a>`cp.async.bulk.tensor.2d` | 作者未给 | bandwidth=6350 GB/s [GB/s] &#124; 判词 latency=1100-1550 [cyc] | [原测窗口与静态条件](opcode-cp-async-bulk-tensor.md#v-a2fef8428b06) |
| <a id="cp-async-bulk-tensor-multicast-cluster"></a>`cp.async.bulk.tensor.multicast::cluster` | 作者未给 | dram-saving=1 x [x] &#124; 判词 correctness=pass [判词] | [原测窗口与静态条件](opcode-cp-async-bulk-tensor.md#v-299c57bcc3b8) |
| <a id="cp-async-bulk-tensor-tile-gather4"></a>`cp.async.bulk.tensor.tile::gather4` | 作者未给 | latency=2375 cyc [cyc] &#124; bandwidth=1967 GB/s [GB/s] | [原测窗口与静态条件](opcode-tma-gather-scatter.md#v-490112e63738) |
| <a id="cp-async-bulk-tensor-vs-cp-async"></a>`cp.async.bulk.tensor-vs-cp.async` | 作者未给 | sm-inst=6.8 x-fewer [x-fewer] | [原测窗口与静态条件](opcode-cp-async-bulk-tensor.md#v-15c596f8c01d) |
| <a id="cp-async-ca-shared-global"></a>`cp.async.ca.shared.global` | 作者未给 | l1-hit=96.88 percent [percent] | [原测窗口与静态条件](opcode-cp-async-legacy.md#v-8da4498d38b4) |
| <a id="cp-async-cg-shared-global"></a>`cp.async.cg.shared.global` | 作者未给 | bandwidth=5744 GB/s [GB/s] | [原测窗口与静态条件](opcode-cp-async-legacy.md#v-a59b91901bba) |
| <a id="cp-async-vs-tma"></a>`cp.async-vs-tma` | 作者未给 | small-tile=1.4 x [x] | [原测窗口与静态条件](opcode-cp-async-legacy.md#v-6f57a3b22fda) |
| <a id="cp-reduce-async-bulk-add"></a>`cp.reduce.async.bulk.add` | 作者未给 | 判词 atomicity=pass [verdict] | [原测窗口与静态条件](opcode-tma-gather-scatter.md#v-86b03145b403) |
| <a id="cp-reduce-async-bulk-add-f32"></a>`cp.reduce.async.bulk.add.f32` | 作者未给 | bandwidth=4515 GB/s [GB/s] | [原测窗口与静态条件](opcode-tma-gather-scatter.md#v-21ec79c70380) |
| <a id="createpolicy-fractional-l2-evict-last"></a>`createpolicy.fractional.L2::evict_last` | 作者未给 | speedup=2.32 x [x] | [原测窗口与静态条件](opcode-cache-control.md#v-6d342099ff50) |
| <a id="discard-global-l2"></a>`discard.global.L2` | 作者未给 | 判词 note=net-negative [verdict] | [原测窗口与静态条件](opcode-cache-control.md#v-0c2bd622afd3) |
| <a id="ld-global"></a>`ld.global` | 作者未给 | latency-L1=38 cyc/load [cyc/load] &#124; latency-L2=296 cyc/load [cyc/load] &#124; latency-DRAM=670 cyc/load [cyc/load] &#124; latency-L1hit=206 cyc [cyc] | [原测窗口与静态条件](opcode-vectorized-ldst.md#v-30cc34178603) |
| <a id="ld-global-gather"></a>`ld.global-gather` | 作者未给 | bandwidth=1625 GB/s [GB/s] | [原测窗口与静态条件](opcode-vectorized-ldst.md#v-91ecd3b13a91) |
| <a id="ld-global-l1-evict-last"></a>`ld.global.L1::evict_last` | 作者未给 | l1-promote=45.3 percent [percent] | [原测窗口与静态条件](opcode-cache-control.md#v-eecfaebb2e60) |
| <a id="ld-global-nc"></a>`ld.global.nc` | 作者未给 | bandwidth=955 GB/s [GB/s] | [原测窗口与静态条件](opcode-vectorized-ldst.md#v-93bb25d4e743) |
| <a id="ld-global-v1-b32"></a>`ld.global.v1.b32` | 作者未给 | bandwidth=4001 GB/s [GB/s] | [原测窗口与静态条件](opcode-vectorized-ldst.md#v-1553e622477f) |
| <a id="ld-global-v2-b64"></a>`ld.global.v2.b64` | 作者未给 | bandwidth=5682 GB/s [GB/s] | [原测窗口与静态条件](opcode-vectorized-ldst.md#v-52e113b81fc8) |
| <a id="ld-global-v4-b32"></a>`ld.global.v4.b32` | 作者未给 | bandwidth=5909 GB/s [GB/s] &#124; alignment=16 byte [byte] | [原测窗口与静态条件](opcode-vectorized-ldst.md#v-44d2c14638d4) |
| <a id="ld-global-v4-rowgather"></a>`ld.global.v4-rowgather` | 作者未给 | bandwidth=6174 GB/s [GB/s] | [原测窗口与静态条件](opcode-vectorized-ldst.md#v-38d1bfa0548e) |
| <a id="ld-global-v8-b32"></a>`ld.global.v8.b32` | 作者未给 | bandwidth=6450 GB/s [GB/s] &#124; alignment=32 byte [byte] | [原测窗口与静态条件](opcode-vectorized-ldst.md#v-21dd60c8f6dc) |
| <a id="prefetch-global-l2"></a>`prefetch.global.L2` | 作者未给 | speedup=2.56 x [x] | [原测窗口与静态条件](opcode-cache-control.md#v-57e355c7212c) |
| <a id="red-global-add-bf16x2"></a>`red.global.add.bf16x2` | REDG.E.ADD.BF16x2.RN | throughput=2 x-elem-vs-f32 [x-elem-vs-f32] | [原测窗口与静态条件](opcode-atomics.md#v-fcd5cb5d16a6) |
| <a id="red-global-add-f16x2"></a>`red.global.add.f16x2` | REDG.E.ADD.F16x2.RN | throughput=2 x-elem-vs-f32 [x-elem-vs-f32] | [原测窗口与静态条件](opcode-atomics.md#v-9014a1063a59) |
| <a id="red-global-add-f32"></a>`red.global.add.f32` | REDG.E.ADD.F32.FTZ.RN | throughput=1048 Gatom/s [Gatom/s] &#124; contention=1595 x-slower [x-slower] &#124; scope-effect=1 x [x] | [原测窗口与静态条件](opcode-atomics.md#v-587683da4637) |
| <a id="st-global"></a>`st.global` | 作者未给 | bandwidth=2335 GB/s [GB/s] | [原测窗口与静态条件](opcode-vectorized-ldst.md#v-0c5cd7ce7fb2) |
| <a id="tcgen05-cp"></a>`tcgen05.cp` | 作者未给 | 判词 completion-latency=142-144 [cyc] | [原测窗口与静态条件](opcode-tcgen05-cp.md#v-f48bb9185865) · [SMEM 到 TMEM 的搬运的方法与判读](probe-methods-memory.md#v-1d37c49dea85) · [SMEM 到 TMEM 的搬运](probe-tcgen05-cp.md#missing-954ee06829ec) |
| <a id="tcgen05-cp-128x256b"></a>`tcgen05.cp.128x256b` | 作者未给 | bandwidth=18.5 TB/s [TB/s] &#124; latency=142 cyc [cyc] &#124; effective-bw=59.8 B/cyc [B/cyc] | [原测窗口与静态条件](opcode-tcgen05-cp.md#v-5bdb7db88293) |
| <a id="tcgen05-cp-32x128b-warpx4"></a>`tcgen05.cp.32x128b.warpx4` | 作者未给 | bandwidth-saving=4 x [x] | [原测窗口与静态条件](opcode-tcgen05-cp.md#v-417e1482cabe) |
| <a id="tcgen05-ld-16x256b-x32"></a>`tcgen05.ld.16x256b.x32` | 作者未给 | latency=293 cyc [cyc] | [原测窗口与静态条件](opcode-tcgen05-ld.md#v-e7e29ac3ee9c) |
| <a id="tcgen05-ld-32x32b"></a>`tcgen05.ld.32x32b` | 作者未给 | bandwidth=1.8 TB/s/SM [TB/s/SM] | [原测窗口与静态条件](opcode-tcgen05-ld.md#v-cfa299787800) |
| <a id="tcgen05-ld-32x32b-x128"></a>`tcgen05.ld.32x32b.x128` | 作者未给 | latency=101 cyc [cyc] | [原测窗口与静态条件](opcode-tcgen05-ld.md#v-16b4a90014d7) |
| <a id="tcgen05-ld-32x32b-x8"></a>`tcgen05.ld.32x32b.x8` | 作者未给 | throughput=4.7 cyc/load [cyc/load] | [原测窗口与静态条件](opcode-tcgen05-ld.md#v-a9d1bd2e4b90) |
| <a id="tcgen05-mma-ashift"></a>`tcgen05.mma.ashift` | 作者未给 | 判词 semantics=read-then-shift [verdict] | [原测窗口与静态条件](opcode-tcgen05-shift.md#v-7ff42486f510) |
| <a id="tcgen05-shift-down"></a>`tcgen05.shift.down` | 作者未给 | latency=145 cyc [cyc] &#124; 判词 semantics=1-row-down [verdict] | [原测窗口与静态条件](opcode-tcgen05-shift.md#v-ed48e6d57c90) |
| <a id="tcgen05-st-32x32b"></a>`tcgen05.st.32x32b` | 作者未给 | latency=15 cyc [cyc] | [原测窗口与静态条件](opcode-tcgen05-st.md#v-4411b33bddf7) |
| <a id="tcgen05-st-32x32b-x8"></a>`tcgen05.st.32x32b.x8` | 作者未给 | throughput=4 cyc/st [cyc/st] | [原测窗口与静态条件](opcode-tcgen05-st.md#v-96809bbe0fb8) |


<a id="arch-res"></a>

### arch res



<details>
<summary>ATH 原授权实例与模型（31 组）</summary>

适用范围：ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="ath-285b030f7c27"></a>arch_res.BANDWIDTH.DRAM /value | 未给单标量 B/s | `get q:code/arch_res.BANDWIDTH.DRAM` |
| <a id="ath-c74763ad5fbf"></a>arch_res.BANDWIDTH.DRAM_read /value | 未给单标量 B/s | `get q:code/arch_res.BANDWIDTH.DRAM_read` |
| <a id="ath-eee601777540"></a>arch_res.BANDWIDTH.DSMEM /value | 未给单标量 B/s | `get q:code/arch_res.BANDWIDTH.DSMEM` |
| <a id="ath-7e81b56b36ff"></a>arch_res.BANDWIDTH.rates.bandwidth.l2.peak_at_16mb /value | 29.4 TB/s | `get q:code/arch_res.BANDWIDTH.rates%2Ebandwidth%2El2%2Epeak_at_16mb` |
| <a id="ath-e5ed20c9e117"></a>arch_res.BANDWIDTH.rates.bandwidth.smem2tmem /value | 18.5 TB/s | `get q:code/arch_res.BANDWIDTH.rates%2Ebandwidth%2Esmem2tmem` |
| <a id="ath-5b7142278b07"></a>arch_res.BANDWIDTH.rates.bandwidth.smem_read /value | 128.0 B/cyc/SM | `get q:code/arch_res.BANDWIDTH.rates%2Ebandwidth%2Esmem_read` |
| <a id="ath-47796b05568e"></a>arch_res.BANDWIDTH.rates.bandwidth.smem_write /value | 111.0 B/cyc/SM | `get q:code/arch_res.BANDWIDTH.rates%2Ebandwidth%2Esmem_write` |
| <a id="ath-d024e806aaae"></a>arch_res.CAPACITY.L2_bytes /value | 未给单标量 B | `get q:code/arch_res.CAPACITY.L2_bytes` |
| <a id="ath-1cbf69f423a1"></a>arch_res.CAPACITY.REG_32b /value | 未给单标量 reg32 | `get q:code/arch_res.CAPACITY.REG_32b` |
| <a id="ath-5787bbb06d05"></a>arch_res.CAPACITY.SMEM_bytes /value | 未给单标量 B | `get q:code/arch_res.CAPACITY.SMEM_bytes` |
| <a id="ath-5128f9fde7b5"></a>arch_res.CAPACITY.TMEM_cols /value | 未给单标量 col | `get q:code/arch_res.CAPACITY.TMEM_cols` |
| <a id="ath-1ef2771c4f77"></a>arch_res.CAPACITY.max_blocks /value | 未给单标量 block | `get q:code/arch_res.CAPACITY.max_blocks` |
| <a id="ath-363a627f34f5"></a>arch_res.CAPACITY.max_warps /value | 未给单标量 warp | `get q:code/arch_res.CAPACITY.max_warps` |
| <a id="ath-0d231636ed9d"></a>arch_res.LATENCY_CYC.DRAM /value | 未给单标量 cyc | `get q:code/arch_res.LATENCY_CYC.DRAM` |
| <a id="ath-10c4307e29f3"></a>arch_res.LATENCY_CYC.L1 /value | 未给单标量 cyc | `get q:code/arch_res.LATENCY_CYC.L1` |
| <a id="ath-5e2f7e06965d"></a>arch_res.LATENCY_CYC.L2 /value | 未给单标量 cyc | `get q:code/arch_res.LATENCY_CYC.L2` |
| <a id="ath-1f261a67cbd4"></a>arch_res.LATENCY_CYC.MMA_N128 /value | 未给单标量 cyc | `get q:code/arch_res.LATENCY_CYC.MMA_N128` |
| <a id="ath-3d40cb59631f"></a>arch_res.LATENCY_CYC.TMA_full /value | 未给单标量 cyc | `get q:code/arch_res.LATENCY_CYC.TMA_full` |
| <a id="ath-7417beb27356"></a>arch_res.LATENCY_CYC.issue_cost.mbar_arrive.default.issue_occupancy_cyc /value | 24 cyc | `get q:code/arch_res.LATENCY_CYC.issue_cost%2Embar_arrive%2Edefault%2Eissue_occupancy_cyc` |
| <a id="ath-ea2f6b1ff453"></a>arch_res.LATENCY_CYC.issue_cost.mbar_wait.default.completion_latency_cyc /value | 487 cyc | `get q:code/arch_res.LATENCY_CYC.issue_cost%2Embar_wait%2Edefault%2Ecompletion_latency_cyc` |
| <a id="ath-77990e74f9d9"></a>arch_res.LATENCY_CYC.issue_cost.mbar_wait.default.issue_occupancy_cyc /value | 50 cyc | `get q:code/arch_res.LATENCY_CYC.issue_cost%2Embar_wait%2Edefault%2Eissue_occupancy_cyc` |
| <a id="ath-08e5cf27bddc"></a>arch_res.LATENCY_CYC.mbarrier /value | 未给单标量 cyc | `get q:code/arch_res.LATENCY_CYC.mbarrier` |
| <a id="ath-19c81a8bffb1"></a>arch_res.LATENCY_CYC.rates.misc_rulings.cluster_barrier_cyc /value | 356.46 cyc | `get q:code/arch_res.LATENCY_CYC.rates%2Emisc_rulings%2Ecluster_barrier_cyc` |
| <a id="ath-521b1b414a2b"></a>arch_res.LOAD_PATTERNS.rates.load_patterns.items.cp_async_bulk_tensor /value | 6673.6 GB/s | `get q:code/arch_res.LOAD_PATTERNS.rates%2Eload_patterns%2Eitems%2Ecp_async_bulk_tensor` |
| <a id="ath-fd66273c2295"></a>arch_res.LOAD_PATTERNS.rates.load_patterns.items.cp_async_cg /value | 6181.9 GB/s | `get q:code/arch_res.LOAD_PATTERNS.rates%2Eload_patterns%2Eitems%2Ecp_async_cg` |
| <a id="ath-069f51393bac"></a>arch_res.LOAD_PATTERNS.rates.load_patterns.items.ld_global_gather_random /value | 1069.8 GB/s | `get q:code/arch_res.LOAD_PATTERNS.rates%2Eload_patterns%2Eitems%2Eld_global_gather_random` |
| <a id="ath-7234166994e9"></a>arch_res.LOAD_PATTERNS.rates.load_patterns.items.ld_global_v4_128b /value | 6154.5 GB/s | `get q:code/arch_res.LOAD_PATTERNS.rates%2Eload_patterns%2Eitems%2Eld_global_v4_128b` |
| <a id="ath-0a5dc521dfcd"></a>arch_res.LOAD_PATTERNS.rates.load_patterns.items.ld_global_v4_rowgather /value | 5687.2 GB/s | `get q:code/arch_res.LOAD_PATTERNS.rates%2Eload_patterns%2Eitems%2Eld_global_v4_rowgather` |
| <a id="ath-017da46e3e56"></a>arch_res.LOAD_PATTERNS.rates.load_patterns.items.ld_global_v8_256b /value | 6756.8 GB/s | `get q:code/arch_res.LOAD_PATTERNS.rates%2Eload_patterns%2Eitems%2Eld_global_v8_256b` |
| <a id="ath-0369f65e8506"></a>arch_res.LOAD_PATTERNS.rates.load_patterns.items.st_global_scalar /value | 2335.0 GB/s | `get q:code/arch_res.LOAD_PATTERNS.rates%2Eload_patterns%2Eitems%2Est_global_scalar` |
| <a id="ath-9de267ceeb6b"></a>arch_res.LOAD_PATTERNS.rates.load_patterns.items.st_global_vec /value | 6216.0 GB/s | `get q:code/arch_res.LOAD_PATTERNS.rates%2Eload_patterns%2Eitems%2Est_global_vec` |

</details>


[arch_res 的参数与测量口径](arithmetic-parameters.md#v-1e430789797e)


<a id="atomic-atom-global-add-f32-atomg"></a>

### atomic atom global add f32 atomg


[原子读改写与归约](probe-atomic.md#missing-88e8a61d4967)


<a id="atomic-atom-shared-add-f32-atoms-cast-spin"></a>

### atomic atom shared add f32 atoms cast spin


[原子读改写与归约](probe-atomic.md#missing-88e8a61d4967)


<a id="atomic-cp-reduce-async-bulk-add-f32-ublkred-g-s-add-f32-rn"></a>

### atomic cp reduce async bulk add f32 ublkred g s add f32 rn


[原子读改写与归约](probe-atomic.md#missing-b9cfbdbc8e1e)


<a id="atomic-red-global-add-bf16x2-atom-e-add-bf16"></a>

### atomic red global add bf16x2 atom e add bf16


[原子读改写与归约](probe-atomic.md#missing-88e8a61d4967)


<a id="atomic-red-global-add-f16x2-atom-e-add-f16"></a>

### atomic red global add f16x2 atom e add f16


[原子读改写与归约](probe-atomic.md#missing-88e8a61d4967)


<a id="atomic-red-global-add-f32-redg"></a>

### atomic red global add f32 redg


[原子读改写与归约](probe-atomic.md#missing-88e8a61d4967)


<a id="atomics"></a>

### 如何读 atomics


[atomics 的探针判断](opcode-atomics.md#v-00b4853dd856) · [atomics的方法与判读](probe-methods-memory.md#v-20d1695dbb0a)


<a id="bandwidth-model"></a>

### bandwidth model


[如何从原卡条件推导峰值、占用率和 stage 数](derived-quantities.md#flop-byte-1c2ebbfff15c)


<a id="cache-control"></a>

### cache control


[缓存驻留与驱逐 的探针判断](opcode-cache-control.md#v-63fd69add422) · [缓存驻留与驱逐的方法与判读](probe-methods-memory.md#v-33711bb8d520)


<a id="cache-policy"></a>

### cache policy


[缓存驻留与驱逐](probe-cache-control.md#missing-064edb571df7)


<a id="cluster-bulk"></a>

### cluster bulk


[cluster bulk 与多目的](probe-cluster-bulk.md#missing-160d471a5606)


<a id="constant-cache"></a>

### constant cache


[常量缓存与广播](probe-constant-cache.md#missing-2674df0576e1)


<a id="copy-engine"></a>

### copy engine


[拷贝引擎与端点](probe-copy-engine.md#missing-275d5c50abcd)


<a id="cp-async-bulk-tensor"></a>

### cp async bulk tensor


[cp async bulk tensor 的探针判断](opcode-cp-async-bulk-tensor.md#v-2b0f0d432ee2) · [cp async bulk tensor的方法与判读](probe-methods-memory.md#v-1ee72b8eb08c)


<a id="cp-async-legacy"></a>

### cp async legacy


[cp async legacy 的探针判断](opcode-cp-async-legacy.md#v-0607220fd68e) · [cp async legacy的方法与判读](probe-methods-memory.md#v-19e2a5a6f66e)


<a id="cross-ref"></a>

### cross ref


[memory的方法与判读](probe-methods-memory.md#v-0e7c9397ac45)


<a id="cross-references-cp-async-bulk-tensor-2d-utmaldg"></a>

### cross references cp async bulk tensor 2d utmaldg


[标量与张量吞吐](probe-compute-matrix.md#missing-46b34e171309)


<a id="cross-references-cp-async-cg-shared-global-ldgsts-e-128-bypass"></a>

### cross references cp async cg shared global ldgsts e 128 bypass


[标量与张量吞吐](probe-compute-matrix.md#missing-46b34e171309)


<a id="cross-references-cp-reduce-async-bulk-add-f32-ublkred"></a>

### cross references cp reduce async bulk add f32 ublkred


[标量与张量吞吐](probe-compute-matrix.md#missing-46b34e171309)


<a id="cross-references-dadd-dfma"></a>

### cross references dadd dfma


[标量与张量吞吐](probe-compute-matrix.md#missing-b296bbc33e42)


<a id="cross-references-ffma"></a>

### cross references ffma


[标量与张量吞吐](probe-compute-matrix.md#missing-b296bbc33e42)


<a id="cross-references-imad"></a>

### cross references imad


[标量与张量吞吐](probe-compute-matrix.md#missing-b296bbc33e42)


<a id="cross-references-ld-global-l1-hit"></a>

### cross references ld global l1 hit


[标量与张量吞吐](probe-compute-matrix.md#missing-49c6817bd899)


<a id="cross-references-ld-global-v4-ldg-e-128"></a>

### cross references ld global v4 ldg e 128


[ld.global.v4(LDG.E.128)L2-&gt;reg &#124; L2 &#124; load；源格未单列计时窗；综合矩阵，重引 global_](probe-compute-matrix.md#v-1f07a20728f1)


<a id="cross-references-ld-global-v8-ldg-e-128-x2"></a>

### cross references ld global v8 ldg e 128 x2


[ld.global.v8(LDG.E.128 x2)DRAM-&gt;reg &#124; DRAM &#124; load；源格未单列计时窗；综合矩阵，重引](probe-compute-matrix.md#v-5c496f6a31b7)


<a id="cross-references-ld-shared-b32-lds"></a>

### cross references ld shared b32 lds


[标量与张量吞吐](probe-compute-matrix.md#missing-49c6817bd899)


<a id="cross-references-ld-shared-cluster"></a>

### cross references ld shared cluster


[标量与张量吞吐](probe-compute-matrix.md#missing-49c6817bd899)


<a id="cross-references-ldmatrix-ldsm-16-m88"></a>

### cross references ldmatrix ldsm 16 m88


[标量与张量吞吐](probe-compute-matrix.md#missing-b296bbc33e42)


<a id="cross-references-mufu-sin"></a>

### cross references mufu sin


[标量与张量吞吐](probe-compute-matrix.md#missing-b296bbc33e42)


<a id="cross-references-red-global-add-f32-redg"></a>

### cross references red global add f32 redg


[标量与张量吞吐](probe-compute-matrix.md#missing-46b34e171309)


<a id="cross-references-st-global-v4-stg-e-128"></a>

### cross references st global v4 stg e 128


[标量与张量吞吐](probe-compute-matrix.md#missing-46b34e171309)


<a id="cross-references-tcgen05-cp-128x256b-utccp-t-s-128"></a>

### cross references tcgen05 cp 128x256b utccp t s 128


[tcgen05.cp.128x256b(UTCCP.T.S.128)SMEM-&gt;TMEM &#124; SMEM &#124; load；源格未单列计时窗](probe-compute-matrix.md#v-6115e5768659)


<a id="cross-references-tcgen05-ld-32x32b-ldtm-xn"></a>

### cross references tcgen05 ld 32x32b ldtm xn


[标量与张量吞吐](probe-compute-matrix.md#missing-b296bbc33e42)


<a id="cross-references-tcgen05-mma-a-from-tmem"></a>

### cross references tcgen05 mma a from tmem


[标量与张量吞吐](probe-compute-matrix.md#missing-b296bbc33e42)


<a id="cross-references-tcgen05-mma-desc-from-smem"></a>

### cross references tcgen05 mma desc from smem


[标量与张量吞吐](probe-compute-matrix.md#missing-b296bbc33e42)


<a id="cross-references-tcgen05-st-32x32b-sttm"></a>

### cross references tcgen05 st 32x32b sttm


[标量与张量吞吐](probe-compute-matrix.md#missing-b296bbc33e42)


<a id="decompression-engine"></a>

### decompression engine


[解压格式、吞吐与字节分母](probe-decompression-engine.md#missing-0ad925c47bd2)


<a id="dsmem"></a>

### 如何读 dsmem


[远端共享内存](probe-dsmem.md#missing-4c2db28bf589)


<a id="facts"></a>

### 如何读 facts


[facts 的参数与测量口径](arithmetic-parameters.md#v-736b971bd117)


<a id="format"></a>

### 如何读 format


[payload 与事务字节](probe-format-xbytes.md#missing-b0c5870c9345)


<a id="gap-spec"></a>

### gap spec


[memory的方法与判读](probe-methods-memory.md#v-00d86975f944)


<a id="gap-spec-v2"></a>

### gap spec v2



**ATH 原授权实例与模型**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="ath-2286b639540d"></a>gap_spec_v2.md | 方法、探针或资料导航；原数字按关联探针键核。 | ATH B300 / sm_103 系列 | `get p:data/gap_spec_v2.md` |


[chip的方法与判读](probe-methods-memory.md#v-00800d638a4c)


<a id="global-layout"></a>

### global layout


[global_layout.l2_working_set_cliff.curve](arithmetic-parameters.md#v-2764184074b1)


<a id="global-load-store-ld-global-cg-v4"></a>

### global load store ld global cg v4


[全局载入的对齐与事务](probe-global-ld.md#missing-c8e0328715d4)


<a id="global-load-store-ld-global-cs-v4"></a>

### global load store ld global cs v4


[全局载入的对齐与事务](probe-global-ld.md#missing-c8e0328715d4)


<a id="global-load-store-ld-global-f32"></a>

### global load store ld global f32


[全局载入的对齐与事务](probe-global-ld.md#missing-acef332f0de6)


<a id="global-load-store-ld-global-f32-32-bit"></a>

### global load store ld global f32 32 bit


[全局载入的对齐与事务](probe-global-ld.md#missing-e68957c24102)


<a id="global-load-store-ld-global-nc-v4"></a>

### global load store ld global nc v4


[全局载入的对齐与事务](probe-global-ld.md#missing-c8e0328715d4)


<a id="global-load-store-ld-global-v2-f32"></a>

### global load store ld global v2 f32


[全局载入的对齐与事务](probe-global-ld.md#missing-acef332f0de6)


<a id="global-load-store-ld-global-v4"></a>

### global load store ld global v4


[全局载入的对齐与事务](probe-global-ld.md#missing-c8e0328715d4)


<a id="global-load-store-ld-global-v4-f32"></a>

### global load store ld global v4 f32


[全局载入的对齐与事务](probe-global-ld.md#missing-46230d1013b1)


<a id="global-load-store-ld-global-v4-f32-gather"></a>

### global load store ld global v4 f32 gather


[全局载入的对齐与事务](probe-global-ld.md#missing-8940c0b28744)


<a id="global-load-store-ld-global-v4-f32-row-gather"></a>

### global load store ld global v4 f32 row gather


[全局载入的对齐与事务](probe-global-ld.md#missing-853ebc67c8f9)


<a id="global-load-store-ld-global-v4-f32x2"></a>

### global load store ld global v4 f32x2


[全局载入的对齐与事务](probe-global-ld.md#missing-acef332f0de6)


<a id="global-load-store-st-global-cs-v4"></a>

### global load store st global cs v4


[全局载入的对齐与事务](probe-global-ld.md#missing-8940c0b28744)


<a id="global-load-store-st-global-v4"></a>

### global load store st global v4


[全局载入的对齐与事务](probe-global-ld.md#missing-8940c0b28744)


<a id="instruction-fetch"></a>

### instruction fetch


[指令缓存工作集](probe-l0i-icache.md#missing-ac7fd0faf584)


<a id="knowledge"></a>

### 如何读 knowledge


[knowledge 的参数与测量口径](arithmetic-parameters.md#v-0e533166ed7a)


<a id="details-ldgsts-tma"></a>

### ldgsts tma · [正文](#ldgsts-tma)


<a id="reading-moral-campaign"></a>

Moral 的 18 个 copy 与 24 个 BF16 UMMA 组在每个 campaign 重新从 sample_index 0 计数。每组每 campaign 30 点，先在组内取中位，再对三个中位取算术均值。Moral 的 4 stages/64 KiB 条件下 LDGSTS/TMA 为 7024.05/6961.02 GB/s。 1,620 个 copy 加 2,160 个 UMMA 等于 3,780 个样本。主键包含 campaign、原文件、method、stages/bytes 或 N/depth、sample_index。有效字节/秒与 NCU DRAM 读写计数分开。148 SM device-scale 两种 UMMA 的 event 结果为 2108.574292、2102.743555 TFLOP/s。

<a id="result-copy"></a>

4 stages/64 KiB 为 7024.05/6961.02 GB/s，8 stages/64 KiB 为 6698.81/4801.07 GB/s 18 组 LDGSTS/TMA，2/4/8 stages ×16/32/64 KiB 在途/SM；148 CTA×128 threads。512 MiB 目标，32 passes，有效字节/全 kernel CUDA events，三轮各 30 样本。H2 的对应 73 格逐参数保留；只有六种 memory 配置的此处独立 counters，另一个校准

[原作者 campaign 对照](../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#traffic-window)

[与主测量相关的离散度和对照](copy-campaigns.md#v-022d67bb4dee) · [原件的适用条件](source-conditions.md#v-03db2c4c8485)


<a id="details-local-peer-tma"></a>

### local peer tma · [正文](#local-peer-tma)


<a id="reading-tma-local"></a>

ATH 单 CTA、64 KiB、一次在途的本地 DRAM→本 CTA SMEM 对照是 138.71 GB/s、472.5 ns/call，mode=tmalocal、peer=0。远端另一格为 30.24 GB/s、2,167.5 ns/call，peer=1。 200 次 tile，按本次 payload 计量。保留来源 D8 错标痕迹和两格独立 UID。

<a id="result-ath-p2p"></a>

localDRAM→SMEM 138.71 GB/s、472.5 ns；peer TMA 单独格 30.24 GB/s、2167.5 ns 一个 CTA，64 KiB，tile 128×128，in-flight 1，200 tile。局部 TMA 有效负载/每调用时长。local 格 D8 写 peer，与 D1 和 mode、peer=0 相冲；payload 端点用后两项校正

[不同原工况](../../../programming/ptx/operand-and-synchronization-contracts.md#memory)

[nvlink_p2p/105a39bd](probe-methods-memory.md#v-b25b9723a407) · [直连与远端拷贝](probe-nvlink-p2p.md#missing-0344b5ada9e4)


<a id="measurement-methods"></a>

### measurement methods



**固定软件选型或实现条件**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-d175e6e602b1"></a>torch.copy_ read-only numerator | requested input bytes / elapsed_us × 1e-3 GB/s | 未附本次卡型（库或项目条件）；默认 BF16、20 次预热、100 次同流 copy_；CUDA event 区间求每次时间，输出只计读。奇数请求用 num_bytes//2 分配，分子仍用请求 bytes。 | [bench_bandwidth.py L58](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/bench_bandwidth.py#L58) |
| <a id="v-a04f026ecbf0"></a>memcpy read+write numerator | 2 × xnumel × element_size / (time_ms / 1000) / 1e12 TB/s | 未附本次卡型（库或项目条件）；do_bench 包围同一 memcpy kernel；读写字节两侧相加。同一数据规模作基线，须留卡与运行输出。 | [measure_bandwidth_ceiling.py L179](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/measure_bandwidth_ceiling.py#L179) |



<a id="memory"></a>

### 显存与带宽


[memory的方法与判读](probe-methods-memory.md#v-0129f9c02999)


<a id="memory-system"></a>

### memory system


[memory_system 的参数与测量口径](memory-parameters.md#v-4361279649bb)


<a id="model-blackwell-tmem-alloc"></a>

### model blackwell tmem alloc


按 `blackwell-tmem-alloc` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · blackwell.tmem.alloc](on-chip-models.md#v-7e53700d2bed)


<a id="model-blackwell-tmem-columns-live"></a>

### model blackwell tmem columns live


按 `blackwell-tmem-columns-live` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · blackwell.tmem.columns_live](on-chip-models.md#v-03a573ef04c0)


<a id="model-blackwell-tmem-copy"></a>

### model blackwell tmem copy


按 `blackwell-tmem-copy` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · blackwell.tmem.copy](on-chip-models.md#v-1f4c62b07839)


<a id="model-blackwell-tmem-load"></a>

### model blackwell tmem load


按 `blackwell-tmem-load` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · blackwell.tmem.load](on-chip-models.md#v-0647b0619232)


<a id="model-blackwell-tmem-load-stat"></a>

### model blackwell tmem load stat


按 `blackwell-tmem-load-stat` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · blackwell.tmem.load_stat](on-chip-models.md#v-877157bb3a5d)


<a id="model-blackwell-tmem-store"></a>

### model blackwell tmem store


按 `blackwell-tmem-store` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · blackwell.tmem.store](on-chip-models.md#v-00af5f575c66)


<a id="model-memory-constant-cache"></a>

### model memory constant cache


按 `memory-constant-cache` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · memory.constant_cache](cache-and-dram-models.md#v-004e9e17ceea)


<a id="model-memory-dram-capacity"></a>

### model memory dram capacity


按 `memory-dram-capacity` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[memory.dram.capacity.root](cache-and-dram-models.md#v-7c63bf704253)


<a id="model-memory-dram-partition"></a>

### model memory dram partition


按 `memory-dram-partition` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · memory.dram_partition](cache-and-dram-models.md#v-4cc1481c99f8)


<a id="model-memory-dram-service"></a>

### model memory dram service


按 `memory-dram-service` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · memory.dram.service](cache-and-dram-models.md#v-055340504d99)


<a id="model-memory-global-atomic"></a>

### model memory global atomic


按 `memory-global-atomic` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · memory.global_atomic](cache-and-dram-models.md#v-3744dcc3c73e)


<a id="model-memory-l1-capacity"></a>

### model memory l1 capacity


按 `memory-l1-capacity` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[memory.l1.capacity.root](cache-and-dram-models.md#v-7b6c08fbc84e)


<a id="model-memory-l1-residency"></a>

### model memory l1 residency


按 `memory-l1-residency` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · memory.l1.residency](cache-and-dram-models.md#v-0cee94aba6ec)


<a id="model-memory-l1-service"></a>

### model memory l1 service


按 `memory-l1-service` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · memory.l1.service](cache-and-dram-models.md#v-5656bada910b)


<a id="model-memory-l2-capacity"></a>

### model memory l2 capacity


按 `memory-l2-capacity` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[memory.l2.capacity.root](cache-and-dram-models.md#v-1b3f33afd7d2)


<a id="model-memory-l2-merge"></a>

### model memory l2 merge


按 `memory-l2-merge` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · memory.l2_merge](cache-and-dram-models.md#v-05ad9f5f8a06)


<a id="model-memory-l2-partition"></a>

### model memory l2 partition


按 `memory-l2-partition` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · memory.l2_partition](cache-and-dram-models.md#v-998115e21493)


<a id="model-memory-l2-residency"></a>

### model memory l2 residency


按 `memory-l2-residency` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · memory.l2.residency](cache-and-dram-models.md#v-316cdba9749b)


<a id="model-memory-l2-service"></a>

### model memory l2 service


按 `memory-l2-service` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · memory.l2.service](cache-and-dram-models.md#v-1b45313bcdd1)


<a id="model-memory-load-port"></a>

### model memory load port


按 `memory-load-port` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · memory.load_port](cache-and-dram-models.md#v-688f523d8276)


<a id="model-memory-shared-service"></a>

### model memory shared service


按 `memory-shared-service` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · memory.shared_service](cache-and-dram-models.md#v-0c0d80409099)


<a id="model-memory-store-dram-capacity"></a>

### model memory store dram capacity


按 `memory-store-dram-capacity` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[memory.store_dram.capacity.root](cache-and-dram-models.md#v-d4ee0af4bb9c)


<a id="model-memory-store-dram-service"></a>

### model memory store dram service


按 `memory-store-dram-service` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[memory.store_dram.service.root](cache-and-dram-models.md#v-aad366703cb4)


<a id="model-memory-store-l2-capacity"></a>

### model memory store l2 capacity


按 `memory-store-l2-capacity` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[memory.store_l2.capacity.root](cache-and-dram-models.md#v-de5150b70121)


<a id="model-memory-store-l2-service"></a>

### model memory store l2 service


按 `memory-store-l2-service` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · memory.store_l2.service](cache-and-dram-models.md#v-0d5d87ffa395)


<a id="model-storage-async-service-start"></a>

### model storage async service start


按 `storage-async-service-start` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · storage.async.service_start](data-movement-models.md#v-00b613a1615f)


<a id="model-storage-atomic-issue"></a>

### model storage atomic issue


按 `storage-atomic-issue` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · storage.atomic.issue](data-movement-models.md#v-0afff93b3b99)


<a id="model-storage-global-store-issue"></a>

### model storage global store issue


按 `storage-global-store-issue` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · storage.global.store_issue](data-movement-models.md#v-264404da7656)


<a id="model-storage-ldgsts-completion"></a>

### model storage ldgsts completion


按 `storage-ldgsts-completion` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · storage.ldgsts.completion](data-movement-models.md#v-252946eb3c79)


<a id="model-storage-shared-acceptance-sm"></a>

### model storage shared acceptance sm


按 `storage-shared-acceptance-sm` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · storage.shared.acceptance_sm](data-movement-models.md#v-12b27093177d)


<a id="model-storage-shared-acceptance-smsp"></a>

### model storage shared acceptance smsp


按 `storage-shared-acceptance-smsp` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · storage.shared.acceptance_smsp](data-movement-models.md#v-000f372add2d)


<a id="model-storage-shared-fence"></a>

### model storage shared fence


按 `storage-shared-fence` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · storage.shared.fence](data-movement-models.md#v-b15f5523a9a9)


<a id="model-storage-shared-issue"></a>

### model storage shared issue


按 `storage-shared-issue` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · storage.shared.issue](data-movement-models.md#v-34c8e06d65fc)


<a id="model-storage-shared-visibility"></a>

### model storage shared visibility


按 `storage-shared-visibility` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · storage.shared.visibility](data-movement-models.md#v-20da698d517c)


<a id="model-storage-tma-completion"></a>

### model storage tma completion


按 `storage-tma-completion` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · storage.tma.completion](data-movement-models.md#v-01a15bb51532)


<a id="model-storage-tma-descriptor-refetch"></a>

### model storage tma descriptor refetch


按 `storage-tma-descriptor-refetch` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · storage.tma.descriptor_refetch](data-movement-models.md#v-6ef502ec9436)


<a id="model-storage-tma-reduce"></a>

### model storage tma reduce


按 `storage-tma-reduce` 的字段和分支查固定版模型，表中的离散坐标与原作者的来源登记逐项关联。

[CycleScope · storage.tma.reduce](data-movement-models.md#v-73639d4faf50)


<a id="details-multicast"></a>

### multicast · [正文](#multicast)


<a id="reading-tma-contract"></a>

多播 mask 依 cluster_ctarank 选择目的。各 CTA 在自己的 mbarrier 等待到达与 tx-count 归零。group2 还要按规范选择 parity。CycleScope 此 probe 的 completion_own 观测 rank0，自身与其他 CTA 的 ack 分别记录。Moral 单播校准中 useful/TMA 为 17,226,006,528 B，DRAM 读为 17,226,103,296 B。 缺相同输入/地址/目的 mask 的同次 DRAM 计数和最慢 peer 分布。cluster store 的目的和 barrier 又有同 CTA 条件。

<a id="result-tma"></a>

4 KiB unicast service 68.93 cyc/op，completion 422.65 cyc（experimental）；multicast 67.02 cyc/op（experimental）、419.83 cyc rank0。Moral useful/TMA 17226006528 B，DRAM read 17226103296 B linear 4 KiB unicast vs multicast dc2/4；单一已知 useful 传输校准。rank0 ts/te/tw，本地 barrier completion_own；校准另一次单 launch。最慢 peer/hbm 节省缺同 run 双路径证据；H2 与厂商/研究者的测法各留自身位置

[PTX 合同](../../../programming/ptx/operand-and-synchronization-contracts.md#memory)


<a id="napkin-methods"></a>

### napkin methods


[gpu004 的四次 B300 测量：传输、指针链与 GEMM](gpu004-measurements.md#v-005d77f4f8e7)


<a id="nvlink-p2p"></a>

### nvlink p2p


[直连与远端拷贝](probe-nvlink-p2p.md#missing-0344b5ada9e4)


<a id="occupancy-cp-async-bulk-tensor-2d"></a>

### occupancy cp async bulk tensor 2d


[异步指令的资源占用](probe-async-occupancy.md#missing-0f1574ad9379)


<a id="occupancy-cp-async-cg"></a>

### occupancy cp async cg


[异步指令的资源占用](probe-async-occupancy.md#missing-0141bbf67d8e)


<a id="occupancy-ffma-warp"></a>

### occupancy ffma warp


[异步指令的资源占用](probe-async-occupancy.md#missing-f4270b9902c0)


<a id="occupancy-none"></a>

### occupancy none


[异步指令的资源占用](probe-async-occupancy.md#missing-d49b6457b073)


<a id="occupancy-tcgen05-cp"></a>

### occupancy tcgen05 cp


[异步指令的资源占用](probe-async-occupancy.md#missing-0141bbf67d8e)


<a id="occupancy-tcgen05-mma"></a>

### occupancy tcgen05 mma


[异步指令的资源占用](probe-async-occupancy.md#missing-25e4208395a2)


<a id="occupancy-tcgen05-st"></a>

### occupancy tcgen05 st


[异步指令的资源占用](probe-async-occupancy.md#missing-25e4208395a2)


<a id="details-p2p"></a>

### p2p · [正文](#p2p)


<a id="reading-p2p"></a>

nvbandwidth 0.10.0 中，read_ce[0][1] 由 GPU0 请求 GPU1，数据从 1 到 0，764.161 GB/s。write 的请求与 payload 同向。16 个有效 memcpy 格为 512 MiB、7 次中位。4 个 latency 格用 2 MiB 指针链，累计 CUDA-event 时间除以名义 1,000,000 次访问。GPU0 访 GPU1 为 1,614.82 ns/access。 30 格中 10 个双卡对角显示 N/A。8 个有效 P2P memcpy 格的输出箭头与代码载荷相逆。原 sum 是逐格加和。

<a id="result-p2p-copy"></a>

read CE [0][1] GPU0 读 GPU1，payload 1→0 为 764.161 GB/s；[1][0] 反向 764.025；write CE [0][1] 0→1 为 774.426 CE/SM、read/write、行发起、列 peer；512 MiB。CUDA events；7 样本的中位数，每格单测。8 个 P2P 有效 copy 格箭头均与 payload 相反；16 个有效 copy 格含 8 个 host 端点，sum 无并发意义

<a id="result-p2p-lat"></a>

GPU0→GPU1 访问 1614.82、GPU1→GPU0 1610.43 ns/access；GPU0/1 访问 host 1364、1293.02 GPU0 追 GPU1 链／GPU1 追 GPU0；各访问 host buffer。固定 2 MiB，每 targetBlock 单独 event，累加 ns÷名义 1000000 次；本分支不读 --testSamples。四个有效 latency 格；30 个全矩阵格中 10 个对角 N/A，无分布或七次中位数

[方向和参与者](../../../programming/cuda-cpp/launch-and-data-movement.md#copy)

[双卡 nvbandwidth：矩阵的读写方向和分母](peer-bandwidth.md#testcase-6ec745cf0dc3) · [原件的适用条件](source-conditions.md#v-0961daf6f348)


<a id="peer-copy"></a>

### peer copy


[gpu004 的四次 B300 测量：传输、指针链与 GEMM](gpu004-measurements.md#v-0baa88aed8cc)


<a id="details-pointer-chase"></a>

### pointer chase · [正文](#pointer-chase)


<a id="reading-cycle-memlat"></a>

CycleScope 登记 L1/L2/DRAM 链为 38.47/320.7/894.4 cyc/load。协议写 4 KiB、2 MiB、1 GiB、1024 hops。固定 runner 的 L1/L2 为 8 KiB/2 MiB、128 hops，DRAM 为 2 GiB/64 hops，另有每轮 512 MiB scrub。 L2 单发 306.4、链 320.7，旧单发 305.4。没有 8 SM near/far 原分组。DRAM spread 6.2% 超过 5%。874.9 是沿用模型值。原 r2 JSONL 缺失，三点实际工作集和时钟不能追定。

<a id="reading-cache-other"></a>

ATH 随机单链 32 KiB、64 MiB、256 MiB 三档为 48.30、293.30、664.89 cyc/load。gpu004 1 GiB 单环用 CUDA event 计 100 万次，四次采集各自七轮中位为 346.230、352.010、350.454、357.994 ns/load。 各组原设备及 warmup、访问/旁路、同步、频率分别保留。跨机 ns 和 cycles 未以名义时钟换算。

<a id="result-latency"></a>

ATH 48.30/293.30/664.89 cyc/load；CycleScope 摘要 38.47/320.7/894.4，L2 experimental，DRAM 6.2% spread；napkin 346.230/352.010/350.454/357.994 ns/load ATH 32 KiB/64 MiB/256 MiB；CycleScope L1/L2/DRAM；napkin 1 GiB 单环。ATH cyc/load；CycleScope 协议 4 KiB/1 GiB/1024 hops，固定 runner 为 8 KiB/2 MiB 128 hops、2 GiB 64 hops 带 512 MiB scrub；napkin 3 warmups，3 kernels/round，7 轮中位。原 r2 JSONL 未取，保留协议/源码冲突；跨运行不可用时钟倒换这三套数字；L2 near/far 缺实际分组

[方法导航](../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#active-cycles)

[CycleScope · CycleScope](cycle-cyclescope.md#v-1bc64b7f6872) · [gpu004 的四次 B300 测量：传输、指针链与 GEMM](gpu004-measurements.md#v-336d1d4065db) · [工作集与指针链延迟](probe-latency.md#missing-f4fd120b0b8a) · [原件的适用条件](source-conditions.md#v-143f502c1e45)


<a id="rates"></a>

### 如何读 rates


[rates 的参数与测量口径](arithmetic-parameters.md#v-1139ab9a1cc2)


<a id="reconcile-report"></a>

### reconcile report


[memory的方法与判读](probe-methods-memory.md#v-02d054afc306)


<a id="shared-vector"></a>

### shared vector



**固定实验或项目说明**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-574d5c9c638d"></a>paired isolated SMEM read | ~128 B/clk/SM | B300 / SM103a · 1 CTA/SM，256 threads，50,000 iterations，16 interleaved steps/iteration；clock64 热循环；以最慢 CTA 的 cycles 为分母；uint4/active lane，独立 SMEM 为实传字节；SHFL 32-bit×32 为 useful，REDUX 折算 input。paired 的 r4 每 step 四条归约。 · microbenchmarks/gpu_pipe_microbench.cu:378–410,451–485,500–509,1051–1071；保留 · 作者独立/混跑吞吐；无依赖延迟 | [gpu_pipe_microbench_notes.md L108](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L108) |
| <a id="v-5c49111c367d"></a>paired isolated SMEM write | ~112 B/clk/SM | B300 / SM103a · 1 CTA/SM，256 threads，50,000 iterations，16 interleaved steps/iteration；clock64 热循环；以最慢 CTA 的 cycles 为分母；uint4/active lane，独立 SMEM 为实传字节；SHFL 32-bit×32 为 useful，REDUX 折算 input。paired 的 r4 每 step 四条归约。 · microbenchmarks/gpu_pipe_microbench.cu:378–410,451–485,500–509,1051–1071；保留 · 作者独立/混跑吞吐；无依赖延迟 | [gpu_pipe_microbench_notes.md L109](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L109) |



<a id="smem-bandwidth"></a>

### smem bandwidth


[smem_bandwidth 的参数与测量口径](memory-parameters.md#v-04dd564a673c)


<a id="smem-bank-ld-shared-b32"></a>

### smem bank ld shared b32


[共享内存 bank 冲突](probe-smem-bank.md#missing-b44fe1aba5f4)


<a id="smem-bank-ld-shared-b32-xor-swizzle"></a>

### smem bank ld shared b32 xor swizzle


[共享内存 bank 冲突](probe-smem-bank.md#missing-b44fe1aba5f4)


<a id="smem-bank-ld-shared-v2-b32"></a>

### smem bank ld shared v2 b32


[共享内存 bank 冲突](probe-smem-bank.md#missing-b44fe1aba5f4)


<a id="smem-bank-ld-shared-v4-b32"></a>

### smem bank ld shared v4 b32


[共享内存 bank 冲突](probe-smem-bank.md#missing-b44fe1aba5f4)


<a id="smem-bank-ldmatrix-m8n8-x1"></a>

### smem bank ldmatrix m8n8 x1


[共享内存 bank 冲突](probe-smem-bank.md#missing-b44fe1aba5f4)


<a id="smem-bank-ldmatrix-m8n8-x1-ldsm-16-m88"></a>

### smem bank ldmatrix m8n8 x1 ldsm 16 m88


[共享内存 bank 冲突](probe-smem-bank.md#missing-7b2db5662b73)


<a id="smem-bank-ldmatrix-m8n8-x2"></a>

### smem bank ldmatrix m8n8 x2


[共享内存 bank 冲突](probe-smem-bank.md#missing-b44fe1aba5f4)


<a id="smem-bank-ldmatrix-m8n8-x4"></a>

### smem bank ldmatrix m8n8 x4


[共享内存 bank 冲突](probe-smem-bank.md#missing-b44fe1aba5f4)


<a id="smem-layout"></a>

### smem layout


[smem_layout 的参数与测量口径](memory-parameters.md#v-5b6520024ebd)


<a id="smem-read-ceiling"></a>

### smem read ceiling


[smem_read_ceiling 的参数与测量口径](memory-parameters.md#v-395939ef1864)


<a id="tcgen05-ld"></a>

### tcgen05 ld


[tcgen05 ld 的探针判断](opcode-tcgen05-ld.md#v-264b59bbc08e) · [tcgen05 ld的方法与判读](probe-methods-memory.md#v-20429bc0b8fa)


<a id="tcgen05-ldst-tcgen05-ld-32x32b-x1"></a>

### tcgen05 ldst tcgen05 ld 32x32b x1


[TMEM 载入与存储](probe-tcgen05-ldst.md#missing-f3e13e346c15)


<a id="tcgen05-ldst-tcgen05-ld-32x32b-x128"></a>

### tcgen05 ldst tcgen05 ld 32x32b x128


[TMEM 载入与存储](probe-tcgen05-ldst.md#missing-3b35b4336570)


<a id="tcgen05-ldst-tcgen05-ld-32x32b-x16"></a>

### tcgen05 ldst tcgen05 ld 32x32b x16


[TMEM 载入与存储](probe-tcgen05-ldst.md#missing-f3e13e346c15)


<a id="tcgen05-ldst-tcgen05-ld-32x32b-x2"></a>

### tcgen05 ldst tcgen05 ld 32x32b x2


[TMEM 载入与存储](probe-tcgen05-ldst.md#missing-f3e13e346c15)


<a id="tcgen05-ldst-tcgen05-ld-32x32b-x32"></a>

### tcgen05 ldst tcgen05 ld 32x32b x32


[TMEM 载入与存储](probe-tcgen05-ldst.md#missing-f3e13e346c15)


<a id="tcgen05-ldst-tcgen05-ld-32x32b-x4"></a>

### tcgen05 ldst tcgen05 ld 32x32b x4


[TMEM 载入与存储](probe-tcgen05-ldst.md#missing-f3e13e346c15)


<a id="tcgen05-ldst-tcgen05-ld-32x32b-x64"></a>

### tcgen05 ldst tcgen05 ld 32x32b x64


[TMEM 载入与存储](probe-tcgen05-ldst.md#missing-3b35b4336570)


<a id="tcgen05-ldst-tcgen05-ld-32x32b-x8"></a>

### tcgen05 ldst tcgen05 ld 32x32b x8


[TMEM 载入与存储](probe-tcgen05-ldst.md#missing-9c458927850f)


<a id="tcgen05-ldst-tcgen05-ld-32x32b-xn"></a>

### tcgen05 ldst tcgen05 ld 32x32b xn


[TMEM 载入与存储](probe-tcgen05-ldst.md#missing-72d0dff1211a)


<a id="tcgen05-ldst-tcgen05-st-32x32b-x8-sttm"></a>

### tcgen05 ldst tcgen05 st 32x32b x8 sttm


[TMEM 载入与存储](probe-tcgen05-ldst.md#missing-2a5a4bb0757b)


<a id="tcgen05-shift"></a>

### tcgen05 shift


[tcgen05 shift 的探针判断](opcode-tcgen05-shift.md#v-75b23f51f2c5) · [tcgen05 shift的方法与判读](probe-methods-memory.md#v-1f4e7e5346a3)


<a id="tcgen05-st"></a>

### tcgen05 st


[tcgen05 st 的探针判断](opcode-tcgen05-st.md#v-d87345b27a84) · [tcgen05 st的方法与判读](probe-methods-memory.md#v-33a9e15ff030) · [32x32b.x128 st + wait::st 75.0 cycles/step](source-conditions.md#v-c3ec1c5481c7)


<a id="tlb"></a>

### 如何读 tlb


[页表与 TLB](probe-mmu-tlb.md#missing-22443eb77d29)


<a id="tma"></a>

### 如何读 tma


[TMA tile 大小与在途请求](probe-tma-bulk.md#missing-1ec69503fe2e)


<a id="tma-gather-scatter"></a>

### tma gather scatter


[tma gather scatter 的探针判断](opcode-tma-gather-scatter.md#v-3d89dbf41145) · [tma gather scatter的方法与判读](probe-methods-memory.md#v-050dba9b1af0)


<a id="tma-gather4"></a>

### tma gather4


[TMA gather4](probe-tma-gather4.md#missing-492625ab8b00)


<a id="details-tma-issue"></a>

### tma issue · [正文](#tma-issue)


<a id="reading-tma-issue"></a>

ATH 的 4 KiB 二维 tensor load 发起占用为 44.8 cyc/条。1024 B linear bulk 的 65.5 是 R=2…16 的线性斜率，319.8 是原截距。 旧 probe 对 burst 内/尾部等待的两种描述需两个 clock 与末 wait 的原位置才能统一。CycleScope 4 KiB UTMALDG service 的 55.9322 是发布模型 knot，completion 只有 256/8192 B 原点。

<a id="reading-tma-windows"></a>

以 model 文件和 JSON pointer 作键。16 KiB 的 dc0–1 线性 service/completion 为 126.65 cyc/op、515.56 cycles。dc2/4 为 124.54、564.15。4 KiB 的两组分别为 68.93/422.65 和 67.02/419.83。 12 个原坐标逐格处理。多播 service 用 U=1/2/4 作 OLS，带 experimental。completion 为 rank0 的校正单发差。单播 16 KiB service 和 4 KiB completion 的 experimental 标签随原格。

<a id="result-issue"></a>

ATH 44.8 cyc/二维 issue、65.5 cyc/linear slope 和 319.8 cyc 截距各留主行；CycleScope 4 KiB tile 55.9322 cycles/op 是发布 knot，tile completion 仅 256/8192 两个 S5 实验点 ATH 4 KiB 二维 / 1 KiB linear；CycleScope 同字节不同形式。ATH 1 KiB R2…16 slope 及旧截距，旧文尾等矛盾；CycleScope OLS U≥1、U1−U0 扣 offset。模型字段多版本，4 KiB tile completion 没有原 knot；linear issue/wait 精确 clock 仍缺

[发起与完成](../../../programming/ptx/operand-and-synchronization-contracts.md#synchronization)

[arch/issue_cost.tma_load.default.issue_occupancy_cyc · /also_measured/superseded](arithmetic-parameters.md#v-19f6c20562d0) · [扫描曲线上的单点怎样归入实际工况](calibrated-sweep-points.md#v-bea9fcbffd3b) · [CycleScope · CycleScope](cycle-cyclescope.md#v-1e3af5d24d46) · [CycleScope · UBLKCP](cycle-ublkcp.md#v-225a20940e22) · [issue_cost.tma_load.default.issue_occupancy_cyc](parameters-issue-cost.md#v-817aa946c3c5) · [arch/issue_cost.tma_load.default.issue_occupancy_cyc](probe-methods-memory.md#v-64211e453895) · [原件的适用条件](source-conditions.md#v-163e9f96e5d2)


<a id="tma-prefetch"></a>

### tma prefetch


[TMA 预取](probe-tma-prefetch.md#missing-801e8f661b5f)


<a id="tmem-access"></a>

### tmem access


[CycleScope · CycleScope](cycle-cyclescope.md#v-084b71af61ce)


<a id="tmem-access-model"></a>

### tmem access model


[tmem_access_model 的参数与测量口径](memory-parameters.md#v-5f705e811acf)


<a id="tmem-bandwidth"></a>

### tmem bandwidth


[tmem_bandwidth 的参数与测量口径](memory-parameters.md#v-007931ed39b4)


<a id="tmem-layout"></a>

### tmem layout


[tmem_layout.accumulator_readout.layout_F.perf_consequence](memory-parameters.md#v-4a50bbe264d4)


<a id="tmem-load-issue"></a>

### tmem load issue


TMEM 连发 1、4、16、64 条时，整窗周期应如何换算成每条均摊？

<a id="reading-tmem-ld"></a>

TMEM LD 32x32b.x1 的 NB=1/4/16/64，issue 整窗为 8/11/23/71 cycles。分别除以 NB 得 8/2.75/1.4375/1.109375 cyc/条。该探针边际斜率约为 1 cyc/条。 按有名 cell 的 burst、另一 warp 工况引用。原格显示精度另保留，NB=1 时两种分母数值恰同。

[扫描曲线上的单点怎样归入实际工况](calibrated-sweep-points.md#v-079e1ab7b862) · [issue_cost.tmem_ld.default.issue_occupancy_cyc.curve](parameters-issue-cost.md#v-3f5baba784e1) · [异步指令的资源占用](probe-async-occupancy.md#missing-25e4208395a2) · [arch/issue_cost.tmem_ld.default.issue_occupancy_cyc.curve](probe-methods-memory.md#v-1a00c10c6e41) · [原件的适用条件](source-conditions.md#v-4ac61565b883)


<a id="tmem-load-wait-consume"></a>

### tmem load wait consume


[原件的适用条件](source-conditions.md#v-18d783d24b74)


<a id="v8-align"></a>

### v8 align


[向量访问的对齐](probe-v8-align.md#missing-0e212074e4ee)


<a id="vectorized-ldst"></a>

### vectorized ldst


[vectorized ldst 的探针判断](opcode-vectorized-ldst.md#v-07605df0b78a) · [vectorized ldst的方法与判读](probe-methods-memory.md#v-08248571f671)
