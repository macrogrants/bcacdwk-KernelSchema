# mma · 精确指令变体（1）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-mma-cuh-199c260"></a> **`mma.cuh`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L28)

<a id="form-mma-h-676d9b8"></a> **`mma.h`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm70.h#L40)

<a id="form-mma-m16n8k8-4b6d299"></a> **`mma.m16n8k8`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L736)

<a id="form-mma-sp-sync-aligned-m16n8k128-row-col-s32-s4-s4-s32-9e8b70d"></a> **`mma.sp.sync.aligned.m16n8k128.row.col.s32.s4.s4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×128；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s4, s4, s32。 [定版拼写位置](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sparse_sm80.h#L1102)

<a id="form-mma-sp-sync-aligned-m16n8k128-row-col-s32-s4-s4-s32-satfinite-b5bb352"></a> **`mma.sp.sync.aligned.m16n8k128.row.col.s32.s4.s4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×128；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s4, s4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L931)

<a id="form-mma-sp-sync-aligned-m16n8k128-row-col-s32-s4-u4-s32-f143101"></a> **`mma.sp.sync.aligned.m16n8k128.row.col.s32.s4.u4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×128；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s4, u4, s32。 [定版拼写位置](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sparse_sm80.h#L1181)

<a id="form-mma-sp-sync-aligned-m16n8k128-row-col-s32-s4-u4-s32-satfinite-ea2b3d7"></a> **`mma.sp.sync.aligned.m16n8k128.row.col.s32.s4.u4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×128；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s4, u4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L1024)

<a id="form-mma-sp-sync-aligned-m16n8k128-row-col-s32-u4-s4-s32-54fa205"></a> **`mma.sp.sync.aligned.m16n8k128.row.col.s32.u4.s4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×128；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u4, s4, s32。 [定版拼写位置](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sparse_sm80.h#L1260)

<a id="form-mma-sp-sync-aligned-m16n8k128-row-col-s32-u4-s4-s32-satfinite-9d8bb68"></a> **`mma.sp.sync.aligned.m16n8k128.row.col.s32.u4.s4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×128；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u4, s4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L1117)

<a id="form-mma-sp-sync-aligned-m16n8k128-row-col-s32-u4-u4-s32-5edc79c"></a> **`mma.sp.sync.aligned.m16n8k128.row.col.s32.u4.u4.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×128；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u4, u4, s32。 [定版拼写位置](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sparse_sm80.h#L1339)

<a id="form-mma-sp-sync-aligned-m16n8k128-row-col-s32-u4-u4-s32-satfinite-c9d031c"></a> **`mma.sp.sync.aligned.m16n8k128.row.col.s32.u4.u4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×128；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u4, u4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L1210)

<a id="form-mma-sp-sync-aligned-m16n8k16-row-col-f32-tf32-tf32-f32-e95835a"></a> **`mma.sp.sync.aligned.m16n8k16.row.col.f32.tf32.tf32.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L450)

<a id="form-mma-sp-sync-aligned-m16n8k32-row-col-f16-f16-f16-f16-b74de19"></a> **`mma.sp.sync.aligned.m16n8k32.row.col.f16.f16.f16.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L146)

<a id="form-mma-sp-sync-aligned-m16n8k32-row-col-f32-bf16-bf16-f32-3a147e8"></a> **`mma.sp.sync.aligned.m16n8k32.row.col.f32.bf16.bf16.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L354)

<a id="form-mma-sp-sync-aligned-m16n8k32-row-col-f32-f16-f16-f32-b9b0e08"></a> **`mma.sp.sync.aligned.m16n8k32.row.col.f32.f16.f16.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L254)

<a id="form-mma-sp-sync-aligned-m16n8k64-row-col-f32-e4m3-e4m3-f32-fcc193d"></a> **`mma.sp.sync.aligned.m16n8k64.row.col.f32.e4m3.e4m3.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm89.h#L129)

<a id="form-mma-sp-sync-aligned-m16n8k64-row-col-f32-e4m3-e5m2-f32-c73e151"></a> **`mma.sp.sync.aligned.m16n8k64.row.col.f32.e4m3.e5m2.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm89.h#L214)

<a id="form-mma-sp-sync-aligned-m16n8k64-row-col-f32-e5m2-e4m3-f32-4c9b458"></a> **`mma.sp.sync.aligned.m16n8k64.row.col.f32.e5m2.e4m3.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm89.h#L299)

<a id="form-mma-sp-sync-aligned-m16n8k64-row-col-f32-e5m2-e5m2-f32-a8eaace"></a> **`mma.sp.sync.aligned.m16n8k64.row.col.f32.e5m2.e5m2.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm89.h#L384)

<a id="form-mma-sp-sync-aligned-m16n8k64-row-col-s32-s8-s8-s32-210d521"></a> **`mma.sp.sync.aligned.m16n8k64.row.col.s32.s8.s8.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8, s32。 [定版拼写位置](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sparse_sm80.h#L458)

<a id="form-mma-sp-sync-aligned-m16n8k64-row-col-s32-s8-s8-s32-satfinite-bc98281"></a> **`mma.sp.sync.aligned.m16n8k64.row.col.s32.s8.s8.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L556)

