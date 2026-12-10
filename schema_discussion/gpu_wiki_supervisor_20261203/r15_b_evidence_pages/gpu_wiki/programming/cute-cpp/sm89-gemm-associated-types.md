# SM89 gemm · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-bcf1ae6988957c"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_F16_SM89_SUPPORTED)`。

<a id="type-bcf1ae6988957c-fc4f90"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `ElementOutput`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_f8nhwc_f8nhwc_f8nhwc_tensor_op_f16_sm89.cu#L62)

<a id="type-baa8ebd9dc9cd6"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_F16_SM89_SUPPORTED)`。

<a id="type-baa8ebd9dc9cd6-fc4f90"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `ElementOutput`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f8t_f8n_f8t_tensor_op_f16_sm89.cu#L65)

<a id="type-baa8ebd9dc9cd6-0ded53"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f8t_f8n_f8t_tensor_op_f16_sm89.cu#L298)

<a id="type-baa8ebd9dc9cd6-9a1052"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f8t_f8n_f8t_tensor_op_f16_sm89.cu#L401)

<a id="type-1b1680c5084ac2"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_F16_SM89_SUPPORTED)`。

<a id="type-1b1680c5084ac2-fc4f90"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `ElementOutput`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f8t_f8n_f8t_tensor_op_f16_sm89.cu#L65)

<a id="type-1b1680c5084ac2-0ded53"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f8t_f8n_f8t_tensor_op_f16_sm89.cu#L298)

<a id="type-1b1680c5084ac2-9a1052"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f8t_f8n_f8t_tensor_op_f16_sm89.cu#L401)

<a id="type-59066f20baa2cc"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_F16_SM89_SUPPORTED)`。

<a id="type-59066f20baa2cc-fc4f90"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `ElementOutput`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_f8nhwc_f8nhwc_f8nhwc_tensor_op_f16_sm89.cu#L62)

<a id="type-9b2638bc27dd6e"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_F32_SM89_SUPPORTED)`。

<a id="type-9b2638bc27dd6e-fc4f90"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `ElementOutput`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f8t_f8n_f8t_tensor_op_f32_sm89.cu#L65)

<a id="type-9b2638bc27dd6e-0ded53"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f8t_f8n_f8t_tensor_op_f32_sm89.cu#L298)

<a id="type-9b2638bc27dd6e-9a1052"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f8t_f8n_f8t_tensor_op_f32_sm89.cu#L401)

<a id="type-1a1346cee0b8b4"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_F32_SM89_SUPPORTED)`。

<a id="type-1a1346cee0b8b4-fc4f90"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `ElementOutput`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f8t_f8n_f8t_tensor_op_f32_sm89.cu#L65)

<a id="type-1a1346cee0b8b4-0ded53"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f8t_f8n_f8t_tensor_op_f32_sm89.cu#L298)

<a id="type-1a1346cee0b8b4-9a1052"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f8t_f8n_f8t_tensor_op_f32_sm89.cu#L401)

<a id="type-0404ae2c33734a"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_F32_SM89_SUPPORTED)`。

<a id="type-0404ae2c33734a-fc4f90"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `ElementOutput`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_f8nhwc_f8nhwc_f8nhwc_tensor_op_f32_sm89.cu#L62)

<a id="type-f191fbd93c12d3"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_F32_SM89_SUPPORTED)`。

<a id="type-f191fbd93c12d3-fc4f90"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `ElementOutput`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_f8nhwc_f8nhwc_f8nhwc_tensor_op_f32_sm89.cu#L62)

<a id="type-f427b67dabbe4e"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_SPARSE_MMA_F32_SM89_SUPPORTED)`。

<a id="type-f427b67dabbe4e-fc4f90"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `ElementOutput`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f8t_f8n_f8t_tensor_op_f32_sparse_sm89.cu#L65)

<a id="type-f427b67dabbe4e-0ded53"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f8t_f8n_f8t_tensor_op_f32_sparse_sm89.cu#L332)

<a id="type-f427b67dabbe4e-9a1052"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f8t_f8n_f8t_tensor_op_f32_sparse_sm89.cu#L435)

<a id="type-052c94490db9d4"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_SPARSE_MMA_F32_SM89_SUPPORTED)`。

<a id="type-052c94490db9d4-fc4f90"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `ElementOutput`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f8t_f8n_f8t_tensor_op_f32_sparse_sm89.cu#L65)

<a id="type-052c94490db9d4-0ded53"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f8t_f8n_f8t_tensor_op_f32_sparse_sm89.cu#L332)

<a id="type-052c94490db9d4-9a1052"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f8t_f8n_f8t_tensor_op_f32_sparse_sm89.cu#L435)

<a id="type-a5c01e4aecbfbb"></a> **`AdaBlockwiseGemmTraits`**。

<a id="type-a5c01e4aecbfbb-5b5eb3"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `ElementType`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L117)

<a id="type-a5c01e4aecbfbb-b6f665"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `float`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L120)

<a id="type-a5c01e4aecbfbb-e8bc22"></a> `TileShape` 的形状在该实例绑定为 `Shape<Int<kTileM>, Int<kTileN>, Int<kTileK>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L131)

