# mma · 精确指令变体（4）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-mma-sync-aligned-m16n8k16-row-col-s32-u8-u8-s32-42c8901"></a> **`mma.sync.aligned.m16n8k16.row.col.s32.u8.u8.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×16；格式字段按拼写次序为 s32, u8, u8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1135)

<a id="form-mma-sync-aligned-m16n8k16-row-col-s32-u8-u8-s32-satfinite-80dbf66"></a> **`mma.sync.aligned.m16n8k16.row.col.s32.u8.u8.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×16；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, u8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1168)

<a id="form-mma-sync-aligned-m16n8k256-row-col-s32-b1-b1-s32-and-popc-068998f"></a> **`mma.sync.aligned.m16n8k256.row.col.s32.b1.b1.s32.and.popc`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×256；格式字段按拼写次序为 s32, b1, b1, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L2125)

<a id="form-mma-sync-aligned-m16n8k256-row-col-s32-b1-b1-s32-xor-popc-61a7d43"></a> **`mma.sync.aligned.m16n8k256.row.col.s32.b1.b1.s32.xor.popc`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×256；格式字段按拼写次序为 s32, b1, b1, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L2224)

<a id="form-mma-sync-aligned-m16n8k32-row-col-f16-e4m3-e4m3-f16-e674aab"></a> **`mma.sync.aligned.m16n8k32.row.col.f16.e4m3.e4m3.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e4m3, e4m3, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm89.hpp#L195)

<a id="form-mma-sync-aligned-m16n8k32-row-col-f16-e4m3-e5m2-f16-c528fe2"></a> **`mma.sync.aligned.m16n8k32.row.col.f16.e4m3.e5m2.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e4m3, e5m2, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm89.hpp#L224)

<a id="form-mma-sync-aligned-m16n8k32-row-col-f16-e5m2-e4m3-f16-b1bc063"></a> **`mma.sync.aligned.m16n8k32.row.col.f16.e5m2.e4m3.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e5m2, e4m3, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm89.hpp#L253)

<a id="form-mma-sync-aligned-m16n8k32-row-col-f16-e5m2-e5m2-f16-3e79667"></a> **`mma.sync.aligned.m16n8k32.row.col.f16.e5m2.e5m2.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e5m2, e5m2, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm89.hpp#L282)

<a id="form-mma-sync-aligned-m16n8k32-row-col-f32-e4m3-e4m3-f32-61d7343"></a> **`mma.sync.aligned.m16n8k32.row.col.f32.e4m3.e4m3.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f32, e4m3, e4m3, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm89.hpp#L79)

<a id="form-mma-sync-aligned-m16n8k32-row-col-f32-e4m3-e5m2-f32-b0af7ba"></a> **`mma.sync.aligned.m16n8k32.row.col.f32.e4m3.e5m2.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f32, e4m3, e5m2, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm89.hpp#L108)

<a id="form-mma-sync-aligned-m16n8k32-row-col-f32-e5m2-e4m3-f32-511b2f9"></a> **`mma.sync.aligned.m16n8k32.row.col.f32.e5m2.e4m3.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f32, e5m2, e4m3, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm89.hpp#L166)

<a id="form-mma-sync-aligned-m16n8k32-row-col-f32-e5m2-e5m2-f32-ce4182d"></a> **`mma.sync.aligned.m16n8k32.row.col.f32.e5m2.e5m2.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f32, e5m2, e5m2, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm89.hpp#L137)

<a id="form-mma-sync-aligned-m16n8k32-row-col-s32-s4-s4-s32-3885943"></a> **`mma.sync.aligned.m16n8k32.row.col.s32.s4.s4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 s32, s4, s4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1333)

<a id="form-mma-sync-aligned-m16n8k32-row-col-s32-s4-s4-s32-satfinite-23c5171"></a> **`mma.sync.aligned.m16n8k32.row.col.s32.s4.s4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s4, s4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1366)

<a id="form-mma-sync-aligned-m16n8k32-row-col-s32-s4-u4-s32-c814e67"></a> **`mma.sync.aligned.m16n8k32.row.col.s32.s4.u4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 s32, s4, u4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1531)

<a id="form-mma-sync-aligned-m16n8k32-row-col-s32-s4-u4-s32-satfinite-03df5c7"></a> **`mma.sync.aligned.m16n8k32.row.col.s32.s4.u4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s4, u4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1564)

<a id="form-mma-sync-aligned-m16n8k32-row-col-s32-s8-s8-s32-00d1eaa"></a> **`mma.sync.aligned.m16n8k32.row.col.s32.s8.s8.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 s32, s8, s8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L607)