<a id="form-mma-sp-sync-aligned-m16n8k64-row-col-s32-s8-u8-s32-3f61611"></a> **`mma.sp.sync.aligned.m16n8k64.row.col.s32.s8.u8.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8, s32。 [定版拼写位置](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sparse_sm80.h#L537)

<a id="form-mma-sp-sync-aligned-m16n8k64-row-col-s32-s8-u8-s32-satfinite-afc9c36"></a> **`mma.sp.sync.aligned.m16n8k64.row.col.s32.s8.u8.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L648)

<a id="form-mma-sp-sync-aligned-m16n8k64-row-col-s32-u8-s8-s32-fb0a571"></a> **`mma.sp.sync.aligned.m16n8k64.row.col.s32.u8.s8.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8, s32。 [定版拼写位置](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sparse_sm80.h#L616)

<a id="form-mma-sp-sync-aligned-m16n8k64-row-col-s32-u8-s8-s32-satfinite-5661973"></a> **`mma.sp.sync.aligned.m16n8k64.row.col.s32.u8.s8.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L741)

<a id="form-mma-sp-sync-aligned-m16n8k64-row-col-s32-u8-u8-s32-b40c710"></a> **`mma.sp.sync.aligned.m16n8k64.row.col.s32.u8.u8.s32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8, s32。 [定版拼写位置](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sparse_sm80.h#L695)

<a id="form-mma-sp-sync-aligned-m16n8k64-row-col-s32-u8-u8-s32-satfinite-58ff3aa"></a> **`mma.sp.sync.aligned.m16n8k64.row.col.s32.u8.u8.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L833)

<a id="form-mma-sp-ordered-metadata-sync-aligned-m16n8k128-row-col-kind-mxf4nvf4-block-scale-scale-vec-4x-f32-e2m1-e2m1-f32-ue8m0-f9357a9"></a> **`mma.sp::ordered_metadata.sync.aligned.m16n8k128.row.col.kind::mxf4nvf4.block_scale.scale_vec::4X.f32.e2m1.e2m1.f32.ue8m0`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×128；格式字段按拼写次序为 f32, e2m1, e2m1, f32, ue8m0。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L3330)

<a id="form-mma-sp-ordered-metadata-sync-aligned-m16n8k128-row-col-s32-s4-s4-s32-satfinite-0be27fe"></a> **`mma.sp::ordered_metadata.sync.aligned.m16n8k128.row.col.s32.s4.s4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×128；启用该变体的饱和规则；格式字段按拼写次序为 s32, s4, s4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L920)

<a id="form-mma-sp-ordered-metadata-sync-aligned-m16n8k128-row-col-s32-s4-u4-s32-satfinite-f2b46ae"></a> **`mma.sp::ordered_metadata.sync.aligned.m16n8k128.row.col.s32.s4.u4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×128；启用该变体的饱和规则；格式字段按拼写次序为 s32, s4, u4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L1013)

<a id="form-mma-sp-ordered-metadata-sync-aligned-m16n8k128-row-col-s32-u4-s4-s32-satfinite-d0fe0f4"></a> **`mma.sp::ordered_metadata.sync.aligned.m16n8k128.row.col.s32.u4.s4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×128；启用该变体的饱和规则；格式字段按拼写次序为 s32, u4, s4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L1106)

<a id="form-mma-sp-ordered-metadata-sync-aligned-m16n8k128-row-col-s32-u4-u4-s32-satfinite-7d0a376"></a> **`mma.sp::ordered_metadata.sync.aligned.m16n8k128.row.col.s32.u4.u4.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×128；启用该变体的饱和规则；格式字段按拼写次序为 s32, u4, u4, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L1199)

<a id="form-mma-sp-ordered-metadata-sync-aligned-m16n8k16-row-col-f32-tf32-tf32-f32-ef0bb09"></a> **`mma.sp::ordered_metadata.sync.aligned.m16n8k16.row.col.f32.tf32.tf32.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×16；格式字段按拼写次序为 f32, tf32, tf32, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L432)

<a id="form-mma-sp-ordered-metadata-sync-aligned-m16n8k32-row-col-f16-f16-f16-f16-7c994e2"></a> **`mma.sp::ordered_metadata.sync.aligned.m16n8k32.row.col.f16.f16.f16.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L126)

<a id="form-mma-sp-ordered-metadata-sync-aligned-m16n8k32-row-col-f32-bf16-bf16-f32-b0bc13d"></a> **`mma.sp::ordered_metadata.sync.aligned.m16n8k32.row.col.f32.bf16.bf16.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f32, bf16, bf16, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L336)

<a id="form-mma-sp-ordered-metadata-sync-aligned-m16n8k32-row-col-f32-f16-f16-f32-8ac2ea4"></a> **`mma.sp::ordered_metadata.sync.aligned.m16n8k32.row.col.f32.f16.f16.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f32, f16, f16, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L232)

