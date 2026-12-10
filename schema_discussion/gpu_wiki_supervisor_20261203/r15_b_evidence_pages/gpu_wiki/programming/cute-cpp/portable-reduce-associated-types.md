# PORTABLE reduce · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-15096404b7f3b7"></a> **`::TEST`**。

<a id="type-15096404b7f3b7-4709af"></a> 元素或操作数表示 `ElementSource` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L178)

<a id="type-15096404b7f3b7-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L180)

<a id="type-15096404b7f3b7-6a727c"></a> 元素或操作数表示 `ElementSource` 在此特化采用 `complex<float>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L272)

<a id="type-15096404b7f3b7-2c20d4"></a> 元素或操作数表示 `ElementSource` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L298)

<a id="type-15096404b7f3b7-286000"></a> 元素或操作数表示 `ElementSource` 在此特化采用 `int`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L348)

<a id="type-15096404b7f3b7-37e2c8"></a> 元素或操作数表示 `ElementSource` 在此特化采用 `unsigned`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L374)

<a id="type-2566b74d1fef8b"></a> **`::TEST`**。

<a id="type-2566b74d1fef8b-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L169)

<a id="type-2566b74d1fef8b-2c20d4"></a> 元素或操作数表示 `ElementSource` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L171)

<a id="type-2566b74d1fef8b-4709af"></a> 元素或操作数表示 `ElementSource` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L197)

<a id="type-2566b74d1fef8b-286000"></a> 元素或操作数表示 `ElementSource` 在此特化采用 `int`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L379)

<a id="type-bab8a3f409bc51"></a> **`::TEST`**。

<a id="type-bab8a3f409bc51-1e9963"></a> 元素或操作数表示 `ElementWorkspace` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L249)

<a id="type-bab8a3f409bc51-548296"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, ElementWorkspace, kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L262)

<a id="type-bab8a3f409bc51-25b9fe"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< Shape, OutputOp, ReductionOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L268)

<a id="type-76e6ff8a3f2851"></a> **`::TEST`**。

<a id="type-76e6ff8a3f2851-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/tensor_reduce.cu#L156)

<a id="type-fed0c231f4b2c6"></a> **`AgentReduceByKey`**。

<a id="type-fed0c231f4b2c6-5070e7"></a> tile 的表示 `ScanTileStateT` 在此特化采用 `ReduceByKeyScanTileState<AccumT, OffsetT>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_reduce_by_key.cuh#L167)

<a id="type-fed0c231f4b2c6-8a0bf3"></a> tile 的表示 `TilePrefixCallbackOpT` 在此特化采用 `TilePrefixCallbackOp<OffsetValuePairT, ReduceBySegmentOpT, ScanTileStateT, DelayConstructorT>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_reduce_by_key.cuh#L255)

<a id="type-7432aa2ddacd11"></a> **`BlockReduceRaking::namespace`**。

<a id="type-7432aa2ddacd11-3b63d1"></a> 坐标到存储偏移的映射 `BlockRakingLayout` 在此特化采用 `BlockRakingLayout<T, BLOCK_THREADS>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_raking.cuh#L66)

<a id="type-c4b62be5a12a86"></a> **`BlockReduceRakingCommutativeOnly::namespace`**。

<a id="type-c4b62be5a12a86-2709bd"></a> 坐标到存储偏移的映射 `BlockRakingLayout` 在此特化采用 `BlockRakingLayout<T, SHARING_THREADS>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_raking_commutative_only.cuh#L80)

<a id="type-1f398c06b817cf"></a> **`DispatchReduceByKey`**。

<a id="type-1f398c06b817cf-5070e7"></a> tile 的表示 `ScanTileStateT` 在此特化采用 `ReduceByKeyScanTileState<AccumT, OffsetT>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce_by_key.cuh#L305)

<a id="type-b5c2d3f90f1321"></a> **`DispatchStreamingReduceByKey::namespace detail::reduce`**。

