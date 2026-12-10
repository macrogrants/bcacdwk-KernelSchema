# 各发射条件下的 BFADD2

选择指令和活动 warp 后，先核独立累加器、掩码和共存负载。op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。循环回边中的代价包括控制指令。 [返回主题](instructions.md#units-bfadd2) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：执行单元=FP16x2-ALU(packed)；被测指令=BFADD2；格式=bf16x2(packed)；共跑=exclusive；谓词=all-32-lane；探针=compute_units_ext.cu；驱动脚本=drive_compute_units_ext.py；GPU=1；阶段=table。

固定条件：未列计时窗；measured。

| 原操作、窗口与状态 | 操作数、并发及工作集 | throughput_op_per_cyc_sm (op/cyc/SM) | elem_per_cyc_sm (elem/cyc/SM) | issue_occupancy_cyc_per_unit_per_warp (cyc/unit/warp) | cyc_per_loop_instr (cyc/loop-instr) | pct_of_structural_limit (%) | 该工况的其他量 | 授权查询 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="v-d0daa8f493d1"></a>BFADD2 | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=64；依赖=all-independent | 59.335 | 118.671 | 2.1572 | 2.0606 | 46.4 | — | `get c:compute_units_ext/2eeded53` · [未报告字段](#missing-8be2db8ca518) |
| <a id="v-919bd93e1eb7"></a>BFADD2<br>依赖链 · 斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=1；依赖=single-chain (slope-fit) | 7.585 | 15.169 | 4.2191 | 3.8575 | 5.9 | latency_cyc=3.976 cyc；fit/slope_cyc_per_op=3.9761 cyc/op；fit/intercept_loop_overhead_cyc=7.618 cyc；fit/r2=0.99993 R²；fit/points_chain_vs_cyc_per_iter/0/0=4 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/0/1=24.01 cyc/iteration；fit/points_chain_vs_cyc_per_iter/1/0=8 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/1/1=39.0104 cyc/iteration；fit/points_chain_vs_cyc_per_iter/2/0=16 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/2/1=71.0096 cyc/iteration；fit/points_chain_vs_cyc_per_iter/3/0=32 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/3/1=135.0112 cyc/iteration | `get c:compute_units_ext/45fa814c` · [未报告字段](#missing-b176598ad3f5) |
| <a id="v-982e528aefcb"></a>BFADD2<br>接近平稳吞吐 | 线程=1024；掩码=0xffffffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]；调度器=[0, 1, 2, 3]；独立累加器=8；依赖=all-independent | 63.246 | 126.492 | 16.1907 | 11.7751 | 49.4 | — | `get c:compute_units_ext/7bc17e01` · [未报告字段](#missing-8be2db8ca518) |
| <a id="v-9a706bc7d715"></a>BFADD2<br>斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=64；依赖=all-independent | 14.834 | 29.668 | 2.0011 | 2.0606 | 11.6 | fit/r2=1.0 R²；fit/slope_cyc_per_warp_instr=2.0011 cyc/warp-instr；fit/intercept_cyc=9.993 cyc；fit/points_nacc_vs_cyc_per_iter/0/0=8 independent accumulators；fit/points_nacc_vs_cyc_per_iter/0/1=26.0032 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/1/0=16 independent accumulators；fit/points_nacc_vs_cyc_per_iter/1/1=42.0064 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/2/0=32 independent accumulators；fit/points_nacc_vs_cyc_per_iter/2/1=74.032 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/3/0=64 independent accumulators；fit/points_nacc_vs_cyc_per_iter/3/1=138.0608 cyc/iteration；fit/physical_floor=1.0 cyc/warp-instr | `get c:compute_units_ext/e37f8e77` · [未报告字段](#missing-8be2db8ca518) |

## 执行旁证与缺项

共同值：启动资源/spill_bytes = 0 B。

| 对应工况 | 状态 | 启动资源/regs_per_thread (reg32/thread) | 启动资源/threads (count) | 启动资源/regs_used_of_65536 (reg32) | sass/loop_instr_total (code instruction count) | sass/target_opcode_in_backedge (code instruction count) | sass/expected (code instruction count) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="v-5932a045ef62"></a>`get c:compute_units_ext/2eeded53` · [未报告字段](#missing-8be2db8ca518) | 核验 | 74 | 128 | 9472 | 67 | 64 | 64 |
| <a id="v-0b744ed2f1d0"></a>`get c:compute_units_ext/45fa814c` · [未报告字段](#missing-b176598ad3f5) | 核验 | 20 | 32 | 640 | 35 | 32 | 32 |
| <a id="v-5262b7191608"></a>`get c:compute_units_ext/7bc17e01` · [未报告字段](#missing-8be2db8ca518) | 核验 | 22 | 1024 | 22528 | 11 | 8 | 8 |
| <a id="v-b7ca45286889"></a>`get c:compute_units_ext/e37f8e77` · [未报告字段](#missing-8be2db8ca518) | 核验 | 74 | 32 | 2368 | 67 | 64 | 64 |

## 哪些字段在所选工况缺测

| 操作 | 这些工况未给的字段 | 对应工况数 |
| --- | --- | --- |
| <a id="missing-8be2db8ca518"></a>BFADD2 | coexist_degradation、latency_cyc 为 null | 3 |
| <a id="missing-b176598ad3f5"></a>BFADD2 | coexist_degradation 为 null | 1 |
