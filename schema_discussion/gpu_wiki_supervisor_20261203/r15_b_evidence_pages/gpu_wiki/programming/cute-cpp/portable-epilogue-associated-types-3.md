# PORTABLE epilogue · 构建器与关联类型（3）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-9e58b74c35e1b2"></a> **`DefaultIteratorsTensorOp`**。

<a id="type-9e58b74c35e1b2-caa6c3"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< WarpShape, InstructionShape, ElementAccumulator, layout::RowMajor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L101)

<a id="type-9e58b74c35e1b2-8263ca"></a> 访问器类型与遍历方向 `WarpTileIteratorMixed` 在此特化采用 `epilogue::warp::TileIteratorTensorOpMixed< WarpShape, InstructionShape, int32_t, 32, sizeof_bits<ElementOutput>::value, ElementsPerAccess, 8 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L332)

<a id="type-9e58b74c35e1b2-6a1627"></a> 访问器类型与遍历方向 `WarpTileIteratorNotMixed` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< WarpShape, InstructionShape, int32_t, layout::RowMajor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L342)

<a id="type-9e58b74c35e1b2-5379cd"></a> 访问器类型与遍历方向 `WarpTileIteratorMixed` 在此特化采用 `epilogue::warp::TileIteratorTensorOpMixed< WarpShape, InstructionShape, float, 32, sizeof_bits<ElementOutput>::value, ElementsPerAccess, 8 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L399)

<a id="type-9e58b74c35e1b2-379b66"></a> 访问器类型与遍历方向 `WarpTileIteratorNotMixed` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< WarpShape, InstructionShape, float, layout::RowMajor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L409)

<a id="type-210f1b540bee9c"></a> **`DefaultIteratorsTensorOp< bfloat16_t, int32_t, 8, ThreadblockShape, WarpShape, InstructionShape, ThreadMap>`**。

<a id="type-210f1b540bee9c-d9a38d"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOpMixed< WarpShape, InstructionShape, int32_t, 32, 16, 8, 8 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L244)

<a id="type-25ae6be84e3c05"></a> **`DefaultIteratorsTensorOp< bfloat16_t, int32_t, 8, ThreadblockShape, WarpShape, InstructionShape, ThreadMap>`**。

<a id="type-25ae6be84e3c05-d9a38d"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOpMixed< WarpShape, InstructionShape, int32_t, 32, 16, 8, 8 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L244)

<a id="type-d8980f3572d5c9"></a> **`DefaultIteratorsTensorOp< half_t, float, 8, ThreadblockShape, WarpShape, InstructionShape, ThreadMap>`**。

<a id="type-d8980f3572d5c9-1b25f5"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOpMixed< WarpShape, InstructionShape, float, 32, 16, 8, 8 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L206)

<a id="type-6db0310cac625a"></a> **`DefaultIteratorsTensorOp< half_t, float, 8, ThreadblockShape, WarpShape, InstructionShape, ThreadMap>`**。

<a id="type-6db0310cac625a-1b25f5"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOpMixed< WarpShape, InstructionShape, float, 32, 16, 8, 8 >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L205)

<a id="type-ce35909e40f2c9"></a> **`DefaultIteratorsTensorOp< half_t, float, 8, ThreadblockShape, WarpShape, InstructionShape, ThreadMap>`**。

<a id="type-ce35909e40f2c9-1b25f5"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOpMixed< WarpShape, InstructionShape, float, 32, 16, 8, 8 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L206)

<a id="type-42bf8478321246"></a> **`DefaultIteratorsTensorOp< half_t, int32_t, 8, ThreadblockShape, WarpShape, InstructionShape, ThreadMap>`**。

<a id="type-42bf8478321246-d9a38d"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOpMixed< WarpShape, InstructionShape, int32_t, 32, 16, 8, 8 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L282)

<a id="type-3da7d44d7a6727"></a> **`DefaultIteratorsTensorOp< half_t, int32_t, 8, ThreadblockShape, WarpShape, InstructionShape, ThreadMap>`**。

<a id="type-3da7d44d7a6727-d9a38d"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOpMixed< WarpShape, InstructionShape, int32_t, 32, 16, 8, 8 >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L243)

<a id="type-ed43752b875301"></a> **`DefaultIteratorsTensorOp< half_t, int32_t, 8, ThreadblockShape, WarpShape, InstructionShape, ThreadMap>`**。