<a id="form-mma-sync-aligned-m16n8k32-row-col-s32-s8-s8-s32-satfinite-216ffb3"></a> **`mma.sync.aligned.m16n8k32.row.col.s32.s8.s8.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, s8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L640)

<a id="form-mma-sync-aligned-m16n8k32-row-col-s32-s8-u8-s32-3701bd4"></a> **`mma.sync.aligned.m16n8k32.row.col.s32.s8.u8.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 s32, s8, u8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L805)

<a id="form-mma-sync-aligned-m16n8k32-row-col-s32-s8-u8-s32-satfinite-5064bc8"></a> **`mma.sync.aligned.m16n8k32.row.col.s32.s8.u8.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, u8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L838)

<a id="form-mma-sync-aligned-m16n8k32-row-col-s32-u4-s4-s32-a8f9931"></a> **`mma.sync.aligned.m16n8k32.row.col.s32.u4.s4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 s32, u4, s4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1729)

<a id="form-mma-sync-aligned-m16n8k32-row-col-s32-u4-s4-s32-satfinite-40ab323"></a> **`mma.sync.aligned.m16n8k32.row.col.s32.u4.s4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u4, s4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1762)

<a id="form-mma-sync-aligned-m16n8k32-row-col-s32-u4-u4-s32-7209a78"></a> **`mma.sync.aligned.m16n8k32.row.col.s32.u4.u4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 s32, u4, u4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1927)

<a id="form-mma-sync-aligned-m16n8k32-row-col-s32-u4-u4-s32-satfinite-5f1a108"></a> **`mma.sync.aligned.m16n8k32.row.col.s32.u4.u4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u4, u4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1960)

<a id="form-mma-sync-aligned-m16n8k32-row-col-s32-u8-s8-s32-3c3d3e2"></a> **`mma.sync.aligned.m16n8k32.row.col.s32.u8.s8.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 s32, u8, s8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1003)

<a id="form-mma-sync-aligned-m16n8k32-row-col-s32-u8-s8-s32-satfinite-d1f4fdb"></a> **`mma.sync.aligned.m16n8k32.row.col.s32.u8.s8.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, s8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1036)

<a id="form-mma-sync-aligned-m16n8k32-row-col-s32-u8-u8-s32-2380701"></a> **`mma.sync.aligned.m16n8k32.row.col.s32.u8.u8.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 s32, u8, u8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1201)

<a id="form-mma-sync-aligned-m16n8k32-row-col-s32-u8-u8-s32-satfinite-f2b382c"></a> **`mma.sync.aligned.m16n8k32.row.col.s32.u8.u8.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, u8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1234)

<a id="form-mma-sync-aligned-m16n8k4-row-col-f32-tf32-tf32-f32-727479e"></a> **`mma.sync.aligned.m16n8k4.row.col.f32.tf32.tf32.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×4；格式字段按拼写次序为 f32, tf32, tf32, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L272)

<a id="form-mma-sync-aligned-m16n8k4-row-col-f64-f64-f64-f64-289243a"></a> **`mma.sync.aligned.m16n8k4.row.col.f64.f64.f64.f64`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×4；格式字段按拼写次序为 f64, f64, f64, f64。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L67)

<a id="form-mma-sync-aligned-m16n8k4-row-col-f64-f64-f64-f64-rn-815a4d9"></a> **`mma.sync.aligned.m16n8k4.row.col.f64.f64.f64.f64.rn`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×4；舍入模式为 最近偶数；格式字段按拼写次序为 f64, f64, f64, f64。 [定版拼写位置](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sm90.h#L123)

<a id="form-mma-sync-aligned-m16n8k64-row-col-kind-mxf4nvf4-block-scale-scale-vec-4x-f32-e2m1-e2m1-f32-ue8m0-e077642"></a> **`mma.sync.aligned.m16n8k64.row.col.kind::mxf4nvf4.block_scale.scale_vec::4X.f32.e2m1.e2m1.f32.ue8m0`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；格式字段按拼写次序为 f32, e2m1, e2m1, f32, ue8m0。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L3137)

<a id="form-mma-sync-aligned-m16n8k64-row-col-s32-s4-s4-s32-c276db4"></a> **`mma.sync.aligned.m16n8k64.row.col.s32.s4.s4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；格式字段按拼写次序为 s32, s4, s4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1399)

<a id="form-mma-sync-aligned-m16n8k64-row-col-s32-s4-s4-s32-satfinite-3a830f2"></a> **`mma.sync.aligned.m16n8k64.row.col.s32.s4.s4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；启用该变体的饱和规则；格式字段按拼写次序为 s32, s4, s4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1432)

