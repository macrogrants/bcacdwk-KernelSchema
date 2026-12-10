# SM120 gemm · 构建器与关联类型（2）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-80451afd24f368"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m1_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-80451afd24f368-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2035)

<a id="type-80451afd24f368-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2036)

<a id="type-300200b4083b99"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m1_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-300200b4083b99-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2141)

<a id="type-300200b4083b99-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2142)

<a id="type-e6128ed7b7d64d"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m1_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-e6128ed7b7d64d-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2194)

<a id="type-e6128ed7b7d64d-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2195)

<a id="type-c2a1d31c3a0bd4"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m3_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-c2a1d31c3a0bd4-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2512)

<a id="type-c2a1d31c3a0bd4-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2513)

<a id="type-8dc2c8b480816d"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m3_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-8dc2c8b480816d-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2618)

<a id="type-8dc2c8b480816d-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2619)

<a id="type-7592af23854e22"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m3_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-7592af23854e22-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2565)

<a id="type-7592af23854e22-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2566)

<a id="type-31637a58410e2e"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m3_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-31637a58410e2e-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2671)

<a id="type-31637a58410e2e-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2672)

<a id="type-f88d0afb05dc92"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m3_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-f88d0afb05dc92-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2724)

<a id="type-f88d0afb05dc92-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2725)

<a id="type-f4d2081f2c5784"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e3m2_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-f4d2081f2c5784-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2247)

<a id="type-f4d2081f2c5784-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2248)

<a id="type-23f95c0a84e2fd"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e3m2_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-23f95c0a84e2fd-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2353)

<a id="type-23f95c0a84e2fd-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2354)

<a id="type-7acb678fc93108"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e3m2_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-7acb678fc93108-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2300)

<a id="type-7acb678fc93108-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2301)

<a id="type-cd388c33cd1c81"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e3m2_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-cd388c33cd1c81-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2406)

<a id="type-cd388c33cd1c81-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2407)

<a id="type-870c8b953f7134"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e3m2_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-870c8b953f7134-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2459)

<a id="type-870c8b953f7134-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2460)

<a id="type-7def0aaf8a4acd"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e4m3_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-7def0aaf8a4acd-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2777)

<a id="type-7def0aaf8a4acd-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2778)

<a id="type-e7f351d50e10b2"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e4m3_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-e7f351d50e10b2-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2883)

<a id="type-e7f351d50e10b2-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2884)

<a id="type-578e773c64534c"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e4m3_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-578e773c64534c-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2830)

<a id="type-578e773c64534c-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2831)

<a id="type-70d153f80c6c1b"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e4m3_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-70d153f80c6c1b-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2936)

<a id="type-70d153f80c6c1b-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2937)

<a id="type-692730e059701e"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e4m3_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-692730e059701e-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2989)

<a id="type-692730e059701e-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2990)

<a id="type-5e486ebe98af78"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e5m2_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-5e486ebe98af78-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L3042)

<a id="type-5e486ebe98af78-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L3043)

<a id="type-a14af3236cedfd"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e5m2_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-a14af3236cedfd-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L3148)

<a id="type-a14af3236cedfd-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L3149)

<a id="type-c21b6f197d3030"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e5m2_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-c21b6f197d3030-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L3095)

<a id="type-c21b6f197d3030-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L3096)

<a id="type-07c4d2a9235996"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e5m2_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-07c4d2a9235996-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L3201)

<a id="type-07c4d2a9235996-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L3202)

<a id="type-103dd024753f14"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e5m2_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-103dd024753f14-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L3254)

<a id="type-103dd024753f14-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L3255)

<a id="type-4e0caef7db7dfc"></a> **`SMTypeAdapter`**。条件 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。

<a id="type-4e0caef7db7dfc-87c093"></a> 元素或操作数表示 `OutElementType` 在此特化采用 `typename flashinfer::cutlass_dtype<T>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm120.h#L220)

<a id="type-4e0caef7db7dfc-f742b7"></a> `CTAShape` 的形状在该实例绑定为 `Shape<Int<CTA_M_>, Int<CTA_N_>, Int<CTA_K_>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm120.h#L221)

<a id="type-4e0caef7db7dfc-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm120.h#L243)

<a id="type-4e0caef7db7dfc-ee5039"></a> `ThreadBlockShape` 的形状在该实例绑定为 `Shape<Int<CTA_M_>, Int<CTA_N_>, Int<CTA_K_>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm120.h#L246)

<a id="type-4e0caef7db7dfc-8eb1eb"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `gemm::StaticPersistentScheduler`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm120.h#L265)

<a id="type-4e0caef7db7dfc-01cdf5"></a> 最终 kernel 类型 `GemmKernelDefault` 在此特化采用 `\ gemm::kernel::GemmUniversal<Shape<int, int, int, int>, CollectiveMainloop, \ CollectiveEpilogue, TileSchedulerTag>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm120.h#L268)

