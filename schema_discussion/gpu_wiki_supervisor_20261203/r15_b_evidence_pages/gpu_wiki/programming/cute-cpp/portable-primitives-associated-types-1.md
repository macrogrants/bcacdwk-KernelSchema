# PORTABLE primitives · 构建器与关联类型（1）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-4d2e61b0168a58"></a> **`ampere_wgrad_mainloop_fusion`**。

<a id="type-4d2e61b0168a58-506a9d"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L75)

<a id="type-4d2e61b0168a58-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L76)

<a id="type-4d2e61b0168a58-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L77)

<a id="type-4d2e61b0168a58-734d86"></a> 元素或操作数表示 `ElementInputScaleBias` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L78)

<a id="type-4d2e61b0168a58-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L81)

<a id="type-4d2e61b0168a58-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L82)

<a id="type-4d2e61b0168a58-f4561c"></a> 坐标到存储偏移的映射 `LayoutInputScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L83)

<a id="type-4d2e61b0168a58-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L84)

<a id="type-4d2e61b0168a58-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L87)

<a id="type-4d2e61b0168a58-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L111)

<a id="type-d10e98dbc8d87c"></a> **`quantization`**。

<a id="type-d10e98dbc8d87c-03b036"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L32)

<a id="type-fab73fdcb91f83"></a> **`30_wgrad_split_k`**。

<a id="type-fab73fdcb91f83-506a9d"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L69)

<a id="type-fab73fdcb91f83-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L70)

<a id="type-fab73fdcb91f83-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L71)

<a id="type-fab73fdcb91f83-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L75)

<a id="type-fab73fdcb91f83-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L76)

<a id="type-fab73fdcb91f83-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L77)

<a id="type-fab73fdcb91f83-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L80)

<a id="type-fab73fdcb91f83-c5481e"></a> 回写路径 `EpilogueOpGEMM` 在此特化采用 `epilogue::thread::LinearCombination< ElementCompute, 128 / sizeof_bits<ElementCompute>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L110)

<a id="type-fab73fdcb91f83-0de7b8"></a> 回写路径 `EpilogueOpReduction` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L119)

<a id="type-fab73fdcb91f83-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L149)

<a id="type-fab73fdcb91f83-2dc563"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< MatrixShape<4, 32 * EpilogueOutputOp::kCount>, EpilogueOutputOp, ReductionOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L155)

<a id="type-fab73fdcb91f83-411676"></a> 坐标步长 `ReductionStrideIndex` 随 `ReductionDevice` 的关联类型 `StrideIndex` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L162)

<a id="type-e2e3bae63281fb"></a> **`babelstream`**。

<a id="type-e2e3bae63281fb-ba304d"></a> 元素表示 `element_types` 在此特化采用 `nvbench::type_list<std::int8_t, std::int16_t, float, double, __int128>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/transform/babelstream.cu#L32)

<a id="type-f72ddb7507bf1b"></a> **`ampere_3xtf32_fast_accurate_tensorop_fprop`**。

<a id="type-f72ddb7507bf1b-506a9d"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L65)

<a id="type-f72ddb7507bf1b-c0d3ba"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L66)

<a id="type-f72ddb7507bf1b-1c7ae1"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L67)

<a id="type-f72ddb7507bf1b-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L70)

<a id="type-f72ddb7507bf1b-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L71)

<a id="type-f72ddb7507bf1b-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L72)

<a id="type-f72ddb7507bf1b-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L75)

<a id="type-f72ddb7507bf1b-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L99)

<a id="type-7c842740f641b5"></a> **`fprop_per_channel_bias`**。

<a id="type-7c842740f641b5-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L61)

<a id="type-7c842740f641b5-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L62)

<a id="type-7c842740f641b5-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L63)

<a id="type-7c842740f641b5-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L66)

<a id="type-7c842740f641b5-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L67)

<a id="type-7c842740f641b5-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L68)

<a id="type-7c842740f641b5-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L71)

<a id="type-4dce5946430aa3"></a> **`rms_norm`**。

<a id="type-4dce5946430aa3-36decd"></a> 元素或操作数表示 `ElementType` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/rms_norm.cu#L40)

<a id="type-4dce5946430aa3-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/rms_norm.cu#L41)

<a id="type-44d435ba2f6e9c"></a> **`ampere_3d_fprop_mainloop_fusion`**。

<a id="type-44d435ba2f6e9c-506a9d"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L78)

<a id="type-44d435ba2f6e9c-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L79)

<a id="type-44d435ba2f6e9c-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L80)

<a id="type-44d435ba2f6e9c-734d86"></a> 元素或操作数表示 `ElementInputScaleBias` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L81)

<a id="type-44d435ba2f6e9c-0b1744"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L84)

<a id="type-44d435ba2f6e9c-f355fb"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L85)

<a id="type-44d435ba2f6e9c-f4561c"></a> 坐标到存储偏移的映射 `LayoutInputScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L86)

