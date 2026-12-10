# PORTABLE gemm · 构建器与关联类型（6）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-e44dab2089b5fd"></a> **`Conv3dDgradFilterTileAccessIteratorOptimized`**。

<a id="type-e44dab2089b5fd-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_dgrad_filter_tile_access_iterator_optimized.h#L80)

<a id="type-e44dab2089b5fd-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_dgrad_filter_tile_access_iterator_optimized.h#L83)

<a id="type-e98142f5ceaaea"></a> **`Conv3dDgradOutputGradientIteratorOptimizedParams`**。

<a id="type-e98142f5ceaaea-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_params.h#L239)

<a id="type-e64376ba67f5b9"></a> **`Conv3dDgradOutputGradientIteratorOptimizedParams`**。

<a id="type-e64376ba67f5b9-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_params.h#L239)

<a id="type-ea103540f14c7a"></a> **`Conv3dDgradOutputGradientTileAccessIteratorAnalytic < Shape_, Element_, ThreadMap_, conv::StrideSupport::kStrided >::get`**。

<a id="type-ea103540f14c7a-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_analytic.h#L91)

<a id="type-ea103540f14c7a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_analytic.h#L94)

<a id="type-99efad52316167"></a> **`Conv3dDgradOutputGradientTileAccessIteratorAnalytic < Shape_, Element_, ThreadMap_, conv::StrideSupport::kStrided >::get`**。

<a id="type-99efad52316167-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_analytic.h#L91)

<a id="type-99efad52316167-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_analytic.h#L94)

<a id="type-2447e5c6f77a2c"></a> **`Conv3dDgradOutputGradientTileAccessIteratorOptimized`**。

<a id="type-2447e5c6f77a2c-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_optimized.h#L83)

<a id="type-2447e5c6f77a2c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_optimized.h#L87)

<a id="type-29f8f5a1b83ede"></a> **`Conv3dDgradOutputGradientTileAccessIteratorOptimized`**。

<a id="type-29f8f5a1b83ede-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_optimized.h#L83)

<a id="type-29f8f5a1b83ede-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_optimized.h#L87)

<a id="type-286b6856b373f1"></a> **`Conv3dFpropActivationIteratorOptimizedParams<layout::TensorNDHWC>`**。

<a id="type-286b6856b373f1-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_params.h#L96)

<a id="type-1f3878cccee818"></a> **`Conv3dFpropActivationIteratorOptimizedParams<layout::TensorNDHWC>`**。

<a id="type-1f3878cccee818-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_params.h#L96)

<a id="type-a8bbc021e38ef1"></a> **`Conv3dFpropActivationTileAccessIteratorAnalytic`**。

<a id="type-a8bbc021e38ef1-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_fprop_activation_tile_access_iterator_analytic.h#L79)

<a id="type-a8bbc021e38ef1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_fprop_activation_tile_access_iterator_analytic.h#L83)

<a id="type-93d9717a10696a"></a> **`Conv3dFpropActivationTileAccessIteratorAnalytic`**。

<a id="type-93d9717a10696a-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_fprop_activation_tile_access_iterator_analytic.h#L79)

<a id="type-93d9717a10696a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_fprop_activation_tile_access_iterator_analytic.h#L83)

<a id="type-b15e2352746ff8"></a> **`Conv3dFpropActivationTileAccessIteratorOptimized`**。

<a id="type-b15e2352746ff8-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_fprop_activation_tile_access_iterator_optimized.h#L84)

<a id="type-214073d69fc195"></a> **`Conv3dFpropActivationTileAccessIteratorOptimized`**。

<a id="type-214073d69fc195-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_fprop_activation_tile_access_iterator_optimized.h#L84)

<a id="type-3e9eea0cf052c2"></a> **`Conv3dFpropFilterIteratorOptimizedParams<layout::TensorNDHWC>`**。

<a id="type-3e9eea0cf052c2-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_params.h#L182)

<a id="type-d14cdf58da4fbc"></a> **`Conv3dFpropFilterIteratorOptimizedParams<layout::TensorNDHWC>`**。

<a id="type-d14cdf58da4fbc-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_params.h#L182)

<a id="type-7967fd3543f255"></a> **`Conv3dFpropFilterTileAccessIteratorAnalytic`**。

<a id="type-7967fd3543f255-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_fprop_filter_tile_access_iterator_analytic.h#L79)

<a id="type-7967fd3543f255-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_fprop_filter_tile_access_iterator_analytic.h#L82)

<a id="type-c6913cfdc66db5"></a> **`Conv3dFpropFilterTileAccessIteratorAnalytic`**。

<a id="type-c6913cfdc66db5-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_fprop_filter_tile_access_iterator_analytic.h#L78)

<a id="type-c6913cfdc66db5-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_fprop_filter_tile_access_iterator_analytic.h#L81)

