# PORTABLE gemm · 构建器与关联类型（24）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-08e9df582b2f09"></a> **`StructuredSparseCompressorUtility::structure_sparse_zero_mask_fill`**。

<a id="type-08e9df582b2f09-60e993"></a> 元素或操作数表示 `ChunkElement` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementAMmaRaw>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L194)

<a id="type-dab3cc046a63ca"></a> **`StructuredSparseCompressorUtility::structure_sparse_zero_mask_fill`**。

<a id="type-dab3cc046a63ca-60e993"></a> 元素或操作数表示 `ChunkElement` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementAMmaRaw>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L194)

<a id="type-cba8a84226877a"></a> **`StructuredSparseCompressorUtility::structure_sparse_zero_mask_fill`**。

<a id="type-cba8a84226877a-60e993"></a> 元素或操作数表示 `ChunkElement` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementAMmaRaw>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L193)

<a id="type-6c424f7c9bed29"></a> **`Symm`**。

<a id="type-6c424f7c9bed29-fc9b56"></a> 元素或操作数表示 `ElementAKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), ElementB_, ElementA_>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/symm.h#L127)

<a id="type-6c424f7c9bed29-0e2de2"></a> 坐标到存储偏移的映射 `LayoutAKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), LayoutB_, LayoutA_>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/symm.h#L128)

<a id="type-6c424f7c9bed29-942c35"></a> 元素或操作数表示 `ElementBKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), ElementA_, ElementB_>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/symm.h#L131)

<a id="type-6c424f7c9bed29-2d7ebc"></a> 坐标到存储偏移的映射 `LayoutBKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), LayoutA_, LayoutB_>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/symm.h#L132)

<a id="type-895da367483b95"></a> **`Symm`**。

<a id="type-895da367483b95-fc9b56"></a> 元素或操作数表示 `ElementAKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), ElementB_, ElementA_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/symm.h#L127)

<a id="type-895da367483b95-0e2de2"></a> 坐标到存储偏移的映射 `LayoutAKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), LayoutB_, LayoutA_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/symm.h#L128)

<a id="type-895da367483b95-942c35"></a> 元素或操作数表示 `ElementBKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), ElementA_, ElementB_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/symm.h#L131)

<a id="type-895da367483b95-2d7ebc"></a> 坐标到存储偏移的映射 `LayoutBKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), LayoutA_, LayoutB_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/symm.h#L132)

<a id="type-dd59f80341395a"></a> **`Symm`**。

<a id="type-dd59f80341395a-fc9b56"></a> 元素或操作数表示 `ElementAKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), ElementB_, ElementA_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/symm.h#L127)

<a id="type-dd59f80341395a-0e2de2"></a> 坐标到存储偏移的映射 `LayoutAKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), LayoutB_, LayoutA_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/symm.h#L128)

<a id="type-dd59f80341395a-942c35"></a> 元素或操作数表示 `ElementBKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), ElementA_, ElementB_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/symm.h#L131)

<a id="type-dd59f80341395a-2d7ebc"></a> 坐标到存储偏移的映射 `LayoutBKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), LayoutA_, LayoutB_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/symm.h#L132)

<a id="type-14d8ee58b202c6"></a> **`Symm`**。

<a id="type-14d8ee58b202c6-fc9b56"></a> 元素或操作数表示 `ElementAKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), ElementB_, ElementA_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/symm.h#L127)

<a id="type-14d8ee58b202c6-0e2de2"></a> 坐标到存储偏移的映射 `LayoutAKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), LayoutB_, LayoutA_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/symm.h#L128)

<a id="type-14d8ee58b202c6-942c35"></a> 元素或操作数表示 `ElementBKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), ElementA_, ElementB_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/symm.h#L131)

<a id="type-14d8ee58b202c6-2d7ebc"></a> 坐标到存储偏移的映射 `LayoutBKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), LayoutA_, LayoutB_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/symm.h#L132)

<a id="type-157290d4b12d2c"></a> **`SymmUniversal`**。

<a id="type-157290d4b12d2c-227096"></a> 坐标到存储偏移的映射 `LayoutBT` 随 `Mma1::IteratorB` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/symm_universal.h#L76)

<a id="type-157290d4b12d2c-348811"></a> 坐标到存储偏移的映射 `LayoutAT` 随 `Mma2::IteratorB` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/symm_universal.h#L82)

<a id="type-dfd4a0bf120405"></a> **`SymmUniversal`**。

