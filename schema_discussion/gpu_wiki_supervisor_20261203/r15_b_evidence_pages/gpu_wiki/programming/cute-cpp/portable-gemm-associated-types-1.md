# PORTABLE gemm · 构建器与关联类型（1）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-5f88a4a4d7a124"></a> **`batched_gemv`**。

<a id="type-5f88a4a4d7a124-ee9c41"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 1×64×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L40)

<a id="type-5f88a4a4d7a124-0e908f"></a> `ThreadShape` 的M/N/K 形状在该实例绑定为 1×4×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L41)

<a id="type-5f88a4a4d7a124-656357"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 1×8×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L94)

<a id="type-5f88a4a4d7a124-eafb33"></a> `ThreadShape` 的M/N/K 形状在该实例绑定为 1×1×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L95)

<a id="type-5f88a4a4d7a124-92ca35"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 1×8×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L112)

<a id="type-5f88a4a4d7a124-962c30"></a> `ThreadShape` 的M/N/K 形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L113)

<a id="type-6680159cf24b02"></a> **`gemm_permute`**。

<a id="type-6680159cf24b02-977f30"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/gemm_permute.cu#L127)

<a id="type-d5d9bd49816cef"></a> **`ampere_fp64_tensorop_affine2_gemm`**。

<a id="type-d5d9bd49816cef-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L74)

<a id="type-d5d9bd49816cef-319078"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L75)

<a id="type-d5d9bd49816cef-ec40de"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L76)

<a id="type-d5d9bd49816cef-bc845e"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::AffineRank2ColumnMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L88)

<a id="type-d5d9bd49816cef-32696c"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::AffineRank2RowMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L89)

<a id="type-d5d9bd49816cef-dea615"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::AffineRankN<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L90)

<a id="type-d5d9bd49816cef-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L93)

<a id="type-d5d9bd49816cef-ad45ee"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 1, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L114)

<a id="type-3f89630e069caa"></a> **`ampere_tensorop_group_conv`**。

<a id="type-3f89630e069caa-506a9d"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L72)

<a id="type-3f89630e069caa-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L73)

<a id="type-3f89630e069caa-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L74)

<a id="type-3f89630e069caa-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L77)

<a id="type-3f89630e069caa-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L78)

<a id="type-3f89630e069caa-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L79)

<a id="type-3f89630e069caa-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L82)

<a id="type-3f89630e069caa-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L103)

<a id="type-fbec911927a42d"></a> **`ampere_sparse_tensorop_gemm`**。

<a id="type-fbec911927a42d-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L61)

<a id="type-fbec911927a42d-be1c6c"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `int4b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L62)

<a id="type-fbec911927a42d-909ea1"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `int4b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L63)

<a id="type-fbec911927a42d-792a40"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L68)

<a id="type-fbec911927a42d-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L69)

<a id="type-fbec911927a42d-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L70)

<a id="type-fbec911927a42d-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L73)

<a id="type-fbec911927a42d-7ba54a"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L79)

<a id="type-fbec911927a42d-6e1e17"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L82)

<a id="type-fbec911927a42d-3f8935"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 16×8×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L84)

<a id="type-fbec911927a42d-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L90)

<a id="type-fbec911927a42d-9d552a"></a> 元素或操作数表示 `ElementInputE` 随 `Gemm` 的关联类型 `ElementE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L119)

<a id="type-fbec911927a42d-468b08"></a> 坐标到存储偏移的映射 `LayoutInputE` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L120)

<a id="type-fbec911927a42d-de76ac"></a> 坐标到存储偏移的映射 `ReorderedLayoutInputE` 随 `Gemm` 的关联类型 `LayoutE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L121)

<a id="type-438cc63c44c7f2"></a> **`gemm_bias_relu`**。

<a id="type-438cc63c44c7f2-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L52)

<a id="type-438cc63c44c7f2-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L53)

<a id="type-438cc63c44c7f2-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L54)

<a id="type-438cc63c44c7f2-1ddf87"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L68)

<a id="type-438cc63c44c7f2-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L69)

<a id="type-438cc63c44c7f2-7c4768"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L70)

<a id="type-438cc63c44c7f2-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L73)

<a id="type-438cc63c44c7f2-a5942f"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L79)

<a id="type-438cc63c44c7f2-d0be5b"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L82)

<a id="type-438cc63c44c7f2-1f01c9"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 16×8×8。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L84)

<a id="type-6920fc5a4047e9"></a> **`ampere_gemm_universal_streamk_broadcast`**。

<a id="type-6920fc5a4047e9-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L115)

<a id="type-6920fc5a4047e9-7b03c0"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `epilogue::threadblock::OutputTileThreadLayout< ThreadblockShape, WarpShape, ElementC, AlignmentC, EVTEpilogueStages >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L177)

<a id="type-188b2b1c4ca811"></a> **`quaternion_conv`**。

<a id="type-188b2b1c4ca811-574de7"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/22_quaternion_conv/quaternion_conv.cu#L57)

<a id="type-188b2b1c4ca811-503a25"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/22_quaternion_conv/quaternion_conv.cu#L58)

<a id="type-188b2b1c4ca811-67113a"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/22_quaternion_conv/quaternion_conv.cu#L59)

<a id="type-188b2b1c4ca811-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/22_quaternion_conv/quaternion_conv.cu#L62)

<a id="type-188b2b1c4ca811-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/22_quaternion_conv/quaternion_conv.cu#L63)

<a id="type-188b2b1c4ca811-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/22_quaternion_conv/quaternion_conv.cu#L64)

<a id="type-188b2b1c4ca811-9bf842"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassSimt`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/22_quaternion_conv/quaternion_conv.cu#L67)

<a id="type-188b2b1c4ca811-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/22_quaternion_conv/quaternion_conv.cu#L91)

<a id="type-ef3508f8ab0c7d"></a> **`ampere_gemm_universal_streamk`**。

<a id="type-ef3508f8ab0c7d-d4d22c"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementC, AlignmentC, ElementAccumulator, ElementAccumulator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk.cu#L140)

<a id="type-d8100bcf8d5c4a"></a> **`depthwise_simt_conv2dfprop`**。

