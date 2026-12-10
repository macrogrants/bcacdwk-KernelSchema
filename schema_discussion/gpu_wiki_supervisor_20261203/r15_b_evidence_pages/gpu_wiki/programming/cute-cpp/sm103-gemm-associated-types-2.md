# SM103 gemm · 构建器与关联类型（2）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-7658527dc3696d"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-7658527dc3696d-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L220)

<a id="type-7658527dc3696d-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L221)

<a id="type-95368ee54166bd"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-95368ee54166bd-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L220)

<a id="type-95368ee54166bd-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L221)

<a id="type-327d00b8bdf0a4"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-327d00b8bdf0a4-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L220)

<a id="type-327d00b8bdf0a4-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L221)

<a id="type-ece19b9838b7ac"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-ece19b9838b7ac-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L220)

<a id="type-ece19b9838b7ac-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L221)

<a id="type-ef00b196dfbc7d"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-ef00b196dfbc7d-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L220)

<a id="type-ef00b196dfbc7d-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L221)

<a id="type-3840a778a2d3f4"></a> **`SharedStorage::TensorStorage`**。

<a id="type-3840a778a2d3f4-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L227)

<a id="type-3840a778a2d3f4-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L228)

<a id="type-3df1c849c5ff22"></a> **`SharedStorage::TensorStorage`**。

<a id="type-3df1c849c5ff22-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L227)

<a id="type-3df1c849c5ff22-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L228)

<a id="type-5a9f72d5383875"></a> **`SharedStorage::TensorStorage`**。

<a id="type-5a9f72d5383875-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L206)

<a id="type-5a9f72d5383875-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L207)

<a id="type-1609bea2c95530"></a> **`SharedStorage::TensorStorage`**。

<a id="type-1609bea2c95530-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L206)

<a id="type-1609bea2c95530-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L207)

<a id="type-4727dab3477988"></a> **`SharedStorage::TensorStorage`**。

<a id="type-4727dab3477988-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L227)

<a id="type-4727dab3477988-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L228)

<a id="type-2aea8ed115ca33"></a> **`SharedStorage::TensorStorage`**。

<a id="type-2aea8ed115ca33-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L206)

<a id="type-2aea8ed115ca33-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L207)

<a id="type-39819eff023f3c"></a> **`SharedStorage::TensorStorage`**。

<a id="type-39819eff023f3c-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L206)

<a id="type-39819eff023f3c-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L207)

<a id="type-979676565e8f5b"></a> **`SharedStorage::TensorStorage`**。

<a id="type-979676565e8f5b-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L206)

<a id="type-979676565e8f5b-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L207)

<a id="type-df2a49c0307912"></a> **`SharedStorage::TensorStorage`**。

<a id="type-df2a49c0307912-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L227)

<a id="type-df2a49c0307912-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L228)

<a id="type-6fa278325a35ce"></a> **`SharedStorage::TensorStorage`**。

<a id="type-6fa278325a35ce-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L227)

<a id="type-6fa278325a35ce-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L228)

<a id="type-a8b7414bfc965e"></a> **`Sm103BlockScaledConfig`**。

<a id="type-a8b7414bfc965e-3e20c3"></a> 缩放表示 `Sm103BlkScaledChunk` 在此特化采用 `Sm103BlockScaledBasicChunk<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm103_blockscaled_layout.hpp#L66)

<a id="type-a8b7414bfc965e-310c47"></a> 坐标到存储偏移的映射 `LayoutSF` 在此特化采用 `decltype(tile_to_shape(SfAtom{}, make_shape(int(0),int(0),int(0)),Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm103_blockscaled_layout.hpp#L71)

<a id="type-e3f48cbb6a106d"></a> **`Sm103Only`**。条件 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。

<a id="type-e3f48cbb6a106d-d44a77"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `\ Sm103Only<gemm::kernel::GemmUniversal<Shape<int, int, int, int>, \ CollectiveMainloop, CollectiveEpilogue, \ gemm::PersistentScheduler>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L166)

<a id="type-e3f48cbb6a106d-ccd806"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `\ typename Gemm::GemmKernel::CollectiveMainloop::Sm1xxBlkScaledConfig`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L179)

<a id="type-e3f48cbb6a106d-8a6439"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L183)

<a id="type-e3f48cbb6a106d-1173ef"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L184)

<a id="type-e3f48cbb6a106d-ad198b"></a> 元素或操作数表示 `ElementOutput__` 在此特化采用 `\ typename platform::conditional<platform::is_same<T, half>::value, \ half_t, T>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L240)

<a id="type-e3f48cbb6a106d-d38a32"></a> 元素或操作数表示 `ElementOutput_` 在此特化采用 `typename platform::conditional< \ platform::is_same<ElementOutput__, float>::value, float, ElementOutput__>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L243)

<a id="type-e3f48cbb6a106d-589c2a"></a> 元素或操作数表示 `ElementOutput` 在此特化采用 `typename platform::conditional< \ platform::is_same<ElementOutput_, SafeBF16_sm103>::value, bfloat16_t, \ ElementOutput_>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L245)

[返回SM103 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1398c80b3)
