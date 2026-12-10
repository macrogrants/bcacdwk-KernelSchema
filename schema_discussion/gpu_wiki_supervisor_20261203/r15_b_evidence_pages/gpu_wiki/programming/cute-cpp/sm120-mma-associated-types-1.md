# SM120 mma · 构建器与关联类型（1）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-e76b36399e5a2b"></a> **`MMA_Traits<SM120::BLOCKSCALED::SM120_16x8x32_TN_VS<a_type, b_type, c_type, sf_type, VS>>`**。

<a id="type-e76b36399e5a2b-9dbc09"></a> 坐标到存储偏移的映射 `SFALayout` 在此特化采用 `Layout<Shape <Shape <_2,_2,_8>,_32>,`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm120.hpp#L194)

<a id="type-e76b36399e5a2b-58c791"></a> 坐标到存储偏移的映射 `SFBLayout` 在此特化采用 `Layout<Shape <Shape <_4,_8>,_32>,`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm120.hpp#L197)

<a id="type-1e355639fcc6f5"></a> **`MMA_Traits<SM120::BLOCKSCALED::SM120_16x8x64_TN_VS<a_type, b_type, c_type, sf_type, VS>>`**。

<a id="type-1e355639fcc6f5-38d521"></a> 坐标到存储偏移的映射 `SFALayout` 在此特化采用 `Layout<Shape <Shape <_2,_2,_8>,_64>,`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm120.hpp#L158)

<a id="type-1e355639fcc6f5-8a5ad2"></a> 坐标到存储偏移的映射 `SFBLayout` 在此特化采用 `Layout<Shape <Shape <_4,_8>,_64>,`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm120.hpp#L161)

<a id="type-3c5c132d6501fe"></a> **`MMA_Traits<SM120::BLOCKSCALED::SPARSE::SM120_SPARSE_16x8x128_TN_VS<a_type, b_type, c_type, sf_type, VS>>`**。

<a id="type-3c5c132d6501fe-ea7690"></a> `SFALayout` 的坐标映射在该实例绑定为 `Layout<Shape <Shape <_2,_2,_8>,_128>, Stride<Stride<_8,_0,_1>, _16>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm120_sparse.hpp#L259)

<a id="type-3c5c132d6501fe-57040d"></a> `SFBLayout` 的坐标映射在该实例绑定为 `Layout<Shape <Shape <_4,_8>,_128>, Stride<Stride<_0,_1>, _8>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm120_sparse.hpp#L262)

<a id="type-57c6651468fb31"></a> **`SM120_16x8x32_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-57c6651468fb31-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L1789)

<a id="type-57c6651468fb31-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L1790)

<a id="type-ea888e7a4f9b6c"></a> **`SM120_16x8x32_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-ea888e7a4f9b6c-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1789)

<a id="type-ea888e7a4f9b6c-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1790)

<a id="type-aeb1bcd6e83a2b"></a> **`SM120_16x8x32_TN_VS<float_e2m1_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-aeb1bcd6e83a2b-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L1895)

<a id="type-aeb1bcd6e83a2b-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L1896)

<a id="type-5ac1fd4a37a488"></a> **`SM120_16x8x32_TN_VS<float_e2m1_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-5ac1fd4a37a488-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1895)

<a id="type-5ac1fd4a37a488-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1896)

<a id="type-407d4aebdd9143"></a> **`SM120_16x8x32_TN_VS<float_e2m1_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-407d4aebdd9143-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L1842)

<a id="type-407d4aebdd9143-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L1843)

<a id="type-7d0b51b6f8f735"></a> **`SM120_16x8x32_TN_VS<float_e2m1_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-7d0b51b6f8f735-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1842)

<a id="type-7d0b51b6f8f735-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1843)

<a id="type-f33ad854a3267c"></a> **`SM120_16x8x32_TN_VS<float_e2m1_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-f33ad854a3267c-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L1948)

<a id="type-f33ad854a3267c-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L1949)

<a id="type-dda8908c37a359"></a> **`SM120_16x8x32_TN_VS<float_e2m1_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-dda8908c37a359-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1948)

<a id="type-dda8908c37a359-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1949)

<a id="type-6c86be8cbaae1c"></a> **`SM120_16x8x32_TN_VS<float_e2m1_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-6c86be8cbaae1c-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2001)

<a id="type-6c86be8cbaae1c-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2002)

<a id="type-97964e498dbd58"></a> **`SM120_16x8x32_TN_VS<float_e2m1_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-97964e498dbd58-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2001)