<a id="type-d8100bcf8d5c4a-ac2730"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L81)

<a id="type-d8100bcf8d5c4a-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L82)

<a id="type-d8100bcf8d5c4a-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L83)

<a id="type-d8100bcf8d5c4a-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L86)

<a id="type-d8100bcf8d5c4a-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L87)

<a id="type-d8100bcf8d5c4a-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L88)

<a id="type-d8100bcf8d5c4a-9bf842"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassSimt`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L91)

<a id="type-d8100bcf8d5c4a-74e18f"></a> 坐标步长 `StrideShape` 在此特化采用 `MatrixShape<1, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L132)

<a id="type-c070a1725c6b3a"></a> **`ampere_3d_fprop_mainloop_fusion`**。

<a id="type-c070a1725c6b3a-506a9d"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L78)

<a id="type-c070a1725c6b3a-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L79)

<a id="type-c070a1725c6b3a-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L80)

<a id="type-c070a1725c6b3a-734d86"></a> 元素或操作数表示 `ElementInputScaleBias` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L81)

<a id="type-c070a1725c6b3a-0b1744"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L84)

<a id="type-c070a1725c6b3a-f355fb"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L85)

<a id="type-c070a1725c6b3a-f4561c"></a> 坐标到存储偏移的映射 `LayoutInputScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L86)

<a id="type-c070a1725c6b3a-ddfa2e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L87)

<a id="type-c070a1725c6b3a-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L90)

<a id="type-c070a1725c6b3a-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L114)

<a id="type-e7d0a043a1bd88"></a> **`ampere_sparse_tensorop_gemm_universal`**。

<a id="type-e7d0a043a1bd88-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L61)

<a id="type-e7d0a043a1bd88-be1c6c"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `int4b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L62)

<a id="type-e7d0a043a1bd88-909ea1"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `int4b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L63)

<a id="type-e7d0a043a1bd88-792a40"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L68)

<a id="type-e7d0a043a1bd88-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L69)

<a id="type-e7d0a043a1bd88-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L70)

<a id="type-e7d0a043a1bd88-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L73)

<a id="type-e7d0a043a1bd88-7ba54a"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L79)

<a id="type-e7d0a043a1bd88-6e1e17"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L82)

<a id="type-e7d0a043a1bd88-3f8935"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 16×8×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L84)

<a id="type-e7d0a043a1bd88-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L90)

<a id="type-e7d0a043a1bd88-9d552a"></a> 元素或操作数表示 `ElementInputE` 随 `Gemm` 的关联类型 `ElementE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L119)

<a id="type-e7d0a043a1bd88-468b08"></a> 坐标到存储偏移的映射 `LayoutInputE` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L120)

<a id="type-e7d0a043a1bd88-de76ac"></a> 坐标到存储偏移的映射 `ReorderedLayoutInputE` 随 `Gemm` 的关联类型 `LayoutE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L121)

<a id="type-e4fb3b2558b768"></a> **`gemm_permute`**。

<a id="type-e4fb3b2558b768-977f30"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/gemm_permute.cu#L127)

<a id="type-6377035243fcc4"></a> **`ampere_sparse_tensorop_gemm_with_visitor`**。

<a id="type-6377035243fcc4-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L63)

<a id="type-6377035243fcc4-216657"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `int8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L64)

<a id="type-6377035243fcc4-bb96fc"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `int8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L65)

<a id="type-6377035243fcc4-792a40"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L70)

<a id="type-6377035243fcc4-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L71)

<a id="type-6377035243fcc4-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L72)

<a id="type-6377035243fcc4-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L81)

<a id="type-6377035243fcc4-6f01ed"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L87)

<a id="type-6377035243fcc4-889ad5"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L90)

<a id="type-6377035243fcc4-2f96c7"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 16×8×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L92)

<a id="type-6377035243fcc4-f8491d"></a> 线程到元素的映射 `BiasTileThreadMap` 在此特化采用 `epilogue::threadblock::OutputTileThreadLayout< ShapeMMAThreadBlock, ShapeMMAWarp, ElementComputeEpilogue, AlignmentComputeEpilogue, NumEVTEpilogueStages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L106)

<a id="type-6377035243fcc4-4e9ad0"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `epilogue::threadblock::OutputTileThreadLayout< ShapeMMAThreadBlock, ShapeMMAWarp, ElementOutput, AlignmentOutput, NumEVTEpilogueStages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L127)

<a id="type-6377035243fcc4-2034a5"></a> 元素或操作数表示 `ElementInputE` 随 `Gemm::GemmKernel` 的关联类型 `ElementE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L167)

<a id="type-6377035243fcc4-468b08"></a> 坐标到存储偏移的映射 `LayoutInputE` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L168)

<a id="type-6377035243fcc4-4e691b"></a> 坐标到存储偏移的映射 `ReorderedLayoutInputE` 随 `Gemm::GemmKernel` 的关联类型 `LayoutE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L169)

<a id="type-7e6719e7487fac"></a> **`splitk_gemm`**。

<a id="type-7e6719e7487fac-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/06_splitK_gemm/splitk_gemm.cu#L127)

<a id="type-7e6719e7487fac-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/06_splitK_gemm/splitk_gemm.cu#L128)

<a id="type-7e6719e7487fac-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/06_splitK_gemm/splitk_gemm.cu#L129)

<a id="type-7e6719e7487fac-1ddf87"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/06_splitK_gemm/splitk_gemm.cu#L134)

<a id="type-7e6719e7487fac-65c1cc"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/06_splitK_gemm/splitk_gemm.cu#L135)

<a id="type-7e6719e7487fac-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/06_splitK_gemm/splitk_gemm.cu#L136)

<a id="type-7e6719e7487fac-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/06_splitK_gemm/splitk_gemm.cu#L139)

<a id="type-7e6719e7487fac-a5942f"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/06_splitK_gemm/splitk_gemm.cu#L145)

<a id="type-7e6719e7487fac-d0be5b"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/06_splitK_gemm/splitk_gemm.cu#L148)

<a id="type-7e6719e7487fac-dd87fc"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 8×8×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/06_splitK_gemm/splitk_gemm.cu#L150)

<a id="type-7e6719e7487fac-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/06_splitK_gemm/splitk_gemm.cu#L153)

<a id="type-e9736dc7ce2d11"></a> **`dual_gemm`**。

<a id="type-e9736dc7ce2d11-bc83af"></a> 回写路径 `EpilogueOutputOp0` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementCompute, kScaleType >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/dual_gemm.cu#L93)

<a id="type-e9736dc7ce2d11-d2db22"></a> 回写路径 `EpilogueOutputOp1` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementCompute, kScaleType >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/dual_gemm.cu#L100)

<a id="type-e9736dc7ce2d11-931b2b"></a> 回写路径 `EpilogueOutputOp2` 在此特化采用 `epilogue::thread::LeftSiLUAndMul< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementOutput, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/dual_gemm.cu#L107)