<a id="type-180cd99fb152ff"></a> **`Conv3dFpropFilterTileAccessIteratorOptimized`**。

<a id="type-180cd99fb152ff-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_fprop_filter_tile_access_iterator_optimized.h#L84)

<a id="type-66cf7470fbf9ba"></a> **`Conv3dFpropFilterTileAccessIteratorOptimized`**。

<a id="type-66cf7470fbf9ba-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_fprop_filter_tile_access_iterator_optimized.h#L83)

<a id="type-83c2c5dde43f4a"></a> **`Conv3dWgradActivationTileAccessIteratorAnalytic`**。

<a id="type-83c2c5dde43f4a-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_wgrad_activation_tile_access_iterator_analytic.h#L76)

<a id="type-83c2c5dde43f4a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_wgrad_activation_tile_access_iterator_analytic.h#L79)

<a id="type-8659bbaa169f69"></a> **`Conv3dWgradActivationTileAccessIteratorAnalytic`**。

<a id="type-8659bbaa169f69-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_wgrad_activation_tile_access_iterator_analytic.h#L76)

<a id="type-8659bbaa169f69-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_wgrad_activation_tile_access_iterator_analytic.h#L79)

<a id="type-d066eea35112e1"></a> **`Conv3dWgradActivationTileAccessIteratorOptimized::get`**。

<a id="type-d066eea35112e1-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_wgrad_activation_tile_access_iterator_optimized.h#L77)

<a id="type-d066eea35112e1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_wgrad_activation_tile_access_iterator_optimized.h#L80)

<a id="type-fa10f0e374be7a"></a> **`Conv3dWgradActivationTileAccessIteratorOptimized::get`**。

<a id="type-fa10f0e374be7a-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_wgrad_activation_tile_access_iterator_optimized.h#L77)

<a id="type-fa10f0e374be7a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_wgrad_activation_tile_access_iterator_optimized.h#L80)

<a id="type-6032d11b99b204"></a> **`Conv3dWgradOutputGradientTileAccessIteratorAnalytic`**。

<a id="type-6032d11b99b204-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_wgrad_output_gradient_tile_access_iterator_analytic.h#L76)

<a id="type-6032d11b99b204-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_wgrad_output_gradient_tile_access_iterator_analytic.h#L79)

<a id="type-1f6ffc0e4420dd"></a> **`Conv3dWgradOutputGradientTileAccessIteratorAnalytic`**。

<a id="type-1f6ffc0e4420dd-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_wgrad_output_gradient_tile_access_iterator_analytic.h#L76)

<a id="type-1f6ffc0e4420dd-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_wgrad_output_gradient_tile_access_iterator_analytic.h#L79)

<a id="type-c23a070240acec"></a> **`Conv3dWgradOutputGradientTileAccessIteratorOptimized`**。

<a id="type-c23a070240acec-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_wgrad_output_gradient_tile_access_iterator_optimized.h#L77)

<a id="type-c23a070240acec-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_wgrad_output_gradient_tile_access_iterator_optimized.h#L80)

<a id="type-d51b748abadb7b"></a> **`Conv3dWgradOutputGradientTileAccessIteratorOptimized`**。

<a id="type-d51b748abadb7b-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_wgrad_output_gradient_tile_access_iterator_optimized.h#L77)

<a id="type-d51b748abadb7b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_wgrad_output_gradient_tile_access_iterator_optimized.h#L80)

<a id="type-c8279c376bbd6e"></a> **`ConvProblemShape`**。

<a id="type-c8279c376bbd6e-a2acf5"></a> 坐标步长 `TensorStride` 在此特化采用 `array<int64_t, RankT>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/convnd_problem_shape.hpp#L71)

<a id="type-c8279c376bbd6e-c8f39f"></a> 坐标步长 `TraversalStride` 在此特化采用 `SpatialExtent`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/convnd_problem_shape.hpp#L73)

<a id="type-7d4a5f2c101383"></a> **`ConvTestbed`**。

<a id="type-7d4a5f2c101383-e2e246"></a> 元素或操作数表示 `ElementC` 在此特化采用 `conditional_t<is_void_v<typename Conv::ConvKernel::ElementC>, typename Conv::ConvKernel::ElementD, typename Conv::ConvKernel::ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/testbed_conv.hpp#L145)

<a id="type-1a1dac6cb30b4b"></a> **`ConvTestbed`**。

<a id="type-1a1dac6cb30b4b-e2e246"></a> 元素或操作数表示 `ElementC` 在此特化采用 `conditional_t<is_void_v<typename Conv::ConvKernel::ElementC>, typename Conv::ConvKernel::ElementD, typename Conv::ConvKernel::ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/conv/device_3x/testbed_conv.hpp#L145)

<a id="type-6ff213b9f6805b"></a> **`ConvTestbed::transform_shape_and_stride_with_groups`**。

<a id="type-6ff213b9f6805b-bcdfc7"></a> 坐标步长 `TensorStride` 在此特化采用 `array<int64_t, NumSpatialDimensions + 3>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/testbed_conv.hpp#L265)

