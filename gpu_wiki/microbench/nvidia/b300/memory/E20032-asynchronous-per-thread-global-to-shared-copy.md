# E20032 每线程 cp.async 的载荷与时窗

1 GiB、4 stages、best-of-N 的同步、ca、cg、TMA 各为 3589/5666/5744/5476 GB/s。另一组冷 DRAM 实验使用 8 KiB tile、每线程两次 16 B、4 stages，相同配置的两次记录为 6119.45 和 6181.85 GB/s。

**宽度、cache policy 和 stage 如何改变 global→shared 有效带宽？**

<a id="moved-bytes-and-time"></a>

## 用实际搬运分子还原冷工作集的 cp.async 速率

B300 冷工作集大于 L2，592 CTA × 256 线程、64 tiles/CTA、8 KiB/tile、四级 `.cg`、16 B 对齐。每线程两次 16 B，每一遍满 warp 搬 512 B。以下两行是同一配置的两次记录，每次的逻辑载荷均为 **592 × 64 × 8192 = 310378496 B**。

| 原报整核 ms | 用印出 ms 重算的十进制 GB/s | 原报 GB/s | 同条记录另列的占用率 | LDGSTS / 其中 bypass 计数 |
| ---: | ---: | ---: | ---: | ---: |
| 0.05072 | 6119.45 | 6119.45 | 47.25% | 303104 / 303104 |
| 0.05021 | 6181.61 | 6181.85 | 46.56% | 303104 / 303104 |