<a id="type-ed43752b875301-d9a38d"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOpMixed< WarpShape, InstructionShape, int32_t, 32, 16, 8, 8 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L282)

<a id="type-19cd0aaac6e0a4"></a> **`DefaultIteratorsTensorOp<float, float, 4, ThreadblockShape, WarpShape, InstructionShape, ThreadMap>`**。

<a id="type-19cd0aaac6e0a4-c5d5a4"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< WarpShape, InstructionShape, float, layout::RowMajor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L125)

<a id="type-dfd2838bdbe7d7"></a> **`DefaultIteratorsTensorOp<float, float, 4, ThreadblockShape, WarpShape, InstructionShape, ThreadMap>`**。

<a id="type-dfd2838bdbe7d7-c5d5a4"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< WarpShape, InstructionShape, float, layout::RowMajor >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L124)

<a id="type-1f6ffd7f0880a4"></a> **`DefaultIteratorsTensorOp<float, float, 4, ThreadblockShape, WarpShape, InstructionShape, ThreadMap>`**。

<a id="type-1f6ffd7f0880a4-c5d5a4"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< WarpShape, InstructionShape, float, layout::RowMajor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L125)

<a id="type-80e4656d5ce024"></a> **`DefaultIteratorsTensorOp<float, int32_t, ElementsPerAccess, ThreadblockShape, WarpShape, InstructionShape, ThreadMap>`**。

<a id="type-80e4656d5ce024-a544da"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< WarpShape, InstructionShape, int32_t, layout::RowMajor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L175)

<a id="type-be82ee6e20f6d6"></a> **`DefaultIteratorsTensorOp<float, int32_t, ElementsPerAccess, ThreadblockShape, WarpShape, InstructionShape, ThreadMap>`**。

<a id="type-be82ee6e20f6d6-a544da"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< WarpShape, InstructionShape, int32_t, layout::RowMajor >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L174)

<a id="type-4d2992012e4d88"></a> **`DefaultIteratorsTensorOp<float, int32_t, ElementsPerAccess, ThreadblockShape, WarpShape, InstructionShape, ThreadMap>`**。

<a id="type-4d2992012e4d88-a544da"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< WarpShape, InstructionShape, int32_t, layout::RowMajor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L175)

<a id="type-2d74e7295a0d8d"></a> **`DefaultIteratorsTensorOp<int32_t, int32_t, ElementsPerAccess, ThreadblockShape, WarpShape, InstructionShape, ThreadMap>`**。

<a id="type-2d74e7295a0d8d-a544da"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< WarpShape, InstructionShape, int32_t, layout::RowMajor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L150)

<a id="type-2300b92b7a44c0"></a> **`DefaultIteratorsTensorOp<int32_t, int32_t, ElementsPerAccess, ThreadblockShape, WarpShape, InstructionShape, ThreadMap>`**。

<a id="type-2300b92b7a44c0-a544da"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< WarpShape, InstructionShape, int32_t, layout::RowMajor >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L149)

<a id="type-d51e93bee85e07"></a> **`DefaultIteratorsTensorOp<int32_t, int32_t, ElementsPerAccess, ThreadblockShape, WarpShape, InstructionShape, ThreadMap>`**。

<a id="type-d51e93bee85e07-a544da"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< WarpShape, InstructionShape, int32_t, layout::RowMajor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L150)

<a id="type-eb237332eae706"></a> **`DefaultStreamkEpilogueWithBroadcastTensorOp`**。

<a id="type-eb237332eae706-6cce85"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L151)

<a id="type-eb237332eae706-72fa0f"></a> 访问器类型与遍历方向 `TensorTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementTensor >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L161)

<a id="type-3c24b610205ca9"></a> **`DefaultStreamkEpilogueWithBroadcastTensorOp`**。

<a id="type-3c24b610205ca9-6cce85"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L282)

<a id="type-3c24b610205ca9-72fa0f"></a> 访问器类型与遍历方向 `TensorTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementTensor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L292)

<a id="type-7a28b84169926a"></a> **`DefaultStreamkEpilogueWithBroadcastTensorOp`**。

<a id="type-7a28b84169926a-6cce85"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L282)