<a id="type-44d435ba2f6e9c-ddfa2e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L87)

<a id="type-44d435ba2f6e9c-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L90)

<a id="type-44d435ba2f6e9c-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L114)

<a id="type-c73b1b2ff553dd"></a> **`ampere_fprop_mainloop_fusion`**。

<a id="type-c73b1b2ff553dd-506a9d"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L78)

<a id="type-c73b1b2ff553dd-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L79)

<a id="type-c73b1b2ff553dd-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L80)

<a id="type-c73b1b2ff553dd-734d86"></a> 元素或操作数表示 `ElementInputScaleBias` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L81)

<a id="type-c73b1b2ff553dd-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L84)

<a id="type-c73b1b2ff553dd-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L85)

<a id="type-c73b1b2ff553dd-f4561c"></a> 坐标到存储偏移的映射 `LayoutInputScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L86)

<a id="type-c73b1b2ff553dd-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L87)

<a id="type-c73b1b2ff553dd-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L90)

<a id="type-c73b1b2ff553dd-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L114)

<a id="type-5237bf0773eefa"></a> **`ada_fp8_blockwise`**。

<a id="type-5237bf0773eefa-9af71d"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/94_ada_fp8_blockwise/ada_fp8_blockwise.cu#L69)

<a id="type-5237bf0773eefa-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/94_ada_fp8_blockwise/ada_fp8_blockwise.cu#L74)

<a id="type-e4caeb59d869bd"></a> **`barriers`**。条件 `编译分支 !USE_CUSTOM_BARRIER`。

<a id="type-e4caeb59d869bd-30b614"></a> 同步对象 `CtaBarrier` 在此特化采用 `cuda::barrier<cuda::thread_scope_block>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L25)

<a id="type-b4c6b5cad09d3a"></a> **`::BlockFillSequential`**。

<a id="type-b4c6b5cad09d3a-4a8e46"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1807)

<a id="type-2eb291142279e0"></a> **`::BlockFillSequential`**。

<a id="type-2eb291142279e0-4a8e46"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1927)

<a id="type-5b861ba5dcc9b6"></a> **`::CUTLASS_HOST_DEVICE PredicatedTileAccessIterator`**。

<a id="type-5b861ba5dcc9b6-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L340)

<a id="type-5b861ba5dcc9b6-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L348)

<a id="type-5b861ba5dcc9b6-decd3e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRankN<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1076)

<a id="type-f8f4747ee42316"></a> **`::RadixCollectIndicesDeterministic`**。条件 `编译分支 FLASHINFER_TOPK_CUH_`。

<a id="type-f8f4747ee42316-a4507d"></a> 标量转换 `ScalarBlockScan` 在此特化采用 `cub::BlockScan<uint32_t, BLOCK_THREADS, cub::BLOCK_SCAN_RAKING_MEMOIZE>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L1095)

<a id="type-43a9dfc18225f6"></a> **`::SeqChunkCumsumKernelMultiBlock`**。

<a id="type-43a9dfc18225f6-66be82"></a> tile 的表示 `TileState` 在此特化采用 `cub::ScanTileState<int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/seq_chunk_cumsum.cuh#L96)

<a id="type-85572252880521"></a> **`::SeqChunkCumsumLauncher`**。条件 `条件分支 (num_seqs + 1 <= 1024)，前项的 else 分支`。

