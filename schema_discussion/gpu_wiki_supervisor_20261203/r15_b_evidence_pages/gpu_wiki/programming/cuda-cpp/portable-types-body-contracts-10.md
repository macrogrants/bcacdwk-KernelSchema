# PORTABLE · 类型如何绑定到实现（10）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-82ea341f703edd"></a> `B2bGemm`。`AccumulatorSharedStorage` 通过 `AccumulatorSharedStorage` 持有累加值，模板实参按此版声明的顺序为 `ThreadblockShape`, `SmemIteratorD0::Element`, `SmemIteratorD0::TensorLayout`, `SmemIteratorD0::Padding`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1535)

<a id="body-4c8b989e196e8f"></a> `B2bGemm`。`AccumulatorSharedStorage` 通过 `AccumulatorSharedStorage` 持有累加值，模板实参按此版声明的顺序为 `ThreadblockShape`, `SmemIteratorD0::Element`, `SmemIteratorD0::TensorLayout`, `SmemIteratorD0::Padding`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1535)

<a id="body-3971ef25907359"></a> `B2bGemm`。`AccumulatorSharedStorage` 通过 `AccumulatorSharedStorage` 持有累加值，模板实参按此版声明的顺序为 `ThreadblockShape`, `SmemIteratorD0::Element`, `SmemIteratorD0::TensorLayout`, `SmemIteratorD0::Padding`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1535)

<a id="body-d0455c55901819"></a> `B2bGemm`。`B2bGemmKernel` 通过 `DefaultB2bGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `EpilogueOutputOp0`, `EpilogueOutputOp1`, `ThreadblockSwizzle`, `kStages`, `Operator`, `SmemAccumulator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/device/b2b_gemm.h#L163)

<a id="body-7f5445bceeae9e"></a> `B2bGemm`。`B2bGemmKernel` 通过 `DefaultB2bGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `EpilogueOutputOp0`, `EpilogueOutputOp1`, `ThreadblockSwizzle`, `kStages`, `Operator`, `SmemAccumulator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/device/b2b_gemm.h#L163)

<a id="body-917884e2ad3ed0"></a> `B2bGemm`。`EleShapePerPatial` 通过 `conditional` 构造层级的形状，模板实参按此版声明的顺序为 `cutlass::platform::is_same<Element, float>::value`, `cutlass::MatrixShape<2, 2>`, `cutlass::MatrixShape<1, 4>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1680)

<a id="body-0c51054102b08f"></a> `B2bGemm`。`EleShapePerPatial` 通过 `conditional` 构造层级的形状，模板实参按此版声明的顺序为 `cutlass::platform::is_same<Element, float>::value`, `cutlass::MatrixShape<2, 2>`, `cutlass::MatrixShape<1, 4>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1680)

<a id="body-320963ebb661ab"></a> `B2bGemm`。`EleShapePerPatial` 通过 `conditional` 构造层级的形状，模板实参按此版声明的顺序为 `cutlass::platform::is_same<Element, float>::value`, `cutlass::MatrixShape<2, 2>`, `cutlass::MatrixShape<1, 4>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1680)

<a id="body-4d1db41ac3b3ac"></a> `B2bGemm`。`scalar_t` 在编译时由 `cutlass` 的 `half_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1657)

<a id="body-c21898738fab77"></a> `B2bGemm`。`scalar_t` 在编译时由 `cutlass` 的 `half_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1657)

<a id="body-456fda6dd1699c"></a> `B2bGemm`。`scalar_t` 在编译时由 `cutlass` 的 `half_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1657)

<a id="body-757a2e3cec4c6a"></a> `B2bImplicitGemmConvolution`。`ThreadblockShape0` 在编译时由 `B2bMma` 的 `Shape0` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L101)

<a id="body-308877e350a83d"></a> `B2bImplicitGemmConvolution`。`ThreadblockShape0` 在编译时由 `B2bMma` 的 `Shape0` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L101)

<a id="body-1bbd5aa4c50f4a"></a> `B2bImplicitGemmConvolution`。`ThreadblockShape1` 在编译时由 `B2bMma` 的 `Shape1` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L102)

<a id="body-58a09503199b81"></a> `B2bImplicitGemmConvolution`。`ThreadblockShape1` 在编译时由 `B2bMma` 的 `Shape1` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L102)

<a id="body-420da474bc88cb"></a> `B2bImplicitGemmConvolution`。`WarpShape0` 在编译时由 `WarpMmaOperator0` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L103)