<a id="type-b90f98df4e8965"></a> **`batched_gemv`**。

<a id="type-b90f98df4e8965-ee9c41"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 1×64×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L40)

<a id="type-b90f98df4e8965-0e908f"></a> `ThreadShape` 的M/N/K 形状在该实例绑定为 1×4×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L41)

<a id="type-b90f98df4e8965-656357"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 1×8×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L94)

<a id="type-b90f98df4e8965-eafb33"></a> `ThreadShape` 的M/N/K 形状在该实例绑定为 1×1×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L95)

<a id="type-b90f98df4e8965-92ca35"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 1×8×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L112)

<a id="type-b90f98df4e8965-962c30"></a> `ThreadShape` 的M/N/K 形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L113)

<a id="type-dfc28bce1687d2"></a> **`ada_fp8_gemm`**。

<a id="type-dfc28bce1687d2-fc4f90"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `ElementOutput`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L87)

<a id="type-7afbcf376413ba"></a> **`turing_tensorop_gemm`**。

<a id="type-7afbcf376413ba-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L138)

<a id="type-7afbcf376413ba-216657"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `int8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L139)

<a id="type-7afbcf376413ba-bb96fc"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `int8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L140)

<a id="type-7afbcf376413ba-792a40"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L145)

<a id="type-7afbcf376413ba-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L146)

<a id="type-7afbcf376413ba-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L147)

<a id="type-7afbcf376413ba-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L150)

<a id="type-7afbcf376413ba-215d1f"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×256×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L156)

<a id="type-7afbcf376413ba-4504a8"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L159)

<a id="type-7afbcf376413ba-0a6c51"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 8×8×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L161)

<a id="type-7afbcf376413ba-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L167)

<a id="type-bdcc5c517a132e"></a> **`fprop_per_channel_bias`**。

<a id="type-bdcc5c517a132e-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L61)

<a id="type-bdcc5c517a132e-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L62)

<a id="type-bdcc5c517a132e-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L63)

<a id="type-bdcc5c517a132e-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L66)

<a id="type-bdcc5c517a132e-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L67)

<a id="type-bdcc5c517a132e-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L68)

<a id="type-bdcc5c517a132e-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L71)

<a id="type-ad0809a6d8c338"></a> **`ampere_3xtf32_fast_accurate_tensorop_fprop`**。

<a id="type-ad0809a6d8c338-506a9d"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L65)

<a id="type-ad0809a6d8c338-c0d3ba"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L66)

<a id="type-ad0809a6d8c338-1c7ae1"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L67)

<a id="type-ad0809a6d8c338-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L70)

<a id="type-ad0809a6d8c338-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L71)

<a id="type-ad0809a6d8c338-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L72)

<a id="type-ad0809a6d8c338-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L75)

<a id="type-ad0809a6d8c338-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L99)

<a id="type-fa13da4801f655"></a> **`ampere_tensorop_conv2dfprop`**。

<a id="type-fa13da4801f655-506a9d"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L235)

<a id="type-fa13da4801f655-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L236)

<a id="type-fa13da4801f655-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L237)

<a id="type-fa13da4801f655-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L240)

<a id="type-fa13da4801f655-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L241)

<a id="type-fa13da4801f655-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L242)

<a id="type-fa13da4801f655-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L245)

<a id="type-fa13da4801f655-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L273)

<a id="type-741277d918df1a"></a> **`volta_tensorop_gemm`**。

<a id="type-741277d918df1a-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L139)

<a id="type-741277d918df1a-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L140)

<a id="type-741277d918df1a-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L141)

<a id="type-741277d918df1a-1ddf87"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L146)

<a id="type-741277d918df1a-65c1cc"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L147)

<a id="type-741277d918df1a-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L148)

<a id="type-741277d918df1a-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L151)

<a id="type-741277d918df1a-a5942f"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L157)

<a id="type-741277d918df1a-d0be5b"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L160)

<a id="type-741277d918df1a-dd87fc"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 8×8×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L162)

<a id="type-741277d918df1a-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L168)

<a id="type-d661269a600250"></a> **`ampere_sparse_tensorop_gemm`**。

<a id="type-d661269a600250-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L61)

<a id="type-d661269a600250-be1c6c"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `int4b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L62)

<a id="type-d661269a600250-909ea1"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `int4b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L63)

<a id="type-d661269a600250-792a40"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L68)

<a id="type-d661269a600250-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L69)

<a id="type-d661269a600250-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L70)

<a id="type-d661269a600250-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L73)

<a id="type-d661269a600250-7ba54a"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L79)

<a id="type-d661269a600250-6e1e17"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L82)

<a id="type-d661269a600250-3f8935"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 16×8×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L84)

<a id="type-d661269a600250-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L90)

<a id="type-d661269a600250-9d552a"></a> 元素或操作数表示 `ElementInputE` 随 `Gemm` 的关联类型 `ElementE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L119)

<a id="type-d661269a600250-468b08"></a> 坐标到存储偏移的映射 `LayoutInputE` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L120)

<a id="type-d661269a600250-de76ac"></a> 坐标到存储偏移的映射 `ReorderedLayoutInputE` 随 `Gemm` 的关联类型 `LayoutE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L121)

