# PORTABLE · 被选中的实际类型（6）

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-7d5c0c3287a3612"></a> `KernelTraits`。类型 `DTypeQKAccum` 由 `USE_FP16_QK_REDUCTION && std::is_same_v<DTypeQ, half>` 选择。条件为真用 `half`，为假用 `float`。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2055)

<a id="contract-e8881300131ee46"></a> `KernelTraits`。类型 `DTypeQKAccum` 由 `USE_FP16_QK_REDUCTION && std::is_same_v<DTypeQ, half>` 选择。条件为真用 `half`，为假用 `float`。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L3448)

<a id="contract-7b100286ca5166e"></a> `KernelTraits`。类型 `DTypeQKAccum` 由 `USE_FP16_QK_REDUCTION && std::is_same_v<DTypeQ, half>` 选择。条件为真用 `half`，为假用 `float`。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L3633)

<a id="contract-7e6c50fa9570b51"></a> `LinearStore`。`layouts` 依次持有以下类型，用于模板组合：`cuda::std::layout_left`, `cuda::std::layout_right`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_layout.cu#L130)

<a id="contract-0f17f62d05bb962"></a> `LoadInternal`。模板 `WarpExchangeT` 选择 `WarpExchange`；实例参数依此版声明顺序为 `InputT`, `ITEMS_PER_THREAD`, `LOGICAL_WARP_THREADS`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_load.cuh#L331)

<a id="contract-d6506b85d03eacd"></a> `MM1`。`ThreadblockSwizzle` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L224)

<a id="contract-53ceb8d0d2f8555"></a> `MM1`。`ThreadblockSwizzle` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L224)

<a id="contract-7080d56ecde6b22"></a> `MQALogitsSharedStorage`。类型 `qk_dtype_t` 由 `kIsFP4` 选择。条件为真用 `uint8_t`，为假用 `__nv_fp8_e4m3`。 [源中定义](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/mqa_logits.cuh#L16)

<a id="contract-75433df433d30d0"></a> `MQALogitsSharedStorage`。类型 `sf_dtype_t` 由 `kIsFP4` 选择。条件为真用 `uint32_t`，为假用 `float`。 [源中定义](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/mqa_logits.cuh#L17)

<a id="contract-cf3c26b4ae24fcf"></a> `MmaSimt`。类型 `ThreadLayoutA` 由 `platform::is_same< layout::ColumnMajorInterleaved<4>, LayoutA >::value` 选择。条件为真用 `layout::ColumnMajor`，为假用 `platform::conditional < platform::is_same< layout::RowMajorInterleaved<4>, LayoutA >::value, layout::RowMajor, LayoutA>::type`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt.h#L123)

<a id="contract-a12624718f664f6"></a> `MmaSimt`。类型 `ThreadLayoutA` 由 `platform::is_same< layout::ColumnMajorInterleaved<4>, LayoutA >::value` 选择。条件为真用 `layout::ColumnMajor`，为假用 `platform::conditional < platform::is_same< layout::RowMajorInterleaved<4>, LayoutA >::value, layout::RowMajor, LayoutA>::type`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt.h#L123)

<a id="contract-db85dd34b6b125f"></a> `MmaSimt`。类型 `ThreadLayoutA` 由 `platform::is_same< layout::ColumnMajorInterleaved<4>, LayoutA >::value` 选择。条件为真用 `layout::ColumnMajor`，为假用 `platform::conditional < platform::is_same< layout::RowMajorInterleaved<4>, LayoutA >::value, layout::RowMajor, LayoutA>::type`。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt.h#L123)

<a id="contract-3cb5c8236aa3e00"></a> `MmaSimt`。类型 `ThreadLayoutB` 由 `platform::is_same< layout::ColumnMajorInterleaved<4>, LayoutB >::value` 选择。条件为真用 `layout::ColumnMajor`，为假用 `platform::conditional < platform::is_same< layout::RowMajorInterleaved<4>, LayoutB >::value, layout::RowMajor, LayoutB>::type`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt.h#L130)

<a id="contract-8d2c4f4ad88c2d0"></a> `MmaSimt`。类型 `ThreadLayoutB` 由 `platform::is_same< layout::ColumnMajorInterleaved<4>, LayoutB >::value` 选择。条件为真用 `layout::ColumnMajor`，为假用 `platform::conditional < platform::is_same< layout::RowMajorInterleaved<4>, LayoutB >::value, layout::RowMajor, LayoutB>::type`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt.h#L130)

<a id="contract-5081d867948d85a"></a> `MmaSimt`。类型 `ThreadLayoutB` 由 `platform::is_same< layout::ColumnMajorInterleaved<4>, LayoutB >::value` 选择。条件为真用 `layout::ColumnMajor`，为假用 `platform::conditional < platform::is_same< layout::RowMajorInterleaved<4>, LayoutB >::value, layout::RowMajor, LayoutB>::type`。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt.h#L130)

<a id="contract-2fec10156597454"></a> `MmaTensorOpWmmaAccumulatorTileIterator`。模板 `WmmaDataType` 选择 `CutlassToWmmaDataType`；实例参数依此版声明顺序为 `Element`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L655)

<a id="contract-e92cd30d81cc665"></a> `MmaTensorOpWmmaAccumulatorTileIterator`。模板 `WmmaDataType` 选择 `CutlassToWmmaDataType`；实例参数依此版声明顺序为 `Element`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L655)