<a id="type-7a28b84169926a-72fa0f"></a> 访问器类型与遍历方向 `TensorTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementTensor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L292)

<a id="type-fcb0674917a864"></a> **`DefaultThreadMapSimt::Detail`**。

<a id="type-fcb0674917a864-df11ac"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_thread_map_simt.h#L80)

<a id="type-e7ad22859aaecc"></a> **`DefaultThreadMapSimt::Detail`**。

<a id="type-e7ad22859aaecc-df11ac"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_thread_map_simt.h#L80)

<a id="type-45f5df7b4260d5"></a> **`DefaultThreadMapSimt::Detail`**。

<a id="type-45f5df7b4260d5-df11ac"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_thread_map_simt.h#L80)

<a id="type-0425e620aabeff"></a> **`DefaultThreadMapTensorOp::Detail`**。

<a id="type-0425e620aabeff-df11ac"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_thread_map_tensor_op.h#L81)

<a id="type-9d0bb54f259169"></a> **`DefaultThreadMapTensorOp::Detail`**。

<a id="type-9d0bb54f259169-df11ac"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_thread_map_tensor_op.h#L81)

<a id="type-0f760b0e6e4542"></a> **`DefaultThreadMapTensorOp::Detail`**。

<a id="type-0f760b0e6e4542-df11ac"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_thread_map_tensor_op.h#L81)

<a id="type-169b4ce61351b3"></a> **`DefaultThreadMapTensorOpForFusedBias::Detail`**。

<a id="type-169b4ce61351b3-df11ac"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/default_thread_map_tensor_op_for_fused_bias.h#L82)

<a id="type-a0b742f2e4613d"></a> **`DefaultThreadMapTensorOpForFusedBias::Detail`**。

<a id="type-a0b742f2e4613d-df11ac"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/default_thread_map_tensor_op_for_fused_bias.h#L82)

<a id="type-099a02419aa0a8"></a> **`DefaultThreadMapVoltaTensorOp< ThreadblockShape_, WarpShape_, PartitionsK, ElementOutput_, ElementsPerAccess, float>::Detail`**。

<a id="type-099a02419aa0a8-df11ac"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L181)

<a id="type-96b65524fbd7c9"></a> **`DefaultThreadMapVoltaTensorOp< ThreadblockShape_, WarpShape_, PartitionsK, ElementOutput_, ElementsPerAccess, float>::Detail`**。

<a id="type-96b65524fbd7c9-df11ac"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L181)

<a id="type-022664618f024d"></a> **`DefaultThreadMapVoltaTensorOp< ThreadblockShape_, WarpShape_, PartitionsK, ElementOutput_, ElementsPerAccess, float>::Detail`**。

<a id="type-022664618f024d-df11ac"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L181)

<a id="type-07c36de4331dc8"></a> **`DefaultThreadMapVoltaTensorOp< ThreadblockShape_, WarpShape_, PartitionsK, ElementOutput_, ElementsPerAccess, half_t>::Detail`**。

<a id="type-07c36de4331dc8-df11ac"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L100)

<a id="type-c56636c2f6d821"></a> **`DefaultThreadMapVoltaTensorOp< ThreadblockShape_, WarpShape_, PartitionsK, ElementOutput_, ElementsPerAccess, half_t>::Detail`**。

<a id="type-c56636c2f6d821-df11ac"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L100)

<a id="type-9de5d4d899b2fb"></a> **`DefaultThreadMapVoltaTensorOp< ThreadblockShape_, WarpShape_, PartitionsK, ElementOutput_, ElementsPerAccess, half_t>::Detail`**。

<a id="type-9de5d4d899b2fb-df11ac"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L100)

<a id="type-9c3f14cec81b9d"></a> **`DefaultThreadMapWmmaTensorOp::Detail`**。

<a id="type-9c3f14cec81b9d-df11ac"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_thread_map_wmma_tensor_op.h#L83)

<a id="type-dd95d8ae704c9a"></a> **`DefaultThreadMapWmmaTensorOp::Detail`**。

<a id="type-dd95d8ae704c9a-df11ac"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_thread_map_wmma_tensor_op.h#L83)

<a id="type-0e9f7d27372016"></a> **`DefaultThreadMapWmmaTensorOp::Detail`**。

<a id="type-0e9f7d27372016-df11ac"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_thread_map_wmma_tensor_op.h#L83)

<a id="type-50d75bf0929e0d"></a> **`DirectStoreEpilogueIterator`**。

<a id="type-50d75bf0929e0d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/direct_store_epilogue_iterator.h#L71)

<a id="type-50d75bf0929e0d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/direct_store_epilogue_iterator.h#L72)

<a id="type-ece040aea4af0a"></a> **`DirectStoreEpilogueIterator`**。

<a id="type-ece040aea4af0a-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/direct_store_epilogue_iterator.h#L71)

<a id="type-ece040aea4af0a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/direct_store_epilogue_iterator.h#L72)

<a id="type-79787951e80932"></a> **`DirectStoreEpilogueIterator`**。

<a id="type-79787951e80932-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/direct_store_epilogue_iterator.h#L71)

<a id="type-79787951e80932-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/direct_store_epilogue_iterator.h#L72)

<a id="type-abbfb4878adce6"></a> **`DualEpilogue::operator()`**。

<a id="type-abbfb4878adce6-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/45_dual_gemm/threadblock/dual_epilogue.h#L116)

<a id="type-abbfb4878adce6-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/45_dual_gemm/threadblock/dual_epilogue.h#L135)

<a id="type-abbfb4878adce6-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/45_dual_gemm/threadblock/dual_epilogue.h#L145)

<a id="type-60b6f0d1e85002"></a> **`DualEpilogue::operator()`**。

<a id="type-60b6f0d1e85002-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_epilogue.h#L114)

<a id="type-60b6f0d1e85002-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_epilogue.h#L133)

<a id="type-60b6f0d1e85002-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_epilogue.h#L143)

<a id="type-902f753f571459"></a> **`DualEpilogue::operator()`**。

<a id="type-902f753f571459-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_epilogue.h#L114)

<a id="type-902f753f571459-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_epilogue.h#L133)

<a id="type-902f753f571459-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_epilogue.h#L143)

<a id="type-36b1ba8caa38c9"></a> **`Epilogue`**。

<a id="type-36b1ba8caa38c9-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue.h#L129)

<a id="type-36b1ba8caa38c9-225631"></a> 每线程片段类型 `AccumulatorFragment` 随 `AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue.h#L145)

