# SM100 epilogue · 构建器与关联类型（2）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-262b715c40bc7d"></a> **`CollectiveEpilogue`**。

<a id="type-262b715c40bc7d-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L121)

<a id="type-262b715c40bc7d-143183"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>,ElementD,ElementC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L130)

<a id="type-262b715c40bc7d-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L132)

<a id="type-262b715c40bc7d-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L133)

<a id="type-262b715c40bc7d-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L140)

<a id="type-262b715c40bc7d-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L476)

<a id="type-3db79e4eefdc38"></a> **`CollectiveEpilogue`**。

<a id="type-3db79e4eefdc38-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L119)

<a id="type-3db79e4eefdc38-143183"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>,ElementD,ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L128)

<a id="type-3db79e4eefdc38-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L130)

<a id="type-3db79e4eefdc38-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L131)

<a id="type-3db79e4eefdc38-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L137)

<a id="type-3db79e4eefdc38-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L455)

<a id="type-3ed05b09efbf97"></a> **`CollectiveEpilogue`**。

<a id="type-3ed05b09efbf97-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L92)

<a id="type-3ed05b09efbf97-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L96)

<a id="type-3ed05b09efbf97-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L99)

<a id="type-3ed05b09efbf97-143183"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>,ElementD,ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L104)

<a id="type-3ed05b09efbf97-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L106)

<a id="type-3ed05b09efbf97-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L107)

<a id="type-3ed05b09efbf97-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L112)

<a id="type-3ed05b09efbf97-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L520)

<a id="type-f271ee4604673a"></a> **`CollectiveEpilogue`**。

<a id="type-f271ee4604673a-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L91)

<a id="type-f271ee4604673a-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L95)

<a id="type-f271ee4604673a-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L98)

<a id="type-f271ee4604673a-143183"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>,ElementD,ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L103)

<a id="type-f271ee4604673a-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L105)

<a id="type-f271ee4604673a-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L106)

<a id="type-f271ee4604673a-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L111)

<a id="type-f271ee4604673a-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L484)

<a id="type-edb9805cd43939"></a> **`CollectiveEpilogue`**。

<a id="type-edb9805cd43939-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_nosmem.hpp#L88)

<a id="type-edb9805cd43939-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_nosmem.hpp#L91)

<a id="type-edb9805cd43939-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_nosmem.hpp#L94)

<a id="type-edb9805cd43939-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_nosmem.hpp#L95)

<a id="type-e0dfaa430ccc3f"></a> **`CollectiveEpilogue`**。

<a id="type-e0dfaa430ccc3f-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L91)

<a id="type-e0dfaa430ccc3f-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L95)

<a id="type-e0dfaa430ccc3f-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L98)

<a id="type-e0dfaa430ccc3f-143183"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>,ElementD,ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L103)

<a id="type-e0dfaa430ccc3f-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L105)

<a id="type-e0dfaa430ccc3f-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L106)

<a id="type-e0dfaa430ccc3f-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L111)

<a id="type-e0dfaa430ccc3f-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L515)

<a id="type-d1b1397fb38ee0"></a> **`CollectiveEpilogue`**。

<a id="type-d1b1397fb38ee0-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L119)

<a id="type-d1b1397fb38ee0-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L120)

<a id="type-d1b1397fb38ee0-b1bcf4"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<ElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L128)

<a id="type-d1b1397fb38ee0-3f02e4"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<conditional_t<is_void_v<ElementC>,ElementD,ElementC>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L129)

<a id="type-c86575637f498c"></a> **`CollectiveEpilogue`**。

<a id="type-c86575637f498c-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L91)

<a id="type-c86575637f498c-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L95)

<a id="type-c86575637f498c-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L98)

<a id="type-c86575637f498c-143183"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>,ElementD,ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L103)

<a id="type-c86575637f498c-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L105)

<a id="type-c86575637f498c-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L106)

<a id="type-c86575637f498c-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L111)

<a id="type-c86575637f498c-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L515)

<a id="type-73400445b522ef"></a> **`SharedStorage`**。