<a id="contract-b808d0b70ec4a28"></a> `MmaTensorOpWmmaAccumulatorTileIterator`。模板 `WmmaDataType` 选择 `CutlassToWmmaDataType`；实例参数依此版声明顺序为 `Element`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L655)

<a id="contract-756683527c05658"></a> `MmaTensorOpWmmaMultiplicandTileIterator`。模板 `WmmaDataType` 选择 `CutlassToWmmaDataType`；实例参数依此版声明顺序为 `Element`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L152)

<a id="contract-68408dd8c04a492"></a> `MmaTensorOpWmmaMultiplicandTileIterator`。模板 `WmmaDataType` 选择 `CutlassToWmmaDataType`；实例参数依此版声明顺序为 `Element`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L400)

<a id="contract-618b1640a8b5948"></a> `MmaTensorOpWmmaMultiplicandTileIterator`。模板 `WmmaDataType` 选择 `CutlassToWmmaDataType`；实例参数依此版声明顺序为 `Element`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L152)

<a id="contract-fe3ebdff4886544"></a> `MmaTensorOpWmmaMultiplicandTileIterator`。模板 `WmmaDataType` 选择 `CutlassToWmmaDataType`；实例参数依此版声明顺序为 `Element`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L400)

<a id="contract-aa0b9b519b5356d"></a> `MmaTensorOpWmmaMultiplicandTileIterator`。模板 `WmmaDataType` 选择 `CutlassToWmmaDataType`；实例参数依此版声明顺序为 `Element`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L152)

<a id="contract-baf568582534241"></a> `MmaTensorOpWmmaMultiplicandTileIterator`。模板 `WmmaDataType` 选择 `CutlassToWmmaDataType`；实例参数依此版声明顺序为 `Element`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L400)