<a id="type-80a9da1f5ccb8c"></a> **`ampere_fp64_tensorop_affine2_gemm`**。

<a id="type-80a9da1f5ccb8c-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L74)

<a id="type-80a9da1f5ccb8c-319078"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L75)

<a id="type-80a9da1f5ccb8c-ec40de"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L76)

<a id="type-80a9da1f5ccb8c-bc845e"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::AffineRank2ColumnMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L88)

<a id="type-80a9da1f5ccb8c-32696c"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::AffineRank2RowMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L89)

<a id="type-80a9da1f5ccb8c-dea615"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::AffineRankN<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L90)

<a id="type-80a9da1f5ccb8c-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L93)

<a id="type-80a9da1f5ccb8c-ad45ee"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 1, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L114)

<a id="type-f3136225161185"></a> **`ampere_tensorop_conv2dfprop`**。

<a id="type-f3136225161185-506a9d"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L235)

<a id="type-f3136225161185-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L236)

<a id="type-f3136225161185-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L237)

<a id="type-f3136225161185-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L240)

<a id="type-f3136225161185-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L241)

<a id="type-f3136225161185-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L242)

<a id="type-f3136225161185-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L245)

<a id="type-f3136225161185-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L273)

<a id="type-ee25c914948ba0"></a> **`ada_fp8_gemm`**。

<a id="type-ee25c914948ba0-fc4f90"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `ElementOutput`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L87)

<a id="type-c043d45b567c80"></a> **`rms_norm`**。

<a id="type-c043d45b567c80-36decd"></a> 元素或操作数表示 `ElementType` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/rms_norm.cu#L40)

<a id="type-c043d45b567c80-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/rms_norm.cu#L41)

<a id="type-72947d392002cb"></a> **`ampere_fp64_tensorop_affine2_gemm`**。

<a id="type-72947d392002cb-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L74)

<a id="type-72947d392002cb-319078"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L75)

<a id="type-72947d392002cb-ec40de"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L76)

<a id="type-72947d392002cb-bc845e"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::AffineRank2ColumnMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L88)

<a id="type-72947d392002cb-32696c"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::AffineRank2RowMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L89)

<a id="type-72947d392002cb-dea615"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::AffineRankN<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L90)

<a id="type-72947d392002cb-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L93)

<a id="type-72947d392002cb-ad45ee"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 1, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L114)

<a id="type-117fe68c8ee811"></a> **`volta_tensorop_gemm`**。

<a id="type-117fe68c8ee811-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L139)

<a id="type-117fe68c8ee811-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L140)

<a id="type-117fe68c8ee811-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L141)

<a id="type-117fe68c8ee811-1ddf87"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L146)

<a id="type-117fe68c8ee811-65c1cc"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L147)

<a id="type-117fe68c8ee811-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L148)

<a id="type-117fe68c8ee811-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L151)

<a id="type-117fe68c8ee811-a5942f"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L157)

<a id="type-117fe68c8ee811-d0be5b"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L160)

<a id="type-117fe68c8ee811-dd87fc"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 8×8×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L162)

<a id="type-117fe68c8ee811-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L168)

<a id="type-14dec73123a13e"></a> **`turing_tensorop_gemm`**。

<a id="type-14dec73123a13e-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L138)

<a id="type-14dec73123a13e-216657"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `int8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L139)

<a id="type-14dec73123a13e-bb96fc"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `int8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L140)

<a id="type-14dec73123a13e-792a40"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L145)

<a id="type-14dec73123a13e-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L146)

<a id="type-14dec73123a13e-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L147)

<a id="type-14dec73123a13e-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L150)

<a id="type-14dec73123a13e-215d1f"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×256×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L156)

<a id="type-14dec73123a13e-4504a8"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L159)

<a id="type-14dec73123a13e-0a6c51"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 8×8×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L161)

<a id="type-14dec73123a13e-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L167)

<a id="type-0960aeb5ccbd7c"></a> **`turing_tensorop_conv2dfprop`**。

<a id="type-0960aeb5ccbd7c-506a9d"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L149)

<a id="type-0960aeb5ccbd7c-be1c6c"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `int4b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L150)

<a id="type-0960aeb5ccbd7c-909ea1"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `int4b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L151)

<a id="type-0960aeb5ccbd7c-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L154)

<a id="type-0960aeb5ccbd7c-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L155)

<a id="type-0960aeb5ccbd7c-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L156)

<a id="type-0960aeb5ccbd7c-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L159)

<a id="type-0960aeb5ccbd7c-faddcb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombinationClamp< ElementOutput, 8, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L180)

<a id="type-96bf74bcc96980"></a> **`gemm_bias_relu`**。

<a id="type-96bf74bcc96980-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L52)

<a id="type-96bf74bcc96980-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L53)

<a id="type-96bf74bcc96980-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L54)

<a id="type-96bf74bcc96980-1ddf87"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L68)

<a id="type-96bf74bcc96980-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L69)

<a id="type-96bf74bcc96980-7c4768"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L70)

<a id="type-96bf74bcc96980-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L73)

<a id="type-96bf74bcc96980-a5942f"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L79)

<a id="type-96bf74bcc96980-d0be5b"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L82)

<a id="type-96bf74bcc96980-1f01c9"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 16×8×8。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L84)

<a id="type-1f0a2c34ac6859"></a> **`turing_tensorop_conv2dfprop`**。

<a id="type-1f0a2c34ac6859-506a9d"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L149)

<a id="type-1f0a2c34ac6859-be1c6c"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `int4b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L150)

<a id="type-1f0a2c34ac6859-909ea1"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `int4b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L151)

<a id="type-1f0a2c34ac6859-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L154)

<a id="type-1f0a2c34ac6859-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L155)

<a id="type-1f0a2c34ac6859-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L156)

<a id="type-1f0a2c34ac6859-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L159)

<a id="type-1f0a2c34ac6859-faddcb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombinationClamp< ElementOutput, 8, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L180)

<a id="type-c13c48e9ef11b9"></a> **`turing_tensorop_gemm`**。

<a id="type-c13c48e9ef11b9-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L138)