<a id="type-dfd4a0bf120405-227096"></a> 坐标到存储偏移的映射 `LayoutBT` 随 `Mma1::IteratorB` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/symm_universal.h#L76)

<a id="type-dfd4a0bf120405-348811"></a> 坐标到存储偏移的映射 `LayoutAT` 随 `Mma2::IteratorB` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/symm_universal.h#L82)

<a id="type-29a7ca322c763f"></a> **`SymmUniversal`**。

<a id="type-29a7ca322c763f-227096"></a> 坐标到存储偏移的映射 `LayoutBT` 随 `Mma1::IteratorB` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/symm_universal.h#L76)

<a id="type-29a7ca322c763f-348811"></a> 坐标到存储偏移的映射 `LayoutAT` 随 `Mma2::IteratorB` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/symm_universal.h#L82)

<a id="type-eae4e44e423aa8"></a> **`SyncManager`**。

<a id="type-eae4e44e423aa8-d56e8b"></a> 同步对象 `BarrierSync` 在此特化采用 `GenericBarrier<Synchronizer>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/barrier.h#L339)

<a id="type-dbc14201a39bdd"></a> **`SyncManager`**。

<a id="type-dbc14201a39bdd-d56e8b"></a> 同步对象 `BarrierSync` 在此特化采用 `GenericBarrier<Synchronizer>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/barrier.h#L337)

<a id="type-29cc3bfd4377fc"></a> **`TV_Tiler`**。

<a id="type-29cc3bfd4377fc-9c7a4c"></a> 坐标到存储偏移的映射 `TiledLayout_TV` 在此特化采用 `Layout_TV_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/partitioner.hpp#L54)

<a id="type-6baff0c7744695"></a> **`TV_Tiler`**。

<a id="type-6baff0c7744695-9c7a4c"></a> 坐标到存储偏移的映射 `TiledLayout_TV` 在此特化采用 `Layout_TV_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/partitioner.hpp#L55)

<a id="type-f12655d9a010b0"></a> **`TagToStrideC`**。

<a id="type-f12655d9a010b0-752277"></a> 坐标步长 `TagToStrideA_t` 在此特化采用 `typename TagToStrideA<LayoutTag>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/layout.hpp#L185)

<a id="type-f12655d9a010b0-7e51d1"></a> 坐标步长 `TagToStrideB_t` 在此特化采用 `typename TagToStrideB<LayoutTag>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/layout.hpp#L188)

<a id="type-f12655d9a010b0-ea813d"></a> 坐标步长 `TagToStrideC_t` 在此特化采用 `typename TagToStrideC<LayoutTag>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/layout.hpp#L191)

<a id="type-9db9206efc14c6"></a> **`TagToStrideC`**。

<a id="type-9db9206efc14c6-752277"></a> 坐标步长 `TagToStrideA_t` 在此特化采用 `typename TagToStrideA<LayoutTag>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/detail/layout.hpp#L123)

<a id="type-9db9206efc14c6-7e51d1"></a> 坐标步长 `TagToStrideB_t` 在此特化采用 `typename TagToStrideB<LayoutTag>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/detail/layout.hpp#L126)

<a id="type-9db9206efc14c6-ea813d"></a> 坐标步长 `TagToStrideC_t` 在此特化采用 `typename TagToStrideC<LayoutTag>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/detail/layout.hpp#L129)

<a id="type-a3d91026fab0eb"></a> **`TagToStrideC`**。

<a id="type-a3d91026fab0eb-752277"></a> 坐标步长 `TagToStrideA_t` 在此特化采用 `typename TagToStrideA<LayoutTag>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/layout.hpp#L185)

<a id="type-a3d91026fab0eb-7e51d1"></a> 坐标步长 `TagToStrideB_t` 在此特化采用 `typename TagToStrideB<LayoutTag>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/layout.hpp#L188)