<a id="type-36b1ba8caa38c9-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue.h#L157)

<a id="type-36b1ba8caa38c9-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue.h#L167)

<a id="type-5d097547d6666b"></a> **`Epilogue`**。

<a id="type-5d097547d6666b-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue.h#L128)

<a id="type-5d097547d6666b-225631"></a> 每线程片段类型 `AccumulatorFragment` 随 `AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue.h#L144)

<a id="type-5d097547d6666b-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue.h#L156)

<a id="type-5d097547d6666b-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue.h#L166)

<a id="type-7e83d938f35f50"></a> **`Epilogue`**。

<a id="type-7e83d938f35f50-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue.h#L132)

<a id="type-7e83d938f35f50-225631"></a> 每线程片段类型 `AccumulatorFragment` 随 `AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue.h#L148)

<a id="type-7e83d938f35f50-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue.h#L160)

<a id="type-7e83d938f35f50-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue.h#L170)

<a id="type-a736f17af9c379"></a> **`Epilogue`**。

<a id="type-a736f17af9c379-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/threadblock/epilogue.h#L127)

<a id="type-a736f17af9c379-225631"></a> 每线程片段类型 `AccumulatorFragment` 随 `AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/threadblock/epilogue.h#L143)

<a id="type-a736f17af9c379-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/threadblock/epilogue.h#L155)

<a id="type-a736f17af9c379-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/threadblock/epilogue.h#L165)

<a id="type-6b6c9153ca3f1d"></a> **`Epilogue`**。

<a id="type-6b6c9153ca3f1d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue.h#L127)

<a id="type-6b6c9153ca3f1d-225631"></a> 每线程片段类型 `AccumulatorFragment` 随 `AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue.h#L143)

<a id="type-6b6c9153ca3f1d-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue.h#L155)

<a id="type-6b6c9153ca3f1d-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue.h#L165)

<a id="type-171dda22074400"></a> **`EpilogueBase`**。

<a id="type-171dda22074400-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_base.h#L114)

<a id="type-171dda22074400-a2e010"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_base.h#L123)

<a id="type-0544fdb588f5aa"></a> **`EpilogueBase`**。

<a id="type-0544fdb588f5aa-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_base.h#L116)

<a id="type-0544fdb588f5aa-a2e010"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_base.h#L125)

<a id="type-725927cbfa6f5a"></a> **`EpilogueBase`**。

<a id="type-725927cbfa6f5a-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_base.h#L120)

