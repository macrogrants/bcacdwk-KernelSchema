# SM100 epilogue · 构建器与关联类型（1）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-975abd98984101"></a> **`nvf4_nvf4_f16_nvfp4_epilogue`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-975abd98984101-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_f16_nvfp4_epilogue.cu#L91)

<a id="type-975abd98984101-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_f16_nvfp4_epilogue.cu#L94)

<a id="type-975abd98984101-0bddc3"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_f16_nvfp4_epilogue.cu#L96)

<a id="type-975abd98984101-6c2ab8"></a> 全局内存映射 `GmemLayoutSFD` 在此特化采用 `GmemLayoutD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_f16_nvfp4_epilogue.cu#L97)

<a id="type-975abd98984101-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe2m1t_ue8m0xe2m1n_ue8m0xe2m1t_outputVs16_bstensorop_1sm_f32 / 128x128x256_4x4x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_f16_nvfp4_epilogue.cu#L155)

<a id="type-00dd22130d64ff"></a> **`nvf4_nvf4_f16_nvfp4_epilogue`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-00dd22130d64ff-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_f16_nvfp4_epilogue.cu#L91)

<a id="type-00dd22130d64ff-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_f16_nvfp4_epilogue.cu#L94)

<a id="type-00dd22130d64ff-0bddc3"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_f16_nvfp4_epilogue.cu#L96)

<a id="type-00dd22130d64ff-6c2ab8"></a> 全局内存映射 `GmemLayoutSFD` 在此特化采用 `GmemLayoutD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_f16_nvfp4_epilogue.cu#L97)

<a id="type-00dd22130d64ff-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe2m1t_ue8m0xe2m1n_ue8m0xe2m1t_outputVs16_bstensorop_1sm_f32 / 128x128x256_4x4x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_f16_nvfp4_epilogue.cu#L155)

<a id="type-d56926e83712c6"></a> **`::operator()`**。

<a id="type-d56926e83712c6-a5e4d1"></a> 元素或操作数表示 `ElementTmem` 在此特化采用 `typename decltype(accs)::value_type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L302)

<a id="type-d56926e83712c6-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L638)

<a id="type-4cc8b24e033912"></a> **`::operator()`**。

<a id="type-4cc8b24e033912-a5e4d1"></a> 元素或操作数表示 `ElementTmem` 在此特化采用 `typename decltype(accs)::value_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L253)

<a id="type-7f6ef74520831a"></a> **`::operator()`**。

<a id="type-7f6ef74520831a-a5e4d1"></a> 元素或操作数表示 `ElementTmem` 在此特化采用 `typename decltype(accs)::value_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L296)

<a id="type-7f6ef74520831a-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L592)

<a id="type-480d11529864ba"></a> **`::operator()`**。

<a id="type-480d11529864ba-a5e4d1"></a> 元素或操作数表示 `ElementTmem` 在此特化采用 `typename decltype(accs)::value_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L300)

<a id="type-480d11529864ba-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L600)

<a id="type-480d11529864ba-7752a8"></a> 元素或操作数表示 `VisitedElement` 在此特化采用 `typename decltype(frg_visited)::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L766)

<a id="type-aa19ce37288a31"></a> **`::operator()`**。

<a id="type-aa19ce37288a31-a5e4d1"></a> 元素或操作数表示 `ElementTmem` 在此特化采用 `typename decltype(accs)::value_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L296)

<a id="type-aa19ce37288a31-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L592)

<a id="type-fdc351edbf313b"></a> **`::operator()`**。

<a id="type-fdc351edbf313b-a5e4d1"></a> 元素或操作数表示 `ElementTmem` 在此特化采用 `typename decltype(accs)::value_type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L300)

<a id="type-fdc351edbf313b-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L600)

<a id="type-7787cc53582158"></a> **`::operator()`**。

<a id="type-7787cc53582158-a5e4d1"></a> 元素或操作数表示 `ElementTmem` 在此特化采用 `typename decltype(accs)::value_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L278)

<a id="type-7787cc53582158-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L571)

<a id="type-95c003c036eff4"></a> **`::operator()`**。

<a id="type-95c003c036eff4-a5e4d1"></a> 元素或操作数表示 `ElementTmem` 在此特化采用 `typename decltype(accs)::value_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L303)

<a id="type-95c003c036eff4-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L639)

<a id="type-95c003c036eff4-7752a8"></a> 元素或操作数表示 `VisitedElement` 在此特化采用 `typename decltype(frg_visited)::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L846)

<a id="type-93560e4181be05"></a> **`::operator()`**。

<a id="type-93560e4181be05-a5e4d1"></a> 元素或操作数表示 `ElementTmem` 在此特化采用 `typename decltype(accs)::value_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L294)

<a id="type-93560e4181be05-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L604)

<a id="type-2bb5500ea80ea3"></a> **`::operator()`**。

<a id="type-2bb5500ea80ea3-a5e4d1"></a> 元素或操作数表示 `ElementTmem` 在此特化采用 `typename decltype(accs)::value_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L298)

<a id="type-2bb5500ea80ea3-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L630)

<a id="type-df59abf42f8a92"></a> **`::operator()`**。

<a id="type-df59abf42f8a92-a5e4d1"></a> 元素或操作数表示 `ElementTmem` 在此特化采用 `typename decltype(accs)::value_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L298)

<a id="type-df59abf42f8a92-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L630)

<a id="type-1d52721920628a"></a> **`::operator()`**。条件 `条件分支 (is_interleaved_complex_f32)`。

<a id="type-1d52721920628a-a56e66"></a> 元素或操作数表示 `ElementComputeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L308)

<a id="type-7dbe0a059eb2b0"></a> **`::operator()`**。条件 `条件分支 (is_interleaved_complex_f32)`。

<a id="type-7dbe0a059eb2b0-a56e66"></a> 元素或操作数表示 `ElementComputeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L259)

<a id="type-1436fc65b20b9d"></a> **`::operator()`**。条件 `条件分支 (is_interleaved_complex_f32)`。

<a id="type-1436fc65b20b9d-a56e66"></a> 元素或操作数表示 `ElementComputeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L302)

