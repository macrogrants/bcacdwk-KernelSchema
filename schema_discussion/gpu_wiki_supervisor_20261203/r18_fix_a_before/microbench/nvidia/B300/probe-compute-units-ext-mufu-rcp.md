# 各发射条件下的 MUFU.RCP

选择指令和活动 warp 后，先核独立累加器、掩码和共存负载。op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。循环回边中的代价包括控制指令。 [返回主题](instructions.md#instruction-catalog) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：执行单元=SFU(MUFU)；被测指令=MUFU.RCP；格式=fp32；探针=compute_units_ext.cu；驱动脚本=drive_compute_units_ext.py；GPU=1。

**依赖链**

固定条件：未列计时窗；共跑=exclusive；谓词=all-32-lane；阶段=chain。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-c8d432b7ab77"></a>MUFU.RCP<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；独立累加器=8；依赖=mixed(chain_len=2) | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/0390b217` · [未报告字段](#missing-10c100a3ccf6) |
| <a id="v-dcd677f00312"></a>MUFU.RCP<br>measured | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=4；依赖=all-independent | throughput_op_per_cyc_sm=3.555 op/cyc/SM；elem_per_cyc_sm=3.555 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=9.0005 cyc/unit/warp；cyc_per_loop_instr=5.1431 cyc/loop-instr | `get c:compute_units_ext/a1df3ab9` · [未报告字段](#missing-5cd051258649) |
| <a id="v-982ffeed7cfc"></a>MUFU.RCP<br>measured | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=8；依赖=all-independent | throughput_op_per_cyc_sm=3.764 op/cyc/SM；elem_per_cyc_sm=3.764 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=8.5005 cyc/unit/warp；cyc_per_loop_instr=6.1822 cyc/loop-instr | `get c:compute_units_ext/f113081a` · [未报告字段](#missing-5cd051258649) |
| <a id="v-8181b2da54c2"></a>MUFU.RCP<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=1；依赖=mixed(chain_len=4) | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/1766d788` · [未报告字段](#missing-10c100a3ccf6) |
| <a id="v-b2d87610c120"></a>MUFU.RCP<br>阻塞或无有效目标数；回边的目标指令被折叠，伪吞吐无效 · 受阻 | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=4；依赖=mixed(chain_len=8) | 源格只有状态、执行旁证或探针返回量 | `get c:compute_units_ext/2d792ac7` · [未报告字段](#missing-10c100a3ccf6) |

**谓词与分歧**

固定条件：未列计时窗；measured；MUFU.RCP；独立累加器=8；依赖=all-independent；共跑=exclusive；阶段=div。

| 操作数、并发及工作集 | throughput_op_per_cyc_sm (op/cyc/SM) | elem_per_cyc_sm (elem/cyc/SM) | issue_occupancy_cyc_per_unit_per_warp (cyc/unit/warp) | cyc_per_loop_instr (cyc/loop-instr) | useful_lane_op_per_cyc_sm (useful lane-op/cyc/SM) | 授权查询 |
| --- | --- | --- | --- | --- | --- | --- |
| <a id="v-a136744f2b32"></a>线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；谓词=all-32-lane | 15.058 | 15.058 | 8.5005 | 6.1822 | 15.058 | `get c:compute_units_ext/04c45dc9` · [未报告字段](#missing-1c1f59d5df91) |
| <a id="v-d69b2bc9ccbb"></a>线程=128；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；谓词=branch-divergent 2-way | 5.657 | 5.657 | 22.6255 | 7.8697 | 5.657 | `get c:compute_units_ext/0f26cb7b` · [未报告字段](#missing-1c1f59d5df91) |
| <a id="v-7f4bfe9d1555"></a>线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；谓词=branch-divergent 2-way | 1.414 | 1.414 | 22.6255 | 7.8697 | 1.414 | `get c:compute_units_ext/232d990e` · [未报告字段](#missing-1c1f59d5df91) |
| <a id="v-b54ede139187"></a>线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；谓词=branch-divergent 4-way | 0.602 | 0.602 | 53.1255 | 9.2392 | 0.602 | `get c:compute_units_ext/7ca236e2` · [未报告字段](#missing-1c1f59d5df91) |
| <a id="v-461f04b7272c"></a>线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；谓词=branch-divergent 32-way | 0.067 | 0.067 | 474.8761 | 10.7317 | 0.067 | `get c:compute_units_ext/9d4bb809` · [未报告字段](#missing-1c1f59d5df91) |
| <a id="v-bbf5b9fa4dba"></a>线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；谓词=branch-divergent 8-way | 0.282 | 0.282 | 113.3755 | 10.0778 | 0.282 | `get c:compute_units_ext/bcbd1c17` · [未报告字段](#missing-1c1f59d5df91) |

**独立累加器**

固定条件：未列计时窗；measured；MUFU.RCP；共跑=exclusive；谓词=all-32-lane；阶段=ilp。

| 操作数、并发及工作集 | throughput_op_per_cyc_sm (op/cyc/SM) | elem_per_cyc_sm (elem/cyc/SM) | issue_occupancy_cyc_per_unit_per_warp (cyc/unit/warp) | cyc_per_loop_instr (cyc/loop-instr) | 授权查询 |
| --- | --- | --- | --- | --- | --- |
| <a id="v-15b226f9286e"></a>线程=64；掩码=0x3；活动 warp=[0, 1]；调度器=[0, 1]；独立累加器=64；依赖=all-independent | 7.937 | 7.937 | 8.0636 | 7.7025 | `get c:compute_units_ext/0a139022` · [未报告字段](#missing-5cd051258649) |
| <a id="v-a9da7ffaf594"></a>线程=64；掩码=0x3；活动 warp=[0, 1]；调度器=[0, 1]；独立累加器=8；依赖=all-independent | 7.529 | 7.529 | 8.5005 | 6.1822 | `get c:compute_units_ext/1654e64c` · [未报告字段](#missing-5cd051258649) |
| <a id="v-910ad1660642"></a>线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=4；依赖=all-independent | 3.555 | 3.555 | 9.0005 | 5.1431 | `get c:compute_units_ext/27f5900d` · [未报告字段](#missing-5cd051258649) |
| <a id="v-e5fd7abb567d"></a>线程=64；掩码=0x3；活动 warp=[0, 1]；调度器=[0, 1]；独立累加器=1；依赖=single-chain | 2.783 | 2.783 | 23.0005 | 5.7501 | `get c:compute_units_ext/2c99fc0a` · [未报告字段](#missing-5cd051258649) |
| <a id="v-a3c0a997ea81"></a>线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=32；依赖=all-independent | 3.938 | 3.938 | 8.1261 | 7.4296 | `get c:compute_units_ext/32deb6ee` · [未报告字段](#missing-5cd051258649) |
| <a id="v-c818933351b8"></a>线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=2；依赖=all-independent | 2.782 | 2.782 | 11.5005 | 4.6002 | `get c:compute_units_ext/4304aa7c` · [未报告字段](#missing-5cd051258649) |
| <a id="v-40b0dcf9f4bd"></a>线程=64；掩码=0x3；活动 warp=[0, 1]；调度器=[0, 1]；独立累加器=2；依赖=all-independent | 5.565 | 5.565 | 11.5005 | 4.6002 | `get c:compute_units_ext/5f2c09de` · [未报告字段](#missing-5cd051258649) |
| <a id="v-731d99c81fd4"></a>线程=64；掩码=0x3；活动 warp=[0, 1]；调度器=[0, 1]；独立累加器=4；依赖=all-independent | 7.111 | 7.111 | 9.0005 | 5.1431 | `get c:compute_units_ext/8c4e1432` · [未报告字段](#missing-5cd051258649) |
| <a id="v-3828f1526503"></a>线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=8；依赖=all-independent | 3.764 | 3.764 | 8.5005 | 6.1822 | `get c:compute_units_ext/a1a7118c` · [未报告字段](#missing-5cd051258649) |
| <a id="v-ebf198db7724"></a>线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=16；依赖=all-independent | 3.879 | 3.879 | 8.2505 | 6.9478 | `get c:compute_units_ext/a2127d38` · [未报告字段](#missing-5cd051258649) |
| <a id="v-f22031d645d5"></a>线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=64；依赖=all-independent | 3.968 | 3.968 | 8.0636 | 7.7025 | `get c:compute_units_ext/dcfcfd85` · [未报告字段](#missing-5cd051258649) |

**sched**

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-446d72a3ad3d"></a>MUFU.RCP<br>未列计时窗；measured | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=8；依赖=all-independent；共跑=exclusive；谓词=all-32-lane；阶段=sched | throughput_op_per_cyc_sm=3.764 op/cyc/SM；elem_per_cyc_sm=3.764 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=8.5005 cyc/unit/warp；cyc_per_loop_instr=6.1822 cyc/loop-instr | `get c:compute_units_ext/0f125e5f` · [未报告字段](#missing-5cd051258649) |
| <a id="v-edd8d094d2fc"></a>MUFU.RCP<br>未列计时窗；measured | 线程=32；掩码=0x1；活动 warp=[0]；调度器=[0]；独立累加器=64；依赖=all-independent；共跑=exclusive；谓词=all-32-lane；阶段=sched | throughput_op_per_cyc_sm=3.968 op/cyc/SM；elem_per_cyc_sm=3.968 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=8.0636 cyc/unit/warp；cyc_per_loop_instr=7.7025 cyc/loop-instr | `get c:compute_units_ext/ee9f1ac9` · [未报告字段](#missing-5cd051258649) |

**共存负载**

固定条件：未列计时窗；measured；MUFU.RCP；独立累加器=8；依赖=all-independent；谓词=all-32-lane；阶段=coex。

同一格的值依表头顺序排列。— 表示该工况未给此项。

| 操作数、并发及工作集 | throughput_op_per_cyc_sm (op/cyc/SM) / issue_occupancy_cyc_per_unit_per_warp (cyc/unit/warp) / 共存/solo_cyc_per_unit (cyc/unit) | 共存/coex_cyc_per_unit (cyc/unit) / 共存/degradation_x (ratio) / 共存/neutral_control_x (ratio) | 共存/over_control_x (ratio) / 共存/solo_op_per_cyc_sm (op/cyc/SM) / 共存/coex_op_per_cyc_sm (op/cyc/SM) | 共存/window_overlap (ratio) / 共存/summed_vs_best_solo (ratio) | 授权查询 |
| --- | --- | --- | --- | --- | --- |
| <a id="v-6d7f967881d7"></a>线程=512；掩码=0x1；活动 warp=[0]；调度器=[0]；共跑=with DADD-depchain(neutral) (A1s0_B3s0) | 3.601 / 8.8876 / 8.501 | 8.8876 / 1.0454770027055642 / 1.0454770027055642 | 1.0 / 3.764 / 3.601 | 0.954 / 1.4040913921360256 | `get c:compute_units_ext/40c69ce9` · [未报告字段](#missing-0759ca9d41f5) |
| <a id="v-32b9855936cc"></a>线程=128；掩码=0x1；活动 warp=[0]；调度器=[0]；共跑=with DADD-depchain(neutral) (A1s0_B3s123) | 3.764 / 8.5005 / 8.5005 | 8.5005 / 1.0 / 1.0 | 1.0 / 3.764 / 3.764 | 1.0 / 1.4473963868225292 | `get c:compute_units_ext/ad5c92f0` · [未报告字段](#missing-0759ca9d41f5) |
| <a id="v-cb308cbb3411"></a>线程=128；掩码=0x1；活动 warp=[0]；调度器=[0]；共跑=with FFMA (A1s0_B3s123) | 3.764 / 8.5006 / 8.5006 | 8.5006 / 1.0 / 1.0 | 1.0 / 3.764 / 3.764 | 1.0 / 1.112731737997544 | `get c:compute_units_ext/f088248b` · [未报告字段](#missing-0759ca9d41f5) |
| <a id="v-3ec8841b1724"></a>线程=128；掩码=0xe；活动 warp=[1, 2, 3]；调度器=[1, 2, 3]；共跑=with FFMA (A1s0_B3s123) | 11.292 / 8.5014 / 8.5014 | 8.5014 / 1.0 / 1.0 | 1.0 / 11.292 / 11.292 | 1.0 / 1.985476443499823 | `get c:compute_units_ext/98c9f7a4` · [未报告字段](#missing-0759ca9d41f5) |
| <a id="v-518f7b73da7b"></a>线程=128；掩码=0x1；活动 warp=[0]；调度器=[0]；共跑=with LD_SHARED_V4 (A1s0_B3s123) | 3.764 / 8.5005 / 8.5005 | 8.5005 / 1.0 / 1.0 | 1.0 / 3.764 / 3.764 | 0.991 / 1.7940928270042191 | `get c:compute_units_ext/98f70bf2` · [未报告字段](#missing-0759ca9d41f5) |
| <a id="v-423e65388538"></a>线程=512；掩码=0x1；活动 warp=[0]；调度器=[0]；共跑=with LD_SHARED_V4 (A1s0_B3s0) | 2.79 / 11.4684 / 8.501 | 11.4684 / 1.3490648159040115 / 1.0454770027055642 | 1.2903821054052838 / 3.764 / 2.79 | 0.827 / 1.565356004250797 | `get c:compute_units_ext/712effe9` · [未报告字段](#missing-0759ca9d41f5) |
| <a id="v-583d441225ad"></a>线程=256；掩码=0xf；活动 warp=[0, 1, 2, 3]；调度器=[0, 1, 2, 3]；共跑=with LD_SHARED_V4 (A4s0123_B4s0123) | 13.215 / 9.6861 / 8.5006 | 9.6861 / 1.139460743947486 / 1.0085287094004023 | 1.129824796584052 / 15.058 / 13.215 | 0.911 / 1.2676982334971443 | `get c:compute_units_ext/99f2e119` · [未报告字段](#missing-0759ca9d41f5) |

## 执行旁证与缺项

共同值：启动资源/spill_bytes = 0 B。

| 对应工况 | 状态 | 启动资源/regs_per_thread (reg32/thread) | 启动资源/threads (count) | 启动资源/regs_used_of_65536 (reg32) | sass/loop_instr_total (code instruction count) | sass/target_opcode_in_backedge (code instruction count) | sass/expected (code instruction count) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a id="v-c3d4c4a1ace1"></a>`get c:compute_units_ext/0390b217` · [未报告字段](#missing-10c100a3ccf6) | 核验 | 22 | 128 | 2816 | 0 | 0 | 16 |
| <a id="v-3d6fda09fa9c"></a>`get c:compute_units_ext/04c45dc9` · [未报告字段](#missing-1c1f59d5df91) | 核验 | 22 | 128 | 2816 | 11 | 8 | 8 |
| <a id="v-312517314a6d"></a>`get c:compute_units_ext/0a139022` · [未报告字段](#missing-5cd051258649) | 核验 | 81 | 64 | 5184 | 67 | 64 | 64 |
| <a id="v-0d3740909331"></a>`get c:compute_units_ext/0f125e5f` · [未报告字段](#missing-5cd051258649) | 核验 | 22 | 32 | 704 | 11 | 8 | 8 |
| <a id="v-fc8e5087bd97"></a>`get c:compute_units_ext/0f26cb7b` · [未报告字段](#missing-1c1f59d5df91) | 核验 | 22 | 128 | 2816 | 23 | 16 | 16 |
| <a id="v-e14f2936c0ec"></a>`get c:compute_units_ext/1654e64c` · [未报告字段](#missing-5cd051258649) | 核验 | 22 | 64 | 1408 | 11 | 8 | 8 |
| <a id="v-b0a7f80b477a"></a>`get c:compute_units_ext/232d990e` · [未报告字段](#missing-1c1f59d5df91) | 核验 | 22 | 32 | 704 | 23 | 16 | 16 |
| <a id="v-eb99e62c687b"></a>`get c:compute_units_ext/27f5900d` · [未报告字段](#missing-5cd051258649) | 核验 | 22 | 32 | 704 | 7 | 4 | 4 |
| <a id="v-1f98f17b7919"></a>`get c:compute_units_ext/2c99fc0a` · [未报告字段](#missing-5cd051258649) | 核验 | 20 | 64 | 1280 | 4 | 1 | 1 |
| <a id="v-3c628a02cda6"></a>`get c:compute_units_ext/32deb6ee` · [未报告字段](#missing-5cd051258649) | 核验 | 41 | 32 | 1312 | 35 | 32 | 32 |
| <a id="v-8fe6b47ccad3"></a>`get c:compute_units_ext/40c69ce9` · [未报告字段](#missing-0759ca9d41f5) | 核验 | 23 | 512 | 11776 | — | — | — |
| <a id="v-75a4193a7a88"></a>`get c:compute_units_ext/4304aa7c` · [未报告字段](#missing-5cd051258649) | 核验 | 20 | 32 | 640 | 5 | 2 | 2 |
| <a id="v-d675dd63b30b"></a>`get c:compute_units_ext/5f2c09de` · [未报告字段](#missing-5cd051258649) | 核验 | 20 | 64 | 1280 | 5 | 2 | 2 |
| <a id="v-c0168acd3111"></a>`get c:compute_units_ext/7ca236e2` · [未报告字段](#missing-1c1f59d5df91) | 核验 | 22 | 32 | 704 | 46 | 32 | 32 |
| <a id="v-324f61c3dbc0"></a>`get c:compute_units_ext/8c4e1432` · [未报告字段](#missing-5cd051258649) | 核验 | 22 | 64 | 1408 | 7 | 4 | 4 |
| <a id="v-dc8a2d0e8814"></a>`get c:compute_units_ext/9d4bb809` · [未报告字段](#missing-1c1f59d5df91) | 核验 | 22 | 32 | 704 | 354 | 256 | 256 |
| <a id="v-f60692e9c2ba"></a>`get c:compute_units_ext/a1a7118c` · [未报告字段](#missing-5cd051258649) | 核验 | 22 | 32 | 704 | 11 | 8 | 8 |
| <a id="v-df34864ebe4b"></a>`get c:compute_units_ext/a1df3ab9` · [未报告字段](#missing-5cd051258649) | 核验 | 22 | 32 | 704 | 7 | 4 | 4 |
| <a id="v-c88b122fc906"></a>`get c:compute_units_ext/a2127d38` · [未报告字段](#missing-5cd051258649) | 核验 | 27 | 32 | 864 | 19 | 16 | 16 |
| <a id="v-d3e333870bf0"></a>`get c:compute_units_ext/ad5c92f0` · [未报告字段](#missing-0759ca9d41f5) | 核验 | 23 | 128 | 2944 | — | — | — |
| <a id="v-22cac97ed8e0"></a>`get c:compute_units_ext/bcbd1c17` · [未报告字段](#missing-1c1f59d5df91) | 核验 | 22 | 32 | 704 | 90 | 64 | 64 |
| <a id="v-4c6cd62f9e93"></a>`get c:compute_units_ext/dcfcfd85` · [未报告字段](#missing-5cd051258649) | 核验 | 81 | 32 | 2592 | 67 | 64 | 64 |
| <a id="v-eeb1ff3a1478"></a>`get c:compute_units_ext/ee9f1ac9` · [未报告字段](#missing-5cd051258649) | 核验 | 81 | 32 | 2592 | 67 | 64 | 64 |
| <a id="v-3a947fd19392"></a>`get c:compute_units_ext/f113081a` · [未报告字段](#missing-5cd051258649) | 核验 | 22 | 32 | 704 | 11 | 8 | 8 |
| <a id="v-162f03fe1e79"></a>`get c:compute_units_ext/1766d788` · [未报告字段](#missing-10c100a3ccf6) | 核验 | 22 | 32 | 704 | 0 | 0 | 4 |
| <a id="v-2aca1504f437"></a>`get c:compute_units_ext/2d792ac7` · [未报告字段](#missing-10c100a3ccf6) | 核验 | 22 | 32 | 704 | 0 | 0 | 32 |
| <a id="v-5ae37e5ea7a4"></a>`get c:compute_units_ext/f088248b` · [未报告字段](#missing-0759ca9d41f5) | 核验 | 34 | 128 | 4352 | — | — | — |
| <a id="v-b16fbbf91a0e"></a>`get c:compute_units_ext/98c9f7a4` · [未报告字段](#missing-0759ca9d41f5) | 核验 | 34 | 128 | 4352 | — | — | — |
| <a id="v-90a6bbae2cde"></a>`get c:compute_units_ext/98f70bf2` · [未报告字段](#missing-0759ca9d41f5) | 核验 | 40 | 128 | 5120 | — | — | — |
| <a id="v-c9a100322b6a"></a>`get c:compute_units_ext/712effe9` · [未报告字段](#missing-0759ca9d41f5) | 核验 | 40 | 512 | 20480 | — | — | — |
| <a id="v-791a0fe8cf00"></a>`get c:compute_units_ext/99f2e119` · [未报告字段](#missing-0759ca9d41f5) | 核验 | 40 | 256 | 10240 | — | — | — |

## 哪些字段在所选工况缺测

| 操作 | 这些工况未给的字段 | 对应工况数 |
| --- | --- | --- |
| <a id="missing-10c100a3ccf6"></a>MUFU.RCP | coexist_degradation、cyc_per_loop_instr、elem_per_cyc_sm、issue_occupancy_cyc_per_unit_per_warp、latency_cyc、pct_of_structural_limit、throughput_op_per_cyc_sm 为 null | 3 |
| <a id="missing-1c1f59d5df91"></a>MUFU.RCP | coexist_degradation、latency_cyc、pct_of_structural_limit、serialization_factor_vs_div1 为 null | 6 |
| <a id="missing-5cd051258649"></a>MUFU.RCP | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 15 |
| <a id="missing-0759ca9d41f5"></a>MUFU.RCP | cyc_per_loop_instr、elem_per_cyc_sm、latency_cyc、pct_of_structural_limit、sass/confirmed 为 null | 7 |

## 独立链、布局与共存

| 指令与窗口 | 调度器与独立链 | 选定读数 | 正式查询 |
| --- | --- | --- | --- |
| <a id="mufu-rcp-0a394084"></a>MUFU.RCP / fp32，GPU1 coex | warps_total=1，nthreads=512，mask=0x1，warps=[0]，schedulers=[0]，warps_per_scheduler=0=1 · 8 accumulators · all-independent · with FFMA (A1s0_B3s0) · all-32-lane | 2.887 op/cyc/SM；11.084 cyc/unit/warp；34 regs/thread，spill 0 B；共存 solo_cyc_per_unit=8.5012，coex_cyc_per_unit=11.084，degradation_x=1.303815931868442，neutral_control_x=1.0454770027055642，over_control_x=1.247101493858142，solo_op_per_cyc_sm=3.764，coex_op_per_cyc_sm=2.887，window_overlap=0.82，summed_vs_best_solo=1.1027896747308719 | `get c:compute_units_ext/0a394084` |
| <a id="mufu-rcp-ff157cd9"></a>MUFU.RCP / fp32，GPU1 coex | warps_total=3，nthreads=512，mask=0x1110，warps=[4, 8, 12]，schedulers=[0]，warps_per_scheduler=0=3 · 8 accumulators · all-independent · with FFMA (A1s0_B3s0) · all-32-lane | 3.884 op/cyc/SM；24.7178 cyc/unit/warp；34 regs/thread，spill 0 B；共存 solo_cyc_per_unit=24.0064，coex_cyc_per_unit=24.7178，degradation_x=1.0296337643295121，neutral_control_x=1.0454770027055642，over_control_x=0.9848459235975046，solo_op_per_cyc_sm=3.999，coex_op_per_cyc_sm=3.884，window_overlap=0.97，summed_vs_best_solo=1.2908502606507282 | `get c:compute_units_ext/ff157cd9` |
| <a id="mufu-rcp-e6a5a894"></a>MUFU.RCP / fp32，GPU1 coex | warps_total=4，nthreads=256，mask=0xf，warps=[0, 1, 2, 3]，schedulers=[0, 1, 2, 3]，warps_per_scheduler=0=1，1=1，2=1，3=1 · 8 accumulators · all-independent · with FFMA (A4s0123_B4s0123) · all-32-lane | 11.544 op/cyc/SM；11.0875 cyc/unit/warp；34 regs/thread，spill 0 B；共存 solo_cyc_per_unit=8.5007，coex_cyc_per_unit=11.0875，degradation_x=1.3043043514063548，neutral_control_x=1.0085287094004023，over_control_x=1.2932743899594086，solo_op_per_cyc_sm=15.058，coex_op_per_cyc_sm=11.544，window_overlap=0.8，summed_vs_best_solo=1.2176647648142325 | `get c:compute_units_ext/e6a5a894` |
| <a id="mufu-rcp-f639674c"></a>MUFU.RCP / fp32，GPU1 coex | warps_total=4，nthreads=256，mask=0xf0，warps=[4, 5, 6, 7]，schedulers=[0, 1, 2, 3]，warps_per_scheduler=0=1，1=1，2=1，3=1 · 8 accumulators · all-independent · with FFMA (A4s0123_B4s0123) · all-32-lane | 11.84 op/cyc/SM；10.8108 cyc/unit/warp；34 regs/thread，spill 0 B；共存 solo_cyc_per_unit=8.5018，coex_cyc_per_unit=10.8108，degradation_x=1.2715895457432544，neutral_control_x=1.0085287094004023，over_control_x=1.2608362398520603，solo_op_per_cyc_sm=15.056，coex_op_per_cyc_sm=11.84，window_overlap=0.795，summed_vs_best_solo=1.2552909458548642 | `get c:compute_units_ext/f639674c` |
