# PORTABLE gemm · 构建器与关联类型（10）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-d107f94fa413b6"></a> **`DepthwiseFpropPipelined::operator()`**。

<a id="type-d107f94fa413b6-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_fprop_pipelined.h#L141)

<a id="type-d107f94fa413b6-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_fprop_pipelined.h#L142)

<a id="type-cfdcb8863f3633"></a> **`DepthwiseMmaCoreWithLaneAccessSize`**。

<a id="type-cfdcb8863f3633-389294"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L437)

<a id="type-cfdcb8863f3633-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L438)

<a id="type-cfdcb8863f3633-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L468)

<a id="type-cfdcb8863f3633-074a53"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `conv::warp::MmaDepthwiseSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L478)

<a id="type-cfdcb8863f3633-4b31cd"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `gemm::threadblock::MmaPolicy< MmaWarpSimt, MatrixShape<kPaddingM, 0>, MatrixShape<0, kPaddingN>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L490)

<a id="type-46e5854e37c4d9"></a> **`DepthwiseMmaCoreWithLaneAccessSize`**。

<a id="type-46e5854e37c4d9-389294"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L437)

<a id="type-46e5854e37c4d9-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L438)

<a id="type-46e5854e37c4d9-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L468)

<a id="type-46e5854e37c4d9-074a53"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `conv::warp::MmaDepthwiseSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L478)

<a id="type-46e5854e37c4d9-4b31cd"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `gemm::threadblock::MmaPolicy< MmaWarpSimt, MatrixShape<kPaddingM, 0>, MatrixShape<0, kPaddingN>, WarpCount::kK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L490)

<a id="type-4390b6c3355a1b"></a> **`DepthwiseMmaSimtTileIterator`**。

<a id="type-4390b6c3355a1b-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L133)

<a id="type-24c7690ff6410a"></a> **`DepthwiseMmaSimtTileIterator`**。

<a id="type-24c7690ff6410a-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L133)

<a id="type-bbd8a5340f6c2c"></a> **`Detail`**。

<a id="type-bbd8a5340f6c2c-7590fd"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `RegularTileAccessIterator<Shape, Element, Layout, kAdvanceRank, ThreadMap>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L106)

<a id="type-2408e4e934771f"></a> **`Detail`**。

<a id="type-2408e4e934771f-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L205)

<a id="type-2408e4e934771f-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L206)

<a id="type-2408e4e934771f-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L207)

<a id="type-2408e4e934771f-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L208)

<a id="type-2408e4e934771f-1f584b"></a> 每线程片段类型 `WarpFragmentE` 随 `Operator` 的关联类型 `FragmentE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L209)

<a id="type-2e9082934334c5"></a> **`Detail`**。

<a id="type-2e9082934334c5-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L205)

<a id="type-2e9082934334c5-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L206)

<a id="type-2e9082934334c5-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L207)

<a id="type-2e9082934334c5-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L208)

<a id="type-2e9082934334c5-1f584b"></a> 每线程片段类型 `WarpFragmentE` 随 `Operator` 的关联类型 `FragmentE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L209)

<a id="type-a166d7de75f0e9"></a> **`Detail`**。

<a id="type-a166d7de75f0e9-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L205)

<a id="type-a166d7de75f0e9-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L206)

<a id="type-a166d7de75f0e9-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L207)

<a id="type-a166d7de75f0e9-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L208)

<a id="type-a166d7de75f0e9-1f584b"></a> 每线程片段类型 `WarpFragmentE` 随 `Operator` 的关联类型 `FragmentE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L209)

<a id="type-75bc591869c207"></a> **`Detail`**。

<a id="type-75bc591869c207-7590fd"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `RegularTileAccessIterator<Shape, Element, Layout, kAdvanceRank, ThreadMap>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L106)

<a id="type-fe6b046d9cb6b0"></a> **`DirectConvolution`**。

<a id="type-fe6b046d9cb6b0-a26cd4"></a> 最终 kernel 类型 `UnderlyingKernel` 在此特化采用 `DirectConvolutionKernel_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/device/direct_convolution.h#L55)