<a id="type-97964e498dbd58-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2002)

<a id="type-5177e49dced704"></a> **`SM120_16x8x32_TN_VS<float_e2m3_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-5177e49dced704-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2319)

<a id="type-5177e49dced704-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2320)

<a id="type-3ff41a6682743c"></a> **`SM120_16x8x32_TN_VS<float_e2m3_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-3ff41a6682743c-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2319)

<a id="type-3ff41a6682743c-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2320)

<a id="type-e3a6bb3e22a795"></a> **`SM120_16x8x32_TN_VS<float_e2m3_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-e3a6bb3e22a795-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2425)

<a id="type-e3a6bb3e22a795-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2426)

<a id="type-ab573e8290a68b"></a> **`SM120_16x8x32_TN_VS<float_e2m3_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-ab573e8290a68b-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2425)

<a id="type-ab573e8290a68b-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2426)

<a id="type-e8df50c7da986c"></a> **`SM120_16x8x32_TN_VS<float_e2m3_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-e8df50c7da986c-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2372)

<a id="type-e8df50c7da986c-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2373)

<a id="type-66107651c7d501"></a> **`SM120_16x8x32_TN_VS<float_e2m3_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-66107651c7d501-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2372)

<a id="type-66107651c7d501-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2373)

<a id="type-88311d1c46a16b"></a> **`SM120_16x8x32_TN_VS<float_e2m3_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-88311d1c46a16b-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2478)

<a id="type-88311d1c46a16b-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2479)

<a id="type-1845f996ec2072"></a> **`SM120_16x8x32_TN_VS<float_e2m3_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-1845f996ec2072-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2478)

<a id="type-1845f996ec2072-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2479)

<a id="type-395d3e446cbcd7"></a> **`SM120_16x8x32_TN_VS<float_e2m3_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-395d3e446cbcd7-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2531)

<a id="type-395d3e446cbcd7-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2532)

<a id="type-c670387189dd41"></a> **`SM120_16x8x32_TN_VS<float_e2m3_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-c670387189dd41-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2531)

<a id="type-c670387189dd41-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2532)

<a id="type-a015e187b68aa8"></a> **`SM120_16x8x32_TN_VS<float_e3m2_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-a015e187b68aa8-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2054)

<a id="type-a015e187b68aa8-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2055)

<a id="type-0bc6ac3f626c3b"></a> **`SM120_16x8x32_TN_VS<float_e3m2_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-0bc6ac3f626c3b-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2054)

<a id="type-0bc6ac3f626c3b-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2055)

<a id="type-aa1d788974edbd"></a> **`SM120_16x8x32_TN_VS<float_e3m2_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-aa1d788974edbd-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2160)

<a id="type-aa1d788974edbd-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2161)

<a id="type-ce7ba9a6bc671c"></a> **`SM120_16x8x32_TN_VS<float_e3m2_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-ce7ba9a6bc671c-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2160)

<a id="type-ce7ba9a6bc671c-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2161)

<a id="type-b0f62e80f15ecb"></a> **`SM120_16x8x32_TN_VS<float_e3m2_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-b0f62e80f15ecb-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2107)

<a id="type-b0f62e80f15ecb-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2108)

<a id="type-312b90a2827469"></a> **`SM120_16x8x32_TN_VS<float_e3m2_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-312b90a2827469-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2107)

<a id="type-312b90a2827469-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2108)

<a id="type-7ac9d63ae1614a"></a> **`SM120_16x8x32_TN_VS<float_e3m2_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-7ac9d63ae1614a-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2213)

<a id="type-7ac9d63ae1614a-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2214)

<a id="type-bcb699eba1da27"></a> **`SM120_16x8x32_TN_VS<float_e3m2_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-bcb699eba1da27-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2213)

<a id="type-bcb699eba1da27-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2214)

<a id="type-4026a8b79bb5df"></a> **`SM120_16x8x32_TN_VS<float_e3m2_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-4026a8b79bb5df-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2266)

<a id="type-4026a8b79bb5df-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2267)

<a id="type-291bfb4793e83e"></a> **`SM120_16x8x32_TN_VS<float_e3m2_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-291bfb4793e83e-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2266)

<a id="type-291bfb4793e83e-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2267)

