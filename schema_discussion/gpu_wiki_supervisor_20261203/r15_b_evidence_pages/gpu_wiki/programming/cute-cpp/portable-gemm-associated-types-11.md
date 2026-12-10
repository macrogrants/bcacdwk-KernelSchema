# PORTABLE gemm · 构建器与关联类型（11）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-c376776f900c96"></a> **`FpropScaleBiasReluTransform`**。

<a id="type-c376776f900c96-3f7949"></a> 矩阵乘加路径 `MmaOperand` 在此特化采用 `Array<T, MmaElements>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/scale_bias_relu_transform.h#L79)

<a id="type-c376776f900c96-d691d3"></a> 缩放表示 `ScaleBiasOperand` 在此特化采用 `Array<T, MmaElements * MmaScaleBiasPair>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/scale_bias_relu_transform.h#L80)

<a id="type-a39e53185927e9"></a> **`FpropScaleBiasReluTransform`**。

<a id="type-a39e53185927e9-3f7949"></a> 矩阵乘加路径 `MmaOperand` 在此特化采用 `Array<T, MmaElements>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/scale_bias_relu_transform.h#L79)

<a id="type-a39e53185927e9-d691d3"></a> 缩放表示 `ScaleBiasOperand` 在此特化采用 `Array<T, MmaElements * MmaScaleBiasPair>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/scale_bias_relu_transform.h#L80)

<a id="type-5b09fa875866c3"></a> **`FragmentShuffler`**。

<a id="type-5b09fa875866c3-02af04"></a> 每线程片段类型 `WarpFragment` 在此特化采用 `Array<ElementLoad, kNumElementsInWarpFragment>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L96)

<a id="type-5b09fa875866c3-0cd6ae"></a> 每线程片段类型 `MmaFragment` 在此特化采用 `Array<ElementLoad, kNumElementsInMmaFragment>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L97)

<a id="type-b3d206560ef8cc"></a> **`FragmentShuffler`**。

<a id="type-b3d206560ef8cc-02af04"></a> 每线程片段类型 `WarpFragment` 在此特化采用 `Array<ElementLoad, kNumElementsInWarpFragment>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L96)

<a id="type-b3d206560ef8cc-0cd6ae"></a> 每线程片段类型 `MmaFragment` 在此特化采用 `Array<ElementLoad, kNumElementsInMmaFragment>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L97)

<a id="type-1e8a6f4426933f"></a> **`FragmentShuffler`**。

<a id="type-1e8a6f4426933f-02af04"></a> 每线程片段类型 `WarpFragment` 在此特化采用 `Array<ElementLoad, kNumElementsInWarpFragment>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L96)

<a id="type-1e8a6f4426933f-0cd6ae"></a> 每线程片段类型 `MmaFragment` 在此特化采用 `Array<ElementLoad, kNumElementsInMmaFragment>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L97)

<a id="type-22a913d151cf7e"></a> **`FragmentShuffler`**。

<a id="type-22a913d151cf7e-02af04"></a> 每线程片段类型 `WarpFragment` 在此特化采用 `Array<ElementLoad, kNumElementsInWarpFragment>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L96)

<a id="type-22a913d151cf7e-0cd6ae"></a> 每线程片段类型 `MmaFragment` 在此特化采用 `Array<ElementLoad, kNumElementsInMmaFragment>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L97)

<a id="type-2dd9196a5b07b5"></a> **`Fused_Moe_Kernel_sm80`**。

<a id="type-2dd9196a5b07b5-d864d7"></a> 最终 kernel 类型 `BaseKernelTraits` 在此特化采用 `Fused_Moe_Kernel_traits_sm80<ElementInput, ElementWeight, ElementOutput, kMaxTileM, kTileN, kTileK, kStages, activation_type>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel.cuh#L39)

<a id="type-2dd9196a5b07b5-da4d91"></a> 最终 kernel 类型 `BaseKernelTraits_m16` 在此特化采用 `Fused_Moe_Kernel_traits_sm80<ElementInput, ElementWeight, ElementOutput, 16, kTileN, kTileK, kStages, activation_type>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel.cuh#L63)

<a id="type-064c5b22de26e3"></a> **`Fused_Moe_Kernel_traits_sm80`**。

<a id="type-064c5b22de26e3-c114b8"></a> 元素或操作数表示 `ElementAccum` 在此特化采用 `float`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L95)

<a id="type-064c5b22de26e3-e8bc22"></a> `TileShape` 的形状在该实例绑定为 `Shape<Int<kTileM>, Int<kTileN>, Int<kTileK>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L108)

<a id="type-064c5b22de26e3-1b0e4b"></a> 坐标到存储偏移的映射 `ValLayoutMNK` 在此特化采用 `std::conditional_t<kTileM == 16, Tile<_16, _64, _16>, Tile<_32, _32, _16>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L121)

<a id="type-064c5b22de26e3-3a53b4"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA<MMA_Atom_Arch, ThreadLayoutMNK, ValLayoutMNK>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L123)

<a id="type-064c5b22de26e3-ab19c5"></a> 运算类型 `DefaultOperandA` 在此特化采用 `DefaultGemm_TensorOpSm80_OperandA<ElementInput, layout::RowMajor, kAlignment, kBlcokKSmem>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L128)

<a id="type-064c5b22de26e3-7a3b33"></a> 共享内存映射 `SmemLayoutAtomA` 随 `DefaultOperandA` 的关联类型 `SmemLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L130)

<a id="type-064c5b22de26e3-927124"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 随 `DefaultOperandA` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L132)

<a id="type-064c5b22de26e3-25f88e"></a> 运算类型 `DefaultOperandB` 在此特化采用 `DefaultGemm_TensorOpSm80_OperandB<ElementWeight, layout::ColumnMajor, kAlignment, kBlcokKSmem>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L135)

<a id="type-064c5b22de26e3-fb1fee"></a> 共享内存映射 `SmemLayoutAtomB` 随 `DefaultOperandB` 的关联类型 `SmemLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L138)

<a id="type-064c5b22de26e3-6bab4a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 随 `DefaultOperandB` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L140)

<a id="type-064c5b22de26e3-94fde3"></a> 共享内存映射 `SmemLayoutAtomO` 在此特化采用 `SmemLayoutAtomA`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L143)

