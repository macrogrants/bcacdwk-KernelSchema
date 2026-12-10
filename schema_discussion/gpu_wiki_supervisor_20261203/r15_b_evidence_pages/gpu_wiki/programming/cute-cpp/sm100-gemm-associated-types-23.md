# SM100 gemm · 构建器与关联类型（23）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-e849bcbd62be7a"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_f32_f32_256x128x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e849bcbd62be7a-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L377)

<a id="type-1b1e3e32daee32"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_f32_f32_256x192x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-1b1e3e32daee32-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L419)

<a id="type-361c5bbd57d493"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_f32_f32_256x192x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-361c5bbd57d493-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L419)

<a id="type-cdb8547a2f6353"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_f32_f32_256x256x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-cdb8547a2f6353-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L461)

<a id="type-0370ea62e5d6f0"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_f32_f32_256x256x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0370ea62e5d6f0-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L461)

<a id="type-d6dc6a0aa356b9"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_f32_f32_256x256x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d6dc6a0aa356b9-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L503)

<a id="type-dec7bdcdc79a4b"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_f32_f32_256x256x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-dec7bdcdc79a4b-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L503)

<a id="type-e5997fe23e3beb"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_f32_f32_256x64x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e5997fe23e3beb-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L251)

<a id="type-f8ab68727a470e"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_f32_f32_256x64x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f8ab68727a470e-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L251)

<a id="type-390db15beca1cc"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_f32_f32_256x64x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-390db15beca1cc-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L293)

<a id="type-62f13693926aef"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_f32_f32_256x64x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-62f13693926aef-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L293)

<a id="type-1691f6e71675fa"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_128x128x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-1691f6e71675fa-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L730)

<a id="type-02a2ae1813dc40"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_128x128x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-02a2ae1813dc40-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L730)

<a id="type-a73f9394ff8ecb"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_128x192x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a73f9394ff8ecb-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L772)

<a id="type-70a1d4e665c039"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_128x192x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-70a1d4e665c039-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L772)

<a id="type-552416851d4778"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_128x256x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-552416851d4778-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L814)

<a id="type-ac46deb4ef4366"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_128x256x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-ac46deb4ef4366-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L814)

<a id="type-e7f90f21b3ee28"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_128x64x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e7f90f21b3ee28-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L688)

<a id="type-b3c4ce849a2ea3"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_128x64x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b3c4ce849a2ea3-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L688)

<a id="type-ec1cbf6ac7be3d"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_256x128x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-ec1cbf6ac7be3d-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L940)

<a id="type-46cd161688df7e"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_256x128x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-46cd161688df7e-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L940)

<a id="type-3484c8c5d39210"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_256x128x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-3484c8c5d39210-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L982)

<a id="type-10e90795ec48ae"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_256x128x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-10e90795ec48ae-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L982)

<a id="type-0fe6560e0614d1"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_256x192x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0fe6560e0614d1-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L1024)

<a id="type-55dcabaa779dd5"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_256x192x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-55dcabaa779dd5-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L1024)

<a id="type-f5ee99804b3f07"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_256x256x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f5ee99804b3f07-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L1108)

<a id="type-7d4e61f39fe37b"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_256x256x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-7d4e61f39fe37b-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L1108)

<a id="type-d4e856800768bb"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_256x256x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d4e856800768bb-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L1066)

<a id="type-832296219518b5"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_256x256x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-832296219518b5-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L1066)

<a id="type-82b0b99e2c473f"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_256x64x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-82b0b99e2c473f-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L856)

<a id="type-ccd946f6059c95"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_256x64x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-ccd946f6059c95-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L856)

<a id="type-acc3130848eed5"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_256x64x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-acc3130848eed5-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L898)

<a id="type-4c95f1965c0b9a"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_e4m3_256x64x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4c95f1965c0b9a-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f8_qmma.cu#L898)

<a id="type-64bf680105cd69"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_128x128x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-64bf680105cd69-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L730)

<a id="type-517759177483da"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_128x128x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-517759177483da-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L730)

<a id="type-1cc7b0177f18d9"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_128x192x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-1cc7b0177f18d9-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L772)

