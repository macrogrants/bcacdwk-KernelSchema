# R5-A · 历史微测数值裁定

R1-B 的 24 个 ID 包含 1 行设备属性、23 行观测。R3-A 的 4 个读数来自两台设备各一次 OpenCL 运行。下文的差值和比值由原字段离线复算，保留探针打印精度。Athanor 路径相对 `4b36474c3b9525e96d13427d5a241792c306bb60:b300kb/`，AKA 路径相对 `bf5557ac04f6ff9988901d511cf25e1cbe61a1bc` 仓根。Athanor 未见所选原件的转载许可，仅引采集者的数值事实与固定行。既有切片仍归原取件岗。[R4 冻结记录](handoff.md#r4--2-份文件) · [R4-B 清单](R4-B.md) · [R1-B 行索引](sources/R1-B/observations.tsv)

## 网格批 · 一个尾块与两种同步范围

**R1B-DEV-G 仅作当次身份。** 2026-08-12，GPU5 的 `sources/memory/results/grid_sched_raw.jsonl:1` 报 `probe=props, name=NVIDIA L20D, cc=10.3, sm=148`，共享内存 233472 B/SM，L2 132644864 B，`coop_launch=cluster_launch=1`。采集者在 `sources/sync/grid_sched-b300-2026-08-12.yaml:3–7` 标 B300。以下三组按原行 `_stage/_argv` 与同一设备四阶段的前后检查配对。标题可用“CUDA 报 NVIDIA L20D，作者标 B300”。两种名称只标这一批作业。物理 SKU、分区及本次驱动、nvcc 和二进制摘要未定。编译配置 `sm_103a` 允许复用已有二进制。依据为 `evidence/scripts/memory/drive_grid_sched.py:14–18,58–69,86–89,158–193`、`evidence/raw/memory/grid_sched_gpu_log.json:2–21,42–81,169–188`。[R4-A 的 H01、H03、H09](R4-A.md)

下表行号均指上述 `grid_sched_raw.jsonl`。每 CTA 128 线程，所选格未单列预热、逐轮样本或同期时钟。偶数个 CTA 的中位取排序后从零计的下标 `n/2`。探针为 `evidence/probes/arch/grid_sched_probe.cu`。

| ID 与原始行 | 两档原值、计时区间与统计量 | 可刊的组内比较 |
| --- | --- | --- |
| **R1B-WAVE-148 / R1B-WAVE-149** · 8、9 | 每线程 20000 次均匀 FP32 依赖 FMA，动态共享内存 232448 B/CTA，`occ=1`。148→149 CTA，`nwave=1→2`。CUDA Event 圈单次整核，5 次的 `wall_us_med=75.68→144.736 µs`。两格的 `wall_us_min=74.88→143.872 µs`。 | 多一个块越过 148 个驻留槽，整核中位增加 **69.056 µs**，约为原来的 **1.9125 倍**。各自 Event 最快轮的 `span_us=69.696→138.816 µs` 是最早 CTA 开始至最晚 CTA 结束的 `%globaltimer` 跨度，单列这一对。跨计时器、跨轮相减无法分解启动开销。探针 43–83、315–323、333–375、392–405 行。 |
| **R1B-LOCAL-CTA / R1B-LOCAL-CL2** · 236、239 | 148 CTA。线程 0 记录本 CTA 的 `clock64` 循环差。开、关同步两相都做 4000 轮，每轮一条 FMA。每相 3 次，各选最小的跨 CTA 中位。`(bar_cyc_med−nobar_cyc_med)/4000` 分别为 `(732289−508539)/4000=55.9375`、`(2195655−508404)/4000=421.81275`。 | 原报 `per_bar_cyc=55.938→421.813 cyc/barrier`。双 CTA cluster 同步比块内同步多 **365.875 cyc/barrier**。差值包含普通 launch 与 cluster launch 的配置变化，仅适用这两个作用域及工况。探针 151–166、217–223、519–561 行。 |
| **R1B-GRID-148 / R1B-GRID-2368** · 95、110 | 协作启动，`occ=16`，最多 2368 CTA。开、关 `grid.sync()` 两相各 3200 轮，每轮一条 FMA。每相 3 次，各取 Event 最快轮，再取该轮 CTA 循环周期中位。`(7824635−502925)/3200→2288.03`，`(38528245−756592)/3200→11803.64`，原字段 `per_bar_cyc`，单位 cyc/barrier。 | 从 148 增至 2368 个参与块，周期增量约 **9515.61 cyc/barrier**。另用两相整核 `(bar_us−nobar_us)/3200` 得 `(3856.67−254.94)/3200→1.1255`、`(18968.35−602.05)/3200→5.7395 µs/barrier`，增加约 **4.614 µs/barrier**。微秒有自己的 Event 分子，LOCAL 的选轮规则亦不同。探针 87–103、416–422、432–502 行。 |

## MMA 与 TMA · 每个 burst 的均摊和新增一条的差分

下述打印表及后文 carveout 表均已存入 Athanor 固定 Git 对象的 `evidence/untracked/measured_build5/`。`evidence/link.jsonl:152–153,159` 可核文件摘要。`evidence/untracked/memory_scripts/run_s5_fast.sh:7–14,21–25` 关联 GPU5、输出名和参数。三份 stdout 均无卡名和时间。2026-08-12 的 B300/sm_103a 是作者平台标签。只有 MMA 段另有 14:41:22 的 KEEP 记录。TMA、carveout 缺对应的干净运行窗口，其中一次 carveout 在启动前已中止。见 `sources/memory/results/sched5_gpu_log.jsonl:4,6` 与 `sources/compute/mma_shape_ext-b300-2026-08-12.yaml:16–27,74–83`。

**MMA 可刊三条相邻差分。** 一 CTA × 256 线程，单个 warp 的 lane 0 发 `tcgen05.mma.kind::f8f6f4`，M128N128K32，fresh-write，轮转 4 个 TMEM 槽。预热一条并等完成。令 `C(R)` 为发起线程的 `clock64` 差，区间包住所有 burst、每个 burst 末尾的 commit 和等待，以及结束读钟前的 fence。每个 burst 内的 R 条 MMA 连续发出。原表标题称计时区无 commit/wait，边界以 `evidence/probes/arch/issue_slot_probe.cu:77–104` 的两次读钟为据。`nrep=1500` 由同日实验表第 10 行及采集参数配对，stdout 未打印该参数。下表取 `issueslot.txt:4–9` 的 `cyc/burst`、`cyc/mma`、`Δ vs 前一档`。首档的差分原打印为 0.00 占位。三列按探针 113–126、141–155 行计算。

| ID 与原始行 | R | `p(R)=C(R)/1500`（cyc/burst） | `p(R)/R`（cyc/MMA） | `[p(R)−p(R前)]/(R−R前)`（cyc/新增 MMA） |
| --- | ---: | ---: | ---: | ---: |
| 差分起点 · 6 | 1 | 274.9 | 274.89 | — |
| **R1B-MMA-R2** · 7 | 2 | 320.4 | 160.21 | **45.53** |
| **R1B-MMA-R3** · 8 | 3 | 366.9 | 122.31 | **46.51** |
| **R1B-MMA-R4** · 9 | 4 | 412.4 | 103.11 | **45.50** |

**45.51 仅入冲突注。** `sources/memory/results/mma_shape_ext.jsonl:10` 同时给出 `m_slope_cyc=45.51` 和 `m_slope_points=[45.53,46.51,45.50]`。三段各新增一条，等权和为 137.54，除以 **3** 约为 **45.8467 cyc/MMA**，只作摘要校核。若从已舍入的均摊列反推最后一段，`4×103.11−3×122.31=45.51`，而探针对舍入前的 `p` 求差，原报 45.50。stdout 未列各档整数总周期或逐 burst 样本，45.51 的汇总规则待证。同日 YAML 61–66 行称“均值 45.5”，8 月 9 日 GPU3/4 报告则载 45.8 cyc、NREP 500/1500，且列出相同三点。45.5 随同日冲突注，45.8 仅作异日署名报告，均不增加本表的样本数。禁写单一纯发射常数或由这三点确定的队列深度。见 `sources/compute/mma_shape_ext-b300-2026-08-12.yaml:61–73`、`sources/compute/issue_slot-b300-2026-08-09.issue_cost.yaml:18–30,36–53`。

**TMA 可刊同表两种等待策略的边际成本。** 一 CTA × 128 线程，单个 warp 的 lane 0 从 1024×512 BF16 张量搬 64×32 tile（4096 B）。每格先搬一块并等完成，再以 `clock64` 圈住 3000 个 burst。令 `p(R)=总周期/3000`，每格一次累计计时。原表 `tmaissue.txt:2–5,9–10,15–16,20–22` 取 `cyc/burst` 与 `Δ(斜率)` 两列。配套 `evidence/probes/arch/tma_issue_probe.cu:32–42,52–75,78–117,125–153,155–180`。

| ID | `p(8)→p(16)` 原值（cyc/burst） | 原报 `[p(16)−p(8)]/8`（cyc/新增指令）与边界 |
| --- | ---: | --- |
| **R1B-TMA-LAG** · 9–10 | 712.2 → 1187.6 | **59.43**。8 个 barrier 轮转，复用前的等待计时，最后排空在区间外。 |
| **R1B-TMA-WAIT** · 20–21 | 942.7 → 1462.8 | **65.00**。每个 burst 就地等完成。 |

按打印斜率，即时等待比轮转多 **5.57 cyc/新增指令**。一位小数的 burst 列只够复算近似值 59.425、65.0125，原表斜率用舍入前的两档计算。该差值可用来估计这两种等待策略增加 burst 长度的代价。原表第 22 行的 `4096/65.00≈63.0 B/cyc/SM` 属逻辑 tile 字节折算。物理 DRAM 流量、独立端口发射时长均缺观测。

## 异步复制的探测时机与独立运行的时钟

**ASYNC 可刊同组四档。** 2026-08-12，Athanor GPU2，group 4、attempt 1、kept。原报 CC 10.3、148 SM，族报告标 B300，stdout 无设备名。单 CTA × 64 线程，warp 0 的 lane 0 连发 16 条 `tcgen05.cp.cta_group::1.128x256b`。warp 1 以 `dch` 次依赖 FFMA 推迟同一区域内的 4 次 32 位共享内存读。`delta` 从探测 warp 自己的起点量到延迟链后，`probe` 从此处量到读数消费，`skew` 为探测与发起 warp 的起点之差。三列均为 4000 轮的 `clock64` 差的算术平均。原件 `evidence/raw/memory/async_occupancy_raw.txt:872–874,919–921,933`、同目录 `async_occupancy_run_audit.json:38–49`、`sources/sync/async_occupancy-b300-2026-08-12.yaml:3–5`。测法 `evidence/probes/arch/async_occupancy_probe.cu:183–206,267–303,339–351,421–438,574–580`。

| ID 与原始行 | dch | delta（cyc） | skew（cyc） | probe（cyc/探测段） |
| --- | ---: | ---: | ---: | ---: |
| **R1B-ASYNC-D0** · 919 | 0 | 19.00 | 22.02 | 339.01 |
| **R1B-ASYNC-D1** · 920 | 1 | 40.00 | 22.00 | 57.03 |
| **R1B-ASYNC-D2** · 921 | 2 | 65.00 | 22.00 | 339.01 |
| **R1B-ASYNC-D60** · 933 | 60 | 1515.00 | 22.00 | 57.00 |

从 D0 到 D1 的读段缩短 **281.98 cyc**，到 D2 又增加 **281.98 cyc**。4000 轮均值呈非单调变化。第 1 组的无复制对照（同文件 49–51、63 行）应单列。第 4 组缺同次无复制对照、独立预热和逐轮样本，用这四点推单条复制的占用时间或“安全间隔”均缺依据。

**CLK 只按运行单列。** 两个 GPU2 运行前后均 CLEAN。2026-08-12 热稳态报告标 B300、CC 10.3、driver 580.105.08、nvcc 13.2.51、未锁频，运行输出无 SKU。均为 148 CTA × 128 线程，200 次迭代预热，再校准 chunk。分子是 CTA0 线程 0 的循环周期差，分母是同一 chunk 的整核 Event 时长，`f_eff_ghz=C/(chunk_ms×10⁶)`。表中 `cyc_per_iter` 已舍入，乘回迭代数仅作验算。见 `evidence/probes/arch/steady_thermal_probe.cu:30–33,81–100,137–146,192–205,218–239`、`sources/thermal/steady_thermal-b300-2026-08-12.yaml:22–32`。

| ID、运行与原输出（`evidence/raw/memory/`） | `elapsed_s` | `cyc_per_iter × iters / (chunk_ms × 10⁶)` | 原报 `f_eff_ghz` |
| --- | ---: | --- | ---: |
| **R1B-CLK-FMA** · `steady_thermal_raw_main_fma.txt:1–4,135`。每迭代 64 组 × 16 累加器 FP32 FMA | 60.0993 s | `1315.0×729288/(472.211×10⁶) ≈ 2.03090` | 2.0309 GHz |
| **R1B-CLK-MMA** · `steady_thermal_raw_main_mma2.txt:1–4,140`。每迭代 16 条 f8f6f4 MMA | 60.0474 s | `1024.0×844366/(453.923×10⁶) ≈ 1.90480` | 1.9048 GHz |

每行只代表该负载在所选时刻的一个 chunk。同目录 `steady_thermal_runs_main_fma.json:2–29,1134–1139`、`steady_thermal_runs_main_mma2.json:2–29,1262–1267` 可回到各自的 `runs[0].points[130]`、`[135]`。另批 `steady_thermal_runs_main_mma.json:26–27` 标 `contaminated.hit=true`。周期换时间按 `t_ns=C/f_GHz`，其中频率必须对应同一区间和钟域。网格设备属性 `clock_khz=2032000` 换单位为 2.032 GHz，取自 `cudaDevAttrClockRate`（`grid_sched_probe.cu:263–275`）。它和两个异次有效时钟均不能补 MMA、TMA、同步或缓存探针的同期频率。作者在 `sources/sync/grid_sched-b300-2026-08-12.yaml:861–867` 按 `2.028/1.892≈1.072` 外推张量负载的尾波耗时，原标 `confidence: null`，缺对应张量网格的 Event 原行。

## 向量读与缓存阈值

LD、CONST 的原始打印行嵌在各自表的 `provenance.clean_raw`，家族资料另标 B300，行内缺设备名、分区、运行日期、驱动及编译器。可按同一探针扫描比较，物理卡归属待定。`sources/memory/memory.md:1,72–77`、`sources/memory/gap_spec.md:30–33` 的 GPU 分工和默认设备号均不足以认卡。

| ID 与原始行 | 原值、分母和统计量 | 可刊范围及禁写项 |
| --- | --- | --- |
| **R1B-LD-V1 / R1B-LD-V4** · `sources/memory/results/global_ld.jsonl:1,3` | 相同 536870912 B 连续 FP32，592 CTA × 256 线程，`stride=1, off=0, hint=0`。每线程每次读 1 或 4 个元素并累加。先跑一遍，每次用 Event 圈一遍整核，取 30 次最短。`ms=0.39568→0.08723`，`GB/s=1356.83→6154.52`。分子 `moved=536870912` 只计读。 | 向量实现该次的有效读速率约为标量实现的 **4.536 倍**。公式为 `moved/(best_ms×10⁶)`。用已舍入的 0.08723 ms 会算出 6154.66，按原报速率反推约 0.08723197 ms，可舍入至原时间。保留原速率。`cold-DRAM` 为整理字段，NCU 另跑，最快轮缺命中层和 DRAM 字节。见 `evidence/probes/memory/global_ld_bw.cu:21–33,65–90,105–119`、`evidence/scripts/memory/drive_global_ld.py:33–46,55–68`。 |
| **R1B-CONST-2K / R1B-CONST-8K** · `sources/memory/results/constant_cache.jsonl:2–3` | `mode=uniform` 实际只启动 1 CTA × **1 线程**。32 位常量链，`wsBytes=2048→8192`，512→2048 元素，每轮 `clock64` 差除以 4096 个依赖步。30 轮取最小，`cyc_per_load=39.00→92.95 cyc/load`，无单列预热或清缓存。 | 本单线程链增大工作集后，每步多 **53.95 cyc/load**。两点无法确定跳变位置、L0C 容量、实际命中层或整 warp 广播成本。测法 `evidence/probes/memory/constant_cache.cu:14–21,45–74`。 |
| **R1B-CARVE-0 / R1B-CARVE-100** · `evidence/untracked/measured_build5/carveout.txt:2–6,14,16,20` | 1 CTA × 32 线程从同一起点走随机 32 位索引环，动态共享内存 0。每档先走 2000 步，正式链取线程 0 的 `clock64` 差除以步数（采集参数 20000，stdout 未回显）。以 `0 < cyc/load < 165` 为快档，另找首个 `cyc/load ≥ 165` 的有效慢档。共享内存偏好 0%→100%，原表的“最后快档、首个慢档”分别为 **(224, 240]、(24, 28] KB**，原单位 1 KB = 1024 B。 | 按该阈值，最后快档从 224 移至 24 KB，可用于选分块工作集。165 是程序的阈值，表首 36、293、665 cyc 是旧锚点。200 KB 只表示离散快档之差。缺逐档周期、重复分布、命中计数与本次实际分配。禁写精确 L1 容量，原表 `256−L1` 一列属推算。测法 `evidence/probes/arch/carveout_probe.cu:30–46,48–83`。 |

## clpeak · 分别比较同次 OpenCL 的 float4 与 float16

**R3A-CL-READ。** Krishnaraj Bhat 更新的两份结果随 clpeak 3.1.0（`d4fbbc9c72454a8c7fadbaf76c92f95c7c9ee545`）发布。运行自报 Release、`3.0.2-b1-17-g7c1eeaa`，测法固定在 `7c1eeaa7a6e18bd2a6233a94d0aa93661f14d8c4`。两份原 JSON 的 `devices[2].tests[9]` 为 `global_memory_bandwidth`，单位 B/s，`metrics[2].value` 是 float4，`metrics[4].value` 是 float16。R3-A 于 2026-12-03 取得定版数据，本岗从其事实切片 39–51 行复算。结果目录无单列数据许可，这里仅署名引用数值。配套源码归 clpeak 贡献者，已有 GPLv3 节选及许可。[取件与版本链](R3-A.md) · [源码许可](sources/R3-A/clpeak-GPL-3.0.txt)

| ID、同次设备与栈 | float4 原值（B/s） | float16 原值（B/s） | 同组 `float16−float4`，百分比以本行 float4 为分母 |
| --- | ---: | ---: | --- |
| **R3A-5060** · NVIDIA GeForce RTX 5060，2026-10-20 10:40:30 UTC，Linux x86_64，OpenCL 驱动 615.71.09 | 4.196461e+11 | 4.244296e+11 | **+4.7835 GB/s（+1.14%）**。本次 float16 略高。设备 958–974 行，单位 1335 行，读数 1350–1351、1360–1361 行。[原 JSON](https://github.com/krrishnarraj/clpeak/blob/d4fbbc9c72454a8c7fadbaf76c92f95c7c9ee545/results/Nvidia/GeForce_RTX_5060.json#L1328-L1364) · [同次切片](sources/R3-A/rtx5060-opencl.facts.json) |
| **R3A-M1PRO** · Apple M1 Pro，2026-10-20 12:33:15 UTC，Macintosh arm64，OpenCL 驱动原字段 `1.2 1.0` | 1.825075e+11 | 9.548494e+10 | **−87.02256 GB/s（−47.68%）**。本次流式归约可选 float4。设备 808–824 行，单位 1185 行，读数 1200–1201、1210–1211 行。[原 JSON](https://github.com/krrishnarraj/clpeak/blob/d4fbbc9c72454a8c7fadbaf76c92f95c7c9ee545/results/Apple/M1_Pro.json#L1178-L1214) · [同次切片](sources/R3-A/m1pro-opencl.facts.json) |

输入在计时前上传。每个 work-item 从该缓冲读 16 个宽度为 `w` 的 FP32 向量，归约后写一个标量。float4、float16 分别计 256、1024 B 逻辑读，写回和上传不进分子。程序用两种步长都调用后保留的全局 work-item 数 `G`，报告 `G×16×w×4/t_us×10⁶` B/s。每个宽度分别测组内步长与全网格步长，每种预热 2 次且各自同步，单次发射校准后批量发射。主机钟从首个入队前计到整批 `queue.finish()` 返回，批时长除以实际发射数，再取两种步长**较小的批均值**作 `t_us`。500000 µs 是校准目标。两份 `duration_s`（5.478137、5.030834 s）覆盖整项测试，均不能代入单次分母。[分子，原 90–122 行](sources/R3-A/global_bandwidth.cpp.part) · [计时，原 443–481 行](sources/R3-A/run_kernel.cpp.part) · [读与归约](sources/R3-A/global_bandwidth_kernels.cl.part)

**跨卡只并列。** 加宽改变每 work-item 的工作量和网格，两个偏移 kernel 还可各按工作组上限取整。设备、驱动及缓冲区按设备属性定大小的结果也可能不同。两次运行都缺实际工作集、分偏移网格、获选步长、各批实际发射数及逐次样本。同卡只刊本次有效读速率的变化，跨卡禁写同工作集速比、带宽排名或差异显著性。与 Athanor LD 的设备 Event 最短轮也无相同计时及统计分母。[缓冲大小及取整出处](R3-A.md) · [设备范围 H14、H15](R4-A.md)

## Copy 的逻辑字节与 DRAM 分母

AKA 两个脚本可刊**测法**。均缺同次卡、输入长度、缓存工况、栈版本与输出耗时。下列属于 Atrex Kernel Agent，Copyright 2026 Alibaba Group，项目 Apache 2.0。[AKA 定版选段及许可](sources/R2-A/aka.md#a03a)

| ID 与固定源码 | 可核的比较口径 |
| --- | --- |
| **A03a** · `src/aka/execution/profiling/common/measure_bandwidth_ceiling.py:69–74,98–146,157–189` | Gluon memcpy 实际复制 `N=int(请求字节/s)` 个元素。每元素 `s` B（2 B 映射 FP16），掩码覆盖尾部，通用与 HIP/CDNA3 两条实现均一读一写。先调用并同步，`do_bench` 参数 `warmup=25, rep=100`，内部时窗、次数及默认统计量须随 Triton 运行版。取 `t=time_ms/1000` 秒，原字段 `actual_bytes_rw=2Ns`、`bandwidth_tb_s=2Ns/t/10¹²`。 |
| **A03b** · `src/aka/execution/profiling/common/bench_bandwidth.py:35–62` | PyTorch BF16 `copy_` 对请求 `Q` B 分配 `floor(Q/2)` 个元素。默认预热 20 次，一对 Event 圈 100 次复制，以总时长/100 得 `t` 秒/次。原报读速率 `Q/t/10⁹` GB/s。实际单向 `2×floor(Q/2)` B，奇数请求时分子多计 1 B。仅在实际字节、操作、缓存与耗时统计已对齐时，双向逻辑 TB/s 才可按 `2×实际单向 GB/s/1000` 折算。 |

**物理 DRAM GB/s** 需同一实例、同一计时窗的 DRAM 总字节，或同层读字节与写字节之和，除以该窗纳秒数。Nsight Compute 2025.4.1 的 Device Memory 计 L2 与设备内存间的流量。相同单位不足以让 copy 的逻辑读写、LD/clpeak 的逻辑单读、TMA 的 tile 字节或另一次 replay 的计数互换。AKA `src/aka/evaluation/ncu_profile.py:53–80,94–126` 按实例、单位和持续时间取数。[NCU §2.11.5](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#device-memory)

## 其余相关测法与受限数字

| ID | 去向、缺项与原件 |
| --- | --- |
| **R1B-PTR / R1B-LAUNCH** | PTR 仅署名作者表值线索。`sources/memory/results/latency.jsonl:2,6,8` 的 `working_set_bytes/m5_latency_cyc` 为 8192/36.07、8388608/292.09、268435456/664.89（B、cyc/load）。单线程 8 B 指针链，步骤 16384、16384、33554432，周期/步分别取 10、10、3 轮最小。层级标签按工作集填写，缺原 stdout、同次设备及命中证据。LAUNCH 留主机提交与同流 Event 单核/双核/图回放测法，25 轮丢首轮取上中位。`sources/misc/pending_review.jsonl:42` 的 5.31 µs 缺与工况配对的 stdout，不能刊为启动基线。见 `evidence/probes/memory/latency.cu:12–21,56–71`、`probe_launch.cu:16–31,42–63,99–115,137–151,156–192`。 |
| **A11b / A14a** | 仅方法。AKA `plugins/micro-analysis/skills/micro-analysis/SKILL.md:18–38` 的串行依赖链与独立链分别约束依赖代价与并发吞吐，缺匹配二进制、计时窗及样本。`src/aka/execution/skills/atrex-gpu-gateway/reference/collectives.md:56–66` 的集合通信每轮取主机调用至完成同步的最慢 rank，跨轮取中位，完整缓冲字节/秒是算法带宽。以 `N` 为 rank 数，bus 口径按 allreduce 乘 `2(N−1)/N`、allgather/reduce-scatter 乘 `(N−1)/N`。缺对应规模、拓扑、样本和物理链路流量。 |
| **R1B-MODEL / R1B-SYN** | `sources/compute/pipe_occupancy-derived-b300-2026-08-09.yaml:21–36` 用每条指令 1024 B/warp 除以假设的 177.5 B/cyc/SM，得 5.77 cyc，属模型，原标 `refuted`，仅归 Hardware 假设史。`sources/misc/example.synthetic.jsonl:1–7` 自标构造数据，剔除。两项均不增加微测观察数。 |