<a id="type-85572252880521-66be82"></a> tile 的表示 `TileState` 在此特化采用 `cub::ScanTileState<int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/seq_chunk_cumsum.cuh#L206)

<a id="type-4ba5df9154c5d1"></a> **`::SeqChunkCumsumWorkspaceSize`**。

<a id="type-4ba5df9154c5d1-66be82"></a> tile 的表示 `TileState` 在此特化采用 `cub::ScanTileState<int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/seq_chunk_cumsum.cuh#L178)

<a id="type-b9840c11fa74d6"></a> **`::TEST`**。

<a id="type-b9840c11fa74d6-35773d"></a> `GenericLayout` 的坐标映射在该实例绑定为 `Layout<Shape<_8, _4>, Stride<_1, _8>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/layout/layout_operator.cu#L84)

<a id="type-b9840c11fa74d6-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/layout/layout_operator.cu#L85)

<a id="type-b9840c11fa74d6-2fc431"></a> `GenericLayout` 的坐标映射在该实例绑定为 `Layout<Shape<_8, _4>, Stride<_4, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/layout/layout_operator.cu#L94)

<a id="type-b9840c11fa74d6-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/layout/layout_operator.cu#L95)

<a id="type-b9840c11fa74d6-d4694f"></a> 坐标到存储偏移的映射 `GenericLayout` 在此特化采用 `decltype( composition( Swizzle<3,3,3>{}, Layout<Shape<_128, _64>, Stride<_64, _1>>{}) )`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/layout/layout_operator.cu#L108)

<a id="type-b9840c11fa74d6-3f01e8"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<half_t>::value, 64>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/layout/layout_operator.cu#L114)

<a id="type-b9840c11fa74d6-76b247"></a> 坐标到存储偏移的映射 `GenericLayout` 在此特化采用 `decltype( composition( Swizzle<3,3,4>{}, Layout<Shape<_128, _64>>{}) )`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/layout/layout_operator.cu#L125)

<a id="type-b9840c11fa74d6-ae5d4f"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<half_t>::value, 64>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/layout/layout_operator.cu#L131)

<a id="type-90518d09aab97c"></a> **`::TEST`**。

<a id="type-90518d09aab97c-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L100)

<a id="type-90518d09aab97c-76d4c7"></a> 线程到元素的映射 `ThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap<Shape, kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L104)

<a id="type-90518d09aab97c-f026be"></a> tile 几何 `ThreadTileShape` 在此特化采用 `layout::PitchLinearShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L172)

<a id="type-90518d09aab97c-3a9b0b"></a> 线程到元素的映射 `ThreadMap` 在此特化采用 `transform::PitchLinear2DThreadTileStripminedThreadMap<Shape, kThreads, ThreadTileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L177)

<a id="type-11f5f9d7a1b4a6"></a> **`::TEST`**。

<a id="type-11f5f9d7a1b4a6-8cab96"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleave>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_ref.cu#L166)

<a id="type-11f5f9d7a1b4a6-40e185"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleave>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_ref.cu#L199)

<a id="type-0222ff8797f376"></a> **`::TensorScaleBiasGemm`**。

<a id="type-0222ff8797f376-7a8d18"></a> tile 的表示 `OutputTile` 在此特化采用 `MatrixShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/reference/device/tensor_scale_bias.h#L258)

<a id="type-a4872f5bafd8e2"></a> **`::TestTileIterator`**。

<a id="type-a4872f5bafd8e2-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/04_tile_iterator/tile_iterator.cu#L130)