<a id="type-c13c48e9ef11b9-216657"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `int8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L139)

<a id="type-c13c48e9ef11b9-bb96fc"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `int8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L140)

<a id="type-c13c48e9ef11b9-792a40"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L145)

<a id="type-c13c48e9ef11b9-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L146)

<a id="type-c13c48e9ef11b9-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L147)

<a id="type-c13c48e9ef11b9-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L150)

<a id="type-c13c48e9ef11b9-215d1f"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×256×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L156)

<a id="type-c13c48e9ef11b9-4504a8"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L159)

<a id="type-c13c48e9ef11b9-0a6c51"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 8×8×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L161)

<a id="type-c13c48e9ef11b9-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L167)

<a id="type-e1162e5b167ef4"></a> **`ampere_gemm_operand_reduction_fusion`**。

<a id="type-e1162e5b167ef4-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L69)

<a id="type-e1162e5b167ef4-9bf846"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L70)

<a id="type-e1162e5b167ef4-232227"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L71)

<a id="type-e1162e5b167ef4-1ddf87"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L74)

<a id="type-e1162e5b167ef4-65c1cc"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L75)

<a id="type-e1162e5b167ef4-7c4768"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L76)

<a id="type-e1162e5b167ef4-e974c6"></a> 坐标到存储偏移的映射 `LayoutGemmKReduction` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L78)

<a id="type-e1162e5b167ef4-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L81)

<a id="type-e1162e5b167ef4-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L111)

<a id="type-e1162e5b167ef4-2d9078"></a> 最终 kernel 类型 `ReduceGemmSplitKKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< ReduceGemmSplitKShape, EpilogueOp, ReduceOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L149)

<a id="type-e1162e5b167ef4-54a043"></a> 最终 kernel 类型 `ReduceVectorSplitKKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< ReduceVectorSplitKShape, DummyEpilogueOp, ReduceOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L169)

<a id="type-73f6bf811335d6"></a> **`splitk_gemm`**。

<a id="type-73f6bf811335d6-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/06_splitK_gemm/splitk_gemm.cu#L127)

<a id="type-73f6bf811335d6-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/06_splitK_gemm/splitk_gemm.cu#L128)

<a id="type-73f6bf811335d6-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/06_splitK_gemm/splitk_gemm.cu#L129)

<a id="type-73f6bf811335d6-1ddf87"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/06_splitK_gemm/splitk_gemm.cu#L134)

<a id="type-73f6bf811335d6-65c1cc"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/06_splitK_gemm/splitk_gemm.cu#L135)

<a id="type-73f6bf811335d6-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/06_splitK_gemm/splitk_gemm.cu#L136)

<a id="type-73f6bf811335d6-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/06_splitK_gemm/splitk_gemm.cu#L139)

<a id="type-73f6bf811335d6-a5942f"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/06_splitK_gemm/splitk_gemm.cu#L145)

<a id="type-73f6bf811335d6-d0be5b"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/06_splitK_gemm/splitk_gemm.cu#L148)

<a id="type-73f6bf811335d6-dd87fc"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 8×8×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/06_splitK_gemm/splitk_gemm.cu#L150)

<a id="type-73f6bf811335d6-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/06_splitK_gemm/splitk_gemm.cu#L153)

<a id="type-2fa9d4e79c598e"></a> **`ampere_gemm_universal_streamk`**。

<a id="type-2fa9d4e79c598e-d4d22c"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementC, AlignmentC, ElementAccumulator, ElementAccumulator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk.cu#L140)

<a id="type-3779c8d80965b7"></a> **`ampere_sparse_tensorop_gemm_universal`**。

<a id="type-3779c8d80965b7-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L61)

<a id="type-3779c8d80965b7-be1c6c"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `int4b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L62)

<a id="type-3779c8d80965b7-909ea1"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `int4b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L63)

<a id="type-3779c8d80965b7-792a40"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L68)

<a id="type-3779c8d80965b7-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L69)

<a id="type-3779c8d80965b7-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L70)

<a id="type-3779c8d80965b7-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L73)

<a id="type-3779c8d80965b7-7ba54a"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L79)

<a id="type-3779c8d80965b7-6e1e17"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L82)

<a id="type-3779c8d80965b7-3f8935"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 16×8×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L84)

<a id="type-3779c8d80965b7-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L90)

<a id="type-3779c8d80965b7-9d552a"></a> 元素或操作数表示 `ElementInputE` 随 `Gemm` 的关联类型 `ElementE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L119)

<a id="type-3779c8d80965b7-468b08"></a> 坐标到存储偏移的映射 `LayoutInputE` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L120)

<a id="type-3779c8d80965b7-de76ac"></a> 坐标到存储偏移的映射 `ReorderedLayoutInputE` 随 `Gemm` 的关联类型 `LayoutE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L121)

<a id="type-57eab2dd73e59f"></a> **`ampere_sparse_tensorop_gemm_with_visitor`**。

<a id="type-57eab2dd73e59f-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L63)

<a id="type-57eab2dd73e59f-216657"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `int8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L64)

<a id="type-57eab2dd73e59f-bb96fc"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `int8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L65)

<a id="type-57eab2dd73e59f-792a40"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L70)

<a id="type-57eab2dd73e59f-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L71)

<a id="type-57eab2dd73e59f-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L72)

<a id="type-57eab2dd73e59f-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L81)

<a id="type-57eab2dd73e59f-6f01ed"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L87)

<a id="type-57eab2dd73e59f-889ad5"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L90)

<a id="type-57eab2dd73e59f-2f96c7"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 16×8×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L92)

<a id="type-57eab2dd73e59f-f8491d"></a> 线程到元素的映射 `BiasTileThreadMap` 在此特化采用 `epilogue::threadblock::OutputTileThreadLayout< ShapeMMAThreadBlock, ShapeMMAWarp, ElementComputeEpilogue, AlignmentComputeEpilogue, NumEVTEpilogueStages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L106)

<a id="type-57eab2dd73e59f-4e9ad0"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `epilogue::threadblock::OutputTileThreadLayout< ShapeMMAThreadBlock, ShapeMMAWarp, ElementOutput, AlignmentOutput, NumEVTEpilogueStages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L127)