<a id="type-a573223879d372"></a> **`ConvTestbed::transform_shape_and_stride_with_groups`**。

<a id="type-a573223879d372-bcdfc7"></a> 坐标步长 `TensorStride` 在此特化采用 `array<int64_t, NumSpatialDimensions + 3>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/conv/device_3x/testbed_conv.hpp#L247)

<a id="type-22d0d47431e15d"></a> **`ConvUniversalAdapter`**。

<a id="type-22d0d47431e15d-06fc1f"></a> 最终 kernel 类型 `ConvKernel` 在此特化采用 `GetUnderlyingKernel_t<ConvKernel_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/device/conv_universal_adapter.hpp#L64)

<a id="type-22d0d47431e15d-ed2fd1"></a> `ClusterShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< size<0>(typename ConvKernel::DispatchPolicy::ClusterShape{}), size<1>(typename ConvKernel::DispatchPolicy::ClusterShape{}), size<2>(typename ConvKernel::DispatchPolicy::ClusterShape{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/device/conv_universal_adapter.hpp#L94)

<a id="type-22d0d47431e15d-1493f4"></a> `InstructionShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< size<0>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{}), size<1>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{}), size<2>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/device/conv_universal_adapter.hpp#L100)

<a id="type-22d0d47431e15d-5d419e"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<WarpsInMmaM, WarpsInMmaN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/device/conv_universal_adapter.hpp#L115)

<a id="type-cb831a2fccec01"></a> **`ConvUniversalAdapter`**。

<a id="type-cb831a2fccec01-06fc1f"></a> 最终 kernel 类型 `ConvKernel` 在此特化采用 `GetUnderlyingKernel_t<ConvKernel_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/device/conv_universal_adapter.hpp#L64)

<a id="type-cb831a2fccec01-ed2fd1"></a> `ClusterShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< size<0>(typename ConvKernel::DispatchPolicy::ClusterShape{}), size<1>(typename ConvKernel::DispatchPolicy::ClusterShape{}), size<2>(typename ConvKernel::DispatchPolicy::ClusterShape{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/device/conv_universal_adapter.hpp#L94)

<a id="type-cb831a2fccec01-1493f4"></a> `InstructionShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< size<0>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{}), size<1>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{}), size<2>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/device/conv_universal_adapter.hpp#L100)

<a id="type-cb831a2fccec01-5d419e"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<WarpsInMmaM, WarpsInMmaN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/device/conv_universal_adapter.hpp#L115)

<a id="type-f9f7b98cd86334"></a> **`Copy_Atom`**。

<a id="type-f9f7b98cd86334-3490f8"></a> 坐标到存储偏移的映射 `BitLayoutSrc` 随 `Traits` 的关联类型 `SrcLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L59)

<a id="type-f9f7b98cd86334-d79ee9"></a> 坐标到存储偏移的映射 `BitLayoutDst` 随 `Traits` 的关联类型 `DstLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L60)

<a id="type-f9f7b98cd86334-2b0d54"></a> 坐标到存储偏移的映射 `BitLayoutRef` 随 `Traits` 的关联类型 `RefLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L61)

<a id="type-f9f7b98cd86334-77f4f2"></a> 坐标到存储偏移的映射 `ValLayoutSrc` 在此特化采用 `decltype(recast_layout<uint1_t, ValType>(BitLayoutSrc{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L65)

<a id="type-f9f7b98cd86334-b80be6"></a> 坐标到存储偏移的映射 `ValLayoutDst` 在此特化采用 `decltype(recast_layout<uint1_t, ValType>(BitLayoutDst{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L66)

<a id="type-f9f7b98cd86334-5c5839"></a> 坐标到存储偏移的映射 `ValLayoutRef` 在此特化采用 `decltype(recast_layout<uint1_t, ValType>(BitLayoutRef{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L67)

<a id="type-5ff29e2466a4b0"></a> **`Copy_Atom`**。

<a id="type-5ff29e2466a4b0-3490f8"></a> 坐标到存储偏移的映射 `BitLayoutSrc` 随 `Traits` 的关联类型 `SrcLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L59)

<a id="type-5ff29e2466a4b0-d79ee9"></a> 坐标到存储偏移的映射 `BitLayoutDst` 随 `Traits` 的关联类型 `DstLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L60)

<a id="type-5ff29e2466a4b0-2b0d54"></a> 坐标到存储偏移的映射 `BitLayoutRef` 随 `Traits` 的关联类型 `RefLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L61)

