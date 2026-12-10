# SM120 mma · 构建器与关联类型（2）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-914771d381efff"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m3_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-914771d381efff-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2565)

<a id="type-914771d381efff-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2566)

<a id="type-8e6eddab3eecc6"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m3_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-8e6eddab3eecc6-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2565)

<a id="type-8e6eddab3eecc6-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2566)

<a id="type-b68762f2cc92e6"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m3_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-b68762f2cc92e6-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2671)

<a id="type-b68762f2cc92e6-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2672)

<a id="type-7553749c2ecf51"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m3_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-7553749c2ecf51-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2671)

<a id="type-7553749c2ecf51-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2672)

<a id="type-1ce6faf8885b10"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m3_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-1ce6faf8885b10-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2724)

<a id="type-1ce6faf8885b10-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2725)

<a id="type-90f7bf198003f6"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m3_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-90f7bf198003f6-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2724)

<a id="type-90f7bf198003f6-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2725)

<a id="type-162c75b7f55965"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e3m2_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-162c75b7f55965-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2247)

<a id="type-162c75b7f55965-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2248)

<a id="type-0fff4996f878f6"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e3m2_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-0fff4996f878f6-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2247)

<a id="type-0fff4996f878f6-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2248)

<a id="type-08e045d44cd0d9"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e3m2_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-08e045d44cd0d9-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2353)

<a id="type-08e045d44cd0d9-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2354)

<a id="type-1eb21b3fecb10d"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e3m2_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-1eb21b3fecb10d-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2353)

<a id="type-1eb21b3fecb10d-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2354)

<a id="type-2990f97d44a7cf"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e3m2_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-2990f97d44a7cf-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2300)

<a id="type-2990f97d44a7cf-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2301)

<a id="type-2042e04bb1c832"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e3m2_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-2042e04bb1c832-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2300)

<a id="type-2042e04bb1c832-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2301)

<a id="type-b37b45af6133f0"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e3m2_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-b37b45af6133f0-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2406)

<a id="type-b37b45af6133f0-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2407)

<a id="type-cff063b9781c42"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e3m2_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-cff063b9781c42-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2406)

<a id="type-cff063b9781c42-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2407)

<a id="type-2cee9f1a15d286"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e3m2_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-2cee9f1a15d286-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2459)

<a id="type-2cee9f1a15d286-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2460)

<a id="type-711ec8fcbe5498"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e3m2_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-711ec8fcbe5498-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2459)

<a id="type-711ec8fcbe5498-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2460)

<a id="type-302ea484c7e051"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e4m3_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-302ea484c7e051-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2777)

<a id="type-302ea484c7e051-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2778)

<a id="type-6b96f83df15ab3"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e4m3_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-6b96f83df15ab3-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2777)

<a id="type-6b96f83df15ab3-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2778)

<a id="type-2b7a4a0541b51c"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e4m3_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-2b7a4a0541b51c-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2883)

<a id="type-2b7a4a0541b51c-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2884)

<a id="type-ae4c2d6ff5a1aa"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e4m3_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-ae4c2d6ff5a1aa-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2883)

<a id="type-ae4c2d6ff5a1aa-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2884)

<a id="type-c3aeaf67133c58"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e4m3_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-c3aeaf67133c58-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2830)

<a id="type-c3aeaf67133c58-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2831)

<a id="type-63b8946ef86a25"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e4m3_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-63b8946ef86a25-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2830)

<a id="type-63b8946ef86a25-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2831)

<a id="type-558841bdfc42ff"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e4m3_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-558841bdfc42ff-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2936)

<a id="type-558841bdfc42ff-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2937)

<a id="type-3856e3b6f6f40a"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e4m3_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-3856e3b6f6f40a-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2936)

<a id="type-3856e3b6f6f40a-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2937)

<a id="type-ab3268780a67ba"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e4m3_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-ab3268780a67ba-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2989)

<a id="type-ab3268780a67ba-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2990)

<a id="type-be132c534f8057"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e4m3_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-be132c534f8057-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2989)

<a id="type-be132c534f8057-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2990)

<a id="type-a5489946c18370"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e5m2_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-a5489946c18370-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L3042)

<a id="type-a5489946c18370-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L3043)

<a id="type-3f67e5f46681db"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e5m2_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-3f67e5f46681db-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L3042)

<a id="type-3f67e5f46681db-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L3043)

<a id="type-b8e67fd33bd7d7"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e5m2_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-b8e67fd33bd7d7-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L3148)

<a id="type-b8e67fd33bd7d7-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L3149)

<a id="type-115a5416697a12"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e5m2_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-115a5416697a12-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L3148)

<a id="type-115a5416697a12-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L3149)

<a id="type-2f3a1cfc617fe3"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e5m2_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-2f3a1cfc617fe3-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L3095)

<a id="type-2f3a1cfc617fe3-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L3096)

<a id="type-68972fddd5cd99"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e5m2_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-68972fddd5cd99-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L3095)

<a id="type-68972fddd5cd99-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L3096)

<a id="type-d26da4ecae9e9f"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e5m2_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-d26da4ecae9e9f-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L3201)

<a id="type-d26da4ecae9e9f-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L3202)

<a id="type-0f0a9aca02e847"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e5m2_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-0f0a9aca02e847-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L3201)

<a id="type-0f0a9aca02e847-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L3202)

<a id="type-151c3e2e6254ec"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e5m2_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-151c3e2e6254ec-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L3254)

<a id="type-151c3e2e6254ec-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L3255)

<a id="type-32c9075dc47afd"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e5m2_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-32c9075dc47afd-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L3254)

<a id="type-32c9075dc47afd-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L3255)

[返回SM120 mma 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-cbf3e554d)