<a id="type-57eab2dd73e59f-2034a5"></a> 元素或操作数表示 `ElementInputE` 随 `Gemm::GemmKernel` 的关联类型 `ElementE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L167)

<a id="type-57eab2dd73e59f-468b08"></a> 坐标到存储偏移的映射 `LayoutInputE` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L168)

<a id="type-57eab2dd73e59f-4e691b"></a> 坐标到存储偏移的映射 `ReorderedLayoutInputE` 随 `Gemm::GemmKernel` 的关联类型 `LayoutE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L169)

<a id="type-3cefa5a503df08"></a> **`30_wgrad_split_k`**。

<a id="type-3cefa5a503df08-506a9d"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L69)

<a id="type-3cefa5a503df08-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L70)

<a id="type-3cefa5a503df08-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L71)

<a id="type-3cefa5a503df08-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L75)

<a id="type-3cefa5a503df08-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L76)

<a id="type-3cefa5a503df08-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L77)

<a id="type-3cefa5a503df08-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L80)

<a id="type-3cefa5a503df08-c5481e"></a> 回写路径 `EpilogueOpGEMM` 在此特化采用 `epilogue::thread::LinearCombination< ElementCompute, 128 / sizeof_bits<ElementCompute>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L110)

<a id="type-3cefa5a503df08-0de7b8"></a> 回写路径 `EpilogueOpReduction` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L119)

<a id="type-3cefa5a503df08-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L149)

<a id="type-3cefa5a503df08-2dc563"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< MatrixShape<4, 32 * EpilogueOutputOp::kCount>, EpilogueOutputOp, ReductionOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L155)

<a id="type-3cefa5a503df08-411676"></a> 坐标步长 `ReductionStrideIndex` 随 `ReductionDevice` 的关联类型 `StrideIndex` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L162)

<a id="type-5b38445021e415"></a> **`ada_fp8_gemm`**。

<a id="type-5b38445021e415-fc4f90"></a> 元素或操作数表示 `ElementAuxOutput` 在此特化采用 `ElementOutput`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L87)

<a id="type-8451b9e4764544"></a> **`volta_tensorop_gemm`**。

<a id="type-8451b9e4764544-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L139)

<a id="type-8451b9e4764544-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L140)

<a id="type-8451b9e4764544-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L141)

<a id="type-8451b9e4764544-1ddf87"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L146)

<a id="type-8451b9e4764544-65c1cc"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L147)

<a id="type-8451b9e4764544-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L148)

<a id="type-8451b9e4764544-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L151)

<a id="type-8451b9e4764544-a5942f"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L157)

<a id="type-8451b9e4764544-d0be5b"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L160)

<a id="type-8451b9e4764544-dd87fc"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 8×8×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L162)

<a id="type-8451b9e4764544-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L168)

<a id="type-c2f83cbd0ac8dc"></a> **`ampere_fprop_mainloop_fusion`**。

<a id="type-c2f83cbd0ac8dc-506a9d"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L78)

<a id="type-c2f83cbd0ac8dc-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L79)

<a id="type-c2f83cbd0ac8dc-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L80)

<a id="type-c2f83cbd0ac8dc-734d86"></a> 元素或操作数表示 `ElementInputScaleBias` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L81)

<a id="type-c2f83cbd0ac8dc-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L84)

<a id="type-c2f83cbd0ac8dc-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L85)

<a id="type-c2f83cbd0ac8dc-f4561c"></a> 坐标到存储偏移的映射 `LayoutInputScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L86)

<a id="type-c2f83cbd0ac8dc-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L87)

<a id="type-c2f83cbd0ac8dc-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L90)

<a id="type-c2f83cbd0ac8dc-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L114)

<a id="type-49da1ed9bba178"></a> **`ampere_gemm_operand_reduction_fusion`**。

<a id="type-49da1ed9bba178-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L69)

<a id="type-49da1ed9bba178-9bf846"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L70)

<a id="type-49da1ed9bba178-232227"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L71)

<a id="type-49da1ed9bba178-1ddf87"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L74)

<a id="type-49da1ed9bba178-65c1cc"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L75)

<a id="type-49da1ed9bba178-7c4768"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L76)

<a id="type-49da1ed9bba178-e974c6"></a> 坐标到存储偏移的映射 `LayoutGemmKReduction` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L78)

<a id="type-49da1ed9bba178-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L81)

<a id="type-49da1ed9bba178-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L111)

<a id="type-49da1ed9bba178-2d9078"></a> 最终 kernel 类型 `ReduceGemmSplitKKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< ReduceGemmSplitKShape, EpilogueOp, ReduceOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L149)

<a id="type-49da1ed9bba178-54a043"></a> 最终 kernel 类型 `ReduceVectorSplitKKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< ReduceVectorSplitKShape, DummyEpilogueOp, ReduceOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L169)

<a id="type-11d5573e40b875"></a> **`ampere_gemm_universal_streamk_broadcast`**。

<a id="type-11d5573e40b875-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L115)

<a id="type-11d5573e40b875-7b03c0"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `epilogue::threadblock::OutputTileThreadLayout< ThreadblockShape, WarpShape, ElementC, AlignmentC, EVTEpilogueStages >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L177)

<a id="type-0d867005c6947f"></a> **`dual_gemm`**。

<a id="type-0d867005c6947f-bc83af"></a> 回写路径 `EpilogueOutputOp0` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementCompute, kScaleType >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm.cu#L93)

<a id="type-0d867005c6947f-d2db22"></a> 回写路径 `EpilogueOutputOp1` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementCompute, kScaleType >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm.cu#L100)

<a id="type-0d867005c6947f-931b2b"></a> 回写路径 `EpilogueOutputOp2` 在此特化采用 `epilogue::thread::LeftSiLUAndMul< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementOutput, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm.cu#L107)

<a id="type-a2e0203709c91f"></a> **`ampere_wgrad_mainloop_fusion`**。

<a id="type-a2e0203709c91f-506a9d"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L75)

<a id="type-a2e0203709c91f-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L76)

<a id="type-a2e0203709c91f-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L77)

