# 各发射条件下的 FADD

选择指令和活动 warp 后，先核独立累加器、掩码和共存负载。op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。循环回边中的代价包括控制指令。 [返回主题](instructions.md#units-fadd) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：执行单元=FP32-ALU；被测指令=FADD；格式=fp32；共跑=exclusive；谓词=all-32-lane；探针=compute_units_ext.cu；驱动脚本=drive_compute_units_ext.py；GPU=1；阶段=table。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-3976f868822c"></a>FADD<br>源格未单列计时窗；measured；依赖链 · 斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=1；依赖=single-chain (slope-fit) | throughput_op_per_cyc_sm=7.585 op/cyc/SM；elem_per_cyc_sm=7.585 elem/cyc/SM；latency_cyc=3.976 cyc；issue_occupancy_cyc_per_unit_per_warp=4.2191 cyc/unit/warp；cyc_per_loop_instr=3.8575 cyc/loop-instr；pct_of_structural_limit=5.9 %；fit/slope_cyc_per_op=3.9761 cyc/op；fit/intercept_loop_overhead_cyc=7.621 cyc；fit/r2=0.99993 R²；fit/points_chain_vs_cyc_per_iter/0/0=4 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/0/1=24.0116 cyc/iteration；fit/points_chain_vs_cyc_per_iter/1/0=8 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/1/1=39.012 cyc/iteration；fit/points_chain_vs_cyc_per_iter/2/0=16 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/2/1=71.0112 cyc/iteration；fit/points_chain_vs_cyc_per_iter/3/0=32 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/3/1=135.0112 cyc/iteration | `get c:compute_units_ext/bddefaf5` · [未报告字段](#missing-7681f0166fff) |
| <a id="v-da79dcd9bea5"></a>FADD<br>源格未单列计时窗；measured | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=64；依赖=all-independent | throughput_op_per_cyc_sm=107.69 op/cyc/SM；elem_per_cyc_sm=107.69 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=1.1886 cyc/unit/warp；cyc_per_loop_instr=1.1354 cyc/loop-instr；pct_of_structural_limit=84.1 % | `get c:compute_units_ext/c528f061` · [未报告字段](#missing-cffd1a92f4ff) |
| <a id="v-7bbaa4580ef9"></a>FADD<br>源格未单列计时窗；measured | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=64；依赖=all-independent | throughput_op_per_cyc_sm=26.922 op/cyc/SM；elem_per_cyc_sm=26.922 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=0.9654 cyc/unit/warp；cyc_per_loop_instr=1.1354 cyc/loop-instr；pct_of_structural_limit=21.0 %；fit/slope_cyc_per_warp_instr=0.9654 cyc/warp-instr；fit/intercept_cyc=13.818 cyc；fit/r2=0.99744 R²；fit/points_nacc_vs_cyc_per_iter/0/0=8 independent accumulators；fit/points_nacc_vs_cyc_per_iter/0/1=23.004 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/1/0=16 independent accumulators；fit/points_nacc_vs_cyc_per_iter/1/1=28.008 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/2/0=32 independent accumulators；fit/points_nacc_vs_cyc_per_iter/2/1=44.032 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/3/0=64 independent accumulators；fit/points_nacc_vs_cyc_per_iter/3/1=76.0704 cyc/iteration；fit/physical_floor=1.0 cyc/warp-instr | `get c:compute_units_ext/3e90c76f` · [未报告字段](#missing-cffd1a92f4ff) |

## 执行旁证与缺项

| 对应工况 | 状态 | 执行条件或原格未给的量 |
| --- | --- | --- |
| <a id="v-beef4c6f3c2e"></a>`get c:compute_units_ext/bddefaf5` · [未报告字段](#missing-7681f0166fff) | 核验 | 启动资源/regs_per_thread=20 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=32 count；启动资源/regs_used_of_65536=640 reg32；sass/loop_instr_total=35 code instruction count；sass/target_opcode_in_backedge=32 code instruction count；sass/expected=32 code instruction count |
| <a id="v-f6fea757f744"></a>`get c:compute_units_ext/c528f061` · [未报告字段](#missing-cffd1a92f4ff) | 核验 | 启动资源/regs_per_thread=81 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=128 count；启动资源/regs_used_of_65536=10368 reg32；sass/loop_instr_total=67 code instruction count；sass/target_opcode_in_backedge=64 code instruction count；sass/expected=64 code instruction count |
| <a id="v-9a7aba4c1b87"></a>`get c:compute_units_ext/3e90c76f` · [未报告字段](#missing-cffd1a92f4ff) | 核验 | 启动资源/regs_per_thread=81 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=32 count；启动资源/regs_used_of_65536=2592 reg32 |

## 哪些字段在所选工况缺测

| 受影响的操作 | 原格显式为空的字段 | 读法 |
| --- | --- | --- |
| <a id="missing-7681f0166fff"></a>FADD | coexist_degradation 均为 null | 适用于在本页回引此行的 1 个具体工况；其余测量按各工况的原键和计时窗读取。 |
| <a id="missing-cffd1a92f4ff"></a>FADD | coexist_degradation、latency_cyc 均为 null | 适用于在本页回引此行的 2 个具体工况；其余测量按各工况的原键和计时窗读取。 |
