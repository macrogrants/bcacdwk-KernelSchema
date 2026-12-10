# PORTABLE epilogue · 构建器与关联类型（5）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-d702bec106263f"></a> **`FragmentIteratorVoltaTensorOp<WarpShape_, gemm::GemmShape<32, 32, 4>, float, layout::RowMajor>`**。

<a id="type-d702bec106263f-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_volta_tensor_op.h#L174)

<a id="type-d702bec106263f-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_volta_tensor_op.h#L176)

<a id="type-30b51f6660aede"></a> **`FragmentIteratorVoltaTensorOp<WarpShape_, gemm::GemmShape<32, 32, 4>, half_t, layout::RowMajor>`**。

<a id="type-30b51f6660aede-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_volta_tensor_op.h#L79)

<a id="type-30b51f6660aede-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_volta_tensor_op.h#L81)

<a id="type-30b51f6660aede-9c3805"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `AccumulatorTile`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_volta_tensor_op.h#L95)

<a id="type-52eb62e875fdd1"></a> **`FragmentIteratorVoltaTensorOp<WarpShape_, gemm::GemmShape<32, 32, 4>, half_t, layout::RowMajor>`**。

<a id="type-52eb62e875fdd1-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_volta_tensor_op.h#L79)

<a id="type-52eb62e875fdd1-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_volta_tensor_op.h#L81)

<a id="type-52eb62e875fdd1-9c3805"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `AccumulatorTile`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_volta_tensor_op.h#L95)

<a id="type-63b7811554e437"></a> **`FragmentIteratorVoltaTensorOp<WarpShape_, gemm::GemmShape<32, 32, 4>, half_t, layout::RowMajor>`**。

<a id="type-63b7811554e437-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_volta_tensor_op.h#L79)

<a id="type-63b7811554e437-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_volta_tensor_op.h#L81)

<a id="type-63b7811554e437-9c3805"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `AccumulatorTile`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_volta_tensor_op.h#L95)

<a id="type-6949f97d54a62c"></a> **`FragmentIteratorWmmaTensorOp<WarpShape_, OperatorShape_, OperatorElementC_, OperatorFragmentC_, layout::RowMajor>`**。

<a id="type-6949f97d54a62c-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_wmma_tensor_op.h#L85)

<a id="type-6949f97d54a62c-1e8046"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `WmmaFragmentArray<OperatorFragmentC, Policy::OperatorCount::kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_wmma_tensor_op.h#L93)

<a id="type-6949f97d54a62c-9c3805"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `AccumulatorTile`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_wmma_tensor_op.h#L95)

<a id="type-4b084424de0f39"></a> **`FragmentIteratorWmmaTensorOp<WarpShape_, OperatorShape_, OperatorElementC_, OperatorFragmentC_, layout::RowMajor>`**。

<a id="type-4b084424de0f39-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_wmma_tensor_op.h#L85)

<a id="type-4b084424de0f39-1e8046"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `WmmaFragmentArray<OperatorFragmentC, Policy::OperatorCount::kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_wmma_tensor_op.h#L93)

<a id="type-4b084424de0f39-9c3805"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `AccumulatorTile`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_wmma_tensor_op.h#L95)

<a id="type-becd137e38b993"></a> **`FragmentIteratorWmmaTensorOp<WarpShape_, OperatorShape_, OperatorElementC_, OperatorFragmentC_, layout::RowMajor>`**。条件 `编译分支 !(defined(__clang__) && defined(__CUDA__))`。

<a id="type-becd137e38b993-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_wmma_tensor_op.h#L87)

<a id="type-becd137e38b993-1e8046"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `WmmaFragmentArray<OperatorFragmentC, Policy::OperatorCount::kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_wmma_tensor_op.h#L95)

<a id="type-becd137e38b993-9c3805"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `AccumulatorTile`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_wmma_tensor_op.h#L97)

<a id="type-57fca5b81b913f"></a> **`FragmentIteratorWmmaTensorOp<WarpShape_, OperatorShape_, OperatorElementC_, OperatorFragmentC_, layout::RowMajor>`**。条件 `编译分支 !(defined(__clang__) && defined(__CUDA__))`。

<a id="type-57fca5b81b913f-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/warp/fragment_iterator_wmma_tensor_op.h#L87)

<a id="type-57fca5b81b913f-1e8046"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `WmmaFragmentArray<OperatorFragmentC, Policy::OperatorCount::kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/warp/fragment_iterator_wmma_tensor_op.h#L95)