<a id="type-73400445b522ef-90fcac"></a> 张量存储类型 `TensorStorage` 在此特化采用 `conditional_t<not is_source_supported or ReuseSmemC, TensorStorageWithoutC, TensorStorageWithC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L192)

<a id="type-ad8ebfec34dd26"></a> **`SharedStorage`**。

<a id="type-ad8ebfec34dd26-90fcac"></a> 张量存储类型 `TensorStorage` 在此特化采用 `conditional_t<not is_source_supported or ReuseSmemC, TensorStorageWithoutC, TensorStorageWithC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L190)

<a id="type-661e9468abeef4"></a> **`SharedStorage`**。

<a id="type-661e9468abeef4-90fcac"></a> 张量存储类型 `TensorStorage` 在此特化采用 `conditional_t<not is_source_supported or ReuseSmemC, TensorStorageWithoutC, TensorStorageWithC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L183)

<a id="type-0a4f6e4f6aad14"></a> **`Sm100AuxLoadDescriptor`**。

<a id="type-0a4f6e4f6aad14-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1361)

<a id="type-0a4f6e4f6aad14-8fd988"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype(detail::sm100_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, EpilogueTile>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1363)

<a id="type-4821dc1de6c7f0"></a> **`Sm100AuxLoadDescriptor`**。

<a id="type-4821dc1de6c7f0-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1360)

<a id="type-4821dc1de6c7f0-8fd988"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype(detail::sm100_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, EpilogueTile>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1362)

<a id="type-d9f36dcf7c8b9a"></a> **`Sm100AuxLoadDescriptor`**。

<a id="type-d9f36dcf7c8b9a-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1361)

<a id="type-d9f36dcf7c8b9a-8fd988"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype(detail::sm100_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, EpilogueTile>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1363)

<a id="type-66ad4d1921543a"></a> **`Sm100AuxLoadDescriptor`**。

<a id="type-66ad4d1921543a-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1409)

<a id="type-66ad4d1921543a-8fd988"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype(detail::sm100_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, EpilogueTile>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1411)

<a id="type-6cbbb728aa8796"></a> **`Sm100AuxLoadDescriptor`**。

<a id="type-6cbbb728aa8796-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1388)

<a id="type-6cbbb728aa8796-8fd988"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype(detail::sm100_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, EpilogueTile>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1390)

<a id="type-25c919c2fca662"></a> **`Sm100AuxStoreDescriptor`**。

<a id="type-25c919c2fca662-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1380)

<a id="type-25c919c2fca662-8fd988"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype(detail::sm100_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, EpilogueTile>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1382)

<a id="type-985cfd58e526c6"></a> **`Sm100AuxStoreDescriptor`**。

<a id="type-985cfd58e526c6-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1379)

<a id="type-985cfd58e526c6-8fd988"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype(detail::sm100_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, EpilogueTile>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1381)

<a id="type-2db1b37d404b0d"></a> **`Sm100AuxStoreDescriptor`**。

<a id="type-2db1b37d404b0d-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1380)

<a id="type-2db1b37d404b0d-8fd988"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype(detail::sm100_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, EpilogueTile>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1382)

<a id="type-87ac5712c73113"></a> **`Sm100AuxStoreDescriptor`**。

<a id="type-87ac5712c73113-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1428)

<a id="type-87ac5712c73113-8fd988"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype(detail::sm100_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, EpilogueTile>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1430)

<a id="type-1bad926636e39a"></a> **`Sm100AuxStoreDescriptor`**。

<a id="type-1bad926636e39a-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1407)

<a id="type-1bad926636e39a-8fd988"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype(detail::sm100_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, EpilogueTile>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1409)

<a id="type-ad8934ee163bf8"></a> **`Sm100BatchNormApply`**。

<a id="type-ad8934ee163bf8-030ae2"></a> 共享内存映射 `SmemLayout` 在此特化采用 `decltype(make_layout(make_shape(size<0>(CtaTileShapeMNK{}), size<1>(CtaTileShapeMNK{}), Stages), make_stride(_0{},_1{},size<1>(CtaTileShapeMNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L98)

<a id="type-ad8934ee163bf8-5604c2"></a> 元素或操作数表示 `ElementCol` 在此特化采用 `conditional_t<(sizeof(ElementCompute) > sizeof(ElementScalar)), ElementCompute, ElementScalar>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L101)

<a id="type-12aa6650d73437"></a> **`Sm100BatchNormApply`**。

<a id="type-12aa6650d73437-030ae2"></a> 共享内存映射 `SmemLayout` 在此特化采用 `decltype(make_layout(make_shape(size<0>(CtaTileShapeMNK{}), size<1>(CtaTileShapeMNK{}), Stages), make_stride(_0{},_1{},size<1>(CtaTileShapeMNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L98)

<a id="type-12aa6650d73437-5604c2"></a> 元素或操作数表示 `ElementCol` 在此特化采用 `conditional_t<(sizeof(ElementCompute) > sizeof(ElementScalar)), ElementCompute, ElementScalar>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L101)

<a id="type-b0e8bc7e7ab94b"></a> **`Sm100BlockScaleFactorColStore`**。

<a id="type-b0e8bc7e7ab94b-ca945a"></a> `NormalConstStrideMNL` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L355)

<a id="type-b0e8bc7e7ab94b-0b2e51"></a> 元素或操作数表示 `UnderlyingElementBlockScaleFactor` 在此特化采用 `remove_pointer_t<ElementBlockScaleFactor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L374)

<a id="type-28d462a5c74c5a"></a> **`Sm100BlockScaleFactorColStore`**。

<a id="type-28d462a5c74c5a-ca945a"></a> `NormalConstStrideMNL` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L355)

<a id="type-28d462a5c74c5a-0b2e51"></a> 元素或操作数表示 `UnderlyingElementBlockScaleFactor` 在此特化采用 `remove_pointer_t<ElementBlockScaleFactor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L374)

<a id="type-ae7e806875def7"></a> **`Sm100BlockScaleFactorColStore::get_consumer_store_callbacks`**。

<a id="type-ae7e806875def7-ed4ab4"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 在此特化采用 `detail::Sm1xxBlockScaledOutputConfig<SFVecSize, UMMA::Major::MN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L604)

<a id="type-1e56909d11271c"></a> **`Sm100BlockScaleFactorColStore::get_consumer_store_callbacks`**。

<a id="type-1e56909d11271c-ed4ab4"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 在此特化采用 `detail::Sm1xxBlockScaledOutputConfig<SFVecSize, UMMA::Major::MN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L604)

<a id="type-c826fc67f7a57e"></a> **`Sm100BlockScaleFactorRowStore`**。

<a id="type-c826fc67f7a57e-ca945a"></a> `NormalConstStrideMNL` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L116)

<a id="type-c826fc67f7a57e-0b2e51"></a> 元素或操作数表示 `UnderlyingElementBlockScaleFactor` 在此特化采用 `remove_pointer_t<ElementBlockScaleFactor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L127)

<a id="type-4f3d9ed55b439d"></a> **`Sm100BlockScaleFactorRowStore`**。

<a id="type-4f3d9ed55b439d-ca945a"></a> `NormalConstStrideMNL` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L117)

<a id="type-4f3d9ed55b439d-0b2e51"></a> 元素或操作数表示 `UnderlyingElementBlockScaleFactor` 在此特化采用 `remove_pointer_t<ElementBlockScaleFactor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L128)

<a id="type-600dd7ff27c600"></a> **`Sm100BlockScaleFactorRowStore`**。

<a id="type-600dd7ff27c600-ca945a"></a> `NormalConstStrideMNL` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L117)

<a id="type-600dd7ff27c600-0b2e51"></a> 元素或操作数表示 `UnderlyingElementBlockScaleFactor` 在此特化采用 `remove_pointer_t<ElementBlockScaleFactor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L128)