<a id="body-caba9920c78fec"></a> `B2bImplicitGemmConvolution`。`WarpShape0` 在编译时由 `WarpMmaOperator0` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L103)

<a id="body-bc63e76d829b75"></a> `B2bImplicitGemmConvolution`。`WarpShape1` 在编译时由 `WarpMmaOperator1` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L104)

<a id="body-7a76a55aa4883e"></a> `B2bImplicitGemmConvolution`。`WarpShape1` 在编译时由 `WarpMmaOperator1` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L104)

<a id="body-96c1de69153fef"></a> `B2bMmaBase`。`WarpGemm0` 在编译时由 `Policy0::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base.h#L89)

<a id="body-2069b77df47291"></a> `B2bMmaBase`。`WarpGemm0` 在编译时由 `Policy0::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base.h#L89)

<a id="body-e6c9e711d2c84e"></a> `B2bMmaBase`。`WarpGemm1` 在编译时由 `Policy1::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base.h#L90)

<a id="body-059c2b4cc6d097"></a> `B2bMmaBase`。`WarpGemm1` 在编译时由 `Policy1::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base.h#L90)

<a id="body-34e2a19ed6915a"></a> `BaseTestbed`。`MatrixCoord` 在编译时由 `LayoutC` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/38_syr2k_grouped/syr2k_grouped.cu#L445)

<a id="body-8ddab79b6a604a"></a> `BaseTestbed`。`MatrixCoord` 在编译时由 `LayoutC` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L505)

<a id="body-3d97ccbe55eecf"></a> `BaseTestbed`。`MatrixCoord` 在编译时由 `LayoutC` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L505)

<a id="body-94fef45a0edd1c"></a> `BaseTestbed`。`MatrixCoord` 在编译时由 `LayoutC` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/24_gemm_grouped/gemm_grouped.cu#L491)

<a id="body-c72810c07a3d92"></a> `BaseTestbed`。`MatrixCoord` 在编译时由 `LayoutC` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/24_gemm_grouped/gemm_grouped.cu#L491)

<a id="body-cbffd670c7194f"></a> `BaseTestbed`。`MatrixCoord` 在编译时由 `LayoutC` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L505)

<a id="body-b7ac916ec144b6"></a> `BaseTestbed`。`MatrixCoord` 在编译时由 `LayoutC` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/38_syr2k_grouped/syr2k_grouped.cu#L445)

<a id="body-a8d9ad71e4d032"></a> `BlockRadixSort`。`DescendingBlockRadixRank` 通过 `BlockRadixRank` 描述缓冲区或矩阵描述符，模板实参按此版声明的顺序为 `BlockDimX`, `RadixBits`, `true`, `MemoizeOuterScan`, `InnerScanAlgorithm`, `SMemConfig`, `BlockDimY`, `BlockDimZ`。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_sort.cuh#L254)

<a id="body-59e786b1f6dc4f"></a> `BroadcastDetail`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `kThreadRows`, `Shape::kN`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L356)

<a id="body-0127094ad5ef07"></a> `BroadcastDetail`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `kThreadRows`, `Shape::kN`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L343)

<a id="body-d4703f0c2a1254"></a> `BroadcastDetail`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `kThreadRows`, `Shape::kN`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1115)

<a id="body-b2b7b93b4da9ae"></a> `BroadcastDetail`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `kThreadRows`, `Shape::kN`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L357)

<a id="body-828a69be786f6c"></a> `BroadcastDetail`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `kThreadRows`, `Shape::kN`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L343)

<a id="body-d8bc01191425a0"></a> `BroadcastDetail`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `kThreadRows`, `Shape::kN`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1115)

<a id="body-3c46721d078c36"></a> `BroadcastDetail`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `kThreadRows`, `Shape::kN`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L356)

<a id="body-30eb57e2488246"></a> `BroadcastDetail`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `kThreadRows`, `Shape::kN`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L342)

<a id="body-2ef2ef4552582b"></a> `BroadcastDetail`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `kThreadRows`, `Shape::kN`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1114)

<a id="body-159ab146b3a9ea"></a> `BroadcastDetail`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `kThreadRows`, `Shape::kN`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L342)

<a id="body-9744a2855ee814"></a> `BroadcastDetail`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `kThreadRows`, `Shape::kN`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1114)

<a id="body-33a52119d233bb"></a> `C`。`C` 在编译时由 `::std::chrono` 的 `system_clock` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/chrono/to_time_t.pass.cpp#L25)

<a id="body-360c63432d841c"></a> `C`。`C` 在编译时由 `::std::chrono` 的 `system_clock` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/chrono/from_time_t.pass.cpp#L25)

