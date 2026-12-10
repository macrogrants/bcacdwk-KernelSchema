# R1-B · Athanor 历史微测选件

上游为 Athanor 的 `b300kb` 探针、实验记录及采集者报告。固定版本 `4b36474c3b9525e96d13427d5a241792c306bb60`，2026-12-03 只读核校。下文除特别标明的仓根文件，路径均从该提交的 `b300kb/` 起算，行号从 1 起。可在 Athanor 仓内用 `git show 4b36474c3b9525e96d13427d5a241792c306bb60:b300kb/<路径>` 回读。

留存一份自写 TSV。每个 ID 对应一个原字段，含原值、单位、统计量、条件和原行号。`batch` 用于找回同组材料，命名来自文件或工况；不同批次没有共同作业号。根树未见许可文件，所选数据与探针也未见允许转载的声明。选件限于署名事实摘记和固定定位，不收上游源码、整行日志或原表。[观测切片](sources/R1-B/observations.tsv)

## 能定位设备的网格与同步测量

**R1B-DEV-G**。2026-08-12 的 GPU5 采集批中，`sources/memory/results/grid_sched_raw.jsonl:1` 的 `probe=props` 行给出 `name=NVIDIA L20D`，同时报告 `cc=10.3`、`sm=148`、每 SM 共享内存 233472 B、L2 132644864 B、协作及 cluster 启动均为 1。探针从可见设备 0 的 `cudaDeviceProp.name` 等字段取值，`clock_khz=2032000` 单独取自设备属性。它们只描述本次 CUDA 可见资源。出处为 `evidence/probes/arch/grid_sched_probe.cu:263–275`。

身份链由原行的 `_stage/_argv`、采集器绑定的设备和同一 PCI 标识的阶段日志组成。日志覆盖 04:30:04 至 04:32:27 UTC 的 `props/wave/gbar/localbar`，这四阶段前后检查均为 `ok=true`。根 `README.md:13–14` 将 L20D 解释为掩码，实验报告 `sources/sync/grid_sched-b300-2026-08-12.yaml:3–7,868–871` 将 GPU5 标为 B300。运行时也返回了 L20D；物理 SKU、分区状态及该次驱动、nvcc 版本缺独立凭据。采集器配置 `sm_103a`，支持复用已有二进制，未见本次构建摘要。归 Microbench 时保留运行名和作者标签，归 Hardware 时仅引本次资源。连接依据为 `evidence/scripts/memory/drive_grid_sched.py:14–18,58–69,86–89,158–193` 和 `evidence/raw/memory/grid_sched_gpu_log.json:2–21,42–81,169–188`。`sources/memory/results/grid_sched.jsonl:1` 是同源整理。

| 切片 ID | 测量对象、设计判断与口径 | 固定探针定位 |
| --- | --- | --- |
| R1B-WAVE-148 / 149 | 均匀 FP32 依赖 FMA 链，每线程 20000 次，128 线程/CTA，动态共享内存 232448 B/CTA 使可驻留量为 1 CTA/SM。148→149 CTA 时整次 kernel 的 5 次 CUDA Event 中位为 75.68→144.736 µs。探针由容量算出 1→2 波；最快轮的跨 CTA 时间跨度也从 69.696 增至 138.816 µs，支持判断切块刚过满波时的尾部代价。`span_us` 取该轮最早起点到最晚终点的 `%globaltimer` 差，不能与 Event 中位数逐轮相减。 | `evidence/probes/arch/grid_sched_probe.cu:37–83,315–323,333–375,392–405` |
| R1B-LOCAL-CTA / CL2 | 148 CTA、每 CTA 128 线程、4000 次同步。块内同步为 55.938 cyc/次，双 CTA cluster 同步为 421.813 cyc/次。控制循环保留同一条 FMA；开关同步分别测 3 轮，每轮取 CTA 内 `clock64` 差值的跨 CTA 中位，取两侧各自最小中位数作差再除以 4000。可用于判断这两种作用域及各自 launch 工况的代价。 | `evidence/probes/arch/grid_sched_probe.cu:151–166,217–223,519–561` |
| R1B-GRID-148 / 2368 | 协作启动，128 线程/CTA，均衡、`inner_iters=0`，两相都保留每轮一条 FMA。3200 次 `grid.sync()`，148→2368 CTA 的增量为 2288.03→11803.64 cyc/次。每相从 3 轮选 Event 最短轮，再取该轮 CTA 周期中位。原行另有 1.1255、5.7395 µs/次，来自两相 Event 时间差除以 3200。同步规模会改变成本；这两列独立计量。 | `evidence/probes/arch/grid_sched_probe.cu:87–103,416–422,432–502` |