<a id="type-c937a1db7143cd"></a> **`::operator()`**。条件 `条件分支 (is_interleaved_complex_f32)`。

<a id="type-c937a1db7143cd-a56e66"></a> 元素或操作数表示 `ElementComputeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L306)

<a id="type-f33eafb159c4e9"></a> **`::operator()`**。条件 `条件分支 (is_interleaved_complex_f32)`。

<a id="type-f33eafb159c4e9-a56e66"></a> 元素或操作数表示 `ElementComputeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L302)

<a id="type-808cff47009e32"></a> **`::operator()`**。条件 `条件分支 (is_interleaved_complex_f32)`。

<a id="type-808cff47009e32-a56e66"></a> 元素或操作数表示 `ElementComputeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L306)

<a id="type-5d9cb53669b035"></a> **`::operator()`**。条件 `条件分支 (is_interleaved_complex_f32)`。

<a id="type-5d9cb53669b035-a56e66"></a> 元素或操作数表示 `ElementComputeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L284)

<a id="type-0c0ba0e24cec8f"></a> **`::operator()`**。条件 `条件分支 (is_interleaved_complex_f32)`。

<a id="type-0c0ba0e24cec8f-a56e66"></a> 元素或操作数表示 `ElementComputeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L309)

<a id="type-176050f18f6774"></a> **`::operator()`**。条件 `条件分支 (is_interleaved_complex_f32)`。

<a id="type-176050f18f6774-a56e66"></a> 元素或操作数表示 `ElementComputeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L300)

<a id="type-503489b2b9fb61"></a> **`::operator()`**。条件 `条件分支 (is_interleaved_complex_f32)`。

<a id="type-503489b2b9fb61-a56e66"></a> 元素或操作数表示 `ElementComputeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L304)

<a id="type-46711af424050d"></a> **`::operator()`**。条件 `条件分支 (is_interleaved_complex_f32)`。

<a id="type-46711af424050d-a56e66"></a> 元素或操作数表示 `ElementComputeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L304)

<a id="type-5af491abece76c"></a> **`::sm100_sparse_get_tma_dispatch_policy`**。

<a id="type-5af491abece76c-707fbe"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile_MN{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L430)

<a id="type-ea60cba2977f44"></a> **`::sm100_sparse_get_tma_dispatch_policy`**。

<a id="type-ea60cba2977f44-707fbe"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile_MN{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L430)

<a id="type-b15851d51ecebd"></a> **`::sm100_sparse_get_tma_dispatch_policy`**。

<a id="type-b15851d51ecebd-707fbe"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile_MN{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L430)

<a id="type-aa1a6c4c8b5a9d"></a> **`::sm100_sparse_get_tma_dispatch_policy`**。

<a id="type-aa1a6c4c8b5a9d-707fbe"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile_MN{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L430)

<a id="type-f2e15246dcd31f"></a> **`::sm100_sparse_get_tma_dispatch_policy`**。

<a id="type-f2e15246dcd31f-707fbe"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile_MN{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L430)

<a id="type-0be1e4a2a33c91"></a> **`::store`**。

<a id="type-0be1e4a2a33c91-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L655)

<a id="type-0be1e4a2a33c91-660b43"></a> 元素或操作数表示 `RegisterElementD` 在此特化采用 `conditional_t<!IsDirectR2S, ElementCompute, SmemElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L708)

<a id="type-0be1e4a2a33c91-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L729)

<a id="type-b2063911d8f19b"></a> **`::store`**。

<a id="type-b2063911d8f19b-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L620)

<a id="type-b2063911d8f19b-660b43"></a> 元素或操作数表示 `RegisterElementD` 在此特化采用 `conditional_t<!IsDirectR2S, ElementCompute, SmemElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L672)

<a id="type-b2063911d8f19b-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L693)

<a id="type-88ef2777a7eb14"></a> **`::store`**。

<a id="type-88ef2777a7eb14-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L655)

<a id="type-88ef2777a7eb14-660b43"></a> 元素或操作数表示 `RegisterElementD` 在此特化采用 `conditional_t<!IsDirectR2S, ElementCompute, SmemElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L708)

<a id="type-88ef2777a7eb14-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L729)

<a id="type-1e5e2af3c1e442"></a> **`::store`**。

<a id="type-1e5e2af3c1e442-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L634)

<a id="type-1e5e2af3c1e442-660b43"></a> 元素或操作数表示 `RegisterElementD` 在此特化采用 `conditional_t<!IsDirectR2S, ElementCompute, SmemElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L686)

<a id="type-1e5e2af3c1e442-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L707)

<a id="type-93ea74c44a48b0"></a> **`::store`**。

<a id="type-93ea74c44a48b0-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L716)

<a id="type-4e8bd2394a4b9a"></a> **`::store`**。

<a id="type-4e8bd2394a4b9a-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L591)

<a id="type-4e8bd2394a4b9a-660b43"></a> 元素或操作数表示 `RegisterElementD` 在此特化采用 `conditional_t<!IsDirectR2S, ElementCompute, SmemElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L640)

<a id="type-4e8bd2394a4b9a-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L661)

<a id="type-79897ec8e3e8e9"></a> **`::store`**。

<a id="type-79897ec8e3e8e9-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L591)

<a id="type-79897ec8e3e8e9-660b43"></a> 元素或操作数表示 `RegisterElementD` 在此特化采用 `conditional_t<!IsDirectR2S, ElementCompute, SmemElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L640)

<a id="type-79897ec8e3e8e9-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L661)

<a id="type-3d0c34387e68e9"></a> **`::store`**。

<a id="type-3d0c34387e68e9-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L714)

<a id="type-154a34c3c51a24"></a> **`::store`**。

<a id="type-154a34c3c51a24-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L655)

<a id="type-154a34c3c51a24-660b43"></a> 元素或操作数表示 `RegisterElementD` 在此特化采用 `conditional_t<!IsDirectR2S, ElementCompute, SmemElementD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L708)

<a id="type-154a34c3c51a24-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L729)

<a id="type-175137c2186fa5"></a> **`::store`**。

<a id="type-175137c2186fa5-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L586)

<a id="type-175137c2186fa5-660b43"></a> 元素或操作数表示 `RegisterElementD` 在此特化采用 `conditional_t<!IsDirectR2S, ElementCompute, SmemElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L635)

