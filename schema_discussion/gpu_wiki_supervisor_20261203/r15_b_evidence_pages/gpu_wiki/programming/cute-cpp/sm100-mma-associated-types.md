# SM100 mma · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-06f5219378989a"></a> **`::get_utccp_smem_desc_tensor`**。

<a id="type-06f5219378989a-0c5aa8"></a> 坐标到存储偏移的映射 `VecLayout` 在此特化采用 `decltype(layout<0>(TLayout{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L405)

<a id="type-8c909491143cbc"></a> **`::get_utccp_smem_desc_tensor`**。

<a id="type-8c909491143cbc-0c5aa8"></a> 坐标到存储偏移的映射 `VecLayout` 在此特化采用 `decltype(layout<0>(TLayout{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L401)

<a id="type-9daf92d04990fd"></a> **`::get_utccp_smem_desc_tensor`**。

<a id="type-9daf92d04990fd-0c5aa8"></a> 坐标到存储偏移的映射 `VecLayout` 在此特化采用 `decltype(layout<0>(TLayout{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L401)

<a id="type-c23101eb49a34e"></a> **`::main`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c23101eb49a34e-421fe6"></a> 累加器表示 `TypeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/04_mma_tma_2sm_sm100.cu#L656)

<a id="type-8b2e57b4ee1148"></a> **`::main`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-8b2e57b4ee1148-421fe6"></a> 累加器表示 `TypeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/02_mma_tma_sm100.cu#L610)

<a id="type-10a86896f3716a"></a> **`::main`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-10a86896f3716a-421fe6"></a> 累加器表示 `TypeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/03_mma_tma_multicast_sm100.cu#L649)

<a id="type-63a5b2be65b281"></a> **`::main`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-63a5b2be65b281-421fe6"></a> 累加器表示 `TypeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/blackwell/04_mma_tma_2sm_sm100.cu#L656)

<a id="type-18e2fa19f4d417"></a> **`::main`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-18e2fa19f4d417-421fe6"></a> 累加器表示 `TypeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/05_mma_tma_epi_sm100.cu#L763)

<a id="type-df0a79187751c9"></a> **`::main`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-df0a79187751c9-421fe6"></a> 累加器表示 `TypeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/blackwell/05_mma_tma_epi_sm100.cu#L763)

<a id="type-5d73ce30191435"></a> **`DescriptorIterator`**。

<a id="type-5d73ce30191435-5af23d"></a> 元素表示 `element_type` 在此特化采用 `SmemDescriptor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L317)

<a id="type-aedcc644b5c279"></a> **`DescriptorIterator`**。

<a id="type-aedcc644b5c279-5af23d"></a> 元素表示 `element_type` 在此特化采用 `SmemDescriptor`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L317)

<a id="type-e131fec9e6e9dd"></a> **`DescriptorIterator`**。

<a id="type-e131fec9e6e9dd-5af23d"></a> 元素表示 `element_type` 在此特化采用 `SmemDescriptor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L317)

<a id="type-bb1349ab042808"></a> **`MMA_Traits`**。

<a id="type-bb1349ab042808-1f34d5"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF8F6F4_SS_SPARSE<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3534)

<a id="type-bb1349ab042808-735903"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF8F6F4_SS_SPARSE<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4108)

<a id="type-bb1349ab042808-c3c8d5"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4NVF4_SS_SPARSE<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4301)

<a id="type-bb1349ab042808-7ed902"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4NVF4_SS_SPARSE<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4495)

<a id="type-a095fd38dfac9b"></a> **`MMA_Traits`**。

<a id="type-a095fd38dfac9b-1f34d5"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF8F6F4_SS_SPARSE<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3531)

<a id="type-a095fd38dfac9b-735903"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF8F6F4_SS_SPARSE<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4106)

<a id="type-a095fd38dfac9b-c3c8d5"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4NVF4_SS_SPARSE<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4299)

<a id="type-a095fd38dfac9b-7ed902"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4NVF4_SS_SPARSE<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4493)

<a id="type-54320332d8d08c"></a> **`MMA_Traits`**。

<a id="type-54320332d8d08c-1f34d5"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF8F6F4_SS_SPARSE<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2826)

<a id="type-54320332d8d08c-735903"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF8F6F4_SS_SPARSE<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3401)

<a id="type-54320332d8d08c-c3c8d5"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4NVF4_SS_SPARSE<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3594)

<a id="type-54320332d8d08c-7ed902"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4NVF4_SS_SPARSE<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3788)