<a id="type-a5c01e4aecbfbb-41eac9"></a> `ScaleGranularity` 的形状在该实例绑定为 `Shape<Int<ScaleGranularityM>, Int<ScaleGranularityN>, Int<ScaleGranularityK>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L143)

<a id="type-a5c01e4aecbfbb-b254ce"></a> `ScalePerTileShape` 的形状在该实例绑定为 `Shape<Int<ScaleMsPerTile>, Int<ScaleNsPerTile>, Int<ScaleKsPerTile>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L145)

<a id="type-a5c01e4aecbfbb-c4806b"></a> 矩阵原子类型 `MMA_Atom` 在此特化采用 `MMA_Atom<SM89_16x8x32_F32F8F8F32_TN>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L154)

<a id="type-a5c01e4aecbfbb-b4ca80"></a> `AtomLayoutMNK` 的坐标映射在该实例绑定为 `Layout<Shape<_2, _2, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L155)

<a id="type-a5c01e4aecbfbb-1bde4c"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA<MMA_Atom, AtomLayoutMNK, PermutationMNK>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L157)

<a id="type-a5c01e4aecbfbb-6e8584"></a> 全局搬运的 tile 映射 `GmemTiledCopyLoad` 在此特化采用 `decltype(make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, ElementInput>{}, Layout<Shape<_16, _8>, Stride<_8, _1>>{}, Layout<Shape<_1, _16>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L160)

<a id="type-a5c01e4aecbfbb-a39fbf"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `GmemTiledCopyLoad`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L164)

<a id="type-a5c01e4aecbfbb-a69769"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `GmemTiledCopyLoad`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L165)

<a id="type-a5c01e4aecbfbb-1a459a"></a> 坐标到存储偏移的映射 `SmemAtomLayoutLoad` 在此特化采用 `decltype(composition(Swizzle<3, 4, 3>{}, Layout<Shape<_16, _128>, Stride<_128, _1>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L168)

<a id="type-a5c01e4aecbfbb-f60f96"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape(SmemAtomLayoutLoad{}, Shape<Int<kTileM>, Int<kTileK>, Int<Stages>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L170)

<a id="type-a5c01e4aecbfbb-210670"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape(SmemAtomLayoutLoad{}, Shape<Int<kTileN>, Int<kTileK>, Int<Stages>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L172)

<a id="type-a5c01e4aecbfbb-73c4b1"></a> 坐标到存储偏移的映射 `SmemAtomLayoutStore` 在此特化采用 `decltype(composition( Swizzle<3, 3, 3>{}, Layout<Shape<_8, Shape<_8, _8>>, Stride<_8, Stride<_1, _64>>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L180)

<a id="type-a5c01e4aecbfbb-060da3"></a> 共享内存映射 `SmemLayoutO` 在此特化采用 `decltype(tile_to_shape(SmemAtomLayoutStore{}, Shape<Int<kTileM>, Int<kTileN>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L184)

<a id="type-a5c01e4aecbfbb-0cc7d0"></a> 拷贝操作或分片 `TiledCopyS2G` 在此特化采用 `decltype(make_tiled_copy(SmemCopyAtomS2R{}, Layout<Shape<_16, _8>, Stride<_8, _1>>{}, Layout<Shape<_1, _8>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L193)

<a id="type-a5c01e4aecbfbb-38e525"></a> 拷贝操作或分片 `GmemCopyAtomScale` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementBlockScale>, ElementBlockScale>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L198)

<a id="type-a5c01e4aecbfbb-61717f"></a> `GmemLayoutTVSFA` 的坐标映射在该实例绑定为 `Layout<Shape<Shape<Int<ScaleMsPerTile>, Int<kThreadCount / ScaleMsPerTile>>, Shape<_1, _1>>, Stride<Stride<_1, _0>, Stride<_1, _1>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L200)

<a id="type-a5c01e4aecbfbb-37c76f"></a> `GmemTileShapeSFA` 的形状在该实例绑定为 `Shape<Int<ScaleMsPerTile>, Int<ScaleKsPerTile>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L203)

<a id="type-a5c01e4aecbfbb-3acb04"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(make_tiled_copy_impl(GmemCopyAtomScale{}, GmemLayoutTVSFA{}, GmemTileShapeSFA{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L204)

<a id="type-a5c01e4aecbfbb-b69594"></a> `GmemLayoutTVSFB` 的坐标映射在该实例绑定为 `Layout<Shape<Shape<_32, _4>, Shape<_1, _1>>, Stride<Stride<_0, _0>, Stride<_1, _1>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L207)