<a id="type-5ff29e2466a4b0-77f4f2"></a> 坐标到存储偏移的映射 `ValLayoutSrc` 在此特化采用 `decltype(recast_layout<uint1_t, ValType>(BitLayoutSrc{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L65)

<a id="type-5ff29e2466a4b0-b80be6"></a> 坐标到存储偏移的映射 `ValLayoutDst` 在此特化采用 `decltype(recast_layout<uint1_t, ValType>(BitLayoutDst{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L66)

<a id="type-5ff29e2466a4b0-5c5839"></a> 坐标到存储偏移的映射 `ValLayoutRef` 在此特化采用 `decltype(recast_layout<uint1_t, ValType>(BitLayoutRef{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L67)

<a id="type-2c2f3c961aa914"></a> **`Copy_Atom`**。

<a id="type-2c2f3c961aa914-3490f8"></a> 坐标到存储偏移的映射 `BitLayoutSrc` 随 `Traits` 的关联类型 `SrcLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L62)

<a id="type-2c2f3c961aa914-d79ee9"></a> 坐标到存储偏移的映射 `BitLayoutDst` 随 `Traits` 的关联类型 `DstLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L63)

<a id="type-2c2f3c961aa914-2b0d54"></a> 坐标到存储偏移的映射 `BitLayoutRef` 随 `Traits` 的关联类型 `RefLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L64)

<a id="type-2c2f3c961aa914-77f4f2"></a> 坐标到存储偏移的映射 `ValLayoutSrc` 在此特化采用 `decltype(recast_layout<uint1_t, ValType>(BitLayoutSrc{}))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L68)

<a id="type-2c2f3c961aa914-b80be6"></a> 坐标到存储偏移的映射 `ValLayoutDst` 在此特化采用 `decltype(recast_layout<uint1_t, ValType>(BitLayoutDst{}))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L69)

<a id="type-2c2f3c961aa914-5c5839"></a> 坐标到存储偏移的映射 `ValLayoutRef` 在此特化采用 `decltype(recast_layout<uint1_t, ValType>(BitLayoutRef{}))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L70)

<a id="type-e08936f064f65b"></a> **`CustomMmaBase`**。

<a id="type-e08936f064f65b-fb5998"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma_base.h#L85)

<a id="type-e08936f064f65b-62dffe"></a> 所引用的元素和地址布局 `TensorRefA` 随 `SharedStorageA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma_base.h#L137)

<a id="type-e08936f064f65b-68a6ed"></a> 所引用的元素和地址布局 `TensorRefB` 随 `SharedStorageB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma_base.h#L138)

<a id="type-cd7d31e7f1bad0"></a> **`CustomMmaBase`**。

<a id="type-cd7d31e7f1bad0-fb5998"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma_base.h#L85)

<a id="type-cd7d31e7f1bad0-62dffe"></a> 所引用的元素和地址布局 `TensorRefA` 随 `SharedStorageA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma_base.h#L137)

<a id="type-cd7d31e7f1bad0-68a6ed"></a> 所引用的元素和地址布局 `TensorRefB` 随 `SharedStorageB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma_base.h#L138)

<a id="type-9184bca8735e62"></a> **`CustomMmaBase::OperandSharedStorage`**。

<a id="type-9184bca8735e62-2fcfef"></a> 张量引用将元素 `Element` 与实际布局 `OperandLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma_base.h#L105)

<a id="type-c85bfda3cd67e0"></a> **`CustomMmaBase::OperandSharedStorage`**。

<a id="type-c85bfda3cd67e0-2fcfef"></a> 张量引用将元素 `Element` 与实际布局 `OperandLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma_base.h#L105)

<a id="type-c4dc8361c7b752"></a> **`CustomMmaMultistage`**。

<a id="type-c4dc8361c7b752-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma_multistage.h#L169)

<a id="type-c4dc8361c7b752-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma_multistage.h#L170)

<a id="type-c4dc8361c7b752-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma_multistage.h#L171)

<a id="type-c4dc8361c7b752-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma_multistage.h#L172)

<a id="type-690d30c1190a86"></a> **`CustomMmaMultistage`**。

<a id="type-690d30c1190a86-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma_multistage.h#L169)

<a id="type-690d30c1190a86-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma_multistage.h#L170)

<a id="type-690d30c1190a86-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma_multistage.h#L171)

<a id="type-690d30c1190a86-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma_multistage.h#L172)

<a id="type-c600893a60a05d"></a> **`CustomMmaPipelined`**。

<a id="type-c600893a60a05d-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma_pipelined.h#L148)

<a id="type-c600893a60a05d-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma_pipelined.h#L149)

<a id="type-faac6c35ce5705"></a> **`CustomMmaPipelined`**。

<a id="type-faac6c35ce5705-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma_pipelined.h#L148)

<a id="type-faac6c35ce5705-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma_pipelined.h#L149)

<a id="type-70f68998b3206d"></a> **`CutlassToWmmaLayout<cutlass::layout::ColumnMajor>`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-70f68998b3206d-7b6caa"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `nvcuda::wmma::col_major`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/wmma.h#L155)

<a id="type-c846952d1c7a86"></a> **`CutlassToWmmaLayout<cutlass::layout::ColumnMajor>`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-c846952d1c7a86-7b6caa"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `nvcuda::wmma::col_major`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/wmma.h#L150)

<a id="type-6b59eea8ac1a86"></a> **`CutlassToWmmaLayout<cutlass::layout::ColumnMajor>`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-6b59eea8ac1a86-7b6caa"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `nvcuda::wmma::col_major`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/wmma.h#L155)

<a id="type-cf3da1533cf138"></a> **`CutlassToWmmaLayout<cutlass::layout::RowMajor>`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-cf3da1533cf138-405dc1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `nvcuda::wmma::row_major`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/wmma.h#L146)

<a id="type-ed0753fbcdff1d"></a> **`CutlassToWmmaLayout<cutlass::layout::RowMajor>`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-ed0753fbcdff1d-405dc1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `nvcuda::wmma::row_major`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/wmma.h#L141)

<a id="type-3726b6620c7f1a"></a> **`CutlassToWmmaLayout<cutlass::layout::RowMajor>`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-3726b6620c7f1a-405dc1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `nvcuda::wmma::row_major`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/wmma.h#L146)

<a id="type-ef0cf529d305db"></a> **`DefaultB2bGemm`**。

<a id="type-ef0cf529d305db-e8b424"></a> 最终 kernel 类型 `B2bGemmKernel` 在此特化采用 `kernel::B2bGemm<B2bMma, Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm_smem_accumulator.h#L139)