<a id="contract-03ab186d79540cf"></a> `OobInequalityOp`。模板 `BlockLoadT` 选择 `BlockLoad`；实例参数依此版声明顺序为 `T`, `AgentRlePolicyT::BLOCK_THREADS`, `AgentRlePolicyT::ITEMS_PER_THREAD`, `AgentRlePolicyT::LOAD_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L222)

<a id="contract-d9213637cd481ab"></a> `OobInequalityOp`。模板 `WarpExchangeLengths` 选择 `WarpExchange`；实例参数依此版声明顺序为 `LengthT`, `ITEMS_PER_THREAD`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L246)

<a id="contract-aef01570eaf2a18"></a> `OobInequalityOp`。模板 `WarpExchangeOffsets` 选择 `WarpExchange`；实例参数依此版声明顺序为 `OffsetT`, `ITEMS_PER_THREAD`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L245)

<a id="contract-2280a0e5d27316b"></a> `OobInequalityOp`。模板 `WarpExchangePairsStorage` 选择 `_If`；实例参数依此版声明顺序为 `STORE_WARP_TIME_SLICING`, `WarpExchangePairs::TempStorage`, `NullType`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L242)

<a id="contract-97e44bdb96caedf"></a> `OobInequalityOp`。模板 `WarpExchangePairs` 选择 `WarpExchange`；实例参数依此版声明顺序为 `LengthOffsetPair`, `ITEMS_PER_THREAD`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L240)

<a id="contract-67805cd23b4695b"></a> `OobInequalityOp`。模板 `WarpScanPairs` 选择 `WarpScan`；实例参数依此版声明顺序为 `LengthOffsetPair`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L229)

<a id="contract-0e0c268abb3ea91"></a> `Options`。模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L218)

<a id="contract-8e274757616b7d7"></a> `Options`。模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L197)

<a id="contract-4423e782edd0929"></a> `Options`。模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L196)

<a id="contract-3b495e7fbcb0e69"></a> `Options`。模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L224)

<a id="contract-b97bae08aa4fdcf"></a> `Options`。模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L198)

<a id="contract-fa55d64bfc7339c"></a> `Options`。模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L224)

<a id="contract-da56e5db5a6a8b6"></a> `Options`。模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L196)

<a id="contract-485fdb602b18e5e"></a> `Options`。模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L197)

<a id="contract-c564a9897836749"></a> `Options`。模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L218)

<a id="contract-31d8794d98e1988"></a> `Options`。模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L218)

<a id="contract-447a51afab1cc0f"></a> `Options`。模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L261)

<a id="contract-de7fa26d22f60c1"></a> `Options`。模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/21_quaternion_gemm/quaternion_gemm.cu#L198)

<a id="contract-e7c2f968e7ec428"></a> `Options`。模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L261)

<a id="contract-201eec7df691c88"></a> `RankK`。模板 `RankKkernel` 选择 `DefaultRankKUniversal`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `kTransformA`, `kAlignmentA`, `ElementC`, `LayoutC`, `kFillModeC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`, `kBlasMode`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/rank_k.h#L137)

<a id="contract-d840c34fa307f89"></a> `RankK`。模板 `RankKkernel` 选择 `DefaultRankKUniversal`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `kTransformA`, `kAlignmentA`, `ElementC`, `LayoutC`, `kFillModeC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`, `kBlasMode`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/rank_k.h#L137)

<a id="contract-0be92c263e9477d"></a> `RankK`。模板 `RankKkernel` 选择 `DefaultRankKUniversal`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `kTransformA`, `kAlignmentA`, `ElementC`, `LayoutC`, `kFillModeC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`, `kBlasMode`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/rank_k.h#L137)

<a id="contract-bc2699e48849261"></a> `RankK`。模板 `RankKkernel` 选择 `DefaultRankKUniversal`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `kTransformA`, `kAlignmentA`, `ElementC`, `LayoutC`, `kFillModeC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`, `kBlasMode`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/rank_k.h#L137)

<a id="contract-cfe577647434ed2"></a> `SafeFP4`。类型 `EpilogueFusionOp` 由 `\ SwapAB` 选择。条件为真用 `\ cutlass::epilogue::fusion::ScaledAccPerRowBiasPerColScaleScatter< \ LayoutD, ElementFinalOutput, ElementAccumulator, ElementBias, ElementRouterScales>`，为假用 `\ cutlass::epilogue::fusion::ScaledAccPerColBiasPerRowScaleScatter< \ LayoutD, ElementFinalOutput, ElementAccumulator, ElementBias, ElementRouterScales>`。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L415)

<a id="contract-3ca8d9e5ed95a52"></a> `SafeFP4`。类型 `EpilogueScheduleSM10xFinalize` 由 `\ !IsFinalizeFusion && IsSM10x` 选择。条件为真用 `\ std::conditional_t<Is2SM, cutlass::epilogue::PtrArrayTmaWarpSpecialized2Sm, \ cutlass::epilogue::PtrArrayTmaWarpSpecialized1Sm>`，为假用 `\ EpilogueSchedule`。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L384)

<a id="contract-7e5b0dce2b8cc16"></a> `SafeFP4`。类型 `EpilogueScheduleSM10x` 由 `\ IsTmaSM10xEpilogue` 选择。条件为真用 `\ std::conditional_t<Is2SM, cutlass::epilogue::PtrArrayTmaWarpSpecialized2Sm, \ cutlass::epilogue::PtrArrayTmaWarpSpecialized1Sm>`，为假用 `\ std::conditional_t<Is2SM, cutlass::epilogue::PtrArrayNoSmemWarpSpecialized2Sm, \ cutlass::epilogue::PtrArrayNoSmemWarpSpecialized1Sm>`。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L370)

<a id="contract-54727933c4542bb"></a> `SafeFP4`。类型 `KernelScheduleSM100` 由 `\ Is2SM` 选择。条件为真用 `\ std::conditional_t<IsBlockScaled, KernelSchedule2SmSm100BlockScaled, \ cutlass::gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100>`，为假用 `\ std::conditional_t<IsBlockScaled, KernelSchedule1SmSm100BlockScaled, \ cutlass::gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100>`。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L454)

<a id="contract-e968d7be4acf527"></a> `SharedLoadIterator`。`LoadType` 的每个数组包含 `const_min(128 / sizeof_bits<Element>::value, ThreadMap::kElementsPerAccess)` 个 `Element`。显式对齐参数 `const_min(16, kAlignment)`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/shared_load_iterator.h#L106)

<a id="contract-06f354038be805b"></a> `SharedLoadIterator`。`LoadType` 的每个数组包含 `const_min(128 / sizeof_bits<Element>::value, ThreadMap::kElementsPerAccess)` 个 `Element`。显式对齐参数 `const_min(16, kAlignment)`。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/shared_load_iterator.h#L106)

<a id="contract-2413cdabcd106e0"></a> `SharedLoadIterator`。`LoadType` 的每个数组包含 `const_min(128 / sizeof_bits<Element>::value, ThreadMap::kElementsPerAccess)` 个 `Element`。显式对齐参数 `const_min(16, kAlignment)`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/shared_load_iterator.h#L106)

<a id="contract-b4aed9463219c24"></a> `SharedLoadIteratorMixed`。`LoadType` 的每个数组包含 `4` 个 `Element`。显式对齐参数 `16`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L298)

<a id="contract-c081babc4359414"></a> `SharedLoadIteratorMixed`。`LoadType` 的每个数组包含 `4` 个 `Element`。显式对齐参数 `16`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L467)

<a id="contract-6019d5b1977bb29"></a> `SharedLoadIteratorMixed`。`LoadType` 的每个数组包含 `4` 个 `Element`。显式对齐参数 `16`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L298)

<a id="contract-30bb4225cf4e7df"></a> `SharedLoadIteratorMixed`。`LoadType` 的每个数组包含 `4` 个 `Element`。显式对齐参数 `16`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L467)

<a id="contract-e6063def3c5738e"></a> `SharedLoadIteratorMixed`。`LoadType` 的每个数组包含 `4` 个 `Element`。显式对齐参数 `16`。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L298)

<a id="contract-fe4d697ecbb7e47"></a> `SharedLoadIteratorMixed`。`LoadType` 的每个数组包含 `4` 个 `Element`。显式对齐参数 `16`。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L467)

<a id="contract-4874ca4a01b96fa"></a> `SharedLoadIteratorMixed`。`LoadType` 的每个数组包含 `const_min(128 / sizeof_bits<Element>::value, ThreadMap::kElementsPerAccess)` 个 `Element`。显式对齐参数 `const_min(16, kAlignment)`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L126)

<a id="contract-f9314b67fd4e5c9"></a> `SharedLoadIteratorMixed`。`LoadType` 的每个数组包含 `const_min(128 / sizeof_bits<Element>::value, ThreadMap::kElementsPerAccess)` 个 `Element`。显式对齐参数 `const_min(16, kAlignment)`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L126)

<a id="contract-3f9a98476b1ced3"></a> `SharedLoadIteratorMixed`。`LoadType` 的每个数组包含 `const_min(128 / sizeof_bits<Element>::value, ThreadMap::kElementsPerAccess)` 个 `Element`。显式对齐参数 `const_min(16, kAlignment)`。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L126)

<a id="contract-d0d222e65daf49f"></a> `SharedLoadIteratorPitchLinear`。`LoadType` 的每个数组包含 `const_min(128 / sizeof_bits<Element>::value, ThreadMap::kElementsPerAccess)` 个 `Element`。显式对齐参数 `const_min(16, kAlignment)`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/shared_load_iterator_pitch_linear.h#L98)

<a id="contract-4fbea173283dc6d"></a> `SharedLoadIteratorPitchLinear`。`LoadType` 的每个数组包含 `const_min(128 / sizeof_bits<Element>::value, ThreadMap::kElementsPerAccess)` 个 `Element`。显式对齐参数 `const_min(16, kAlignment)`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/shared_load_iterator_pitch_linear.h#L98)

<a id="contract-d78482b091e9ec5"></a> `SharedLoadIteratorPitchLiner`。`LoadType` 的每个数组包含 `const_min(128 / sizeof_bits<Element>::value, ThreadMap::kElementsPerAccess)` 个 `Element`。显式对齐参数 `const_min(16, kAlignment)`。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/shared_load_iterator_pitch_liner.h#L98)

<a id="contract-3a9256fa5715fdf"></a> `SimpleStorage`。模板 `packed_tile_t` 选择 `PackedAligned`；实例参数依此版声明顺序为 `state_t`, `elemsPerTileMember`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L297)

<a id="contract-010fcce6bc95801"></a> `Sm1xxGemmSparseConfig`。类型 `TensorEAtom` 由 `(IsF8F6F4 &#124;&#124; IsI8)` 选择。条件为真用 `TensorEAtom_MMA_S8orF8F6F4`，为假用 `cute::conditional_t<IsF4, TensorEAtom_MMA_F4, cute::conditional_t<IsTF32, TensorEAtom_MMA_TF32, TensorEAtom_MMA_F16>>`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L128)

<a id="contract-1a6cf6436f7e4fa"></a> `Sm1xxGemmSparseConfig`。类型 `TensorEAtom` 由 `(IsF8F6F4 &#124;&#124; IsI8)` 选择。条件为真用 `TensorEAtom_MMA_S8orF8F6F4`，为假用 `cute::conditional_t<IsF4, TensorEAtom_MMA_F4, cute::conditional_t<IsTF32, TensorEAtom_MMA_TF32, TensorEAtom_MMA_F16>>`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L128)

