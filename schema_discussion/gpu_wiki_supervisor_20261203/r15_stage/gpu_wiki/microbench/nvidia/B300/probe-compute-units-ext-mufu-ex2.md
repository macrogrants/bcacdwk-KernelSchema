# 各发射条件下的 MUFU.EX2

选择指令和活动 warp 后，先核独立累加器、掩码和共存负载。op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。循环回边中的代价包括控制指令。 [返回主题](instructions.md#units-mufu-ex2) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：执行单元=SFU(MUFU)；被测指令=MUFU.EX2；格式=fp32；共跑=exclusive；谓词=all-32-lane；探针=compute_units_ext.cu；驱动脚本=drive_compute_units_ext.py；GPU=1；阶段=table。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-1e76954d1e67"></a>MUFU.EX2<br>源格未单列计时窗；measured | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=64；依赖=all-independent | throughput_op_per_cyc_sm=31.022 op/cyc/SM；elem_per_cyc_sm=31.022 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=4.1261 cyc/unit/warp；cyc_per_loop_instr=3.9413 cyc/loop-instr | `get c:compute_units_ext/23cf1a2d` · [未报告字段](#missing-d9df048c805a) |
| <a id="v-af8994bc6679"></a>MUFU.EX2<br>源格未单列计时窗；measured；斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=64；依赖=all-independent | throughput_op_per_cyc_sm=7.756 op/cyc/SM；elem_per_cyc_sm=7.756 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=4.0012 cyc/unit/warp；cyc_per_loop_instr=3.9413 cyc/loop-instr；fit/slope_cyc_per_warp_instr=4.0012 cyc/warp-instr；fit/intercept_cyc=7.992 cyc；fit/r2=1.0 R²；fit/points_nacc_vs_cyc_per_iter/0/0=8 independent accumulators；fit/points_nacc_vs_cyc_per_iter/0/1=40.004 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/1/0=16 independent accumulators；fit/points_nacc_vs_cyc_per_iter/1/1=72.008 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/2/0=32 independent accumulators；fit/points_nacc_vs_cyc_per_iter/2/1=136.0352 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/3/0=64 independent accumulators；fit/points_nacc_vs_cyc_per_iter/3/1=264.0704 cyc/iteration；fit/physical_floor=1.0 cyc/warp-instr | `get c:compute_units_ext/a75814ab` · [未报告字段](#missing-d9df048c805a) |
| <a id="v-52e08ca170f5"></a>MUFU.EX2<br>源格未单列计时窗；measured；依赖链 · 斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=1；依赖=single-chain (slope-fit) | throughput_op_per_cyc_sm=2.286 op/cyc/SM；elem_per_cyc_sm=2.286 elem/cyc/SM；latency_cyc=14.0 cyc；issue_occupancy_cyc_per_unit_per_warp=14.0004 cyc/unit/warp；cyc_per_loop_instr=12.8004 cyc/loop-instr；fit/slope_cyc_per_op=14.0 cyc/op；fit/intercept_loop_overhead_cyc=0.013 cyc；fit/r2=1.0 R²；fit/points_chain_vs_cyc_per_iter/0/0=4 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/0/1=56.0128 cyc/iteration；fit/points_chain_vs_cyc_per_iter/1/0=8 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/1/1=112.0128 cyc/iteration；fit/points_chain_vs_cyc_per_iter/2/0=16 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/2/1=224.0128 cyc/iteration；fit/points_chain_vs_cyc_per_iter/3/0=32 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/3/1=448.0128 cyc/iteration | `get c:compute_units_ext/c0a99cbd` · [未报告字段](#missing-770edb993c1e) |
| <a id="v-d70ee646cb3f"></a>MUFU.EX2<br>源格未单列计时窗；measured；接近平稳吞吐 | 线程=1024；掩码=0xffffffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]；调度器=[0, 1, 2, 3]；独立累加器=8；依赖=all-independent | throughput_op_per_cyc_sm=31.992 op/cyc/SM；elem_per_cyc_sm=31.992 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=32.0083 cyc/unit/warp；cyc_per_loop_instr=23.2788 cyc/loop-instr | `get c:compute_units_ext/d1bab61b` · [未报告字段](#missing-d9df048c805a) |

## 执行旁证与缺项

| 对应工况 | 状态 | 执行条件或原格未给的量 |
| --- | --- | --- |
| <a id="v-4ed1576be918"></a>`get c:compute_units_ext/23cf1a2d` · [未报告字段](#missing-d9df048c805a) | 核验 | 启动资源/regs_per_thread=81 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=128 count；启动资源/regs_used_of_65536=10368 reg32；sass/loop_instr_total=67 code instruction count；sass/target_opcode_in_backedge=64 code instruction count；sass/expected=64 code instruction count |
| <a id="v-23b4d2cc89db"></a>`get c:compute_units_ext/a75814ab` · [未报告字段](#missing-d9df048c805a) | 核验 | 启动资源/regs_per_thread=81 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=32 count；启动资源/regs_used_of_65536=2592 reg32；sass/loop_instr_total=67 code instruction count；sass/target_opcode_in_backedge=64 code instruction count；sass/expected=64 code instruction count |
| <a id="v-f483131cd20d"></a>`get c:compute_units_ext/c0a99cbd` · [未报告字段](#missing-770edb993c1e) | 核验 | 启动资源/regs_per_thread=20 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=32 count；启动资源/regs_used_of_65536=640 reg32；sass/loop_instr_total=35 code instruction count；sass/target_opcode_in_backedge=32 code instruction count；sass/expected=32 code instruction count |
| <a id="v-9f4d436acfb5"></a>`get c:compute_units_ext/d1bab61b` · [未报告字段](#missing-d9df048c805a) | 核验 | 启动资源/regs_per_thread=22 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=1024 count；启动资源/regs_used_of_65536=22528 reg32；sass/loop_instr_total=11 code instruction count；sass/target_opcode_in_backedge=8 code instruction count；sass/expected=8 code instruction count |

## 哪些字段在所选工况缺测

| 受影响的操作 | 原格显式为空的字段 | 读法 |
| --- | --- | --- |
| <a id="missing-d9df048c805a"></a>MUFU.EX2 | coexist_degradation、latency_cyc、pct_of_structural_limit 均为 null | 适用于在本页回引此行的 3 个具体工况；其余测量按各工况的原键和计时窗读取。 |
| <a id="missing-770edb993c1e"></a>MUFU.EX2 | coexist_degradation、pct_of_structural_limit 均为 null | 适用于在本页回引此行的 1 个具体工况；其余测量按各工况的原键和计时窗读取。 |