<a id="type-120ebfd6c89400"></a> **`DefaultB2bGemm`**。

<a id="type-120ebfd6c89400-e8b424"></a> 最终 kernel 类型 `B2bGemmKernel` 在此特化采用 `kernel::B2bGemm<B2bMma, Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm_smem_accumulator.h#L139)

<a id="type-70d5d2c0e117c0"></a> **`DefaultB2bGemm`**。

<a id="type-70d5d2c0e117c0-e8b424"></a> 最终 kernel 类型 `B2bGemmKernel` 在此特化采用 `kernel::B2bGemm<B2bMma, Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm.h#L193)

<a id="type-70d5d2c0e117c0-5c0618"></a> 最终 kernel 类型 `UnderlyingB2bGemmKernel` 在此特化采用 `kernel::B2bGemm<B2bMma, Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm.h#L256)

<a id="type-70d5d2c0e117c0-6e39e1"></a> 最终 kernel 类型 `B2bGemmKernel` 在此特化采用 `kernel::GroupedKernel<UnderlyingB2bGemmKernel>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm.h#L258)

<a id="type-97027a6db6c046"></a> **`DefaultB2bGemm`**。

<a id="type-97027a6db6c046-e8b424"></a> 最终 kernel 类型 `B2bGemmKernel` 在此特化采用 `kernel::B2bGemm<B2bMma, Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm.h#L193)

<a id="type-97027a6db6c046-5c0618"></a> 最终 kernel 类型 `UnderlyingB2bGemmKernel` 在此特化采用 `kernel::B2bGemm<B2bMma, Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm.h#L256)

<a id="type-97027a6db6c046-6e39e1"></a> 最终 kernel 类型 `B2bGemmKernel` 在此特化采用 `kernel::GroupedKernel<UnderlyingB2bGemmKernel>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm.h#L258)

<a id="type-513b9ed03bc3ff"></a> **`DefaultB2bMma`**。

<a id="type-513b9ed03bc3ff-103217"></a> MMA warp 级运算 `WarpMmaTensorOp0` 随 `MmaCore0` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L126)

<a id="type-513b9ed03bc3ff-0a3453"></a> MMA warp 级运算 `WarpMmaTensorOp1` 随 `MmaCore1` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L127)

<a id="type-513b9ed03bc3ff-7b58b9"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L130)

<a id="type-513b9ed03bc3ff-7ca900"></a> 元素或操作数表示 `ElementScaleBias` 随 `EpilogueOutputOp` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L139)

<a id="type-513b9ed03bc3ff-06e111"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L140)

<a id="type-513b9ed03bc3ff-81c7a0"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L246)

<a id="type-513b9ed03bc3ff-dc55fd"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L254)

<a id="type-513b9ed03bc3ff-396bab"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L262)

<a id="type-513b9ed03bc3ff-4d16f7"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 `layout::ColumnMajorInterleaved<16>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L408)

<a id="type-513b9ed03bc3ff-859928"></a> 矩阵乘加路径 `MmaPolicy0` 随 `MmaCore0` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L542)

<a id="type-513b9ed03bc3ff-1ff7fa"></a> 矩阵乘加路径 `MmaPolicy1` 随 `MmaCore1` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L543)

<a id="type-65b8a7e673e395"></a> **`DefaultB2bMma`**。