<a id="type-ccc6b9c04280c4"></a> **`SM120_16x8x32_TN_VS<float_e4m3_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-ccc6b9c04280c4-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2584)

<a id="type-ccc6b9c04280c4-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2585)

<a id="type-81a031ee6c5c1e"></a> **`SM120_16x8x32_TN_VS<float_e4m3_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-81a031ee6c5c1e-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2584)

<a id="type-81a031ee6c5c1e-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2585)

<a id="type-f4ab20a10bddab"></a> **`SM120_16x8x32_TN_VS<float_e4m3_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-f4ab20a10bddab-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2690)

<a id="type-f4ab20a10bddab-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2691)

<a id="type-b513407efb060d"></a> **`SM120_16x8x32_TN_VS<float_e4m3_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-b513407efb060d-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2690)

<a id="type-b513407efb060d-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2691)

<a id="type-8e75a4000e856f"></a> **`SM120_16x8x32_TN_VS<float_e4m3_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-8e75a4000e856f-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2637)

<a id="type-8e75a4000e856f-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2638)

<a id="type-5b5f31a3f5d6fe"></a> **`SM120_16x8x32_TN_VS<float_e4m3_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-5b5f31a3f5d6fe-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2637)

<a id="type-5b5f31a3f5d6fe-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2638)

<a id="type-3f7753e1f63020"></a> **`SM120_16x8x32_TN_VS<float_e4m3_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-3f7753e1f63020-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2743)

<a id="type-3f7753e1f63020-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2744)

<a id="type-af8c90e39f40bb"></a> **`SM120_16x8x32_TN_VS<float_e4m3_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-af8c90e39f40bb-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2743)

<a id="type-af8c90e39f40bb-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2744)

<a id="type-ee8f2b9fc5dd92"></a> **`SM120_16x8x32_TN_VS<float_e4m3_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-ee8f2b9fc5dd92-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2796)

<a id="type-ee8f2b9fc5dd92-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2797)

<a id="type-fd9b6eca0f5728"></a> **`SM120_16x8x32_TN_VS<float_e4m3_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-fd9b6eca0f5728-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2796)

<a id="type-fd9b6eca0f5728-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2797)

<a id="type-a30cebaf6c3cbc"></a> **`SM120_16x8x32_TN_VS<float_e5m2_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-a30cebaf6c3cbc-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2849)

<a id="type-a30cebaf6c3cbc-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2850)

<a id="type-64fce778b1a120"></a> **`SM120_16x8x32_TN_VS<float_e5m2_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-64fce778b1a120-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2849)

<a id="type-64fce778b1a120-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2850)

<a id="type-e86b4769870322"></a> **`SM120_16x8x32_TN_VS<float_e5m2_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-e86b4769870322-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2955)

<a id="type-e86b4769870322-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2956)

<a id="type-e63e173635a6c5"></a> **`SM120_16x8x32_TN_VS<float_e5m2_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-e63e173635a6c5-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2955)

<a id="type-e63e173635a6c5-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2956)

<a id="type-8127b2d4e400ad"></a> **`SM120_16x8x32_TN_VS<float_e5m2_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-8127b2d4e400ad-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2902)

<a id="type-8127b2d4e400ad-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2903)

<a id="type-abb6d92a3ea244"></a> **`SM120_16x8x32_TN_VS<float_e5m2_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-abb6d92a3ea244-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2902)

<a id="type-abb6d92a3ea244-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2903)

<a id="type-66e7143415ab0a"></a> **`SM120_16x8x32_TN_VS<float_e5m2_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-66e7143415ab0a-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L3008)

<a id="type-66e7143415ab0a-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L3009)

<a id="type-c77668006cd237"></a> **`SM120_16x8x32_TN_VS<float_e5m2_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-c77668006cd237-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L3008)

<a id="type-c77668006cd237-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L3009)

<a id="type-348e3e35478f64"></a> **`SM120_16x8x32_TN_VS<float_e5m2_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-348e3e35478f64-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L3061)

<a id="type-348e3e35478f64-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L3062)

<a id="type-4473608e4585be"></a> **`SM120_16x8x32_TN_VS<float_e5m2_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-4473608e4585be-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L3061)

<a id="type-4473608e4585be-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L3062)

<a id="type-d6cfbd9ad5a620"></a> **`SM120_16x8x64_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue4m3_t, VS>`**。