<a id="type-4e0caef7db7dfc-c91640"></a> 最终 kernel 类型 `GemmKernelStreamK` 在此特化采用 `\ gemm::kernel::GemmUniversal<Shape<int, int, int, int>, CollectiveMainloop, \ CollectiveEpilogue, gemm::StreamKScheduler>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm120.h#L273)

<a id="type-e5d6d58f567982"></a> **`SMTypeAdapter<_1SM>`**。

<a id="type-e5d6d58f567982-8d3de4"></a> `AtomThrShape` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm120.h#L62)

<a id="type-e5d6d58f567982-6ff65b"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmNvf4Sm100`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm120.h#L64)

<a id="type-7136161d520b98"></a> **`SMTypeAdapter<_2SM>`**。

<a id="type-7136161d520b98-2a3505"></a> `AtomThrShape` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm120.h#L70)

<a id="type-7136161d520b98-db616e"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmNvf4Sm100`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm120.h#L72)

<a id="type-c89b637ae544b2"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-c89b637ae544b2-c82f64"></a> 主循环路径 `MainloopPipelineStorageMK` 随 `CollectiveMainloop` 的关联类型 `PipelineStorageMK` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L159)

<a id="type-c89b637ae544b2-8b1724"></a> 主循环路径 `MainloopPipelineStorageNK` 随 `CollectiveMainloop` 的关联类型 `PipelineStorageNK` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L160)

<a id="type-f448826ebc8c02"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-f448826ebc8c02-c82f64"></a> 主循环路径 `MainloopPipelineStorageMK` 随 `CollectiveMainloop` 的关联类型 `PipelineStorageMK` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L159)

<a id="type-f448826ebc8c02-8b1724"></a> 主循环路径 `MainloopPipelineStorageNK` 随 `CollectiveMainloop` 的关联类型 `PipelineStorageNK` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L160)

<a id="type-bc877612165310"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-bc877612165310-c82f64"></a> 主循环路径 `MainloopPipelineStorageMK` 随 `CollectiveMainloop` 的关联类型 `PipelineStorageMK` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L159)

<a id="type-bc877612165310-8b1724"></a> 主循环路径 `MainloopPipelineStorageNK` 随 `CollectiveMainloop` 的关联类型 `PipelineStorageNK` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L160)

<a id="type-f1ffe2394e88d9"></a> **`SharedStorage::TensorStorage`**。

<a id="type-f1ffe2394e88d9-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L172)

<a id="type-f1ffe2394e88d9-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L173)

<a id="type-6bbdf12f1fab59"></a> **`SharedStorage::TensorStorage`**。

<a id="type-6bbdf12f1fab59-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L172)

<a id="type-6bbdf12f1fab59-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L173)

<a id="type-7e34ebd19c131d"></a> **`SharedStorage::TensorStorage`**。

<a id="type-7e34ebd19c131d-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L172)

<a id="type-7e34ebd19c131d-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L173)

<a id="type-40f67913ac9a04"></a> **`Sm12xOnly`**。条件 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。

<a id="type-40f67913ac9a04-4136be"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `\ Sm12xOnly<gemm::kernel::GemmUniversal<Shape<int, int, int, int>, \ CollectiveMainloop, CollectiveEpilogue, \ gemm::PersistentScheduler>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm120.h#L141)

<a id="type-40f67913ac9a04-ccd806"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `\ typename Gemm::GemmKernel::CollectiveMainloop::Sm1xxBlkScaledConfig`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm120.h#L153)

<a id="type-40f67913ac9a04-e1c467"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm120.h#L157)

<a id="type-40f67913ac9a04-f140cc"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm120.h#L158)

<a id="type-40f67913ac9a04-ad198b"></a> 元素或操作数表示 `ElementOutput__` 在此特化采用 `\ typename platform::conditional<platform::is_same<T, half>::value, \ half_t, T>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm120.h#L209)

<a id="type-40f67913ac9a04-d38a32"></a> 元素或操作数表示 `ElementOutput_` 在此特化采用 `typename platform::conditional< \ platform::is_same<ElementOutput__, float>::value, float, ElementOutput__>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm120.h#L212)

