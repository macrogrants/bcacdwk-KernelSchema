# mma · 精确指令变体（5）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-mma-sync-aligned-m8n8k32-row-col-satfinite-s32-u4-s4-s32-5e8f156"></a> **`mma.sync.aligned.m8n8k32.row.col.satfinite.s32.u4.s4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u4, s4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm75.h#L561)

<a id="form-mma-sync-aligned-m8n8k32-row-col-satfinite-s32-u4-u4-s32-86efdca"></a> **`mma.sync.aligned.m8n8k32.row.col.satfinite.s32.u4.u4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u4, u4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm75.h#L681)

<a id="form-mma-sync-aligned-m8n8k4-col-col-f16-f16-f16-f16-c1b5a5f"></a> **`mma.sync.aligned.m8n8k4.col.col.f16.f16.f16.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×4；格式字段按拼写次序为 f16, f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm70.hpp#L131)

<a id="form-mma-sync-aligned-m8n8k4-col-col-f32-f16-f16-f32-9eee947"></a> **`mma.sync.aligned.m8n8k4.col.col.f32.f16.f16.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×4；格式字段按拼写次序为 f32, f16, f16, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm70.hpp#L273)

<a id="form-mma-sync-aligned-m8n8k4-col-row-f16-f16-f16-f16-1d07ac1"></a> **`mma.sync.aligned.m8n8k4.col.row.f16.f16.f16.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×4；格式字段按拼写次序为 f16, f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm70.hpp#L99)

<a id="form-mma-sync-aligned-m8n8k4-col-row-f32-f16-f16-f32-005dd38"></a> **`mma.sync.aligned.m8n8k4.col.row.f32.f16.f16.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×4；格式字段按拼写次序为 f32, f16, f16, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm70.hpp#L237)

<a id="form-mma-sync-aligned-m8n8k4-row-col-f16-f16-f16-f16-a1d5f2f"></a> **`mma.sync.aligned.m8n8k4.row.col.f16.f16.f16.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×4；格式字段按拼写次序为 f16, f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm70.hpp#L67)

<a id="form-mma-sync-aligned-m8n8k4-row-col-f32-f16-f16-f32-372d563"></a> **`mma.sync.aligned.m8n8k4.row.col.f32.f16.f16.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×4；格式字段按拼写次序为 f32, f16, f16, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm70.hpp#L201)

<a id="form-mma-sync-aligned-m8n8k4-row-col-f64-f64-f64-f64-242c738"></a> **`mma.sync.aligned.m8n8k4.row.col.f64.f64.f64.f64`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×4；格式字段按拼写次序为 f64, f64, f64, f64。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L338)

<a id="form-mma-sync-aligned-m8n8k4-row-row-f16-f16-f16-f16-6823115"></a> **`mma.sync.aligned.m8n8k4.row.row.f16.f16.f16.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×4；格式字段按拼写次序为 f16, f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm70.hpp#L163)

<a id="form-mma-sync-aligned-m8n8k4-row-row-f32-f16-f16-f32-ea2c7cd"></a> **`mma.sync.aligned.m8n8k4.row.row.f32.f16.f16.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×4；格式字段按拼写次序为 f32, f16, f16, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm70.hpp#L309)

[返回mma 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