<a id="type-1896dcc6c9732a"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_128x192x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-1896dcc6c9732a-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L772)

<a id="type-c636f477489501"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_128x256x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c636f477489501-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L814)

<a id="type-e56731b517e112"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_128x256x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e56731b517e112-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L814)

<a id="type-67be25fd112075"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_128x64x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-67be25fd112075-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L688)

<a id="type-7ebc4644ccd090"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_128x64x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-7ebc4644ccd090-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L688)

<a id="type-693fdfbac7689b"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_256x128x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-693fdfbac7689b-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L940)

<a id="type-efb4934f6fb817"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_256x128x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-efb4934f6fb817-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L940)

<a id="type-b78bb3b2585802"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_256x128x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b78bb3b2585802-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L982)

<a id="type-20afc97a851b28"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_256x128x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-20afc97a851b28-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L982)

<a id="type-f30578bf3449ed"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_256x192x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f30578bf3449ed-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L1024)

<a id="type-995d69ff4ea9c5"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_256x192x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-995d69ff4ea9c5-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L1024)

<a id="type-4c75cb4a647d2d"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_256x256x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4c75cb4a647d2d-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L1108)

<a id="type-88f7b84ed6d220"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_256x256x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-88f7b84ed6d220-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L1108)

<a id="type-c59890e209e9cd"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_256x256x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c59890e209e9cd-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L1066)

<a id="type-d87e1b2a702e09"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_256x256x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d87e1b2a702e09-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L1066)

<a id="type-c30474c4a1a272"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_256x64x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c30474c4a1a272-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L856)

<a id="type-9e41d385c035db"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_256x64x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-9e41d385c035db-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L856)

<a id="type-2e98c180c936f8"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_256x64x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-2e98c180c936f8-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L898)

<a id="type-adef1ada7332a3"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_256x64x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-adef1ada7332a3-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f16_f16_qmma.cu#L898)

<a id="type-d3f98339e4c1a4"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_128x128x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d3f98339e4c1a4-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L728)

<a id="type-61cd717c07f280"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_128x128x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-61cd717c07f280-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L728)

<a id="type-3fc1a3cef1160b"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_128x192x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-3fc1a3cef1160b-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L770)

<a id="type-385d4d4afd6be4"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_128x192x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-385d4d4afd6be4-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L770)

<a id="type-9bdf0db211c2fb"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_128x256x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-9bdf0db211c2fb-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L812)

<a id="type-63a855b6e9f451"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_128x256x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-63a855b6e9f451-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L812)

<a id="type-f2dbb2449ab57d"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_128x64x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f2dbb2449ab57d-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L686)

<a id="type-600eef7e4f1dd4"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_128x64x128_1x1x1_0_tnn_align32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-600eef7e4f1dd4-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L686)

<a id="type-41cacc5898ac2d"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_256x128x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-41cacc5898ac2d-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L938)

<a id="type-3152f1b5d539f5"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_256x128x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-3152f1b5d539f5-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L938)

<a id="type-e19166e0e29c18"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_256x128x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e19166e0e29c18-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L980)

<a id="type-4fead9db0be5d0"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_256x128x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4fead9db0be5d0-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L980)

<a id="type-f9ea12843a6e8c"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_256x192x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f9ea12843a6e8c-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L1022)

<a id="type-94d5f00bb44731"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_256x192x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-94d5f00bb44731-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L1022)

<a id="type-fa475fac160e50"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_256x256x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-fa475fac160e50-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L1106)

<a id="type-5ea22c4747fa73"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_256x256x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-5ea22c4747fa73-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L1106)

<a id="type-296681e7d65509"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_256x256x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-296681e7d65509-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L1064)

<a id="type-91437e58570bb2"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_256x256x256_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-91437e58570bb2-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L1064)

<a id="type-52861940b8f35f"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_256x64x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-52861940b8f35f-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L854)

<a id="type-4d2b017606ac35"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_256x64x128_2x1x1_0_tnn_align32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4d2b017606ac35-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f8_f8_f32_f32_f32_qmma.cu#L854)

[返回SM100 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
