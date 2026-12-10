# 各发射条件下的 MUFU.RCP_NOFTZ

选择指令和活动 warp 后，先核独立累加器、掩码和共存负载。op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。循环回边中的代价包括控制指令。 [返回主题](instructions.md#units-mufu-rcp-noftz) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：执行单元=SFU(MUFU)；被测指令=MUFU.RCP_NOFTZ；格式=fp32；共跑=exclusive；谓词=all-32-lane；探针=compute_units_ext.cu；驱动脚本=drive_compute_units_ext.py；GPU=1；阶段=table。

固定条件：未列计时窗；measured。

| 原操作、窗口与状态 | 操作数、并发及工作集 | throughput_op_per_cyc_sm (op/cyc/SM) | elem_per_cyc_sm (elem/cyc/SM) | issue_occupancy_cyc_per_unit_per_warp (cyc/unit/warp) | cyc_per_loop_instr (cyc/loop-instr) | 该工况的其他量 | 授权查询 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="v-cac522f0241c"></a>MUFU.RCP_NOFTZ<br>接近平稳吞吐 | 线程=1024；掩码=0xffffffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]；调度器=[0, 1, 2, 3]；独立累加器=8；依赖=all-independent | 14.051 | 14.051 | 72.8788 | 9.7172 | — | `get c:compute_units_ext/3814bc03` · [未报告字段](#missing-65c57d98416d) |
| <a id="v-e8ebc61a837e"></a>MUFU.RCP_NOFTZ<br>斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=64；依赖=all-independent | 3.33 | 3.33 | 8.5325 | 1.3608 | fit/slope_cyc_per_warp_instr=8.5325 cyc/warp-instr；fit/intercept_cyc=66.3 cyc；fit/r2=0.98709 R²；fit/points_nacc_vs_cyc_per_iter/0/0=8 independent accumulators；fit/points_nacc_vs_cyc_per_iter/0/1=116.004 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/1/0=16 independent accumulators；fit/points_nacc_vs_cyc_per_iter/1/1=236.008 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/2/0=32 independent accumulators；fit/points_nacc_vs_cyc_per_iter/2/1=322.032 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/3/0=64 independent accumulators；fit/points_nacc_vs_cyc_per_iter/3/1=615.0592 cyc/iteration；fit/physical_floor=1.0 cyc/warp-instr | `get c:compute_units_ext/8d319c3e` · [未报告字段](#missing-65c57d98416d) |
| <a id="v-12d8cb26ceba"></a>MUFU.RCP_NOFTZ<br>依赖链 · 斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=1；依赖=single-chain (slope-fit) | 0.758 | 0.758 | 42.2191 | 5.9255 | fit/r2=1.0 R²；latency_cyc=42.0 cyc；fit/slope_cyc_per_op=42.0 cyc/op；fit/intercept_loop_overhead_cyc=7.012 cyc；fit/points_chain_vs_cyc_per_iter/0/0=4 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/0/1=175.0116 cyc/iteration；fit/points_chain_vs_cyc_per_iter/1/0=8 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/1/1=343.012 cyc/iteration；fit/points_chain_vs_cyc_per_iter/2/0=16 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/2/1=679.0112 cyc/iteration；fit/points_chain_vs_cyc_per_iter/3/0=32 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/3/1=1351.0112 cyc/iteration | `get c:compute_units_ext/b072b480` · [未报告字段](#missing-53bf5b49c1ed) |
| <a id="v-5b9ac6c2eb7a"></a>MUFU.RCP_NOFTZ | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=64；依赖=all-independent | 13.319 | 13.319 | 9.6104 | 1.3608 | — | `get c:compute_units_ext/bee1096e` · [未报告字段](#missing-65c57d98416d) |

## 执行旁证与缺项

共同值：启动资源/spill_bytes = 0 B。

| 对应工况 | 状态 | 启动资源/regs_per_thread (reg32/thread) | 启动资源/threads (count) | 启动资源/regs_used_of_65536 (reg32) | sass/loop_instr_total (code instruction count) | sass/target_opcode_in_backedge (code instruction count) | sass/expected (code instruction count) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="v-58ca2009fc81"></a>`get c:compute_units_ext/3814bc03` · [未报告字段](#missing-65c57d98416d) | 核验 | 26 | 1024 | 26624 | 60 | 8 | 8 |
| <a id="v-38e706268e0e"></a>`get c:compute_units_ext/8d319c3e` · [未报告字段](#missing-65c57d98416d) | 核验 | 90 | 32 | 2880 | 452 | 64 | 64 |
| <a id="v-51dcba2bb5ce"></a>`get c:compute_units_ext/b072b480` · [未报告字段](#missing-53bf5b49c1ed) | 核验 | 18 | 32 | 576 | 228 | 32 | 32 |
| <a id="v-36f2cc9830a3"></a>`get c:compute_units_ext/bee1096e` · [未报告字段](#missing-65c57d98416d) | 核验 | 90 | 128 | 11520 | 452 | 64 | 64 |

## 哪些字段在所选工况缺测

| 操作 | 这些工况未给的字段 | 对应工况数 |
| --- | --- | --- |
| <a id="missing-65c57d98416d"></a>MUFU.RCP_NOFTZ | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |
| <a id="missing-53bf5b49c1ed"></a>MUFU.RCP_NOFTZ | coexist_degradation、pct_of_structural_limit 为 null | 1 |