<a id="type-65b8a7e673e395-91fd9c"></a> 坐标到存储偏移的映射 `AccumulatorLayout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L169)

<a id="type-65b8a7e673e395-7ca900"></a> 元素或操作数表示 `ElementScaleBias` 随 `EpilogueOutputOp` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L177)

<a id="type-65b8a7e673e395-06e111"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L178)

<a id="type-65b8a7e673e395-81c7a0"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L276)

<a id="type-65b8a7e673e395-dc55fd"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L284)

<a id="type-65b8a7e673e395-396bab"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L319)

<a id="type-65b8a7e673e395-3e0eb4"></a> 坐标到存储偏移的映射 `AccumulatorLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L411)

<a id="type-dca16e9aae7a33"></a> **`DefaultB2bMma`**。

<a id="type-dca16e9aae7a33-91fd9c"></a> 坐标到存储偏移的映射 `AccumulatorLayout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L169)

<a id="type-dca16e9aae7a33-7ca900"></a> 元素或操作数表示 `ElementScaleBias` 随 `EpilogueOutputOp` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L177)

<a id="type-dca16e9aae7a33-06e111"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L178)

<a id="type-dca16e9aae7a33-81c7a0"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L276)

<a id="type-dca16e9aae7a33-dc55fd"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L284)

<a id="type-dca16e9aae7a33-396bab"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L319)

<a id="type-dca16e9aae7a33-3e0eb4"></a> 坐标到存储偏移的映射 `AccumulatorLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L411)

<a id="type-5223f6e0bf217a"></a> **`DefaultConv2dDgrad`**。

<a id="type-5223f6e0bf217a-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L137)

<a id="type-5223f6e0bf217a-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L151)

<a id="type-5223f6e0bf217a-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L165)

<a id="type-5223f6e0bf217a-9c1995"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmMultistage< ThreadblockShape, IteratorA, SmemIteratorA, arch::CacheOperation::Always, IteratorB, SmemIteratorB, CacheOpB, MmaPolicy, Stages >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L174)

<a id="type-5223f6e0bf217a-065bf7"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionStridedDgrad< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kDgrad >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L198)

<a id="type-5223f6e0bf217a-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L292)

<a id="type-5223f6e0bf217a-f713a8"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogueStridedDgrad< ArchTag, ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L306)

<a id="type-5223f6e0bf217a-63abcc"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L428)

<a id="type-5223f6e0bf217a-44db90"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kDgrad >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L437)

<a id="type-5223f6e0bf217a-a4e53c"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L545)

<a id="type-5223f6e0bf217a-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L1117)

<a id="type-5223f6e0bf217a-4a21df"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, WarpMmaSimtOp, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L1134)

<a id="type-5223f6e0bf217a-9d22bc"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimtStridedDgrad< ThreadblockShape, WarpMmaSimtOp, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L1243)

<a id="type-0c8055302b44c6"></a> **`DefaultConv2dDgrad`**。

<a id="type-0c8055302b44c6-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L137)

<a id="type-0c8055302b44c6-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L151)

<a id="type-0c8055302b44c6-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L165)

<a id="type-0c8055302b44c6-9c1995"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmMultistage< ThreadblockShape, IteratorA, SmemIteratorA, arch::CacheOperation::Always, IteratorB, SmemIteratorB, CacheOpB, MmaPolicy, Stages >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L174)

<a id="type-0c8055302b44c6-065bf7"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionStridedDgrad< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kDgrad >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L198)

<a id="type-0c8055302b44c6-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L292)

<a id="type-0c8055302b44c6-f713a8"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogueStridedDgrad< ArchTag, ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L306)

<a id="type-0c8055302b44c6-63abcc"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L428)

<a id="type-0c8055302b44c6-44db90"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kDgrad >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L437)

<a id="type-0c8055302b44c6-a4e53c"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L545)

<a id="type-0c8055302b44c6-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L1117)

<a id="type-0c8055302b44c6-4a21df"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, WarpMmaSimtOp, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L1134)

<a id="type-0c8055302b44c6-9d22bc"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimtStridedDgrad< ThreadblockShape, WarpMmaSimtOp, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L1243)

<a id="type-656e76769c625a"></a> **`DefaultConv2dFprop`**。

<a id="type-656e76769c625a-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop.h#L142)

<a id="type-656e76769c625a-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop.h#L155)

<a id="type-656e76769c625a-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop.h#L168)

<a id="type-656e76769c625a-9c1995"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmMultistage< ThreadblockShape, IteratorA, SmemIteratorA, arch::CacheOperation::Always, IteratorB, SmemIteratorB, CacheOpB, MmaPolicy, Stages >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop.h#L177)

<a id="type-656e76769c625a-63abcc"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop.h#L192)

<a id="type-656e76769c625a-735d02"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop.h#L201)

<a id="type-656e76769c625a-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop.h#L418)