<a id="body-4260f3140888df"></a> `ContractionKernel`。`ProblemShape` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `RANK_M`, `RANK_N`, `RANK_K`, `RANK_L`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/kernel/thread/contraction.hpp#L102)

<a id="body-b9dc1e1367324f"></a> `ContractionKernel`。`ProblemShape` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `RANK_M`, `RANK_N`, `RANK_K`, `RANK_L`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/kernel/thread/contraction.hpp#L102)

<a id="body-a97598a22b08ea"></a> `ConvProblemShape`。`TensorExtent` 通过 `array` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `int`, `RankT`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/convnd_problem_shape.hpp#L70)

<a id="body-ec9450f7f28f1d"></a> `ConvProblemShape`。`TensorExtent` 通过 `array` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `int`, `RankT`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/convnd_problem_shape.hpp#L70)

<a id="body-00fc77775471f9"></a> `ConvTestbed`。`TensorExtent` 通过 `array` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `int32_t`, `NumSpatialDimensions + 3`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/testbed_conv.hpp#L264)

<a id="body-a363fe4ee0f23e"></a> `ConvTestbed`。`TensorExtent` 通过 `array` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `int32_t`, `NumSpatialDimensions + 3`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/testbed_conv.hpp#L264)

<a id="body-bb6e482ffb5014"></a> `ConvTestbed`。`TensorExtent` 通过 `array` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `int32_t`, `NumSpatialDimensions + 3`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/conv/device_3x/testbed_conv.hpp#L246)

<a id="body-54dd4a996ded0d"></a> `ConvUniversalAdapter`。`WarpShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< CUTE_STATIC_V(tile_size<0>(typename CollectiveMainloop::TiledMma{})) / WarpsInMmaM, CUTE_STATIC_V(tile_size<1>(typename CollectiveMainloop::TiledMma{})) / WarpsInMmaN, CUTE_STATIC_V(tile_size<2>(typename CollectiveMainloop::TiledMma{}))>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/device/conv_universal_adapter.hpp#L116)

<a id="body-a75ecb5de90796"></a> `ConvUniversalAdapter`。`WarpShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< CUTE_STATIC_V(tile_size<0>(typename CollectiveMainloop::TiledMma{})) / WarpsInMmaM, CUTE_STATIC_V(tile_size<1>(typename CollectiveMainloop::TiledMma{})) / WarpsInMmaN, CUTE_STATIC_V(tile_size<2>(typename CollectiveMainloop::TiledMma{}))>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/conv_universal_adapter.hpp#L116)

<a id="body-835e744b86de8e"></a> `ConvUniversalAdapter`。`WarpShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< CUTE_STATIC_V(tile_size<0>(typename CollectiveMainloop::TiledMma{})) / WarpsInMmaM, CUTE_STATIC_V(tile_size<1>(typename CollectiveMainloop::TiledMma{})) / WarpsInMmaN, CUTE_STATIC_V(tile_size<2>(typename CollectiveMainloop::TiledMma{}))>`。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/device/conv_universal_adapter.hpp#L116)

<a id="body-1416ca5a29a5b0"></a> `ConvUniversalAdapter`。`WarpShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< CUTE_STATIC_V(tile_size<0>(typename CollectiveMainloop::TiledMma{})) / WarpsInMmaM, CUTE_STATIC_V(tile_size<1>(typename CollectiveMainloop::TiledMma{})) / WarpsInMmaN, CUTE_STATIC_V(tile_size<2>(typename CollectiveMainloop::TiledMma{}))>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/device/conv_universal_adapter.hpp#L116)

<a id="body-29e528b6e5d231"></a> `CtorAlloc`。`CtorAlloc` 在编译时由 `Base` 的 `CtorAlloc` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/uses_alloc_types.h#L316)

<a id="body-a41d24cfe9f104"></a> `CtorAlloc`。`CtorAlloc` 在编译时由 `Base` 的 `CtorAlloc` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/uses_alloc_types.h#L355)

<a id="body-87e9388ac66c1d"></a> `CtorAlloc`。`CtorAlloc` 在编译时由 `Base` 的 `CtorAlloc` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/uses_alloc_types.h#L387)

<a id="body-f008ec1e950561"></a> `CtorAlloc`。`CtorAlloc` 在编译时由 `Base` 的 `CtorAlloc` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/uses_alloc_types.h#L425)

<a id="body-9b48ee89bcab26"></a> `CublasGemmWrapper`。`CublasGemmWrapper` 在编译时由 `tensorrt_llm::common` 的 `CublasMMWrapper` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/lora/lora.h#L28)

<a id="body-0a92e3922e9332"></a> `CustomMmaBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma_base.h#L82)