<a id="type-57fca5b81b913f-9c3805"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `AccumulatorTile`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/warp/fragment_iterator_wmma_tensor_op.h#L97)

<a id="type-c3963646f55fb1"></a> **`FusedBiasActEpilogue`**。

<a id="type-c3963646f55fb1-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/fused_bias_act_epilogue.h#L85)

<a id="type-2193cf7c2cde0d"></a> **`FusedBiasActEpilogue`**。

<a id="type-2193cf7c2cde0d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/fused_bias_act_epilogue.h#L85)

<a id="type-114b6a515107f2"></a> **`FusedBiasActEpilogue`**。

<a id="type-114b6a515107f2-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/fused_bias_act_epilogue.h#L87)

<a id="type-f27e9c2000c7de"></a> **`FusedBiasActFragmentIteratorTensorOp<WarpShape_, OperatorShape_, OperatorElementC_, OperatorFragmentC_, layout::RowMajor>`**。

<a id="type-f27e9c2000c7de-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/warp/fused_bias_act_fragment_iterator_tensor_op.h#L86)

<a id="type-f27e9c2000c7de-88f103"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< OperatorElementC, OperatorFragmentC::kElements * Policy::OperatorCount::kRow * Policy::OperatorCount::kColumn>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/warp/fused_bias_act_fragment_iterator_tensor_op.h#L96)

<a id="type-f27e9c2000c7de-9c3805"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `AccumulatorTile`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/warp/fused_bias_act_fragment_iterator_tensor_op.h#L100)

<a id="type-d138f426c0afbb"></a> **`FusedBiasActFragmentIteratorTensorOp<WarpShape_, OperatorShape_, OperatorElementC_, OperatorFragmentC_, layout::RowMajor>`**。

<a id="type-d138f426c0afbb-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/warp/fused_bias_act_fragment_iterator_tensor_op.h#L86)

<a id="type-d138f426c0afbb-88f103"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< OperatorElementC, OperatorFragmentC::kElements * Policy::OperatorCount::kRow * Policy::OperatorCount::kColumn>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/warp/fused_bias_act_fragment_iterator_tensor_op.h#L96)

<a id="type-d138f426c0afbb-9c3805"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `AccumulatorTile`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/warp/fused_bias_act_fragment_iterator_tensor_op.h#L100)

<a id="type-e2eb651385dabc"></a> **`FusionCallbacksTraits`**。

<a id="type-e2eb651385dabc-f7cda9"></a> tile 的表示 `CtaTile_MNK` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/callbacks.hpp#L64)

<a id="type-e2eb651385dabc-cfd270"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/callbacks.hpp#L65)

<a id="type-24f870495deb8e"></a> **`FusionCallbacksTraits`**。

<a id="type-24f870495deb8e-f7cda9"></a> tile 的表示 `CtaTile_MNK` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/callbacks.hpp#L63)

<a id="type-24f870495deb8e-cfd270"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/callbacks.hpp#L64)

<a id="type-bb256e1aad0e66"></a> **`FusionCallbacksTraits`**。

<a id="type-bb256e1aad0e66-f7cda9"></a> tile 的表示 `CtaTile_MNK` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/callbacks.hpp#L64)

<a id="type-bb256e1aad0e66-cfd270"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/callbacks.hpp#L65)

<a id="type-9a1b322e6d27f3"></a> **`FusionOperation`**。

<a id="type-9a1b322e6d27f3-23f7eb"></a> 元素或操作数表示 `ElementSource` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L58)

<a id="type-9a1b322e6d27f3-fc7a01"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L62)

<a id="type-9a1b322e6d27f3-edc872"></a> 元素或操作数表示 `ElementAux` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L78)

<a id="type-9a1b322e6d27f3-6d4000"></a> 全局内存映射 `GmemLayoutTagAux` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L79)

<a id="type-9a1b322e6d27f3-d8f826"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L84)

<a id="type-9a1b322e6d27f3-23d94d"></a> 元素或操作数表示 `ElementBlockScaleFactor` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L87)

<a id="type-9a1b322e6d27f3-703f1e"></a> 全局内存映射 `GmemLayoutTagScalefactor` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L90)

<a id="type-809136fe4cd678"></a> **`FusionOperation`**。

<a id="type-809136fe4cd678-23f7eb"></a> 元素或操作数表示 `ElementSource` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L58)

<a id="type-809136fe4cd678-fc7a01"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L62)

<a id="type-809136fe4cd678-edc872"></a> 元素或操作数表示 `ElementAux` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L78)

<a id="type-809136fe4cd678-6d4000"></a> 全局内存映射 `GmemLayoutTagAux` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L79)

<a id="type-809136fe4cd678-d8f826"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L84)

<a id="type-809136fe4cd678-23d94d"></a> 元素或操作数表示 `ElementBlockScaleFactor` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L87)

<a id="type-809136fe4cd678-703f1e"></a> 全局内存映射 `GmemLayoutTagScalefactor` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L90)

<a id="type-cdabeab14f3315"></a> **`FusionOperation`**。

<a id="type-cdabeab14f3315-23f7eb"></a> 元素或操作数表示 `ElementSource` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L54)

<a id="type-cdabeab14f3315-fc7a01"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L57)

<a id="type-cdabeab14f3315-edc872"></a> 元素或操作数表示 `ElementAux` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L70)

<a id="type-cdabeab14f3315-6d4000"></a> 全局内存映射 `GmemLayoutTagAux` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L71)

<a id="type-cdabeab14f3315-d8f826"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L76)

<a id="type-76e79433213f03"></a> **`FusionOperation`**。

<a id="type-76e79433213f03-23f7eb"></a> 元素或操作数表示 `ElementSource` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L58)

<a id="type-76e79433213f03-fc7a01"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L61)

<a id="type-76e79433213f03-edc872"></a> 元素或操作数表示 `ElementAux` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L77)

<a id="type-76e79433213f03-6d4000"></a> 全局内存映射 `GmemLayoutTagAux` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L78)

<a id="type-76e79433213f03-d8f826"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L83)

<a id="type-76e79433213f03-23d94d"></a> 元素或操作数表示 `ElementBlockScaleFactor` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L86)

<a id="type-76e79433213f03-703f1e"></a> 全局内存映射 `GmemLayoutTagScalefactor` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L89)

<a id="type-a7660ab328f400"></a> **`GELU`**。

<a id="type-a7660ab328f400-c94df0"></a> 缩放表示 `ScaledGELU` 在此特化采用 `Scale<GELU<T>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/thread/activation.h#L552)

<a id="type-fbf2a17f01c0a9"></a> **`GELU`**。

<a id="type-fbf2a17f01c0a9-c94df0"></a> 缩放表示 `ScaledGELU` 在此特化采用 `Scale<GELU<T>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/activation.h#L509)

<a id="type-e40636cb58a7e0"></a> **`GELU`**。

<a id="type-e40636cb58a7e0-c94df0"></a> 缩放表示 `ScaledGELU` 在此特化采用 `Scale<GELU<T>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/activation.h#L625)

<a id="type-50459c1c4e3e2a"></a> **`GELU`**。

<a id="type-50459c1c4e3e2a-c94df0"></a> 缩放表示 `ScaledGELU` 在此特化采用 `Scale<GELU<T>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/thread/activation.h#L625)

<a id="type-548b3a5cc4d1fd"></a> **`GELU`**。

<a id="type-548b3a5cc4d1fd-c94df0"></a> 缩放表示 `ScaledGELU` 在此特化采用 `Scale<GELU<T>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/activation.h#L625)

<a id="type-7d4e8c2aaf049b"></a> **`GELU_taylor`**。

<a id="type-7d4e8c2aaf049b-d335fb"></a> 缩放表示 `ScaledGELU_taylor` 在此特化采用 `Scale<GELU_taylor<T>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/thread/activation.h#L616)

<a id="type-89fc8645865611"></a> **`GELU_taylor`**。

<a id="type-89fc8645865611-d335fb"></a> 缩放表示 `ScaledGELU_taylor` 在此特化采用 `Scale<GELU_taylor<T>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/activation.h#L573)

<a id="type-9b42b4cece2f38"></a> **`GELU_taylor`**。

<a id="type-9b42b4cece2f38-d335fb"></a> 缩放表示 `ScaledGELU_taylor` 在此特化采用 `Scale<GELU_taylor<T>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/activation.h#L735)

<a id="type-079c7e71977880"></a> **`GELU_taylor`**。

<a id="type-079c7e71977880-d335fb"></a> 缩放表示 `ScaledGELU_taylor` 在此特化采用 `Scale<GELU_taylor<T>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/thread/activation.h#L735)

<a id="type-57befbaadfa047"></a> **`GELU_taylor`**。

<a id="type-57befbaadfa047-d335fb"></a> 缩放表示 `ScaledGELU_taylor` 在此特化采用 `Scale<GELU_taylor<T>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/activation.h#L735)

<a id="type-43ebe0559a73d7"></a> **`GemmStreamkWithFusedEpilogue<Mma_, Epilogue_, ThreadblockSwizzle_, false>`**。

<a id="type-43ebe0559a73d7-abb51e"></a> 累加器表示 `AccumulatorTile` 随 `Mma` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_streamk_with_fused_epilogue.h#L86)

<a id="type-12f5ae9589e3e3"></a> **`GemmStreamkWithFusedEpilogue<Mma_, Epilogue_, ThreadblockSwizzle_, false>`**。

<a id="type-12f5ae9589e3e3-abb51e"></a> 累加器表示 `AccumulatorTile` 随 `Mma` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemm_streamk_with_fused_epilogue.h#L86)

<a id="type-3d59ae82e57149"></a> **`GemmStreamkWithFusedEpilogue<Mma_, Epilogue_, ThreadblockSwizzle_, false>`**。

<a id="type-3d59ae82e57149-abb51e"></a> 累加器表示 `AccumulatorTile` 随 `Mma` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_streamk_with_fused_epilogue.h#L86)

<a id="type-a7aead1dfe774c"></a> **`GemmStreamkWithFusedEpilogue<Mma_, Epilogue_, ThreadblockSwizzle_, true>`**。

<a id="type-a7aead1dfe774c-abb51e"></a> 累加器表示 `AccumulatorTile` 随 `Mma` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_streamk_with_fused_epilogue.h#L1267)

<a id="type-a90696ff9bf87a"></a> **`GemmStreamkWithFusedEpilogue<Mma_, Epilogue_, ThreadblockSwizzle_, true>`**。

<a id="type-a90696ff9bf87a-abb51e"></a> 累加器表示 `AccumulatorTile` 随 `Mma` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemm_streamk_with_fused_epilogue.h#L1277)

<a id="type-23d0b7c52e9431"></a> **`GemmStreamkWithFusedEpilogue<Mma_, Epilogue_, ThreadblockSwizzle_, true>`**。

<a id="type-23d0b7c52e9431-abb51e"></a> 累加器表示 `AccumulatorTile` 随 `Mma` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_streamk_with_fused_epilogue.h#L1267)

<a id="type-e1c854a8ddf51c"></a> **`GemmWithEpilogueVisitor`**。

<a id="type-e1c854a8ddf51c-8be581"></a> 回写路径 `EpilogueVisitor` 随 `Epilogue` 的关联类型 `Visitor` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_epilogue_visitor.h#L69)

<a id="type-e1c854a8ddf51c-b51b96"></a> 张量引用将元素 `ElementA` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_epilogue_visitor.h#L74)

<a id="type-e1c854a8ddf51c-11398d"></a> 张量引用将元素 `ElementB` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_epilogue_visitor.h#L78)

<a id="type-e1c854a8ddf51c-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_epilogue_visitor.h#L82)

<a id="type-a112fea1cb901f"></a> **`GemmWithEpilogueVisitor`**。

<a id="type-a112fea1cb901f-8be581"></a> 回写路径 `EpilogueVisitor` 随 `Epilogue` 的关联类型 `Visitor` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_epilogue_visitor.h#L69)

<a id="type-a112fea1cb901f-b51b96"></a> 张量引用将元素 `ElementA` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_epilogue_visitor.h#L74)

<a id="type-a112fea1cb901f-11398d"></a> 张量引用将元素 `ElementB` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_epilogue_visitor.h#L78)

<a id="type-95b11d7d50825c"></a> **`GemmWithEpilogueVisitor`**。

<a id="type-95b11d7d50825c-8be581"></a> 回写路径 `EpilogueVisitor` 随 `Epilogue` 的关联类型 `Visitor` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_epilogue_visitor.h#L69)

<a id="type-95b11d7d50825c-b51b96"></a> 张量引用将元素 `ElementA` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_epilogue_visitor.h#L74)

<a id="type-95b11d7d50825c-11398d"></a> 张量引用将元素 `ElementB` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_epilogue_visitor.h#L78)

<a id="type-d432b70b7cfc27"></a> **`GemmWithEpilogueVisitor`**。

<a id="type-d432b70b7cfc27-8be581"></a> 回写路径 `EpilogueVisitor` 随 `Epilogue` 的关联类型 `Visitor` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_epilogue_visitor.h#L69)

<a id="type-d432b70b7cfc27-b51b96"></a> 张量引用将元素 `ElementA` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_epilogue_visitor.h#L74)

<a id="type-d432b70b7cfc27-11398d"></a> 张量引用将元素 `ElementB` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_epilogue_visitor.h#L78)

<a id="type-d432b70b7cfc27-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_epilogue_visitor.h#L82)

<a id="type-745290a836e38a"></a> **`GemvEpilogueWithScalingFactor::operator()`**。

<a id="type-745290a836e38a-500046"></a> 张量引用将元素 `ElementD` 与实际布局 `LayoutOutput_` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L79)

<a id="type-7c2bdaa4069258"></a> **`GemvEpilogueWithScalingFactor::operator()`**。

<a id="type-7c2bdaa4069258-500046"></a> 张量引用将元素 `ElementD` 与实际布局 `LayoutOutput_` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L79)

<a id="type-dfcd60a0cb2023"></a> **`HardSwish`**。

<a id="type-dfcd60a0cb2023-07797f"></a> 缩放表示 `ScaledHardSwish` 在此特化采用 `Scale<HardSwish<T>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/thread/activation.h#L488)

<a id="type-4c3339f78fd9fb"></a> **`HardSwish`**。

<a id="type-4c3339f78fd9fb-07797f"></a> 缩放表示 `ScaledHardSwish` 在此特化采用 `Scale<HardSwish<T>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/activation.h#L561)

<a id="type-8241c4d9b92252"></a> **`HardSwish`**。

<a id="type-8241c4d9b92252-07797f"></a> 缩放表示 `ScaledHardSwish` 在此特化采用 `Scale<HardSwish<T>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/thread/activation.h#L561)

<a id="type-7e8a15531af07c"></a> **`HardSwish`**。

<a id="type-7e8a15531af07c-07797f"></a> 缩放表示 `ScaledHardSwish` 在此特化采用 `Scale<HardSwish<T>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/activation.h#L561)

<a id="type-14459e7a72810b"></a> **`ImplicitGemmConvolutionWithFusedEpilogue`**。

<a id="type-14459e7a72810b-f74ba8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_with_fused_epilogue.h#L87)

<a id="type-14459e7a72810b-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_with_fused_epilogue.h#L107)

<a id="type-14459e7a72810b-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_with_fused_epilogue.h#L108)

<a id="type-14459e7a72810b-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_with_fused_epilogue.h#L109)

<a id="type-f99335b87db97e"></a> **`ImplicitGemmConvolutionWithFusedEpilogue`**。

<a id="type-f99335b87db97e-f74ba8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_with_fused_epilogue.h#L87)

<a id="type-f99335b87db97e-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_with_fused_epilogue.h#L107)

<a id="type-f99335b87db97e-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_with_fused_epilogue.h#L108)

<a id="type-f99335b87db97e-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_with_fused_epilogue.h#L109)

<a id="type-1a9898d053b39f"></a> **`ImplicitGemmConvolutionWithFusedEpilogue`**。

<a id="type-1a9898d053b39f-f74ba8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_with_fused_epilogue.h#L87)

<a id="type-1a9898d053b39f-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_with_fused_epilogue.h#L107)

<a id="type-1a9898d053b39f-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_with_fused_epilogue.h#L108)

<a id="type-1a9898d053b39f-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_with_fused_epilogue.h#L109)

<a id="type-ad3cfbde356563"></a> **`InterleavedConvPredicatedTileIterator`**。

<a id="type-ad3cfbde356563-cb17f0"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNCxHWx<InterleavedN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L1087)

<a id="type-ad3cfbde356563-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L1088)

<a id="type-138ba208c3b27a"></a> **`InterleavedConvPredicatedTileIterator`**。

<a id="type-138ba208c3b27a-cb17f0"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNCxHWx<InterleavedN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L1087)

<a id="type-138ba208c3b27a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L1088)

<a id="type-ad4f129d907bd6"></a> **`InterleavedConvPredicatedTileIterator`**。

<a id="type-ad4f129d907bd6-cb17f0"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNCxHWx<InterleavedN>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L1071)

<a id="type-ad4f129d907bd6-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L1072)

<a id="type-706573e4efac43"></a> **`InterleavedEpilogue`**。

<a id="type-706573e4efac43-225631"></a> 每线程片段类型 `AccumulatorFragment` 随 `AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L107)

<a id="type-706573e4efac43-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L122)

<a id="type-706573e4efac43-d7055d"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<ElementAccumulator, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L133)

<a id="type-706573e4efac43-b6cb69"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<Shape::kM / WarpMmaOperator::Shape::kM, Shape::kN / WarpMmaOperator::Shape::kN, kPartitionsK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L137)

<a id="type-434aee6d7bbbc1"></a> **`InterleavedEpilogue`**。

<a id="type-434aee6d7bbbc1-225631"></a> 每线程片段类型 `AccumulatorFragment` 随 `AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L107)

<a id="type-434aee6d7bbbc1-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L122)

<a id="type-434aee6d7bbbc1-d7055d"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<ElementAccumulator, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L133)

<a id="type-434aee6d7bbbc1-b6cb69"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<Shape::kM / WarpMmaOperator::Shape::kM, Shape::kN / WarpMmaOperator::Shape::kN, kPartitionsK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L137)

<a id="type-bd8e08513e9dcd"></a> **`InterleavedEpilogue`**。

<a id="type-bd8e08513e9dcd-225631"></a> 每线程片段类型 `AccumulatorFragment` 随 `AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L107)

<a id="type-bd8e08513e9dcd-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L122)

<a id="type-bd8e08513e9dcd-d7055d"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<ElementAccumulator, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L133)

<a id="type-bd8e08513e9dcd-b6cb69"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<Shape::kM / WarpMmaOperator::Shape::kM, Shape::kN / WarpMmaOperator::Shape::kN, kPartitionsK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L137)

<a id="type-98c63703d4fe9a"></a> **`InterleavedPredicatedTileIterator`**。

<a id="type-98c63703d4fe9a-4b0bd2"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<InterleavedN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L813)

<a id="type-98c63703d4fe9a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L814)

<a id="type-0d6cd9b21cd6e3"></a> **`InterleavedPredicatedTileIterator`**。

<a id="type-0d6cd9b21cd6e3-4b0bd2"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<InterleavedN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L813)

<a id="type-0d6cd9b21cd6e3-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L814)

<a id="type-c4d6201eb51573"></a> **`InterleavedPredicatedTileIterator`**。

<a id="type-c4d6201eb51573-4b0bd2"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<InterleavedN>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L797)

<a id="type-c4d6201eb51573-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L798)

<a id="type-3fd085da11500e"></a> **`KernelTraits<cutlass::bfloat16_t>`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-3fd085da11500e-b8288b"></a> `PerSmTileShape_MNK` 的形状在该实例绑定为 128×256×256。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L58)

<a id="type-819b02d526a347"></a> **`KernelTraits<cutlass::half_t>`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-819b02d526a347-b8288b"></a> `PerSmTileShape_MNK` 的形状在该实例绑定为 128×256×256。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L51)

<a id="type-c3fec9a61b7039"></a> **`KernelTraits<float>`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c3fec9a61b7039-3061d8"></a> `PerSmTileShape_MNK` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L44)

<a id="type-ec1980a1c23804"></a> **`LinearCombination`**。

<a id="type-ec1980a1c23804-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination.h#L75)

<a id="type-ec1980a1c23804-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination.h#L83)

<a id="type-93f65044b07cc9"></a> **`LinearCombination`**。

<a id="type-93f65044b07cc9-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination.h#L75)

<a id="type-93f65044b07cc9-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination.h#L83)

<a id="type-c816afc59a8355"></a> **`LinearCombination`**。

<a id="type-c816afc59a8355-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination.h#L75)

<a id="type-c816afc59a8355-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination.h#L83)

<a id="type-7ad2269db90e15"></a> **`LinearCombinationBiasElementwise`**。

<a id="type-7ad2269db90e15-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L119)

<a id="type-7ad2269db90e15-61d6e6"></a> 元素或操作数表示 `ElementwiseOpDispatcher` 在此特化采用 `detail::ElementwiseOpDispatcher<ElementwiseOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L132)

