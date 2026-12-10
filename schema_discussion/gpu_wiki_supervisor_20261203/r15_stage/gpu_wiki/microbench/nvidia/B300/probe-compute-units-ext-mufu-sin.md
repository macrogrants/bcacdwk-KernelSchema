# 各发射条件下的 MUFU.SIN

选择指令和活动 warp 后，先核独立累加器、掩码和共存负载。op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。循环回边中的代价包括控制指令。 [返回主题](instructions.md#units-mufu-sin) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：执行单元=SFU(MUFU)；被测指令=MUFU.SIN；格式=fp32；共跑=exclusive；谓词=all-32-lane；探针=compute_units_ext.cu；驱动脚本=drive_compute_units_ext.py；GPU=1；阶段=table。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-357a2989ed48"></a>MUFU.SIN<br>源格未单列计时窗；measured；依赖链 · 斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=1；依赖=single-chain (slope-fit) | throughput_op_per_cyc_sm=1.337 op/cyc/SM；elem_per_cyc_sm=1.337 elem/cyc/SM；latency_cyc=24.0 cyc；issue_occupancy_cyc_per_unit_per_warp=23.9379 cyc/unit/warp；cyc_per_loop_instr=11.433 cyc/loop-instr；fit/slope_cyc_per_op=24.0 cyc/op；fit/intercept_loop_overhead_cyc=-1.987 cyc；fit/r2=1.0 R²；fit/points_chain_vs_cyc_per_iter/0/0=4 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/0/1=94.0128 cyc/iteration；fit/points_chain_vs_cyc_per_iter/1/0=8 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/1/1=190.0128 cyc/iteration；fit/points_chain_vs_cyc_per_iter/2/0=16 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/2/1=382.0128 cyc/iteration；fit/points_chain_vs_cyc_per_iter/3/0=32 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/3/1=766.0128 cyc/iteration | `get c:compute_units_ext/06a72d90` · [未报告字段](#missing-0cad655401d8) |
| <a id="v-635f1fc95c3b"></a>MUFU.SIN<br>源格未单列计时窗；measured | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=64；依赖=all-independent | throughput_op_per_cyc_sm=14.026 op/cyc/SM；elem_per_cyc_sm=14.026 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=9.126 cyc/unit/warp；cyc_per_loop_instr=4.4585 cyc/loop-instr | `get c:compute_units_ext/679b316e` · [未报告字段](#missing-38e18fa70521) |
| <a id="v-244e2e94df17"></a>MUFU.SIN<br>源格未单列计时窗；measured；斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=64；依赖=all-independent | throughput_op_per_cyc_sm=3.506 op/cyc/SM；elem_per_cyc_sm=3.506 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=8.9794 cyc/unit/warp；cyc_per_loop_instr=4.4585 cyc/loop-instr；fit/slope_cyc_per_warp_instr=8.9794 cyc/warp-instr；fit/intercept_cyc=9.645 cyc；fit/r2=0.99998 R²；fit/points_nacc_vs_cyc_per_iter/0/0=8 independent accumulators；fit/points_nacc_vs_cyc_per_iter/0/1=82.004 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/1/0=16 independent accumulators；fit/points_nacc_vs_cyc_per_iter/1/1=152.0064 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/2/0=32 independent accumulators；fit/points_nacc_vs_cyc_per_iter/2/1=298.032 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/3/0=64 independent accumulators；fit/points_nacc_vs_cyc_per_iter/3/1=584.064 cyc/iteration；fit/physical_floor=1.0 cyc/warp-instr | `get c:compute_units_ext/aa531f46` · [未报告字段](#missing-38e18fa70521) |
| <a id="v-cf5ddf6a7529"></a>MUFU.SIN<br>源格未单列计时窗；measured；接近平稳吞吐 | 线程=1024；掩码=0xffffffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]；调度器=[0, 1, 2, 3]；独立累加器=8；依赖=all-independent | throughput_op_per_cyc_sm=15.979 op/cyc/SM；elem_per_cyc_sm=15.979 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=64.0832 cyc/unit/warp；cyc_per_loop_instr=26.9824 cyc/loop-instr | `get c:compute_units_ext/f38296b0` · [未报告字段](#missing-38e18fa70521) |

## 执行旁证与缺项

| 对应工况 | 状态 | 执行条件或原格未给的量 |
| --- | --- | --- |
| <a id="v-b5ddc59b3fe0"></a>`get c:compute_units_ext/06a72d90` · [未报告字段](#missing-0cad655401d8) | 核验 | 启动资源/regs_per_thread=20 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=32 count；启动资源/regs_used_of_65536=640 reg32；sass/loop_instr_total=67 code instruction count；sass/target_opcode_in_backedge=32 code instruction count；sass/expected=32 code instruction count |
| <a id="v-2b5bdd12b548"></a>`get c:compute_units_ext/679b316e` · [未报告字段](#missing-38e18fa70521) | 核验 | 启动资源/regs_per_thread=81 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=128 count；启动资源/regs_used_of_65536=10368 reg32；sass/loop_instr_total=131 code instruction count；sass/target_opcode_in_backedge=64 code instruction count；sass/expected=64 code instruction count |
| <a id="v-369c6244ace4"></a>`get c:compute_units_ext/aa531f46` · [未报告字段](#missing-38e18fa70521) | 核验 | 启动资源/regs_per_thread=81 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=32 count；启动资源/regs_used_of_65536=2592 reg32；sass/loop_instr_total=131 code instruction count；sass/target_opcode_in_backedge=64 code instruction count；sass/expected=64 code instruction count |
| <a id="v-52a25b823fa5"></a>`get c:compute_units_ext/f38296b0` · [未报告字段](#missing-38e18fa70521) | 核验 | 启动资源/regs_per_thread=22 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=1024 count；启动资源/regs_used_of_65536=22528 reg32；sass/loop_instr_total=19 code instruction count；sass/target_opcode_in_backedge=8 code instruction count；sass/expected=8 code instruction count |

## 哪些字段在所选工况缺测

| 受影响的操作 | 原格显式为空的字段 | 读法 |
| --- | --- | --- |
| <a id="missing-0cad655401d8"></a>MUFU.SIN | coexist_degradation、pct_of_structural_limit 均为 null | 适用于在本页回引此行的 1 个具体工况；其余测量按各工况的原键和计时窗读取。 |
| <a id="missing-38e18fa70521"></a>MUFU.SIN | coexist_degradation、latency_cyc、pct_of_structural_limit 均为 null | 适用于在本页回引此行的 3 个具体工况；其余测量按各工况的原键和计时窗读取。 |