<a id="type-064c5b22de26e3-4e7fbb"></a> `GmemLayoutAtomO` 的坐标映射在该实例绑定为 `Layout< Shape<Int<kThreadCount / kGmemTrheadsPerRow>, Int<kGmemTrheadsPerRow>>, Stride<Int<kGmemTrheadsPerRow>, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L147)

<a id="type-064c5b22de26e3-0e756b"></a> 全局搬运的 tile 映射 `GmemTiledCopyO` 在此特化采用 `decltype(make_tiled_copy( Copy_Atom<DefaultCopy, ElementOutput>{}, GmemLayoutAtomO{}, Layout<Shape<_1, _8>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L150)

<a id="type-064c5b22de26e3-8def36"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomA{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<Stages>{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L161)

<a id="type-064c5b22de26e3-15ea25"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<Stages>{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L164)

<a id="type-064c5b22de26e3-fe315b"></a> 共享内存映射 `SmemLayoutO` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomO{}, make_shape(shape<0>(TileShape{}), shape<1>(TileShape{}))))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L167)

<a id="type-1a895fe1b31c1a"></a> **`Gemm`**。

<a id="type-1a895fe1b31c1a-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm.h#L238)

<a id="type-1a895fe1b31c1a-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm.h#L241)

<a id="type-1a895fe1b31c1a-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm.h#L244)

<a id="type-1a895fe1b31c1a-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm.h#L245)

<a id="type-bb4f660353edfb"></a> **`Gemm`**。

<a id="type-bb4f660353edfb-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm.h#L238)

<a id="type-bb4f660353edfb-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm.h#L241)

<a id="type-bb4f660353edfb-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm.h#L244)

<a id="type-bb4f660353edfb-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm.h#L245)

<a id="type-4fe0b948fec287"></a> **`Gemm`**。

<a id="type-4fe0b948fec287-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm.h#L238)

<a id="type-4fe0b948fec287-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm.h#L241)

<a id="type-4fe0b948fec287-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm.h#L244)

<a id="type-4fe0b948fec287-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm.h#L245)

<a id="type-686ca610a5a5a5"></a> **`Gemm`**。

<a id="type-686ca610a5a5a5-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm.h#L238)

<a id="type-686ca610a5a5a5-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm.h#L241)

<a id="type-686ca610a5a5a5-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm.h#L244)

<a id="type-686ca610a5a5a5-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm.h#L245)

<a id="type-cf85fe54e7bed4"></a> **`GemmArray`**。

<a id="type-cf85fe54e7bed4-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_array.h#L226)

<a id="type-cf85fe54e7bed4-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_array.h#L229)

<a id="type-cf85fe54e7bed4-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_array.h#L232)

<a id="type-cf85fe54e7bed4-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_array.h#L233)

<a id="type-cf85fe54e7bed4-db3f44"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmArray<typename DefaultGemmKernel::Mma, typename DefaultGemmKernel::Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_array.h#L271)

<a id="type-674b5a5b09b9e0"></a> **`GemmArray`**。

<a id="type-674b5a5b09b9e0-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_array.h#L226)

<a id="type-674b5a5b09b9e0-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_array.h#L229)

<a id="type-674b5a5b09b9e0-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_array.h#L232)

<a id="type-674b5a5b09b9e0-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_array.h#L233)

<a id="type-674b5a5b09b9e0-db3f44"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmArray<typename DefaultGemmKernel::Mma, typename DefaultGemmKernel::Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_array.h#L271)

<a id="type-b9053f6d02247d"></a> **`GemmArray`**。

<a id="type-b9053f6d02247d-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_array.h#L226)

<a id="type-b9053f6d02247d-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_array.h#L229)

<a id="type-b9053f6d02247d-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_array.h#L232)

<a id="type-b9053f6d02247d-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_array.h#L233)

<a id="type-b9053f6d02247d-db3f44"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmArray<typename DefaultGemmKernel::Mma, typename DefaultGemmKernel::Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_array.h#L271)

<a id="type-9a098f3437891a"></a> **`GemmArray`**。

<a id="type-9a098f3437891a-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_array.h#L226)

<a id="type-9a098f3437891a-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_array.h#L229)

<a id="type-9a098f3437891a-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_array.h#L232)

<a id="type-9a098f3437891a-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_array.h#L233)

<a id="type-9a098f3437891a-db3f44"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmArray<typename DefaultGemmKernel::Mma, typename DefaultGemmKernel::Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_array.h#L271)

<a id="type-6ca4c516da2dff"></a> **`GemmBatched`**。

<a id="type-6ca4c516da2dff-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_batched.h#L226)

<a id="type-6ca4c516da2dff-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_batched.h#L229)

<a id="type-6ca4c516da2dff-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_batched.h#L232)

<a id="type-6ca4c516da2dff-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_batched.h#L233)

<a id="type-6ca4c516da2dff-f8fba0"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmBatched<typename DefaultGemmKernel::Mma, typename DefaultGemmKernel::Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_batched.h#L271)

<a id="type-67ab93ff625ca0"></a> **`GemmBatched`**。

<a id="type-67ab93ff625ca0-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_batched.h#L226)

<a id="type-67ab93ff625ca0-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_batched.h#L229)

<a id="type-67ab93ff625ca0-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_batched.h#L232)

<a id="type-67ab93ff625ca0-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_batched.h#L233)

<a id="type-67ab93ff625ca0-f8fba0"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmBatched<typename DefaultGemmKernel::Mma, typename DefaultGemmKernel::Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_batched.h#L271)

<a id="type-340efe6b4f11cb"></a> **`GemmBatched`**。

<a id="type-340efe6b4f11cb-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_batched.h#L226)

<a id="type-340efe6b4f11cb-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_batched.h#L229)

<a id="type-340efe6b4f11cb-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_batched.h#L232)

<a id="type-340efe6b4f11cb-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_batched.h#L233)

<a id="type-340efe6b4f11cb-f8fba0"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmBatched<typename DefaultGemmKernel::Mma, typename DefaultGemmKernel::Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_batched.h#L271)

<a id="type-422a68b762374b"></a> **`GemmBatched`**。

<a id="type-422a68b762374b-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_batched.h#L226)

<a id="type-422a68b762374b-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_batched.h#L229)

<a id="type-422a68b762374b-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_batched.h#L232)

<a id="type-422a68b762374b-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_batched.h#L233)

<a id="type-422a68b762374b-f8fba0"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmBatched<typename DefaultGemmKernel::Mma, typename DefaultGemmKernel::Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_batched.h#L271)

<a id="type-71ce0e87025aba"></a> **`GemmBlockwise`**。

<a id="type-71ce0e87025aba-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_blockwise.h#L248)

<a id="type-71ce0e87025aba-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_blockwise.h#L251)

<a id="type-71ce0e87025aba-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_blockwise.h#L254)

<a id="type-71ce0e87025aba-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_blockwise.h#L255)

<a id="type-71ce0e87025aba-44ae28"></a> 张量引用将元素 `ElementScale` 与实际布局 `LayoutScale` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_blockwise.h#L288)

<a id="type-d244c364f41f93"></a> **`GemmBlockwise`**。

<a id="type-d244c364f41f93-2f6d01"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmUniversalBlockwise<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_blockwise.h#L215)

