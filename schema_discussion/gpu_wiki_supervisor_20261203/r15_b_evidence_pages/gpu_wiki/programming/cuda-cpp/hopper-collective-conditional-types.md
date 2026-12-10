# HOPPER collective · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-92906a197f83293"></a> `builder`。排除以下情形（编译期类型判定 `is_use_rmem_A` 必须对 `ElementA, GmemLayoutATag, ElementB, GmemLayoutBTag` 成立）。 [原特化第 106 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L106)

<a id="pred-a08225264749a41"></a> `builder`。排除以下情形（编译期类型判定 `is_use_rmem_A` 必须对 `ElementA, GmemLayoutATag, ElementB, GmemLayoutBTag` 成立）。 [原特化第 192 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L192)

<a id="pred-eddff6220680fb1"></a> `builder`。排除以下情形（编译期类型判定 `is_use_rmem_A` 必须对 `ElementA, GmemLayoutATag, ElementB, GmemLayoutBTag` 成立）。 [原特化第 106 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L106)

<a id="pred-968e390b9815bf9"></a> `builder`。排除以下情形（编译期类型判定 `is_use_rmem_A` 必须对 `ElementA, GmemLayoutATag, ElementB, GmemLayoutBTag` 成立）。 [原特化第 192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L192)

<a id="pred-daa7785cda738fb"></a> `builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 101 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L101)

<a id="pred-5e1b29ba2dc95d9"></a> `builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 187 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L187)

<a id="pred-2107a5922468c2e"></a> `builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L101)

<a id="pred-86a39c0f76f6744"></a> `builder`。编译期类型判定 `is_aligned` 必须对 `ElementA, AlignmentA, ElementB, AlignmentB, detail::tma_alignment_bytes` 成立。 [原特化第 187 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L187)

<a id="pred-bf746fe2a57b988"></a> `ExampleRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED) 生效时，（排除以下情形（`UseCustomEVT` 必须为真））或（（`EpilogueScheduleType`、`cutlass::epilogue::TmaWarpSpecialized` 必须满足“类型相同”）或（`EpilogueScheduleType`、`cutlass::epilogue::TmaWarpSpecializedCooperative` 必须满足“类型相同”））。 [原特化第 283 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L283)

<a id="pred-9d1a8b36ae2b860"></a> `ExampleRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED) 生效时，（排除以下情形（`UseCustomEVT` 必须为真））或（（`EpilogueScheduleType`、`cutlass::epilogue::TmaWarpSpecialized` 必须满足“类型相同”）或（`EpilogueScheduleType`、`cutlass::epilogue::TmaWarpSpecializedCooperative` 必须满足“类型相同”））。 [原特化第 283 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L283)

<a id="pred-9d91eabfa689826"></a> `ExampleRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED) 生效时，（排除以下情形（`UseCustomEVT` 必须为真））或（（`EpilogueScheduleType`、`cutlass::epilogue::TmaWarpSpecialized` 必须满足“类型相同”）或（`EpilogueScheduleType`、`cutlass::epilogue::TmaWarpSpecializedCooperative` 必须满足“类型相同”））。 [原特化第 283 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L283)

[返回HOPPER collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-5237c7ea0)