<a id="type-272998afe7353b"></a> **`Sm100BlockScaleFactorRowStore::get_consumer_store_callbacks`**。

<a id="type-272998afe7353b-61181b"></a> 缩放表示 `Sm100BlockScaledOutputConfig` 在此特化采用 `detail::Sm100BlockScaledOutputConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L284)

<a id="type-545281c1dcc534"></a> **`Sm100BlockScaleFactorRowStore::get_consumer_store_callbacks`**。

<a id="type-545281c1dcc534-3d7b04"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 在此特化采用 `detail::Sm1xxBlockScaledOutputConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L287)

<a id="type-959d39b7e85508"></a> **`Sm100BlockScaleFactorRowStore::get_consumer_store_callbacks`**。

<a id="type-959d39b7e85508-3d7b04"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 在此特化采用 `detail::Sm1xxBlockScaledOutputConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L287)

<a id="type-29031bc6b48366"></a> **`Sm100EpilogueDescriptor`**。

<a id="type-29031bc6b48366-121aa1"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(sm100_cta_tile_shape<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1325)

<a id="type-29031bc6b48366-ebd4bf"></a> tile 几何 `TileShape` 在此特化采用 `CtaTileShape_MNK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1326)

<a id="type-29031bc6b48366-41d734"></a> Tensor Memory 侧类型 `TmemWarpShape_MN` 在此特化采用 `decltype(detail::sm100_tmem_warps<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1328)

<a id="type-29031bc6b48366-c25ee7"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1335)

<a id="type-29031bc6b48366-c74737"></a> tile 几何 `EpilogueWarpTileShape_MN` 在此特化采用 `decltype(shape_div(EpilogueTileShape_MN{}, TmemWarpShape_MN{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1344)

<a id="type-6754f5f733e66e"></a> **`Sm100EpilogueDescriptor`**。

<a id="type-6754f5f733e66e-121aa1"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(sm100_cta_tile_shape<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1324)

<a id="type-6754f5f733e66e-ebd4bf"></a> tile 几何 `TileShape` 在此特化采用 `CtaTileShape_MNK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1325)

<a id="type-6754f5f733e66e-41d734"></a> Tensor Memory 侧类型 `TmemWarpShape_MN` 在此特化采用 `decltype(detail::sm100_tmem_warps<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1327)

<a id="type-6754f5f733e66e-c25ee7"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1334)

<a id="type-6754f5f733e66e-c74737"></a> tile 几何 `EpilogueWarpTileShape_MN` 在此特化采用 `decltype(shape_div(EpilogueTileShape_MN{}, TmemWarpShape_MN{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1343)

<a id="type-474be15d294a21"></a> **`Sm100EpilogueDescriptor`**。

<a id="type-474be15d294a21-121aa1"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(sm100_cta_tile_shape<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1325)

<a id="type-474be15d294a21-ebd4bf"></a> tile 几何 `TileShape` 在此特化采用 `CtaTileShape_MNK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1326)