整核带宽按有效字节除各自的毫秒数，差额来自印出时长的精度。计数栏各次均报 303104，但 303104 × 512 B 只有 155189248 B。记录未说明可将这些计数折合整核流量的采样域和归一化。改变一个配置量时，四级 `.ca` 为 5189.58 GB/s，两级 `.cg` 为 5702.13 GB/s，四级 `.cg` 的 tile 减半则为 4536.64 GB/s。[固定 64 KiB 在途/SM 的 LDGSTS 与 TMA 整核比较](E20004-ldgsts-and-tma-pipeline-bandwidth.md#ldgsts-tma) · [四种配置及其中一次四级 .cg 的计数](E20032-cold-load-counts.tsv)

<a id="cp-async-legacy-variants"></a>

## cp async legacy · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `cp.async` | 作者未给 | bandwidth-deep=6953 GB/s [GB/s] |
| `cp.async.ca.shared.global` | 作者未给 | l1-hit=96.88 percent [percent] |
| `cp.async.cg.shared.global` | 作者未给 | bandwidth=5744 GB/s [GB/s] |
| `cp.async-vs-tma` | 作者未给 | small-tile=1.4 x [x] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `cp.async-vs-tma` | 实测 small-tile 1.4 x | 旁证 · clock64 timing (d_small_load_overhead) · 8 KB 单次传输 TMA 1321 cyc、cp.async 1813 cyc，两者描述符与对齐条件不同。 |
| `cp.async.ca.shared.global` | 实测 l1-hit 96.88 percent | 旁证 · ncu (b_ca_cg_l1) · 重读时 .ca 的 L1 hit 为 96.88%，L2 读约 57.8K sector，.cg 约 1.23M sector，由 L2 命中。 |
| `cp.async.cg.shared.global` | 实测 bandwidth 5744 GB/s | 旁证 · timing best-of-N (E1) · 1 GiB、4 stages 的带宽，同步/ca/cg/TMA 分别为 3589/5666/5744/5476 GB/s。 |
| `cp.async` | 实测 bandwidth-deep 6953 GB/s | — |

<a id="cp-async-legacy"></a>

## cp async legacy：按拼法选择计量窗口

比较 cp.async.ca 和 .cg 前要核 L1 路径、向量宽度、stage 深度和等待点，这些条件会同时改变有效延迟与带宽。

<a id="cp-async-legacy-machine-code"></a>

## cp async legacy · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| .ca 的拷贝宽度可取 4、8、16 B。 | ptxas，编译可接受性 |
| .cg 拷贝宽度为 16 B。 | ptxas，编译可接受性 · dimensions=[16B] |
| 第四参数给出有效源字节，少于拷贝宽度时尾部填零。 | ptxas + run，编译可接受性、运行返回/正确性 |
| commit_group、wait_group、wait_all 以及两种 mbarrier arrive 形式均通过汇编。 | ptxas，编译可接受性 |
| .ca 的三个宽度分别生成 LDGSTS.E、.64、.128，.cg16 带 BYPASS。 | SASS cuobjdump，SASS 静态检查 |
| 给 16 B 形式传入有效长度后在 SASS 中出现 ZFILL。 | SASS cuobjdump，SASS 静态检查 |
| .ca 和 .cg 的同宽指令差在 L1 BYPASS，group 数由 SB0 管理。 | SASS cuobjdump，SASS 静态检查 |
| 全局到共享的 LDGSTS 不使用中间数据寄存器，同步拷贝的 LDG/STS 需要中间寄存器。 | SASS + negative-control (b_datapath_sass)，SASS 静态检查、负对照 |
| sm_103a 汇编器接收集成 cp.async 到 CTA mbarrier 的 arrive 与 .noinc。 | ptxas compile-legality，编译可接受性 · gpu=[sm_103a] |

<a id="cp-async-legacy-invalid-inputs"></a>

## cp async legacy · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| 目的地址空间为 shared，global 目的在汇编时失败。 | ptxas，编译可接受性 |
| 非法宽度汇编拒绝，cg16 的目的未对齐会在运行时出错。 | ptxas + run (f_unalign)，编译可接受性、运行返回/正确性 · dimensions=[16B] |
| 128 KB、从末发 group 反向读的探针中，等待深度过大连续 200 次失败。 | negative-control (f_error_modes)，负对照 · dimensions=[128KB] |
| 扩大窗口后省略 wait 的 200 次均失败，wait_all 加 CTA 同步的对照通过。 | negative-control (f_error_modes)，负对照 |

<a id="cp-async-legacy-dependency-latency"></a>

## cp async legacy · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| commit 推进 SB0 scoreboard，wait_group N 等待计数降至 N，wait_all 等至 0。 | SASS cuobjdump，SASS 静态检查 · 完成往返 |
| 同一 mbarrier 的 bytes 与 arrival 维度可分别等待 bulk 拷贝和 .noinc 的普通 cp.async。 | random verify (c_unified_barrier)，随机输入/种子、运行返回/正确性 · 完成往返 |

<a id="cp-async-legacy-operands-and-participants"></a>

## cp async legacy · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| 2/3/4/6/8 个 stage 分别用 wait_group(STAGES−1) 均通过随机数据检查。 | random verify (b_pipeline)，随机输入/种子、运行返回/正确性 · [STAGES=2/3/4/6/8]，workload=[STAGES=2/3/4/6/8] |
| 重读时 .ca 的 L1 hit 为 96.88%，L2 读约 57.8K sector，.cg 约 1.23M sector，由 L2 命中。 | ncu (b_ca_cg_l1)，NCU 计数器 · workload=[tile re]，timing=[ncu] |
| 四种合法 ca/cg 宽度的逐字节填零对照全部正确。 | random cell verify (b_zfill)，随机输入/种子、逐元素/位对照、运行返回/正确性 · dimensions=[4B, 8B] |
| 以全源数据作反例，四组分别约半数字节不符，能检测 zfill。 | negative-control (b_zfill)，负对照 |
| 默认 mbarrier arrive 自增期望到达数，预先计数的协议需配 .noinc，否则可能不翻相。 | run (c_mbar_arrive)，运行返回/正确性 · 完成往返 |
| commit/wait 使用 SB0，跨 warp 或需统一 TMA 完成时可选共享内存中的 mbarrier。 | analysis of 实测，方法类别见本行报告方法/试验名 · workload=[warp handoff] |
| 从 4096 随机索引抓取 3000 行，每行 512 B，结果校验通过。 | random verify (d_gather)，随机输入/种子、运行返回/正确性 · dimensions=[512B] |
| 8192 token、8 个专家，每 token 512 B 的按专家重排校验通过。 | random verify (d_moe_permute)，随机输入/种子、运行返回/正确性 · dimensions=[512B] |
| cp.async 接 ldmatrix 再做 m16n8k16 mma.sync，128 个结果与 CPU 全部匹配。 | random verify (d_cpasync_mma)，随机输入/种子、运行返回/正确性 · [m16n8k16] |
| NCU 的 LSU 指令占比 ca/cg 约 23%、TMA 约 3.7%，各自 DRAM 利用约 74%。 | ncu (e4_contention)，NCU 计数器 · timing=[ncu] |
| mbarrier 期望到达数与实际到达数不匹配，try_wait 挂起。 | run，运行返回/正确性 |
| 把有效长度 16 B 错报为 8 B 导致末 8 B 清零，共丢 2048 B。 | deterministic negative-control (badsrc)，负对照 · dimensions=[8B, 2048B] |
| 小 tile 顺序读的 200 轮没有暴露竞态，该负例不足以验证同步安全性。 | negative-control comparison，负对照 · workload=[tile forward] |

<a id="cp-async-legacy-issue-rate"></a>

## cp async legacy · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 8 KB 单次传输 TMA 1321 cyc、cp.async 1813 cyc，两者描述符与对齐条件不同。 | clock64 timing (d_small_load_overhead)，clock64 计时、运行前后计时 · timing=[clock64]，dimensions=[8KB, 64B] |
| 1 GiB、4 stages 的带宽，同步/ca/cg/TMA 分别为 3589/5666/5744/5476 GB/s。 | timing best-of-N (E1)，运行前后计时 · [STAGES=4]，workload=[STAGES=4]。以同一工作集和流水深度比较四条路径。 |
| 该探针用 2/3/4/6/8/12 stages 得到 3746/4709/5701/5777/5825/6953 GB/s，GPU3 复测未再现 st12 最优，保留为原探针观测。 | timing (e2_depth_sweep)，运行前后计时、参数扫量 · [STAGES=12]，workload=[STAGES depth, STAGES=12]。最后一个数字是 12 stages 的实测 GB/s。 |

<a id="cp-async-conditions"></a>

## cp async · 测量与输入条件

一次搬运的线宽、cache 形态、stage 数和 wait group 决定热窗口。

共同输入：grid=592，block=256，nTilesPerCTA=64，格式=byte-agnostic，访问模式=contiguous，执行单元=LSU(LDGSTS)，稀疏性=dense。

固定条件：工况未给具体计时边界，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| cp.async.cg.shared.global(16B/LDGSTS.BYPASS.128b) · ["LDGSTS.E","LDGSTS.E.64","LDGSTS.E.128","LDGSTS.E.BYPASS.128"] · DRAM→SMEM(cp.async) / cold-DRAM(>L2) / load(g→smem) / cg/L1-bypass · stages=2，smem_bytes=16400，occ_pct=47.57，tile_bytes=8192，cp_size_B=16，chunks_per_thread=2，对齐=16B | 事务大小 (B) = 512；带宽 (GB/s) = 5702.13；sectors/request (sector/request) = 0.0 | 占用率 (%) = 47.57；SASS measured_ldgsts_inst (count) = 303104.0；SASS measured_bypass_inst (count) = 303104.0 |
| cp.async.ca.shared.global(16B/LDGSTS.128b) · ["LDGSTS.E","LDGSTS.E.64","LDGSTS.E.128","LDGSTS.E.BYPASS.128"] · DRAM→SMEM(cp.async) / cold-DRAM(>L2) / load(g→smem) / ca/L1-cache · stages=4，smem_bytes=32784，occ_pct=44.28，tile_bytes=8192，cp_size_B=16，chunks_per_thread=2，对齐=16B | 事务大小 (B) = 512；带宽 (GB/s) = 5189.58；sectors/request (sector/request) = 16.0 | 占用率 (%) = 44.28；SASS measured_ldgsts_inst (count) = 303104.0；SASS measured_bypass_inst (count) = 0.0 |
| cp.async.cg.shared.global(16B/LDGSTS.BYPASS.128b) · ["LDGSTS.E","LDGSTS.E.64","LDGSTS.E.128","LDGSTS.E.BYPASS.128"] · DRAM→SMEM(cp.async) / cold-DRAM(>L2) / load(g→smem) / cg/L1-bypass · stages=4，smem_bytes=131088，occ_pct=12.47，tile_bytes=32768，cp_size_B=16，chunks_per_thread=8，对齐=16B | 事务大小 (B) = 512；带宽 (GB/s) = 4604.48；sectors/request (sector/request) = 0.0 | 占用率 (%) = 12.47；SASS measured_ldgsts_inst (count) = 1212416.0；SASS measured_bypass_inst (count) = 1212416.0 |
| cp.async.cg.shared.global(16B/LDGSTS.BYPASS.128b) · ["LDGSTS.E","LDGSTS.E.64","LDGSTS.E.128","LDGSTS.E.BYPASS.128"] · DRAM→SMEM(cp.async) / cold-DRAM(>L2) / load(g→smem) / cg/L1-bypass · stages=4，smem_bytes=32784，occ_pct=46.56，tile_bytes=8192，cp_size_B=16，chunks_per_thread=2，对齐=16B | 事务大小 (B) = 512；带宽 (GB/s) = 6181.85；sectors/request (sector/request) = 0.0 | 占用率 (%) = 46.56；SASS measured_ldgsts_inst (count) = 303104.0；SASS measured_bypass_inst (count) = 303104.0 |
| cp.async.ca.shared.global(16B/LDGSTS.128b) · ["LDGSTS.E","LDGSTS.E.64","LDGSTS.E.128","LDGSTS.E.BYPASS.128"] · DRAM→SMEM(cp.async) / cold-DRAM(>L2) / load(g→smem) / ca/L1-cache · stages=4，smem_bytes=32784，occ_pct=44.34，tile_bytes=8192，cp_size_B=16，chunks_per_thread=2，对齐=16B | 事务大小 (B) = 512；带宽 (GB/s) = 5178.5；sectors/request (sector/request) = 16.0 | 占用率 (%) = 44.34；SASS measured_ldgsts_inst (count) = 303104.0；SASS measured_bypass_inst (count) = 0.0 |
| cp.async.cg.shared.global(16B/LDGSTS.BYPASS.128b) · ["LDGSTS.E","LDGSTS.E.64","LDGSTS.E.128","LDGSTS.E.BYPASS.128"] · DRAM→SMEM(cp.async) / cold-DRAM(>L2) / load(g→smem) / cg/L1-bypass · stages=1，smem_bytes=8208，occ_pct=48.59，tile_bytes=8192，cp_size_B=16，chunks_per_thread=2，对齐=16B | 事务大小 (B) = 512；带宽 (GB/s) = 4157.45；sectors/request (sector/request) = 0.0 | 占用率 (%) = 48.59；SASS measured_ldgsts_inst (count) = 303104.0；SASS measured_bypass_inst (count) = 303104.0 |
| cp.async.ca.shared.global(4B/LDGSTS.32b) · ["LDGSTS.E","LDGSTS.E.64","LDGSTS.E.128","LDGSTS.E.BYPASS.128"] · DRAM→SMEM(cp.async) / cold-DRAM(>L2) / load(g→smem) / ca/L1-cache · stages=4，smem_bytes=32784，occ_pct=41.52，tile_bytes=8192，cp_size_B=4，chunks_per_thread=8，对齐=4B | 事务大小 (B) = 128；带宽 (GB/s) = 2344.53；sectors/request (sector/request) = 4.0 | 占用率 (%) = 41.52；SASS measured_ldgsts_inst (count) = 1212416.0；SASS measured_bypass_inst (count) = 0.0 |
| cp.async.cg.shared.global(16B/LDGSTS.BYPASS.128b) · ["LDGSTS.E","LDGSTS.E.64","LDGSTS.E.128","LDGSTS.E.BYPASS.128"] · DRAM→SMEM(cp.async) / cold-DRAM(>L2) / load(g→smem) / cg/L1-bypass · stages=4，smem_bytes=16400，occ_pct=43.06，tile_bytes=4096，cp_size_B=16，chunks_per_thread=1，对齐=16B | 事务大小 (B) = 512；带宽 (GB/s) = 4536.64；sectors/request (sector/request) = 0.0 | 占用率 (%) = 43.06；SASS measured_ldgsts_inst (count) = 151552.0；SASS measured_bypass_inst (count) = 151552.0 |
| cp.async.cg.shared.global(16B/LDGSTS.BYPASS.128b) · ["LDGSTS.E","LDGSTS.E.64","LDGSTS.E.128","LDGSTS.E.BYPASS.128"] · DRAM→SMEM(cp.async) / cold-DRAM(>L2) / load(g→smem) / cg/L1-bypass · stages=4，smem_bytes=65552，occ_pct=33.17，tile_bytes=16384，cp_size_B=16，chunks_per_thread=4，对齐=16B | 事务大小 (B) = 512；带宽 (GB/s) = 5564.73；sectors/request (sector/request) = 0.0 | 占用率 (%) = 33.17；SASS measured_ldgsts_inst (count) = 606208.0；SASS measured_bypass_inst (count) = 606208.0 |
| cp.async.cg.shared.global(16B/LDGSTS.BYPASS.128b) · ["LDGSTS.E","LDGSTS.E.64","LDGSTS.E.128","LDGSTS.E.BYPASS.128"] · DRAM→SMEM(cp.async) / cold-DRAM(>L2) / load(g→smem) / cg/L1-bypass · stages=4，smem_bytes=32784，occ_pct=47.25，tile_bytes=8192，cp_size_B=16，chunks_per_thread=2，对齐=16B | 事务大小 (B) = 512；带宽 (GB/s) = 6119.45；sectors/request (sector/request) = 0.0 | 占用率 (%) = 47.25；SASS measured_ldgsts_inst (count) = 303104.0；SASS measured_bypass_inst (count) = 303104.0 |
| cp.async.cg.shared.global(16B/LDGSTS.BYPASS.128b) · ["LDGSTS.E","LDGSTS.E.64","LDGSTS.E.128","LDGSTS.E.BYPASS.128"] · DRAM→SMEM(cp.async) / cold-DRAM(>L2) / load(g→smem) / cg/L1-bypass · stages=8，smem_bytes=65552，occ_pct=28.82，tile_bytes=8192，cp_size_B=16，chunks_per_thread=2，对齐=16B | 事务大小 (B) = 512；带宽 (GB/s) = 5131.92；sectors/request (sector/request) = 0.0 | 占用率 (%) = 28.82；SASS measured_ldgsts_inst (count) = 303104.0；SASS measured_bypass_inst (count) = 303104.0 |
| cp.async.ca.shared.global(8B/LDGSTS.64b) · ["LDGSTS.E","LDGSTS.E.64","LDGSTS.E.128","LDGSTS.E.BYPASS.128"] · DRAM→SMEM(cp.async) / cold-DRAM(>L2) / load(g→smem) / ca/L1-cache · stages=4，smem_bytes=32784，occ_pct=41.23，tile_bytes=8192，cp_size_B=8，chunks_per_thread=4，对齐=8B | 事务大小 (B) = 256；带宽 (GB/s) = 3933.22；sectors/request (sector/request) = 8.0 | 占用率 (%) = 41.23；SASS measured_ldgsts_inst (count) = 606208.0；SASS measured_bypass_inst (count) = 0.0 |
| cp.async.cg.shared.global(16B/LDGSTS.BYPASS.128b) · ["LDGSTS.E","LDGSTS.E.64","LDGSTS.E.128","LDGSTS.E.BYPASS.128"] · DRAM→SMEM(cp.async) / cold-DRAM(>L2) / load(g→smem) / cg/L1-bypass · stages=12，smem_bytes=98320，occ_pct=24.31，tile_bytes=8192，cp_size_B=16，chunks_per_thread=2，对齐=16B | 事务大小 (B) = 512；带宽 (GB/s) = 5041.23；sectors/request (sector/request) = 0.0 | 占用率 (%) = 24.31；SASS measured_ldgsts_inst (count) = 303104.0；SASS measured_bypass_inst (count) = 303104.0 |

<a id="cp-async-missing-fields"></a>

## cp async · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| cp.async.cg.shared.global(16B/LDGSTS.BYPASS.128b)、cp.async.ca.shared.global(16B/LDGSTS.128b)、cp.async.ca.shared.global(4B/LDGSTS.32b)、cp.async.ca.shared.global(8B/LDGSTS.64b) | latency_cyc、sector_util_pct 为 null | 13 |

<a id="copy-pipeline"></a>

## 每线程搬运流水

旧 1 GiB、4 stages、best-of-N 的 cg 为 5744 GB/s。8 KiB tile 的冷 DRAM 对照另见[相同四级 .cg 配置的两次整核观察](#moved-bytes-and-time)。

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| cp async legacy | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| cp async legacy | 按 copy 大小、补零、提交组、等待组和 L1 旁路解释传统 cp.async。 [sm_103a, CUDA 13.2, ncu 2026.1, compute_103a]，[10.3, 148 SM, 126.5MB, 227KB, 13.2, 2026.1] |
| cp async legacy | 原页此处自报本族范围内无另列缺项。 |
| cp async legacy | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |
| memory | cg16 的 tile 和 stage 共同决定使用的 SMEM 和带宽，8 KB、592 CTA 的 st4 高于 st12。 归入 cp_async。 |
| 交叉测量 | 2335 GB/s 的标量 store 和超 6 TB/s 的 STG.E.128 有不同适用核。 8 KB tile 的 cp.async 深流水受限于动态 SMEM。 |
| 交叉测量 | CSV 中 st 与深 cp.async 的标签/方差需结合受测项重新解释。 |

[E20032 cp async legacy · 助记符、SASS 与时间窗](#cp-async-legacy-variants) · [E20032 cp async · 测量与输入条件](#cp-async-conditions)

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md)
