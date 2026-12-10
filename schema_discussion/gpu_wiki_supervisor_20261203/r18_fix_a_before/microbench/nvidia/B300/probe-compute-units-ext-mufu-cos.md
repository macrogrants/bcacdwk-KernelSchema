# 各发射条件下的 MUFU.COS

选择指令和活动 warp 后，先核独立累加器、掩码和共存负载。op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。循环回边中的代价包括控制指令。 [返回主题](instructions.md#units-mufu-cos) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：执行单元=SFU(MUFU)；被测指令=MUFU.COS；格式=fp32；共跑=exclusive；谓词=all-32-lane；探针=compute_units_ext.cu；驱动脚本=drive_compute_units_ext.py；GPU=1；阶段=table。

固定条件：未列计时窗；measured。

| 原操作、窗口与状态 | 操作数、并发及工作集 | throughput_op_per_cyc_sm (op/cyc/SM) | elem_per_cyc_sm (elem/cyc/SM) | issue_occupancy_cyc_per_unit_per_warp (cyc/unit/warp) | cyc_per_loop_instr (cyc/loop-instr) | 该工况的其他量 | 授权查询 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="v-065a7acd59c1"></a>MUFU.COS | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=64；依赖=all-independent | 14.026 | 14.026 | 9.126 | 4.4585 | — | `get c:compute_units_ext/78f7fbf5` · [未报告字段](#missing-773bda5112bd) |
| <a id="v-f7ca20e3ad27"></a>MUFU.COS<br>斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=64；依赖=all-independent | 3.506 | 3.506 | 8.9794 | 4.4585 | fit/slope_cyc_per_warp_instr=8.9794 cyc/warp-instr；fit/intercept_cyc=9.645 cyc；fit/r2=0.99998 R²；fit/points_nacc_vs_cyc_per_iter/0/0=8 independent accumulators；fit/points_nacc_vs_cyc_per_iter/0/1=82.004 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/1/0=16 independent accumulators；fit/points_nacc_vs_cyc_per_iter/1/1=152.0064 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/2/0=32 independent accumulators；fit/points_nacc_vs_cyc_per_iter/2/1=298.032 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/3/0=64 independent accumulators；fit/points_nacc_vs_cyc_per_iter/3/1=584.064 cyc/iteration；fit/physical_floor=1.0 cyc/warp-instr | `get c:compute_units_ext/83619d00` · [未报告字段](#missing-773bda5112bd) |
| <a id="v-ce5142b942bc"></a>MUFU.COS<br>接近平稳吞吐 | 线程=1024；掩码=0xffffffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]；调度器=[0, 1, 2, 3]；独立累加器=8；依赖=all-independent | 15.979 | 15.979 | 64.0851 | 26.9832 | — | `get c:compute_units_ext/9ebdace4` · [未报告字段](#missing-773bda5112bd) |
| <a id="v-d337980d480f"></a>MUFU.COS<br>依赖链 · 斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=1；依赖=single-chain (slope-fit) | 1.337 | 1.337 | 23.9379 | 11.433 | fit/r2=1.0 R²；latency_cyc=24.0 cyc；fit/slope_cyc_per_op=24.0 cyc/op；fit/intercept_loop_overhead_cyc=-1.987 cyc；fit/points_chain_vs_cyc_per_iter/0/0=4 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/0/1=94.0128 cyc/iteration；fit/points_chain_vs_cyc_per_iter/1/0=8 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/1/1=190.0128 cyc/iteration；fit/points_chain_vs_cyc_per_iter/2/0=16 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/2/1=382.0128 cyc/iteration；fit/points_chain_vs_cyc_per_iter/3/0=32 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/3/1=766.0128 cyc/iteration | `get c:compute_units_ext/9ff87203` · [未报告字段](#missing-8c3861b27488) |

## 执行旁证与缺项

共同值：启动资源/spill_bytes = 0 B。

| 对应工况 | 状态 | 启动资源/regs_per_thread (reg32/thread) | 启动资源/threads (count) | 启动资源/regs_used_of_65536 (reg32) | sass/loop_instr_total (code instruction count) | sass/target_opcode_in_backedge (code instruction count) | sass/expected (code instruction count) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="v-b7ed7e91f4e3"></a>`get c:compute_units_ext/78f7fbf5` · [未报告字段](#missing-773bda5112bd) | 核验 | 81 | 128 | 10368 | 131 | 64 | 64 |
| <a id="v-2925b5ad26d6"></a>`get c:compute_units_ext/83619d00` · [未报告字段](#missing-773bda5112bd) | 核验 | 81 | 32 | 2592 | 131 | 64 | 64 |
| <a id="v-aa5d68970495"></a>`get c:compute_units_ext/9ebdace4` · [未报告字段](#missing-773bda5112bd) | 核验 | 22 | 1024 | 22528 | 19 | 8 | 8 |
| <a id="v-b2adb8629997"></a>`get c:compute_units_ext/9ff87203` · [未报告字段](#missing-8c3861b27488) | 核验 | 20 | 32 | 640 | 67 | 32 | 32 |

## 哪些字段在所选工况缺测

| 操作 | 这些工况未给的字段 | 对应工况数 |
| --- | --- | --- |
| <a id="missing-773bda5112bd"></a>MUFU.COS | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |
| <a id="missing-8c3861b27488"></a>MUFU.COS | coexist_degradation、pct_of_structural_limit 为 null | 1 |