三组内的对照均保留原来的统计口径。探针未为所选格单列预热、逐次样本或频率轨迹；CTA 的偶数样本“中位”取排序后下标 `n/2`。属性中的时钟不能用来把其他实验的周期换算为时间。

## 有同次资源或运行记录的其他微测

**R1B-ASYNC-D0 / D1 / D2 / D60 · 异步复制与共享内存读重叠。** 单 CTA、64 线程，warp 0 的 lane 0 连发 16 条 `tcgen05.cp.cta_group::1.128x256b`，warp 1 先执行 `dch` 次依赖 FFMA，再对同一共享内存段发出 4 条 `ld.shared.b32`。所选 `probe` 是这段读及结果消费的 `clock64` 区间，按 4000 次迭代取平均。`delta` 从探测 warp 自己的起点算起，跨 warp 对齐另看原行 `skew`。四档的 `probe` 为 339.01、57.03、339.01、57.00 周期；只挪动探测时机，短间隔的读耗时就不单调。可用于判断并发访问的干扰，单条复制占用时长另需全曲线、对照和斜率。

同一 stdout 第 873 行写有 `group=4, grid=1, cc=10.3, SM=148, smem/blk=232448, nrep=4000`。分组审计第 38–49 行为 GPU2、第 1 次尝试、198 行、无错误格且 `kept`。这里没有设备名称。第 1 组的 `tested=none` 基线另见原输出第 49 行，不冒充第 4 组的同时采样。归 Microbench，限于组内时序与资源条件。出处为 `evidence/raw/memory/async_occupancy_raw.txt:872–874,919–933`、`evidence/raw/memory/async_occupancy_run_audit.json:38–49`、`evidence/scripts/memory/async_occupancy_runall.py:26–44` 和 `evidence/probes/arch/async_occupancy_probe.cu:183–206,267–303,339–351,421–438,473–479,574–580`。

**R1B-CLK-FMA / MMA · 随负载变化的有效 SM 时钟。** GPU2 的两个独立运行各取累计约 60 s 时的一个 chunk。`main_fma/fma_pure` 在 60.0993 s 处报 2.0309 GHz；`main_mma2/mma_pure` 在 60.0474 s 处报 1.9048 GHz。两者均为 148 CTA × 128 线程，前者每迭代 64 组 FP32 FMA（每组 16 个累加器），后者发 16 条 f8f6f4 MMA。先以 200 迭代预热并校准 chunk。分子为 CTA0 线程 0 在循环内外的周期差，分母为同一 kernel 的 CUDA Event 时长，`GHz = cycles / (chunk_ms × 10⁶)`。该比值可检查模型按负载选时钟的假设；这两个时间点各自都不是全程均值。

原输出各自第 1–4 行给配置、主机纪元时间和列名。对应的 `evidence/raw/memory/steady_thermal_runs_main_fma.json` 及 `steady_thermal_runs_main_mma2.json`（同目录）第 2–29 行有 `tag`、`runs[0].cfg/start_epoch/end_epoch`、两侧 GPU 编号、`verdict=CLEAN` 及 `contaminated.hit=false`。同一采样还可在 `runs[0].points[130]` 与 `[135]` 复核。`main_mma` 的 `runs[0].contaminated.hit=true`，未混入。实验报告另记 B300、cc 10.3、driver 580.105.08、nvcc 13.2.51 和未锁频；所选两个运行文件没有 SKU 原字段。出处为 `sources/thermal/steady_thermal-b300-2026-08-12.yaml:22–32`、`evidence/probes/arch/steady_thermal_probe.cu:30–33,81–100,137–146,192–211,218–239` 和 `evidence/scripts/memory/drive_steady_thermal.py:121–149,188–199`。

