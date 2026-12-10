# 各发射条件下的 CVT_E2M1X2

选择指令和活动 warp 后，先核独立累加器、掩码和共存负载。op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。循环回边中的代价包括控制指令。 [返回主题](instructions.md#units-cvt-e2m1x2) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：执行单元=cvt/format-unit；被测指令=CVT_E2M1X2；格式=fp32->fp4e2m1x2；依赖=all-independent；共跑=exclusive；谓词=all-32-lane；探针=compute_units_ext.cu；驱动脚本=drive_compute_units_ext.py；GPU=1；阶段=table。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-c73e94390231"></a>CVT_E2M1X2<br>源格未单列计时窗；measured | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=64 | throughput_op_per_cyc_sm=53.357 op/cyc/SM；elem_per_cyc_sm=53.357 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=4.7979 cyc/unit/warp；cyc_per_loop_instr=1.3468 cyc/loop-instr | `get c:compute_units_ext/e9ee1b52` · [未报告字段](#missing-7ae9ae1095b0) |
| <a id="v-fac91078f9f2"></a>CVT_E2M1X2<br>源格未单列计时窗；measured；接近平稳吞吐 | 线程=1024；掩码=0xffffffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]；调度器=[0, 1, 2, 3]；独立累加器=8 | throughput_op_per_cyc_sm=49.99 op/cyc/SM；elem_per_cyc_sm=49.99 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=40.9685 cyc/unit/warp；cyc_per_loop_instr=8.8581 cyc/loop-instr | `get c:compute_units_ext/b5a0941f` · [未报告字段](#missing-7ae9ae1095b0) |
| <a id="v-c9339425c34d"></a>CVT_E2M1X2<br>源格未单列计时窗；measured；斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=64 | throughput_op_per_cyc_sm=13.339 op/cyc/SM；elem_per_cyc_sm=13.339 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=4.4207 cyc/unit/warp；cyc_per_loop_instr=1.3468 cyc/loop-instr；fit/slope_cyc_per_warp_instr=4.4207 cyc/warp-instr；fit/intercept_cyc=20.901 cyc；fit/r2=0.99476 R²；fit/points_nacc_vs_cyc_per_iter/0/0=8 independent accumulators；fit/points_nacc_vs_cyc_per_iter/0/1=55.0032 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/1/0=16 independent accumulators；fit/points_nacc_vs_cyc_per_iter/1/1=100.0064 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/2/0=32 independent accumulators；fit/points_nacc_vs_cyc_per_iter/2/1=152.0128 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/3/0=64 independent accumulators；fit/points_nacc_vs_cyc_per_iter/3/1=307.0656 cyc/iteration；fit/physical_floor=1.0 cyc/warp-instr | `get c:compute_units_ext/2d6ab202` · [未报告字段](#missing-7ae9ae1095b0) |

## 执行旁证与缺项

| 对应工况 | 状态 | 执行条件或原格未给的量 |
| --- | --- | --- |
| <a id="v-68a5f2e5d28e"></a>`get c:compute_units_ext/e9ee1b52` · [未报告字段](#missing-7ae9ae1095b0) | 核验 | 启动资源/regs_per_thread=95 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=128 count；启动资源/regs_used_of_65536=12160 reg32；sass/loop_instr_total=228 code instruction count；sass/target_opcode_in_backedge=64 code instruction count；sass/expected=64 code instruction count |
| <a id="v-6dec6705a6d0"></a>`get c:compute_units_ext/b5a0941f` · [未报告字段](#missing-7ae9ae1095b0) | 核验 | 启动资源/regs_per_thread=28 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=1024 count；启动资源/regs_used_of_65536=28672 reg32；sass/loop_instr_total=37 code instruction count；sass/target_opcode_in_backedge=8 code instruction count；sass/expected=8 code instruction count |
| <a id="v-5e631db8eb67"></a>`get c:compute_units_ext/2d6ab202` · [未报告字段](#missing-7ae9ae1095b0) | 核验 | 启动资源/regs_per_thread=95 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=32 count；启动资源/regs_used_of_65536=3040 reg32；sass/loop_instr_total=228 code instruction count；sass/target_opcode_in_backedge=64 code instruction count；sass/expected=64 code instruction count |

## 哪些字段在所选工况缺测

| 受影响的操作 | 原格显式为空的字段 | 读法 |
| --- | --- | --- |
| <a id="missing-7ae9ae1095b0"></a>CVT_E2M1X2 | coexist_degradation、latency_cyc、pct_of_structural_limit 均为 null | 适用于在本页回引此行的 3 个具体工况；其余测量按各工况的原键和计时窗读取。 |