<a id="type-36eab2a24ccdd3"></a> **`GemmComplex`**。

<a id="type-36eab2a24ccdd3-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_complex.h#L226)

<a id="type-36eab2a24ccdd3-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_complex.h#L229)

<a id="type-36eab2a24ccdd3-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_complex.h#L232)

<a id="type-36eab2a24ccdd3-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_complex.h#L233)

<a id="type-7302d461c4f39b"></a> **`GemmComplex`**。

<a id="type-7302d461c4f39b-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_complex.h#L226)

<a id="type-7302d461c4f39b-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_complex.h#L229)

<a id="type-7302d461c4f39b-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_complex.h#L232)

<a id="type-7302d461c4f39b-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_complex.h#L233)

<a id="type-e2e64df443f851"></a> **`GemmComplex`**。

<a id="type-e2e64df443f851-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_complex.h#L226)

<a id="type-e2e64df443f851-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_complex.h#L229)

<a id="type-e2e64df443f851-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_complex.h#L232)

<a id="type-e2e64df443f851-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_complex.h#L233)

<a id="type-d40494ce0fed88"></a> **`GemmComplex`**。

<a id="type-d40494ce0fed88-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_complex.h#L226)

<a id="type-d40494ce0fed88-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_complex.h#L229)

<a id="type-d40494ce0fed88-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_complex.h#L232)

<a id="type-d40494ce0fed88-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_complex.h#L233)

<a id="type-889efe24ba293d"></a> **`GemmGroupedSoftmaxMainloopFusion`**。

<a id="type-889efe24ba293d-17c029"></a> 元素或操作数表示 `ElementScaleBias` 随 `Mma::IteratorNormSum` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_grouped_softmax_mainloop_fusion.h#L98)

<a id="type-449c975fa7ffad"></a> **`GemmGroupedSoftmaxMainloopFusion`**。

<a id="type-449c975fa7ffad-17c029"></a> 元素或操作数表示 `ElementScaleBias` 随 `Mma::IteratorNormSum` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemm_grouped_softmax_mainloop_fusion.h#L98)

<a id="type-13a285020a8270"></a> **`GemmGroupedSoftmaxMainloopFusion`**。

<a id="type-13a285020a8270-17c029"></a> 元素或操作数表示 `ElementScaleBias` 随 `Mma::IteratorNormSum` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_grouped_softmax_mainloop_fusion.h#L98)

<a id="type-5cad5dfddd32fd"></a> **`GemmLayernorm`**。

<a id="type-5cad5dfddd32fd-f4561c"></a> 坐标到存储偏移的映射 `LayoutInputScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L697)

<a id="type-5cad5dfddd32fd-c2dbc7"></a> 元素或操作数表示 `ElementLayernormCompute` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L700)

<a id="type-5cad5dfddd32fd-734d86"></a> 元素或操作数表示 `ElementInputScaleBias` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L701)

<a id="type-5cad5dfddd32fd-db083d"></a> 坐标到存储偏移的映射 `LayoutSumSqr` 在此特化采用 `LayoutInputScaleBias`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L710)

<a id="type-5cad5dfddd32fd-0ff5ff"></a> 坐标到存储偏移的映射 `LayoutSum` 在此特化采用 `LayoutInputScaleBias`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L711)

<a id="type-5cad5dfddd32fd-c190d1"></a> 元素或操作数表示 `ElementMean` 在此特化采用 `ElementInputScaleBias`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L713)

<a id="type-5cad5dfddd32fd-91ee0b"></a> 元素或操作数表示 `ElementVariance` 在此特化采用 `ElementInputScaleBias`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L714)

<a id="type-5cad5dfddd32fd-c69f12"></a> 坐标到存储偏移的映射 `LayoutInputA1` 在此特化采用 `LayoutOutput_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L720)

<a id="type-5cad5dfddd32fd-2defe0"></a> 坐标到存储偏移的映射 `LayoutInputB1` 在此特化采用 `LayoutOutput_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L721)

<a id="type-5cad5dfddd32fd-b5ca20"></a> 坐标到存储偏移的映射 `LayoutOutputC0` 在此特化采用 `LayoutOutput_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L722)

<a id="type-5cad5dfddd32fd-2ec3e4"></a> 坐标到存储偏移的映射 `LayoutOutputC1` 在此特化采用 `LayoutOutput_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L723)

<a id="type-5cad5dfddd32fd-a0b011"></a> 元素或操作数表示 `ElementOutputC0` 在此特化采用 `ElementOutput_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L727)

<a id="type-5cad5dfddd32fd-41b6bb"></a> 元素或操作数表示 `ElementInputB1` 在此特化采用 `ElementInputB0_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L729)

<a id="type-5cad5dfddd32fd-334470"></a> 元素或操作数表示 `ElementInputA1` 在此特化采用 `ElementOutputC0`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L731)

<a id="type-5cad5dfddd32fd-9e4047"></a> 元素或操作数表示 `ElementOutputC1` 在此特化采用 `ElementOutputC0`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L732)

<a id="type-5cad5dfddd32fd-6b5577"></a> 张量引用将元素 `ElementInputA0` 与实际布局 `LayoutInputA0` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L736)

<a id="type-5cad5dfddd32fd-ca3c4f"></a> 张量引用将元素 `ElementInputB0` 与实际布局 `LayoutInputB0` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L737)

<a id="type-5cad5dfddd32fd-504cf0"></a> 张量引用将元素 `ElementOutputC0` 与实际布局 `LayoutOutputC0` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L738)

<a id="type-5cad5dfddd32fd-c3147c"></a> 张量引用将元素 `ElementVariance` 与实际布局 `LayoutSumSqr` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L739)

<a id="type-5cad5dfddd32fd-89aa4a"></a> 张量引用将元素 `ElementMean` 与实际布局 `LayoutSum` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L740)

<a id="type-5cad5dfddd32fd-cc1704"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::EpilogueWithVisitorFromExistingEpilogue< EpilogueVisitor, typename DefaultGemmKernel::Epilogue >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L807)

<a id="type-5cad5dfddd32fd-a30983"></a> 回写路径 `GemmEpilogueFusion` 在此特化采用 `gemm::kernel::GemmWithEpilogueVisitor< typename DefaultGemmKernel::Mma, Epilogue, SwizzleThreadBlock >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L813)

<a id="type-5cad5dfddd32fd-dc9025"></a> 最终 kernel 类型 `ApplyFinalReductionKernel` 在此特化采用 `kernel::ApplyFinalReduction< ElementVariance, ElementMean, ElementLayernormCompute, ElementOutputC0, ThreadblockShape, kIsShiftedVariance >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L819)

<a id="type-20ae02f70eec76"></a> **`GemmLayernorm`**。

<a id="type-20ae02f70eec76-f4561c"></a> 坐标到存储偏移的映射 `LayoutInputScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L697)