<a id="type-7290f61f876c65"></a> **`MMA_Traits<SM100_MMA_MXF4_2x1SM_SS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-7290f61f876c65-c6ced5"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4397)

<a id="type-9c64d57d8afffa"></a> **`MMA_Traits<SM100_MMA_MXF4_2x1SM_SS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-9c64d57d8afffa-c6ced5"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4395)

<a id="type-fa56dc7fac5a07"></a> **`MMA_Traits<SM100_MMA_MXF4_2x1SM_SS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-fa56dc7fac5a07-c6ced5"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3690)

<a id="type-bfa81643a796b1"></a> **`MMA_Traits<SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-bfa81643a796b1-97f7a0"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4207)

<a id="type-8e84af5a9612f1"></a> **`MMA_Traits<SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-8e84af5a9612f1-97f7a0"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4205)

<a id="type-2d20fecb65cb5c"></a> **`MMA_Traits<SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-2d20fecb65cb5c-97f7a0"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3500)

<a id="type-30a9018a1b5864"></a> **`MMA_Traits<SM100_MMA_MXF8F6F4_2x1SM_SS<a_type, b_type, c_type, sf_type, M, N, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-30a9018a1b5864-68534c"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4015)

<a id="type-2620f10a8fa90a"></a> **`MMA_Traits<SM100_MMA_MXF8F6F4_2x1SM_SS<a_type, b_type, c_type, sf_type, M, N, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-2620f10a8fa90a-68534c"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4013)

<a id="type-266052cf689a2f"></a> **`MMA_Traits<SM100_MMA_MXF8F6F4_2x1SM_SS<a_type, b_type, c_type, sf_type, M, N, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-266052cf689a2f-68534c"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3308)

<a id="type-b92086488d4c07"></a> **`MMA_Traits<SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, M, N, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-b92086488d4c07-468298"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3442)

<a id="type-4e53cb48134721"></a> **`MMA_Traits<SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, M, N, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-4e53cb48134721-468298"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3439)

<a id="type-03fae5b3404c95"></a> **`MMA_Traits<SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, M, N, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-03fae5b3404c95-468298"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2734)

<a id="type-e15fbd6ee0c98c"></a> **`MMA_Traits<SM103::SM103_MXF4_ULTRA_2x1SM_SS_VS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-e15fbd6ee0c98c-c6ced5"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4727)

<a id="type-a18f9c53a10484"></a> **`MMA_Traits<SM103::SM103_MXF4_ULTRA_2x1SM_SS_VS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-a18f9c53a10484-c6ced5"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4725)

<a id="type-020f18a24fcbbe"></a> **`MMA_Traits<SM103::SM103_MXF4_ULTRA_2x1SM_SS_VS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-020f18a24fcbbe-c6ced5"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L4020)

<a id="type-f2d18cce41267c"></a> **`MMA_Traits<SM103::SM103_MXF4_ULTRA_SS_VS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-f2d18cce41267c-97f7a0"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4679)

<a id="type-771f45f4cf597d"></a> **`MMA_Traits<SM103::SM103_MXF4_ULTRA_SS_VS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-771f45f4cf597d-97f7a0"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4677)

<a id="type-f3a5f1fa3ae64a"></a> **`MMA_Traits<SM103::SM103_MXF4_ULTRA_SS_VS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-f3a5f1fa3ae64a-97f7a0"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3972)

<a id="type-02c2cd01a042bb"></a> **`SM100_MMA_MXF4NVF4_2x1SM_SS_SPARSE`**。

<a id="type-02c2cd01a042bb-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1579)

<a id="type-02c2cd01a042bb-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1580)

<a id="type-0b602f00800aa5"></a> **`SM100_MMA_MXF4NVF4_2x1SM_SS_SPARSE`**。

<a id="type-0b602f00800aa5-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1835)

<a id="type-0b602f00800aa5-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1836)

<a id="type-4046c95d7d4e8e"></a> **`SM100_MMA_MXF4NVF4_2x1SM_SS_SPARSE`**。

<a id="type-4046c95d7d4e8e-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1843)

<a id="type-4046c95d7d4e8e-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1844)

<a id="type-08fe81eb930dd8"></a> **`SM100_MMA_MXF4NVF4_SS_SPARSE`**。

<a id="type-08fe81eb930dd8-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1438)

<a id="type-08fe81eb930dd8-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1439)

<a id="type-b9bc084328a3d5"></a> **`SM100_MMA_MXF4NVF4_SS_SPARSE`**。

<a id="type-b9bc084328a3d5-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1694)

<a id="type-b9bc084328a3d5-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1695)

<a id="type-6635249d00f4f9"></a> **`SM100_MMA_MXF4NVF4_SS_SPARSE`**。

<a id="type-6635249d00f4f9-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1702)

<a id="type-6635249d00f4f9-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1703)