<a id="type-175137c2186fa5-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L656)

<a id="type-808470f4ab4071"></a> **`::store`**。

<a id="type-808470f4ab4071-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L655)

<a id="type-808470f4ab4071-660b43"></a> 元素或操作数表示 `RegisterElementD` 在此特化采用 `conditional_t<!IsDirectR2S, ElementCompute, SmemElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L708)

<a id="type-808470f4ab4071-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L729)

<a id="type-464cd38a24a456"></a> **`::store`**。

<a id="type-464cd38a24a456-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L630)

<a id="type-d9ca50e48b7e93"></a> **`Arguments`**。

<a id="type-d9ca50e48b7e93-0fbe86"></a> 回写路径 `TmaEpilogueTile` 在此特化采用 `decltype(get_tma_epi_tile())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L266)

<a id="type-2babfbf2855157"></a> **`Arguments`**。

<a id="type-2babfbf2855157-0fbe86"></a> 回写路径 `TmaEpilogueTile` 在此特化采用 `decltype(get_tma_epi_tile())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L266)

<a id="type-310a1da75b4ffe"></a> **`Arguments`**。

<a id="type-310a1da75b4ffe-b0695e"></a> `StrideNormConst` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm100_callbacks_tma_warpspecialized.hpp#L204)

<a id="type-310a1da75b4ffe-7e8e47"></a> `StrideAlpha` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm100_callbacks_tma_warpspecialized.hpp#L208)

<a id="type-310a1da75b4ffe-d2f57d"></a> `StrideBeta` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm100_callbacks_tma_warpspecialized.hpp#L209)

<a id="type-310a1da75b4ffe-d52380"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_1,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm100_callbacks_tma_warpspecialized.hpp#L520)

<a id="type-310a1da75b4ffe-05550b"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_0,_1,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm100_callbacks_tma_warpspecialized.hpp#L649)

<a id="type-8335fbb48827b3"></a> **`Arguments`**。

<a id="type-8335fbb48827b3-0fbe86"></a> 回写路径 `TmaEpilogueTile` 在此特化采用 `decltype(get_tma_epi_tile())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L261)

<a id="type-5e4351c210f7a0"></a> **`Arguments`**。

<a id="type-5e4351c210f7a0-b0695e"></a> `StrideNormConst` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_callbacks_tma_warpspecialized.hpp#L204)

<a id="type-5e4351c210f7a0-7e8e47"></a> `StrideAlpha` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_callbacks_tma_warpspecialized.hpp#L208)

<a id="type-5e4351c210f7a0-d2f57d"></a> `StrideBeta` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_callbacks_tma_warpspecialized.hpp#L209)

<a id="type-5e4351c210f7a0-d52380"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_1,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_callbacks_tma_warpspecialized.hpp#L603)

<a id="type-5e4351c210f7a0-05550b"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_0,_1,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_callbacks_tma_warpspecialized.hpp#L855)

<a id="type-98f0e626e4f8de"></a> **`Arguments`**。

<a id="type-98f0e626e4f8de-b0695e"></a> `StrideNormConst` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_callbacks_tma_warpspecialized.hpp#L204)

<a id="type-98f0e626e4f8de-7e8e47"></a> `StrideAlpha` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_callbacks_tma_warpspecialized.hpp#L208)

<a id="type-98f0e626e4f8de-d2f57d"></a> `StrideBeta` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_callbacks_tma_warpspecialized.hpp#L209)

<a id="type-98f0e626e4f8de-d52380"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_1,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_callbacks_tma_warpspecialized.hpp#L603)

<a id="type-98f0e626e4f8de-05550b"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_0,_1,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_callbacks_tma_warpspecialized.hpp#L855)

<a id="type-781165ff3969d9"></a> **`CallbacksBuilder`**。

<a id="type-781165ff3969d9-d89f7f"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `gemm::TagToStrideC_t<typename FusionOp::GmemLayoutTagAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L860)

<a id="type-781165ff3969d9-99bd8c"></a> 共享内存映射 `SmemLayoutAtomAux` 在此特化采用 `decltype(detail::sm100_get_epilogue_smem_swizzle_layout_atom< GmemStrideTypeAux, typename FusionOp::ElementAux, EpilogueTile_MN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L861)

<a id="type-1561065c6ed07e"></a> **`CallbacksBuilder`**。

<a id="type-1561065c6ed07e-d89f7f"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `gemm::TagToStrideC_t<typename FusionOp::GmemLayoutTagAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L860)

<a id="type-1561065c6ed07e-99bd8c"></a> 共享内存映射 `SmemLayoutAtomAux` 在此特化采用 `decltype(detail::sm100_get_epilogue_smem_swizzle_layout_atom< GmemStrideTypeAux, typename FusionOp::ElementAux, EpilogueTile_MN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L861)

<a id="type-aae4c4816cab58"></a> **`CallbacksBuilder`**。

<a id="type-aae4c4816cab58-d89f7f"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `gemm::TagToStrideC_t<typename FusionOp::GmemLayoutTagAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L377)

<a id="type-aae4c4816cab58-99bd8c"></a> 共享内存映射 `SmemLayoutAtomAux` 在此特化采用 `decltype(detail::sm100_get_epilogue_smem_swizzle_layout_atom< GmemStrideTypeAux, typename FusionOp::ElementAux, EpilogueTile_MN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L378)

<a id="type-e9b9184b6ccc89"></a> **`CallbacksBuilder`**。

<a id="type-e9b9184b6ccc89-d89f7f"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `gemm::TagToStrideC_t<typename FusionOp::GmemLayoutTagAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L860)

<a id="type-e9b9184b6ccc89-99bd8c"></a> 共享内存映射 `SmemLayoutAtomAux` 在此特化采用 `decltype(detail::sm100_get_epilogue_smem_swizzle_layout_atom< GmemStrideTypeAux, typename FusionOp::ElementAux, EpilogueTile_MN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L861)