## 有原输出、设备归属受限的微测

| 切片 ID | 可核观察与设计用途 | 证据边界与测法出处 |
| --- | --- | --- |
| R1B-LD-V1 / V4 | 默认缓存提示，512 MiB FP32 连续读一遍，592 CTA × 256 线程。标量与每线程四元素版本的有效读取速率为 1356.83、6154.52 GB/s。一次预热后对每次 kernel 单独用 Event 计时，30 次取最短。`GB/s = moved / (best_ms × 10⁶)`，分子只计逻辑读取字节，公布的毫秒已舍入。支持评估这两种读与累加实现的吞吐差异。 | `sources/memory/results/global_ld.jsonl:1,3` 的 `provenance.clean_raw` 留有探针结果行。采集器另起一次 NCU，计数器与最快轮无法配对测物理 HBM 流量。源码开头误注中位数，以实际比较分支为准。族报告称 B300，结果行无卡号、运行时卡名或日期。见 `evidence/probes/memory/global_ld_bw.cu:3,21–33,65–82,105–119`、`evidence/scripts/memory/drive_global_ld.py:55–68`、`evidence/scripts/memory/bench_common.py:18–25`、`sources/memory/memory.md:72–77`。 |
| R1B-CONST-2K / 8K | 32 位常量数组依赖链上，工作集 2048 B 与 8192 B 的结果为 39.00 与 92.95 cyc/load。每次 `clock64` 包围 4096 步，30 次各除以步数后取最小，代码未剔除首轮或主动清缓存。可据此讨论单线程链对工作集变化的敏感性。 | `sources/memory/results/constant_cache.jsonl:2–3` 的 `provenance.clean_raw`。虽然行的模式写 `uniform`，探针实际发 1 CTA × 1 线程，结果表的 `D9_conc.lanes=1` 也相符。无法据此量化整 warp 广播或钉死命中层；缺同次设备、工具版本与命中计数。`sources/memory/gap_spec.md:33` 的 GPU4 是派工。见 `evidence/probes/memory/constant_cache.cu:14–21,45–55,60–74`。 |
| R1B-CARVE-0 / 100 | 共享内存 carveout 提示为 0% 或 100% 时，最后一个快档及下一慢档分别为 (224, 240]、(24, 28] KB，1 KB = 1024 B。随机 32 位索引环，1 CTA × 32 线程，同起点追逐。各档先走 2000 步再计时，取线程 0 的 `clock64` 周期/步，以低于 165 判快档。保留离散档位来评估共享内存偏好对可用缓存工作集的影响。 | `evidence/untracked/measured_build5/carveout.txt:2–6,14,20` 仅输出转折档、设备共享内存字段及结束状态。阈值引用旧锚点，`256−L1` 是推算；缺逐档周期和这份 stdout 的时间、卡名、后检。采集脚本给测量 20000 步，该参数未回显。见 `evidence/probes/arch/carveout_probe.cu:30–46,48–83`。 |
| R1B-MMA-R2 / R3 / R4 | 单 CTA × 256 线程，单 warp 的 lane 0 在 4 个 TMEM 槽间轮转，发 M128N128K32、f8f6f4 的 fresh-write MMA。预热一次，每个 burst 的 R 从 1 增至 4，原表相邻增量为 45.53、46.51、45.50 cyc/mma。**每个 burst 末尾的 commit 和 wait 在总计时内**，只在 R 条 MMA 之间没有等待。可保留改变 burst 长度的边际成本。 | `evidence/untracked/measured_build5/issueslot.txt:1–9` 标题与实际计时边界有冲突。2026-08-12 的实验表把相同三个差分归于 GPU5、nrep=1500，14:41:22 日志对 issue_slot + mma_shape 标 KEEP。表的 `m_slope_cyc=45.51` 与三数算术均值约 45.85 不合；不采用单一“纯发射”常数或队列深度。stdout 无卡名、时间或 nrep，8 月 9 日另一报告的 GPU3/4、版本号不能补到该行。见 `evidence/probes/arch/issue_slot_probe.cu:77–104,113–130,141–155`、`sources/memory/results/mma_shape_ext.jsonl:10`、`sources/memory/results/sched5_gpu_log.jsonl:4`、`sources/compute/issue_slot-b300-2026-08-09.issue_cost.yaml:32–52`。 |
| R1B-TMA-LAG / WAIT | 单 CTA × 128 线程，1 个发起 warp 的 lane 0 搬 64×32 BF16 tile（4096 B），全局张量 1024×512 元素。每格预热一块后跑 3000 个 burst。`clock64` 包围 burst 循环，先除以 3000，再取 R=8→16 的边际斜率。8 个 barrier 轮转、复用前等旧 burst，原报 59.43 cyc/instr；每 burst 立即等完成为 65.00。两种等待策略的时段可用于比较流水组织。 | `evidence/untracked/measured_build5/tmaissue.txt:2–5,9–10,15–16,20–21`。轮转档末尾排空在计时外，复用前的等待仍在计时内。缺这份输出的卡名、运行状态日志与传输层级计数，不把斜率换作 DRAM 带宽。见 `evidence/probes/arch/tma_issue_probe.cu:52–75,78–117,125–153,155–179`。 |