<a id="type-b5c2d3f90f1321-927fd6"></a> tile 的表示 `ScanTileStateT` 在此特化采用 `ReduceByKeyScanTileState<AccumT, local_offset_t>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_streaming_reduce_by_key.cuh#L112)

<a id="type-0670dfca79cebb"></a> **`ReduceByKeyAgent`**。条件 `编译分支 _CCCL_CUDA_COMPILATION()`。

<a id="type-0670dfca79cebb-9f94a1"></a> tile 的表示 `ScanTileState` 在此特化采用 `cub::ReduceByKeyScanTileState<value_type, size_type>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reduce_by_key.h#L132)

<a id="type-c17d37fb05119a"></a> **`ReduceByKeyAgent::PtxPlan`**。条件 `编译分支 _CCCL_CUDA_COMPILATION()`。

<a id="type-c17d37fb05119a-a8cea5"></a> tile 的表示 `TilePrefixCallback` 在此特化采用 `cub::TilePrefixCallbackOp<size_value_pair_t, ReduceBySegmentOp, ScanTileState>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reduce_by_key.h#L148)

<a id="type-778462393f153a"></a> **`ReduceSplitK`**。

<a id="type-778462393f153a-57a433"></a> 元素或操作数表示 `ElementWorkspace` 随 `ReductionOp` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/kernel/reduce_split_k.h#L70)

<a id="type-778462393f153a-9075a3"></a> 张量引用将元素 `ElementWorkspace` 与实际布局 行主序 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/kernel/reduce_split_k.h#L74)

<a id="type-778462393f153a-8655f3"></a> 张量引用将元素 `ElementOutput` 与实际布局 行主序 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/kernel/reduce_split_k.h#L75)

<a id="type-778462393f153a-87ae4f"></a> 坐标步长 `StrideIndex` 随 `WorkspaceTensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/kernel/reduce_split_k.h#L76)

<a id="type-778462393f153a-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/kernel/reduce_split_k.h#L79)

<a id="type-2144167c0bdb6d"></a> **`ReduceSplitKTestbed`**。

<a id="type-2144167c0bdb6d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L74)

<a id="type-f17f12c028100f"></a> **`TensorReduction`**。

<a id="type-f17f12c028100f-28ecc9"></a> 坐标步长 `ReductionDeviceStridedOperator` 在此特化采用 `TensorReductionAffineStrided< 4, 3, ElementOutput, ElementSource, ReductionOp, kVectorLength, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/device/tensor_reduce.h#L76)

<a id="type-f17f12c028100f-36475d"></a> 运算类型 `ReductionDeviceContiguousOperator` 在此特化采用 `TensorReductionAffineContiguous< 4, 3, ElementOutput, ElementSource, ReductionOp, kVectorLength, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/device/tensor_reduce.h#L80)

<a id="type-15cdbfbaf68989"></a> **`TensorReductionAffineContiguous::reduce`**。

<a id="type-15cdbfbaf68989-89e739"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `kernel::TensorReductionAffineContiguous< kRank, kReducedRank, ElementOutput, ElementSource, ReductionOp, kVectorLength, ElementCompute, kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/device/tensor_reduce_affine_contiguous.h#L287)

<a id="type-15cdbfbaf68989-969ca6"></a> 最终 kernel 类型 `FinalReductionKernel` 在此特化采用 `kernel::TensorReductionAffineContiguousFinal< kRank, kReducedRank, ElementOutput, ElementSource, ReductionOp, kVectorLength, ElementCompute, kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/device/tensor_reduce_affine_contiguous.h#L297)

<a id="type-09fde9039bd7f5"></a> **`TensorReductionAffineStrided::reduce`**。