<a id="type-c663affecc4098"></a> **`SM100_MMA_MXF4_2x1SM_SS`**。

<a id="type-c663affecc4098-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1510)

<a id="type-c663affecc4098-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1511)

<a id="type-d21e7ec157a629"></a> **`SM100_MMA_MXF4_2x1SM_SS`**。

<a id="type-d21e7ec157a629-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1766)

<a id="type-d21e7ec157a629-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1767)

<a id="type-df3f717c6b2138"></a> **`SM100_MMA_MXF4_2x1SM_SS`**。

<a id="type-df3f717c6b2138-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1774)

<a id="type-df3f717c6b2138-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1775)

<a id="type-5e1e720d35cbdc"></a> **`SM100_MMA_MXF4_SS`**。

<a id="type-5e1e720d35cbdc-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1368)

<a id="type-5e1e720d35cbdc-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1369)

<a id="type-3ea019cc7519f9"></a> **`SM100_MMA_MXF4_SS`**。

<a id="type-3ea019cc7519f9-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1624)

<a id="type-3ea019cc7519f9-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1625)

<a id="type-65fd47359ab103"></a> **`SM100_MMA_MXF4_SS`**。

<a id="type-65fd47359ab103-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1632)

<a id="type-65fd47359ab103-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1633)

<a id="type-e3fca7e9b7b725"></a> **`SM100_MMA_MXF8F6F4_SS`**。

<a id="type-e3fca7e9b7b725-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L999)

<a id="type-e3fca7e9b7b725-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1000)

<a id="type-2de636b5dd0b09"></a> **`SM100_MMA_MXF8F6F4_SS`**。

<a id="type-2de636b5dd0b09-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1255)

<a id="type-2de636b5dd0b09-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1256)

<a id="type-f10b357545b566"></a> **`SM100_MMA_MXF8F6F4_SS`**。

<a id="type-f10b357545b566-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1259)

<a id="type-f10b357545b566-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1260)

<a id="type-7e3cc679f90547"></a> **`SM100_MMA_MXF8F6F4_SS_SPARSE`**。

<a id="type-7e3cc679f90547-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1169)

<a id="type-7e3cc679f90547-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1170)

<a id="type-a25f95f47e505e"></a> **`SM100_MMA_MXF8F6F4_SS_SPARSE`**。

<a id="type-a25f95f47e505e-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1425)

<a id="type-a25f95f47e505e-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1426)

<a id="type-6d1444d4893f5f"></a> **`SM100_MMA_MXF8F6F4_SS_SPARSE`**。

<a id="type-6d1444d4893f5f-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1429)

<a id="type-6d1444d4893f5f-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1430)

<a id="type-039f376c08c2e0"></a> **`SM103_MXF4_ULTRA_2x1SM_SS_VS`**。

<a id="type-039f376c08c2e0-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1722)

<a id="type-039f376c08c2e0-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1723)

<a id="type-1e850f2f343dcb"></a> **`SM103_MXF4_ULTRA_2x1SM_SS_VS`**。

<a id="type-1e850f2f343dcb-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1978)

<a id="type-1e850f2f343dcb-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1979)

<a id="type-ed3cc73cf5b300"></a> **`SM103_MXF4_ULTRA_2x1SM_SS_VS`**。

<a id="type-ed3cc73cf5b300-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1986)

<a id="type-ed3cc73cf5b300-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1987)

<a id="type-ec7fce1c9a4492"></a> **`SM103_MXF4_ULTRA_SS_VS`**。

<a id="type-ec7fce1c9a4492-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1653)

<a id="type-ec7fce1c9a4492-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1654)

<a id="type-cb34fb6f2f132a"></a> **`SM103_MXF4_ULTRA_SS_VS`**。

<a id="type-cb34fb6f2f132a-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1909)

<a id="type-cb34fb6f2f132a-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1910)

<a id="type-4c37de530fd3ce"></a> **`SM103_MXF4_ULTRA_SS_VS`**。

<a id="type-4c37de530fd3ce-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1917)

<a id="type-4c37de530fd3ce-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1918)

<a id="type-36682c16c5c9d5"></a> **`UMMA`**。

<a id="type-36682c16c5c9d5-f764fd"></a> 坐标到存储偏移的映射 `Layout_MN_SW128_32B_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<2,5,2>, smem_ptr_flag, Layout<Shape< _1024,_4>,Stride<_1, _1024>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L72)

<a id="type-36682c16c5c9d5-f65ce4"></a> 坐标到存储偏移的映射 `Layout_MN_SW128_32B_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_MN_SW128_32B_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L75)