后三份打印表均可由本提交直接取回。`evidence/link.jsonl:152–153,159` 记录原先的未跟踪路径与 SHA-256。`evidence/untracked/memory_scripts/run_s5_fast.sh:7–14,21–25` 指明采集器如何用设备 5、参数和输出文件名配对；后检另行打印。`sources/memory/results/sched5_gpu_log.jsonl:6` 只记一次 carveout 启动前被拦，`sources/compute/mma_shape_ext-b300-2026-08-12.yaml:74–83` 仍将 TMA 与 carveout 复核列为待办。已有文件支持报告所列观测，缺少把这两份打印表归到某次干净窗口的记录。

## 降级与去重

| ID | 查过的固定位置 | 去向及缺项 |
| --- | --- | --- |
| R1B-PTR | `sources/memory/results/latency.jsonl:2,6,8` 的 `D4_shape/m5_latency_cyc/provenance`，`sources/memory/memory.md:94–103`，`evidence/probes/memory/latency.cu:12–21,56–71` | 作者逐格表与测法。单线程沿设备指针环走链，SM 周期/步取多次最小；代码按工作集大小填写层级标签。三行依次为 8192 B、8388608 B、268435456 B 与 36.07、292.09、664.89 cyc/load。三行均缺 `clean_raw`、同次设备记录和命中层级观测。归 Microbench 方法及署名表值线索，不能给两张卡填写时延基线。 |
| R1B-LAUNCH | `probe_launch.cu:16–31,100–116,137–151,163–190`，`sources/misc/pending_review.jsonl:42` | 收测法。CPU 时钟包围主机发起调用，CUDA Event 可包围同一流中两个各写一个结果的极小 kernel。上报记录把 5.31 µs 标为单个空 kernel 的 Event 区间，来源状态为 `pending-review`，只有探针引用与自述环境。缺配对的 stdout，数值不入切片。 |
| R1B-MODEL | `sources/compute/pipe_occupancy-derived-b300-2026-08-09.yaml:1–7`，`sources/memory/reconcile_report.md:120–123` | 前者把带宽折算为端口占用，后者转述同族表并建议修改模型。前者只作模型假设，后者回指原始读取行，两者均不增加测量次数。 |
| R1B-SYN | `sources/misc/example.synthetic.jsonl:1–7` | 生成示例自标 synthetic，剔除。 |

下一轮若要发布物理 SKU 对照，缺的是能与本批设备相连的 SKU/分区标识。要发布跨卡带宽，另需同规模、同访问模式、同计时与同统计量的第二份设备原行；物理字节率还需配对的字节计数。此轮选件可直接保留同组受控对照，其他历史数各自分列。