<a id="type-ce6de18594b2d8"></a> **`CallbacksBuilder`**。

<a id="type-ce6de18594b2d8-d89f7f"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `gemm::TagToStrideC_t<typename FusionOp::GmemLayoutTagAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L860)

<a id="type-ce6de18594b2d8-99bd8c"></a> 共享内存映射 `SmemLayoutAtomAux` 在此特化采用 `decltype(detail::sm100_get_epilogue_smem_swizzle_layout_atom< GmemStrideTypeAux, typename FusionOp::ElementAux, EpilogueTile_MN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L861)

<a id="type-df311f295df385"></a> **`CallbacksBuilder`**。

<a id="type-df311f295df385-d89f7f"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `gemm::TagToStrideC_t<typename FusionOp::GmemLayoutTagAux>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L860)

<a id="type-df311f295df385-99bd8c"></a> 共享内存映射 `SmemLayoutAtomAux` 在此特化采用 `decltype(detail::sm100_get_epilogue_smem_swizzle_layout_atom< GmemStrideTypeAux, typename FusionOp::ElementAux, EpilogueTile_MN>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L861)

<a id="type-32a66c12285b56"></a> **`CollectiveBuilder`**。

<a id="type-32a66c12285b56-beba15"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<DisableSource, GmemLayoutTagD, GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1450)

<a id="type-32a66c12285b56-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1451)

<a id="type-32a66c12285b56-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1452)

<a id="type-32a66c12285b56-c4bcf9"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(cta_tile_shape())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1468)

<a id="type-32a66c12285b56-41d734"></a> Tensor Memory 侧类型 `TmemWarpShape_MN` 在此特化采用 `decltype(detail::sm100_tmem_warps<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1469)

<a id="type-32a66c12285b56-2904cf"></a> tile 几何 `EpilogueWarpTileShape_MN` 在此特化采用 `decltype(shape_div(EpilogueTile{}, TmemWarpShape_MN{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1491)

<a id="type-32a66c12285b56-c25ee7"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1498)

<a id="type-32a66c12285b56-3f261a"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `MmaTileShape_MNK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1718)

<a id="type-32a66c12285b56-aeeec2"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>, GmemLayoutTagD, GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1723)

<a id="type-32a66c12285b56-adaddf"></a> `EpiTileM` 的编译期表示在该实例绑定为 `Int<WarpShape_M * 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1754)

<a id="type-32a66c12285b56-672065"></a> `EpiTileN` 的编译期表示在该实例绑定为 `Int<WarpShape_N * 16>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1755)

<a id="type-32a66c12285b56-7a7f2c"></a> 拷贝操作或分片 `TiledCopyS2R` 在此特化采用 `decltype( gemm::collective::detail::make_simt_gmem_tiled_copy< CopyAtomS2R, ThreadCount, AlignmentD, GmemStrideTypeD, EpiTileM, EpiTileN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1765)

<a id="type-63a4ed1308324b"></a> **`CollectiveBuilder`**。

<a id="type-63a4ed1308324b-beba15"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<DisableSource, GmemLayoutTagD, GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1449)

<a id="type-63a4ed1308324b-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1450)

<a id="type-63a4ed1308324b-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1451)

<a id="type-63a4ed1308324b-c4bcf9"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(cta_tile_shape())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1467)

<a id="type-63a4ed1308324b-41d734"></a> Tensor Memory 侧类型 `TmemWarpShape_MN` 在此特化采用 `decltype(detail::sm100_tmem_warps<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1468)

<a id="type-63a4ed1308324b-2904cf"></a> tile 几何 `EpilogueWarpTileShape_MN` 在此特化采用 `decltype(shape_div(EpilogueTile{}, TmemWarpShape_MN{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1490)

<a id="type-63a4ed1308324b-c25ee7"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1497)

<a id="type-63a4ed1308324b-3f261a"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `MmaTileShape_MNK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1717)

<a id="type-63a4ed1308324b-aeeec2"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>, GmemLayoutTagD, GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1722)

<a id="type-63a4ed1308324b-adaddf"></a> `EpiTileM` 的编译期表示在该实例绑定为 `Int<WarpShape_M * 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1753)

<a id="type-63a4ed1308324b-672065"></a> `EpiTileN` 的编译期表示在该实例绑定为 `Int<WarpShape_N * 16>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1754)

<a id="type-63a4ed1308324b-7a7f2c"></a> 拷贝操作或分片 `TiledCopyS2R` 在此特化采用 `decltype( gemm::collective::detail::make_simt_gmem_tiled_copy< CopyAtomS2R, ThreadCount, AlignmentD, GmemStrideTypeD, EpiTileM, EpiTileN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1764)

<a id="type-8767ab8d246893"></a> **`CollectiveBuilder`**。

<a id="type-8767ab8d246893-beba15"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<DisableSource, GmemLayoutTagD, GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L748)

<a id="type-8767ab8d246893-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L749)

<a id="type-8767ab8d246893-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L750)

<a id="type-8767ab8d246893-c4bcf9"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(cta_tile_shape())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L766)

<a id="type-8767ab8d246893-3c5c98"></a> Tensor Memory 侧类型 `TmemWarpShape_MN` 在此特化采用 `decltype(tmem_warps())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L777)

<a id="type-8767ab8d246893-2904cf"></a> tile 几何 `EpilogueWarpTileShape_MN` 在此特化采用 `decltype(shape_div(EpilogueTile{}, TmemWarpShape_MN{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L797)

<a id="type-16dec87afc1ab7"></a> **`CollectiveBuilder`**。

<a id="type-16dec87afc1ab7-beba15"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<DisableSource, GmemLayoutTagD, GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1450)

<a id="type-16dec87afc1ab7-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1451)

<a id="type-16dec87afc1ab7-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1452)

<a id="type-16dec87afc1ab7-c4bcf9"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(cta_tile_shape())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1468)