<a id="type-a4872f5bafd8e2-76d4c7"></a> 线程到元素的映射 `ThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap<Shape, kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/04_tile_iterator/tile_iterator.cu#L137)

<a id="type-572a535928f21c"></a> **`::_CCCL_TYPE_VISIBILITY_DEFAULT`**。条件 `编译分支 _CUDA_STD___MEMORY_UNIQUE_PTR_H`。

<a id="type-572a535928f21c-cfff03"></a> 元素表示 `element_type` 在此特化采用 `_Tp`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__memory/unique_ptr.h#L135)

<a id="type-88b3672fc0102d"></a> **`::_CCCL_TYPE_VISIBILITY_DEFAULT unique_ptr<_Tp[], _Dp>`**。条件 `编译分支 _CUDA_STD___MEMORY_UNIQUE_PTR_H`。

<a id="type-88b3672fc0102d-cfff03"></a> 元素表示 `element_type` 在此特化采用 `_Tp`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__memory/unique_ptr.h#L306)

<a id="type-2ac7d9069f7258"></a> **`::__allocator_construct_at_multidimensional`**。条件 `编译分支 _CUDA_STD___MEMORY_UNINITIALIZED_ALGORITHMS_H，条件分支 (is_array_v<_Tp>)`。

<a id="type-2ac7d9069f7258-1dc8e6"></a> 元素或操作数表示 `_Element` 在此特化采用 `remove_extent_t<_Tp>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__memory/uninitialized_algorithms.h#L402)

<a id="type-3b8d2c39458cb2"></a> **`::__allocator_destroy_multidimensional`**。条件 `编译分支 _CUDA_STD___MEMORY_UNINITIALIZED_ALGORITHMS_H，条件分支 (is_array_v<_ValueType>)`。

<a id="type-3b8d2c39458cb2-f329f4"></a> 元素或操作数表示 `_Element` 在此特化采用 `remove_extent_t<_ValueType>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__memory/uninitialized_algorithms.h#L368)

<a id="type-ec9c67d55bdefe"></a> **`::__detail::__shared_ptr_base`**。条件 `编译分支 __CUDAX_EXPERIMENTAL_UTILITY_SHARED_PTR`。

<a id="type-ec9c67d55bdefe-66f8cd"></a> 元素表示 `element_type` 在此特化采用 `_Ty`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__utility/shared_ptr.cuh#L86)

<a id="type-286f775d68e230"></a> **`::__dlpack_tensor<_Extents::rank()> __to_dlpack`**。条件 `编译分支 _CUDA___MDSPAN_MDSPAN_TO_DLPACK_H，编译分支 _CCCL_HAS_DLPACK()`。

<a id="type-286f775d68e230-cd87d0"></a> 元素表示 `__element_type` 在此特化采用 `::cuda::std::remove_cv_t<_ElementType>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__mdspan/mdspan_to_dlpack.h#L178)

<a id="type-da3ffcf0465c82"></a> **`::__offset`**。条件 `编译分支 _CUDA_STD___MDSPAN_LAYOUT_STRIDE_H`。

<a id="type-da3ffcf0465c82-ac6b31"></a> 坐标步长 `_StridedExtents` 随 `_StridedMapping` 的关联类型 `extents_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__mdspan/layout_stride.h#L188)

<a id="type-ca6f27bf593953"></a> **`::__to_mdspan`**。条件 `编译分支 _CUDA___MDSPAN_DLPACK_TO_MDSPAN_H，编译分支 _CCCL_HAS_DLPACK()`。

<a id="type-ca6f27bf593953-4a8960"></a> 元素表示 `__element_type` 随 `__mdspan_type` 的关联类型 `element_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__mdspan/dlpack_to_mdspan.h#L144)

<a id="type-18195400012103"></a> **`::__variant_get`**。条件 `编译分支 __CUDAX_EXECUTION_VARIANT`。

<a id="type-18195400012103-e60c1d"></a> 元素表示 `__element_t` 在此特化采用 `typename __variant_t::template __at<_Idx>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/variant.cuh#L64)

<a id="type-098934783f7035"></a> **`::activationDeepSeekKernel`**。

<a id="type-098934783f7035-227824"></a> 最终 kernel 类型 `KernelTraits` 在此特化采用 `KernelTraits<NumTokensPerCta>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L202)

<a id="type-55c43ca8068f40"></a> **`::apply_op`**。条件 `编译分支 !defined(CUDASTF_DISABLE_CODE_GENERATION) && _CCCL_CUDA_COMPILATION()`。

<a id="type-55c43ca8068f40-2102ae"></a> 元素或操作数表示 `ElementType` 在此特化采用 `typename ::std::tuple_element_t<i, tuple_ops>::first_type`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/parallel_for_scope.cuh#L170)

