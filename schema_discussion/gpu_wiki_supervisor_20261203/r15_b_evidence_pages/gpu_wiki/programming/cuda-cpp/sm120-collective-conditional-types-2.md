# SM120 collective · 复合类型与条件选择（2）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-a1c2401865429c5"></a> `sm120_blockwise_mma_builder`。（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementA` 成立）且（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementB` 成立）。 [原特化第 132 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L132)

<a id="pred-2ef83b0e6954b9e"></a> `sm120_blockwise_mma_builder`。（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementA` 成立）且（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementB` 成立）。 [原特化第 132 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L132)

<a id="pred-aa88c59b0060da5"></a> `sm120_array_mma_builder`。（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementA` 成立）且（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementB` 成立）。 [原特化第 83 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_array_mma_builder.inl#L83)

<a id="pred-6b66f73eaa07f58"></a> `sm120_sparse_mma_builder`。（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementA` 成立）且（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementB` 成立）。 [原特化第 159 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L159)

<a id="pred-a9615bed8b10580"></a> `sm120_sparse_mma_builder`。（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementA` 成立）且（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementB` 成立）。 [原特化第 159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L159)

<a id="pred-f2f8976809389b0"></a> `sm120_mma_builder`。（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementA` 成立）且（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementB` 成立）。 [原特化第 82 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L82)

<a id="pred-c0a9c5f56fab990"></a> `sm120_blockscaled_mma_builder`。（（（`KernelTmaWarpSpecializedCooperative`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”）或（`KernelTmaWarpSpecializedPingpong`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”））或（`KernelPtrArrayTmaWarpSpecializedCooperative`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”））或（`KernelPtrArrayTmaWarpSpecializedPingpong`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”）。 [原特化第 287 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L287)

<a id="pred-a40899a7d39dbbd"></a> `sm120_blockscaled_mma_builder`。（（（`KernelTmaWarpSpecializedCooperative`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”）或（`KernelTmaWarpSpecializedPingpong`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”））或（`KernelPtrArrayTmaWarpSpecializedCooperative`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”））或（`KernelPtrArrayTmaWarpSpecializedPingpong`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”）。 [原特化第 255 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L255)

<a id="pred-9f9cba98db5de00"></a> `sm120_blockscaled_mma_builder`。（（（`KernelTmaWarpSpecializedCooperative`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”）或（`KernelTmaWarpSpecializedPingpong`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”））或（`KernelPtrArrayTmaWarpSpecializedCooperative`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”））或（`KernelPtrArrayTmaWarpSpecializedPingpong`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”）。 [原特化第 280 行](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L280)

<a id="pred-7564a3bcec5d58e"></a> `sm120_blockscaled_mma_builder`。（（（`KernelTmaWarpSpecializedCooperative`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”）或（`KernelTmaWarpSpecializedPingpong`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”））或（`KernelPtrArrayTmaWarpSpecializedCooperative`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”））或（`KernelPtrArrayTmaWarpSpecializedPingpong`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”）。 [原特化第 278 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L278)

<a id="pred-3f0665297a4c907"></a> `sm120_blockscaled_mma_builder`。（（（`KernelTmaWarpSpecializedCooperative`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”）或（`KernelTmaWarpSpecializedPingpong`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”））或（`KernelPtrArrayTmaWarpSpecializedCooperative`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”））或（`KernelPtrArrayTmaWarpSpecializedPingpong`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”）。 [原特化第 278 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L278)

<a id="pred-864cd7b46525e09"></a> `sm120_blockscaled_mma_builder`。（（（`KernelTmaWarpSpecializedCooperative`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”）或（`KernelTmaWarpSpecializedPingpong`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”））或（`KernelPtrArrayTmaWarpSpecializedCooperative`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”））或（`KernelPtrArrayTmaWarpSpecializedPingpong`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”）。 [原特化第 255 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L255)

[返回SM120 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-51fd5f3fe)