<a id="type-20ae02f70eec76-c2dbc7"></a> 元素或操作数表示 `ElementLayernormCompute` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L700)

<a id="type-20ae02f70eec76-734d86"></a> 元素或操作数表示 `ElementInputScaleBias` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L701)

<a id="type-20ae02f70eec76-db083d"></a> 坐标到存储偏移的映射 `LayoutSumSqr` 在此特化采用 `LayoutInputScaleBias`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L710)

<a id="type-20ae02f70eec76-0ff5ff"></a> 坐标到存储偏移的映射 `LayoutSum` 在此特化采用 `LayoutInputScaleBias`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L711)

<a id="type-20ae02f70eec76-c190d1"></a> 元素或操作数表示 `ElementMean` 在此特化采用 `ElementInputScaleBias`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L713)

<a id="type-20ae02f70eec76-91ee0b"></a> 元素或操作数表示 `ElementVariance` 在此特化采用 `ElementInputScaleBias`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L714)

<a id="type-20ae02f70eec76-c69f12"></a> 坐标到存储偏移的映射 `LayoutInputA1` 在此特化采用 `LayoutOutput_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L720)

<a id="type-20ae02f70eec76-2defe0"></a> 坐标到存储偏移的映射 `LayoutInputB1` 在此特化采用 `LayoutOutput_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L721)

<a id="type-20ae02f70eec76-b5ca20"></a> 坐标到存储偏移的映射 `LayoutOutputC0` 在此特化采用 `LayoutOutput_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L722)

<a id="type-20ae02f70eec76-2ec3e4"></a> 坐标到存储偏移的映射 `LayoutOutputC1` 在此特化采用 `LayoutOutput_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L723)

<a id="type-20ae02f70eec76-a0b011"></a> 元素或操作数表示 `ElementOutputC0` 在此特化采用 `ElementOutput_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L727)

<a id="type-20ae02f70eec76-41b6bb"></a> 元素或操作数表示 `ElementInputB1` 在此特化采用 `ElementInputB0_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L729)

<a id="type-20ae02f70eec76-334470"></a> 元素或操作数表示 `ElementInputA1` 在此特化采用 `ElementOutputC0`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L731)

<a id="type-20ae02f70eec76-9e4047"></a> 元素或操作数表示 `ElementOutputC1` 在此特化采用 `ElementOutputC0`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L732)

<a id="type-20ae02f70eec76-6b5577"></a> 张量引用将元素 `ElementInputA0` 与实际布局 `LayoutInputA0` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L736)

<a id="type-20ae02f70eec76-ca3c4f"></a> 张量引用将元素 `ElementInputB0` 与实际布局 `LayoutInputB0` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L737)

<a id="type-20ae02f70eec76-504cf0"></a> 张量引用将元素 `ElementOutputC0` 与实际布局 `LayoutOutputC0` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L738)

<a id="type-20ae02f70eec76-c3147c"></a> 张量引用将元素 `ElementVariance` 与实际布局 `LayoutSumSqr` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L739)

<a id="type-20ae02f70eec76-89aa4a"></a> 张量引用将元素 `ElementMean` 与实际布局 `LayoutSum` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L740)

<a id="type-20ae02f70eec76-cc1704"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::EpilogueWithVisitorFromExistingEpilogue< EpilogueVisitor, typename DefaultGemmKernel::Epilogue >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L807)

<a id="type-20ae02f70eec76-a30983"></a> 回写路径 `GemmEpilogueFusion` 在此特化采用 `gemm::kernel::GemmWithEpilogueVisitor< typename DefaultGemmKernel::Mma, Epilogue, SwizzleThreadBlock >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L813)

<a id="type-20ae02f70eec76-dc9025"></a> 最终 kernel 类型 `ApplyFinalReductionKernel` 在此特化采用 `kernel::ApplyFinalReduction< ElementVariance, ElementMean, ElementLayernormCompute, ElementOutputC0, ThreadblockShape, kIsShiftedVariance >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L819)

<a id="type-86537699470088"></a> **`GemmLayernorm`**。

<a id="type-86537699470088-f4561c"></a> 坐标到存储偏移的映射 `LayoutInputScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L697)

<a id="type-86537699470088-c2dbc7"></a> 元素或操作数表示 `ElementLayernormCompute` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L700)

<a id="type-86537699470088-734d86"></a> 元素或操作数表示 `ElementInputScaleBias` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L701)

<a id="type-86537699470088-db083d"></a> 坐标到存储偏移的映射 `LayoutSumSqr` 在此特化采用 `LayoutInputScaleBias`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L710)

<a id="type-86537699470088-0ff5ff"></a> 坐标到存储偏移的映射 `LayoutSum` 在此特化采用 `LayoutInputScaleBias`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L711)

<a id="type-86537699470088-c190d1"></a> 元素或操作数表示 `ElementMean` 在此特化采用 `ElementInputScaleBias`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L713)

<a id="type-86537699470088-91ee0b"></a> 元素或操作数表示 `ElementVariance` 在此特化采用 `ElementInputScaleBias`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L714)

<a id="type-86537699470088-c69f12"></a> 坐标到存储偏移的映射 `LayoutInputA1` 在此特化采用 `LayoutOutput_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L720)

<a id="type-86537699470088-2defe0"></a> 坐标到存储偏移的映射 `LayoutInputB1` 在此特化采用 `LayoutOutput_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L721)

<a id="type-86537699470088-b5ca20"></a> 坐标到存储偏移的映射 `LayoutOutputC0` 在此特化采用 `LayoutOutput_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L722)

<a id="type-86537699470088-2ec3e4"></a> 坐标到存储偏移的映射 `LayoutOutputC1` 在此特化采用 `LayoutOutput_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L723)

<a id="type-86537699470088-a0b011"></a> 元素或操作数表示 `ElementOutputC0` 在此特化采用 `ElementOutput_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L727)