<a id="type-a3d91026fab0eb-ea813d"></a> 坐标步长 `TagToStrideC_t` 在此特化采用 `typename TagToStrideC<LayoutTag>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/layout.hpp#L191)

<a id="type-1cf5a24234c4e8"></a> **`TensorCWHDN`**。

<a id="type-1cf5a24234c4e8-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/39_gemm_permute/layouts.h#L406)

<a id="type-4d718ebbbb6f87"></a> **`TensorCWHDN`**。

<a id="type-4d718ebbbb6f87-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/layouts.h#L406)

<a id="type-db7ad6903353ba"></a> **`TensorCWHDN`**。

<a id="type-db7ad6903353ba-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/layouts.h#L406)

<a id="type-3aeff82ad6f334"></a> **`TensorCWHN`**。

<a id="type-3aeff82ad6f334-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/39_gemm_permute/layouts.h#L67)

<a id="type-4ec19964a52ce0"></a> **`TensorCWHN`**。

<a id="type-4ec19964a52ce0-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/layouts.h#L67)

<a id="type-ce398c8c38e4fa"></a> **`TensorCWHN`**。

<a id="type-ce398c8c38e4fa-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/layouts.h#L67)

<a id="type-e9914f6b64d0fc"></a> **`TensorClearPartialFunc`**。

<a id="type-e9914f6b64d0fc-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1242)

<a id="type-3bd3ddcb120f25"></a> **`TensorCopyDiagonalInFunc`**。

<a id="type-3bd3ddcb120f25-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1869)

<a id="type-e269cc133fba6a"></a> **`TensorCopyDiagonalOutFunc`**。

<a id="type-e269cc133fba6a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1976)

<a id="type-5574f5011edf7f"></a> **`TensorCopyIf`**。

<a id="type-5574f5011edf7f-fda19e"></a> 张量引用将元素 `DstElement` 与实际布局 `DstLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_copy.h#L76)

<a id="type-5574f5011edf7f-74c41c"></a> 张量引用将元素 `SrcElement` 与实际布局 `SrcLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_copy.h#L77)

<a id="type-05ee9b231d2f60"></a> **`TensorCxRSKx`**。

<a id="type-05ee9b231d2f60-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor.h#L432)

<a id="type-48566998220c7f"></a> **`TensorCxRSKx`**。

<a id="type-48566998220c7f-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor.h#L423)

<a id="type-be02c6a646fa43"></a> **`TensorCxRSKx`**。

<a id="type-be02c6a646fa43-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/layout/tensor.h#L433)

<a id="type-4cae4ff7cbe32f"></a> **`TensorEpilogueForEachFunc`**。

<a id="type-4cae4ff7cbe32f-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm_run.h#L68)

<a id="type-b8a82461382ad7"></a> **`TensorEpilogueForEachFunc`**。

<a id="type-b8a82461382ad7-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/dual_gemm_run.h#L68)

<a id="type-9eb043807e4e8d"></a> **`TensorFillDiagonalFunc`**。

<a id="type-9eb043807e4e8d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L1136)

<a id="type-9a768d34a2fda4"></a> **`TensorFillDiagonalFunc`**。

<a id="type-9a768d34a2fda4-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1048)

<a id="type-8f739087224f41"></a> **`TensorFillFunc`**。

<a id="type-8f739087224f41-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L74)

<a id="type-4d489c8c9a27bf"></a> **`TensorFillGaussianFunc`**。

<a id="type-4d489c8c9a27bf-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L400)

<a id="type-d355799cb92743"></a> **`TensorFillLinearFunc`**。

<a id="type-d355799cb92743-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L1309)

<a id="type-30671bb4d652aa"></a> **`TensorFillLinearFunc`**。

<a id="type-30671bb4d652aa-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1640)

<a id="type-478369777093f0"></a> **`TensorFillPadDiagonalRandomUniformFunc`**。

<a id="type-478369777093f0-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L909)

<a id="type-74916918f3a1b0"></a> **`TensorFillPartialFunc`**。

<a id="type-74916918f3a1b0-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1127)

<a id="type-d5d16f33ea66b1"></a> **`TensorFillRandomGaussianFunc`**。

<a id="type-d5d16f33ea66b1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L313)

<a id="type-6cb56f18092eef"></a> **`TensorFillRandomSparseMetaFunc`**。

<a id="type-6cb56f18092eef-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L1571)

<a id="type-6b9ed13addf397"></a> **`TensorFillRandomSparseMetaFunc`**。

<a id="type-6b9ed13addf397-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L928)

<a id="type-c97e15a86653f9"></a> **`TensorFillRandomUniformFunc`**。

<a id="type-c97e15a86653f9-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L829)

<a id="type-7399c8dfccaefe"></a> **`TensorFillRandomUniformFunc`**。

<a id="type-7399c8dfccaefe-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L704)

<a id="type-feca59b26e9b89"></a> **`TensorFillSymmetricGaussianFunc`**。

<a id="type-feca59b26e9b89-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L434)

<a id="type-012cbc0a87e218"></a> **`TensorFillSymmetricRandomUniformFunc`**。

<a id="type-012cbc0a87e218-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L864)

<a id="type-20179e89fcd30d"></a> **`TensorNCHW`**。

<a id="type-20179e89fcd30d-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor.h#L238)

<a id="type-e7ddd2b39d2437"></a> **`TensorNCHW`**。

<a id="type-e7ddd2b39d2437-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor.h#L229)

<a id="type-b996a537d6cb0e"></a> **`TensorNCHW`**。

<a id="type-b996a537d6cb0e-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/layout/tensor.h#L239)

<a id="type-df616a95a88d28"></a> **`TensorNCWH`**。

<a id="type-df616a95a88d28-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/39_gemm_permute/layouts.h#L293)

<a id="type-767679a141516b"></a> **`TensorNCWH`**。

<a id="type-767679a141516b-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/layouts.h#L293)

<a id="type-c5d6b2cec9a549"></a> **`TensorNCWH`**。

<a id="type-c5d6b2cec9a549-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/layouts.h#L293)

<a id="type-88de36f91a6e80"></a> **`TensorNCxHWx`**。

<a id="type-88de36f91a6e80-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor.h#L323)

<a id="type-7ed9670ccbd5bc"></a> **`TensorNCxHWx`**。

<a id="type-7ed9670ccbd5bc-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor.h#L314)

<a id="type-e72338b446ce27"></a> **`TensorNCxHWx`**。

<a id="type-e72338b446ce27-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/layout/tensor.h#L324)

<a id="type-2d77107052bf6b"></a> **`TensorNDHWC`**。

<a id="type-2d77107052bf6b-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor.h#L545)

<a id="type-35dab7ac5578fa"></a> **`TensorNDHWC`**。

<a id="type-35dab7ac5578fa-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor.h#L536)

<a id="type-df442342135075"></a> **`TensorNDHWC`**。

<a id="type-df442342135075-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/layout/tensor.h#L546)

<a id="type-581168dfa37c7c"></a> **`TensorNHCW`**。

<a id="type-581168dfa37c7c-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/39_gemm_permute/layouts.h#L180)

<a id="type-e1c0f9c4f976b9"></a> **`TensorNHCW`**。

<a id="type-e1c0f9c4f976b9-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/layouts.h#L180)

<a id="type-14d0d57a83d6ff"></a> **`TensorNHCW`**。

<a id="type-14d0d57a83d6ff-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/layouts.h#L180)

<a id="type-50888eb3d66f83"></a> **`TensorNHWC`**。

<a id="type-50888eb3d66f83-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor.h#L91)

<a id="type-02c7409884d569"></a> **`TensorNHWC`**。

<a id="type-02c7409884d569-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor.h#L82)

<a id="type-bc24cce9473cb4"></a> **`TensorNHWC`**。

<a id="type-bc24cce9473cb4-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/layout/tensor.h#L92)

<a id="type-c8c496442d4179"></a> **`TensorReLuFunc`**。

<a id="type-c8c496442d4179-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_relu.h#L63)

<a id="type-ecc34433bf14d1"></a> **`TensorReduction`**。

<a id="type-ecc34433bf14d1-28ecc9"></a> 坐标步长 `ReductionDeviceStridedOperator` 在此特化采用 `TensorReductionAffineStrided< 4, 3, ElementOutput, ElementSource, ReductionOp, kVectorLength, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/device/tensor_reduce.h#L76)

