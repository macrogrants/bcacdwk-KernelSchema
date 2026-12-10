# PORTABLE gemm · 构建器与关联类型（5）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-bf34f6f82173e3"></a> **`ColumnMajor`**。

<a id="type-bf34f6f82173e3-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L168)

<a id="type-8d077f35990db0"></a> **`ColumnMajor`**。

<a id="type-8d077f35990db0-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L178)

<a id="type-8a50e3a5aea4e8"></a> **`ColumnMajorBlockLinear`**。

<a id="type-8a50e3a5aea4e8-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L1011)

<a id="type-761f5dfb183d71"></a> **`ColumnMajorBlockLinear`**。

<a id="type-761f5dfb183d71-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L1021)

<a id="type-be78bff0ca4a3d"></a> **`ColumnMajorInterleaved`**。

<a id="type-be78bff0ca4a3d-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L369)

<a id="type-966824639e9c3d"></a> **`ColumnMajorInterleaved`**。

<a id="type-966824639e9c3d-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L379)

<a id="type-5de59ee3516cad"></a> **`ConstViewEngine`**。

<a id="type-5de59ee3516cad-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/tensor_impl.hpp#L124)

<a id="type-853b3b9ad772d7"></a> **`ConstViewEngine`**。

<a id="type-853b3b9ad772d7-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/tensor_impl.hpp#L124)

<a id="type-6d428bacebb19f"></a> **`ConstViewEngine`**。

<a id="type-6d428bacebb19f-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/tensor.hpp#L96)

<a id="type-3a372932638fa6"></a> **`ContiguousMatrix`**。

<a id="type-3a372932638fa6-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L481)

<a id="type-7680852b114ebf"></a> **`ContiguousMatrix`**。

<a id="type-7680852b114ebf-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L491)

<a id="type-eddd64e7a59786"></a> **`ContractionKernel`**。

<a id="type-eddd64e7a59786-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/kernel/thread/contraction.hpp#L50)

<a id="type-eddd64e7a59786-c114b8"></a> 元素或操作数表示 `ElementAccum` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/kernel/thread/contraction.hpp#L51)

<a id="type-eddd64e7a59786-ee9f74"></a> 回写路径 `EpilogueThread` 在此特化采用 `epilogue::thread::LinearCombination<ElementC, 1, ElementAccum, ElementScalar>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/kernel/thread/contraction.hpp#L52)

<a id="type-eddd64e7a59786-61c974"></a> 回写路径 `CollectiveEpilogue` 在此特化采用 `epilogue::collective::detail::Sm90TmaWarpSpecializedAdapter<EpilogueOutputOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/kernel/thread/contraction.hpp#L118)

<a id="type-eddd64e7a59786-c6d46d"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/kernel/thread/contraction.hpp#L119)

<a id="type-bcf1f02c0e9c91"></a> **`Conv2dDgradFilterIteratorOptimizedParams`**。

<a id="type-bcf1f02c0e9c91-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_params.h#L641)

<a id="type-bc753b4191dce0"></a> **`Conv2dDgradFilterIteratorOptimizedParams`**。

<a id="type-bc753b4191dce0-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_params.h#L641)

<a id="type-19e306da4addb6"></a> **`Conv2dDgradFilterIteratorOptimizedParams::Conv2dStridedDgradFilterIteratorOptimizedParams`**。

<a id="type-19e306da4addb6-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_params.h#L698)

<a id="type-b98851df63ed7b"></a> **`Conv2dDgradFilterIteratorOptimizedParams::Conv2dStridedDgradFilterIteratorOptimizedParams`**。

<a id="type-b98851df63ed7b-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_params.h#L698)

<a id="type-7b1a344adf49b4"></a> **`Conv2dDgradFilterIteratorOptimizedParams::Conv2dWgradActivationIteratorOptimizedParams`**。

<a id="type-7b1a344adf49b4-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_params.h#L816)

<a id="type-4c95f96003c41a"></a> **`Conv2dDgradFilterIteratorOptimizedParams::Conv2dWgradActivationIteratorOptimizedParams`**。

