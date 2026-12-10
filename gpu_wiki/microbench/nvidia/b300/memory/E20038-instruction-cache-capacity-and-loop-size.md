# E20038 指令缓存工作集

单线程、四累加器 FFMA 循环每条静态指令 16 B。展开到 16、32、64、256 KiB 时分别为 1.0284、1.1397、2.1062、5.6358 cyc/instr。拐点说明这条取指路径受工作集影响。

**循环展开后每条指令的周期何时出现拐点？**

<a id="instruction-footprint"></a>

## 指令缓存容量与取指代价

| 模型内标识 | 组件的技术作用与取证边界 |
| --- | --- |
| `gpu.gpc.tpc.sm.subpartition.l0i_cache` | 组件模型将第一级指令缓存及相关预取归子分区，代码工作集与数据缓存分开判断。 |

| 起点 | 关系和全部具名端点 |
| --- | --- |
| `gpu.gpc.tpc.sm.subpartition.l0i_cache` | 数据流向 gpu.gpc.tpc.sm.subpartition.ibuffer。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| l0i cache | 组件模型将第一级指令缓存及相关预取归子分区，代码工作集与数据缓存分开判断。 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / subpartition / l0i cache / capacity kb effective | 32 实测 | — |
| SM / subpartition / l0i cache / icache miss penalty ratio | 2.1 实测 | — |

<a id="l0i-icache-conditions"></a>

## l0i icache · 测量与输入条件

比较相同执行指令数但不同代码足迹的热循环，检查是否有分支、unroll 或缓存预热差别。

共同输入：issuer=1 thread (fetch-bound)，格式=code(16B/inst)，访问模式=straight-line body re-fetched each outer iteration，执行单元=FP32-ALU (issue/fetch-bound)，稀疏性=dense，page_gpu=GPU2。

固定条件：L2/L1i→L0i→issue (instruction fetch) / code footprint vs L0i(~32KB) / instruction-fetch，工况未给具体计时边界，实测，FFMA x NOPS (4-acc ILP, runtime-looped body) · ["FFMA"]。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| nops=512，codeBytes=8192，codeKB=8.0，ffma_emitted=512 | cyc_per_inst (cyc/instr) = 1.0568；slowdown_vs_smallest (ratio) = 0.9944481038863273 | — |
| nops=4096，codeBytes=65536，codeKB=64.0，ffma_emitted=4096 | cyc_per_inst (cyc/instr) = 2.1062；slowdown_vs_smallest (ratio) = 1.981932812647031 | — |
| nops=16384，codeBytes=262144，codeKB=256.0，ffma_emitted=16384 | cyc_per_inst (cyc/instr) = 5.6358；slowdown_vs_smallest (ratio) = 5.3032840877011385 | — |
| nops=8192，codeBytes=131072，codeKB=128.0，ffma_emitted=8192 | cyc_per_inst (cyc/instr) = 2.459；slowdown_vs_smallest (ratio) = 2.313917380257834 | — |
| nops=2048，codeBytes=32768，codeKB=32.0，ffma_emitted=2048 | cyc_per_inst (cyc/instr) = 1.1397；slowdown_vs_smallest (ratio) = 1.0724569492801355 | — |
| nops=1024，codeBytes=16384，codeKB=16.0，ffma_emitted=1024 | cyc_per_inst (cyc/instr) = 1.0284；slowdown_vs_smallest (ratio) = 0.9677237225933942 | — |
| nops=256，codeBytes=4096，codeKB=4.0，ffma_emitted=256 | cyc_per_inst (cyc/instr) = 1.0627；slowdown_vs_smallest (ratio) = 1.0 | — |

<a id="l0i-icache-missing-fields"></a>

## l0i icache · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| FFMA x NOPS (4-acc ILP, runtime-looped body) | D6_align、D7_hint、bw_gbps、conflict、latency_cyc、occupancy_pct、sector_util_pct、txn_bytes 为 null | 7 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md)