<a id="type-16dec87afc1ab7-41d734"></a> Tensor Memory 侧类型 `TmemWarpShape_MN` 在此特化采用 `decltype(detail::sm100_tmem_warps<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1469)

<a id="type-16dec87afc1ab7-2904cf"></a> tile 几何 `EpilogueWarpTileShape_MN` 在此特化采用 `decltype(shape_div(EpilogueTile{}, TmemWarpShape_MN{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1491)

<a id="type-16dec87afc1ab7-c25ee7"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1498)

<a id="type-16dec87afc1ab7-3f261a"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `MmaTileShape_MNK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1718)

<a id="type-16dec87afc1ab7-aeeec2"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>, GmemLayoutTagD, GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1723)

<a id="type-16dec87afc1ab7-adaddf"></a> `EpiTileM` 的编译期表示在该实例绑定为 `Int<WarpShape_M * 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1754)

<a id="type-16dec87afc1ab7-672065"></a> `EpiTileN` 的编译期表示在该实例绑定为 `Int<WarpShape_N * 16>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1755)

<a id="type-16dec87afc1ab7-7a7f2c"></a> 拷贝操作或分片 `TiledCopyS2R` 在此特化采用 `decltype( gemm::collective::detail::make_simt_gmem_tiled_copy< CopyAtomS2R, ThreadCount, AlignmentD, GmemStrideTypeD, EpiTileM, EpiTileN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1765)

<a id="type-d96b1abe7e361f"></a> **`CollectiveBuilder`**。

<a id="type-d96b1abe7e361f-beba15"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<DisableSource, GmemLayoutTagD, GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1498)

<a id="type-d96b1abe7e361f-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1499)

<a id="type-d96b1abe7e361f-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1500)

<a id="type-d96b1abe7e361f-c4bcf9"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(cta_tile_shape())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1516)

<a id="type-d96b1abe7e361f-41d734"></a> Tensor Memory 侧类型 `TmemWarpShape_MN` 在此特化采用 `decltype(detail::sm100_tmem_warps<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1517)

<a id="type-d96b1abe7e361f-2904cf"></a> tile 几何 `EpilogueWarpTileShape_MN` 在此特化采用 `decltype(shape_div(EpilogueTile{}, TmemWarpShape_MN{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1539)

<a id="type-d96b1abe7e361f-c25ee7"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1546)

<a id="type-d96b1abe7e361f-3f261a"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `MmaTileShape_MNK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1772)

<a id="type-d96b1abe7e361f-aeeec2"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>, GmemLayoutTagD, GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1777)

<a id="type-d96b1abe7e361f-adaddf"></a> `EpiTileM` 的编译期表示在该实例绑定为 `Int<WarpShape_M * 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1808)

<a id="type-d96b1abe7e361f-672065"></a> `EpiTileN` 的编译期表示在该实例绑定为 `Int<WarpShape_N * 16>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1809)

<a id="type-d96b1abe7e361f-7a7f2c"></a> 拷贝操作或分片 `TiledCopyS2R` 在此特化采用 `decltype( gemm::collective::detail::make_simt_gmem_tiled_copy< CopyAtomS2R, ThreadCount, AlignmentD, GmemStrideTypeD, EpiTileM, EpiTileN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1819)

<a id="type-9c5703fa2b02b5"></a> **`CollectiveBuilder`**。

<a id="type-9c5703fa2b02b5-beba15"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<DisableSource, GmemLayoutTagD, GmemLayoutTagC_>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1477)

<a id="type-9c5703fa2b02b5-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1478)

<a id="type-9c5703fa2b02b5-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1479)

<a id="type-9c5703fa2b02b5-c4bcf9"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(cta_tile_shape())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1495)

<a id="type-9c5703fa2b02b5-41d734"></a> Tensor Memory 侧类型 `TmemWarpShape_MN` 在此特化采用 `decltype(detail::sm100_tmem_warps<Is2SmMma, MmaTileShape_MNK>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1496)

<a id="type-9c5703fa2b02b5-2904cf"></a> tile 几何 `EpilogueWarpTileShape_MN` 在此特化采用 `decltype(shape_div(EpilogueTile{}, TmemWarpShape_MN{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1518)

<a id="type-9c5703fa2b02b5-c25ee7"></a> tile 几何 `EpilogueTileShape_MN` 在此特化采用 `decltype(product_each(shape(EpilogueTile{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1525)

<a id="type-9c5703fa2b02b5-3f261a"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `MmaTileShape_MNK`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1751)

<a id="type-9c5703fa2b02b5-aeeec2"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>, GmemLayoutTagD, GmemLayoutTagC_>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1756)

<a id="type-9c5703fa2b02b5-adaddf"></a> `EpiTileM` 的编译期表示在该实例绑定为 `Int<WarpShape_M * 32>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1787)

<a id="type-9c5703fa2b02b5-672065"></a> `EpiTileN` 的编译期表示在该实例绑定为 `Int<WarpShape_N * 16>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1788)

<a id="type-9c5703fa2b02b5-7a7f2c"></a> 拷贝操作或分片 `TiledCopyS2R` 在此特化采用 `decltype( gemm::collective::detail::make_simt_gmem_tiled_copy< CopyAtomS2R, ThreadCount, AlignmentD, GmemStrideTypeD, EpiTileM, EpiTileN>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1798)

<a id="type-4314ded654cc3a"></a> **`CollectiveEpilogue`**。

<a id="type-4314ded654cc3a-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L110)

<a id="type-4314ded654cc3a-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L113)

<a id="type-4314ded654cc3a-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L123)

<a id="type-4314ded654cc3a-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L124)

<a id="type-4314ded654cc3a-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L125)

<a id="type-4314ded654cc3a-e4e6bb"></a> 元素或操作数表示 `GmemElementD` 在此特化采用 `conditional_t<is_destination_supported, ElementD, fusion::get_element_aux_t<FusionCallbacks>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L139)

<a id="type-4314ded654cc3a-32e98d"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_source_supported, ElementC, GmemElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L140)

<a id="type-4314ded654cc3a-6af7d7"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<GmemElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L143)

<a id="type-4314ded654cc3a-3fefce"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<GmemElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L144)

<a id="type-4314ded654cc3a-062186"></a> 共享内存映射 `SmemLayoutStageC` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomC{}, product_each(shape(EpilogueTile{})), conditional_t<is_m_major_C, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L155)

<a id="type-4314ded654cc3a-f4cb2d"></a> 共享内存映射 `SmemLayoutStageD` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomD{}, product_each(shape(EpilogueTile{})), conditional_t<is_m_major_D, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L157)

<a id="type-4314ded654cc3a-4c9005"></a> 共享内存映射 `SmemLayoutC` 在此特化采用 `decltype(append<3>(SmemLayoutStageC{}, Layout<Int<StagesC>, Int<StrideStageC>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L166)

<a id="type-4314ded654cc3a-0c8941"></a> 共享内存映射 `SmemLayoutD` 在此特化采用 `decltype(append<3>(SmemLayoutStageD{}, Layout<Int<ReuseSmemC ? StagesC : StagesD>, Int<StrideStageD>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L167)

<a id="type-4557408a005e68"></a> **`CollectiveEpilogue`**。

<a id="type-4557408a005e68-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L109)

<a id="type-4557408a005e68-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L112)

<a id="type-4557408a005e68-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L122)

<a id="type-4557408a005e68-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L123)

<a id="type-4557408a005e68-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L124)

<a id="type-4557408a005e68-e798d3"></a> 元素或操作数表示 `GmemElementD` 在此特化采用 `ElementD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L132)

<a id="type-4557408a005e68-143183"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>,ElementD,ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L133)