<a id="type-07706ef68da9be"></a> **`::compute_1d_scaling_factor_and_quantized_output`**。

<a id="type-07706ef68da9be-e3d54b"></a> 元素或操作数表示 `ElementSfD` 在此特化采用 `typename ElementTraits<typename EpilogueParams::EngineSfD::value_type>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L374)

<a id="type-aac545ce3db20e"></a> **`::compute_memory_reordering_atom`**。

<a id="type-aac545ce3db20e-ae6868"></a> 矩阵乘加路径 `MmaAtom` 在此特化采用 `decltype(SM90::GMMA::rs_op_selector<ElementMma, ElementMma, float, Shape<_64,_16,_32>>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L420)

<a id="type-aac545ce3db20e-a73883"></a> 矩阵乘加路径 `MmaTraits` 在此特化采用 `MMA_Traits<MmaAtom>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L421)

<a id="type-34cfd861dbe643"></a> **`::compute_memory_reordering_atom`**。

<a id="type-34cfd861dbe643-ae6868"></a> 矩阵乘加路径 `MmaAtom` 在此特化采用 `decltype(SM90::GMMA::rs_op_selector<ElementMma, ElementMma, float, Shape<_64,_16,_32>>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L361)

<a id="type-34cfd861dbe643-a73883"></a> 矩阵乘加路径 `MmaTraits` 在此特化采用 `MMA_Traits<MmaAtom>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L362)

<a id="type-b33de68b4dfc04"></a> **`::compute_no_write_output`**。条件 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_`。

<a id="type-b33de68b4dfc04-b87c71"></a> 矩阵乘加路径 `MmaAtomOld` 在此特化采用 `std::conditional_t<MAX_WINDOW_PAD_MMA_K == MMA_prop::K_BIG, MMA_prop::AtomK16, MMA_prop::AtomK8>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L707)

<a id="type-019e3dbecd30c2"></a> **`::compute_no_write_output_8bit`**。条件 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。

<a id="type-019e3dbecd30c2-b87c71"></a> 矩阵乘加路径 `MmaAtomOld` 在此特化采用 `std::conditional_t<MAX_WINDOW_PAD_MMA_K == MMA_prop::K_BIG, MMA_prop::AtomK16, MMA_prop::AtomK8>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1068)

<a id="type-cdbe80209b94e2"></a> **`::conjugated`**。条件 `编译分支 _CUDA_STD___LINALG_CONJUGATED_H`。

<a id="type-cdbe80209b94e2-0a4de3"></a> 元素表示 `__return_element_type` 随 `_NestedAccessor` 的关联类型 `element_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__linalg/conjugated.h#L125)

<a id="type-18abe296945806"></a> **`::conjugated`**。条件 `编译分支 _CUDA_STD___LINALG_CONJUGATED_H，条件分支 (is_arithmetic_v<__value_type> &#124;&#124; !__conj_if_needed::_HasConj<__value_type>)，前项的 else 分支`。

<a id="type-18abe296945806-aba0cc"></a> 元素表示 `__return_element_type` 在此特化采用 `typename conjugated_accessor<_Accessor>::element_type`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__linalg/conjugated.h#L113)

<a id="type-10589657552605"></a> **`::encode_state_replay_8bit`**。条件 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。

<a id="type-10589657552605-90b79e"></a> 矩阵乘加路径 `MmaAtomReplayType` 在此特化采用 `std::conditional_t<MAX_WINDOW_PAD_MMA_K == MMA_prop::K_BIG, MMA_prop::AtomK16, MMA_prop::AtomK8>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L565)

<a id="type-c77567fccfa96b"></a> **`::get_arguments`**。

<a id="type-c77567fccfa96b-3088fb"></a> `ProblemShapeType` 的形状在该实例绑定为 `Shape<int, int, int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L683)

<a id="type-17cf3ce6bd9698"></a> **`::gett_epilogue`**。

<a id="type-17cf3ce6bd9698-6bfb29"></a> 元素或操作数表示 `ElementSfD` 随 `EpilogueParams::TensorSFD` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L625)