<a id="type-09fde9039bd7f5-956716"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `kernel::TensorReductionAffineStrided< kRank, kReducedRank, ElementOutput, ElementSource, ReductionOp, kVectorLength, ElementCompute, kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/device/tensor_reduce_affine_strided.h#L266)

<a id="type-09fde9039bd7f5-d63869"></a> 最终 kernel 类型 `FinalReductionKernel` 在此特化采用 `kernel::TensorReductionAffineStridedFinal< kRank, kReducedRank, ElementOutput, ElementSource, ReductionOp, kVectorLength, ElementCompute, kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/device/tensor_reduce_affine_strided.h#L276)

<a id="type-8aa0bea1ccd997"></a> **`TestReduceByKey::operator()`**。

<a id="type-8aa0bea1ccd997-2af661"></a> 访问器类型与遍历方向 `DeviceKeyIterator` 在此特化采用 `typename thrust::device_vector<K>::iterator`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L127)

<a id="type-8aa0bea1ccd997-f42255"></a> 访问器类型与遍历方向 `DeviceValIterator` 在此特化采用 `typename thrust::device_vector<V>::iterator`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L128)

<a id="type-8aa0bea1ccd997-6bb821"></a> 访问器类型与遍历方向 `DeviceIteratorPair` 在此特化采用 `typename cuda::std::pair<DeviceKeyIterator, DeviceValIterator>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L131)

<a id="type-64563ca8c06043"></a> **`dispatch_t::Invoke`**。

<a id="type-64563ca8c06043-9802c3"></a> 策略类型 `SingleTilePolicyT` 随 `ActivePolicyT` 的关联类型 `SingleTilePolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce_deterministic.cuh#L374)

<a id="type-5d7aa1005ebc1e"></a> **`hub_t::Policy`**。

<a id="type-5d7aa1005ebc1e-67f91f"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `ReducePolicy`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_deterministic.cu#L51)

<a id="type-b9402a67cfd768"></a> **`hub_t::Policy`**。

<a id="type-b9402a67cfd768-67f91f"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `ReducePolicy`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_nondeterministic.cu#L58)

<a id="type-89dcf4e1689ae2"></a> **`my_policy_hub::MaxPolicy`**。

<a id="type-89dcf4e1689ae2-67f91f"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `ReducePolicy`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_custom_policy_hub.cu#L27)

<a id="type-81d63ab8752dff"></a> **`policy_hub::Policy1000::namespace`**。

<a id="type-81d63ab8752dff-67f91f"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `ReducePolicy`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L330)

<a id="type-b9ffb87b921079"></a> **`policy_hub::Policy500::namespace`**。

<a id="type-b9ffb87b921079-67f91f"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `ReducePolicy`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L267)

<a id="type-9568cdb3f8d670"></a> **`policy_hub::Policy600::namespace`**。

<a id="type-9568cdb3f8d670-67f91f"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `ReducePolicy`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L295)

<a id="type-98f03021c897c7"></a> **`policy_hub::Policy860::namespace`**。

<a id="type-98f03021c897c7-67f91f"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `ReducePolicy`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L525)

<a id="type-e1fed54993f5a7"></a> **`policy_hub::Policy900::namespace`**。

<a id="type-e1fed54993f5a7-67f91f"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `ReducePolicy`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L545)

<a id="type-74c53ad0792efe"></a> **`policy_hub_t::Policy350`**。条件 `编译分支 !TUNE_BASE`。

<a id="type-74c53ad0792efe-67f91f"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `ReducePolicy`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/reduce/deterministic.cu#L37)

<a id="type-4791508fc1458e"></a> **`policy_hub_t::policy_t`**。

<a id="type-4791508fc1458e-67f91f"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `ReducePolicy`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/reduce/arg_extrema.cu#L36)

<a id="type-37685d2e17c850"></a> **`policy_hub_t::policy_t`**。

<a id="type-37685d2e17c850-67f91f"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `ReducePolicy`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_dispatcher.cu#L34)

<a id="type-86abfc91aa252f"></a> **`reduce_tuning::fn::Policy500`**。

<a id="type-86abfc91aa252f-67f91f"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `ReducePolicy`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_env.cu#L32)

[返回PORTABLE reduce 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
