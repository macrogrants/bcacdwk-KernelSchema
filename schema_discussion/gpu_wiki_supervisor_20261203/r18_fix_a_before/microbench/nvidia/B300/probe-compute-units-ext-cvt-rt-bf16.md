# 各发射条件下的 CVT_RT_BF16

选择指令和活动 warp 后，先核独立累加器、掩码和共存负载。op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。循环回边中的代价包括控制指令。 [返回主题](instructions.md#units-cvt-rt-bf16) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：执行单元=cvt/format-unit；被测指令=CVT_RT_BF16；格式=fp32<->bf16；共跑=exclusive；谓词=all-32-lane；探针=compute_units_ext.cu；驱动脚本=drive_compute_units_ext.py；GPU=1；阶段=table。

固定条件：未列计时窗；measured。

| 原操作、窗口与状态 | 操作数、并发及工作集 | throughput_op_per_cyc_sm (op/cyc/SM) | elem_per_cyc_sm (elem/cyc/SM) | issue_occupancy_cyc_per_unit_per_warp (cyc/unit/warp) | cyc_per_loop_instr (cyc/loop-instr) | 该工况的其他量 | 授权查询 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="v-8529ed0a1fa9"></a>CVT_RT_BF16<br>依赖链 · 斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=1；依赖=single-chain (slope-fit) | 2.649 | 1.325 | 24.1566 | 11.5375 | latency_cyc=24.0 cyc；fit/slope_cyc_per_op=24.0 cyc/op；fit/intercept_loop_overhead_cyc=5.012 cyc；fit/r2=1.0 R²；fit/points_chain_vs_cyc_per_iter/0/0=4 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/0/1=101.0116 cyc/iteration；fit/points_chain_vs_cyc_per_iter/1/0=8 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/1/1=197.012 cyc/iteration；fit/points_chain_vs_cyc_per_iter/2/0=16 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/2/1=389.0112 cyc/iteration；fit/points_chain_vs_cyc_per_iter/3/0=32 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/3/1=773.0112 cyc/iteration | `get c:compute_units_ext/2fbfaeb6` · [未报告字段](#missing-2c111b5dde94) |
| <a id="v-7b40df6b1b21"></a>CVT_RT_BF16<br>斜率估计 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=64；依赖=all-independent | 5.044 | 2.522 | 12.5012 | 6.199 | fit/r2=1.0 R²；fit/slope_cyc_per_warp_instr=12.5012 cyc/warp-instr；fit/intercept_cyc=11.992 cyc；fit/points_nacc_vs_cyc_per_iter/0/0=8 independent accumulators；fit/points_nacc_vs_cyc_per_iter/0/1=112.004 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/1/0=16 independent accumulators；fit/points_nacc_vs_cyc_per_iter/1/1=212.008 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/2/0=32 independent accumulators；fit/points_nacc_vs_cyc_per_iter/2/1=412.032 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/3/0=64 independent accumulators；fit/points_nacc_vs_cyc_per_iter/3/1=812.0704 cyc/iteration；fit/physical_floor=1.0 cyc/warp-instr | `get c:compute_units_ext/73a9f977` · [未报告字段](#missing-e5a4d1ed5ef4) |
| <a id="v-f10e5764342c"></a>CVT_RT_BF16 | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=64；依赖=all-independent | 20.176 | 10.088 | 12.6886 | 6.199 | — | `get c:compute_units_ext/ad23f912` · [未报告字段](#missing-e5a4d1ed5ef4) |
| <a id="v-8656e37b519f"></a>CVT_RT_BF16<br>接近平稳吞吐 | 线程=1024；掩码=0xffffffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]；调度器=[0, 1, 2, 3]；独立累加器=8；依赖=all-independent | 31.99 | 15.995 | 64.019 | 26.9554 | — | `get c:compute_units_ext/de12a461` · [未报告字段](#missing-e5a4d1ed5ef4) |

## 执行旁证与缺项

共同值：启动资源/spill_bytes = 0 B。

| 对应工况 | 状态 | 启动资源/regs_per_thread (reg32/thread) | 启动资源/threads (count) | 启动资源/regs_used_of_65536 (reg32) | sass/loop_instr_total (code instruction count) | sass/target_opcode_in_backedge (code instruction count) | sass/expected (code instruction count) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="v-0f1c24bd3f5d"></a>`get c:compute_units_ext/2fbfaeb6` · [未报告字段](#missing-2c111b5dde94) | 核验 | 20 | 32 | 640 | 67 | 32 | 32 |
| <a id="v-086f2eee1c0a"></a>`get c:compute_units_ext/73a9f977` · [未报告字段](#missing-e5a4d1ed5ef4) | 核验 | 82 | 32 | 2624 | 131 | 64 | 64 |
| <a id="v-7b95ad61184d"></a>`get c:compute_units_ext/ad23f912` · [未报告字段](#missing-e5a4d1ed5ef4) | 核验 | 82 | 128 | 10496 | 131 | 64 | 64 |
| <a id="v-2d6b1ccb38c6"></a>`get c:compute_units_ext/de12a461` · [未报告字段](#missing-e5a4d1ed5ef4) | 核验 | 22 | 1024 | 22528 | 19 | 8 | 8 |

## 哪些字段在所选工况缺测

| 操作 | 这些工况未给的字段 | 对应工况数 |
| --- | --- | --- |
| <a id="missing-2c111b5dde94"></a>CVT_RT_BF16 | coexist_degradation、pct_of_structural_limit 为 null | 1 |
| <a id="missing-e5a4d1ed5ef4"></a>CVT_RT_BF16 | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |
