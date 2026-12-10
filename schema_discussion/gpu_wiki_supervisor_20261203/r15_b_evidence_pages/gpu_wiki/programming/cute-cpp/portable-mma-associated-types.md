# PORTABLE mma · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-92a82cb7e6b625"></a> **`::mma_unpack`**。

<a id="type-92a82cb7e6b625-efad7a"></a> 矩阵原子类型 `MMA_Op` 在此特化采用 `typename MMA_Op<AnyMMATraits>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits.hpp#L125)

<a id="type-643e3a51f2edd9"></a> **`B2bMmaBase`**。

<a id="type-643e3a51f2edd9-c444a5"></a> `WarpCount0` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape0::kM / WarpGemm0::kM, Shape0::kN / WarpGemm0::kN, Shape0::kK / WarpGemm0::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base.h#L93)

<a id="type-643e3a51f2edd9-2d6350"></a> `WarpCount1` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape1::kM / WarpGemm1::kM, Shape1::kN / WarpGemm1::kN, Shape1::kK / WarpGemm1::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base.h#L96)

<a id="type-9063f9cc0d813e"></a> **`B2bMmaBase::SharedStorage`**。

<a id="type-9063f9cc0d813e-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base.h#L128)

<a id="type-9063f9cc0d813e-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base.h#L131)

<a id="type-278e1bf3c6eccd"></a> **`B2bMmaBaseSmemAccumulator::AccumulatorSharedStorage`**。

<a id="type-278e1bf3c6eccd-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base_smem_accumulator.h#L111)

<a id="type-12dd0ac21beae7"></a> **`B2bMmaMultistage::copy_tiles_and_advance_0`**。

<a id="type-12dd0ac21beae7-2ea64a"></a> 每线程片段类型 `FragmentA1ScaleBias` 随 `IteratorAccumulatorScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L177)

<a id="type-12dd0ac21beae7-906bc7"></a> 每线程片段类型 `WarpLoadedFragmentA0` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L241)

<a id="type-12dd0ac21beae7-202d97"></a> 每线程片段类型 `WarpLoadedFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L242)

<a id="type-12dd0ac21beae7-93e959"></a> 每线程片段类型 `WarpLoadedFragmentA1` 随 `FragmentIteratorA1` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L244)

<a id="type-12dd0ac21beae7-f7c7ef"></a> 每线程片段类型 `WarpLoadedFragmentA1ScaleBias` 随 `FragmentIteratorA1ScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L245)

<a id="type-12dd0ac21beae7-fb79dd"></a> 每线程片段类型 `WarpLoadedFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L247)

<a id="type-12dd0ac21beae7-7ffae6"></a> 每线程片段类型 `WarpTransformedFragmentA0` 随 `Operator0` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L248)

<a id="type-12dd0ac21beae7-310f77"></a> 每线程片段类型 `WarpTransformedFragmentB0` 随 `Operator0` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L249)

<a id="type-12dd0ac21beae7-c24746"></a> 每线程片段类型 `WarpTransformedFragmentA1` 随 `Operator1` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L250)

<a id="type-12dd0ac21beae7-227a0e"></a> 每线程片段类型 `WarpTransformedFragmentB1` 随 `Operator1` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L251)

<a id="type-081986f5bc5f69"></a> **`B2bMmaMultistageSmemAccumulator::copy_tiles_and_advance_0`**。

<a id="type-081986f5bc5f69-2ea64a"></a> 每线程片段类型 `FragmentA1ScaleBias` 随 `IteratorAccumulatorScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L176)

<a id="type-081986f5bc5f69-2159e5"></a> 回写路径 `Epilogue0` 在此特化采用 `epilogue::threadblock::EpilogueSmemAccumulator< SmemIteratorD0, FragmentIteratorAccumulator, IteratorAccumulatorScaleBias, OutputOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L185)

<a id="type-081986f5bc5f69-906bc7"></a> 每线程片段类型 `WarpLoadedFragmentA0` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L247)

<a id="type-081986f5bc5f69-202d97"></a> 每线程片段类型 `WarpLoadedFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L248)