<a id="type-656e76769c625a-176993"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `SmemThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop.h#L751)

<a id="type-656e76769c625a-3873e9"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop.h#L767)

<a id="type-656e76769c625a-a4e53c"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop.h#L916)

<a id="type-656e76769c625a-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop.h#L1610)

<a id="type-656e76769c625a-4a21df"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, WarpMmaSimtOp, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop.h#L1627)

<a id="type-dd4ce54f8575f1"></a> **`DefaultConv2dFprop`**。

<a id="type-dd4ce54f8575f1-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv2d_fprop.h#L142)

<a id="type-dd4ce54f8575f1-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv2d_fprop.h#L155)

<a id="type-dd4ce54f8575f1-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv2d_fprop.h#L168)

<a id="type-dd4ce54f8575f1-9c1995"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmMultistage< ThreadblockShape, IteratorA, SmemIteratorA, arch::CacheOperation::Always, IteratorB, SmemIteratorB, CacheOpB, MmaPolicy, Stages >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv2d_fprop.h#L177)

<a id="type-dd4ce54f8575f1-63abcc"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv2d_fprop.h#L192)

<a id="type-dd4ce54f8575f1-735d02"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv2d_fprop.h#L201)

<a id="type-dd4ce54f8575f1-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv2d_fprop.h#L417)

<a id="type-dd4ce54f8575f1-176993"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `SmemThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv2d_fprop.h#L750)

<a id="type-dd4ce54f8575f1-3873e9"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv2d_fprop.h#L766)

<a id="type-dd4ce54f8575f1-a4e53c"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv2d_fprop.h#L915)

<a id="type-dd4ce54f8575f1-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv2d_fprop.h#L1613)

<a id="type-92796b7edad280"></a> **`DefaultConv2dFprop`**。

<a id="type-92796b7edad280-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop.h#L142)

<a id="type-92796b7edad280-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop.h#L155)

<a id="type-92796b7edad280-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop.h#L168)

<a id="type-92796b7edad280-9c1995"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmMultistage< ThreadblockShape, IteratorA, SmemIteratorA, arch::CacheOperation::Always, IteratorB, SmemIteratorB, CacheOpB, MmaPolicy, Stages >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop.h#L177)

<a id="type-92796b7edad280-63abcc"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop.h#L192)

<a id="type-92796b7edad280-735d02"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop.h#L201)

<a id="type-92796b7edad280-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop.h#L417)

<a id="type-92796b7edad280-176993"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `SmemThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop.h#L750)

<a id="type-92796b7edad280-3873e9"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop.h#L766)

<a id="type-92796b7edad280-a4e53c"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop.h#L915)

<a id="type-92796b7edad280-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop.h#L1613)

<a id="type-f5c8f6fb9944cf"></a> **`DefaultConv2dFpropFusion`**。

<a id="type-f5c8f6fb9944cf-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L136)

<a id="type-f5c8f6fb9944cf-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L147)

<a id="type-f5c8f6fb9944cf-237ae1"></a> 访问器类型与遍历方向 `IteratorScaleBias` 在此特化采用 `conv::threadblock::PredicatedScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L158)

<a id="type-f5c8f6fb9944cf-44f990"></a> 访问器类型与遍历方向 `SmemIteratorScaleBias` 在此特化采用 `transform::threadblock::RegularScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L163)

<a id="type-f5c8f6fb9944cf-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L169)

<a id="type-f5c8f6fb9944cf-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L199)

<a id="type-f5c8f6fb9944cf-fcddce"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionFusion< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L208)

<a id="type-ba66bff5644e0b"></a> **`DefaultConv2dFpropFusion`**。

<a id="type-ba66bff5644e0b-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L136)

<a id="type-ba66bff5644e0b-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L147)

<a id="type-ba66bff5644e0b-237ae1"></a> 访问器类型与遍历方向 `IteratorScaleBias` 在此特化采用 `conv::threadblock::PredicatedScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L158)

<a id="type-ba66bff5644e0b-44f990"></a> 访问器类型与遍历方向 `SmemIteratorScaleBias` 在此特化采用 `transform::threadblock::RegularScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L163)

<a id="type-ba66bff5644e0b-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L169)

<a id="type-ba66bff5644e0b-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L199)

<a id="type-ba66bff5644e0b-fcddce"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionFusion< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L208)

<a id="type-3ca5f489115de3"></a> **`DefaultConv2dFpropFusion`**。

<a id="type-3ca5f489115de3-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L136)

<a id="type-3ca5f489115de3-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L147)

<a id="type-3ca5f489115de3-237ae1"></a> 访问器类型与遍历方向 `IteratorScaleBias` 在此特化采用 `conv::threadblock::PredicatedScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L158)