<a id="type-86537699470088-41b6bb"></a> 元素或操作数表示 `ElementInputB1` 在此特化采用 `ElementInputB0_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L729)

<a id="type-86537699470088-334470"></a> 元素或操作数表示 `ElementInputA1` 在此特化采用 `ElementOutputC0`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L731)

<a id="type-86537699470088-9e4047"></a> 元素或操作数表示 `ElementOutputC1` 在此特化采用 `ElementOutputC0`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L732)

<a id="type-86537699470088-6b5577"></a> 张量引用将元素 `ElementInputA0` 与实际布局 `LayoutInputA0` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L736)

<a id="type-86537699470088-ca3c4f"></a> 张量引用将元素 `ElementInputB0` 与实际布局 `LayoutInputB0` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L737)

<a id="type-86537699470088-504cf0"></a> 张量引用将元素 `ElementOutputC0` 与实际布局 `LayoutOutputC0` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L738)

<a id="type-86537699470088-c3147c"></a> 张量引用将元素 `ElementVariance` 与实际布局 `LayoutSumSqr` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L739)

<a id="type-86537699470088-89aa4a"></a> 张量引用将元素 `ElementMean` 与实际布局 `LayoutSum` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L740)

<a id="type-86537699470088-cc1704"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::EpilogueWithVisitorFromExistingEpilogue< EpilogueVisitor, typename DefaultGemmKernel::Epilogue >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L807)

<a id="type-86537699470088-a30983"></a> 回写路径 `GemmEpilogueFusion` 在此特化采用 `gemm::kernel::GemmWithEpilogueVisitor< typename DefaultGemmKernel::Mma, Epilogue, SwizzleThreadBlock >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L813)

<a id="type-86537699470088-dc9025"></a> 最终 kernel 类型 `ApplyFinalReductionKernel` 在此特化采用 `kernel::ApplyFinalReduction< ElementVariance, ElementMean, ElementLayernormCompute, ElementOutputC0, ThreadblockShape, kIsShiftedVariance >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L819)

<a id="type-617d3a420db5a9"></a> **`GemmLayernormMainloopFusion`**。

<a id="type-617d3a420db5a9-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_layernorm_mainloop_fusion.h#L252)

<a id="type-617d3a420db5a9-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_layernorm_mainloop_fusion.h#L255)

<a id="type-617d3a420db5a9-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_layernorm_mainloop_fusion.h#L260)

<a id="type-617d3a420db5a9-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_layernorm_mainloop_fusion.h#L261)

<a id="type-404ce2fb5ce396"></a> **`GemmLayernormMainloopFusion`**。

<a id="type-404ce2fb5ce396-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_layernorm_mainloop_fusion.h#L252)

<a id="type-404ce2fb5ce396-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_layernorm_mainloop_fusion.h#L255)

<a id="type-404ce2fb5ce396-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_layernorm_mainloop_fusion.h#L260)

<a id="type-404ce2fb5ce396-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_layernorm_mainloop_fusion.h#L261)

<a id="type-d51d97b19132f4"></a> **`GemmLayernormMainloopFusion`**。

<a id="type-d51d97b19132f4-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_layernorm_mainloop_fusion.h#L252)

<a id="type-d51d97b19132f4-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_layernorm_mainloop_fusion.h#L255)

<a id="type-d51d97b19132f4-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_layernorm_mainloop_fusion.h#L260)

<a id="type-d51d97b19132f4-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_layernorm_mainloop_fusion.h#L261)

<a id="type-7e6af107e5bcca"></a> **`GemmLayernormMainloopFusion`**。

<a id="type-7e6af107e5bcca-e4730a"></a> 元素或操作数表示 `ElementScaleBias` 随 `Mma::IteratorVarMean` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_layernorm_mainloop_fusion.h#L78)

<a id="type-7e6af107e5bcca-6ff8cb"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 随 `Mma::IteratorVarMean` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_layernorm_mainloop_fusion.h#L79)

<a id="type-92fcdf0bccc2dc"></a> **`GemmLayernormMainloopFusion`**。

<a id="type-92fcdf0bccc2dc-e4730a"></a> 元素或操作数表示 `ElementScaleBias` 随 `Mma::IteratorVarMean` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemm_layernorm_mainloop_fusion.h#L78)

<a id="type-92fcdf0bccc2dc-6ff8cb"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 随 `Mma::IteratorVarMean` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemm_layernorm_mainloop_fusion.h#L79)

<a id="type-d3f433c271f8c9"></a> **`GemmLayernormMainloopFusion`**。

<a id="type-d3f433c271f8c9-e4730a"></a> 元素或操作数表示 `ElementScaleBias` 随 `Mma::IteratorVarMean` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_layernorm_mainloop_fusion.h#L78)

<a id="type-d3f433c271f8c9-6ff8cb"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 随 `Mma::IteratorVarMean` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_layernorm_mainloop_fusion.h#L79)

<a id="type-0be4e59dd59fed"></a> **`GemmOperation3xBase`**。

<a id="type-0be4e59dd59fed-6b068d"></a> 坐标步长 `StrideIndex` 随 `Operator::LayoutA` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L72)

<a id="type-452fb6bb2368bf"></a> **`GemmOperation3xBase`**。

<a id="type-452fb6bb2368bf-6b068d"></a> 坐标步长 `StrideIndex` 随 `Operator::LayoutA` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L72)

<a id="type-cb6322fb829156"></a> **`GemmOperation3xBase`**。

<a id="type-cb6322fb829156-6b068d"></a> 坐标步长 `StrideIndex` 随 `Operator::LayoutA` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L72)

<a id="type-24cb3fcee85b81"></a> **`GemmOperation3xBase`**。

<a id="type-24cb3fcee85b81-6b068d"></a> 坐标步长 `StrideIndex` 随 `Operator::LayoutA` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L72)

<a id="type-762f03c5f7ee99"></a> **`GemmOperationBase`**。

<a id="type-762f03c5f7ee99-6b068d"></a> 坐标步长 `StrideIndex` 随 `Operator::LayoutA` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation.h#L70)

<a id="type-b64888576107c5"></a> **`GemmOperationBase`**。

<a id="type-b64888576107c5-6b068d"></a> 坐标步长 `StrideIndex` 随 `Operator::LayoutA` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation.h#L70)

<a id="type-e3b3fe71a13ad3"></a> **`GemmParams`**。

<a id="type-e3b3fe71a13ad3-5270a6"></a> 矩阵乘加路径 `MmaIteratorParams` 随 `cutlass::transform::threadblock` 的关联类型 `PredicatedTileAccessIteratorParams` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemm_params.h#L66)

<a id="type-e3b3fe71a13ad3-991159"></a> 回写路径 `EpilogueIteratorParams` 随 `cutlass::epilogue::threadblock` 的关联类型 `PredicatedTileIteratorParams` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemm_params.h#L67)

<a id="type-e2f09c1cdf5515"></a> **`GemmParams`**。

<a id="type-e2f09c1cdf5515-5270a6"></a> 矩阵乘加路径 `MmaIteratorParams` 随 `cutlass::transform::threadblock` 的关联类型 `PredicatedTileAccessIteratorParams` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_params.h#L66)

<a id="type-e2f09c1cdf5515-991159"></a> 回写路径 `EpilogueIteratorParams` 随 `cutlass::epilogue::threadblock` 的关联类型 `PredicatedTileIteratorParams` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_params.h#L67)

<a id="type-96407a49d2d261"></a> **`GemmParams`**。

<a id="type-96407a49d2d261-5270a6"></a> 矩阵乘加路径 `MmaIteratorParams` 随 `cutlass::transform::threadblock` 的关联类型 `PredicatedTileAccessIteratorParams` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_params.h#L66)

<a id="type-96407a49d2d261-991159"></a> 回写路径 `EpilogueIteratorParams` 随 `cutlass::epilogue::threadblock` 的关联类型 `PredicatedTileIteratorParams` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_params.h#L67)

<a id="type-78bc4d2364aef2"></a> **`GemmReferenceOperation`**。

<a id="type-78bc4d2364aef2-b51b96"></a> 张量引用将元素 `ElementA` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_reference_operation.h#L80)

<a id="type-78bc4d2364aef2-11398d"></a> 张量引用将元素 `ElementB` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_reference_operation.h#L84)

<a id="type-78bc4d2364aef2-5829d2"></a> 元素或操作数表示 `NonVoidElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>, ElementD, ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_reference_operation.h#L89)

