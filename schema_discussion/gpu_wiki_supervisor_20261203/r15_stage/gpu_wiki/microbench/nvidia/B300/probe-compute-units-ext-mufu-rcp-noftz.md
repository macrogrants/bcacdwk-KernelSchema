# 各发射条件下的 MUFU.RCP_NOFTZ

选择指令和活动 warp 后，先核独立累加器、掩码和共存负载。op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。循环回边中的代价包括控制指令。 [返回主题](instructions.md#units-mufu-rcp-noftz) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：执行单元=SFU(MUFU)；被测指令=MUFU.RCP_NOFTZ；格式=fp32；共跑=exclusive；谓词=all-32-lane；探针=compute_units_ext.cu；驱动脚本=drive_compute_units_ext.py；GPU=1；阶段=table。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-cac522f0241c"></a>MUFU.RCP_NOFTZ<br>源格未单列计时窗；measured；接近平稳吞吐 | 线程=1024；掩码=0xffffffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]；调度器=[0, 1, 2, 3]；独立累加器=8；依赖=all-independent | throughput_op_per_cyc_sm=14.051 op/cyc/SM；elem_per_cyc_sm=14.051 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=72.8788 cyc/unit/warp；cyc_per_loop_instr=9.7172 cyc/loop-instr | `get c:compute_units_ext/3814bc03` · [未报告字段](#missing-65c57d98416d) |
| <a id="v-e8ebc61a837e"></a>MUFU.RCP_NOFTZ<br>源格未单列计时窗；measured；斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=64；依赖=all-independent | throughput_op_per_cyc_sm=3.33 op/cyc/SM；elem_per_cyc_sm=3.33 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=8.5325 cyc/unit/warp；cyc_per_loop_instr=1.3608 cyc/loop-instr；fit/slope_cyc_per_warp_instr=8.5325 cyc/warp-instr；fit/intercept_cyc=66.3 cyc；fit/r2=0.98709 R²；fit/points_nacc_vs_cyc_per_iter/0/0=8 independent accumulators；fit/points_nacc_vs_cyc_per_iter/0/1=116.004 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/1/0=16 independent accumulators；fit/points_nacc_vs_cyc_per_iter/1/1=236.008 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/2/0=32 independent accumulators；fit/points_nacc_vs_cyc_per_iter/2/1=322.032 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/3/0=64 independent accumulators；fit/points_nacc_vs_cyc_per_iter/3/1=615.0592 cyc/iteration；fit/physical_floor=1.0 cyc/warp-instr | `get c:compute_units_ext/8d319c3e` · [未报告字段](#missing-65c57d98416d) |
| <a id="v-12d8cb26ceba"></a>MUFU.RCP_NOFTZ<br>源格未单列计时窗；measured；依赖链 · 斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=1；依赖=single-chain (slope-fit) | throughput_op_per_cyc_sm=0.758 op/cyc/SM；elem_per_cyc_sm=0.758 elem/cyc/SM；latency_cyc=42.0 cyc；issue_occupancy_cyc_per_unit_per_warp=42.2191 cyc/unit/warp；cyc_per_loop_instr=5.9255 cyc/loop-instr；fit/slope_cyc_per_op=42.0 cyc/op；fit/intercept_loop_overhead_cyc=7.012 cyc；fit/r2=1.0 R²；fit/points_chain_vs_cyc_per_iter/0/0=4 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/0/1=175.0116 cyc/iteration；fit/points_chain_vs_cyc_per_iter/1/0=8 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/1/1=343.012 cyc/iteration；fit/points_chain_vs_cyc_per_iter/2/0=16 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/2/1=679.0112 cyc/iteration；fit/points_chain_vs_cyc_per_iter/3/0=32 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/3/1=1351.0112 cyc/iteration | `get c:compute_units_ext/b072b480` · [未报告字段](#missing-53bf5b49c1ed) |
| <a id="v-5b9ac6c2eb7a"></a>MUFU.RCP_NOFTZ<br>源格未单列计时窗；measured | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=64；依赖=all-independent | throughput_op_per_cyc_sm=13.319 op/cyc/SM；elem_per_cyc_sm=13.319 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=9.6104 cyc/unit/warp；cyc_per_loop_instr=1.3608 cyc/loop-instr | `get c:compute_units_ext/bee1096e` · [未报告字段](#missing-65c57d98416d) |

## 执行旁证与缺项

| 对应工况 | 状态 | 执行条件或原格未给的量 |
| --- | --- | --- |
| <a id="v-58ca2009fc81"></a>`get c:compute_units_ext/3814bc03` · [未报告字段](#missing-65c57d98416d) | 核验 | 启动资源/regs_per_thread=26 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=1024 count；启动资源/regs_used_of_65536=26624 reg32；sass/loop_instr_total=60 code instruction count；sass/target_opcode_in_backedge=8 code instruction count；sass/expected=8 code instruction count |
| <a id="v-38e706268e0e"></a>`get c:compute_units_ext/8d319c3e` · [未报告字段](#missing-65c57d98416d) | 核验 | 启动资源/regs_per_thread=90 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=32 count；启动资源/regs_used_of_65536=2880 reg32；sass/loop_instr_total=452 code instruction count；sass/target_opcode_in_backedge=64 code instruction count；sass/expected=64 code instruction count |
| <a id="v-51dcba2bb5ce"></a>`get c:compute_units_ext/b072b480` · [未报告字段](#missing-53bf5b49c1ed) | 核验 | 启动资源/regs_per_thread=18 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=32 count；启动资源/regs_used_of_65536=576 reg32；sass/loop_instr_total=228 code instruction count；sass/target_opcode_in_backedge=32 code instruction count；sass/expected=32 code instruction count |
| <a id="v-36f2cc9830a3"></a>`get c:compute_units_ext/bee1096e` · [未报告字段](#missing-65c57d98416d) | 核验 | 启动资源/regs_per_thread=90 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=128 count；启动资源/regs_used_of_65536=11520 reg32；sass/loop_instr_total=452 code instruction count；sass/target_opcode_in_backedge=64 code instruction count；sass/expected=64 code instruction count |

## 哪些字段在所选工况缺测

| 受影响的操作 | 原格显式为空的字段 | 读法 |
| --- | --- | --- |
| <a id="missing-65c57d98416d"></a>MUFU.RCP_NOFTZ | coexist_degradation、latency_cyc、pct_of_structural_limit 均为 null | 适用于在本页回引此行的 3 个具体工况；其余测量按各工况的原键和计时窗读取。 |
| <a id="missing-53bf5b49c1ed"></a>MUFU.RCP_NOFTZ | coexist_degradation、pct_of_structural_limit 均为 null | 适用于在本页回引此行的 1 个具体工况；其余测量按各工况的原键和计时窗读取。 |