<a id="type-4c95f96003c41a-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_params.h#L816)

<a id="type-d44b3a4e7ee300"></a> **`Conv2dDgradFilterIteratorOptimizedParams::Conv2dWgradOutputGradientIteratorOptimizedParams`**。

<a id="type-d44b3a4e7ee300-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_params.h#L763)

<a id="type-9b1e1cbef68775"></a> **`Conv2dDgradFilterIteratorOptimizedParams::Conv2dWgradOutputGradientIteratorOptimizedParams`**。

<a id="type-9b1e1cbef68775-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_params.h#L763)

<a id="type-f10c9733e806c0"></a> **`Conv2dDgradFilterTileAccessIteratorAnalytic < Shape_, Element_, ThreadMap_, conv::StrideSupport::kStrided, AccessType_ >`**。

<a id="type-f10c9733e806c0-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_dgrad_filter_tile_access_iterator_analytic.h#L98)

<a id="type-f10c9733e806c0-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_dgrad_filter_tile_access_iterator_analytic.h#L101)

<a id="type-8e9aa9e8390384"></a> **`Conv2dDgradFilterTileAccessIteratorAnalytic < Shape_, Element_, ThreadMap_, conv::StrideSupport::kStrided, AccessType_ >`**。

<a id="type-8e9aa9e8390384-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_dgrad_filter_tile_access_iterator_analytic.h#L98)

<a id="type-8e9aa9e8390384-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_dgrad_filter_tile_access_iterator_analytic.h#L101)

<a id="type-ede82d2b3ff6cb"></a> **`Conv2dDgradFilterTileAccessIteratorOptimized`**。

<a id="type-ede82d2b3ff6cb-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_dgrad_filter_tile_access_iterator_optimized.h#L99)

<a id="type-ede82d2b3ff6cb-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_dgrad_filter_tile_access_iterator_optimized.h#L102)

<a id="type-c34526d974168b"></a> **`Conv2dDgradFilterTileAccessIteratorOptimized`**。

<a id="type-c34526d974168b-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_dgrad_filter_tile_access_iterator_optimized.h#L99)

<a id="type-c34526d974168b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_dgrad_filter_tile_access_iterator_optimized.h#L102)

<a id="type-b38b133741617c"></a> **`Conv2dDgradOutputGradientIteratorOptimizedParams`**。

<a id="type-b38b133741617c-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_params.h#L514)

<a id="type-0e38f0414975bf"></a> **`Conv2dDgradOutputGradientIteratorOptimizedParams`**。

<a id="type-0e38f0414975bf-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_params.h#L514)

<a id="type-e1790d2c04ab77"></a> **`Conv2dDgradOutputGradientTileAccessIteratorAnalytic`**。

<a id="type-e1790d2c04ab77-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_dgrad_output_gradient_tile_access_iterator_analytic.h#L96)

<a id="type-e1790d2c04ab77-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_dgrad_output_gradient_tile_access_iterator_analytic.h#L99)

<a id="type-bfea155446fbf2"></a> **`Conv2dDgradOutputGradientTileAccessIteratorAnalytic`**。

<a id="type-bfea155446fbf2-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_dgrad_output_gradient_tile_access_iterator_analytic.h#L96)

<a id="type-bfea155446fbf2-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_dgrad_output_gradient_tile_access_iterator_analytic.h#L99)

<a id="type-8ce80029231c50"></a> **`Conv2dDgradOutputGradientTileAccessIteratorAnalyticParams`**。

<a id="type-8ce80029231c50-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_params.h#L131)

<a id="type-2173b36f67b4a7"></a> **`Conv2dDgradOutputGradientTileAccessIteratorAnalyticParams`**。

<a id="type-2173b36f67b4a7-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_params.h#L131)

<a id="type-2f967a5f4634d6"></a> **`Conv2dDgradOutputGradientTileAccessIteratorOptimized`**。

<a id="type-2f967a5f4634d6-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_dgrad_output_gradient_tile_access_iterator_optimized.h#L100)