<a id="type-474be15d294a21-41d734"></a> Tensor Memory 侧类型 `TmemWarpShape_MN` 在此特化采用 `decltype(detail::sm100_tmem_warps<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1328)

<a id="type-474be15d294a21-c25ee7"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1335)

<a id="type-474be15d294a21-c74737"></a> tile 几何 `EpilogueWarpTileShape_MN` 在此特化采用 `decltype(shape_div(EpilogueTileShape_MN{}, TmemWarpShape_MN{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1344)

<a id="type-3e6a7801eea8bd"></a> **`Sm100EpilogueDescriptor`**。

<a id="type-3e6a7801eea8bd-121aa1"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(sm100_cta_tile_shape<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1373)

<a id="type-3e6a7801eea8bd-ebd4bf"></a> tile 几何 `TileShape` 在此特化采用 `CtaTileShape_MNK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1374)

<a id="type-3e6a7801eea8bd-41d734"></a> Tensor Memory 侧类型 `TmemWarpShape_MN` 在此特化采用 `decltype(detail::sm100_tmem_warps<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1376)

<a id="type-3e6a7801eea8bd-c25ee7"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1383)

<a id="type-3e6a7801eea8bd-c74737"></a> tile 几何 `EpilogueWarpTileShape_MN` 在此特化采用 `decltype(shape_div(EpilogueTileShape_MN{}, TmemWarpShape_MN{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1392)

<a id="type-6f2b9e9af623e3"></a> **`Sm100EpilogueDescriptor`**。

<a id="type-6f2b9e9af623e3-121aa1"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(sm100_cta_tile_shape<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1352)

<a id="type-6f2b9e9af623e3-ebd4bf"></a> tile 几何 `TileShape` 在此特化采用 `CtaTileShape_MNK`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1353)

<a id="type-6f2b9e9af623e3-41d734"></a> Tensor Memory 侧类型 `TmemWarpShape_MN` 在此特化采用 `decltype(detail::sm100_tmem_warps<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1355)

<a id="type-6f2b9e9af623e3-c25ee7"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1362)

