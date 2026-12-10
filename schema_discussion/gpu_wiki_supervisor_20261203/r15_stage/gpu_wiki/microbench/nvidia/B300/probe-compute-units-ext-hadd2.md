# 各发射条件下的 HADD2

选择指令和活动 warp 后，先核独立累加器、掩码和共存负载。op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。循环回边中的代价包括控制指令。 [返回主题](instructions.md#units-hadd2) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：执行单元=FP16x2-ALU(packed)；被测指令=HADD2；格式=fp16x2(packed)；共跑=exclusive；谓词=all-32-lane；探针=compute_units_ext.cu；驱动脚本=drive_compute_units_ext.py；GPU=1；阶段=table。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-23926fd12117"></a>HADD2<br>源格未单列计时窗；measured；斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=64；依赖=all-independent | throughput_op_per_cyc_sm=14.834 op/cyc/SM；elem_per_cyc_sm=29.668 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=2.0011 cyc/unit/warp；cyc_per_loop_instr=2.0606 cyc/loop-instr；pct_of_structural_limit=11.6 %；fit/slope_cyc_per_warp_instr=2.0011 cyc/warp-instr；fit/intercept_cyc=9.993 cyc；fit/r2=1.0 R²；fit/points_nacc_vs_cyc_per_iter/0/0=8 independent accumulators；fit/points_nacc_vs_cyc_per_iter/0/1=26.0032 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/1/0=16 independent accumulators；fit/points_nacc_vs_cyc_per_iter/1/1=42.0064 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/2/0=32 independent accumulators；fit/points_nacc_vs_cyc_per_iter/2/1=74.032 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/3/0=64 independent accumulators；fit/points_nacc_vs_cyc_per_iter/3/1=138.0608 cyc/iteration；fit/physical_floor=1.0 cyc/warp-instr | `get c:compute_units_ext/0378f809` · [未报告字段](#missing-b5d29d251a66) |
| <a id="v-a9c1f3a5d8d4"></a>HADD2<br>源格未单列计时窗；measured | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=64；依赖=all-independent | throughput_op_per_cyc_sm=59.335 op/cyc/SM；elem_per_cyc_sm=118.671 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=2.1572 cyc/unit/warp；cyc_per_loop_instr=2.0606 cyc/loop-instr；pct_of_structural_limit=46.4 % | `get c:compute_units_ext/4a9ec608` · [未报告字段](#missing-b5d29d251a66) |
| <a id="v-a07318feecf9"></a>HADD2<br>源格未单列计时窗；measured；接近平稳吞吐 | 线程=1024；掩码=0xffffffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]；调度器=[0, 1, 2, 3]；独立累加器=8；依赖=all-independent | throughput_op_per_cyc_sm=63.246 op/cyc/SM；elem_per_cyc_sm=126.493 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=16.1907 cyc/unit/warp；cyc_per_loop_instr=11.7751 cyc/loop-instr；pct_of_structural_limit=49.4 % | `get c:compute_units_ext/72fe73d3` · [未报告字段](#missing-b5d29d251a66) |
| <a id="v-c52a9fc9623e"></a>HADD2<br>源格未单列计时窗；measured；依赖链 · 斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=1；依赖=single-chain (slope-fit) | throughput_op_per_cyc_sm=7.585 op/cyc/SM；elem_per_cyc_sm=15.169 elem/cyc/SM；latency_cyc=3.976 cyc；issue_occupancy_cyc_per_unit_per_warp=4.2191 cyc/unit/warp；cyc_per_loop_instr=3.8575 cyc/loop-instr；pct_of_structural_limit=5.9 %；fit/slope_cyc_per_op=3.9761 cyc/op；fit/intercept_loop_overhead_cyc=7.618 cyc；fit/r2=0.99993 R²；fit/points_chain_vs_cyc_per_iter/0/0=4 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/0/1=24.01 cyc/iteration；fit/points_chain_vs_cyc_per_iter/1/0=8 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/1/1=39.0104 cyc/iteration；fit/points_chain_vs_cyc_per_iter/2/0=16 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/2/1=71.0096 cyc/iteration；fit/points_chain_vs_cyc_per_iter/3/0=32 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/3/1=135.0112 cyc/iteration | `get c:compute_units_ext/7b5ead0c` · [未报告字段](#missing-ab908291fe53) |

## 执行旁证与缺项

| 对应工况 | 状态 | 执行条件或原格未给的量 |
| --- | --- | --- |
| <a id="v-b4001bffa69c"></a>`get c:compute_units_ext/0378f809` · [未报告字段](#missing-b5d29d251a66) | 核验 | 启动资源/regs_per_thread=74 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=32 count；启动资源/regs_used_of_65536=2368 reg32；sass/loop_instr_total=67 code instruction count；sass/target_opcode_in_backedge=64 code instruction count；sass/expected=64 code instruction count |
| <a id="v-bed50675d698"></a>`get c:compute_units_ext/4a9ec608` · [未报告字段](#missing-b5d29d251a66) | 核验 | 启动资源/regs_per_thread=74 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=128 count；启动资源/regs_used_of_65536=9472 reg32；sass/loop_instr_total=67 code instruction count；sass/target_opcode_in_backedge=64 code instruction count；sass/expected=64 code instruction count |
| <a id="v-966332e44bf3"></a>`get c:compute_units_ext/72fe73d3` · [未报告字段](#missing-b5d29d251a66) | 核验 | 启动资源/regs_per_thread=22 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=1024 count；启动资源/regs_used_of_65536=22528 reg32；sass/loop_instr_total=11 code instruction count；sass/target_opcode_in_backedge=8 code instruction count；sass/expected=8 code instruction count |
| <a id="v-fca95adeb45d"></a>`get c:compute_units_ext/7b5ead0c` · [未报告字段](#missing-ab908291fe53) | 核验 | 启动资源/regs_per_thread=20 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=32 count；启动资源/regs_used_of_65536=640 reg32；sass/loop_instr_total=35 code instruction count；sass/target_opcode_in_backedge=32 code instruction count；sass/expected=32 code instruction count |

## 哪些字段在所选工况缺测

| 受影响的操作 | 原格显式为空的字段 | 读法 |
| --- | --- | --- |
| <a id="missing-b5d29d251a66"></a>HADD2 | coexist_degradation、latency_cyc 均为 null | 适用于在本页回引此行的 3 个具体工况；其余测量按各工况的原键和计时窗读取。 |
| <a id="missing-ab908291fe53"></a>HADD2 | coexist_degradation 均为 null | 适用于在本页回引此行的 1 个具体工况；其余测量按各工况的原键和计时窗读取。 |