<a id="form-mma-sync-aligned-m16n8k64-row-col-s32-s4-u4-s32-252f6b2"></a> **`mma.sync.aligned.m16n8k64.row.col.s32.s4.u4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；格式字段按拼写次序为 s32, s4, u4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1597)

<a id="form-mma-sync-aligned-m16n8k64-row-col-s32-s4-u4-s32-satfinite-40e4e75"></a> **`mma.sync.aligned.m16n8k64.row.col.s32.s4.u4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；启用该变体的饱和规则；格式字段按拼写次序为 s32, s4, u4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1630)

<a id="form-mma-sync-aligned-m16n8k64-row-col-s32-u4-s4-s32-0e1cc5f"></a> **`mma.sync.aligned.m16n8k64.row.col.s32.u4.s4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；格式字段按拼写次序为 s32, u4, s4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1795)

<a id="form-mma-sync-aligned-m16n8k64-row-col-s32-u4-s4-s32-satfinite-b9c18a6"></a> **`mma.sync.aligned.m16n8k64.row.col.s32.u4.s4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；启用该变体的饱和规则；格式字段按拼写次序为 s32, u4, s4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1828)

<a id="form-mma-sync-aligned-m16n8k64-row-col-s32-u4-u4-s32-1d5fbb9"></a> **`mma.sync.aligned.m16n8k64.row.col.s32.u4.u4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；格式字段按拼写次序为 s32, u4, u4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1993)

<a id="form-mma-sync-aligned-m16n8k64-row-col-s32-u4-u4-s32-satfinite-b86ec9d"></a> **`mma.sync.aligned.m16n8k64.row.col.s32.u4.u4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；启用该变体的饱和规则；格式字段按拼写次序为 s32, u4, u4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L2026)

<a id="form-mma-sync-aligned-m16n8k8-row-col-f16-f16-f16-f16-757ef79"></a> **`mma.sync.aligned.m16n8k8.row.col.f16.f16.f16.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×8；格式字段按拼写次序为 f16, f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L74)

<a id="form-mma-sync-aligned-m16n8k8-row-col-f32-bf16-bf16-f32-559060d"></a> **`mma.sync.aligned.m16n8k8.row.col.f32.bf16.bf16.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×8；格式字段按拼写次序为 f32, bf16, bf16, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L206)

<a id="form-mma-sync-aligned-m16n8k8-row-col-f32-f16-f16-f32-14e9c7e"></a> **`mma.sync.aligned.m16n8k8.row.col.f32.f16.f16.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×8；格式字段按拼写次序为 f32, f16, f16, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm75.hpp#L67)

<a id="form-mma-sync-aligned-m16n8k8-row-col-f32-tf32-tf32-f32-f558bce"></a> **`mma.sync.aligned.m16n8k8.row.col.f32.tf32.tf32.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×8；格式字段按拼写次序为 f32, tf32, tf32, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L305)

<a id="form-mma-sync-aligned-m16n8k8-row-col-f64-f64-f64-f64-d7f6c9f"></a> **`mma.sync.aligned.m16n8k8.row.col.f64.f64.f64.f64`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×8；格式字段按拼写次序为 f64, f64, f64, f64。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L100)

<a id="form-mma-sync-aligned-m8n8k128-row-col-s32-b1-b1-s32-and-popc-dac523c"></a> **`mma.sync.aligned.m8n8k128.row.col.s32.b1.b1.s32.and.popc`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×128；格式字段按拼写次序为 s32, b1, b1, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L2059)

<a id="form-mma-sync-aligned-m8n8k128-row-col-s32-b1-b1-s32-xor-popc-1dd91cc"></a> **`mma.sync.aligned.m8n8k128.row.col.s32.b1.b1.s32.xor.popc`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×128；格式字段按拼写次序为 s32, b1, b1, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L2158)

<a id="form-mma-sync-aligned-m8n8k16-row-col-s32-s8-s8-s32-aaca812"></a> **`mma.sync.aligned.m8n8k16.row.col.s32.s8.s8.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；格式字段按拼写次序为 s32, s8, s8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm75.hpp#L103)

<a id="form-mma-sync-aligned-m8n8k16-row-col-s32-s8-s8-s32-satfinite-5f58014"></a> **`mma.sync.aligned.m8n8k16.row.col.s32.s8.s8.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, s8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L508)

<a id="form-mma-sync-aligned-m8n8k16-row-col-s32-s8-u8-s32-644e3ab"></a> **`mma.sync.aligned.m8n8k16.row.col.s32.s8.u8.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；格式字段按拼写次序为 s32, s8, u8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L673)

<a id="form-mma-sync-aligned-m8n8k16-row-col-s32-s8-u8-s32-satfinite-2014701"></a> **`mma.sync.aligned.m8n8k16.row.col.s32.s8.u8.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, u8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L706)