<a id="contract-dd29c0f41a83923"></a> `SmallSegmentsSelectorT`。模板 `AgentWarpMergeSortT` 选择 `AgentSubWarpSort`；实例参数依此版声明顺序为 `Order == SortOrder::Descending`, `MediumPolicyT`, `KeyT`, `ValueT`, `OffsetT`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_sort.cuh#L158)

<a id="contract-bd2e118786b5e9a"></a> `SmallSegmentsSelectorT`。模板 `MediumAgentWarpMergeSortT` 选择 `AgentSubWarpSort`；实例参数依此版声明顺序为 `Order == SortOrder::Descending`, `MediumPolicyT`, `KeyT`, `ValueT`, `OffsetT`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_sort.cuh#L331)

<a id="contract-8e7ef8eb561e8cf"></a> `SmallSegmentsSelectorT`。模板 `SmallAgentWarpMergeSortT` 选择 `AgentSubWarpSort`；实例参数依此版声明顺序为 `Order == SortOrder::Descending`, `SmallPolicyT`, `KeyT`, `ValueT`, `OffsetT`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_sort.cuh#L334)

<a id="contract-c6a04c3620e333f"></a> `SmallSegmentsSelectorT`。模板 `WarpReduceT` 选择 `WarpReduce`；实例参数依此版声明顺序为 `KeyT`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_sort.cuh#L156)