<a id="type-78bc4d2364aef2-452599"></a> 张量引用将元素 `NonVoidElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_reference_operation.h#L90)

<a id="type-78bc4d2364aef2-de5b88"></a> 张量引用将元素 `ElementD` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_reference_operation.h#L91)

<a id="type-38231c46e33b3c"></a> **`GemmReferenceOperation`**。

<a id="type-38231c46e33b3c-b51b96"></a> 张量引用将元素 `ElementA` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_reference_operation.h#L80)

<a id="type-38231c46e33b3c-11398d"></a> 张量引用将元素 `ElementB` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_reference_operation.h#L84)

<a id="type-38231c46e33b3c-5829d2"></a> 元素或操作数表示 `NonVoidElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>, ElementD, ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_reference_operation.h#L89)

<a id="type-38231c46e33b3c-452599"></a> 张量引用将元素 `NonVoidElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_reference_operation.h#L90)

<a id="type-38231c46e33b3c-de5b88"></a> 张量引用将元素 `ElementD` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_reference_operation.h#L91)

<a id="type-5f9119b5c1b8d6"></a> **`GemmReferenceOperation`**。

<a id="type-5f9119b5c1b8d6-b51b96"></a> 张量引用将元素 `ElementA` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_reference_operation.h#L80)

<a id="type-5f9119b5c1b8d6-11398d"></a> 张量引用将元素 `ElementB` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_reference_operation.h#L84)

<a id="type-5f9119b5c1b8d6-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_reference_operation.h#L89)

<a id="type-5f9119b5c1b8d6-de5b88"></a> 张量引用将元素 `ElementD` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_reference_operation.h#L90)

<a id="type-54017c81da2e51"></a> **`GemmShape`**。

<a id="type-54017c81da2e51-5d6923"></a> `GemmShapeTranspose` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kN, Shape::kM, Shape::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm_coord.h#L80)

<a id="type-32a79978fba7eb"></a> **`GemmShape`**。

<a id="type-32a79978fba7eb-5d6923"></a> `GemmShapeTranspose` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kN, Shape::kM, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm_coord.h#L80)

<a id="type-23aadc87865b68"></a> **`GemmShape`**。

<a id="type-23aadc87865b68-5d6923"></a> `GemmShapeTranspose` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kN, Shape::kM, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm_coord.h#L80)

<a id="type-f063b4475c86a0"></a> **`GemmSimt`**。

<a id="type-f063b4475c86a0-b5668a"></a> 访问器类型与遍历方向 `AccumulatorTileIterator` 在此特化采用 `epilogue::warp::TileIteratorSimtCanonical< typename MmaWarp::Shape, typename MmaWarp::ThreadMma, float, layout::RowMajor, typename MmaWarp::Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/20_simt_canonical/simt_canonical.cu#L120)

<a id="type-f063b4475c86a0-89f35e"></a> 所引用的元素和地址布局 `TensorRefA` 随 `MmaWarp::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/20_simt_canonical/simt_canonical.cu#L128)

<a id="type-f063b4475c86a0-45fdc1"></a> 所引用的元素和地址布局 `TensorRefB` 随 `MmaWarp::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/20_simt_canonical/simt_canonical.cu#L129)

<a id="type-f063b4475c86a0-3588c5"></a> 所引用的元素和地址布局 `TensorRefC` 随 `AccumulatorTileIterator` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/20_simt_canonical/simt_canonical.cu#L130)

<a id="type-706cd1db609b99"></a> **`GemmSimt`**。

<a id="type-706cd1db609b99-b5668a"></a> 访问器类型与遍历方向 `AccumulatorTileIterator` 在此特化采用 `epilogue::warp::TileIteratorSimtCanonical< typename MmaWarp::Shape, typename MmaWarp::ThreadMma, float, layout::RowMajor, typename MmaWarp::Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/20_simt_canonical/simt_canonical.cu#L120)

<a id="type-706cd1db609b99-89f35e"></a> 所引用的元素和地址布局 `TensorRefA` 随 `MmaWarp::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/20_simt_canonical/simt_canonical.cu#L128)

<a id="type-706cd1db609b99-45fdc1"></a> 所引用的元素和地址布局 `TensorRefB` 随 `MmaWarp::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/20_simt_canonical/simt_canonical.cu#L129)

<a id="type-706cd1db609b99-3588c5"></a> 所引用的元素和地址布局 `TensorRefC` 随 `AccumulatorTileIterator` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/20_simt_canonical/simt_canonical.cu#L130)

<a id="type-feee0418d66d4e"></a> **`GemmSoftmax`**。

<a id="type-feee0418d66d4e-e69392"></a> 元素或操作数表示 `ElementSoft` 在此特化采用 `ElementSoftmax_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L331)

<a id="type-feee0418d66d4e-c722b7"></a> 元素或操作数表示 `ElementSoftmaxCompute` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L332)

<a id="type-feee0418d66d4e-5e868f"></a> 坐标到存储偏移的映射 `LayoutN` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L344)

<a id="type-feee0418d66d4e-6f4f98"></a> 坐标到存储偏移的映射 `LayoutS` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L345)

<a id="type-feee0418d66d4e-a85c32"></a> 坐标到存储偏移的映射 `LayoutSoft` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L346)

<a id="type-feee0418d66d4e-b51b96"></a> 张量引用将元素 `ElementA` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L348)

<a id="type-feee0418d66d4e-11398d"></a> 张量引用将元素 `ElementB` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L349)

<a id="type-feee0418d66d4e-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L350)

<a id="type-feee0418d66d4e-f838c1"></a> 张量引用将元素 `ElementNorm` 与实际布局 `LayoutN` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L351)