<a id="type-17cf3ce6bd9698-107380"></a> 元素或操作数表示 `ElementAux` 随 `EpilogueParams::TensorAux` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L626)

<a id="type-cbf30d30870a61"></a> **`::gett_mainloop`**。

<a id="type-cbf30d30870a61-c59477"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename ElementTraits<typename MainloopParams::EngineSfA::value_type>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L534)

<a id="type-cbf30d30870a61-41dd0f"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename ElementTraits<typename MainloopParams::EngineSfB::value_type>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L535)

<a id="type-42c14014697236"></a> **`::initialize_reduce_add_linear_combination_cf32_cf32_cf32`**。

<a id="type-42c14014697236-106fe2"></a> 元素或操作数表示 `ElementWorkspace` 在此特化采用 `complex<float>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L219)

<a id="type-42c14014697236-50e82e"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementWorkspace>::value, ElementAccumulator, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L224)

<a id="type-42c14014697236-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L231)

<a id="type-c6bcb233523ca4"></a> **`::initialize_reduce_add_linear_combination_f16_f16_f16`**。

<a id="type-c6bcb233523ca4-87867b"></a> 元素或操作数表示 `ElementWorkspace` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L49)

<a id="type-c6bcb233523ca4-50e82e"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementWorkspace>::value, ElementAccumulator, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L54)

<a id="type-c6bcb233523ca4-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L61)

<a id="type-83bf924abca059"></a> **`::initialize_reduce_add_linear_combination_f32_f32_bf16`**。

<a id="type-83bf924abca059-1e9963"></a> 元素或操作数表示 `ElementWorkspace` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L117)

<a id="type-83bf924abca059-50e82e"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementWorkspace>::value, ElementAccumulator, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L122)

<a id="type-83bf924abca059-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L129)

<a id="type-e93f3cd4fa6395"></a> **`::initialize_reduce_add_linear_combination_f32_f32_f16`**。

<a id="type-e93f3cd4fa6395-1e9963"></a> 元素或操作数表示 `ElementWorkspace` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L83)

<a id="type-e93f3cd4fa6395-50e82e"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementWorkspace>::value, ElementAccumulator, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L88)

<a id="type-e93f3cd4fa6395-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L95)

<a id="type-9887b8ae3f5cc3"></a> **`::initialize_reduce_add_linear_combination_f32_f32_f32`**。

<a id="type-9887b8ae3f5cc3-1e9963"></a> 元素或操作数表示 `ElementWorkspace` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L151)

<a id="type-9887b8ae3f5cc3-50e82e"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementWorkspace>::value, ElementAccumulator, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L156)

<a id="type-9887b8ae3f5cc3-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L163)

<a id="type-8d35d3831d02d9"></a> **`::initialize_reduce_add_linear_combination_f64_f64_f64`**。

<a id="type-8d35d3831d02d9-8cfee3"></a> 元素或操作数表示 `ElementWorkspace` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L185)

<a id="type-8d35d3831d02d9-50e82e"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementWorkspace>::value, ElementAccumulator, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L190)

<a id="type-8d35d3831d02d9-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L197)

<a id="type-8e0e81b5e9fe64"></a> **`::load_data`**。条件 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。

<a id="type-8e0e81b5e9fe64-866524"></a> `CShape` 的形状在该实例绑定为 `Shape<Int<SmemT::NPREDICTED_SWIZZLE_R>, Int<DSTATE>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L754)

<a id="type-8e0e81b5e9fe64-85a83b"></a> `BShape` 的形状在该实例绑定为 `Shape<Int<NPREDICTED_PAD_MMA_N>, Int<DSTATE>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L755)

<a id="type-8e0e81b5e9fe64-6ac196"></a> `XShape` 的形状在该实例绑定为 `Shape<Int<NPREDICTED_PAD_MMA_M>, Int<D_PER_CTA>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L756)

<a id="type-8e0e81b5e9fe64-0411eb"></a> `ZShape` 的形状在该实例绑定为 `Shape<Int<SmemT::NPREDICTED_SWIZZLE_R>, Int<D_PER_CTA>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L757)

<a id="type-8e0e81b5e9fe64-286d99"></a> `OldBShape` 的形状在该实例绑定为 `Shape<Int<MAX_WINDOW_PAD_MMA_K>, Int<DSTATE>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L758)