<a id="type-725927cbfa6f5a-a2e010"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_base.h#L129)

<a id="type-d4f07388c77ead"></a> **`EpilogueBase`**。

<a id="type-d4f07388c77ead-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/threadblock/epilogue_base.h#L114)

<a id="type-d4f07388c77ead-a2e010"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/threadblock/epilogue_base.h#L123)

<a id="type-ab9ed0e47fd183"></a> **`EpilogueBase`**。

<a id="type-ab9ed0e47fd183-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_base.h#L116)

<a id="type-ab9ed0e47fd183-a2e010"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_base.h#L125)

<a id="type-41d55eac14e516"></a> **`EpilogueBaseStreamK`**。

<a id="type-41d55eac14e516-a525ca"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpMmaOperator::Shape::kM, Shape::kN / WarpMmaOperator::Shape::kN, PartitionsK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_base_streamk.h#L66)

<a id="type-41d55eac14e516-225631"></a> 每线程片段类型 `AccumulatorFragment` 随 `AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_base_streamk.h#L78)

<a id="type-31c898b313d9fa"></a> **`EpilogueBaseStreamK`**。

<a id="type-31c898b313d9fa-a525ca"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpMmaOperator::Shape::kM, Shape::kN / WarpMmaOperator::Shape::kN, PartitionsK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_base_streamk.h#L66)

<a id="type-31c898b313d9fa-225631"></a> 每线程片段类型 `AccumulatorFragment` 随 `AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_base_streamk.h#L78)

<a id="type-e6b4dd4bcbc118"></a> **`EpilogueBaseStreamK`**。

<a id="type-e6b4dd4bcbc118-a525ca"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpMmaOperator::Shape::kM, Shape::kN / WarpMmaOperator::Shape::kN, PartitionsK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_base_streamk.h#L66)

<a id="type-e6b4dd4bcbc118-225631"></a> 每线程片段类型 `AccumulatorFragment` 随 `AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_base_streamk.h#L78)

<a id="type-3366a738f53925"></a> **`EpilogueDepthwise`**。

<a id="type-3366a738f53925-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L85)

<a id="type-3366a738f53925-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L104)

<a id="type-3366a738f53925-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L114)

<a id="type-3366a738f53925-4cb066"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L118)

<a id="type-cbd3c0ee2bf795"></a> **`EpilogueDepthwise`**。

<a id="type-cbd3c0ee2bf795-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L85)

<a id="type-cbd3c0ee2bf795-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L104)

<a id="type-cbd3c0ee2bf795-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L114)

<a id="type-cbd3c0ee2bf795-4cb066"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L118)

<a id="type-c7350e428cbe21"></a> **`EpilogueDepthwise`**。

<a id="type-c7350e428cbe21-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L85)

<a id="type-c7350e428cbe21-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L104)

<a id="type-c7350e428cbe21-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L114)

<a id="type-c7350e428cbe21-4cb066"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L118)

<a id="type-300ab9ffc09acd"></a> **`EpilogueDirectStore::operator()`**。

<a id="type-300ab9ffc09acd-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L83)

<a id="type-300ab9ffc09acd-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L102)

<a id="type-300ab9ffc09acd-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L112)

<a id="type-300ab9ffc09acd-a2e010"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L115)

<a id="type-300ab9ffc09acd-2d3a6e"></a> 矩阵乘加路径 `QuadShapePerPatialMma` 在此特化采用 `MatrixShape<4, 4>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L140)

<a id="type-e8981ded2ee9d1"></a> **`EpilogueDirectStore::operator()`**。

<a id="type-e8981ded2ee9d1-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L83)

<a id="type-e8981ded2ee9d1-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L102)

<a id="type-e8981ded2ee9d1-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L112)

<a id="type-e8981ded2ee9d1-a2e010"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L115)

<a id="type-e8981ded2ee9d1-2d3a6e"></a> 矩阵乘加路径 `QuadShapePerPatialMma` 在此特化采用 `MatrixShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L140)

<a id="type-e477ded42bf4ae"></a> **`EpilogueDirectStore::operator()`**。

<a id="type-e477ded42bf4ae-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L83)

<a id="type-e477ded42bf4ae-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L102)

<a id="type-e477ded42bf4ae-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L112)

<a id="type-e477ded42bf4ae-a2e010"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L115)

<a id="type-e477ded42bf4ae-2d3a6e"></a> 矩阵乘加路径 `QuadShapePerPatialMma` 在此特化采用 `MatrixShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L140)