<a id="type-d6cfbd9ad5a620-cad2db"></a> `SFARegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L3173)

<a id="type-d6cfbd9ad5a620-f1a855"></a> `SFBRegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L3174)

<a id="type-a566fb42d75bde"></a> **`SM120_16x8x64_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue4m3_t, VS>`**。

<a id="type-a566fb42d75bde-cad2db"></a> `SFARegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L3197)

<a id="type-a566fb42d75bde-f1a855"></a> `SFBRegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L3198)

<a id="type-d40dcd7a9d2b6d"></a> **`SM120_16x8x64_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-d40dcd7a9d2b6d-cad2db"></a> `SFARegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L3117)

<a id="type-d40dcd7a9d2b6d-f1a855"></a> `SFBRegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L3118)

<a id="type-a05662059433e9"></a> **`SM120_16x8x64_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-a05662059433e9-cad2db"></a> `SFARegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L3117)

<a id="type-a05662059433e9-f1a855"></a> `SFBRegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L3118)

<a id="type-ca6247a6a4e206"></a> **`SM120_SPARSE_16x8x128_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue4m3_t, VS>`**。

<a id="type-ca6247a6a4e206-cad2db"></a> `SFARegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L3364)

<a id="type-ca6247a6a4e206-f1a855"></a> `SFBRegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L3365)

<a id="type-34e4d897da6b66"></a> **`SM120_SPARSE_16x8x128_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue4m3_t, VS>`**。

<a id="type-34e4d897da6b66-cad2db"></a> `SFARegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L3387)

<a id="type-34e4d897da6b66-f1a855"></a> `SFBRegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L3388)

<a id="type-09cdfaab5b3e88"></a> **`SM120_SPARSE_16x8x128_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-09cdfaab5b3e88-cad2db"></a> `SFARegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L3310)

<a id="type-09cdfaab5b3e88-f1a855"></a> `SFBRegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L3311)

<a id="type-a3a499d9381df8"></a> **`SM120_SPARSE_16x8x128_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-a3a499d9381df8-cad2db"></a> `SFARegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L3310)

<a id="type-a3a499d9381df8-f1a855"></a> `SFBRegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L3311)

<a id="type-e757668d6a84a2"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-e757668d6a84a2-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L1982)

<a id="type-e757668d6a84a2-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L1983)

<a id="type-1debde5549eeb9"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-1debde5549eeb9-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L1982)

<a id="type-1debde5549eeb9-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L1983)

<a id="type-af39f6e59f1bb1"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m1_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-af39f6e59f1bb1-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2088)

<a id="type-af39f6e59f1bb1-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2089)

<a id="type-396a165cb3c9b4"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m1_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-396a165cb3c9b4-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2088)

<a id="type-396a165cb3c9b4-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2089)

<a id="type-792304142c8271"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m1_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-792304142c8271-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2035)

<a id="type-792304142c8271-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2036)

<a id="type-2c146cb135f0e2"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m1_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-2c146cb135f0e2-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2035)

<a id="type-2c146cb135f0e2-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2036)

<a id="type-3a68c6b21a7b10"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m1_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-3a68c6b21a7b10-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2141)

<a id="type-3a68c6b21a7b10-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2142)

<a id="type-e5bfc20aaa7de1"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m1_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-e5bfc20aaa7de1-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2141)

<a id="type-e5bfc20aaa7de1-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2142)

<a id="type-78de67f7dff823"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m1_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-78de67f7dff823-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2194)

<a id="type-78de67f7dff823-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2195)

<a id="type-1d855449261b1f"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m1_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-1d855449261b1f-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2194)

<a id="type-1d855449261b1f-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2195)

<a id="type-db71beb0f2bbbf"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m3_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-db71beb0f2bbbf-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2512)

<a id="type-db71beb0f2bbbf-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2513)

<a id="type-2b07cb699ff9bb"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m3_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-2b07cb699ff9bb-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2512)

<a id="type-2b07cb699ff9bb-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2513)

<a id="type-ffa77551ac63db"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m3_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-ffa77551ac63db-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2618)

<a id="type-ffa77551ac63db-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L2619)

<a id="type-88891dff6d7a79"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m3_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-88891dff6d7a79-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2618)

<a id="type-88891dff6d7a79-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L2619)

[返回SM120 mma 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-cbf3e554d)