<a id="type-ede7a26c3b4add"></a> **`DirectConvolution`**。

<a id="type-ede7a26c3b4add-f74ba8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/direct_convolution.h#L245)

<a id="type-ede7a26c3b4add-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/direct_convolution.h#L265)

<a id="type-ede7a26c3b4add-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/direct_convolution.h#L266)

<a id="type-ede7a26c3b4add-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/direct_convolution.h#L267)

<a id="type-a028bb8edaac9d"></a> **`DirectConvolution`**。

<a id="type-a028bb8edaac9d-a26cd4"></a> 最终 kernel 类型 `UnderlyingKernel` 在此特化采用 `DirectConvolutionKernel_`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/device/direct_convolution.h#L55)

<a id="type-a40cee5ba9a6d0"></a> **`DirectConvolution`**。

<a id="type-a40cee5ba9a6d0-f74ba8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/direct_convolution.h#L244)

<a id="type-a40cee5ba9a6d0-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/direct_convolution.h#L264)

<a id="type-a40cee5ba9a6d0-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/direct_convolution.h#L265)

<a id="type-a40cee5ba9a6d0-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/direct_convolution.h#L266)

<a id="type-13d37cfa2ee24b"></a> **`DirectConvolution::Arguments`**。

<a id="type-13d37cfa2ee24b-ea186e"></a> 最终 kernel 类型 `ReorderKernel` 在此特化采用 `typename conv::kernel::ReorderKernel<Params, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/direct_convolution.h#L359)

<a id="type-a520ac3755e449"></a> **`DirectConvolution::Arguments`**。

<a id="type-a520ac3755e449-ea186e"></a> 最终 kernel 类型 `ReorderKernel` 在此特化采用 `typename conv::kernel::ReorderKernel<Params, ElementB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/direct_convolution.h#L358)

<a id="type-962af10790523d"></a> **`DistributedGemmKernelWrapper`**。

<a id="type-962af10790523d-5b697e"></a> 最终 kernel 类型 `BaseKernel` 在此特化采用 `GemmKernel_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/experimental/distributed/kernel/dist_gemm_kernel_wrapper.hpp#L81)

<a id="type-962af10790523d-1d3393"></a> 元素或操作数表示 `ElementFlag` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/experimental/distributed/kernel/dist_gemm_kernel_wrapper.hpp#L88)

<a id="type-6047dea54ea4fb"></a> **`DistributedGemmKernelWrapper`**。

<a id="type-6047dea54ea4fb-5b697e"></a> 最终 kernel 类型 `BaseKernel` 在此特化采用 `GemmKernel_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/kernel/dist_gemm_kernel_wrapper.hpp#L81)

<a id="type-6047dea54ea4fb-1d3393"></a> 元素或操作数表示 `ElementFlag` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/kernel/dist_gemm_kernel_wrapper.hpp#L88)

<a id="type-2781117e016d1c"></a> **`DistributedGemmKernelWrapper`**。