<a id="type-a9fdf268ad3a6b"></a> **`EpilogueFusedVisitorConcept`**。

<a id="type-a9fdf268ad3a6b-c3c707"></a> 每线程片段类型 `AccumulatorFragment` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L60)

<a id="type-ab10d9b01d3941"></a> **`EpilogueFusedVisitorConcept`**。

<a id="type-ab10d9b01d3941-c3c707"></a> 每线程片段类型 `AccumulatorFragment` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L60)

<a id="type-c850272ddc66e7"></a> **`EpilogueFusedVisitorConcept`**。

<a id="type-c850272ddc66e7-c3c707"></a> 每线程片段类型 `AccumulatorFragment` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L60)

<a id="type-17f79076008293"></a> **`EpilogueGemmKReduction`**。

<a id="type-17f79076008293-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_gemm_k_reduction.h#L80)

<a id="type-17f79076008293-79ccf5"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kIterations>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_gemm_k_reduction.h#L100)

<a id="type-635a7878516125"></a> **`EpilogueGemmKReduction`**。

<a id="type-635a7878516125-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_gemm_k_reduction.h#L86)

<a id="type-635a7878516125-79ccf5"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kIterations>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_gemm_k_reduction.h#L106)

<a id="type-73938baab9422b"></a> **`EpilogueGemmKReduction`**。

<a id="type-73938baab9422b-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_gemm_k_reduction.h#L80)

<a id="type-73938baab9422b-79ccf5"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kIterations>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_gemm_k_reduction.h#L100)

<a id="type-bb11a48e03c093"></a> **`EpilogueGemmKReduction`**。

<a id="type-bb11a48e03c093-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_gemm_k_reduction.h#L82)

<a id="type-bb11a48e03c093-79ccf5"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kIterations>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_gemm_k_reduction.h#L102)

<a id="type-39abdeb3906417"></a> **`EpilogueMoeFusedFinalize`**。

<a id="type-39abdeb3906417-bd757d"></a> 元素或操作数表示 `ElementIntermediate` 随 `ThreadEpilogueOp` 的关联类型 `ElementD` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L67)

<a id="type-39abdeb3906417-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L71)

<a id="type-39abdeb3906417-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L74)

<a id="type-39abdeb3906417-ad21c5"></a> 共享内存映射 `SmemLayoutD` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomD{}, EpilogueTile{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L84)

<a id="type-cd0d4f050ce7f2"></a> **`EpilogueMoeFusedFinalizeBuilder`**。

<a id="type-cd0d4f050ce7f2-b01fe2"></a> tile 的表示 `EpiTileN` 在此特化采用 `decltype(min(size<1>(TileShape{}), _32{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L444)

<a id="type-cd0d4f050ce7f2-d4cb7f"></a> 共享内存映射 `SmemLayoutAtomD` 在此特化采用 `decltype(detail::sm90_get_epilogue_smem_swizzle_layout_atom<StrideD, ElementAccumulator, EpilogueTile>())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L454)

<a id="type-316c3dec12ef4c"></a> **`EpiloguePipelined`**。

<a id="type-316c3dec12ef4c-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L139)

<a id="type-316c3dec12ef4c-56c619"></a> 元素或操作数表示 `ElementSource` 随 `OutputTileSourceIterator` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L150)

<a id="type-316c3dec12ef4c-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L159)

<a id="type-316c3dec12ef4c-604c80"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array< typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L174)

<a id="type-eede0b7e5a8a8b"></a> **`EpiloguePipelined`**。

<a id="type-eede0b7e5a8a8b-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L139)

<a id="type-eede0b7e5a8a8b-56c619"></a> 元素或操作数表示 `ElementSource` 随 `OutputTileSourceIterator` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L150)

<a id="type-eede0b7e5a8a8b-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L159)

<a id="type-eede0b7e5a8a8b-604c80"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array< typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L174)

<a id="type-8c736d2911c9c8"></a> **`EpiloguePipelined`**。

<a id="type-8c736d2911c9c8-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L141)

<a id="type-8c736d2911c9c8-56c619"></a> 元素或操作数表示 `ElementSource` 随 `OutputTileSourceIterator` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L152)

<a id="type-8c736d2911c9c8-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L161)

<a id="type-8c736d2911c9c8-604c80"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array< typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L176)

[返回PORTABLE epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