<a id="type-a2e0203709c91f-734d86"></a> 元素或操作数表示 `ElementInputScaleBias` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L78)

<a id="type-a2e0203709c91f-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L81)

<a id="type-a2e0203709c91f-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L82)

<a id="type-a2e0203709c91f-f4561c"></a> 坐标到存储偏移的映射 `LayoutInputScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L83)

<a id="type-a2e0203709c91f-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L84)

<a id="type-a2e0203709c91f-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L87)

<a id="type-a2e0203709c91f-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L111)

<a id="type-1e08994bbf3e1f"></a> **`34_transposed_conv2d`**。

<a id="type-1e08994bbf3e1f-ac2730"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L67)

<a id="type-1e08994bbf3e1f-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L68)

<a id="type-1e08994bbf3e1f-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L69)

<a id="type-1e08994bbf3e1f-ec7fae"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L73)

<a id="type-1e08994bbf3e1f-356694"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L74)

<a id="type-1e08994bbf3e1f-ddc101"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L75)

<a id="type-1e08994bbf3e1f-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L78)

<a id="type-1e08994bbf3e1f-7bbe8a"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementCompute, 128 / sizeof_bits<ElementCompute>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L102)

<a id="type-45d6d8729ac86c"></a> **`dual_gemm`**。条件 `编译分支 0`。

<a id="type-45d6d8729ac86c-f4f46e"></a> 元素或操作数表示 `ElementOperandA` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/dual_gemm.cu#L76)

<a id="type-45d6d8729ac86c-a0a2ac"></a> 元素或操作数表示 `ElementOperandB` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/dual_gemm.cu#L77)

<a id="type-5d073f1bab73a0"></a> **`dual_gemm`**。条件 `编译分支 0`。

<a id="type-5d073f1bab73a0-f4f46e"></a> 元素或操作数表示 `ElementOperandA` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm.cu#L76)

<a id="type-5d073f1bab73a0-a0a2ac"></a> 元素或操作数表示 `ElementOperandB` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm.cu#L77)

<a id="type-30ed561b30d424"></a> **`dual_gemm`**。条件 `编译分支 0，前项的 else 分支`。

<a id="type-30ed561b30d424-15ab93"></a> 元素或操作数表示 `ElementOperandA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/dual_gemm.cu#L82)

<a id="type-30ed561b30d424-c30f5b"></a> 元素或操作数表示 `ElementOperandB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/dual_gemm.cu#L83)

<a id="type-15b8538c2ff677"></a> **`dual_gemm`**。条件 `编译分支 0，前项的 else 分支`。

<a id="type-15b8538c2ff677-15ab93"></a> 元素或操作数表示 `ElementOperandA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm.cu#L82)

<a id="type-15b8538c2ff677-c30f5b"></a> 元素或操作数表示 `ElementOperandB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm.cu#L83)

<a id="type-24ecf06d448093"></a> **`65_distributed_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90A_ENABLED) && \ (__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 6))`。

<a id="type-24ecf06d448093-90e25c"></a> `TileShape` 的形状在该实例绑定为 128×256×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/65_distributed_gemm/65_distributed_gemm.cu#L180)

<a id="type-24ecf06d448093-cf2999"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedPingpong`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/65_distributed_gemm/65_distributed_gemm.cu#L183)

<a id="type-24ecf06d448093-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/65_distributed_gemm/65_distributed_gemm.cu#L185)

<a id="type-24ecf06d448093-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/65_distributed_gemm/65_distributed_gemm.cu#L209)

<a id="type-24ecf06d448093-0107c6"></a> 最终 kernel 类型 `DistGemmKernel` 在此特化采用 `distributed::kernel::DistributedGemmKernelWrapper< GemmKernel, DistSchedule >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/65_distributed_gemm/65_distributed_gemm.cu#L219)

<a id="type-27e220194e5bf9"></a> **`65_distributed_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED) && \ (__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 4))`。

<a id="type-27e220194e5bf9-90e25c"></a> `TileShape` 的形状在该实例绑定为 128×256×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/65_distributed_gemm.cu#L181)

<a id="type-27e220194e5bf9-cf2999"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedPingpong`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/65_distributed_gemm.cu#L184)

<a id="type-27e220194e5bf9-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/65_distributed_gemm.cu#L186)

<a id="type-27e220194e5bf9-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/65_distributed_gemm.cu#L210)

<a id="type-27e220194e5bf9-0107c6"></a> 最终 kernel 类型 `DistGemmKernel` 在此特化采用 `distributed::kernel::DistributedGemmKernelWrapper< GemmKernel, DistSchedule >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/65_distributed_gemm.cu#L220)

<a id="type-15a5cb4bcd8f10"></a> **`65_distributed_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED) && \ (__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 6))`。

<a id="type-15a5cb4bcd8f10-90e25c"></a> `TileShape` 的形状在该实例绑定为 128×256×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/65_distributed_gemm/65_distributed_gemm.cu#L180)

<a id="type-15a5cb4bcd8f10-cf2999"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedPingpong`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/65_distributed_gemm/65_distributed_gemm.cu#L183)

<a id="type-15a5cb4bcd8f10-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/65_distributed_gemm/65_distributed_gemm.cu#L185)

<a id="type-15a5cb4bcd8f10-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/65_distributed_gemm/65_distributed_gemm.cu#L209)

<a id="type-15a5cb4bcd8f10-0107c6"></a> 最终 kernel 类型 `DistGemmKernel` 在此特化采用 `distributed::kernel::DistributedGemmKernelWrapper< GemmKernel, DistSchedule >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/65_distributed_gemm/65_distributed_gemm.cu#L219)

<a id="type-7dfb58bbc68b0e"></a> **`65_distributed_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED) && \ (__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 6))`。

<a id="type-7dfb58bbc68b0e-90e25c"></a> `TileShape` 的形状在该实例绑定为 128×256×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/65_distributed_gemm/65_distributed_gemm.cu#L180)

<a id="type-7dfb58bbc68b0e-cf2999"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedPingpong`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/65_distributed_gemm/65_distributed_gemm.cu#L183)