<a id="type-40f67913ac9a04-6cbfed"></a> 元素或操作数表示 `ElementOutput` 在此特化采用 `typename platform::conditional< \ platform::is_same<ElementOutput_, SafeBF16Sm120>::value, bfloat16_t, \ ElementOutput_>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm120.h#L214)

<a id="type-41011a4d318850"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-41011a4d318850-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L100)

<a id="type-41011a4d318850-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L108)

<a id="type-5d6e5233767d26"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-5d6e5233767d26-d3a672"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::PersistentScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_narrow_output.cu#L121)

<a id="type-5d6e5233767d26-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_narrow_output.cu#L128)

<a id="type-79ecfc472f492d"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-79ecfc472f492d-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L104)

<a id="type-79ecfc472f492d-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L112)

<a id="type-861c4936deae7e"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-861c4936deae7e-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8_f6_f32_tensor_op.cu#L104)

<a id="type-861c4936deae7e-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8_f6_f32_tensor_op.cu#L112)

<a id="type-b6e2a78e4c2472"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-b6e2a78e4c2472-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L104)

<a id="type-b6e2a78e4c2472-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L112)

<a id="type-896ea054cc02c9"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-896ea054cc02c9-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32.cu#L106)

<a id="type-896ea054cc02c9-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32.cu#L113)

<a id="type-91f3d45322c1fd"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-91f3d45322c1fd-525d57"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `gemm::PersistentScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f16.cu#L105)

<a id="type-91f3d45322c1fd-a28637"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileSchedulerTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f16.cu#L106)

<a id="type-91f3d45322c1fd-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f16.cu#L113)

<a id="type-26a154e1742718"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-26a154e1742718-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f32_tensor_op.cu#L100)

<a id="type-26a154e1742718-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f32_tensor_op.cu#L108)

<a id="type-bf922a48e2b0a3"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-bf922a48e2b0a3-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op.cu#L100)

<a id="type-bf922a48e2b0a3-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op.cu#L108)

<a id="type-6c487353b8dfe9"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-6c487353b8dfe9-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L105)

<a id="type-6c487353b8dfe9-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L112)

<a id="type-d9a9eac55dba66"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-d9a9eac55dba66-9f9528"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L138)

<a id="type-d9a9eac55dba66-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L147)

<a id="type-d785463c8a60f8"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-d785463c8a60f8-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f16_tensor_op.cu#L101)

<a id="type-d785463c8a60f8-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f16_tensor_op.cu#L109)

<a id="type-6bb30f92fa17a5"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-6bb30f92fa17a5-525d57"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `gemm::PersistentScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f16.cu#L105)

<a id="type-6bb30f92fa17a5-a28637"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileSchedulerTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f16.cu#L106)

<a id="type-6bb30f92fa17a5-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f16.cu#L113)

<a id="type-dae6e80c2f853b"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-dae6e80c2f853b-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32.cu#L106)

<a id="type-dae6e80c2f853b-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32.cu#L113)

<a id="type-1e61615d0c0875"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-1e61615d0c0875-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f16_tensor_op.cu#L101)

<a id="type-1e61615d0c0875-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f16_tensor_op.cu#L109)

<a id="type-2349511a0d2f5b"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-2349511a0d2f5b-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f16_tensor_op.cu#L101)

<a id="type-2349511a0d2f5b-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f16_tensor_op.cu#L109)

<a id="type-6e620d3f589ba9"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-6e620d3f589ba9-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f16_tensor_op.cu#L101)

<a id="type-6e620d3f589ba9-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f16_tensor_op.cu#L109)

<a id="type-0b3618e4fc89e6"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-0b3618e4fc89e6-5232d0"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L104)

<a id="type-0b3618e4fc89e6-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L114)

<a id="type-b8a70f404bc6cc"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-b8a70f404bc6cc-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f32_tensor_op.cu#L100)

<a id="type-b8a70f404bc6cc-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f32_tensor_op.cu#L108)

<a id="type-17cbfd63941c35"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-17cbfd63941c35-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L105)

<a id="type-17cbfd63941c35-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L112)

<a id="type-a3c8c8afef8a30"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-a3c8c8afef8a30-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f16_tensor_op.cu#L101)

<a id="type-a3c8c8afef8a30-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f16_tensor_op.cu#L109)

<a id="type-3d7aecee8ec5eb"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-3d7aecee8ec5eb-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf6_mxf8_f32_f32.cu#L105)

<a id="type-3d7aecee8ec5eb-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf6_mxf8_f32_f32.cu#L112)

<a id="type-3dfac49debe67d"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-3dfac49debe67d-5232d0"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L100)

<a id="type-3dfac49debe67d-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L109)

<a id="type-3c95632e5d1ba5"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-3c95632e5d1ba5-5232d0"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L100)

<a id="type-3c95632e5d1ba5-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L109)

<a id="type-b47ad57f2eaed3"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-b47ad57f2eaed3-525d57"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `gemm::PersistentScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16.cu#L105)

<a id="type-b47ad57f2eaed3-a28637"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileSchedulerTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16.cu#L106)