<a id="contract-5f16a7de23a8c43"></a> `SparseFwdArgT`。类型 `SparseFwdArgT` 由 `is_decode_v<FWD_MODE>` 选择。条件为真用 `SparseAttnDecodeParams`，为假用 `SparseAttnFwdParams`。 [源中定义](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/params.h#L180)

<a id="contract-1f17e0293f7e376"></a> `Storage`。`Storage` 绑定 `uint8_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/aligned_buffer.h#L54)

<a id="contract-7dfea1f4a10a1cb"></a> `Storage`。`Storage` 绑定 `uint8_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/aligned_buffer.h#L54)

<a id="contract-bb396e4a548f77c"></a> `Storage`。`Storage` 绑定 `uint8_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/aligned_buffer.h#L54)

<a id="contract-5b8706bde9aa532"></a> `Storage`。`Storage` 绑定 `uint8_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/integer_subbyte.h#L77)

<a id="contract-0a4115ae83790ed"></a> `StoreInternal`。模板 `WarpExchangeT` 选择 `WarpExchange`；实例参数依此版声明顺序为 `T`, `ITEMS_PER_THREAD`, `LOGICAL_WARP_THREADS`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_store.cuh#L299)

<a id="contract-a50784edad1b81a"></a> `SubbyteReference`。类型 `CudaAtomicType` 由 `sizeof_bits<StorageUnit>::value == 16` 选择。条件为真用 `uint32_t`，为假用 `uint64_t`。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/subbyte_reference.h#L677)

<a id="contract-79ece17ed506f21"></a> `SubbyteReference`。类型 `CudaAtomicType` 由 `sizeof_bits<StorageUnit>::value == 16` 选择。条件为真用 `uint32_t`，为假用 `uint64_t`。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/subbyte_reference.h#L636)

<a id="contract-33942849f5fac18"></a> `SubbyteReference`。类型 `CudaAtomicType` 由 `sizeof_bits<StorageUnit>::value == 16` 选择。条件为真用 `uint32_t`，为假用 `uint64_t`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/subbyte_reference.h#L677)

<a id="contract-429ec0bce0825b5"></a> `SubbyteReference`。类型 `CudaAtomicType` 由 `sizeof_bits<StorageUnit>::value == 16` 选择。条件为真用 `uint32_t`，为假用 `uint64_t`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/subbyte_reference.h#L680)

<a id="contract-e231fe22005143d"></a> `T`。类型 `T` 由 `kSigned` 选择。条件为真用 `int`，为假用 `unsigned`。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/integer_subbyte.h#L74)

<a id="contract-e174771d8511fa4"></a> `TestAllocatorAttachment`。模板 `cuda_par_info` 选择 `policy_info`；实例参数依此版声明顺序为 `thrust::system::cuda::detail::par_t`, `thrust::cuda_cub::execute_on_stream_base`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/allocator_aware_policies.cu#L107)

<a id="contract-9ea02eb07a061ca"></a> `TestbedConv2d`。模板 `ReductionDevice` 选择 `ReduceSplitK`；实例参数依此版声明顺序为 `ReductionKernel`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv2d_testbed.h#L93)

<a id="contract-c4b9375ce928805"></a> `TestbedConv2d`。模板 `ReductionDevice` 选择 `ReduceSplitK`；实例参数依此版声明顺序为 `ReductionKernel`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_testbed.h#L93)

<a id="contract-8ea72cd9ab04698"></a> `TestbedConv2d`。模板 `ReductionDevice` 选择 `ReduceSplitK`；实例参数依此版声明顺序为 `ReductionKernel`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_testbed.h#L93)

<a id="contract-18d46f0bde8a53f"></a> `TestbedConv3d`。模板 `ReductionDevice` 选择 `ReduceSplitK`；实例参数依此版声明顺序为 `ReductionKernel`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_testbed.h#L93)

<a id="contract-3cf856a18c1cbd7"></a> `TestbedConv3d`。模板 `ReductionDevice` 选择 `ReduceSplitK`；实例参数依此版声明顺序为 `ReductionKernel`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv3d_testbed.h#L93)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