<a id="type-8e0e81b5e9fe64-3a9af6"></a> `OxShape` 的形状在该实例绑定为 `Shape<Int<MAX_WINDOW_PAD_MMA_K>, Int<D_PER_CTA>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L759)

<a id="type-a4db1c666c0f37"></a> **`::load_post_pdl_wait_data`**。条件 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。

<a id="type-a4db1c666c0f37-866524"></a> `CShape` 的形状在该实例绑定为 `Shape<Int<SmemT::NPREDICTED_SWIZZLE_R>, Int<DSTATE>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L680)

<a id="type-a4db1c666c0f37-85a83b"></a> `BShape` 的形状在该实例绑定为 `Shape<Int<NPREDICTED_PAD_MMA_N>, Int<DSTATE>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L682)

<a id="type-a4db1c666c0f37-6ac196"></a> `XShape` 的形状在该实例绑定为 `Shape<Int<NPREDICTED_PAD_MMA_M>, Int<D_PER_CTA>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L683)

<a id="type-50c3c7f176be32"></a> **`::load_pre_pdl_wait_data`**。条件 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。

<a id="type-50c3c7f176be32-0411eb"></a> `ZShape` 的形状在该实例绑定为 `Shape<Int<SmemT::NPREDICTED_SWIZZLE_R>, Int<D_PER_CTA>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L550)

<a id="type-50c3c7f176be32-286d99"></a> `OldBShape` 的形状在该实例绑定为 `Shape<Int<MAX_WINDOW_PAD_MMA_K>, Int<DSTATE>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L552)

<a id="type-50c3c7f176be32-3a9af6"></a> `OxShape` 的形状在该实例绑定为 `Shape<Int<MAX_WINDOW_PAD_MMA_K>, Int<D_PER_CTA>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L553)

<a id="type-e9aae1ae2ae6fb"></a> **`::load_state_cta`**。条件 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。

<a id="type-e9aae1ae2ae6fb-6df860"></a> `ThrLayout` 的坐标映射在该实例绑定为 `Layout<Shape<_16, _8>, Stride<_8, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L441)

<a id="type-76f77c6680887f"></a> **`::load_tile_async`**。条件 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。

<a id="type-76f77c6680887f-fdb01b"></a> `ThrLayout` 的坐标映射在该实例绑定为 `Layout<Shape<_4, _8>, Stride<_8, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L364)

<a id="type-5c455f333abd7c"></a> **`::main`**。

<a id="type-5c455f333abd7c-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/02_dump_reg_shmem/dump_reg_shmem.cu#L138)

<a id="type-22bbe9fe4de3df"></a> **`::matrix_diff_inf_norm`**。

<a id="type-22bbe9fe4de3df-7a9e12"></a> 元素表示 `element_type` 随 `EngineType` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/print_error.hpp#L109)

<a id="type-ae2c5e6cb38664"></a> **`::matrix_inf_norm`**。

<a id="type-ae2c5e6cb38664-7a9e12"></a> 元素表示 `element_type` 随 `EngineType` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/print_error.hpp#L66)

<a id="type-7db444a0ca8ec4"></a> **`::namespace`**。条件 `编译分支 _CUDA_STD___LINALG_SCALED_H`。

<a id="type-7db444a0ca8ec4-4fe2b7"></a> 元素表示 `__scaled_element_type` 在此特化采用 `add_const_t<typename scaled_accessor<_ScalingFactor, _NestedAccessor>::element_type>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__linalg/scaled.h#L108)

<a id="type-348a350fd3673a"></a> **`::pointer_traits<__wrap_iter<_It>>`**。条件 `编译分支 _CUDA_STD___ITERATOR_WRAP_ITER_H`。

<a id="type-348a350fd3673a-e41b4c"></a> 元素表示 `element_type` 在此特化采用 `typename pointer_traits<_It>::element_type`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__iterator/wrap_iter.h#L232)