<a id="type-6f2b9e9af623e3-c74737"></a> tile 几何 `EpilogueWarpTileShape_MN` 在此特化采用 `decltype(shape_div(EpilogueTileShape_MN{}, TmemWarpShape_MN{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1371)

<a id="type-7ce9ae31d74ccc"></a> **`Sm100FmhaFwdEpilogueTmaWarpspecialized`**。

<a id="type-7ce9ae31d74ccc-9449b7"></a> 共享内存映射 `SmemLayoutAtomO` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UMMA::Major::K, Element, tuple_element_t<0, TileShape>, tuple_element_t<1, TileShape>>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L53)

<a id="type-7ce9ae31d74ccc-64e6fe"></a> 共享内存映射 `SmemLayoutO` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomO{}, replace<2>(TileShape{}, _2{}), Step<_2, _1, _3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L56)

<a id="type-7ce9ae31d74ccc-cec9c9"></a> 共享内存映射 `SmemLayoutO_` 在此特化采用 `SmemLayoutO`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L57)

<a id="type-b40f42b174387e"></a> **`Sm100FmhaFwdEpilogueTmaWarpspecialized`**。

<a id="type-b40f42b174387e-9449b7"></a> 共享内存映射 `SmemLayoutAtomO` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UMMA::Major::K, Element, tuple_element_t<0, TileShape>, tuple_element_t<1, TileShape>>())`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L53)

<a id="type-b40f42b174387e-64e6fe"></a> 共享内存映射 `SmemLayoutO` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomO{}, replace<2>(TileShape{}, _2{}), Step<_2, _1, _3>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L56)

<a id="type-b40f42b174387e-cec9c9"></a> 共享内存映射 `SmemLayoutO_` 在此特化采用 `SmemLayoutO`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L57)

<a id="type-fed8126a166f41"></a> **`Sm100FmhaFwdEpilogueTmaWarpspecialized`**。

<a id="type-fed8126a166f41-9449b7"></a> 共享内存映射 `SmemLayoutAtomO` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UMMA::Major::K, Element, tuple_element_t<0, TileShape>, tuple_element_t<1, TileShape>>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L52)

<a id="type-fed8126a166f41-64e6fe"></a> 共享内存映射 `SmemLayoutO` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomO{}, replace<2>(TileShape{}, _2{}), Step<_2, _1, _3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L55)

<a id="type-fed8126a166f41-cec9c9"></a> 共享内存映射 `SmemLayoutO_` 在此特化采用 `SmemLayoutO`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L56)

<a id="type-74d2d4a1d7acfa"></a> **`Sm100FmhaFwdEpilogueTmaWarpspecialized`**。

<a id="type-74d2d4a1d7acfa-976149"></a> `ShapeT` 的形状在该实例绑定为 `Shape<int32_t, int32_t, Shape<Shape<int32_t, int32_t>, int32_t>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L48)

<a id="type-74d2d4a1d7acfa-0da35f"></a> `StrideO` 的形状在该实例绑定为 `Shape<int32_t, _1, Shape<Shape<int32_t, int32_t>, int32_t>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L49)

<a id="type-74d2d4a1d7acfa-d574c7"></a> `LayoutO` 的坐标映射在该实例绑定为 `Layout<ShapeT, StrideO>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L50)

<a id="type-74d2d4a1d7acfa-966b9c"></a> `ShapeLSE` 的形状在该实例绑定为 `Shape<int32_t, Shape<int32_t, int32_t>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L52)

<a id="type-74d2d4a1d7acfa-f3ee2f"></a> `StrideLSE` 的形状在该实例绑定为 `Shape<int32_t, Shape<_1, int32_t>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L53)

<a id="type-74d2d4a1d7acfa-acbd51"></a> `LayoutLSE` 的坐标映射在该实例绑定为 `Layout<ShapeLSE, StrideLSE>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L54)

<a id="type-74d2d4a1d7acfa-9449b7"></a> 共享内存映射 `SmemLayoutAtomO` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UMMA::Major::K, Element, tuple_element_t<0, TileShape>, tuple_element_t<1, TileShape>>())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L57)