<a id="type-7dfb58bbc68b0e-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/65_distributed_gemm/65_distributed_gemm.cu#L185)

<a id="type-7dfb58bbc68b0e-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/65_distributed_gemm/65_distributed_gemm.cu#L209)

<a id="type-7dfb58bbc68b0e-0107c6"></a> 最终 kernel 类型 `DistGemmKernel` 在此特化采用 `distributed::kernel::DistributedGemmKernelWrapper< GemmKernel, DistSchedule >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/65_distributed_gemm/65_distributed_gemm.cu#L219)

<a id="type-e84eaed8bf3583"></a> **`::384, 1) __global__ static void`**。

<a id="type-e84eaed8bf3583-70abe0"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `typename PipelineTmaAsync<Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L84)

<a id="type-f3b6004e46113f"></a> **`::384, 1) __global__ static void`**。

<a id="type-f3b6004e46113f-70abe0"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `typename PipelineTmaAsync<Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L201)

<a id="type-f3b6004e46113f-22a650"></a> 同步对象 `PingPongBarrier` 在此特化采用 `typename OrderedSequenceBarrier<StagesPerMathWarpGroup, MathWarpGroupCountPersistent>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L207)

<a id="type-3097909b3b8712"></a> **`::BatchedGemm`**。

<a id="type-3097909b3b8712-7a8d18"></a> tile 的表示 `OutputTile` 在此特化采用 `MatrixShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/gemm.h#L327)

<a id="type-96c0eec8de1c93"></a> **`::BatchedGemm`**。

<a id="type-96c0eec8de1c93-7a8d18"></a> tile 的表示 `OutputTile` 在此特化采用 `MatrixShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/gemm.h#L327)

<a id="type-3e2c3a35fdd2ed"></a> **`::BlockFillSequential`**。

<a id="type-3e2c3a35fdd2ed-4a8e46"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1807)

<a id="type-ad89ceda668dfc"></a> **`::CUTLASS_HOST_DEVICE PredicatedTileAccessIterator`**。

<a id="type-ad89ceda668dfc-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L340)

<a id="type-ad89ceda668dfc-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L348)

<a id="type-ad89ceda668dfc-decd3e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRankN<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1076)

<a id="type-2d704f08b242b7"></a> **`::CUTLASS_HOST_DEVICE PredicatedTileAccessIterator`**。

<a id="type-2d704f08b242b7-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L340)

<a id="type-2d704f08b242b7-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L348)

<a id="type-2d704f08b242b7-decd3e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRankN<2>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1076)

<a id="type-ca7110e0e10323"></a> **`::CUTLASS_HOST_DEVICE PredicatedTileAccessIterator`**。

<a id="type-ca7110e0e10323-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L340)

<a id="type-ca7110e0e10323-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L348)

<a id="type-ca7110e0e10323-decd3e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRankN<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1076)

<a id="type-1691366ee0b509"></a> **`::CUTLASS_HOST_DEVICE PredicatedTileAccessIteratorResidualLast`**。

<a id="type-1691366ee0b509-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L108)

<a id="type-1691366ee0b509-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L116)

<a id="type-1691366ee0b509-decd3e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRankN<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L914)

<a id="type-7ae7a958455f8a"></a> **`::GemvBatchedStrided`**。

<a id="type-7ae7a958455f8a-2afe1e"></a> 元素或操作数表示 `ElementAlphaBeta` 随 `GemvKernel::IteratorCD` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/gemv_batched_strided.h#L233)

<a id="type-3285278d960f0f"></a> **`::GemvBatchedStrided`**。

<a id="type-3285278d960f0f-2afe1e"></a> 元素或操作数表示 `ElementAlphaBeta` 随 `GemvKernel::IteratorCD` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_batched_strided.h#L233)

<a id="type-cf47044e88e710"></a> **`::GemvBatchedStrided`**。

<a id="type-cf47044e88e710-2afe1e"></a> 元素或操作数表示 `ElementAlphaBeta` 随 `GemvKernel::IteratorCD` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemv_batched_strided.h#L233)

<a id="type-3788ab9cfa5262"></a> **`::GemvBatchedStrided`**。

<a id="type-3788ab9cfa5262-2afe1e"></a> 元素或操作数表示 `ElementAlphaBeta` 随 `GemvKernel::IteratorCD` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_batched_strided.h#L233)

<a id="type-ca754162c4e3a5"></a> **`::GemvBatchedStridedDevice`**。

<a id="type-ca754162c4e3a5-984881"></a> 回写路径 `EpilogueScale` 在此特化采用 `detail::GemvBatchedStridedEpilogueScaling<ElementAlphaBeta, BetaIsZero>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/gemv_batched_strided.h#L109)

<a id="type-d5cc1a1818733e"></a> **`::GemvBatchedStridedDevice`**。

<a id="type-d5cc1a1818733e-984881"></a> 回写路径 `EpilogueScale` 在此特化采用 `detail::GemvBatchedStridedEpilogueScaling<ElementAlphaBeta, BetaIsZero>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_batched_strided.h#L109)

<a id="type-12d14f557cc7f1"></a> **`::GemvBatchedStridedDevice`**。

<a id="type-12d14f557cc7f1-984881"></a> 回写路径 `EpilogueScale` 在此特化采用 `detail::GemvBatchedStridedEpilogueScaling<ElementAlphaBeta, BetaIsZero>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemv_batched_strided.h#L109)

<a id="type-f2c26a7bd7faf3"></a> **`::GemvBatchedStridedDevice`**。

<a id="type-f2c26a7bd7faf3-984881"></a> 回写路径 `EpilogueScale` 在此特化采用 `detail::GemvBatchedStridedEpilogueScaling<ElementAlphaBeta, BetaIsZero>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_batched_strided.h#L109)

<a id="type-d97e0fade5d9c8"></a> **`::TEST`**。

<a id="type-d97e0fade5d9c8-977f30"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L407)

<a id="type-d97e0fade5d9c8-e83b5c"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 1, ElementAccumulator, ElementAccumulator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L413)

<a id="type-d97e0fade5d9c8-a4f816"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L438)

<a id="type-d97e0fade5d9c8-76b111"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L469)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
