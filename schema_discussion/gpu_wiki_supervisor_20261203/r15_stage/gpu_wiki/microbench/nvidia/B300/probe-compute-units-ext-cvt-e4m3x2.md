# 各发射条件下的 CVT_E4M3X2

选择指令和活动 warp 后，先核独立累加器、掩码和共存负载。op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。循环回边中的代价包括控制指令。 [返回主题](instructions.md#units-cvt-e4m3x2) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：执行单元=cvt/format-unit；被测指令=CVT_E4M3X2；格式=fp32->fp8e4m3x2；依赖=all-independent；共跑=exclusive；谓词=all-32-lane；探针=compute_units_ext.cu；驱动脚本=drive_compute_units_ext.py；GPU=1；阶段=table。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-6f4755a0055e"></a>CVT_E4M3X2<br>源格未单列计时窗；measured | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=64 | throughput_op_per_cyc_sm=53.357 op/cyc/SM；elem_per_cyc_sm=53.357 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=4.7979 cyc/unit/warp；cyc_per_loop_instr=1.3468 cyc/loop-instr | `get c:compute_units_ext/74f8e768` · [未报告字段](#missing-3a66e5464543) |
| <a id="v-37126ce40830"></a>CVT_E4M3X2<br>源格未单列计时窗；measured；接近平稳吞吐 | 线程=1024；掩码=0xffffffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]；调度器=[0, 1, 2, 3]；独立累加器=8 | throughput_op_per_cyc_sm=50.0 op/cyc/SM；elem_per_cyc_sm=50.0 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=40.9598 cyc/unit/warp；cyc_per_loop_instr=8.8562 cyc/loop-instr | `get c:compute_units_ext/92460b24` · [未报告字段](#missing-3a66e5464543) |
| <a id="v-3aa1b8aa92e3"></a>CVT_E4M3X2<br>源格未单列计时窗；measured；斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=64 | throughput_op_per_cyc_sm=13.339 op/cyc/SM；elem_per_cyc_sm=13.339 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=4.4207 cyc/unit/warp；cyc_per_loop_instr=1.3468 cyc/loop-instr；fit/slope_cyc_per_warp_instr=4.4207 cyc/warp-instr；fit/intercept_cyc=20.901 cyc；fit/r2=0.99476 R²；fit/points_nacc_vs_cyc_per_iter/0/0=8 independent accumulators；fit/points_nacc_vs_cyc_per_iter/0/1=55.0032 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/1/0=16 independent accumulators；fit/points_nacc_vs_cyc_per_iter/1/1=100.0064 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/2/0=32 independent accumulators；fit/points_nacc_vs_cyc_per_iter/2/1=152.0128 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/3/0=64 independent accumulators；fit/points_nacc_vs_cyc_per_iter/3/1=307.0656 cyc/iteration；fit/physical_floor=1.0 cyc/warp-instr | `get c:compute_units_ext/7d2c0d62` · [未报告字段](#missing-3a66e5464543) |

## 执行旁证与缺项

| 对应工况 | 状态 | 执行条件或原格未给的量 |
| --- | --- | --- |
| <a id="v-1646efe417dd"></a>`get c:compute_units_ext/74f8e768` · [未报告字段](#missing-3a66e5464543) | 核验 | 启动资源/regs_per_thread=95 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=128 count；启动资源/regs_used_of_65536=12160 reg32；sass/loop_instr_total=228 code instruction count；sass/target_opcode_in_backedge=64 code instruction count；sass/expected=64 code instruction count |
| <a id="v-18a12fd0ec1e"></a>`get c:compute_units_ext/92460b24` · [未报告字段](#missing-3a66e5464543) | 核验 | 启动资源/regs_per_thread=28 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=1024 count；启动资源/regs_used_of_65536=28672 reg32；sass/loop_instr_total=37 code instruction count；sass/target_opcode_in_backedge=8 code instruction count；sass/expected=8 code instruction count |
| <a id="v-d1f710fb3d8c"></a>`get c:compute_units_ext/7d2c0d62` · [未报告字段](#missing-3a66e5464543) | 核验 | 启动资源/regs_per_thread=95 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=32 count；启动资源/regs_used_of_65536=3040 reg32；sass/loop_instr_total=228 code instruction count；sass/target_opcode_in_backedge=64 code instruction count；sass/expected=64 code instruction count |

## 哪些字段在所选工况缺测

| 受影响的操作 | 原格显式为空的字段 | 读法 |
| --- | --- | --- |
| <a id="missing-3a66e5464543"></a>CVT_E4M3X2 | coexist_degradation、latency_cyc、pct_of_structural_limit 均为 null | 适用于在本页回引此行的 3 个具体工况；其余测量按各工况的原键和计时窗读取。 |