<a id="type-ecc34433bf14d1-36475d"></a> 运算类型 `ReductionDeviceContiguousOperator` 在此特化采用 `TensorReductionAffineContiguous< 4, 3, ElementOutput, ElementSource, ReductionOp, kVectorLength, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/device/tensor_reduce.h#L80)

<a id="type-bd271633e5b962"></a> **`TensorReduction`**。

<a id="type-bd271633e5b962-28ecc9"></a> 坐标步长 `ReductionDeviceStridedOperator` 在此特化采用 `TensorReductionAffineStrided< 4, 3, ElementOutput, ElementSource, ReductionOp, kVectorLength, ElementCompute >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/device/tensor_reduce.h#L76)

<a id="type-bd271633e5b962-36475d"></a> 运算类型 `ReductionDeviceContiguousOperator` 在此特化采用 `TensorReductionAffineContiguous< 4, 3, ElementOutput, ElementSource, ReductionOp, kVectorLength, ElementCompute >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/device/tensor_reduce.h#L80)

<a id="type-ad0984c72a263a"></a> **`TensorReductionAffineContiguous::reduce`**。

<a id="type-ad0984c72a263a-89e739"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `kernel::TensorReductionAffineContiguous< kRank, kReducedRank, ElementOutput, ElementSource, ReductionOp, kVectorLength, ElementCompute, kThreads>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/device/tensor_reduce_affine_contiguous.h#L287)