<a id="type-2f967a5f4634d6-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_dgrad_output_gradient_tile_access_iterator_optimized.h#L103)

<a id="type-53a6f14820ca0b"></a> **`Conv2dDgradOutputGradientTileAccessIteratorOptimized`**。

<a id="type-53a6f14820ca0b-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_dgrad_output_gradient_tile_access_iterator_optimized.h#L100)

<a id="type-53a6f14820ca0b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_dgrad_output_gradient_tile_access_iterator_optimized.h#L103)

<a id="type-0e8c1c7e180d53"></a> **`Conv2dFpropActivationIteratorOptimizedParams`**。

<a id="type-0e8c1c7e180d53-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_params.h#L222)

<a id="type-c141671ca02d20"></a> **`Conv2dFpropActivationIteratorOptimizedParams`**。

<a id="type-c141671ca02d20-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_params.h#L222)

<a id="type-0a986cf90deaec"></a> **`Conv2dFpropActivationIteratorOptimizedParams<layout::TensorNCxHWx<Interleaved_>>`**。

<a id="type-0a986cf90deaec-349e41"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNCxHWx<kInterleaved>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_params.h#L315)

<a id="type-fc9ca92206cc41"></a> **`Conv2dFpropActivationIteratorOptimizedParams<layout::TensorNCxHWx<Interleaved_>>`**。

<a id="type-fc9ca92206cc41-349e41"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNCxHWx<kInterleaved>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_params.h#L315)

<a id="type-865cdd5b2d956c"></a> **`Conv2dFpropActivationTileAccessIteratorAnalytic`**。

<a id="type-865cdd5b2d956c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_fprop_activation_tile_access_iterator_analytic.h#L86)

<a id="type-bfd1475831ba9d"></a> **`Conv2dFpropActivationTileAccessIteratorAnalytic`**。

<a id="type-bfd1475831ba9d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_fprop_activation_tile_access_iterator_analytic.h#L86)

<a id="type-a1b7738fe98ee5"></a> **`Conv2dFpropActivationTileAccessIteratorFewChannels::set_iteration_index`**。

<a id="type-a1b7738fe98ee5-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_fprop_activation_tile_access_iterator_few_channels.h#L85)

<a id="type-17213f57bc316b"></a> **`Conv2dFpropActivationTileAccessIteratorFewChannels::set_iteration_index`**。

<a id="type-17213f57bc316b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_fprop_activation_tile_access_iterator_few_channels.h#L85)

<a id="type-944171f2a760ef"></a> **`Conv2dFpropActivationTileAccessIteratorFixedChannels::set_iteration_index`**。

<a id="type-944171f2a760ef-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_fprop_activation_tile_access_iterator_fixed_channels.h#L85)

<a id="type-15d3ac5a85b9e7"></a> **`Conv2dFpropActivationTileAccessIteratorFixedChannels::set_iteration_index`**。

<a id="type-15d3ac5a85b9e7-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_fprop_activation_tile_access_iterator_fixed_channels.h#L85)

<a id="type-c32280955535c1"></a> **`Conv2dFpropActivationTileAccessIteratorOptimized`**。

<a id="type-c32280955535c1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_fprop_activation_tile_access_iterator_optimized.h#L85)

<a id="type-a0ab21752f585d"></a> **`Conv2dFpropActivationTileAccessIteratorOptimized`**。

<a id="type-a0ab21752f585d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_fprop_activation_tile_access_iterator_optimized.h#L85)

<a id="type-d05c1aac04547b"></a> **`Conv2dFpropFilterIteratorOptimizedParams<layout::TensorCxRSKx<Interleaved_>>`**。

<a id="type-d05c1aac04547b-64e98b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorCxRSKx<kInterleaved>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_params.h#L456)

<a id="type-aadf4903db61bc"></a> **`Conv2dFpropFilterIteratorOptimizedParams<layout::TensorCxRSKx<Interleaved_>>`**。

<a id="type-aadf4903db61bc-64e98b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorCxRSKx<kInterleaved>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_params.h#L456)