<a id="type-a5c01e4aecbfbb-81eb8c"></a> `GmemTileShapeSFB` 的形状在该实例绑定为 `Shape<Int<ScaleNsPerTile>, Int<ScaleKsPerTile>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L209)

<a id="type-a5c01e4aecbfbb-a0f830"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(make_tiled_copy_impl(GmemCopyAtomScale{}, GmemLayoutTVSFB{}, GmemTileShapeSFB{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L210)

<a id="type-a5c01e4aecbfbb-2fad1c"></a> 共享内存拷贝 `SmemCopyAtomScale` 在此特化采用 `Copy_Atom<UniversalCopy<ElementBlockScale>, ElementBlockScale>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L214)

<a id="type-a5c01e4aecbfbb-eae272"></a> `SmemLayoutTVSFA` 的坐标映射在该实例绑定为 `Layout<Shape<Shape<_4, _8, _2, _2>, Shape<_2>>, Stride<Stride<_0, _1, _16, _0>, Stride<_8, _0>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L215)

<a id="type-a5c01e4aecbfbb-d7fd92"></a> `SmemTileShapeSFA` 的形状在该实例绑定为 `Shape<Int<kMmaPermM>, _1>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L217)

<a id="type-a5c01e4aecbfbb-616b2c"></a> 拷贝操作或分片 `SmemTiledCopySFA` 在此特化采用 `decltype(make_tiled_copy_impl(SmemCopyAtomScale{}, SmemLayoutTVSFA{}, SmemTileShapeSFA{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L218)

<a id="type-a5c01e4aecbfbb-d9435f"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(tile_to_shape( make_layout(SmemTileShapeSFA{}), make_shape(shape<0>(ScalePerTileShape{}), shape<2>(ScalePerTileShape{}), Int<Stages>{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L221)

<a id="type-a5c01e4aecbfbb-333632"></a> `SmemLayoutTVSFB` 的坐标映射在该实例绑定为 `Layout<Shape<Shape<_4, _8, _2, _2>, Shape<_1>>, Stride<Stride<_0, _0, _0, _0>, Stride<_0, _0>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L226)

<a id="type-a5c01e4aecbfbb-8e7b4b"></a> `SmemTileShapeSFB` 的形状在该实例绑定为 1×1。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L228)

<a id="type-a5c01e4aecbfbb-1a592e"></a> 拷贝操作或分片 `SmemTiledCopySFB` 在此特化采用 `decltype(make_tiled_copy_impl(SmemCopyAtomScale{}, SmemLayoutTVSFB{}, SmemTileShapeSFB{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L229)

<a id="type-a5c01e4aecbfbb-30205d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(tile_to_shape( make_layout(SmemTileShapeSFB{}), make_shape(shape<1>(ScalePerTileShape{}), shape<2>(ScalePerTileShape{}), Int<Stages>{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L232)

<a id="type-dcf6d06b7d733e"></a> **`DefaultGemm_TensorOp_MMA<cute::bfloat16_t, cutlass::arch::Sm80>`**。

<a id="type-dcf6d06b7d733e-7f80d4"></a> 矩阵原子类型 `MMA_Atom_Arch` 在此特化采用 `MMA_Atom<SM80_16x8x16_F32BF16BF16F32_TN>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L99)

<a id="type-dcf6d06b7d733e-bc91c3"></a> `ThreadLayoutMNK` 的坐标映射在该实例绑定为 `Layout<Shape<_2, _2, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L100)

<a id="type-dcf6d06b7d733e-9d83e8"></a> 坐标到存储偏移的映射 `ValLayoutMNK` 在此特化采用 `Tile<_32, _32, _16>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L101)

<a id="type-dcf6d06b7d733e-3a53b4"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA<MMA_Atom_Arch, ThreadLayoutMNK, ValLayoutMNK>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L102)

<a id="type-570b09cdaf3306"></a> **`DefaultGemm_TensorOp_MMA<cute::float_e4m3_t, cutlass::arch::Sm89>`**。

<a id="type-570b09cdaf3306-477a08"></a> 矩阵原子类型 `MMA_Atom_Arch` 在此特化采用 `MMA_Atom<SM89_16x8x32_F32F8F8F32_TN>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L108)

<a id="type-570b09cdaf3306-bc91c3"></a> `ThreadLayoutMNK` 的坐标映射在该实例绑定为 `Layout<Shape<_2, _2, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L109)

<a id="type-570b09cdaf3306-7360b3"></a> 坐标到存储偏移的映射 `ValLayoutMNK` 在此特化采用 `Tile<_32, _32, _32>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L110)

<a id="type-570b09cdaf3306-3a53b4"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA<MMA_Atom_Arch, ThreadLayoutMNK, ValLayoutMNK>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L111)

[返回SM89 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-0a39aaedc)
