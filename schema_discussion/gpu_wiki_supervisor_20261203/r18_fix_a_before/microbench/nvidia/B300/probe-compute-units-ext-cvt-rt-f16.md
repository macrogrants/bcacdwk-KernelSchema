# 各发射条件下的 CVT_RT_F16

选择指令和活动 warp 后，先核独立累加器、掩码和共存负载。op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。循环回边中的代价包括控制指令。 [返回主题](instructions.md#units-cvt-rt-f16) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：执行单元=cvt/format-unit；被测指令=CVT_RT_F16；格式=fp32<->fp16；共跑=exclusive；谓词=all-32-lane；探针=compute_units_ext.cu；驱动脚本=drive_compute_units_ext.py；GPU=1；阶段=table。

固定条件：未列计时窗；measured。

| 原操作、窗口与状态 | 操作数、并发及工作集 | throughput_op_per_cyc_sm (op/cyc/SM) | elem_per_cyc_sm (elem/cyc/SM) | issue_occupancy_cyc_per_unit_per_warp (cyc/unit/warp) | cyc_per_loop_instr (cyc/loop-instr) | 该工况的其他量 | 授权查询 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="v-c5589db31f97"></a>CVT_RT_F16 | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=64；依赖=all-independent | 113.722 | 56.861 | 2.2511 | 1.4553 | — | `get c:compute_units_ext/572728e4` · [未报告字段](#missing-69756c851983) |
| <a id="v-d5f6a304aaa8"></a>CVT_RT_F16<br>接近平稳吞吐 | 线程=1024；掩码=0xffffffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]；调度器=[0, 1, 2, 3]；独立累加器=8；依赖=all-independent | 105.018 | 52.509 | 19.5015 | 10.4008 | — | `get c:compute_units_ext/7abf1787` · [未报告字段](#missing-69756c851983) |
| <a id="v-b542a010fad4"></a>CVT_RT_F16<br>斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=64；依赖=all-independent | 28.431 | 14.215 | 2.0197 | 1.4553 | fit/slope_cyc_per_warp_instr=2.0197 cyc/warp-instr；fit/intercept_cyc=14.688 cyc；fit/r2=0.99998 R²；fit/points_nacc_vs_cyc_per_iter/0/0=8 independent accumulators；fit/points_nacc_vs_cyc_per_iter/0/1=31.004 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/1/0=16 independent accumulators；fit/points_nacc_vs_cyc_per_iter/1/1=47.008 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/2/0=32 independent accumulators；fit/points_nacc_vs_cyc_per_iter/2/1=79.0336 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/3/0=64 independent accumulators；fit/points_nacc_vs_cyc_per_iter/3/1=144.0704 cyc/iteration；fit/physical_floor=1.0 cyc/warp-instr | `get c:compute_units_ext/98c0e5eb` · [未报告字段](#missing-69756c851983) |
| <a id="v-60e7e3c5d351"></a>CVT_RT_F16<br>依赖链 · 斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=1；依赖=single-chain (slope-fit) | 6.282 | 3.141 | 10.1879 | 4.8659 | fit/r2=1.0 R²；latency_cyc=10.0 cyc；fit/slope_cyc_per_op=10.0 cyc/op；fit/intercept_loop_overhead_cyc=6.011 cyc；fit/points_chain_vs_cyc_per_iter/0/0=4 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/0/1=46.0116 cyc/iteration；fit/points_chain_vs_cyc_per_iter/1/0=8 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/1/1=86.012 cyc/iteration；fit/points_chain_vs_cyc_per_iter/2/0=16 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/2/1=166.0112 cyc/iteration；fit/points_chain_vs_cyc_per_iter/3/0=32 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/3/1=326.0128 cyc/iteration | `get c:compute_units_ext/a0292345` · [未报告字段](#missing-f447de638452) |

## 执行旁证与缺项

共同值：启动资源/spill_bytes = 0 B。

| 对应工况 | 状态 | 启动资源/regs_per_thread (reg32/thread) | 启动资源/threads (count) | 启动资源/regs_used_of_65536 (reg32) | sass/loop_instr_total (code instruction count) | sass/target_opcode_in_backedge (code instruction count) | sass/expected (code instruction count) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="v-83dcda522d26"></a>`get c:compute_units_ext/572728e4` · [未报告字段](#missing-69756c851983) | 核验 | 81 | 128 | 10368 | 99 | 64 | 64 |
| <a id="v-e475ccc40808"></a>`get c:compute_units_ext/7abf1787` · [未报告字段](#missing-69756c851983) | 核验 | 22 | 1024 | 22528 | 15 | 8 | 8 |
| <a id="v-14a13c10556d"></a>`get c:compute_units_ext/98c0e5eb` · [未报告字段](#missing-69756c851983) | 核验 | 81 | 32 | 2592 | 99 | 64 | 64 |
| <a id="v-289db53520e0"></a>`get c:compute_units_ext/a0292345` · [未报告字段](#missing-f447de638452) | 核验 | 20 | 32 | 640 | 67 | 32 | 32 |

## 哪些字段在所选工况缺测

| 操作 | 这些工况未给的字段 | 对应工况数 |
| --- | --- | --- |
| <a id="missing-69756c851983"></a>CVT_RT_F16 | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |
| <a id="missing-f447de638452"></a>CVT_RT_F16 | coexist_degradation、pct_of_structural_limit 为 null | 1 |