<a id="type-4557408a005e68-6af7d7"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<GmemElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L134)

<a id="type-4557408a005e68-3fefce"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<GmemElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L135)

<a id="type-4557408a005e68-062186"></a> 共享内存映射 `SmemLayoutStageC` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomC{}, product_each(shape(EpilogueTile{})), conditional_t<is_m_major_C, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L148)

<a id="type-4557408a005e68-f4cb2d"></a> 共享内存映射 `SmemLayoutStageD` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomD{}, product_each(shape(EpilogueTile{})), conditional_t<is_m_major_D, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L150)

<a id="type-4557408a005e68-4c9005"></a> 共享内存映射 `SmemLayoutC` 在此特化采用 `decltype(append<3>(SmemLayoutStageC{}, Layout<Int<StagesC>, Int<StrideStageC>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L159)

<a id="type-4557408a005e68-0c8941"></a> 共享内存映射 `SmemLayoutD` 在此特化采用 `decltype(append<3>(SmemLayoutStageD{}, Layout<Int<ReuseSmemC ? StagesC : StagesD>, Int<StrideStageD>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L160)

<a id="type-35486f86bbc9c9"></a> **`CollectiveEpilogue`**。

<a id="type-35486f86bbc9c9-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L91)

<a id="type-35486f86bbc9c9-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L95)

<a id="type-35486f86bbc9c9-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L98)

<a id="type-35486f86bbc9c9-143183"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>,ElementD,ElementC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L103)

<a id="type-35486f86bbc9c9-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L105)

<a id="type-35486f86bbc9c9-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L106)

<a id="type-35486f86bbc9c9-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L111)

<a id="type-35486f86bbc9c9-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L519)

<a id="type-7dcca6c10843c9"></a> **`CollectiveEpilogue`**。

<a id="type-7dcca6c10843c9-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L110)

<a id="type-7dcca6c10843c9-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L113)

<a id="type-7dcca6c10843c9-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L123)

<a id="type-7dcca6c10843c9-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L124)

<a id="type-7dcca6c10843c9-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L125)

<a id="type-7dcca6c10843c9-e4e6bb"></a> 元素或操作数表示 `GmemElementD` 在此特化采用 `conditional_t<is_destination_supported, ElementD, fusion::get_element_aux_t<FusionCallbacks>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L139)

<a id="type-7dcca6c10843c9-32e98d"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_source_supported, ElementC, GmemElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L140)

<a id="type-7dcca6c10843c9-6af7d7"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<GmemElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L143)

<a id="type-7dcca6c10843c9-3fefce"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<GmemElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L144)

<a id="type-7dcca6c10843c9-062186"></a> 共享内存映射 `SmemLayoutStageC` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomC{}, product_each(shape(EpilogueTile{})), conditional_t<is_m_major_C, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L155)

<a id="type-7dcca6c10843c9-f4cb2d"></a> 共享内存映射 `SmemLayoutStageD` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomD{}, product_each(shape(EpilogueTile{})), conditional_t<is_m_major_D, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L157)

<a id="type-7dcca6c10843c9-4c9005"></a> 共享内存映射 `SmemLayoutC` 在此特化采用 `decltype(append<3>(SmemLayoutStageC{}, Layout<Int<StagesC>, Int<StrideStageC>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L166)

<a id="type-7dcca6c10843c9-0c8941"></a> 共享内存映射 `SmemLayoutD` 在此特化采用 `decltype(append<3>(SmemLayoutStageD{}, Layout<Int<ReuseSmemC ? StagesC : StagesD>, Int<StrideStageD>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L167)

<a id="type-3a4f9db2bdc432"></a> **`CollectiveEpilogue`**。

<a id="type-3a4f9db2bdc432-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L109)

<a id="type-3a4f9db2bdc432-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L112)

<a id="type-3a4f9db2bdc432-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L122)

<a id="type-3a4f9db2bdc432-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L123)

<a id="type-3a4f9db2bdc432-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L124)

<a id="type-3a4f9db2bdc432-e4e6bb"></a> 元素或操作数表示 `GmemElementD` 在此特化采用 `conditional_t<is_destination_supported, ElementD, fusion::get_element_aux_t<FusionCallbacks>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L135)

<a id="type-3a4f9db2bdc432-32e98d"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_source_supported, ElementC, GmemElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L136)

<a id="type-3a4f9db2bdc432-6af7d7"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<GmemElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L139)

<a id="type-3a4f9db2bdc432-3fefce"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<GmemElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L140)

<a id="type-3a4f9db2bdc432-062186"></a> 共享内存映射 `SmemLayoutStageC` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomC{}, product_each(shape(EpilogueTile{})), conditional_t<is_m_major_C, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L151)