<a id="type-2781117e016d1c-5b697e"></a> 最终 kernel 类型 `BaseKernel` 在此特化采用 `GemmKernel_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/kernel/dist_gemm_kernel_wrapper.hpp#L81)

<a id="type-2781117e016d1c-1d3393"></a> 元素或操作数表示 `ElementFlag` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/kernel/dist_gemm_kernel_wrapper.hpp#L88)

<a id="type-1d3fbb5369beba"></a> **`DistributedGemmUniversalAdapter`**。

<a id="type-1d3fbb5369beba-09af7d"></a> 元素或操作数表示 `ElementBarrier` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L117)

<a id="type-cd038413d1167c"></a> **`DistributedGemmUniversalAdapter`**。

<a id="type-cd038413d1167c-09af7d"></a> 元素或操作数表示 `ElementBarrier` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L117)

<a id="type-b5ef7fdb84df85"></a> **`DistributedGemmUniversalAdapter`**。

<a id="type-b5ef7fdb84df85-09af7d"></a> 元素或操作数表示 `ElementBarrier` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L117)

<a id="type-e0126bac40fa0d"></a> **`DistributedGemmUniversalAdapter`**。

<a id="type-e0126bac40fa0d-09af7d"></a> 元素或操作数表示 `ElementBarrier` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L117)

<a id="type-09451599d3548c"></a> **`DqMma`**。

<a id="type-09451599d3548c-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L146)

<a id="type-09451599d3548c-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L153)

<a id="type-09451599d3548c-8b9337"></a> 访问器类型与遍历方向 `ScaleIterators` 在此特化采用 `DefaultScaleIteratorsMultistage<typename MmaCore::Shape, ElementScale, LayoutScale, OperatorInfo::QuantOp, kAlignmentScale>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L159)

<a id="type-09451599d3548c-3f40ba"></a> 线程到元素的映射 `OriginalThreadMap` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L266)

<a id="type-09451599d3548c-0bfb6d"></a> 访问器类型与遍历方向 `GmemIteratorShape` 在此特化采用 `MatrixShape<MmaCore::Shape::kK * ColumnsInterleaved, MmaCore::Shape::kN / ColumnsInterleaved>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L270)

<a id="type-ceb14b0ad827fa"></a> **`DqMma`**。

<a id="type-ceb14b0ad827fa-2fed60"></a> 主循环 MMA core `MmaCoreElementA` 在此特化采用 `half_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L133)

<a id="type-ceb14b0ad827fa-afd281"></a> 主循环 MMA core `MmaCoreElementB` 在此特化采用 `typename platform::conditional<DqAfterLDG, MmaCoreElementA, ElementB>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L134)

<a id="type-ceb14b0ad827fa-40b75b"></a> 访问器类型与遍历方向 `ScaleIterators` 在此特化采用 `DefaultScaleIteratorsPipelined<typename MmaCore::Shape, ElementScale, LayoutScale, OperatorInfo::QuantOp, kAlignmentScale>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L152)

<a id="type-ceb14b0ad827fa-3f40ba"></a> 线程到元素的映射 `OriginalThreadMap` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L243)

<a id="type-ceb14b0ad827fa-0bfb6d"></a> 访问器类型与遍历方向 `GmemIteratorShape` 在此特化采用 `MatrixShape<MmaCore::Shape::kK * ColumnsInterleaved, MmaCore::Shape::kN / ColumnsInterleaved>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L247)

<a id="type-ceb14b0ad827fa-eeeff3"></a> 线程到元素的映射 `IteratorScaleThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap<layout::PitchLinearShape<MmaCore::Shape::kN, 1>, MmaCore::Shape::kN / kAlignmentScale, kAlignmentScale>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L263)

<a id="type-db84f62f0aadd4"></a> **`DqMmaBase`**。

<a id="type-db84f62f0aadd4-148945"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_base.h#L89)

<a id="type-db84f62f0aadd4-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_base.h#L105)

<a id="type-db84f62f0aadd4-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_base.h#L108)

<a id="type-aafb4acf642c3a"></a> **`DqMmaBase::SharedStorage`**。

<a id="type-aafb4acf642c3a-cf64a4"></a> 缩放表示 `ShapeScale` 在此特化采用 `MatrixShape<ScalebiasStages, ScaleElementsPerStage>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_base.h#L130)

<a id="type-15d5350fbd79fc"></a> **`DualGemm`**。

<a id="type-15d5350fbd79fc-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/device/dual_gemm.h#L123)

<a id="type-15d5350fbd79fc-65833d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB0` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/device/dual_gemm.h#L127)