<a id="type-36682c16c5c9d5-e64f4f"></a> 坐标到存储偏移的映射 `Layout_INTER_SpAtom` 在此特化采用 `typename conditional<tnsp == UMMA::Major::MN, Layout_MN_INTER_SpAtom<Type,S>, Layout_K_INTER_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L96)

<a id="type-36682c16c5c9d5-cc01b5"></a> 坐标到存储偏移的映射 `Layout_SW32_SpAtom` 在此特化采用 `typename conditional<tnsp == UMMA::Major::MN, Layout_MN_SW32_SpAtom<Type,S>, Layout_K_SW32_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L100)

<a id="type-36682c16c5c9d5-601322"></a> 坐标到存储偏移的映射 `Layout_SW64_SpAtom` 在此特化采用 `typename conditional<tnsp == UMMA::Major::MN, Layout_MN_SW64_SpAtom<Type,S>, Layout_K_SW64_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L104)

<a id="type-36682c16c5c9d5-ff464c"></a> 坐标到存储偏移的映射 `Layout_SW128_SpAtom` 在此特化采用 `typename conditional<tnsp == UMMA::Major::MN, Layout_MN_SW128_SpAtom<Type,S>, Layout_K_SW128_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L108)

<a id="type-daf7b36790739c"></a> **`UMMA`**。

<a id="type-daf7b36790739c-f764fd"></a> 坐标到存储偏移的映射 `Layout_MN_SW128_32B_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<2,5,2>, smem_ptr_flag, Layout<Shape< _1024,_4>,Stride<_1, _1024>>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L72)

<a id="type-daf7b36790739c-f65ce4"></a> 坐标到存储偏移的映射 `Layout_MN_SW128_32B_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_MN_SW128_32B_Atom_Bits{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L75)

<a id="type-daf7b36790739c-e64f4f"></a> 坐标到存储偏移的映射 `Layout_INTER_SpAtom` 在此特化采用 `typename conditional<tnsp == UMMA::Major::MN, Layout_MN_INTER_SpAtom<Type,S>, Layout_K_INTER_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L96)

<a id="type-daf7b36790739c-cc01b5"></a> 坐标到存储偏移的映射 `Layout_SW32_SpAtom` 在此特化采用 `typename conditional<tnsp == UMMA::Major::MN, Layout_MN_SW32_SpAtom<Type,S>, Layout_K_SW32_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L100)

<a id="type-daf7b36790739c-601322"></a> 坐标到存储偏移的映射 `Layout_SW64_SpAtom` 在此特化采用 `typename conditional<tnsp == UMMA::Major::MN, Layout_MN_SW64_SpAtom<Type,S>, Layout_K_SW64_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L104)

<a id="type-daf7b36790739c-ff464c"></a> 坐标到存储偏移的映射 `Layout_SW128_SpAtom` 在此特化采用 `typename conditional<tnsp == UMMA::Major::MN, Layout_MN_SW128_SpAtom<Type,S>, Layout_K_SW128_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L108)

<a id="type-136a15e283894c"></a> **`UMMA`**。

<a id="type-136a15e283894c-f764fd"></a> 坐标到存储偏移的映射 `Layout_MN_SW128_32B_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<2,5,2>, smem_ptr_flag, Layout<Shape< _1024,_4>,Stride<_1, _1024>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L72)

<a id="type-136a15e283894c-f65ce4"></a> 坐标到存储偏移的映射 `Layout_MN_SW128_32B_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_MN_SW128_32B_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L75)

<a id="type-136a15e283894c-e64f4f"></a> 坐标到存储偏移的映射 `Layout_INTER_SpAtom` 在此特化采用 `typename conditional<tnsp == UMMA::Major::MN, Layout_MN_INTER_SpAtom<Type,S>, Layout_K_INTER_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L96)

<a id="type-136a15e283894c-cc01b5"></a> 坐标到存储偏移的映射 `Layout_SW32_SpAtom` 在此特化采用 `typename conditional<tnsp == UMMA::Major::MN, Layout_MN_SW32_SpAtom<Type,S>, Layout_K_SW32_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L100)

<a id="type-136a15e283894c-601322"></a> 坐标到存储偏移的映射 `Layout_SW64_SpAtom` 在此特化采用 `typename conditional<tnsp == UMMA::Major::MN, Layout_MN_SW64_SpAtom<Type,S>, Layout_K_SW64_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L104)

<a id="type-136a15e283894c-ff464c"></a> 坐标到存储偏移的映射 `Layout_SW128_SpAtom` 在此特化采用 `typename conditional<tnsp == UMMA::Major::MN, Layout_MN_SW128_SpAtom<Type,S>, Layout_K_SW128_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L108)

[返回SM100 mma 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