<a id="type-ad0984c72a263a-969ca6"></a> 最终 kernel 类型 `FinalReductionKernel` 在此特化采用 `kernel::TensorReductionAffineContiguousFinal< kRank, kReducedRank, ElementOutput, ElementSource, ReductionOp, kVectorLength, ElementCompute, kThreads>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/device/tensor_reduce_affine_contiguous.h#L297)

<a id="type-7e9bbdf0f4730c"></a> **`TensorReductionAffineContiguous::reduce`**。

<a id="type-7e9bbdf0f4730c-89e739"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `kernel::TensorReductionAffineContiguous< kRank, kReducedRank, ElementOutput, ElementSource, ReductionOp, kVectorLength, ElementCompute, kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/device/tensor_reduce_affine_contiguous.h#L287)

<a id="type-7e9bbdf0f4730c-969ca6"></a> 最终 kernel 类型 `FinalReductionKernel` 在此特化采用 `kernel::TensorReductionAffineContiguousFinal< kRank, kReducedRank, ElementOutput, ElementSource, ReductionOp, kVectorLength, ElementCompute, kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/device/tensor_reduce_affine_contiguous.h#L297)

<a id="type-d5853cc02b0c66"></a> **`TensorReductionAffineStrided::reduce`**。

<a id="type-d5853cc02b0c66-956716"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `kernel::TensorReductionAffineStrided< kRank, kReducedRank, ElementOutput, ElementSource, ReductionOp, kVectorLength, ElementCompute, kThreads>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/device/tensor_reduce_affine_strided.h#L266)

<a id="type-d5853cc02b0c66-d63869"></a> 最终 kernel 类型 `FinalReductionKernel` 在此特化采用 `kernel::TensorReductionAffineStridedFinal< kRank, kReducedRank, ElementOutput, ElementSource, ReductionOp, kVectorLength, ElementCompute, kThreads>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/device/tensor_reduce_affine_strided.h#L276)

<a id="type-5a5551d1c7fe80"></a> **`TensorReductionAffineStrided::reduce`**。

<a id="type-5a5551d1c7fe80-956716"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `kernel::TensorReductionAffineStrided< kRank, kReducedRank, ElementOutput, ElementSource, ReductionOp, kVectorLength, ElementCompute, kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/device/tensor_reduce_affine_strided.h#L266)

<a id="type-5a5551d1c7fe80-d63869"></a> 最终 kernel 类型 `FinalReductionKernel` 在此特化采用 `kernel::TensorReductionAffineStridedFinal< kRank, kReducedRank, ElementOutput, ElementSource, ReductionOp, kVectorLength, ElementCompute, kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/device/tensor_reduce_affine_strided.h#L276)

<a id="type-b082fb785b8c9b"></a> **`TensorRef`**。

<a id="type-b082fb785b8c9b-567cbd"></a> 张量引用将元素 `platform::remove_const<Element>::type const` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_ref.h#L183)

<a id="type-b082fb785b8c9b-8a4292"></a> 张量引用将元素 `platform::remove_const<Element>::type` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_ref.h#L188)

<a id="type-03611e850b6608"></a> **`TensorRef`**。

<a id="type-03611e850b6608-567cbd"></a> 张量引用将元素 `platform::remove_const<Element>::type const` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_ref.h#L183)

<a id="type-03611e850b6608-8a4292"></a> 张量引用将元素 `platform::remove_const<Element>::type` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_ref.h#L188)

<a id="type-ac7484987795d4"></a> **`TensorRefPlanarComplex::CUTLASS_HOST_DEVICE cutlass::TensorRef<Element, Layout> ref_imag`**。

<a id="type-ac7484987795d4-6904f9"></a> 元素或操作数表示 `ComplexElement` 在此特化采用 `complex<Element>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_ref_planar_complex.h#L108)

<a id="type-ac7484987795d4-a16739"></a> 所引用的元素和地址布局 `ConstTensorRef` 在此特化采用 `TensorRefPlanarComplex< typename platform::remove_const<Element>::type const, Layout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_ref_planar_complex.h#L135)

<a id="type-ac7484987795d4-8e478f"></a> 所引用的元素和地址布局 `NonConstTensorRef` 在此特化采用 `TensorRefPlanarComplex< typename platform::remove_const<Element>::type, Layout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_ref_planar_complex.h#L140)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