<a id="type-74d2d4a1d7acfa-64e6fe"></a> 共享内存映射 `SmemLayoutO` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomO{}, replace<2>(TileShape{}, _2{}), Step<_2, _1, _3>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L62)

<a id="type-74d2d4a1d7acfa-cec9c9"></a> 共享内存映射 `SmemLayoutO_` 在此特化采用 `SmemLayoutO`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L64)

<a id="type-6e2057a656eb18"></a> **`Sm100FmhaGenEpilogueWarpspecialized`**。

<a id="type-6e2057a656eb18-e04675"></a> `SmemLayoutO` 的坐标映射在该实例绑定为 `Layout<Shape<_1, _1, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_epilogue_warpspecialized.hpp#L46)

<a id="type-6e2057a656eb18-cec9c9"></a> 共享内存映射 `SmemLayoutO_` 在此特化采用 `SmemLayoutO`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_epilogue_warpspecialized.hpp#L47)

<a id="type-6e2057a656eb18-ae7a11"></a> 坐标步长 `StrideOOrig` 在此特化采用 `StrideO_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_epilogue_warpspecialized.hpp#L49)

<a id="type-6e2057a656eb18-e0089f"></a> 坐标步长 `StrideO` 在此特化采用 `decltype(replace<0>(StrideOOrig{}, 0))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_epilogue_warpspecialized.hpp#L50)

<a id="type-fe18d49ba566fa"></a> **`Sm100FmhaGenEpilogueWarpspecialized`**。

<a id="type-fe18d49ba566fa-e04675"></a> `SmemLayoutO` 的坐标映射在该实例绑定为 `Layout<Shape<_1, _1, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_epilogue_warpspecialized.hpp#L46)

<a id="type-fe18d49ba566fa-cec9c9"></a> 共享内存映射 `SmemLayoutO_` 在此特化采用 `SmemLayoutO`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_epilogue_warpspecialized.hpp#L47)

<a id="type-fe18d49ba566fa-ae7a11"></a> 坐标步长 `StrideOOrig` 在此特化采用 `StrideO_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_epilogue_warpspecialized.hpp#L49)

<a id="type-fe18d49ba566fa-e0089f"></a> 坐标步长 `StrideO` 在此特化采用 `decltype(replace<0>(StrideOOrig{}, 0))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_epilogue_warpspecialized.hpp#L50)

<a id="type-7e867c0e8b4f62"></a> **`Sm100TmaBuilderImpl`**。

<a id="type-7e867c0e8b4f62-8ccf46"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<DisableSource,GmemLayoutTagD,GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1168)

<a id="type-7e867c0e8b4f62-602c1d"></a> 元素或操作数表示 `InternalSmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<ElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1170)

<a id="type-7e867c0e8b4f62-e2dc51"></a> 元素或操作数表示 `InternalSmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<ElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1171)

<a id="type-7e867c0e8b4f62-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1173)

<a id="type-7e867c0e8b4f62-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1174)

<a id="type-7e867c0e8b4f62-c4bcf9"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(cta_tile_shape())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1192)

<a id="type-7e867c0e8b4f62-41d734"></a> Tensor Memory 侧类型 `TmemWarpShape_MN` 在此特化采用 `decltype(detail::sm100_tmem_warps<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1193)

<a id="type-7e867c0e8b4f62-4ae062"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 `decltype(epilogue_tile())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1213)

<a id="type-7e867c0e8b4f62-707fbe"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile_MN{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1215)

<a id="type-7e867c0e8b4f62-c74737"></a> tile 几何 `EpilogueWarpTileShape_MN` 在此特化采用 `decltype(shape_div(EpilogueTileShape_MN{}, TmemWarpShape_MN{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1219)

<a id="type-d623cbc23e73d4"></a> **`Sm100TmaBuilderImpl`**。

<a id="type-d623cbc23e73d4-8ccf46"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<DisableSource,GmemLayoutTagD,GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1167)

<a id="type-d623cbc23e73d4-602c1d"></a> 元素或操作数表示 `InternalSmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<ElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1169)

