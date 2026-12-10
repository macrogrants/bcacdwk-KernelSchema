# 各发射条件下的 UNIFORM_XOR_ADD (xor+add on warp-uniform values)

选择指令和活动 warp 后，先核独立累加器、掩码和共存负载。op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。循环回边中的代价包括控制指令。 [返回主题](instructions.md#units-uniform-xor-add-xor-add-on-warp-uniform-values) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：执行单元=uniform-pipe(URF)；被测指令=UNIFORM_XOR_ADD (xor+add on warp-uniform values)；格式=int32(warp-uniform)；共跑=exclusive；谓词=all-32-lane；探针=compute_units_ext.cu；驱动脚本=drive_compute_units_ext.py；GPU=1；阶段=uni。

固定条件：未列计时窗。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-44f288c9f57b"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values)<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=32；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/048caa62` · [未报告字段](#missing-08dfb55177f7) |
| <a id="v-3681ca5d4651"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values)<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=2；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/04cebe65` · [未报告字段](#missing-08dfb55177f7) |
| <a id="v-5aae3f0ce9c2"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values)<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=8；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/0ae42cac` · [未报告字段](#missing-08dfb55177f7) |
| <a id="v-34c01037f3dd"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values)<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=512；掩码=0xffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]；调度器=[0, 1, 2, 3]；独立累加器=4；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/3bc54950` · [未报告字段](#missing-08dfb55177f7) |
| <a id="v-b73aeb6ff5ab"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values)<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=2；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/4c14b971` · [未报告字段](#missing-08dfb55177f7) |
| <a id="v-5d3752d5456a"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values)<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=16；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/65dba099` · [未报告字段](#missing-08dfb55177f7) |
| <a id="v-664340750414"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values)<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=16；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/691e04fb` · [未报告字段](#missing-08dfb55177f7) |
| <a id="v-c718b1cdc604"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values)<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=8；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/786a923d` · [未报告字段](#missing-08dfb55177f7) |
| <a id="v-9ef459b08e39"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values)<br>measured；无法强制选用 uniform 数据通路 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=1；依赖=single-chain | throughput_op_per_cyc_sm=0.0435 op/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=23.0004 cyc/unit/warp；cyc_per_loop_instr=4.6001 cyc/loop-instr | `get c:compute_units_ext/7a8f3fff` · [未报告字段](#missing-eaccbac6090b) |
| <a id="v-59d7c5d00c29"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values)<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=4；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/7c50c949` · [未报告字段](#missing-08dfb55177f7) |
| <a id="v-f02d0881f9aa"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values)<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=4；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/82415075` · [未报告字段](#missing-08dfb55177f7) |
| <a id="v-e903fe423226"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values)<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=512；掩码=0xffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]；调度器=[0, 1, 2, 3]；独立累加器=2；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/92adc665` · [未报告字段](#missing-08dfb55177f7) |
| <a id="v-f65c728d146c"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values)<br>measured；无法强制选用 uniform 数据通路 | 线程=512；掩码=0xffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]；调度器=[0, 1, 2, 3]；独立累加器=1；依赖=single-chain | throughput_op_per_cyc_sm=0.5714 op/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=28.0005 cyc/unit/warp；cyc_per_loop_instr=5.6001 cyc/loop-instr | `get c:compute_units_ext/9c5dc74d` · [未报告字段](#missing-eaccbac6090b) |
| <a id="v-45e349252098"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values)<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=512；掩码=0xffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]；调度器=[0, 1, 2, 3]；独立累加器=8；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/df7caf4d` · [未报告字段](#missing-08dfb55177f7) |
| <a id="v-64ae10beef59"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values)<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=32；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/f27614c1` · [未报告字段](#missing-08dfb55177f7) |
| <a id="v-d6826a899c57"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values)<br>measured；无法强制选用 uniform 数据通路 | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=1；依赖=single-chain | throughput_op_per_cyc_sm=0.1739 op/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=23.0004 cyc/unit/warp；cyc_per_loop_instr=4.6001 cyc/loop-instr | `get c:compute_units_ext/f92f4d80` · [未报告字段](#missing-eaccbac6090b) |
| <a id="v-8fca44fc318e"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values)<br>阻塞或无有效目标数 | 线程=512；掩码=0xffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]；调度器=[0, 1, 2, 3]；独立累加器=32；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/11643218` · [未报告字段](#missing-08dfb55177f7) |
| <a id="v-bdae343f29de"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values)<br>阻塞或无有效目标数 | 线程=512；掩码=0xffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]；调度器=[0, 1, 2, 3]；独立累加器=16；依赖=all-independent | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/7060053b` · [未报告字段](#missing-08dfb55177f7) |

## 执行旁证与缺项

共同值：启动资源/spill_bytes = 0 B。

| 对应工况 | 状态 | 启动资源/regs_per_thread (reg32/thread) | 启动资源/threads (count) | 启动资源/regs_used_of_65536 (reg32) | sass/loop_instr_total (code instruction count) | sass/expected_if_on_uniform_pipe (code instruction count) |
| --- | --- | --- | --- | --- | --- | --- |
| <a id="v-ebb93f96b731"></a>`get c:compute_units_ext/048caa62` · [未报告字段](#missing-08dfb55177f7) | 核验 | 44 | 32 | 1408 | 67 | 64 |
| <a id="v-b02a08522247"></a>`get c:compute_units_ext/04cebe65` · [未报告字段](#missing-08dfb55177f7) | 核验 | 18 | 32 | 576 | 7 | 4 |
| <a id="v-5e07a80e9695"></a>`get c:compute_units_ext/0ae42cac` · [未报告字段](#missing-08dfb55177f7) | 核验 | 23 | 32 | 736 | 19 | 16 |
| <a id="v-4a837ef5ebb2"></a>`get c:compute_units_ext/3bc54950` · [未报告字段](#missing-08dfb55177f7) | 核验 | 19 | 512 | 9728 | 11 | 8 |
| <a id="v-fb3dac270e67"></a>`get c:compute_units_ext/4c14b971` · [未报告字段](#missing-08dfb55177f7) | 核验 | 18 | 128 | 2304 | 7 | 4 |
| <a id="v-ed0872622090"></a>`get c:compute_units_ext/65dba099` · [未报告字段](#missing-08dfb55177f7) | 核验 | 28 | 128 | 3584 | 35 | 32 |
| <a id="v-0b5c915075fd"></a>`get c:compute_units_ext/691e04fb` · [未报告字段](#missing-08dfb55177f7) | 核验 | 28 | 32 | 896 | 35 | 32 |
| <a id="v-ef9d417ffaeb"></a>`get c:compute_units_ext/786a923d` · [未报告字段](#missing-08dfb55177f7) | 核验 | 23 | 128 | 2944 | 19 | 16 |
| <a id="v-5f63b9946f93"></a>`get c:compute_units_ext/7a8f3fff` · [未报告字段](#missing-eaccbac6090b) | 核验 | 20 | 32 | 640 | 5 | 2 |
| <a id="v-1ce857b27d74"></a>`get c:compute_units_ext/7c50c949` · [未报告字段](#missing-08dfb55177f7) | 核验 | 19 | 32 | 608 | 11 | 8 |
| <a id="v-a1c7303ff463"></a>`get c:compute_units_ext/82415075` · [未报告字段](#missing-08dfb55177f7) | 核验 | 19 | 128 | 2432 | 11 | 8 |
| <a id="v-873bad076238"></a>`get c:compute_units_ext/92adc665` · [未报告字段](#missing-08dfb55177f7) | 核验 | 18 | 512 | 9216 | 7 | 4 |
| <a id="v-be82f561ac3d"></a>`get c:compute_units_ext/9c5dc74d` · [未报告字段](#missing-eaccbac6090b) | 核验 | 20 | 512 | 10240 | 5 | 2 |
| <a id="v-ea25a7bfca75"></a>`get c:compute_units_ext/df7caf4d` · [未报告字段](#missing-08dfb55177f7) | 核验 | 23 | 512 | 11776 | 19 | 16 |
| <a id="v-c358c730ca71"></a>`get c:compute_units_ext/f27614c1` · [未报告字段](#missing-08dfb55177f7) | 核验 | 44 | 128 | 5632 | 67 | 64 |
| <a id="v-4a4b5f64048f"></a>`get c:compute_units_ext/f92f4d80` · [未报告字段](#missing-eaccbac6090b) | 核验 | 20 | 128 | 2560 | 5 | 2 |
| <a id="v-49afa4a4427d"></a>`get c:compute_units_ext/11643218` · [未报告字段](#missing-08dfb55177f7) | 核验 | 44 | 512 | 22528 | — | — |
| <a id="v-6b22db2df69f"></a>`get c:compute_units_ext/7060053b` · [未报告字段](#missing-08dfb55177f7) | 核验 | 28 | 512 | 14336 | — | — |

## 哪些字段在所选工况缺测

| 操作 | 这些工况未给的字段 | 对应工况数 |
| --- | --- | --- |
| <a id="missing-08dfb55177f7"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values) | coexist_degradation、cyc_per_loop_instr、elem_per_cyc_sm、issue_occupancy_cyc_per_unit_per_warp、latency_cyc、pct_of_structural_limit、throughput_op_per_cyc_sm 为 null | 15 |
| <a id="missing-eaccbac6090b"></a>UNIFORM_XOR_ADD (xor+add on warp-uniform values) | coexist_degradation、elem_per_cyc_sm、latency_cyc、pct_of_structural_limit 为 null | 3 |
