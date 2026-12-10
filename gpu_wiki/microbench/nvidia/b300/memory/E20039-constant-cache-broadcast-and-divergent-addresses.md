# E20039 常量缓存的广播与分歧地址

64 KiB 的 u32 表、单 lane 统一地址时，常量空间 `ld.const` 为 117.44 cyc/load，只读全局 `ld.global.nc` 为 155.81 cyc/load。同一 64 KiB 常量表改为 32 lane 各取一址，测得 2513.79 cyc/load。

**相同常量表改变每 warp 的唯一地址数会产生什么延迟？**

<a id="constant-cache-conditions"></a>

## LDC/LDCU、LDG.E.CONSTANT 的查表工况

历史探针将 `ld.const` 映射到 LDC/LDCU 族，将只读全局 `ld.global.nc` 映射到 LDG.E.CONSTANT。64 KiB 三格均报告 4096 次迭代；下表按指令、工作集、lane 数和地址模式列每次加载周期。同名 SASS 的模拟器参数另见[LDC/LDCU 的 issue、return interval 和依赖链](../models/E20103-instruction-service-result-and-completion.md#constant-load-service)。

共同输入：格式=u32(4B)，对齐=4B，执行单元=LSU/const-path，稀疏性=dense，page_gpu=GPU3。

固定条件：工况未给具体计时边界，实测。

共同值：txn_bytes = 4 B。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| ld.global.nc(LDG.E.CONSTANT) · ["LDG.E.CONSTANT"] · DRAM→RO$→reg / L1.5/L2 / load / .nc · lanes=1，wsBytes=65536，n_elem=16384，访问模式=uniform | 返回延迟 (cyc) = 155.81 | cyc_per_load=155.81 cyc/load |
| ld.const(LDC) · ["LDC","LDC.64","LDCU"] · const→L0C→reg / L1.5/L2 / load / const-bank · lanes=32，wsBytes=8192，n_elem=2048，访问模式=divergent(per-lane addr) | 返回延迟 (cyc) = 2084.22；conflict/divergent_serialization_cyc (cyc) = 2084.22 | cyc_per_load=2084.22 cyc/load |
| ld.const(LDC) · ["LDC","LDC.64","LDCU"] · const→L0C→reg / L1.5/L2 / load / const-bank · lanes=32，wsBytes=65536，n_elem=16384，访问模式=divergent(per-lane addr) | 返回延迟 (cyc) = 2513.79；conflict/divergent_serialization_cyc (cyc) = 2513.79 | cyc_per_load=2513.79 cyc/load |
| ld.const(LDC) · ["LDC","LDC.64","LDCU"] · const→L0C→reg / L0C / load / const-bank · lanes=1，wsBytes=512，n_elem=128，访问模式=uniform-broadcast | 返回延迟 (cyc) = 38.29 | cyc_per_load=38.29 cyc/load |
| ld.const(LDC) · ["LDC","LDC.64","LDCU"] · const→L0C→reg / L1.5/L2 / load / const-bank · lanes=1，wsBytes=65536，n_elem=16384，访问模式=uniform-broadcast | 返回延迟 (cyc) = 117.44 | cyc_per_load=117.44 cyc/load |
| ld.global.nc(LDG.E.CONSTANT) · ["LDG.E.CONSTANT"] · DRAM→RO$→reg / L1.5/L2 / load / .nc · lanes=1，wsBytes=2048，n_elem=512，访问模式=uniform | 返回延迟 (cyc) = 49.73 | cyc_per_load=49.73 cyc/load |
| ld.global.nc(LDG.E.CONSTANT) · ["LDG.E.CONSTANT"] · DRAM→RO$→reg / L1.5/L2 / load / .nc · lanes=1，wsBytes=8192，n_elem=2048，访问模式=uniform | 返回延迟 (cyc) = 61.59 | cyc_per_load=61.59 cyc/load |
| ld.global.nc(LDG.E.CONSTANT) · ["LDG.E.CONSTANT"] · DRAM→RO$→reg / L1.5/L2 / load / .nc · lanes=1，wsBytes=512，n_elem=128，访问模式=uniform | 返回延迟 (cyc) = 46.98 | cyc_per_load=46.98 cyc/load |
| ld.const(LDC) · ["LDC","LDC.64","LDCU"] · const→L0C→reg / L0C / load / const-bank · lanes=1，wsBytes=2048，n_elem=512，访问模式=uniform-broadcast | 返回延迟 (cyc) = 39.0 | cyc_per_load=39.00 cyc/load |
| ld.const(LDC) · ["LDC","LDC.64","LDCU"] · const→L0C→reg / L0C / load / const-bank · lanes=32，wsBytes=512，n_elem=128，访问模式=divergent(per-lane addr) | 返回延迟 (cyc) = 354.91；conflict/divergent_serialization_cyc (cyc) = 354.91 | cyc_per_load=354.91 cyc/load |
| ld.const(LDC) · ["LDC","LDC.64","LDCU"] · const→L0C→reg / L1.5/L2 / load / const-bank · lanes=1，wsBytes=8192，n_elem=2048，访问模式=uniform-broadcast | 返回延迟 (cyc) = 92.95 | cyc_per_load=92.95 cyc/load |
| ld.const(LDC) · ["LDC","LDC.64","LDCU"] · const→L0C→reg / L0C / load / const-bank · lanes=32，wsBytes=2048，n_elem=512，访问模式=divergent(per-lane addr) | 返回延迟 (cyc) = 377.6；conflict/divergent_serialization_cyc (cyc) = 377.6 | cyc_per_load=377.60 cyc/load |

状态：核验。

<a id="constant-cache-missing-fields"></a>

## constant cache · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| ld.global.nc(LDG.E.CONSTANT)、ld.const(LDC) | bw_gbps、conflict、occupancy_pct、sector_util_pct 为 null | 8 |
| ld.const(LDC) | bw_gbps、occupancy_pct、sector_util_pct 为 null | 4 |

<a id="broadcast-and-divergence"></a>

## 常量缓存规格与测法边界

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| gap spec | F9 按 warp 内地址一致或分歧检查常量缓存行为。 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / subpartition / l1 constant cache / capacity kb | 2 实测 | — |
| SM / subpartition / l1 constant cache / latency cycles | 34 实测 | — |
| SM / subpartition / l1 constant cache / note | "L0/L1 常量 cache(L0C)，per-subpartition" 未确定 | — |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md)