<a id="form-mma-sync-aligned-m8n8k16-row-col-s32-u8-s8-s32-1105dd7"></a> **`mma.sync.aligned.m8n8k16.row.col.s32.u8.s8.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；格式字段按拼写次序为 s32, u8, s8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L871)

<a id="form-mma-sync-aligned-m8n8k16-row-col-s32-u8-s8-s32-satfinite-2be98ea"></a> **`mma.sync.aligned.m8n8k16.row.col.s32.u8.s8.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, s8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L904)

<a id="form-mma-sync-aligned-m8n8k16-row-col-s32-u8-u8-s32-3fd9ed6"></a> **`mma.sync.aligned.m8n8k16.row.col.s32.u8.u8.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；格式字段按拼写次序为 s32, u8, u8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1069)

<a id="form-mma-sync-aligned-m8n8k16-row-col-s32-u8-u8-s32-satfinite-25e0ed3"></a> **`mma.sync.aligned.m8n8k16.row.col.s32.u8.u8.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, u8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1102)

<a id="form-mma-sync-aligned-m8n8k16-row-col-s8-u8-57b8c9e"></a> **`mma.sync.aligned.m8n8k16.row.col.s8.u8`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；格式字段按拼写次序为 s8, u8。 [定版拼写位置](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sm75.h#L377)

<a id="form-mma-sync-aligned-m8n8k16-row-col-satfinite-s32-s8-s8-s32-20a4ca3"></a> **`mma.sync.aligned.m8n8k16.row.col.satfinite.s32.s8.s8.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, s8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm75.h#L255)

<a id="form-mma-sync-aligned-m8n8k16-row-col-satfinite-s32-s8-u8-s32-1ee7a64"></a> **`mma.sync.aligned.m8n8k16.row.col.satfinite.s32.s8.u8.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, u8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm75.h#L375)

<a id="form-mma-sync-aligned-m8n8k16-row-col-satfinite-s32-u8-s8-s32-7de1181"></a> **`mma.sync.aligned.m8n8k16.row.col.satfinite.s32.u8.s8.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, s8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm75.h#L315)

<a id="form-mma-sync-aligned-m8n8k16-row-col-satfinite-s32-u8-u8-s32-49f7ab2"></a> **`mma.sync.aligned.m8n8k16.row.col.satfinite.s32.u8.u8.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, u8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm75.h#L435)

<a id="form-mma-sync-aligned-m8n8k32-row-col-s32-s4-s4-s32-b7ab18a"></a> **`mma.sync.aligned.m8n8k32.row.col.s32.s4.s4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×32；格式字段按拼写次序为 s32, s4, s4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1267)

<a id="form-mma-sync-aligned-m8n8k32-row-col-s32-s4-s4-s32-satfinite-75866cc"></a> **`mma.sync.aligned.m8n8k32.row.col.s32.s4.s4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s4, s4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1300)

<a id="form-mma-sync-aligned-m8n8k32-row-col-s32-s4-u4-s32-d641c81"></a> **`mma.sync.aligned.m8n8k32.row.col.s32.s4.u4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×32；格式字段按拼写次序为 s32, s4, u4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1465)

<a id="form-mma-sync-aligned-m8n8k32-row-col-s32-s4-u4-s32-satfinite-954909a"></a> **`mma.sync.aligned.m8n8k32.row.col.s32.s4.u4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s4, u4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1498)

<a id="form-mma-sync-aligned-m8n8k32-row-col-s32-u4-s4-s32-5e630f9"></a> **`mma.sync.aligned.m8n8k32.row.col.s32.u4.s4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×32；格式字段按拼写次序为 s32, u4, s4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1663)

<a id="form-mma-sync-aligned-m8n8k32-row-col-s32-u4-s4-s32-satfinite-5f7b2f2"></a> **`mma.sync.aligned.m8n8k32.row.col.s32.u4.s4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u4, s4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1696)

<a id="form-mma-sync-aligned-m8n8k32-row-col-s32-u4-u4-s32-6be4989"></a> **`mma.sync.aligned.m8n8k32.row.col.s32.u4.u4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×32；格式字段按拼写次序为 s32, u4, u4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1861)

<a id="form-mma-sync-aligned-m8n8k32-row-col-s32-u4-u4-s32-satfinite-1a715da"></a> **`mma.sync.aligned.m8n8k32.row.col.s32.u4.u4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u4, u4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L1894)

<a id="form-mma-sync-aligned-m8n8k32-row-col-satfinite-s32-s4-s4-s32-0fa8992"></a> **`mma.sync.aligned.m8n8k32.row.col.satfinite.s32.s4.s4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s4, s4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm75.h#L501)

<a id="form-mma-sync-aligned-m8n8k32-row-col-satfinite-s32-s4-u4-s32-65d1603"></a> **`mma.sync.aligned.m8n8k32.row.col.satfinite.s32.s4.u4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s4, u4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm75.h#L621)

[返回mma 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