<a id="type-081986f5bc5f69-071602"></a> 每线程片段类型 `WarpLoadedFragmentA1` 随 `Operator1` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L249)

<a id="type-081986f5bc5f69-fb79dd"></a> 每线程片段类型 `WarpLoadedFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L250)

<a id="type-081986f5bc5f69-7ffae6"></a> 每线程片段类型 `WarpTransformedFragmentA0` 随 `Operator0` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L251)

<a id="type-081986f5bc5f69-310f77"></a> 每线程片段类型 `WarpTransformedFragmentB0` 随 `Operator0` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L252)

<a id="type-081986f5bc5f69-c24746"></a> 每线程片段类型 `WarpTransformedFragmentA1` 随 `Operator1` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L253)

<a id="type-081986f5bc5f69-227a0e"></a> 每线程片段类型 `WarpTransformedFragmentB1` 随 `Operator1` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L254)

<a id="type-6669c130b95828"></a> **`B2bMmaPipelined::operator()`**。

<a id="type-6669c130b95828-2ea64a"></a> 每线程片段类型 `FragmentA1ScaleBias` 随 `IteratorAccumulatorScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L179)

<a id="type-6669c130b95828-3200f3"></a> 每线程片段类型 `WarpFragmentA0` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L211)

<a id="type-6669c130b95828-de7076"></a> 每线程片段类型 `WarpFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L212)

<a id="type-6669c130b95828-825ebf"></a> 每线程片段类型 `WarpFragmentA1` 随 `FragmentIteratorA1` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L214)

<a id="type-6669c130b95828-ffedba"></a> 每线程片段类型 `WarpFragmentA1ScaleBias` 随 `FragmentIteratorA1ScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L216)

<a id="type-6669c130b95828-428508"></a> 每线程片段类型 `WarpFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L218)

<a id="type-dc1ccdb25cf745"></a> **`B2bMmaPipelinedSmemAccumulator::operator()`**。

<a id="type-dc1ccdb25cf745-2159e5"></a> 回写路径 `Epilogue0` 在此特化采用 `epilogue::threadblock::EpilogueSmemAccumulator< SmemIteratorD0, FragmentIteratorAccumulator, IteratorAccumulatorScaleBias, OutputOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L207)

<a id="type-dc1ccdb25cf745-3200f3"></a> 每线程片段类型 `WarpFragmentA0` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L217)

<a id="type-dc1ccdb25cf745-de7076"></a> 每线程片段类型 `WarpFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L218)

<a id="type-dc1ccdb25cf745-8ef168"></a> 每线程片段类型 `WarpFragmentA1` 随 `Operator1` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L219)

<a id="type-dc1ccdb25cf745-428508"></a> 每线程片段类型 `WarpFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L220)

<a id="type-6c6b5b5dbc112b"></a> **`CutlassToWmmaLayout<cutlass::layout::ColumnMajor>`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-6c6b5b5dbc112b-7b6caa"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `nvcuda::wmma::col_major`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/wmma.h#L150)

<a id="type-e154fc2cb75ab0"></a> **`CutlassToWmmaLayout<cutlass::layout::RowMajor>`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-e154fc2cb75ab0-405dc1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `nvcuda::wmma::row_major`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/wmma.h#L141)

<a id="type-adc22785719841"></a> **`DefaultB2bMma`**。

<a id="type-adc22785719841-91fd9c"></a> 坐标到存储偏移的映射 `AccumulatorLayout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L169)

<a id="type-adc22785719841-7ca900"></a> 元素或操作数表示 `ElementScaleBias` 随 `EpilogueOutputOp` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L177)

<a id="type-adc22785719841-06e111"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L178)

<a id="type-adc22785719841-81c7a0"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L276)

<a id="type-adc22785719841-dc55fd"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L284)

<a id="type-adc22785719841-396bab"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L319)

<a id="type-adc22785719841-3e0eb4"></a> 坐标到存储偏移的映射 `AccumulatorLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L411)