<a id="type-1258e6face1088"></a> **`Conv2dFpropFilterIteratorOptimizedParams<layout::TensorNHWC>`**。

<a id="type-1258e6face1088-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_params.h#L383)

<a id="type-5ce7a242fafed0"></a> **`Conv2dFpropFilterIteratorOptimizedParams<layout::TensorNHWC>`**。

<a id="type-5ce7a242fafed0-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_params.h#L383)

<a id="type-5ef1ee19735beb"></a> **`Conv2dFpropFilterTileAccessIteratorAnalytic`**。

<a id="type-5ef1ee19735beb-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_fprop_filter_tile_access_iterator_analytic.h#L84)

<a id="type-f315827a3fbb0e"></a> **`Conv2dFpropFilterTileAccessIteratorAnalytic`**。

<a id="type-f315827a3fbb0e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_fprop_filter_tile_access_iterator_analytic.h#L85)

<a id="type-7efc31796b6cb4"></a> **`Conv2dFpropFilterTileAccessIteratorFewChannels`**。

<a id="type-7efc31796b6cb4-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_fprop_filter_tile_access_iterator_few_channels.h#L83)

<a id="type-7f54117c315dd3"></a> **`Conv2dFpropFilterTileAccessIteratorFewChannels`**。

<a id="type-7f54117c315dd3-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_fprop_filter_tile_access_iterator_few_channels.h#L83)

<a id="type-78e393d0d64d39"></a> **`Conv2dFpropFilterTileAccessIteratorFixedChannels`**。

<a id="type-78e393d0d64d39-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_fprop_filter_tile_access_iterator_fixed_channels.h#L83)

<a id="type-c1380de3820792"></a> **`Conv2dFpropFilterTileAccessIteratorFixedChannels`**。

<a id="type-c1380de3820792-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_fprop_filter_tile_access_iterator_fixed_channels.h#L83)

<a id="type-7737911b1f37c6"></a> **`Conv2dFpropFilterTileAccessIteratorOptimized`**。

<a id="type-7737911b1f37c6-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_fprop_filter_tile_access_iterator_optimized.h#L84)

<a id="type-303abed4b4213f"></a> **`Conv2dFpropFilterTileAccessIteratorOptimized`**。

<a id="type-303abed4b4213f-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_fprop_filter_tile_access_iterator_optimized.h#L85)

<a id="type-a255d4d373e7e6"></a> **`Conv2dStridedDgradOutputGradientIteratorOptimizedParams`**。

<a id="type-a255d4d373e7e6-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_params.h#L583)

<a id="type-3991a70f4bcac0"></a> **`Conv2dStridedDgradOutputGradientIteratorOptimizedParams`**。

<a id="type-3991a70f4bcac0-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_params.h#L583)

<a id="type-76a857b1345777"></a> **`Conv2dWgradActivationTileAccessIteratorAnalytic::valid`**。

<a id="type-76a857b1345777-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_wgrad_activation_tile_access_iterator_analytic.h#L78)

<a id="type-76a857b1345777-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_wgrad_activation_tile_access_iterator_analytic.h#L81)

<a id="type-5703a6935572bd"></a> **`Conv2dWgradActivationTileAccessIteratorAnalytic::valid`**。

<a id="type-5703a6935572bd-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_wgrad_activation_tile_access_iterator_analytic.h#L78)

<a id="type-5703a6935572bd-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_wgrad_activation_tile_access_iterator_analytic.h#L81)

<a id="type-dc264acf94e008"></a> **`Conv2dWgradActivationTileAccessIteratorOptimized`**。

<a id="type-dc264acf94e008-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_wgrad_activation_tile_access_iterator_optimized.h#L77)

<a id="type-dc264acf94e008-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_wgrad_activation_tile_access_iterator_optimized.h#L80)

<a id="type-26d97d73bce52e"></a> **`Conv2dWgradActivationTileAccessIteratorOptimized`**。

<a id="type-26d97d73bce52e-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_wgrad_activation_tile_access_iterator_optimized.h#L77)