<a id="form-mma-sp-ordered-metadata-sync-aligned-m16n8k64-row-col-s32-s8-s8-s32-satfinite-40487f6"></a> **`mma.sp::ordered_metadata.sync.aligned.m16n8k64.row.col.s32.s8.s8.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, s8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L545)

<a id="form-mma-sp-ordered-metadata-sync-aligned-m16n8k64-row-col-s32-s8-u8-s32-satfinite-5d95f07"></a> **`mma.sp::ordered_metadata.sync.aligned.m16n8k64.row.col.s32.s8.u8.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, u8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L637)

<a id="form-mma-sp-ordered-metadata-sync-aligned-m16n8k64-row-col-s32-u8-s8-s32-satfinite-099ddb9"></a> **`mma.sp::ordered_metadata.sync.aligned.m16n8k64.row.col.s32.u8.s8.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, s8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L730)

<a id="form-mma-sp-ordered-metadata-sync-aligned-m16n8k64-row-col-s32-u8-u8-s32-satfinite-ba2ffea"></a> **`mma.sp::ordered_metadata.sync.aligned.m16n8k64.row.col.s32.u8.u8.s32.satfinite`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×64；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, u8, s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm80.h#L822)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e2m1-e2m1-f16-adf6f56"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e2m1.e2m1.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e2m1, e2m1, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L926)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e2m1-e2m3-f16-208be13"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e2m1.e2m3.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e2m1, e2m3, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L994)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e2m1-e3m2-f16-72a33bc"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e2m1.e3m2.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e2m1, e3m2, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L960)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e2m1-e4m3-f16-19736d0"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e2m1.e4m3.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e2m1, e4m3, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1028)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e2m1-e5m2-f16-1b6a728"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e2m1.e5m2.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e2m1, e5m2, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1062)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e2m3-e2m1-f16-06b416e"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e2m3.e2m1.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e2m3, e2m1, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1266)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e2m3-e2m3-f16-4d54f00"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e2m3.e2m3.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e2m3, e2m3, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1334)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e2m3-e3m2-f16-8db6da8"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e2m3.e3m2.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e2m3, e3m2, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1300)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e2m3-e4m3-f16-e8b830f"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e2m3.e4m3.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e2m3, e4m3, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1368)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e2m3-e5m2-f16-a722609"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e2m3.e5m2.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e2m3, e5m2, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1402)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e3m2-e2m1-f16-35efb72"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e3m2.e2m1.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e3m2, e2m1, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1096)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e3m2-e2m3-f16-6d06cc9"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e3m2.e2m3.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e3m2, e2m3, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1164)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e3m2-e3m2-f16-73fc1d9"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e3m2.e3m2.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e3m2, e3m2, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1130)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e3m2-e4m3-f16-89663c3"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e3m2.e4m3.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e3m2, e4m3, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1198)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e3m2-e5m2-f16-2623c53"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e3m2.e5m2.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e3m2, e5m2, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1232)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e4m3-e2m1-f16-500259d"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e4m3.e2m1.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e4m3, e2m1, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1437)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e4m3-e2m3-f16-5aefaeb"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e4m3.e2m3.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e4m3, e2m3, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1505)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e4m3-e3m2-f16-0d7bb7b"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e4m3.e3m2.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e4m3, e3m2, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1471)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e4m3-e4m3-f16-27134eb"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e4m3.e4m3.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e4m3, e4m3, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1539)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e4m3-e5m2-f16-895c857"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e4m3.e5m2.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e4m3, e5m2, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1573)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e5m2-e2m1-f16-a27872e"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e5m2.e2m1.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e5m2, e2m1, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1607)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e5m2-e2m3-f16-4aea9dc"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e5m2.e2m3.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e5m2, e2m3, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1675)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e5m2-e3m2-f16-9d025d1"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e5m2.e3m2.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e5m2, e3m2, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1641)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e5m2-e4m3-f16-e7a3f9b"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e5m2.e4m3.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e5m2, e4m3, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1709)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f16-e5m2-e5m2-f16-7e8fb1c"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f16.e5m2.e5m2.f16`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f16, e5m2, e5m2, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1743)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f32-e2m1-e2m1-f32-6335e73"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f32.e2m1.e2m1.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f32, e2m1, e2m1, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L70)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f32-e2m1-e2m3-f32-933b4a2"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f32.e2m1.e2m3.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f32, e2m1, e2m3, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L138)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f32-e2m1-e3m2-f32-f105eea"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f32.e2m1.e3m2.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f32, e2m1, e3m2, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L104)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f32-e2m1-e4m3-f32-813c928"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f32.e2m1.e4m3.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f32, e2m1, e4m3, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L172)

<a id="form-mma-sync-aligned-kind-f8f6f4-m16n8k32-row-col-f32-e2m1-e5m2-f32-3d43001"></a> **`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f32.e2m1.e5m2.f32`**。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×32；格式字段按拼写次序为 f32, e2m1, e5m2, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L206)

[返回mma 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
