# 各发射条件下的 LD_GLOBAL_V4

选择指令和活动 warp 后，先核独立累加器、掩码和共存负载。op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。循环回边中的代价包括控制指令。 [返回主题](instructions.md#units-ld-global-v4) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：执行单元=LSU(global)；被测指令=LD_GLOBAL_V4；格式=b32x4；谓词=all-32-lane；探针=compute_units_ext.cu；驱动脚本=drive_compute_units_ext.py；GPU=1。

**table**

固定条件：未列计时窗；共跑=exclusive；阶段=table。

| 原操作、窗口与状态 | 操作数、并发及工作集 | throughput_op_per_cyc_sm (op/cyc/SM) | elem_per_cyc_sm (elem/cyc/SM) | issue_occupancy_cyc_per_unit_per_warp (cyc/unit/warp) | cyc_per_loop_instr (cyc/loop-instr) | 该工况的其他量 | 授权查询 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="v-95228de176a8"></a>LD_GLOBAL_V4<br>measured；接近平稳吞吐 | 线程=1024；掩码=0xffffffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]；调度器=[0, 1, 2, 3]；独立累加器=8；依赖=all-independent | 7.987 | 31.948 | 128.2101 | 18.3157 | — | `get c:compute_units_ext/13c0bdf9` · [未报告字段](#missing-ffcd7ad0dcf9) |
| <a id="v-be18870b5746"></a>LD_GLOBAL_V4<br>measured；斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=64；依赖=all-independent | 1.992 | 7.968 | 14.7555 | 2.6161 | fit/slope_cyc_per_warp_instr=14.7555 cyc/warp-instr；fit/intercept_cyc=120.773 cyc；fit/r2=0.96059 R²；fit/points_nacc_vs_cyc_per_iter/0/0=8 independent accumulators；fit/points_nacc_vs_cyc_per_iter/0/1=229.7408 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/1/0=16 independent accumulators；fit/points_nacc_vs_cyc_per_iter/1/1=296.4672 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/2/0=32 independent accumulators；fit/points_nacc_vs_cyc_per_iter/2/1=699.424 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/3/0=64 independent accumulators；fit/points_nacc_vs_cyc_per_iter/3/1=1028.1216 cyc/iteration；fit/physical_floor=1.0 cyc/warp-instr | `get c:compute_units_ext/1758f36b` · [未报告字段](#missing-ffcd7ad0dcf9) |
| <a id="v-03b10ce6858c"></a>LD_GLOBAL_V4<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=1；依赖=single-chain (slope-fit) | — | — | — | — | fit/r2=0.99307 R²；fit/slope_cyc_per_op=7.1859 cyc/op；fit/intercept_loop_overhead_cyc=59.394 cyc；fit/points_chain_vs_cyc_per_iter/0/0=4 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/0/1=96.1436 cyc/iteration；fit/points_chain_vs_cyc_per_iter/1/0=8 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/1/1=113.1376 cyc/iteration；fit/points_chain_vs_cyc_per_iter/2/0=16 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/2/1=165.9744 cyc/iteration；fit/points_chain_vs_cyc_per_iter/3/0=32 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/3/1=293.4752 cyc/iteration | `get c:compute_units_ext/3885d30a` · [未报告字段](#missing-041ef29d8686) |
| <a id="v-63edae5473c2"></a>LD_GLOBAL_V4<br>measured | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=64；依赖=all-independent | 6.7 | 26.801 | 19.104 | 3.1111 | — | `get c:compute_units_ext/81639934` · [未报告字段](#missing-ffcd7ad0dcf9) |

**共存负载**

固定条件：未列计时窗；measured；LD_GLOBAL_V4；独立累加器=8；依赖=all-independent；阶段=coex。

同一格的值依表头顺序排列。— 表示该工况未给此项。

| 操作数、并发及工作集 | throughput_op_per_cyc_sm (op/cyc/SM) / issue_occupancy_cyc_per_unit_per_warp (cyc/unit/warp) / 共存/solo_cyc_per_unit (cyc/unit) | 共存/coex_cyc_per_unit (cyc/unit) / 共存/degradation_x (ratio) / 共存/solo_op_per_cyc_sm (op/cyc/SM) | 共存/coex_op_per_cyc_sm (op/cyc/SM) / 共存/window_overlap (ratio) / 共存/summed_vs_best_solo (ratio) | 授权查询 |
| --- | --- | --- | --- | --- |
| <a id="v-cc37fab4213a"></a>线程=128；掩码=0xe；活动 warp=[1, 2, 3]；调度器=[1, 2, 3]；共跑=with FFMA (A1s0_B3s123) | 3.669 / 26.1666 / 26.1675 | 26.1666 / 0.9999656061908856 / 3.669 | 3.669 / 0.976 / 1.329679216461497 | `get c:compute_units_ext/40c052de` · [未报告字段](#missing-6cdb5927fe77) |
| <a id="v-e50994494c38"></a>线程=256；掩码=0xf0；活动 warp=[4, 5, 6, 7]；调度器=[0, 1, 2, 3]；共跑=with FFMA (A4s0123_B4s0123) | 4.351 / 29.4193 / 26.1758 | 29.4193 / 1.1239121631430558 / 4.89 | 4.351 / 0.959 / 1.0029880254319157 | `get c:compute_units_ext/7dc6741a` · [未报告字段](#missing-6cdb5927fe77) |
| <a id="v-34f82a859a19"></a>线程=512；掩码=0x1110；活动 warp=[4, 8, 12]；调度器=[0]；共跑=with FFMA (A1s0_B3s0) | 2.609 / 36.7983 / 30.4663 | 36.7983 / 1.2078361993415674 / 3.151 | 2.609 / 0.849 / 0.9200898876404495 | `get c:compute_units_ext/b44e3011` · [未报告字段](#missing-6cdb5927fe77) |

## 执行旁证与缺项

共同值：启动资源/spill_bytes = 0 B。

| 对应工况 | 状态 | 启动资源/regs_per_thread (reg32/thread) | 启动资源/threads (count) | 启动资源/regs_used_of_65536 (reg32) | sass/loop_instr_total (code instruction count) | sass/target_opcode_in_backedge (code instruction count) | sass/expected (code instruction count) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="v-5e5f7258ff8c"></a>`get c:compute_units_ext/13c0bdf9` · [未报告字段](#missing-ffcd7ad0dcf9) | 核验 | 34 | 1024 | 34816 | 56 | 8 | 8 |
| <a id="v-465785337a93"></a>`get c:compute_units_ext/1758f36b` · [未报告字段](#missing-ffcd7ad0dcf9) | 核验 | 96 | 32 | 3072 | 393 | 64 | 64 |
| <a id="v-48ea8b49c4c4"></a>`get c:compute_units_ext/3885d30a` · [未报告字段](#missing-041ef29d8686) | 核验 | 20 | 32 | 640 | 75 | 1 | 32 |
| <a id="v-8b2091857b8a"></a>`get c:compute_units_ext/40c052de` · [未报告字段](#missing-6cdb5927fe77) | 核验 | 42 | 128 | 5376 | — | — | — |
| <a id="v-d8dee35dca75"></a>`get c:compute_units_ext/7dc6741a` · [未报告字段](#missing-6cdb5927fe77) | 核验 | 42 | 256 | 10752 | — | — | — |
| <a id="v-81db7cc2932b"></a>`get c:compute_units_ext/81639934` · [未报告字段](#missing-ffcd7ad0dcf9) | 核验 | 96 | 128 | 12288 | 393 | 64 | 64 |
| <a id="v-3785b74f31db"></a>`get c:compute_units_ext/b44e3011` · [未报告字段](#missing-6cdb5927fe77) | 核验 | 42 | 512 | 21504 | — | — | — |

## 哪些字段在所选工况缺测

| 操作 | 这些工况未给的字段 | 对应工况数 |
| --- | --- | --- |
| <a id="missing-ffcd7ad0dcf9"></a>LD_GLOBAL_V4 | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |
| <a id="missing-041ef29d8686"></a>LD_GLOBAL_V4 | coexist_degradation、cyc_per_loop_instr、elem_per_cyc_sm、issue_occupancy_cyc_per_unit_per_warp、latency_cyc、pct_of_structural_limit、throughput_op_per_cyc_sm 为 null | 1 |
| <a id="missing-6cdb5927fe77"></a>LD_GLOBAL_V4 | cyc_per_loop_instr、elem_per_cyc_sm、latency_cyc、pct_of_structural_limit、sass/confirmed、共存/neutral_control_x、共存/over_control_x 为 null | 3 |