<a id="type-3a4f9db2bdc432-f4cb2d"></a> 共享内存映射 `SmemLayoutStageD` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomD{}, product_each(shape(EpilogueTile{})), conditional_t<is_m_major_D, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L153)

<a id="type-3a4f9db2bdc432-4c9005"></a> 共享内存映射 `SmemLayoutC` 在此特化采用 `decltype(append<3>(SmemLayoutStageC{}, Layout<Int<StagesC>, Int<StrideStageC>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L162)

<a id="type-3a4f9db2bdc432-0c8941"></a> 共享内存映射 `SmemLayoutD` 在此特化采用 `decltype(append<3>(SmemLayoutStageD{}, Layout<Int<ReuseSmemC ? StagesC : StagesD>, Int<StrideStageD>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L163)

<a id="type-2507a3b30fa189"></a> **`CollectiveEpilogue`**。

<a id="type-2507a3b30fa189-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L105)

<a id="type-2507a3b30fa189-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L108)

<a id="type-2507a3b30fa189-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L118)

<a id="type-2507a3b30fa189-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L119)

<a id="type-2507a3b30fa189-b1bcf4"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<ElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L130)

<a id="type-2507a3b30fa189-3f02e4"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<conditional_t<is_void_v<ElementC>,ElementD,ElementC>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L131)

<a id="type-11af7806af4fe0"></a> **`CollectiveEpilogue`**。

<a id="type-11af7806af4fe0-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L123)

<a id="type-11af7806af4fe0-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L124)

<a id="type-11af7806af4fe0-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L125)

<a id="type-11af7806af4fe0-e798d3"></a> 元素或操作数表示 `GmemElementD` 在此特化采用 `ElementD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L133)

<a id="type-11af7806af4fe0-143183"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>,ElementD,ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L134)

<a id="type-11af7806af4fe0-6af7d7"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<GmemElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L135)

<a id="type-11af7806af4fe0-3fefce"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<GmemElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L136)

<a id="type-11af7806af4fe0-062186"></a> 共享内存映射 `SmemLayoutStageC` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomC{}, product_each(shape(EpilogueTile{})), conditional_t<is_m_major_C, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L151)

<a id="type-11af7806af4fe0-f4cb2d"></a> 共享内存映射 `SmemLayoutStageD` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomD{}, product_each(shape(EpilogueTile{})), conditional_t<is_m_major_D, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L153)

<a id="type-11af7806af4fe0-4c9005"></a> 共享内存映射 `SmemLayoutC` 在此特化采用 `decltype(append<3>(SmemLayoutStageC{}, Layout<Int<StagesC>, Int<StrideStageC>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L162)

<a id="type-11af7806af4fe0-0c8941"></a> 共享内存映射 `SmemLayoutD` 在此特化采用 `decltype(append<3>(SmemLayoutStageD{}, Layout<Int<ReuseSmemC ? StagesC : StagesD>, Int<StrideStageD>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L163)

<a id="type-b502b27a1aacfc"></a> **`CollectiveEpilogue`**。

<a id="type-b502b27a1aacfc-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L123)

<a id="type-b502b27a1aacfc-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L124)

<a id="type-b502b27a1aacfc-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L125)

<a id="type-b502b27a1aacfc-e798d3"></a> 元素或操作数表示 `GmemElementD` 在此特化采用 `ElementD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L133)

<a id="type-b502b27a1aacfc-143183"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>,ElementD,ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L134)

<a id="type-b502b27a1aacfc-6af7d7"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<GmemElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L135)

<a id="type-b502b27a1aacfc-3fefce"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<GmemElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L136)

<a id="type-b502b27a1aacfc-062186"></a> 共享内存映射 `SmemLayoutStageC` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomC{}, product_each(shape(EpilogueTile{})), conditional_t<is_m_major_C, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L151)

<a id="type-b502b27a1aacfc-f4cb2d"></a> 共享内存映射 `SmemLayoutStageD` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomD{}, product_each(shape(EpilogueTile{})), conditional_t<is_m_major_D, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L153)

<a id="type-b502b27a1aacfc-4c9005"></a> 共享内存映射 `SmemLayoutC` 在此特化采用 `decltype(append<3>(SmemLayoutStageC{}, Layout<Int<StagesC>, Int<StrideStageC>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L162)

<a id="type-b502b27a1aacfc-0c8941"></a> 共享内存映射 `SmemLayoutD` 在此特化采用 `decltype(append<3>(SmemLayoutStageD{}, Layout<Int<ReuseSmemC ? StagesC : StagesD>, Int<StrideStageD>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L163)

<a id="type-dcf65590e258b9"></a> **`CollectiveEpilogue`**。

<a id="type-dcf65590e258b9-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L86)

<a id="type-dcf65590e258b9-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L90)

<a id="type-dcf65590e258b9-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L93)

<a id="type-dcf65590e258b9-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L96)

<a id="type-dcf65590e258b9-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L97)

<a id="type-dcf65590e258b9-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L102)

<a id="type-0098b281992231"></a> **`CollectiveEpilogue`**。

<a id="type-0098b281992231-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L105)

<a id="type-0098b281992231-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L108)

<a id="type-0098b281992231-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L118)

<a id="type-0098b281992231-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L119)

<a id="type-0098b281992231-b1bcf4"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<ElementD>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L130)

<a id="type-0098b281992231-3f02e4"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<conditional_t<is_void_v<ElementC>,ElementD,ElementC>>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L131)

<a id="type-e08b61510ec35a"></a> **`CollectiveEpilogue`**。

<a id="type-e08b61510ec35a-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L121)

<a id="type-e08b61510ec35a-143183"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>,ElementD,ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L130)

<a id="type-e08b61510ec35a-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L132)

<a id="type-e08b61510ec35a-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L133)

<a id="type-e08b61510ec35a-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L140)

<a id="type-e08b61510ec35a-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L472)

<a id="type-892845f7fa5cb5"></a> **`CollectiveEpilogue`**。

<a id="type-892845f7fa5cb5-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L121)

<a id="type-892845f7fa5cb5-143183"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>,ElementD,ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L130)

<a id="type-892845f7fa5cb5-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L132)