<a id="type-d623cbc23e73d4-e2dc51"></a> 元素或操作数表示 `InternalSmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<ElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1170)

<a id="type-d623cbc23e73d4-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1172)

<a id="type-d623cbc23e73d4-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1173)

<a id="type-d623cbc23e73d4-c4bcf9"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(cta_tile_shape())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1191)

<a id="type-d623cbc23e73d4-41d734"></a> Tensor Memory 侧类型 `TmemWarpShape_MN` 在此特化采用 `decltype(detail::sm100_tmem_warps<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1192)

<a id="type-d623cbc23e73d4-4ae062"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 `decltype(epilogue_tile())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1212)

<a id="type-d623cbc23e73d4-707fbe"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile_MN{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1214)

<a id="type-d623cbc23e73d4-c74737"></a> tile 几何 `EpilogueWarpTileShape_MN` 在此特化采用 `decltype(shape_div(EpilogueTileShape_MN{}, TmemWarpShape_MN{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1218)

<a id="type-a54acf1bb9b3f4"></a> **`Sm100TmaBuilderImpl`**。

<a id="type-a54acf1bb9b3f4-8ccf46"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<DisableSource,GmemLayoutTagD,GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L473)

<a id="type-a54acf1bb9b3f4-602c1d"></a> 元素或操作数表示 `InternalSmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<ElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L475)

<a id="type-a54acf1bb9b3f4-e2dc51"></a> 元素或操作数表示 `InternalSmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<ElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L476)

<a id="type-a54acf1bb9b3f4-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L478)

<a id="type-a54acf1bb9b3f4-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L479)

<a id="type-a54acf1bb9b3f4-c4bcf9"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(cta_tile_shape())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L497)

<a id="type-a54acf1bb9b3f4-3c5c98"></a> Tensor Memory 侧类型 `TmemWarpShape_MN` 在此特化采用 `decltype(tmem_warps())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L508)

<a id="type-a54acf1bb9b3f4-4ae062"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 `decltype(epilogue_tile())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L595)

<a id="type-a54acf1bb9b3f4-707fbe"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile_MN{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L597)

<a id="type-a54acf1bb9b3f4-c74737"></a> tile 几何 `EpilogueWarpTileShape_MN` 在此特化采用 `decltype(shape_div(EpilogueTileShape_MN{}, TmemWarpShape_MN{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L601)

<a id="type-fec4ba4d410023"></a> **`Sm100TmaBuilderImpl`**。

<a id="type-fec4ba4d410023-8ccf46"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<DisableSource,GmemLayoutTagD,GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1168)

<a id="type-fec4ba4d410023-602c1d"></a> 元素或操作数表示 `InternalSmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<ElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1170)

<a id="type-fec4ba4d410023-e2dc51"></a> 元素或操作数表示 `InternalSmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<ElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1171)

<a id="type-fec4ba4d410023-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1173)

<a id="type-fec4ba4d410023-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1174)

<a id="type-fec4ba4d410023-c4bcf9"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(cta_tile_shape())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1192)

<a id="type-fec4ba4d410023-41d734"></a> Tensor Memory 侧类型 `TmemWarpShape_MN` 在此特化采用 `decltype(detail::sm100_tmem_warps<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1193)

<a id="type-fec4ba4d410023-4ae062"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 `decltype(epilogue_tile())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1213)

<a id="type-fec4ba4d410023-707fbe"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile_MN{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1215)

<a id="type-fec4ba4d410023-c74737"></a> tile 几何 `EpilogueWarpTileShape_MN` 在此特化采用 `decltype(shape_div(EpilogueTileShape_MN{}, TmemWarpShape_MN{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1219)

<a id="type-d946ce8ab08980"></a> **`Sm100TmaBuilderImpl`**。

<a id="type-d946ce8ab08980-8ccf46"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<DisableSource,GmemLayoutTagD,GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1185)

<a id="type-d946ce8ab08980-602c1d"></a> 元素或操作数表示 `InternalSmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<ElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1187)

<a id="type-d946ce8ab08980-e2dc51"></a> 元素或操作数表示 `InternalSmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<ElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1188)

<a id="type-d946ce8ab08980-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1190)

<a id="type-d946ce8ab08980-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1191)

<a id="type-d946ce8ab08980-c4bcf9"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(cta_tile_shape())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1209)