<a id="type-15d5350fbd79fc-a7fc7a"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB1` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/device/dual_gemm.h#L128)

<a id="type-15d5350fbd79fc-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/device/dual_gemm.h#L131)

<a id="type-15d5350fbd79fc-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/device/dual_gemm.h#L132)

<a id="type-15d5350fbd79fc-06e111"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/device/dual_gemm.h#L154)

<a id="type-15d5350fbd79fc-566777"></a> 最终 kernel 类型 `DualGemmKernel` 在此特化采用 `kernel::DualGemm< DualMma, Epilogue0, Epilogue1, EpilogueOutputOp2, ThreadblockSwizzle, kSplitKSerial, kStoreD0, kStoreD1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/device/dual_gemm.h#L200)

<a id="type-2a4c0799f9328d"></a> **`DualGemm`**。

<a id="type-2a4c0799f9328d-35cb55"></a> warp 分解 `WarpCount0` 随 `DualMma` 的关联类型 `WarpCount` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/kernel/dual_gemm.h#L105)

<a id="type-1128f48da39285"></a> **`DualGemm`**。

<a id="type-1128f48da39285-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/device/dual_gemm.h#L123)

<a id="type-1128f48da39285-65833d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB0` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/device/dual_gemm.h#L127)

<a id="type-1128f48da39285-a7fc7a"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB1` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/device/dual_gemm.h#L128)

<a id="type-1128f48da39285-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/device/dual_gemm.h#L131)

<a id="type-1128f48da39285-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/device/dual_gemm.h#L132)

<a id="type-1128f48da39285-06e111"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/device/dual_gemm.h#L154)

<a id="type-1128f48da39285-566777"></a> 最终 kernel 类型 `DualGemmKernel` 在此特化采用 `kernel::DualGemm< DualMma, Epilogue0, Epilogue1, EpilogueOutputOp2, ThreadblockSwizzle, kSplitKSerial, kStoreD0, kStoreD1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/device/dual_gemm.h#L200)

<a id="type-fa121624530d25"></a> **`DualGemm`**。

<a id="type-fa121624530d25-35cb55"></a> warp 分解 `WarpCount0` 随 `DualMma` 的关联类型 `WarpCount` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/kernel/dual_gemm.h#L105)

<a id="type-a3b16b61d26bdc"></a> **`DualMmaBase`**。

<a id="type-a3b16b61d26bdc-148945"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_mma_base.h#L90)

<a id="type-a3b16b61d26bdc-9a3649"></a> 张量引用将元素 `Operator0::ElementA` 与实际布局 `Operator0::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_mma_base.h#L102)

<a id="type-a3b16b61d26bdc-e6895c"></a> 张量引用将元素 `Operator0::ElementB` 与实际布局 `Operator0::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_mma_base.h#L105)

<a id="type-a3b16b61d26bdc-500dbc"></a> 张量引用将元素 `Operator1::ElementB` 与实际布局 `Operator1::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_mma_base.h#L106)

<a id="type-ff157b8d53b3fd"></a> **`DualMmaBase`**。

<a id="type-ff157b8d53b3fd-148945"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_mma_base.h#L90)

<a id="type-ff157b8d53b3fd-9a3649"></a> 张量引用将元素 `Operator0::ElementA` 与实际布局 `Operator0::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_mma_base.h#L102)

<a id="type-ff157b8d53b3fd-e6895c"></a> 张量引用将元素 `Operator0::ElementB` 与实际布局 `Operator0::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_mma_base.h#L105)

<a id="type-ff157b8d53b3fd-500dbc"></a> 张量引用将元素 `Operator1::ElementB` 与实际布局 `Operator1::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_mma_base.h#L106)

<a id="type-870960bc2e82f4"></a> **`DualMmaMultistage::copy_tiles_and_advance`**。

<a id="type-870960bc2e82f4-51f73f"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_mma_multistage.h#L174)

<a id="type-870960bc2e82f4-202d97"></a> 每线程片段类型 `WarpLoadedFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_mma_multistage.h#L175)

<a id="type-870960bc2e82f4-fb79dd"></a> 每线程片段类型 `WarpLoadedFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_mma_multistage.h#L176)

