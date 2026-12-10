# E40009　参考 active.max 的实际测窗和序号

CycleScope 在 B300 SXM6 AC 上采集 `sm__cycles_active.max`：记录每个 SM 至少有一个 warp 活动的周期数，再取全部 SM 中的最大值；每个 case 做三次独立重复，报告 `min/median/max`。每案附有 SM 时钟（kHz）；最忙 SM 的活跃周期不能直接当 kernel 墙钟全程，也不可除以 SM 数。

- **环境与范围**：B300 SXM6 AC（SM103）、`nvcc 13.2.78`、驱动 `580.159.03`、NCU `2026.1.1.0 build 37634170`、`cache-control all`、`clock-control none`；共 7 套 500 个参考 case，无逐案 Session。
- **数据来源**：The CycleScope authors 的 Blackwell `full_gpu` 参考数据（Copyright 2026，MIT），本库按工作负载重排。[本地许可](CycleScope-LICENSE.txt)

<a id="measurement"></a>

## 测量与判读

按 **suite → case → 实际输入参数** 匹配，再核 `ordinal` 与 `grid/block/cluster`。形状字段 `SQ`/`SK` 分别表示查询/键序列长度，decode 的短 `SQ` 与长 `SK` 不能折成方阵。因未提供逐案 Session，本组表只回答所列窗口与周期测值；跨 trace 地址或动态指令归因须以自己的报告为准。

<a id="active-cycles"></a>

## CycleScope 的 active.max 能与 duration 互换吗

在 CycleScope 修订 `8cc965b1` 中，`CUF-DSL-BS-SM103-C04` 的三次 `active.max` 为 `32,772 / 33,190 / 33,219` cycles（`min/median/max`），`ordinal = 17`，`grid = 2×4×15`，`block = 224×1×1`，`cluster = 2×4×1`。该值是各 SM 活跃周期最大值，且无随附逐案 NCU Session。另行采集的 5 个 trace 中，仅有 1 组与参考表的函数名和几何同时一致，且其 `ordinal` 仍然不同。

## 相关条目

[cuBLASLt 的形状、布局与周期](E40010-cublas-active-cycles.md) · [CUTLASS GEMM、分组与卷积周期](E40011-cutlass-active-cycles.md) · [DeepGEMM 按形状、转置与 expert 数查周期](E40012-deepgemm-active-cycles.md) · [FlashAttention 的前向、反向与变长周期](E40013-flashattention-active-cycles.md) · [FlashInfer attention、GEMM 与融合算子周期](E40014-flashinfer-active-cycles.md) · [FlashMLA 的 split、latent 与预填充周期](E40015-flashmla-active-cycles.md) · [Triton/Gluon 示例的活跃周期](E40016-triton-active-cycles.md) · [指针链与工作集延迟 · pointer-chase](../../../../microbench/nvidia/b300/memory/E20002-pointer-chase-latency-by-working-set.md#pointer-chase) · [依赖、发射、差分与负对照 · dependency-and-issue](../../../../microbench/nvidia/b300/measurement/E20050-dependency-chain-and-independent-issue-windows.md#dependency-and-issue)