<a id="type-3ca5f489115de3-44f990"></a> 访问器类型与遍历方向 `SmemIteratorScaleBias` 在此特化采用 `transform::threadblock::RegularScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L163)

<a id="type-3ca5f489115de3-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L169)

<a id="type-3ca5f489115de3-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L199)

<a id="type-3ca5f489115de3-fcddce"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionFusion< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L208)

<a id="type-81b025ab411854"></a> **`DefaultConv2dFpropWithAbsMax`**。

<a id="type-81b025ab411854-1b2fc8"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionWithAbsMax< typename ImplicitGemmBase::Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop_with_absmax.h#L113)

<a id="type-1df6683b41f90c"></a> **`DefaultConv2dFpropWithBroadcast`**。

<a id="type-1df6683b41f90c-4a2a99"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionWithFusedEpilogue< typename ImplicitGemmBase::Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop_with_broadcast.h#L116)

<a id="type-e5e1bb325e6c7e"></a> **`DefaultConv2dFpropWithBroadcast`**。

<a id="type-e5e1bb325e6c7e-4a2a99"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionWithFusedEpilogue< typename ImplicitGemmBase::Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop_with_broadcast.h#L116)

<a id="type-2b478acfd55f88"></a> **`DefaultConv2dFpropWithReduction`**。

<a id="type-2b478acfd55f88-4a2a99"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionWithFusedEpilogue< typename ImplicitGemmBase::Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_fprop_with_reduction.h#L116)

<a id="type-2ff09b23a73d23"></a> **`DefaultConv2dFpropWithReduction`**。

<a id="type-2ff09b23a73d23-4a2a99"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionWithFusedEpilogue< typename ImplicitGemmBase::Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_fprop_with_reduction.h#L116)

<a id="type-8a14e74e5e115c"></a> **`DefaultConv2dGroupFprop`**。

<a id="type-8a14e74e5e115c-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L152)

<a id="type-8a14e74e5e115c-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L166)

<a id="type-8a14e74e5e115c-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L180)

<a id="type-8a14e74e5e115c-9c1995"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmMultistage< ThreadblockShape, IteratorA, SmemIteratorA, arch::CacheOperation::Always, IteratorB, SmemIteratorB, CacheOpB, MmaPolicy, Stages >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L189)

<a id="type-8a14e74e5e115c-63abcc"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L204)

<a id="type-8a14e74e5e115c-0eb1ef"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop, Conv2dProblemSize, GroupMode >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L213)

<a id="type-8a14e74e5e115c-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L322)

<a id="type-8a14e74e5e115c-a4e53c"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L336)

<a id="type-8a14e74e5e115c-fcbde0"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop, Conv2dProblemSize, GroupMode::kSingleGroup >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L476)

<a id="type-4032ffd001e14b"></a> **`DefaultConv2dGroupFprop`**。

<a id="type-4032ffd001e14b-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L152)

<a id="type-4032ffd001e14b-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L166)

<a id="type-4032ffd001e14b-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L180)

<a id="type-4032ffd001e14b-9c1995"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmMultistage< ThreadblockShape, IteratorA, SmemIteratorA, arch::CacheOperation::Always, IteratorB, SmemIteratorB, CacheOpB, MmaPolicy, Stages >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L189)

<a id="type-4032ffd001e14b-63abcc"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L204)

<a id="type-4032ffd001e14b-0eb1ef"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop, Conv2dProblemSize, GroupMode >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L213)

<a id="type-4032ffd001e14b-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L322)

<a id="type-4032ffd001e14b-a4e53c"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L336)

<a id="type-4032ffd001e14b-fcbde0"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop, Conv2dProblemSize, GroupMode::kSingleGroup >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L476)

<a id="type-b0975272fbaf62"></a> **`DefaultConv2dWgrad`**。

<a id="type-b0975272fbaf62-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L142)

<a id="type-b0975272fbaf62-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L155)

<a id="type-b0975272fbaf62-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L168)

<a id="type-b0975272fbaf62-63abcc"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L187)

<a id="type-b0975272fbaf62-953454"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kWgrad >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L196)

<a id="type-b0975272fbaf62-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L292)

<a id="type-b0975272fbaf62-a4e53c"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L306)

<a id="type-b0975272fbaf62-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L637)

<a id="type-b0975272fbaf62-4a21df"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, WarpMmaSimtOp, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L654)

<a id="type-d6a8194d573045"></a> **`DefaultConv2dWgrad`**。

<a id="type-d6a8194d573045-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L142)

<a id="type-d6a8194d573045-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L155)

<a id="type-d6a8194d573045-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L168)

<a id="type-d6a8194d573045-63abcc"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L187)

<a id="type-d6a8194d573045-953454"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kWgrad >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L196)

<a id="type-d6a8194d573045-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L292)

<a id="type-d6a8194d573045-a4e53c"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L306)

<a id="type-d6a8194d573045-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L637)

<a id="type-d6a8194d573045-4a21df"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, WarpMmaSimtOp, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L654)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