<a id="type-870960bc2e82f4-6a0d02"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator0` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_mma_multistage.h#L177)

<a id="type-870960bc2e82f4-310f77"></a> 每线程片段类型 `WarpTransformedFragmentB0` 随 `Operator0` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_mma_multistage.h#L178)

<a id="type-870960bc2e82f4-227a0e"></a> 每线程片段类型 `WarpTransformedFragmentB1` 随 `Operator1` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_mma_multistage.h#L179)

<a id="type-df395bc3e8d742"></a> **`DualMmaMultistage::copy_tiles_and_advance`**。

<a id="type-df395bc3e8d742-51f73f"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_mma_multistage.h#L174)

<a id="type-df395bc3e8d742-202d97"></a> 每线程片段类型 `WarpLoadedFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_mma_multistage.h#L175)

<a id="type-df395bc3e8d742-fb79dd"></a> 每线程片段类型 `WarpLoadedFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_mma_multistage.h#L176)

<a id="type-df395bc3e8d742-6a0d02"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator0` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_mma_multistage.h#L177)

<a id="type-df395bc3e8d742-310f77"></a> 每线程片段类型 `WarpTransformedFragmentB0` 随 `Operator0` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_mma_multistage.h#L178)

<a id="type-df395bc3e8d742-227a0e"></a> 每线程片段类型 `WarpTransformedFragmentB1` 随 `Operator1` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_mma_multistage.h#L179)

<a id="type-fefe7c389a407c"></a> **`EllGemm`**。

<a id="type-fefe7c389a407c-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/ell_gemm.h#L256)

<a id="type-fefe7c389a407c-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/ell_gemm.h#L259)

<a id="type-fefe7c389a407c-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/ell_gemm.h#L262)

<a id="type-fefe7c389a407c-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/ell_gemm.h#L263)

<a id="type-fdc2ee8b13d567"></a> **`EllGemm`**。

<a id="type-fdc2ee8b13d567-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/ell_gemm.h#L256)

<a id="type-fdc2ee8b13d567-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/ell_gemm.h#L259)

<a id="type-fdc2ee8b13d567-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/ell_gemm.h#L262)

<a id="type-fdc2ee8b13d567-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/ell_gemm.h#L263)

<a id="type-8b13008e182cc5"></a> **`EllGemm`**。

<a id="type-8b13008e182cc5-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/ell_gemm.h#L256)

<a id="type-8b13008e182cc5-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/ell_gemm.h#L259)

<a id="type-8b13008e182cc5-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/ell_gemm.h#L262)

<a id="type-8b13008e182cc5-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/ell_gemm.h#L263)

<a id="type-ef0edaa4aeb6e3"></a> **`EllGemm`**。

<a id="type-ef0edaa4aeb6e3-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/ell_gemm.h#L256)

<a id="type-ef0edaa4aeb6e3-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/ell_gemm.h#L259)

<a id="type-ef0edaa4aeb6e3-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/ell_gemm.h#L262)

<a id="type-ef0edaa4aeb6e3-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/ell_gemm.h#L263)

<a id="type-9305dcc1a1bdf4"></a> **`EllMmaMultistage`**。

<a id="type-9305dcc1a1bdf4-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L163)

<a id="type-9305dcc1a1bdf4-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L164)

<a id="type-9305dcc1a1bdf4-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L165)

<a id="type-9305dcc1a1bdf4-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L166)

<a id="type-c19f515e19767e"></a> **`EllMmaMultistage`**。

<a id="type-c19f515e19767e-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L163)

<a id="type-c19f515e19767e-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L164)

<a id="type-c19f515e19767e-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L165)

<a id="type-c19f515e19767e-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L166)

<a id="type-1bff233a4f2496"></a> **`EllMmaMultistage`**。

<a id="type-1bff233a4f2496-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L163)