<a id="type-d946ce8ab08980-41d734"></a> Tensor Memory 侧类型 `TmemWarpShape_MN` 在此特化采用 `decltype(detail::sm100_tmem_warps<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1210)

<a id="type-d946ce8ab08980-4ae062"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 `decltype(epilogue_tile())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1251)

<a id="type-d946ce8ab08980-707fbe"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile_MN{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1253)

<a id="type-d946ce8ab08980-c74737"></a> tile 几何 `EpilogueWarpTileShape_MN` 在此特化采用 `decltype(shape_div(EpilogueTileShape_MN{}, TmemWarpShape_MN{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1257)

<a id="type-2365ffbea5ea11"></a> **`Sm100TmaBuilderImpl`**。

<a id="type-2365ffbea5ea11-8ccf46"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<DisableSource,GmemLayoutTagD,GmemLayoutTagC_>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1185)

<a id="type-2365ffbea5ea11-602c1d"></a> 元素或操作数表示 `InternalSmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<ElementC>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1187)

<a id="type-2365ffbea5ea11-e2dc51"></a> 元素或操作数表示 `InternalSmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<ElementD>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1188)

<a id="type-2365ffbea5ea11-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1190)

<a id="type-2365ffbea5ea11-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1191)

<a id="type-2365ffbea5ea11-c4bcf9"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(cta_tile_shape())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1209)

<a id="type-2365ffbea5ea11-41d734"></a> Tensor Memory 侧类型 `TmemWarpShape_MN` 在此特化采用 `decltype(detail::sm100_tmem_warps<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1210)

<a id="type-2365ffbea5ea11-4ae062"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 `decltype(epilogue_tile())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1230)

<a id="type-2365ffbea5ea11-707fbe"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile_MN{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1232)

<a id="type-2365ffbea5ea11-c74737"></a> tile 几何 `EpilogueWarpTileShape_MN` 在此特化采用 `decltype(shape_div(EpilogueTileShape_MN{}, TmemWarpShape_MN{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1236)

<a id="type-630603e9a33bfc"></a> **`SsdEpilogue`**。

<a id="type-630603e9a33bfc-248896"></a> 元素或操作数表示 `ElementY` 在此特化采用 `Element_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L60)

<a id="type-630603e9a33bfc-ed634c"></a> 元素或操作数表示 `ElementP` 在此特化采用 `Element_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L61)

<a id="type-630603e9a33bfc-609ad5"></a> 坐标到存储偏移的映射 `LayoutY` 在此特化采用 `decltype(make_layout(make_shape(L, D, int32_t(0), int32_t(0)), make_stride(_1{}, int32_t(0), L, int32_t(0))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L101)

<a id="type-630603e9a33bfc-893de2"></a> 坐标到存储偏移的映射 `LayoutP` 在此特化采用 `decltype(make_layout(make_shape(D, N, int32_t(0)), make_stride(N, _1{}, D*N)))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L103)

<a id="type-630603e9a33bfc-6d8f77"></a> 坐标到存储偏移的映射 `LayoutD_2D` 在此特化采用 `decltype(make_layout(make_shape(D, int32_t(0)), make_stride(_1{}, D)))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L104)

<a id="type-630603e9a33bfc-0bb16f"></a> 坐标到存储偏移的映射 `LayoutD_1D` 在此特化采用 `decltype(make_layout(make_shape(_1{}, int32_t(0)), make_stride(_0{}, _1{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L105)

<a id="type-630603e9a33bfc-afafb0"></a> 坐标步长 `StrideY` 在此特化采用 `tuple<_1, int, int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L121)

<a id="type-630603e9a33bfc-2bcdd5"></a> 坐标步长 `StrideP` 在此特化采用 `tuple<int, _1, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L122)

<a id="type-e861e0d6a30183"></a> **`SsdEpilogue::SharedStorage`**。

<a id="type-e861e0d6a30183-66b0f7"></a> 张量存储类型 `TensorStorage` 在此特化采用 `CollectiveStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L96)

<a id="type-ce910c8035ad17"></a> **`SsdEpilogue::load_d`**。条件 `条件分支 (HasBlockScaleD)，条件分支 (lane_predicate)`。

<a id="type-ce910c8035ad17-641042"></a> 同步对象 `BarrierType` 随 `EpiloadPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L207)

[返回SM100 epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
