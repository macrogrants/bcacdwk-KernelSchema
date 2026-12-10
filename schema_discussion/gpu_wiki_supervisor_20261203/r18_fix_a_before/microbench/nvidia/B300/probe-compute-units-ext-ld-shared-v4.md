# 各发射条件下的 LD_SHARED_V4

选择指令和活动 warp 后，先核独立累加器、掩码和共存负载。op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。循环回边中的代价包括控制指令。 [返回主题](instructions.md#units-ld-shared-v4) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：执行单元=LSU(shared)；被测指令=LD_SHARED_V4；格式=b32x4；谓词=all-32-lane；探针=compute_units_ext.cu；驱动脚本=drive_compute_units_ext.py；GPU=1。

**共存负载**

固定条件：未列计时窗；measured；LD_SHARED_V4；独立累加器=8；依赖=all-independent；阶段=coex。

同一格的值依表头顺序排列。— 表示该工况未给此项。

| 操作数、并发及工作集 | throughput_op_per_cyc_sm (op/cyc/SM) / issue_occupancy_cyc_per_unit_per_warp (cyc/unit/warp) / 共存/solo_cyc_per_unit (cyc/unit) | 共存/coex_cyc_per_unit (cyc/unit) / 共存/degradation_x (ratio) / 共存/neutral_control_x (ratio) | 共存/over_control_x (ratio) / 共存/solo_op_per_cyc_sm (op/cyc/SM) / 共存/coex_op_per_cyc_sm (op/cyc/SM) | 共存/window_overlap (ratio) / 共存/summed_vs_best_solo (ratio) | 授权查询 |
| --- | --- | --- | --- | --- | --- |
| <a id="v-8eefb6c6e79b"></a>线程=512；掩码=0x1110；活动 warp=[4, 8, 12]；调度器=[0]；共跑=with FFMA (A1s0_B3s0) | 2.772 / 34.6378 / 27.2061 | 34.6378 / 1.273163003885158 / 1.0026284712963316 | 1.2698253045208694 / 3.529 / 2.772 | 0.818 / 0.8912359550561797 | `get c:compute_units_ext/04521c17` · [未报告字段](#missing-ae7aefc25937) |
| <a id="v-98842605f66c"></a>线程=128；掩码=0x1；活动 warp=[0]；调度器=[0]；共跑=with DADD-depchain(neutral) (A1s0_B3s123) | 1.219 / 26.2504 / 26.2504 | 26.2504 / 1.0 / 1.0 | 1.0 / 1.219 / 1.219 | 1.0 / 1.723871733966746 | `get c:compute_units_ext/7c8406fe` · [未报告字段](#missing-ae7aefc25937) |
| <a id="v-77eefded2f7e"></a>线程=128；掩码=0x1；活动 warp=[0]；调度器=[0]；共跑=with FFMA (A1s0_B3s123) | 1.59 / 20.1256 / 20.1256 | 20.1256 / 1.0 / 1.0 | 1.0 / 1.59 / 1.59 | 1.0 / 1.0476190476190477 | `get c:compute_units_ext/128f0df6` · [未报告字段](#missing-ae7aefc25937) |
| <a id="v-d6bd492b0ecb"></a>线程=128；掩码=0xe；活动 warp=[1, 2, 3]；调度器=[1, 2, 3]；共跑=with FFMA (A1s0_B3s123) | 4.738 / 20.2604 / 20.2602 | 20.2604 / 1.000009871570863 / 1.0 | 1.000009871570863 / 4.738 / 4.738 | 0.999 / 1.4257345673465722 | `get c:compute_units_ext/d8fd3a12` · [未报告字段](#missing-ae7aefc25937) |

**独立累加器**

固定条件：未列计时窗；共跑=exclusive；阶段=ilp。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-63ddf20cfac4"></a>LD_SHARED_V4<br>measured | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=16；依赖=all-independent | throughput_op_per_cyc_sm=6.263 op/cyc/SM；elem_per_cyc_sm=25.051 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=20.4386 cyc/unit/warp；cyc_per_loop_instr=2.4963 cyc/loop-instr | `get c:compute_units_ext/2e3e8844` · [未报告字段](#missing-c32d494ccd8c) |
| <a id="v-6d19fd0612e8"></a>LD_SHARED_V4<br>measured | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=16；依赖=all-independent | throughput_op_per_cyc_sm=1.684 op/cyc/SM；elem_per_cyc_sm=6.737 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=19.0007 cyc/unit/warp；cyc_per_loop_instr=2.3207 cyc/loop-instr | `get c:compute_units_ext/4b501543` · [未报告字段](#missing-c32d494ccd8c) |
| <a id="v-c3c48d1ef109"></a>LD_SHARED_V4<br>measured | 线程=64；掩码=0x3；活动 warp=[0, 1]；调度器=[0, 1]；独立累加器=8；依赖=all-independent | throughput_op_per_cyc_sm=2.667 op/cyc/SM；elem_per_cyc_sm=10.666 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=24.0005 cyc/unit/warp；cyc_per_loop_instr=2.8657 cyc/loop-instr | `get c:compute_units_ext/4ed0eeea` · [未报告字段](#missing-c32d494ccd8c) |
| <a id="v-ebd4f570a7fb"></a>LD_SHARED_V4<br>measured | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=32；依赖=all-independent | throughput_op_per_cyc_sm=1.848 op/cyc/SM；elem_per_cyc_sm=7.393 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=17.3136 cyc/unit/warp；cyc_per_loop_instr=2.1146 cyc/loop-instr | `get c:compute_units_ext/8aea2ae7` · [未报告字段](#missing-c32d494ccd8c) |
| <a id="v-1862e16f1e56"></a>LD_SHARED_V4<br>measured | 线程=64；掩码=0x3；活动 warp=[0, 1]；调度器=[0, 1]；独立累加器=1；依赖=single-chain | throughput_op_per_cyc_sm=1.049 op/cyc/SM；elem_per_cyc_sm=4.197 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=61.0005 cyc/unit/warp；cyc_per_loop_instr=5.5455 cyc/loop-instr | `get c:compute_units_ext/983b10d3` · [未报告字段](#missing-c32d494ccd8c) |
| <a id="v-eb302fe4c194"></a>LD_SHARED_V4<br>measured | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=2；依赖=all-independent | throughput_op_per_cyc_sm=3.555 op/cyc/SM；elem_per_cyc_sm=14.222 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=36.0008 cyc/unit/warp；cyc_per_loop_instr=3.7896 cyc/loop-instr | `get c:compute_units_ext/b6930648` · [未报告字段](#missing-c32d494ccd8c) |
| <a id="v-b54cc0d70159"></a>LD_SHARED_V4<br>measured | 线程=64；掩码=0x3；活动 warp=[0, 1]；调度器=[0, 1]；独立累加器=2；依赖=all-independent | throughput_op_per_cyc_sm=1.778 op/cyc/SM；elem_per_cyc_sm=7.111 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=36.0005 cyc/unit/warp；cyc_per_loop_instr=3.7895 cyc/loop-instr | `get c:compute_units_ext/bd8c3fe2` · [未报告字段](#missing-c32d494ccd8c) |
| <a id="v-b40bc7cd917a"></a>LD_SHARED_V4<br>measured | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=8；依赖=all-independent | throughput_op_per_cyc_sm=5.333 op/cyc/SM；elem_per_cyc_sm=21.333 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=24.0009 cyc/unit/warp；cyc_per_loop_instr=2.8658 cyc/loop-instr | `get c:compute_units_ext/bf606ad5` · [未报告字段](#missing-c32d494ccd8c) |
| <a id="v-0a2a2af3ebf8"></a>LD_SHARED_V4<br>measured | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=8；依赖=all-independent | throughput_op_per_cyc_sm=1.384 op/cyc/SM；elem_per_cyc_sm=5.535 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=23.1254 cyc/unit/warp；cyc_per_loop_instr=2.7612 cyc/loop-instr | `get c:compute_units_ext/c242b918` · [未报告字段](#missing-c32d494ccd8c) |
| <a id="v-2c7ba6c5a4c8"></a>LD_SHARED_V4<br>measured | 线程=256；掩码=0xff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7]；调度器=[0, 1, 2, 3]；独立累加器=2；依赖=all-independent | throughput_op_per_cyc_sm=6.481 op/cyc/SM；elem_per_cyc_sm=25.923 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=39.5009 cyc/unit/warp；cyc_per_loop_instr=4.158 cyc/loop-instr | `get c:compute_units_ext/d74805aa` · [未报告字段](#missing-c32d494ccd8c) |
| <a id="v-e8bcbc3130d8"></a>LD_SHARED_V4<br>measured | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=1；依赖=single-chain | throughput_op_per_cyc_sm=2.098 op/cyc/SM；elem_per_cyc_sm=8.393 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=61.0006 cyc/unit/warp；cyc_per_loop_instr=5.5455 cyc/loop-instr | `get c:compute_units_ext/dcc5a3e1` · [未报告字段](#missing-c32d494ccd8c) |
| <a id="v-996d9f4115b5"></a>LD_SHARED_V4<br>measured | 线程=64；掩码=0x3；活动 warp=[0, 1]；调度器=[0, 1]；独立累加器=16；依赖=all-independent | throughput_op_per_cyc_sm=3.23 op/cyc/SM；elem_per_cyc_sm=12.921 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=19.813 cyc/unit/warp；cyc_per_loop_instr=2.4199 cyc/loop-instr | `get c:compute_units_ext/e1887e81` · [未报告字段](#missing-c32d494ccd8c) |
| <a id="v-7c86f1297fc5"></a>LD_SHARED_V4<br>measured | 线程=256；掩码=0xff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7]；调度器=[0, 1, 2, 3]；独立累加器=1；依赖=single-chain | throughput_op_per_cyc_sm=3.938 op/cyc/SM；elem_per_cyc_sm=15.754 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=65.0007 cyc/unit/warp；cyc_per_loop_instr=5.9092 cyc/loop-instr | `get c:compute_units_ext/e9136688` · [未报告字段](#missing-c32d494ccd8c) |
| <a id="v-e2a108ef265e"></a>LD_SHARED_V4<br>measured | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=2；依赖=all-independent | throughput_op_per_cyc_sm=0.901 op/cyc/SM；elem_per_cyc_sm=3.606 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=35.5004 cyc/unit/warp；cyc_per_loop_instr=3.7369 cyc/loop-instr | `get c:compute_units_ext/efce5aec` · [未报告字段](#missing-c32d494ccd8c) |
| <a id="v-4dae2e448fb4"></a>LD_SHARED_V4<br>measured | 线程=64；掩码=0x3；活动 warp=[0, 1]；调度器=[0, 1]；独立累加器=4；依赖=all-independent | throughput_op_per_cyc_sm=2.695 op/cyc/SM；elem_per_cyc_sm=10.779 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=23.7505 cyc/unit/warp；cyc_per_loop_instr=2.7143 cyc/loop-instr | `get c:compute_units_ext/f8c9a6a9` · [未报告字段](#missing-c32d494ccd8c) |
| <a id="v-a206cd49e26e"></a>LD_SHARED_V4<br>measured | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=4；依赖=all-independent | throughput_op_per_cyc_sm=1.376 op/cyc/SM；elem_per_cyc_sm=5.505 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=23.2504 cyc/unit/warp；cyc_per_loop_instr=2.6572 cyc/loop-instr | `get c:compute_units_ext/f9afe1a2` · [未报告字段](#missing-c32d494ccd8c) |
| <a id="v-e5a82fa99fc3"></a>LD_SHARED_V4<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=64；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/50527d05` · [未报告字段](#missing-9123fc73b0e4) |
| <a id="v-5822b096cdf9"></a>LD_SHARED_V4<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=64；掩码=0x3；活动 warp=[0, 1]；调度器=[0, 1]；独立累加器=64；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/25f02f9d` · [未报告字段](#missing-9123fc73b0e4) |
| <a id="v-dce74cce8720"></a>LD_SHARED_V4<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=64；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/9092320c` · [未报告字段](#missing-9123fc73b0e4) |
| <a id="v-c085f838f4af"></a>LD_SHARED_V4<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=256；掩码=0xff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7]；调度器=[0, 1, 2, 3]；独立累加器=64；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/0ff61531` · [未报告字段](#missing-9123fc73b0e4) |
| <a id="v-1dc594fcf167"></a>LD_SHARED_V4<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=512；掩码=0xffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]；调度器=[0, 1, 2, 3]；独立累加器=64；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/5301f3af` · [未报告字段](#missing-9123fc73b0e4) |

**table**

固定条件：未列计时窗；阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻；LD_SHARED_V4；共跑=exclusive；阶段=table。

| 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- |
| <a id="v-3d369a53c5c7"></a>线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=64；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/b4f0ebda` · [未报告字段](#missing-9123fc73b0e4) |
| <a id="v-670047ecca49"></a>线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=1；依赖=single-chain (slope-fit) | fit/slope_cyc_per_op=4.3131 cyc/op；fit/intercept_loop_overhead_cyc=56.315 cyc；fit/r2=0.99779 R²；fit/points_chain_vs_cyc_per_iter/0/0=4 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/0/1=73.0104 cyc/iteration；fit/points_chain_vs_cyc_per_iter/1/0=8 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/1/1=89.0104 cyc/iteration；fit/points_chain_vs_cyc_per_iter/2/0=16 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/2/1=129.0112 cyc/iteration；fit/points_chain_vs_cyc_per_iter/3/0=32 dependent-chain instructions；fit/points_chain_vs_cyc_per_iter/3/1=193.0112 cyc/iteration | `get c:compute_units_ext/0c4406f7` · [未报告字段](#missing-9123fc73b0e4) |
| <a id="v-36c6f0ec5fb8"></a>线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=64；依赖=all-independent | fit/slope_cyc_per_warp_instr=4.9849 cyc/warp-instr；fit/intercept_cyc=231.726 cyc；fit/r2=0.54115 R²；fit/points_nacc_vs_cyc_per_iter/0/0=8 independent accumulators；fit/points_nacc_vs_cyc_per_iter/0/1=185.0032 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/1/0=16 independent accumulators；fit/points_nacc_vs_cyc_per_iter/1/1=304.0064 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/2/0=32 independent accumulators；fit/points_nacc_vs_cyc_per_iter/2/1=554.0128 cyc/iteration；fit/points_nacc_vs_cyc_per_iter/3/0=64 independent accumulators；fit/points_nacc_vs_cyc_per_iter/3/1=482.0672 cyc/iteration；fit/physical_floor=1.0 cyc/warp-instr | `get c:compute_units_ext/4836bf59` · [未报告字段](#missing-9123fc73b0e4) |

## 执行旁证与缺项

共同值：启动资源/spill_bytes = 0 B。

| 对应工况 | 状态 | 启动资源/regs_per_thread (reg32/thread) | 启动资源/threads (count) | 启动资源/regs_used_of_65536 (reg32) | sass/loop_instr_total (code instruction count) | sass/target_opcode_in_backedge (code instruction count) | sass/expected (code instruction count) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="v-b1e697672282"></a>`get c:compute_units_ext/04521c17` · [未报告字段](#missing-ae7aefc25937) | 核验 | 40 | 512 | 20480 | — | — | — |
| <a id="v-1e54dc8d21f6"></a>`get c:compute_units_ext/2e3e8844` · [未报告字段](#missing-c32d494ccd8c) | 核验 | 40 | 128 | 5120 | 131 | 16 | 16 |
| <a id="v-ca5cc44da7d5"></a>`get c:compute_units_ext/4b501543` · [未报告字段](#missing-c32d494ccd8c) | 核验 | 40 | 32 | 1280 | 131 | 16 | 16 |
| <a id="v-a1229e4e8d42"></a>`get c:compute_units_ext/4ed0eeea` · [未报告字段](#missing-c32d494ccd8c) | 核验 | 33 | 64 | 2112 | 67 | 8 | 8 |
| <a id="v-d7c120a2c5a4"></a>`get c:compute_units_ext/7c8406fe` · [未报告字段](#missing-ae7aefc25937) | 核验 | 33 | 128 | 4224 | — | — | — |
| <a id="v-6c97a3527084"></a>`get c:compute_units_ext/8aea2ae7` · [未报告字段](#missing-c32d494ccd8c) | 核验 | 56 | 32 | 1792 | 262 | 32 | 32 |
| <a id="v-a48cf7b2df4e"></a>`get c:compute_units_ext/983b10d3` · [未报告字段](#missing-c32d494ccd8c) | 核验 | 23 | 64 | 1472 | 11 | 1 | 1 |
| <a id="v-1b54246394bf"></a>`get c:compute_units_ext/b6930648` · [未报告字段](#missing-c32d494ccd8c) | 核验 | 24 | 128 | 3072 | 19 | 2 | 2 |
| <a id="v-3aa6eb973a5e"></a>`get c:compute_units_ext/bd8c3fe2` · [未报告字段](#missing-c32d494ccd8c) | 核验 | 24 | 64 | 1536 | 19 | 2 | 2 |
| <a id="v-af87be1417ea"></a>`get c:compute_units_ext/bf606ad5` · [未报告字段](#missing-c32d494ccd8c) | 核验 | 33 | 128 | 4224 | 67 | 8 | 8 |
| <a id="v-a3605e6657aa"></a>`get c:compute_units_ext/c242b918` · [未报告字段](#missing-c32d494ccd8c) | 核验 | 33 | 32 | 1056 | 67 | 8 | 8 |
| <a id="v-245a2d42c35d"></a>`get c:compute_units_ext/d74805aa` · [未报告字段](#missing-c32d494ccd8c) | 核验 | 24 | 256 | 6144 | 19 | 2 | 2 |
| <a id="v-fcdf1c8959a5"></a>`get c:compute_units_ext/dcc5a3e1` · [未报告字段](#missing-c32d494ccd8c) | 核验 | 23 | 128 | 2944 | 11 | 1 | 1 |
| <a id="v-c34c85ebe6ce"></a>`get c:compute_units_ext/e1887e81` · [未报告字段](#missing-c32d494ccd8c) | 核验 | 40 | 64 | 2560 | 131 | 16 | 16 |
| <a id="v-b7627807d757"></a>`get c:compute_units_ext/e9136688` · [未报告字段](#missing-c32d494ccd8c) | 核验 | 23 | 256 | 5888 | 11 | 1 | 1 |
| <a id="v-073773f75a3c"></a>`get c:compute_units_ext/efce5aec` · [未报告字段](#missing-c32d494ccd8c) | 核验 | 24 | 32 | 768 | 19 | 2 | 2 |
| <a id="v-22bae48dad87"></a>`get c:compute_units_ext/f8c9a6a9` · [未报告字段](#missing-c32d494ccd8c) | 核验 | 31 | 64 | 1984 | 35 | 4 | 4 |
| <a id="v-78edf933e3ea"></a>`get c:compute_units_ext/f9afe1a2` · [未报告字段](#missing-c32d494ccd8c) | 核验 | 31 | 32 | 992 | 35 | 4 | 4 |
| <a id="v-e7b634f252fb"></a>`get c:compute_units_ext/50527d05` · [未报告字段](#missing-9123fc73b0e4) | 核验 | 126 | 32 | 4032 | 326 | 32 | 64 |
| <a id="v-a13c07e82a32"></a>`get c:compute_units_ext/25f02f9d` · [未报告字段](#missing-9123fc73b0e4) | 核验 | 126 | 64 | 8064 | 326 | 32 | 64 |
| <a id="v-ec91c1db22e1"></a>`get c:compute_units_ext/9092320c` · [未报告字段](#missing-9123fc73b0e4) | 核验 | 126 | 128 | 16128 | 326 | 32 | 64 |
| <a id="v-331188fd0cae"></a>`get c:compute_units_ext/b4f0ebda` · [未报告字段](#missing-9123fc73b0e4) | 核验 | 126 | 128 | 16128 | 326 | 32 | 64 |
| <a id="v-23454cacfab0"></a>`get c:compute_units_ext/0ff61531` · [未报告字段](#missing-9123fc73b0e4) | 核验 | 126 | 256 | 32256 | 326 | 32 | 64 |
| <a id="v-8e0d8fb17e0e"></a>`get c:compute_units_ext/5301f3af` · [未报告字段](#missing-9123fc73b0e4) | 核验 | 126 | 512 | 64512 | 326 | 32 | 64 |
| <a id="v-c258663c489a"></a>`get c:compute_units_ext/0c4406f7` · [未报告字段](#missing-9123fc73b0e4) | 核验 | 23 | 32 | 736 | 73 | 1 | 32 |
| <a id="v-ba411194d388"></a>`get c:compute_units_ext/4836bf59` · [未报告字段](#missing-9123fc73b0e4) | 核验 | 126 | 32 | 4032 | 326 | 32 | 64 |
| <a id="v-f4e472b8b1c3"></a>`get c:compute_units_ext/128f0df6` · [未报告字段](#missing-ae7aefc25937) | 核验 | 40 | 128 | 5120 | — | — | — |
| <a id="v-ece9f75ecbc2"></a>`get c:compute_units_ext/d8fd3a12` · [未报告字段](#missing-ae7aefc25937) | 核验 | 40 | 128 | 5120 | — | — | — |

## 哪些字段在所选工况缺测

| 操作 | 这些工况未给的字段 | 对应工况数 |
| --- | --- | --- |
| <a id="missing-ae7aefc25937"></a>LD_SHARED_V4 | cyc_per_loop_instr、elem_per_cyc_sm、latency_cyc、pct_of_structural_limit、sass/confirmed 为 null | 4 |
| <a id="missing-c32d494ccd8c"></a>LD_SHARED_V4 | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 16 |
| <a id="missing-9123fc73b0e4"></a>LD_SHARED_V4 | coexist_degradation、cyc_per_loop_instr、elem_per_cyc_sm、issue_occupancy_cyc_per_unit_per_warp、latency_cyc、pct_of_structural_limit、throughput_op_per_cyc_sm 为 null | 8 |