<a id="type-1bff233a4f2496-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L164)

<a id="type-1bff233a4f2496-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L165)

<a id="type-1bff233a4f2496-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L166)

<a id="type-d0c35c3fb0354d"></a> **`EllMmaPipelined::operator()`**。

<a id="type-d0c35c3fb0354d-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/ell_mma_pipelined.h#L141)

<a id="type-d0c35c3fb0354d-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/ell_mma_pipelined.h#L142)

<a id="type-449752865de45b"></a> **`EllMmaPipelined::operator()`**。

<a id="type-449752865de45b-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/ell_mma_pipelined.h#L141)

<a id="type-449752865de45b-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/ell_mma_pipelined.h#L142)

<a id="type-77937b7e988999"></a> **`EllMmaPipelined::operator()`**。

<a id="type-77937b7e988999-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/ell_mma_pipelined.h#L141)

<a id="type-77937b7e988999-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/ell_mma_pipelined.h#L142)

<a id="type-51c82a8acb1756"></a> **`EllPredicatedTileAccessIterator`**。

<a id="type-51c82a8acb1756-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L977)

<a id="type-51c82a8acb1756-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L985)

<a id="type-51c82a8acb1756-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L1172)

<a id="type-6de1fab0f81b58"></a> **`EllPredicatedTileAccessIterator`**。

<a id="type-6de1fab0f81b58-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L977)

<a id="type-6de1fab0f81b58-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L985)

<a id="type-6de1fab0f81b58-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L1172)

<a id="type-2f87b28057b602"></a> **`EllPredicatedTileAccessIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessType_>`**。

<a id="type-2f87b28057b602-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L589)

<a id="type-2f87b28057b602-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L597)

<a id="type-f391b8e2d021d9"></a> **`EllPredicatedTileAccessIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessType_>`**。

<a id="type-f391b8e2d021d9-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L589)

<a id="type-f391b8e2d021d9-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L597)

<a id="type-c92903105cba94"></a> **`EllPredicatedTileAccessIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessType_>::CUTLASS_HOST_DEVICE EllPredicatedTileAccessIterator`**。

<a id="type-c92903105cba94-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L79)

<a id="type-c92903105cba94-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L87)

<a id="type-27d30b24b1bb4f"></a> **`EllPredicatedTileAccessIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessType_>::CUTLASS_HOST_DEVICE EllPredicatedTileAccessIterator`**。

<a id="type-27d30b24b1bb4f-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L79)

<a id="type-27d30b24b1bb4f-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L87)

<a id="type-57e05fc2b01fc8"></a> **`EllPredicatedTileAccessIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_>`**。

<a id="type-57e05fc2b01fc8-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L781)

<a id="type-57e05fc2b01fc8-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L789)

<a id="type-4ed264ab72ea5c"></a> **`EllPredicatedTileAccessIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_>`**。

<a id="type-4ed264ab72ea5c-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L781)

<a id="type-4ed264ab72ea5c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L789)

<a id="type-fad5b2cfedae5a"></a> **`EllPredicatedTileIterator`**。

<a id="type-fad5b2cfedae5a-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L942)

<a id="type-fad5b2cfedae5a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L949)

<a id="type-ff646c31151cb1"></a> **`EllPredicatedTileIterator`**。

<a id="type-ff646c31151cb1-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L942)

<a id="type-ff646c31151cb1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L949)

<a id="type-e3f430fbad7913"></a> **`EllPredicatedTileIterator`**。

<a id="type-e3f430fbad7913-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L942)

<a id="type-e3f430fbad7913-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L949)

<a id="type-56d41598fe2c14"></a> **`EllPredicatedTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize>`**。

<a id="type-56d41598fe2c14-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L486)

<a id="type-56d41598fe2c14-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L493)

<a id="type-019fce9ae69872"></a> **`EllPredicatedTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize>`**。

<a id="type-019fce9ae69872-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L486)