<a id="type-77e8f6f16a0f1a"></a> **`DefaultB2bMma`**。

<a id="type-77e8f6f16a0f1a-103217"></a> MMA warp 级运算 `WarpMmaTensorOp0` 随 `MmaCore0` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L126)

<a id="type-77e8f6f16a0f1a-0a3453"></a> MMA warp 级运算 `WarpMmaTensorOp1` 随 `MmaCore1` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L127)

<a id="type-77e8f6f16a0f1a-7b58b9"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L130)

<a id="type-77e8f6f16a0f1a-7ca900"></a> 元素或操作数表示 `ElementScaleBias` 随 `EpilogueOutputOp` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L139)

<a id="type-77e8f6f16a0f1a-06e111"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L140)

<a id="type-77e8f6f16a0f1a-81c7a0"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L246)

<a id="type-77e8f6f16a0f1a-dc55fd"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L254)

<a id="type-77e8f6f16a0f1a-396bab"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L262)

<a id="type-77e8f6f16a0f1a-4d16f7"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 `layout::ColumnMajorInterleaved<16>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L408)

<a id="type-77e8f6f16a0f1a-859928"></a> 矩阵乘加路径 `MmaPolicy0` 随 `MmaCore0` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L542)

<a id="type-77e8f6f16a0f1a-1ff7fa"></a> 矩阵乘加路径 `MmaPolicy1` 随 `MmaCore1` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L543)

<a id="type-7b67ee5ac02adb"></a> **`DepthwiseDirect2dConvSimtTileIterator`**。

<a id="type-7b67ee5ac02adb-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L347)

<a id="type-7b67ee5ac02adb-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L353)

<a id="type-7b67ee5ac02adb-49682a"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< ThreadOutputShape::kNHW, ThreadOutputShape::kC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L377)

<a id="type-7b67ee5ac02adb-f9ddb8"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow, ThreadShape::kColumn / Policy::LaneMmaShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L386)

<a id="type-7b67ee5ac02adb-e271b5"></a> tile 的表示 `ThreadTileCount` 在此特化采用 `MatrixShape< ThreadBlockOutputShape::kH / ThreadOutputShape::kH, ThreadBlockOutputShape::kW / ThreadOutputShape::kW >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L391)

<a id="type-7b67ee5ac02adb-11d374"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape<ThreadOutputShape::kNHW, ThreadOutputShape::kC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L688)

<a id="type-7b67ee5ac02adb-dcb04d"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape<ThreadShape::kRow, ThreadShape::kColumn / Policy::LaneMmaShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L696)

<a id="type-7b67ee5ac02adb-21f2a7"></a> tile 的表示 `ThreadTileCount` 在此特化采用 `MatrixShape<ThreadBlockOutputShape::kH / ThreadOutputShape::kH, ThreadBlockOutputShape::kW / ThreadOutputShape::kW>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L699)

<a id="type-c3b7aa2acf78f6"></a> **`DepthwiseDirectConvElementwiseInnerProduct< Shape_, ElementA_, ElementB_, ElementC_, arch::OpMultiplyAdd >`**。

<a id="type-c3b7aa2acf78f6-0410b7"></a> 矩阵乘加路径 `ArchMmaOperator` 在此特化采用 `DepthwiseDirectConvElementwiseInnerProductGeneric<Shape, ElementA, ElementB, ElementC, Operator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/thread/depthwise_mma.h#L298)

<a id="type-336a4a52820e64"></a> **`DepthwiseDirectConvElementwiseInnerProductGeneric`**。

<a id="type-336a4a52820e64-e37d51"></a> 矩阵乘加路径 `MmaOp` 在此特化采用 `conv::thread::ElementwiseInnerProduct< gemm::GemmShape<Shape::kN, Shape::kN, 1>, 1, ElementA, ElementB, ElementC, Operator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/thread/depthwise_mma.h#L200)

<a id="type-692ef822c283a3"></a> **`DepthwiseDirectConvMmaBase`**。

<a id="type-692ef822c283a3-37bf04"></a> warp 分解 `WarpCount` 在此特化采用 `gemm:: GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_base.h#L117)