<a id="type-feee0418d66d4e-b4c413"></a> 张量引用将元素 `ElementSum` 与实际布局 `LayoutS` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L352)

<a id="type-feee0418d66d4e-fa44a9"></a> 张量引用将元素 `ElementSoft` 与实际布局 `LayoutSoft` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L353)

<a id="type-feee0418d66d4e-cc1704"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::EpilogueWithVisitorFromExistingEpilogue< EpilogueVisitor, typename DefaultGemmKernel::Epilogue >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L411)

<a id="type-feee0418d66d4e-7fce0b"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `gemm::kernel::GemmWithEpilogueVisitor< typename DefaultGemmKernel::Mma, Epilogue, ThreadblockSwizzle >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L417)

<a id="type-feee0418d66d4e-5562d7"></a> 最终 kernel 类型 `SoftmaxApplyKernel` 在此特化采用 `kernel::ApplySoftmax< ElementC, ElementNorm, ElementSum, ElementSoft, ElementSoftmaxCompute, AlignmentSoftmax, ApplyShape >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L424)

<a id="type-feee0418d66d4e-d2f24c"></a> 最终 kernel 类型 `ApplyFinalReductionKernel` 在此特化采用 `reduction::kernel::ApplySoftmaxFinalReduction< ElementNorm, ElementSum, ElementSoftmaxCompute, ThreadblockShape >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L434)

<a id="type-e1b3888daabc2a"></a> **`GemmSoftmax`**。

<a id="type-e1b3888daabc2a-e69392"></a> 元素或操作数表示 `ElementSoft` 在此特化采用 `ElementSoftmax_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L331)

<a id="type-e1b3888daabc2a-c722b7"></a> 元素或操作数表示 `ElementSoftmaxCompute` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L332)

<a id="type-e1b3888daabc2a-5e868f"></a> 坐标到存储偏移的映射 `LayoutN` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L344)

<a id="type-e1b3888daabc2a-6f4f98"></a> 坐标到存储偏移的映射 `LayoutS` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L345)

<a id="type-e1b3888daabc2a-a85c32"></a> 坐标到存储偏移的映射 `LayoutSoft` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L346)

<a id="type-e1b3888daabc2a-b51b96"></a> 张量引用将元素 `ElementA` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L348)

<a id="type-e1b3888daabc2a-11398d"></a> 张量引用将元素 `ElementB` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L349)

<a id="type-e1b3888daabc2a-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L350)

<a id="type-e1b3888daabc2a-f838c1"></a> 张量引用将元素 `ElementNorm` 与实际布局 `LayoutN` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L351)

<a id="type-e1b3888daabc2a-b4c413"></a> 张量引用将元素 `ElementSum` 与实际布局 `LayoutS` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L352)

<a id="type-e1b3888daabc2a-fa44a9"></a> 张量引用将元素 `ElementSoft` 与实际布局 `LayoutSoft` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L353)

<a id="type-e1b3888daabc2a-cc1704"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::EpilogueWithVisitorFromExistingEpilogue< EpilogueVisitor, typename DefaultGemmKernel::Epilogue >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L411)

<a id="type-e1b3888daabc2a-7fce0b"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `gemm::kernel::GemmWithEpilogueVisitor< typename DefaultGemmKernel::Mma, Epilogue, ThreadblockSwizzle >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L417)

<a id="type-e1b3888daabc2a-5562d7"></a> 最终 kernel 类型 `SoftmaxApplyKernel` 在此特化采用 `kernel::ApplySoftmax< ElementC, ElementNorm, ElementSum, ElementSoft, ElementSoftmaxCompute, AlignmentSoftmax, ApplyShape >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L424)

<a id="type-e1b3888daabc2a-d2f24c"></a> 最终 kernel 类型 `ApplyFinalReductionKernel` 在此特化采用 `reduction::kernel::ApplySoftmaxFinalReduction< ElementNorm, ElementSum, ElementSoftmaxCompute, ThreadblockShape >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L434)

<a id="type-41315649fe7744"></a> **`GemmSparseUniversalWithAbsmax`**。

<a id="type-41315649fe7744-1f9c80"></a> 元素或操作数表示 `ElementAux` 随 `Epilogue::AuxOutputTileIterator` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_sparse_universal_with_absmax.h#L89)

<a id="type-41315649fe7744-4dd848"></a> 坐标到存储偏移的映射 `LayoutAux` 随 `Epilogue::AuxOutputTileIterator` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_sparse_universal_with_absmax.h#L90)

<a id="type-9df5de42de6f29"></a> **`GemmSparseUniversalWithAbsmax`**。

<a id="type-9df5de42de6f29-1f9c80"></a> 元素或操作数表示 `ElementAux` 随 `Epilogue::AuxOutputTileIterator` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_sparse_universal_with_absmax.h#L89)

<a id="type-9df5de42de6f29-4dd848"></a> 坐标到存储偏移的映射 `LayoutAux` 随 `Epilogue::AuxOutputTileIterator` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_sparse_universal_with_absmax.h#L90)

<a id="type-536f2152ad2d2e"></a> **`GemmSplitKParallel`**。

<a id="type-536f2152ad2d2e-2dc563"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< MatrixShape<4, 32 * EpilogueOutputOp::kCount>, EpilogueOutputOp, ReductionOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_splitk_parallel.h#L176)

<a id="type-e542f77a9daf4d"></a> **`GemmSplitKParallel`**。

<a id="type-e542f77a9daf4d-2dc563"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< MatrixShape<4, 32 * EpilogueOutputOp::kCount>, EpilogueOutputOp, ReductionOp >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_splitk_parallel.h#L176)

<a id="type-df2f95af8e77ae"></a> **`GemmSplitKParallel`**。

<a id="type-df2f95af8e77ae-2dc563"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< MatrixShape<4, 32 * EpilogueOutputOp::kCount>, EpilogueOutputOp, ReductionOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_splitk_parallel.h#L176)

<a id="type-873d9a75ebe3f0"></a> **`GemmSplitKParallel`**。

<a id="type-873d9a75ebe3f0-2dc563"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< MatrixShape<4, 32 * EpilogueOutputOp::kCount>, EpilogueOutputOp, ReductionOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_splitk_parallel.h#L176)

<a id="type-ee9f546f77f5c3"></a> **`GemmTensorOp`**。

<a id="type-ee9f546f77f5c3-6003f8"></a> `WarpShape` 的M/N/K 形状在该实例绑定为 `GemmShape< ((Shape::kM + InstructionShape::kM - 1) / InstructionShape::kM) * InstructionShape::kM, ((Shape::kN + InstructionShape::kN - 1) / InstructionShape::kN) * InstructionShape::kN, InstructionShape::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/19_tensorop_canonical/tensorop_canonical.cu#L89)