<a id="type-019fce9ae69872-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L493)

<a id="type-61e31ad7283102"></a> **`EllPredicatedTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize>`**。

<a id="type-61e31ad7283102-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L486)

<a id="type-61e31ad7283102-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L493)

<a id="type-f7e2608f66f366"></a> **`EllPredicatedTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize>`**。

<a id="type-f7e2608f66f366-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L159)

<a id="type-f7e2608f66f366-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L166)

<a id="type-f7e2608f66f366-7686c0"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `EllPredicatedTileAccessIterator<Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L177)

<a id="type-b9c1e8b05f8df6"></a> **`EllPredicatedTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize>`**。

<a id="type-b9c1e8b05f8df6-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L159)

<a id="type-b9c1e8b05f8df6-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L166)

<a id="type-b9c1e8b05f8df6-7686c0"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `EllPredicatedTileAccessIterator<Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L177)

<a id="type-57edae1ca6bf7f"></a> **`EllPredicatedTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize>`**。

<a id="type-57edae1ca6bf7f-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L159)

<a id="type-57edae1ca6bf7f-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L166)

<a id="type-57edae1ca6bf7f-7686c0"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `EllPredicatedTileAccessIterator<Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L177)

<a id="type-6f7cf5eae22ac0"></a> **`EllPredicatedTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize>`**。

<a id="type-6f7cf5eae22ac0-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L714)

<a id="type-6f7cf5eae22ac0-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L721)

<a id="type-da88c76ba85892"></a> **`EllPredicatedTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize>`**。

<a id="type-da88c76ba85892-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L714)

<a id="type-da88c76ba85892-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L721)

<a id="type-2e9af01732734f"></a> **`EllPredicatedTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize>`**。

<a id="type-2e9af01732734f-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L714)

<a id="type-2e9af01732734f-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L721)

<a id="type-31cc781cbcb879"></a> **`EllPredicatedTileIterator<Shape_, Element_, layout::RowMajorInterleaved<InterleavedK>, AdvanceRank, ThreadMap_, AccessSize>`**。

<a id="type-31cc781cbcb879-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L1144)

<a id="type-31cc781cbcb879-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L1151)

<a id="type-4e6df2f2152990"></a> **`EllPredicatedTileIterator<Shape_, Element_, layout::RowMajorInterleaved<InterleavedK>, AdvanceRank, ThreadMap_, AccessSize>`**。

<a id="type-4e6df2f2152990-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L1144)

<a id="type-4e6df2f2152990-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L1151)

<a id="type-12c65dc2856022"></a> **`EllPredicatedTileIterator<Shape_, Element_, layout::RowMajorInterleaved<InterleavedK>, AdvanceRank, ThreadMap_, AccessSize>`**。

<a id="type-12c65dc2856022-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L1144)

<a id="type-12c65dc2856022-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L1151)

<a id="type-4b49c37f2d62d2"></a> **`EpilogueVisitorLayerNorm`**。

<a id="type-4b49c37f2d62d2-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L291)

<a id="type-4b49c37f2d62d2-c3c707"></a> 每线程片段类型 `AccumulatorFragment` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L295)

<a id="type-4b49c37f2d62d2-bf4f5d"></a> 张量引用将元素 `ElementOutput` 与实际布局 `LayoutOutput` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L298)

<a id="type-0ff012da47ffaf"></a> **`EpilogueVisitorLayerNorm`**。

<a id="type-0ff012da47ffaf-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L291)

<a id="type-0ff012da47ffaf-c3c707"></a> 每线程片段类型 `AccumulatorFragment` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L295)

<a id="type-0ff012da47ffaf-bf4f5d"></a> 张量引用将元素 `ElementOutput` 与实际布局 `LayoutOutput` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L298)

<a id="type-5810d4123fc557"></a> **`EpilogueVisitorLayerNorm`**。

<a id="type-5810d4123fc557-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L291)

<a id="type-5810d4123fc557-c3c707"></a> 每线程片段类型 `AccumulatorFragment` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L295)

<a id="type-5810d4123fc557-bf4f5d"></a> 张量引用将元素 `ElementOutput` 与实际布局 `LayoutOutput` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L298)

<a id="type-bcab1771729897"></a> **`FMHAGrouped`**。

<a id="type-bcab1771729897-b02129"></a> 元素或操作数表示 `ElementQ` 在此特化采用 `scalar_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L116)