<a id="type-692ef822c283a3-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_base.h#L128)

<a id="type-692ef822c283a3-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_base.h#L131)

<a id="type-1200fb977c367d"></a> **`DepthwiseDirectConvMmaCoreWithLaneAccessSize`**。

<a id="type-1200fb977c367d-5f78d1"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, 1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L569)

<a id="type-1200fb977c367d-a52a6e"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L596)

<a id="type-1200fb977c367d-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L597)

<a id="type-1200fb977c367d-d4b4d4"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, 1>, kThreads, kElementsPerAccessA >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L605)

<a id="type-1200fb977c367d-14a1c6"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `IteratorThreadMapA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L612)

<a id="type-1200fb977c367d-4c4fef"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, FilterShape::kCount>, kThreads, kElementsPerAccessB >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L625)

<a id="type-1200fb977c367d-79f946"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `IteratorThreadMapB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L632)

<a id="type-1200fb977c367d-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L680)

<a id="type-1200fb977c367d-adbc70"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<ActivationShape::kC, ActivationShape::kNHW>, kThreads, kElementsPerAccessA >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L837)

<a id="type-cdeb74db09f3ba"></a> **`DepthwiseMmaCoreWithLaneAccessSize`**。

<a id="type-cdeb74db09f3ba-389294"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L437)

<a id="type-cdeb74db09f3ba-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L438)

<a id="type-cdeb74db09f3ba-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L468)

<a id="type-cdeb74db09f3ba-074a53"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `conv::warp::MmaDepthwiseSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L478)

<a id="type-cdeb74db09f3ba-4b31cd"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `gemm::threadblock::MmaPolicy< MmaWarpSimt, MatrixShape<kPaddingM, 0>, MatrixShape<0, kPaddingN>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L490)

<a id="type-f6bb003dd2d315"></a> **`DepthwiseMmaSimtTileIterator`**。

<a id="type-f6bb003dd2d315-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L133)

<a id="type-8e824eeffef471"></a> **`MMA_Atom<MMA_Traits<MMAOperation, Args...>>`**。

<a id="type-8e824eeffef471-ed4eae"></a> 矩阵原子类型 `MMA_Op` 在此特化采用 `MMAOperation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L52)

<a id="type-8e824eeffef471-bab813"></a> 坐标到存储偏移的映射 `LayoutC_TV` 随 `Traits` 的关联类型 `CLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L64)

<a id="type-8e824eeffef471-35319c"></a> 坐标到存储偏移的映射 `LayoutA_TV` 随 `Traits` 的关联类型 `ALayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L65)

<a id="type-8e824eeffef471-f03ad5"></a> 坐标到存储偏移的映射 `LayoutB_TV` 随 `Traits` 的关联类型 `BLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L66)

<a id="type-4b3a2c84ca742e"></a> **`TiledMMA`**。

<a id="type-4b3a2c84ca742e-01621f"></a> 坐标到存储偏移的映射 `AtomLayoutC_TV` 随 `MMA_Atom` 的关联类型 `LayoutC_TV` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L216)

<a id="type-4b3a2c84ca742e-965c17"></a> 坐标到存储偏移的映射 `AtomLayoutA_TV` 随 `MMA_Atom` 的关联类型 `LayoutA_TV` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L217)

<a id="type-4b3a2c84ca742e-678a93"></a> 坐标到存储偏移的映射 `AtomLayoutB_TV` 随 `MMA_Atom` 的关联类型 `LayoutB_TV` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L218)

<a id="type-4b3a2c84ca742e-226ee3"></a> 坐标到存储偏移的映射 `ThrLayoutVMNK` 在此特化采用 `decltype(tiled_product(AtomThrID{}, AtomLayoutMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L225)

[返回PORTABLE mma 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