<a id="type-892845f7fa5cb5-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L133)

<a id="type-892845f7fa5cb5-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L140)

<a id="type-892845f7fa5cb5-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L476)

<a id="type-41aac31593b14d"></a> **`CollectiveEpilogue`**。

<a id="type-41aac31593b14d-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L110)

<a id="type-41aac31593b14d-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L113)

<a id="type-41aac31593b14d-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L123)

<a id="type-41aac31593b14d-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L124)

<a id="type-41aac31593b14d-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L125)

<a id="type-41aac31593b14d-e4e6bb"></a> 元素或操作数表示 `GmemElementD` 在此特化采用 `conditional_t<is_destination_supported, ElementD, fusion::get_element_aux_t<FusionCallbacks>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L139)

<a id="type-41aac31593b14d-32e98d"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_source_supported, ElementC, GmemElementD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L140)

<a id="type-41aac31593b14d-6af7d7"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<GmemElementD>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L143)

<a id="type-41aac31593b14d-3fefce"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<GmemElementC>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L144)

<a id="type-41aac31593b14d-062186"></a> 共享内存映射 `SmemLayoutStageC` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomC{}, product_each(shape(EpilogueTile{})), conditional_t<is_m_major_C, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L155)

<a id="type-41aac31593b14d-f4cb2d"></a> 共享内存映射 `SmemLayoutStageD` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomD{}, product_each(shape(EpilogueTile{})), conditional_t<is_m_major_D, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L157)

<a id="type-41aac31593b14d-4c9005"></a> 共享内存映射 `SmemLayoutC` 在此特化采用 `decltype(append<3>(SmemLayoutStageC{}, Layout<Int<StagesC>, Int<StrideStageC>>{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L166)

<a id="type-41aac31593b14d-0c8941"></a> 共享内存映射 `SmemLayoutD` 在此特化采用 `decltype(append<3>(SmemLayoutStageD{}, Layout<Int<ReuseSmemC ? StagesC : StagesD>, Int<StrideStageD>>{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L167)

<a id="type-27e6aa966cf63b"></a> **`CollectiveEpilogue`**。

<a id="type-27e6aa966cf63b-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L123)

<a id="type-27e6aa966cf63b-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L124)

<a id="type-27e6aa966cf63b-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L125)

<a id="type-27e6aa966cf63b-e798d3"></a> 元素或操作数表示 `GmemElementD` 在此特化采用 `ElementD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L133)

<a id="type-27e6aa966cf63b-143183"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>,ElementD,ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L134)

<a id="type-27e6aa966cf63b-6af7d7"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<GmemElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L135)

<a id="type-27e6aa966cf63b-3fefce"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<GmemElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L136)

<a id="type-27e6aa966cf63b-062186"></a> 共享内存映射 `SmemLayoutStageC` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomC{}, product_each(shape(EpilogueTile{})), conditional_t<is_m_major_C, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L152)

<a id="type-27e6aa966cf63b-f4cb2d"></a> 共享内存映射 `SmemLayoutStageD` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomD{}, product_each(shape(EpilogueTile{})), conditional_t<is_m_major_D, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L154)

<a id="type-27e6aa966cf63b-4c9005"></a> 共享内存映射 `SmemLayoutC` 在此特化采用 `decltype(append<3>(SmemLayoutStageC{}, Layout<Int<StagesC>, Int<StrideStageC>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L163)

<a id="type-27e6aa966cf63b-0c8941"></a> 共享内存映射 `SmemLayoutD` 在此特化采用 `decltype(append<3>(SmemLayoutStageD{}, Layout<Int<ReuseSmemC ? StagesC : StagesD>, Int<StrideStageD>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L164)

<a id="type-c6bb8a7ada0a6e"></a> **`CollectiveEpilogue`**。

<a id="type-c6bb8a7ada0a6e-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L110)

<a id="type-c6bb8a7ada0a6e-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L113)

<a id="type-c6bb8a7ada0a6e-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L123)

<a id="type-c6bb8a7ada0a6e-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L124)

<a id="type-c6bb8a7ada0a6e-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L125)

<a id="type-c6bb8a7ada0a6e-e4e6bb"></a> 元素或操作数表示 `GmemElementD` 在此特化采用 `conditional_t<is_destination_supported, ElementD, fusion::get_element_aux_t<FusionCallbacks>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L139)

<a id="type-c6bb8a7ada0a6e-32e98d"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_source_supported, ElementC, GmemElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L140)

<a id="type-c6bb8a7ada0a6e-6af7d7"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<GmemElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L143)

<a id="type-c6bb8a7ada0a6e-3fefce"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<GmemElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L144)

<a id="type-c6bb8a7ada0a6e-062186"></a> 共享内存映射 `SmemLayoutStageC` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomC{}, product_each(shape(EpilogueTile{})), conditional_t<is_m_major_C, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L155)

<a id="type-c6bb8a7ada0a6e-f4cb2d"></a> 共享内存映射 `SmemLayoutStageD` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomD{}, product_each(shape(EpilogueTile{})), conditional_t<is_m_major_D, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L157)

<a id="type-c6bb8a7ada0a6e-4c9005"></a> 共享内存映射 `SmemLayoutC` 在此特化采用 `decltype(append<3>(SmemLayoutStageC{}, Layout<Int<StagesC>, Int<StrideStageC>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L166)

<a id="type-c6bb8a7ada0a6e-0c8941"></a> 共享内存映射 `SmemLayoutD` 在此特化采用 `decltype(append<3>(SmemLayoutStageD{}, Layout<Int<ReuseSmemC ? StagesC : StagesD>, Int<StrideStageD>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L167)

<a id="type-0d974f583f7acd"></a> **`CollectiveEpilogue`**。

<a id="type-0d974f583f7acd-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L121)

<a id="type-0d974f583f7acd-143183"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>,ElementD,ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L130)

<a id="type-0d974f583f7acd-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L132)

<a id="type-0d974f583f7acd-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L133)

<a id="type-0d974f583f7acd-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L140)

<a id="type-0d974f583f7acd-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L472)

[返回SM100 epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