<a id="body-3270ffba8f4215"></a> `CustomMmaBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma_base.h#L82)

<a id="body-ce6711be65597d"></a> `Decode_Sm100_Head128_Impl`。在 `run_flash_mla_combine_kernel` 实例中显式绑定 `bf16`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_decode.h#L490)

<a id="body-54305f72539521"></a> `Decode_Sm100_Head128_Impl`。在 `run_fwd_for_small_topk_phase1_kernel` 实例中显式绑定 `SparseAttnFwdMode::DecodeWithSplitKV, 512`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_decode.h#L179)

<a id="body-05b4733d44c9dd"></a> `Decode_Sm100_Head64_Impl`。在 `run_flash_splitkv_mla_fp8_sparse_kernel` 实例中显式绑定 `MODEL_TYPE`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_decode.h#L104)

<a id="body-857b6d1c8e8332"></a> `Decode_Sm100_Head64x2_Impl`。在 `run_flash_splitkv_mla_fp8_sparse_kernel` 实例中显式绑定 `MODEL_TYPE`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_decode.h#L149)

<a id="body-c5d186251dc5a6"></a> `Decode_Sm90_Impl`。在 `run_flash_splitkv_mla_fp8_sparse_kernel` 实例中显式绑定 `MODEL_TYPE, NUM_HEADS`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_decode.h#L72)

<a id="body-b6b9e88b17ded9"></a> `DefaultB2bGemm`。`B2bMma` 通过 `DefaultB2bMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `LayoutC`, `arch::OpClassTensorOp`, `arch::Sm75`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `2`, `Operator`, `EpilogueOutputOp0`, `true`, `true`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm_smem_accumulator.h#L360)

<a id="body-97ff72090e2df7"></a> `DefaultB2bGemm`。`B2bMma` 通过 `DefaultB2bMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `LayoutC`, `arch::OpClassTensorOp`, `arch::Sm75`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `2`, `Operator`, `EpilogueOutputOp0`, `true`, `true`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm_smem_accumulator.h#L360)

<a id="body-049fefb42d900f"></a> `DefaultB2bGemm`。`B2bMma` 通过 `DefaultB2bMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `LayoutC`, `arch::OpClassTensorOp`, `arch::Sm75`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `2`, `Operator`, `EpilogueOutputOp0`, `true`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm.h#L480)

<a id="body-ffd7381df61d7b"></a> `DefaultB2bGemm`。`B2bMma` 通过 `DefaultB2bMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `LayoutC`, `arch::OpClassTensorOp`, `arch::Sm75`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `2`, `Operator`, `EpilogueOutputOp0`, `true`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm.h#L480)

<a id="body-8284e2d77ed748"></a> `DefaultB2bGemm`。`B2bMma` 通过 `DefaultB2bMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `LayoutC`, `arch::OpClassTensorOp`, `arch::Sm80`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `Stages`, `Operator`, `EpilogueOutputOp0`, `true`, `true`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm_smem_accumulator.h#L291)

<a id="body-4f37eec4a53eb4"></a> `DefaultB2bGemm`。`B2bMma` 通过 `DefaultB2bMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `LayoutC`, `arch::OpClassTensorOp`, `arch::Sm80`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `Stages`, `Operator`, `EpilogueOutputOp0`, `true`, `true`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm_smem_accumulator.h#L291)

<a id="body-d34a873596bcda"></a> `DefaultB2bGemm`。`B2bMma` 通过 `DefaultB2bMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `LayoutC`, `arch::OpClassTensorOp`, `arch::Sm80`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `Stages`, `Operator`, `EpilogueOutputOp0`, `true`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm.h#L410)

<a id="body-a0abced4a5dc86"></a> `DefaultB2bGemm`。`B2bMma` 通过 `DefaultB2bMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `LayoutC`, `arch::OpClassTensorOp`, `arch::Sm80`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `Stages`, `Operator`, `EpilogueOutputOp0`, `true`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm.h#L410)

<a id="body-02476857051869"></a> `DefaultB2bGemm`。`B2bMma` 通过 `DefaultB2bMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `layout::RowMajor`, `arch::OpClassTensorOp`, `arch::Sm75`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `2`, `Operator`, `EpilogueOutputOp0`, `false`, `true`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm_smem_accumulator.h#L202)