<a id="type-ee9f546f77f5c3-2bd6b3"></a> 访问器类型与遍历方向 `AccumulatorTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOpCanonical< typename MmaWarp::Shape, InstructionShape, double, layout::RowMajor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/19_tensorop_canonical/tensorop_canonical.cu#L119)

<a id="type-ee9f546f77f5c3-89f35e"></a> 所引用的元素和地址布局 `TensorRefA` 随 `MmaWarp::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/19_tensorop_canonical/tensorop_canonical.cu#L126)

<a id="type-ee9f546f77f5c3-45fdc1"></a> 所引用的元素和地址布局 `TensorRefB` 随 `MmaWarp::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/19_tensorop_canonical/tensorop_canonical.cu#L127)

<a id="type-ee9f546f77f5c3-3588c5"></a> 所引用的元素和地址布局 `TensorRefC` 随 `AccumulatorTileIterator` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/19_tensorop_canonical/tensorop_canonical.cu#L128)

<a id="type-eaf858ab5055f9"></a> **`GemmTensorOp`**。

<a id="type-eaf858ab5055f9-6003f8"></a> `WarpShape` 的M/N/K 形状在该实例绑定为 `GemmShape< ((Shape::kM + InstructionShape::kM - 1) / InstructionShape::kM) * InstructionShape::kM, ((Shape::kN + InstructionShape::kN - 1) / InstructionShape::kN) * InstructionShape::kN, InstructionShape::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/19_tensorop_canonical/tensorop_canonical.cu#L89)

<a id="type-eaf858ab5055f9-2bd6b3"></a> 访问器类型与遍历方向 `AccumulatorTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOpCanonical< typename MmaWarp::Shape, InstructionShape, double, layout::RowMajor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/19_tensorop_canonical/tensorop_canonical.cu#L119)

<a id="type-eaf858ab5055f9-89f35e"></a> 所引用的元素和地址布局 `TensorRefA` 随 `MmaWarp::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/19_tensorop_canonical/tensorop_canonical.cu#L126)

<a id="type-eaf858ab5055f9-45fdc1"></a> 所引用的元素和地址布局 `TensorRefB` 随 `MmaWarp::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/19_tensorop_canonical/tensorop_canonical.cu#L127)

<a id="type-eaf858ab5055f9-3588c5"></a> 所引用的元素和地址布局 `TensorRefC` 随 `AccumulatorTileIterator` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/19_tensorop_canonical/tensorop_canonical.cu#L128)

<a id="type-8e35e3c0d7cf6f"></a> **`GemmUniversal`**。

<a id="type-8e35e3c0d7cf6f-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal.h#L299)

<a id="type-8e35e3c0d7cf6f-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal.h#L302)

<a id="type-8e35e3c0d7cf6f-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal.h#L305)

<a id="type-8e35e3c0d7cf6f-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal.h#L306)

<a id="type-3312bc0567c82c"></a> **`GemmUniversal`**。

<a id="type-3312bc0567c82c-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal.h#L300)

<a id="type-3312bc0567c82c-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal.h#L303)

<a id="type-3312bc0567c82c-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal.h#L306)

<a id="type-3312bc0567c82c-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal.h#L307)

<a id="type-36b49accc65980"></a> **`GemmUniversal`**。

<a id="type-36b49accc65980-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal.h#L300)

<a id="type-36b49accc65980-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal.h#L303)

<a id="type-36b49accc65980-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal.h#L306)

<a id="type-36b49accc65980-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal.h#L307)

<a id="type-207863a0a4adf0"></a> **`GemmUniversal`**。

<a id="type-207863a0a4adf0-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal.h#L300)

<a id="type-207863a0a4adf0-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal.h#L303)

<a id="type-207863a0a4adf0-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal.h#L306)

<a id="type-207863a0a4adf0-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal.h#L307)

<a id="type-d4e8cd0ca8468e"></a> **`GemmUniversal3xOperation::update_arguments_`**。

<a id="type-d4e8cd0ca8468e-c2e62e"></a> 主循环路径 `MainloopPolicy` 随 `CollectiveMainloop` 的关联类型 `DispatchPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L440)

<a id="type-c2efbcb0d93992"></a> **`GemmUniversal3xOperation::update_arguments_`**。

<a id="type-c2efbcb0d93992-c2e62e"></a> 主循环路径 `MainloopPolicy` 随 `CollectiveMainloop` 的关联类型 `DispatchPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L428)

<a id="type-1da0f714edb9e0"></a> **`GemmUniversal3xOperation::update_arguments_`**。

<a id="type-1da0f714edb9e0-c2e62e"></a> 主循环路径 `MainloopPolicy` 随 `CollectiveMainloop` 的关联类型 `DispatchPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L443)

<a id="type-e312e404196503"></a> **`GemmUniversal3xOperation::update_arguments_`**。

<a id="type-e312e404196503-c2e62e"></a> 主循环路径 `MainloopPolicy` 随 `CollectiveMainloop` 的关联类型 `DispatchPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L428)

<a id="type-e975a0ceb039af"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_mixed_dtype_mainloop_(MainloopPolicy{}))`。

<a id="type-e975a0ceb039af-485562"></a> 元素或操作数表示 `ElementWide` 在此特化采用 `std::conditional_t<wider_operand == Sm90MixedInputWiderOperand::A, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L453)

<a id="type-e975a0ceb039af-f86060"></a> 元素或操作数表示 `ElementNarrow` 在此特化采用 `std::conditional_t<wider_operand == Sm90MixedInputWiderOperand::A, ElementB, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L454)

<a id="type-e975a0ceb039af-3ee17b"></a> `MmaAtomShape` 的坐标映射在该实例绑定为 `Layout<Shape<_1,Int<NumShuffleAtoms>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L565)

<a id="type-e975a0ceb039af-fed6e9"></a> 坐标到存储偏移的映射 `LayoutAtomQuant` 在此特化采用 `decltype(compute_memory_reordering_atom<ElementWide, MmaAtomShape, ValueShuffle>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L566)

<a id="type-5aa6d629012724"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (has_scale)`。

<a id="type-5aa6d629012724-ca5b07"></a> 元素或操作数表示 `ElementScaleMainloop` 随 `CollectiveMainloop` 的关联类型 `ElementScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L473)

<a id="type-5aa6d629012724-518170"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `typename UnderlyingElement<typename CollectiveMainloop::ElementScale>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L474)

<a id="type-5aa6d629012724-478bb3"></a> 坐标步长 `StrideS` 随 `CollectiveMainloop` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L475)

<a id="type-5aa6d629012724-ba7146"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `std::conditional_t< has_zero, typename CollectiveMainloop::ElementZero, ElementScale >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L477)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
