# B300 SXM6 AC · Nsight Compute 2025.4.0.0

[该平台的采集版本](../README.md) › 2025.4.0.0

先锁定报告中的某一次 range/action，再从同一 action 读取 DRAM 字节、耗时、寄存器占用与 PC 样本。

<a id="actions"></a>

## 条目与附表

| 条目或本地表 | 能回答的问题与关键输入 |
| --- | --- |
| [E40001 4096³ BF16 GEMM 的热启动用了多少 DRAM 带宽？](E40001-gemm-action-bandwidth.md) | persistent-2CTA 热启动，同 action 读写字节除 84,864 ns 得 1,307.584 GB/s；含 9 份热 GEMM 与 TMA 字节校准。 |
| [E40003 怎样选 kernel、NVTX range 和 replay？](E40003-range-replay-and-kernel-filters.md) | 选择重放模式、锁定目标 launch 与 section、从时间线切入 NCU，以及常见脚本开关和跨卡口径对照。 |
| [E40004 store 是 15 或 16 B/sector，诊断标签怎样变？](E40004-metric-thresholds-and-missing-values.md) | 分类器全部阈值、缺值处理与 24 个输入 metric 映射，附 34 份 B300 报告的实际字段覆盖。 |
| [E40005 如何从 LDGSTS 的一次启动得到 3,113.710 GB/s？](E40005-async-copy-traffic-by-launch.md) | 两级流水、16 KiB 在途，同 action DRAM 读写字节除 5,534,048 ns；区分 LDGSTS、TMA、UMMA 与 event 窗口。 |
| [E40006 理论驻留的 CTA 数和实得活跃 warp 分别怎样查？](E40006-occupancy-and-counter-rollups.md) | 理论驻留与实得占用、寄存器/shared 分配粒度、SM 时钟 rollup，以及 34 份报告的资源与配置表。 |
| [E40006 表 · 24 次 campaign 启动](E40006-campaign-actions.tsv) | 按完整 report 文件名、campaign、核名与寄存器/shared 查原 action，`NA` 表示未采。 |
| [E40007 metric 的 correlation ID 对应 launch 还是 PC？](E40007-pc-correlation-and-source-lines.md) | 同 action 查绝对 PC `0x100055df970` 的 SASS、PTX 与源行，区分 launch ID、PC 采样与 timed-warp 路径。 |

## 常用专题直达

- **调度、同名报告与归一化**：[eligible warps 与 issue active 的两个 SMSP 指标及查询/采集命令](E40006-occupancy-and-counter-rollups.md#scheduler) · [按完整 stem 区分同号 copy 与 UMMA 报告](E40006-occupancy-and-counter-rollups.md#identities) · [同一 PC、重复 CSV 列与汇总规则](E40006-occupancy-and-counter-rollups.md#native-method-source-metrics) · [green context 归一的 NCU 与 driver 门槛](E40006-occupancy-and-counter-rollups.md#green-context-normalization)
- **多 rank 与脚本开关**：[多 rank shmem 采集的采样主体与前提](E40003-range-replay-and-kernel-filters.md#cross-rank) · [cuLA 摘要参数与实际 1/1 计时分支](E40003-range-replay-and-kernel-filters.md#cula-profile-repeats)
- **同页附带的 SM120 跨卡对照**：[RTX PRO 5000 的 V113 nsys 与 V122 NCU 窗口](E40003-range-replay-and-kernel-filters.md#gdn-tool-windows) · [三个规则估算与实测 Graph 时间](E40004-metric-thresholds-and-missing-values.md#sm120-rule-speedup)