<a id="body-60eb89775c07ca"></a> `DefaultB2bGemm`。`B2bMma` 通过 `DefaultB2bMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `layout::RowMajor`, `arch::OpClassTensorOp`, `arch::Sm75`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `2`, `Operator`, `EpilogueOutputOp0`, `false`, `true`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm_smem_accumulator.h#L202)

<a id="body-d1aa76e4db72da"></a> `DefaultB2bGemm`。`B2bMma` 通过 `DefaultB2bMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `layout::RowMajor`, `arch::OpClassTensorOp`, `arch::Sm75`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `2`, `Operator`, `EpilogueOutputOp0`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm.h#L323)

<a id="body-21bd3207ab6ddb"></a> `DefaultB2bGemm`。`B2bMma` 通过 `DefaultB2bMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `layout::RowMajor`, `arch::OpClassTensorOp`, `arch::Sm75`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `2`, `Operator`, `EpilogueOutputOp0`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm.h#L323)

<a id="body-a715491f9d3561"></a> `DefaultB2bGemm`。`B2bMma` 通过 `DefaultB2bMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `layout::RowMajor`, `arch::OpClassTensorOp`, `arch::Sm80`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `Stages`, `Operator`, `EpilogueOutputOp0`, `false`, `true`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm_smem_accumulator.h#L124)

<a id="body-cbe3bc5fc12b08"></a> `DefaultB2bGemm`。`B2bMma` 通过 `DefaultB2bMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `layout::RowMajor`, `arch::OpClassTensorOp`, `arch::Sm80`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `Stages`, `Operator`, `EpilogueOutputOp0`, `false`, `true`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm_smem_accumulator.h#L124)

<a id="body-44d1124800a402"></a> `DefaultB2bGemm`。`B2bMma` 通过 `DefaultB2bMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `layout::RowMajor`, `arch::OpClassTensorOp`, `arch::Sm80`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `Stages`, `Operator`, `EpilogueOutputOp0`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm.h#L178)

<a id="body-c09579ef5a3283"></a> `DefaultB2bGemm`。`B2bMma` 通过 `DefaultB2bMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `layout::RowMajor`, `arch::OpClassTensorOp`, `arch::Sm80`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `Stages`, `Operator`, `EpilogueOutputOp0`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm.h#L241)

<a id="body-6bbb380e54f3eb"></a> `DefaultB2bGemm`。`B2bMma` 通过 `DefaultB2bMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `layout::RowMajor`, `arch::OpClassTensorOp`, `arch::Sm80`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `Stages`, `Operator`, `EpilogueOutputOp0`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm.h#L178)

<a id="body-88d84e30dfbf4d"></a> `DefaultB2bGemm`。`B2bMma` 通过 `DefaultB2bMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `layout::RowMajor`, `arch::OpClassTensorOp`, `arch::Sm80`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `Stages`, `Operator`, `EpilogueOutputOp0`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm.h#L241)

<a id="body-ab588ea04d7cae"></a> `DefaultB2bGemm`。`Epilogue` 通过 `DefaultEpilogueTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `ThreadblockShape1`, `B2bMma::Operator1`, `kPartitionsK1`, `EpilogueOutputOp1`, `EpilogueOutputOp1::kCount`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm_smem_accumulator.h#L133)

<a id="body-8cc009005a1010"></a> `DefaultB2bGemm`。`Epilogue` 通过 `DefaultEpilogueTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `ThreadblockShape1`, `B2bMma::Operator1`, `kPartitionsK1`, `EpilogueOutputOp1`, `EpilogueOutputOp1::kCount`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm_smem_accumulator.h#L228)

<a id="body-5f39c41f87ac90"></a> `DefaultB2bGemm`。`Epilogue` 通过 `DefaultEpilogueTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `ThreadblockShape1`, `B2bMma::Operator1`, `kPartitionsK1`, `EpilogueOutputOp1`, `EpilogueOutputOp1::kCount`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm_smem_accumulator.h#L133)

<a id="body-f80e17d3745427"></a> `DefaultB2bGemm`。`Epilogue` 通过 `DefaultEpilogueTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `ThreadblockShape1`, `B2bMma::Operator1`, `kPartitionsK1`, `EpilogueOutputOp1`, `EpilogueOutputOp1::kCount`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm_smem_accumulator.h#L228)

<a id="body-ac31c303595f86"></a> `DefaultB2bGemm`。`Epilogue` 通过 `DefaultEpilogueTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `ThreadblockShape1`, `B2bMma::Operator1`, `kPartitionsK1`, `EpilogueOutputOp1`, `EpilogueOutputOp1::kCount`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_gemm.h#L187)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