<a id="type-b47ad57f2eaed3-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16.cu#L113)

<a id="type-69270b004b5684"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-69270b004b5684-d3a672"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::PersistentScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_narrow_output.cu#L121)

<a id="type-69270b004b5684-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_narrow_output.cu#L128)

<a id="type-03a757330cd443"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-03a757330cd443-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8_f6_f32_tensor_op.cu#L104)

<a id="type-03a757330cd443-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8_f6_f32_tensor_op.cu#L112)

<a id="type-d39cd2fe16b068"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-d39cd2fe16b068-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf6_mxf8_f32_f32.cu#L105)

<a id="type-d39cd2fe16b068-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf6_mxf8_f32_f32.cu#L112)

<a id="type-141b808bf91db4"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-141b808bf91db4-9f9528"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L138)

<a id="type-141b808bf91db4-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L147)

<a id="type-0525de671cfc4b"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-0525de671cfc4b-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L105)

<a id="type-0525de671cfc4b-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L112)

<a id="type-12b196477b46d3"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-12b196477b46d3-525d57"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `gemm::PersistentScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16.cu#L105)

<a id="type-12b196477b46d3-a28637"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileSchedulerTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16.cu#L106)

<a id="type-12b196477b46d3-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16.cu#L113)

<a id="type-fca2d5e909fcff"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-fca2d5e909fcff-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op.cu#L100)

<a id="type-fca2d5e909fcff-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op.cu#L108)

<a id="type-680cd525e84b96"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-680cd525e84b96-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f6_f4_f32_tensor_op.cu#L103)

<a id="type-680cd525e84b96-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f6_f4_f32_tensor_op.cu#L111)

<a id="type-588e655a2d7b79"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-588e655a2d7b79-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L120)

<a id="type-588e655a2d7b79-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L128)

<a id="type-918cfb76666897"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-918cfb76666897-5232d0"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_stream_k.cu#L105)

<a id="type-918cfb76666897-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_stream_k.cu#L113)

<a id="type-febe70869d7990"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-febe70869d7990-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f6_f4_f32_tensor_op.cu#L103)

<a id="type-febe70869d7990-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f6_f4_f32_tensor_op.cu#L111)

<a id="type-5c959ef5491b87"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-5c959ef5491b87-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L100)

<a id="type-5c959ef5491b87-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L108)

<a id="type-aa7991fb4ecb58"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-aa7991fb4ecb58-5232d0"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L104)

<a id="type-aa7991fb4ecb58-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L114)

<a id="type-79862ed40f235a"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-79862ed40f235a-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L120)

<a id="type-79862ed40f235a-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L128)

<a id="type-3e1622a2ab679c"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-3e1622a2ab679c-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f16_tensor_op.cu#L101)

<a id="type-3e1622a2ab679c-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f16_tensor_op.cu#L109)

<a id="type-1fa5f396aa5161"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-1fa5f396aa5161-5232d0"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_stream_k.cu#L105)

<a id="type-1fa5f396aa5161-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_stream_k.cu#L113)

<a id="type-6cb49a9b1c5ded"></a> **`group_gemm`**。条件 `编译分支 FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM120_CUH_`。

<a id="type-6cb49a9b1c5ded-81fb75"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `std::conditional_t<SwapAB, DTypeSFB, DTypeSFA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L153)

<a id="type-6cb49a9b1c5ded-0fe4b8"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `std::conditional_t<SwapAB, DTypeSFA, DTypeSFB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L156)

<a id="type-6cb49a9b1c5ded-d46f19"></a> 元素或操作数表示 `ElementAMainloop` 在此特化采用 `tuple<ElementA, ElementSFA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L168)

<a id="type-6cb49a9b1c5ded-6e791a"></a> 元素或操作数表示 `ElementBMainloop` 在此特化采用 `tuple<ElementB, ElementSFB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L169)

<a id="type-6cb49a9b1c5ded-be6c77"></a> `ThreadBlockShape` 的形状在该实例绑定为 `Shape<Int<TileM>, Int<TileN>, Int<TileK>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L177)

<a id="type-6cb49a9b1c5ded-90619e"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::collective::KernelScheduleAuto`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L183)

<a id="type-6cb49a9b1c5ded-ec6c1f"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `\ CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L191)

<a id="type-6cb49a9b1c5ded-9635cf"></a> 缩放表示 `ScaleConfig` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `Sm1xxBlkScaledConfig` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L197)

<a id="type-6cb49a9b1c5ded-c90990"></a> 坐标到存储偏移的映射 `LayoutSFA` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L198)

<a id="type-6cb49a9b1c5ded-349fe0"></a> 坐标到存储偏移的映射 `LayoutSFB` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L199)

[返回SM120 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-cbf3e554d)