<a id="type-26d97d73bce52e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_wgrad_activation_tile_access_iterator_optimized.h#L80)

<a id="type-27d431a981a64e"></a> **`Conv2dWgradOutputGradientTileAccessIteratorAnalytic`**。

<a id="type-27d431a981a64e-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_wgrad_output_gradient_tile_access_iterator_analytic.h#L78)

<a id="type-27d431a981a64e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_wgrad_output_gradient_tile_access_iterator_analytic.h#L81)

<a id="type-44796d61d951d7"></a> **`Conv2dWgradOutputGradientTileAccessIteratorAnalytic`**。

<a id="type-44796d61d951d7-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_wgrad_output_gradient_tile_access_iterator_analytic.h#L78)

<a id="type-44796d61d951d7-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_wgrad_output_gradient_tile_access_iterator_analytic.h#L81)

<a id="type-d684ee4a5ea891"></a> **`Conv2dWgradOutputGradientTileAccessIteratorOptimized::advance`**。

<a id="type-d684ee4a5ea891-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_wgrad_output_gradient_tile_access_iterator_optimized.h#L77)

<a id="type-d684ee4a5ea891-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv2d_wgrad_output_gradient_tile_access_iterator_optimized.h#L80)

<a id="type-b76e3b49779214"></a> **`Conv2dWgradOutputGradientTileAccessIteratorOptimized::advance`**。

<a id="type-b76e3b49779214-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_wgrad_output_gradient_tile_access_iterator_optimized.h#L77)

<a id="type-b76e3b49779214-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv2d_wgrad_output_gradient_tile_access_iterator_optimized.h#L80)

<a id="type-9dd322dc3dc54b"></a> **`Conv3dDgradFilterIteratorOptimizedParams`**。

<a id="type-9dd322dc3dc54b-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_params.h#L314)

<a id="type-9d464a2fa7e231"></a> **`Conv3dDgradFilterIteratorOptimizedParams`**。

<a id="type-9d464a2fa7e231-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_params.h#L314)

<a id="type-1109fddce863ec"></a> **`Conv3dDgradFilterIteratorOptimizedParams::Conv3dWgradActivationIteratorOptimizedParams`**。

<a id="type-1109fddce863ec-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_params.h#L436)

<a id="type-2ae43afa8e69f9"></a> **`Conv3dDgradFilterIteratorOptimizedParams::Conv3dWgradActivationIteratorOptimizedParams`**。

<a id="type-2ae43afa8e69f9-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_params.h#L436)

<a id="type-dfde172d70363a"></a> **`Conv3dDgradFilterIteratorOptimizedParams::Conv3dWgradOutputGradientIteratorOptimizedParams`**。

<a id="type-dfde172d70363a-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_params.h#L367)

<a id="type-5d59e7a47cc677"></a> **`Conv3dDgradFilterIteratorOptimizedParams::Conv3dWgradOutputGradientIteratorOptimizedParams`**。

<a id="type-5d59e7a47cc677-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_params.h#L367)

<a id="type-02d9d06549470c"></a> **`Conv3dDgradFilterTileAccessIteratorAnalytic::can_implement`**。

<a id="type-02d9d06549470c-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_dgrad_filter_tile_access_iterator_analytic.h#L77)

<a id="type-02d9d06549470c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_dgrad_filter_tile_access_iterator_analytic.h#L80)

<a id="type-c3e9a83d6bdb9d"></a> **`Conv3dDgradFilterTileAccessIteratorAnalytic::can_implement`**。

<a id="type-c3e9a83d6bdb9d-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_dgrad_filter_tile_access_iterator_analytic.h#L77)

<a id="type-c3e9a83d6bdb9d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_dgrad_filter_tile_access_iterator_analytic.h#L80)

<a id="type-8c19931d53a513"></a> **`Conv3dDgradFilterTileAccessIteratorOptimized`**。

<a id="type-8c19931d53a513-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_dgrad_filter_tile_access_iterator_optimized.h#L80)

<a id="type-8c19931d53a513-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_dgrad_filter_tile_access_iterator_optimized.h#L83)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