<a id="type-8e23e7d05593fe"></a> **`::reorder_tensor`**。

<a id="type-8e23e7d05593fe-a55df4"></a> `TileShape` 的形状在该实例绑定为 16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L493)

<a id="type-519c780c692656"></a> **`::reorder_tensor`**。

<a id="type-519c780c692656-a55df4"></a> `TileShape` 的形状在该实例绑定为 16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L434)

<a id="type-9c4e23b0b16b5a"></a> **`::replay_state_mma`**。条件 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_`。

<a id="type-9c4e23b0b16b5a-1d590b"></a> 矩阵乘加路径 `MmaAtomType` 在此特化采用 `std::conditional_t<MAX_WINDOW_PAD_MMA_K == MMA_prop::K_BIG, MMA_prop::AtomK16, MMA_prop::AtomK8>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L294)

<a id="type-b4eb3016adaa61"></a> **`::replay_state_mma_8bit_chain`**。条件 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。

<a id="type-b4eb3016adaa61-90b79e"></a> 矩阵乘加路径 `MmaAtomReplayType` 在此特化采用 `std::conditional_t<MAX_WINDOW_PAD_MMA_K == MMA_prop::K_BIG, MMA_prop::AtomK16, MMA_prop::AtomK8>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L281)

<a id="type-6ff38cdd6cdb7a"></a> **`::run_fp4_gemv_device`**。

<a id="type-6ff38cdd6cdb7a-9ceec1"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L793)

<a id="type-6ff38cdd6cdb7a-621370"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L797)

<a id="type-6ff38cdd6cdb7a-6a3344"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L804)

<a id="type-6ff38cdd6cdb7a-44136b"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L806)

<a id="type-6ff38cdd6cdb7a-3ec5c1"></a> 元素或操作数表示 `ElementAccumulatorMainloop` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L808)

<a id="type-6ff38cdd6cdb7a-661255"></a> `ThreadShape` 的M/N/K 形状在该实例绑定为 16×8。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L822)

<a id="type-7cff1e264bf58c"></a> **`::set`**。条件 `编译分支 !defined(CUDASTF_DISABLE_CODE_GENERATION) && _CCCL_CUDA_COMPILATION()`。

<a id="type-7cff1e264bf58c-2102ae"></a> 元素或操作数表示 `ElementType` 在此特化采用 `typename ::std::tuple_element_t<i, tuple_ops>::first_type`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/parallel_for_scope.cuh#L183)

<a id="type-ee546d9d494aed"></a> **`::smem_trans_and_interleave0189_mn_mn`**。条件 `编译分支 SRC_UTILS_UTILS_CUH_`。

<a id="type-ee546d9d494aed-2361e1"></a> 坐标到存储偏移的映射 `Layout` 随 `STensor` 的关联类型 `layout_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L467)

<a id="type-9d4552e1d0446b"></a> **`::store_old_x`**。条件 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。

<a id="type-9d4552e1d0446b-4f1724"></a> `ThrLayoutX` 的坐标映射在该实例绑定为 `Layout<Shape<_16, _8>, Stride<_8, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1581)

<a id="type-7ecd4fc42e9fa6"></a> **`::stride_to_layout_tag_A`**。

<a id="type-7ecd4fc42e9fa6-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/detail/layout.hpp#L214)

<a id="type-d20452226da549"></a> **`::stride_to_layout_tag_A`**。

<a id="type-d20452226da549-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/layout.hpp#L214)

<a id="type-242db06336d275"></a> **`::stride_to_layout_tag_B`**。

<a id="type-242db06336d275-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/detail/layout.hpp#L238)

<a id="type-2ad759a0d64bba"></a> **`::stride_to_layout_tag_B`**。

<a id="type-2ad759a0d64bba-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/layout.hpp#L238)

<a id="type-fdb223516baf4b"></a> **`::stride_to_layout_tag_C`**。

<a id="type-fdb223516baf4b-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/detail/layout.hpp#L256)

<a id="type-a9fea3859e95c5"></a> **`::stride_to_layout_tag_C`**。

<a id="type-a9fea3859e95c5-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/layout.hpp#L256)

[返回PORTABLE primitives 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
