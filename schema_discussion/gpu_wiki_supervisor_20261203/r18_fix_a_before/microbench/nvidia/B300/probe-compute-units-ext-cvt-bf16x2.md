# 各发射条件下的 CVT_BF16X2

选择指令和活动 warp 后，先核独立累加器、掩码和共存负载。op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。循环回边中的代价包括控制指令。 [返回主题](instructions.md#units-cvt-bf16x2) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：执行单元=cvt/format-unit；被测指令=CVT_BF16X2；格式=fp32->bf16x2；谓词=all-32-lane；探针=compute_units_ext.cu；驱动脚本=drive_compute_units_ext.py；GPU=1。

**table**

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-65894e665933"></a>CVT_BF16X2<br>未列计时窗；阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=1；依赖=single-chain (slope-fit)；共跑=exclusive；阶段=table | fit/slope_cyc_per_op=0.0 cyc/op；fit/intercept_loop_overhead_cyc=25.01 cyc；fit/r2=0.27826 R²；fit/points_chain_vs_cyc_per_iter/0/0=4 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/0/1=25.0104 cyc/iteration；fit/points_chain_vs_cyc_per_iter/1/0=8 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/1/1=25.0104 cyc/iteration；fit/points_chain_vs_cyc_per_iter/2/0=16 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/2/1=25.0096 cyc/iteration；fit/points_chain_vs_cyc_per_iter/3/0=32 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/3/1=25.0112 cyc/iteration | `get c:compute_units_ext/04a6e899` · [未报告字段](#missing-9b922faa93d1) |

**独立累加器**

固定条件：未列计时窗；measured；CVT_BF16X2；共跑=exclusive；阶段=ilp。

| 操作数、并发及工作集 | throughput_op_per_cyc_sm (op/cyc/SM) | elem_per_cyc_sm (elem/cyc/SM) | issue_occupancy_cyc_per_unit_per_warp (cyc/unit/warp) | cyc_per_loop_instr (cyc/loop-instr) | 授权查询 |
| --- | --- | --- | --- | --- | --- |
| <a id="v-446f54d004b1"></a>线程=64；掩码=0x3；活动 warp=[0, 1]；调度器=[0, 1]；独立累加器=32；依赖=all-independent | 28.052 | 28.052 | 4.5629 | 2.0859 | `get c:compute_units_ext/21cedf32` · [未报告字段](#missing-b85f5abd8ed4) |
| <a id="v-7c4761899641"></a>线程=64；掩码=0x3；活动 warp=[0, 1]；调度器=[0, 1]；独立累加器=16；依赖=all-independent | 24.974 | 24.974 | 5.1254 | 2.1581 | `get c:compute_units_ext/29827002` · [未报告字段](#missing-b85f5abd8ed4) |
| <a id="v-cc3dfba275ca"></a>线程=64；掩码=0x3；活动 warp=[0, 1]；调度器=[0, 1]；独立累加器=4；依赖=all-independent | 14.222 | 14.222 | 9.0004 | 2.5715 | `get c:compute_units_ext/370f3ea7` · [未报告字段](#missing-b85f5abd8ed4) |
| <a id="v-541f731e348a"></a>线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=4；依赖=all-independent | 7.111 | 7.111 | 9.0004 | 2.5715 | `get c:compute_units_ext/383bbf7f` · [未报告字段](#missing-b85f5abd8ed4) |
| <a id="v-ff0ed4678450"></a>线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=8；依赖=all-independent | 10.239 | 10.239 | 6.2504 | 2.2729 | `get c:compute_units_ext/3a9c8ca1` · [未报告字段](#missing-b85f5abd8ed4) |
| <a id="v-cad699b75b5b"></a>线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=2；依赖=all-independent | 4.741 | 4.741 | 13.5004 | 2.7001 | `get c:compute_units_ext/47c73eb2` · [未报告字段](#missing-b85f5abd8ed4) |
| <a id="v-f786a717187b"></a>线程=64；掩码=0x3；活动 warp=[0, 1]；调度器=[0, 1]；独立累加器=64；依赖=all-independent | 29.89 | 29.89 | 4.2824 | 2.0453 | `get c:compute_units_ext/605ba6e8` · [未报告字段](#missing-b85f5abd8ed4) |
| <a id="v-24eabe2d19da"></a>线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=32；依赖=all-independent | 14.026 | 14.026 | 4.5629 | 2.0859 | `get c:compute_units_ext/65777815` · [未报告字段](#missing-b85f5abd8ed4) |
| <a id="v-3e0d595aa839"></a>线程=64；掩码=0x3；活动 warp=[0, 1]；调度器=[0, 1]；独立累加器=2；依赖=all-independent | 9.481 | 9.481 | 13.5004 | 2.7001 | `get c:compute_units_ext/784fc2ae` · [未报告字段](#missing-b85f5abd8ed4) |
| <a id="v-71b30e0098b3"></a>线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=64；依赖=all-independent | 14.944 | 14.944 | 4.2827 | 2.0455 | `get c:compute_units_ext/7acd874d` · [未报告字段](#missing-b85f5abd8ed4) |
| <a id="v-02745ad01b21"></a>线程=64；掩码=0x3；活动 warp=[0, 1]；调度器=[0, 1]；独立累加器=1；依赖=single-chain | 5.12 | 5.12 | 25.0004 | 3.125 | `get c:compute_units_ext/9ed5fba2` · [未报告字段](#missing-b85f5abd8ed4) |
| <a id="v-53614a45731c"></a>线程=64；掩码=0x3；活动 warp=[0, 1]；调度器=[0, 1]；独立累加器=8；依赖=all-independent | 20.479 | 20.479 | 6.2504 | 2.2729 | `get c:compute_units_ext/b86ef8fc` · [未报告字段](#missing-b85f5abd8ed4) |
| <a id="v-af2b4c15b71c"></a>线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=16；依赖=all-independent | 12.487 | 12.487 | 5.1254 | 2.1581 | `get c:compute_units_ext/ce449040` · [未报告字段](#missing-b85f5abd8ed4) |

**共存负载**

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-c60539573461"></a>CVT_BF16X2<br>未列计时窗；measured | 线程=128；掩码=0xe；活动 warp=[1, 2, 3]；调度器=[1, 2, 3]；独立累加器=8；依赖=all-independent；共跑=with FFMA (A1s0_B3s123)；阶段=coex | throughput_op_per_cyc_sm=30.715 op/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=6.2509 cyc/unit/warp；共存/solo_cyc_per_unit=6.2509 cyc/unit；共存/coex_cyc_per_unit=6.2509 cyc/unit；共存/degradation_x=1.0 ratio；共存/solo_op_per_cyc_sm=30.715 op/cyc/SM；共存/coex_op_per_cyc_sm=30.715 op/cyc/SM；共存/window_overlap=1.0 ratio；共存/summed_vs_best_solo=1.3623311085788703 ratio | `get c:compute_units_ext/67ce35f6` · [未报告字段](#missing-c2aec9faaa33) |

## 执行旁证与缺项

共同值：启动资源/spill_bytes = 0 B。

| 对应工况 | 状态 | 启动资源/regs_per_thread (reg32/thread) | 启动资源/threads (count) | 启动资源/regs_used_of_65536 (reg32) | sass/loop_instr_total (code instruction count) | sass/target_opcode_in_backedge (code instruction count) | sass/expected (code instruction count) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="v-8ae8bf4297dc"></a>`get c:compute_units_ext/04a6e899` · [未报告字段](#missing-9b922faa93d1) | 核验 | 20 | 32 | 640 | 8 | 1 | 32 |
| <a id="v-eee3dce62854"></a>`get c:compute_units_ext/21cedf32` · [未报告字段](#missing-b85f5abd8ed4) | 核验 | 44 | 64 | 2816 | 70 | 32 | 32 |
| <a id="v-cccd2f95a7f3"></a>`get c:compute_units_ext/29827002` · [未报告字段](#missing-b85f5abd8ed4) | 核验 | 31 | 64 | 1984 | 38 | 16 | 16 |
| <a id="v-f947ec5201b1"></a>`get c:compute_units_ext/370f3ea7` · [未报告字段](#missing-b85f5abd8ed4) | 核验 | 20 | 64 | 1280 | 14 | 4 | 4 |
| <a id="v-65814b2014c5"></a>`get c:compute_units_ext/383bbf7f` · [未报告字段](#missing-b85f5abd8ed4) | 核验 | 20 | 32 | 640 | 14 | 4 | 4 |
| <a id="v-c2e878581674"></a>`get c:compute_units_ext/3a9c8ca1` · [未报告字段](#missing-b85f5abd8ed4) | 核验 | 24 | 32 | 768 | 22 | 8 | 8 |
| <a id="v-7a8a2d584346"></a>`get c:compute_units_ext/47c73eb2` · [未报告字段](#missing-b85f5abd8ed4) | 核验 | 22 | 32 | 704 | 10 | 2 | 2 |
| <a id="v-1856bd5db03d"></a>`get c:compute_units_ext/605ba6e8` · [未报告字段](#missing-b85f5abd8ed4) | 核验 | 79 | 64 | 5056 | 134 | 64 | 64 |
| <a id="v-993512e03fa4"></a>`get c:compute_units_ext/65777815` · [未报告字段](#missing-b85f5abd8ed4) | 核验 | 44 | 32 | 1408 | 70 | 32 | 32 |
| <a id="v-cc18c3e0cdcd"></a>`get c:compute_units_ext/784fc2ae` · [未报告字段](#missing-b85f5abd8ed4) | 核验 | 22 | 64 | 1408 | 10 | 2 | 2 |
| <a id="v-6854c6a77aff"></a>`get c:compute_units_ext/7acd874d` · [未报告字段](#missing-b85f5abd8ed4) | 核验 | 79 | 32 | 2528 | 134 | 64 | 64 |
| <a id="v-43147969d5d4"></a>`get c:compute_units_ext/9ed5fba2` · [未报告字段](#missing-b85f5abd8ed4) | 核验 | 18 | 64 | 1152 | 8 | 1 | 1 |
| <a id="v-0f070a03cdbb"></a>`get c:compute_units_ext/b86ef8fc` · [未报告字段](#missing-b85f5abd8ed4) | 核验 | 24 | 64 | 1536 | 22 | 8 | 8 |
| <a id="v-52d114f215ea"></a>`get c:compute_units_ext/ce449040` · [未报告字段](#missing-b85f5abd8ed4) | 核验 | 31 | 32 | 992 | 38 | 16 | 16 |
| <a id="v-2ffb85b3c926"></a>`get c:compute_units_ext/67ce35f6` · [未报告字段](#missing-c2aec9faaa33) | 核验 | 28 | 128 | 3584 | — | — | — |

## 哪些字段在所选工况缺测

| 操作 | 这些工况未给的字段 | 对应工况数 |
| --- | --- | --- |
| <a id="missing-9b922faa93d1"></a>CVT_BF16X2 | coexist_degradation、cyc_per_loop_instr、elem_per_cyc_sm、issue_occupancy_cyc_per_unit_per_warp、latency_cyc、pct_of_structural_limit、throughput_op_per_cyc_sm 为 null | 1 |
| <a id="missing-b85f5abd8ed4"></a>CVT_BF16X2 | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 13 |
| <a id="missing-c2aec9faaa33"></a>CVT_BF16X2 | cyc_per_loop_instr、elem_per_cyc_sm、latency_cyc、pct_of_structural_limit、sass/confirmed、共存/neutral_control_x、共存/over_control_x 为 null | 1 |