<a id="type-7ad2269db90e15-0eb4ed"></a> 元素或操作数表示 `ElementwiseArguments` 随 `ElementwiseOpDispatcher` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L133)

<a id="type-7ad2269db90e15-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L139)

<a id="type-a78ce35f30c2f1"></a> **`LinearCombinationBiasElementwise`**。

<a id="type-a78ce35f30c2f1-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L134)

<a id="type-a78ce35f30c2f1-61d6e6"></a> 元素或操作数表示 `ElementwiseOpDispatcher` 在此特化采用 `detail::ElementwiseOpDispatcher<ElementwiseOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L147)

<a id="type-a78ce35f30c2f1-0eb4ed"></a> 元素或操作数表示 `ElementwiseArguments` 随 `ElementwiseOpDispatcher` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L148)

<a id="type-a78ce35f30c2f1-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L154)

<a id="type-724659dd006eef"></a> **`LinearCombinationBiasElementwise`**。

<a id="type-724659dd006eef-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L119)

<a id="type-724659dd006eef-61d6e6"></a> 元素或操作数表示 `ElementwiseOpDispatcher` 在此特化采用 `detail::ElementwiseOpDispatcher<ElementwiseOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L132)

<a id="type-724659dd006eef-0eb4ed"></a> 元素或操作数表示 `ElementwiseArguments` 随 `ElementwiseOpDispatcher` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L133)

<a id="type-724659dd006eef-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L139)

<a id="type-bd96a8449eb4b0"></a> **`LinearCombinationBiasElementwise`**。

<a id="type-bd96a8449eb4b0-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L101)

<a id="type-28ede63aabf57a"></a> **`LinearCombinationBiasRelu`**。

<a id="type-28ede63aabf57a-0e16f7"></a> 元素或操作数表示 `ElementT` 在此特化采用 `uint1b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L378)

<a id="type-28ede63aabf57a-2c4f3f"></a> 元素或操作数表示 `ElementwiseOp` 在此特化采用 `ReLu<ElementCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L383)

<a id="type-28ede63aabf57a-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L389)

<a id="type-6a498454505e74"></a> **`LinearCombinationBiasRelu`**。

<a id="type-6a498454505e74-0e16f7"></a> 元素或操作数表示 `ElementT` 在此特化采用 `uint1b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L378)

<a id="type-6a498454505e74-2c4f3f"></a> 元素或操作数表示 `ElementwiseOp` 在此特化采用 `ReLu<ElementCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L383)

<a id="type-6a498454505e74-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L389)

<a id="type-6566edd4241c42"></a> **`LinearCombinationBiasRelu`**。

<a id="type-6566edd4241c42-0e16f7"></a> 元素或操作数表示 `ElementT` 在此特化采用 `uint1b_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L378)

<a id="type-6566edd4241c42-2c4f3f"></a> 元素或操作数表示 `ElementwiseOp` 在此特化采用 `ReLu<ElementCompute>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L383)

<a id="type-6566edd4241c42-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L389)

<a id="type-7439cae4b9fc81"></a> **`LinearCombinationClamp`**。

<a id="type-7439cae4b9fc81-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_clamp.h#L89)

<a id="type-7c7b366394edbc"></a> **`LinearCombinationClamp`**。

<a id="type-7c7b366394edbc-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_clamp.h#L89)

<a id="type-709dd0a1a2a080"></a> **`LinearCombinationClamp`**。

<a id="type-709dd0a1a2a080-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_clamp.h#L89)

<a id="type-445e2e9f2aa552"></a> **`LinearCombinationDGelu`**。

<a id="type-445e2e9f2aa552-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_dgelu.h#L84)

<a id="type-445e2e9f2aa552-c2eb98"></a> 每线程片段类型 `FragmentTensor` 在此特化采用 `Array<ElementTensor, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_dgelu.h#L86)

[返回PORTABLE epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