<a id="type-bcab1771729897-d77163"></a> 元素或操作数表示 `ElementK` 在此特化采用 `scalar_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L117)

<a id="type-bcab1771729897-26e910"></a> 元素或操作数表示 `ElementP` 在此特化采用 `accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L118)

<a id="type-bcab1771729897-fa0150"></a> 元素或操作数表示 `ElementV` 在此特化采用 `scalar_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L119)

<a id="type-bcab1771729897-b6d9fe"></a> 元素或操作数表示 `ElementO` 在此特化采用 `output_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L120)

<a id="type-bcab1771729897-388700"></a> 元素或操作数表示 `ElementOAccum` 在此特化采用 `output_accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L121)

<a id="type-bcab1771729897-adb932"></a> 坐标到存储偏移的映射 `LayoutQ` 随 `MM0` 的关联类型 `LayoutA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L124)

<a id="type-bcab1771729897-e9de57"></a> 坐标到存储偏移的映射 `LayoutK` 随 `MM0` 的关联类型 `LayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L125)

<a id="type-bcab1771729897-7dd091"></a> 坐标到存储偏移的映射 `LayoutP` 随 `MM0` 的关联类型 `LayoutC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L126)

<a id="type-bcab1771729897-33f3dd"></a> 坐标到存储偏移的映射 `LayoutV` 随 `MM1` 的关联类型 `LayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L127)

<a id="type-bcab1771729897-6e6d6c"></a> 坐标到存储偏移的映射 `LayoutO` 随 `MM1` 的关联类型 `LayoutC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L128)

<a id="type-0e1ec336a7f869"></a> **`FP8GemmConfig`**。

<a id="type-0e1ec336a7f869-24d97d"></a> 坐标到存储偏移的映射 `WarpGroupLayout` 在此特化采用 `decltype(make_layout(make_shape(Int<1>{}, Int<1>{}, Int<1>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/config.h#L44)

<a id="type-0e1ec336a7f869-8b6f37"></a> 矩阵原子类型 `TiledMMA` 在此特化采用 `decltype(make_tiled_mma(mma_selector<kTileM_>(), WarpGroupLayout{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/config.h#L45)

<a id="type-0e1ec336a7f869-8e9423"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape(SmemAtomA{}, make_shape(Int<kTileM>{}, Int<kTileK>{}, Int<kStage>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/config.h#L52)

<a id="type-0e1ec336a7f869-601218"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape(SmemAtomB{}, make_shape(Int<kTileN>{}, Int<kTileK>{}, Int<kStage>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/config.h#L54)

<a id="type-0e1ec336a7f869-4e3424"></a> 共享内存映射 `SmemLayoutCT` 在此特化采用 `decltype(tile_to_shape(GMMA::Layout_MN_SW64_Atom<Tout>{}, make_shape(Int<kTileN>{}, Int<kTileM>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/config.h#L57)

<a id="type-9f78a8221c7d6b"></a> **`Fp8Gemm`**。

<a id="type-9f78a8221c7d6b-5d6d14"></a> 同步对象 `Barrier` 在此特化采用 `cuda::barrier<cuda::thread_scope_block>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L624)

<a id="type-396020846e7ba5"></a> **`Fp8Gemm::run`**。

<a id="type-396020846e7ba5-1d40be"></a> 矩阵原子类型 `WGMMA_OP` 在此特化采用 `typename Fp8MmaSelector<ElementA, ElementB, TILE_N>::Type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L677)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
