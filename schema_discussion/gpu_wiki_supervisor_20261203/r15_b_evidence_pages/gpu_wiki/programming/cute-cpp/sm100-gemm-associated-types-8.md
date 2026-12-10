# SM100 gemm · 构建器与关联类型（8）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-74ef98eea15ea7"></a> **`SharedStorage::TensorStorage`**。

<a id="type-74ef98eea15ea7-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L228)

<a id="type-74ef98eea15ea7-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L229)

<a id="type-6ffaccf3fd7309"></a> **`SharedStorage::TensorStorage`**。

<a id="type-6ffaccf3fd7309-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L210)

<a id="type-6ffaccf3fd7309-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L211)

<a id="type-03aac6744dd7b0"></a> **`SharedStorage::TensorStorage`**。

<a id="type-03aac6744dd7b0-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L181)

<a id="type-03aac6744dd7b0-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L182)

<a id="type-e0393b4b6fb2c4"></a> **`SharedStorage::TensorStorage`**。

<a id="type-e0393b4b6fb2c4-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L210)

<a id="type-e0393b4b6fb2c4-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L211)

<a id="type-cdd22c69345c68"></a> **`SharedStorage::TensorStorage`**。

<a id="type-cdd22c69345c68-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L210)

<a id="type-cdd22c69345c68-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L211)

<a id="type-47603f16c9cb3a"></a> **`SharedStorage::TensorStorage`**。

<a id="type-47603f16c9cb3a-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L216)

<a id="type-47603f16c9cb3a-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L217)

<a id="type-51c613ce4ae51a"></a> **`SharedStorage::TensorStorage`**。

<a id="type-51c613ce4ae51a-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L234)

<a id="type-51c613ce4ae51a-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L235)

<a id="type-3c65b6ba58f501"></a> **`SharedStorage::TensorStorage`**。

<a id="type-3c65b6ba58f501-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L216)

<a id="type-3c65b6ba58f501-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L217)

<a id="type-405c739b89ddab"></a> **`SharedStorage::TensorStorage`**。

<a id="type-405c739b89ddab-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L199)

<a id="type-405c739b89ddab-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L200)

<a id="type-0a09639eb76e20"></a> **`SharedStorage::TensorStorage`**。

<a id="type-0a09639eb76e20-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L200)

<a id="type-0a09639eb76e20-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L201)

<a id="type-b2b1875a06690c"></a> **`SharedStorage::TensorStorage`**。

<a id="type-b2b1875a06690c-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L210)

<a id="type-b2b1875a06690c-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L211)

<a id="type-9ffaed6989abf1"></a> **`SharedStorage::TensorStorage`**。

<a id="type-9ffaed6989abf1-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L228)

<a id="type-9ffaed6989abf1-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L229)

<a id="type-9e37d3395b18d9"></a> **`SharedStorage::TensorStorage`**。

<a id="type-9e37d3395b18d9-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L234)

<a id="type-9e37d3395b18d9-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L235)

<a id="type-1c2ed55a4ce63c"></a> **`SharedStorage::TensorStorage`**。

<a id="type-1c2ed55a4ce63c-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L190)

<a id="type-1c2ed55a4ce63c-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L191)

<a id="type-4d9f16b5553d80"></a> **`SharedStorage::TensorStorage`**。

<a id="type-4d9f16b5553d80-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L207)

<a id="type-4d9f16b5553d80-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L208)

<a id="type-4fc97022049021"></a> **`SharedStorage::TensorStorage`**。

<a id="type-4fc97022049021-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L235)

<a id="type-4fc97022049021-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L236)

<a id="type-bb772be3c68cb1"></a> **`SharedStorage::TensorStorage`**。

<a id="type-bb772be3c68cb1-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L210)

<a id="type-bb772be3c68cb1-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L211)

<a id="type-e4b5277989b3c1"></a> **`SharedStorage::TensorStorage`**。

<a id="type-e4b5277989b3c1-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L210)

<a id="type-e4b5277989b3c1-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L211)

<a id="type-646411c201b5f0"></a> **`SharedStorage::TensorStorage`**。

<a id="type-646411c201b5f0-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L249)

<a id="type-646411c201b5f0-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L250)

<a id="type-03f5839cabcb36"></a> **`SharedStorage::TensorStorage`**。

<a id="type-03f5839cabcb36-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L210)

<a id="type-03f5839cabcb36-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L211)

<a id="type-1a6b49620fcd1b"></a> **`SharedStorage::TensorStorage`**。

<a id="type-1a6b49620fcd1b-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L182)

<a id="type-1a6b49620fcd1b-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L183)

<a id="type-630eea9047dd0e"></a> **`SharedStorage::TensorStorage`**。

<a id="type-630eea9047dd0e-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L228)

<a id="type-630eea9047dd0e-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L229)

<a id="type-b54a89be46c4a0"></a> **`SharedStorage::TensorStorage`**。

<a id="type-b54a89be46c4a0-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L288)

<a id="type-b54a89be46c4a0-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L289)

<a id="type-26836a2bb8e04e"></a> **`SharedStorage::TensorStorage`**。

<a id="type-26836a2bb8e04e-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L199)

<a id="type-26836a2bb8e04e-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L200)

<a id="type-0f4d4c5a4824a9"></a> **`SharedStorage::TensorStorage`**。

<a id="type-0f4d4c5a4824a9-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L220)

<a id="type-0f4d4c5a4824a9-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L221)

<a id="type-84f0ceb22d6edd"></a> **`SharedStorage::TensorStorage`**。

<a id="type-84f0ceb22d6edd-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L204)

<a id="type-84f0ceb22d6edd-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L205)

<a id="type-4df8aeae6733fc"></a> **`SharedStorage::TensorStorage`**。

<a id="type-4df8aeae6733fc-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L200)

<a id="type-4df8aeae6733fc-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L201)

<a id="type-c9d15ff55ffb46"></a> **`SharedStorage::TensorStorage`**。

<a id="type-c9d15ff55ffb46-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L288)

<a id="type-c9d15ff55ffb46-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L289)

<a id="type-25261fbf226516"></a> **`SharedStorage::TensorStorage`**。

<a id="type-25261fbf226516-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L181)

<a id="type-25261fbf226516-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L182)

<a id="type-af925b3cf000fa"></a> **`SharedStorage::TensorStorage`**。

<a id="type-af925b3cf000fa-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L210)

<a id="type-af925b3cf000fa-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L211)

<a id="type-9109c0ca1e2492"></a> **`SharedStorage::TensorStorage`**。

<a id="type-9109c0ca1e2492-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L196)

<a id="type-9109c0ca1e2492-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L197)

<a id="type-df4fb085e84f6f"></a> **`SharedStorage::TensorStorage`**。

<a id="type-df4fb085e84f6f-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L199)

<a id="type-df4fb085e84f6f-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L200)

<a id="type-55b898858946e5"></a> **`SharedStorage::TensorStorage`**。

<a id="type-55b898858946e5-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L181)

<a id="type-55b898858946e5-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L182)

<a id="type-e3dff123c414a4"></a> **`SharedStorage::TensorStorage`**。

<a id="type-e3dff123c414a4-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L204)

<a id="type-e3dff123c414a4-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L205)

<a id="type-7aad3d10d7f6da"></a> **`SharedStorage::TensorStorage`**。

<a id="type-7aad3d10d7f6da-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L182)

<a id="type-7aad3d10d7f6da-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L183)

<a id="type-3c7ce64b0c637a"></a> **`Sm100BlockScaledConfig`**。

<a id="type-3c7ce64b0c637a-230a36"></a> 缩放表示 `Sm100BlkScaledChunk` 在此特化采用 `Sm100BlockScaledBasicChunk<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L68)

<a id="type-3c7ce64b0c637a-93705c"></a> 坐标到存储偏移的映射 `LayoutSF` 在此特化采用 `decltype(blocked_product(SfAtom{}, make_layout( make_shape(int32_t(0), int32_t(0), int32_t(0)), make_stride(int32_t(0), _1{}, int32_t(0)))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L73)

<a id="type-094fb39a311db3"></a> **`Sm100BlockScaledConfig::deduce_smem_layoutSFA`**。

<a id="type-094fb39a311db3-3a93d2"></a> `mnBasicBlockShape` 的形状在该实例绑定为 32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L115)

<a id="type-094fb39a311db3-f40a83"></a> `mnBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_16,_4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L116)

<a id="type-094fb39a311db3-29a51f"></a> `kBasicBlockShape` 的形状在该实例绑定为 `Shape<Int<SFVecSize>, Int<MMA_NSF>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L117)

<a id="type-094fb39a311db3-294be1"></a> `kBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_0, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L118)

<a id="type-094fb39a311db3-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L121)

<a id="type-094fb39a311db3-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L124)

<a id="type-094fb39a311db3-8fcb12"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(make_layout(sSFA_shape{}, sSFA_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L139)

<a id="type-edcedee2accecb"></a> **`Sm100BlockScaledConfig::deduce_smem_layoutSFB`**。

<a id="type-edcedee2accecb-3a93d2"></a> `mnBasicBlockShape` 的形状在该实例绑定为 32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L150)

<a id="type-edcedee2accecb-f40a83"></a> `mnBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_16,_4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L151)

<a id="type-edcedee2accecb-29a51f"></a> `kBasicBlockShape` 的形状在该实例绑定为 `Shape<Int<SFVecSize>, Int<MMA_NSF>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L152)

<a id="type-edcedee2accecb-294be1"></a> `kBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_0, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L153)

<a id="type-edcedee2accecb-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L156)

<a id="type-edcedee2accecb-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L159)

<a id="type-edcedee2accecb-82b1a8"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(make_layout(sSFB_shape{}, sSFB_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L177)

<a id="type-f8368643b29b6b"></a> **`Sm100BlockScaledOutputConfig`**。

<a id="type-f8368643b29b6b-5d79c5"></a> 缩放表示 `Sm100BlkScaledChunk` 在此特化采用 `detail::Sm100BlockScaledBasicChunk<SFVecSize, major>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L188)

<a id="type-f8368643b29b6b-901b40"></a> 坐标到存储偏移的映射 `LayoutKMajorSF` 在此特化采用 `decltype(blocked_product(SfAtom{}, make_layout(make_shape (int32_t(0), int32_t(0), int32_t(0)), make_stride(int32_t(0), _1{}, int32_t(0)))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L193)

<a id="type-f8368643b29b6b-0af248"></a> 坐标到存储偏移的映射 `LayoutSF` 在此特化采用 `LayoutKMajorSF`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L197)

<a id="type-c46e9dc0821fff"></a> **`Sm100FmhaBwdKernelTmaWarpSpecialized`**。

<a id="type-c46e9dc0821fff-b6fb98"></a> tile 几何 `TileShapeQ` 在此特化采用 `decltype(get<0>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L63)

<a id="type-c46e9dc0821fff-b2358e"></a> tile 几何 `TileShapeK` 在此特化采用 `decltype(get<1>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L65)

<a id="type-c46e9dc0821fff-8878cb"></a> tile 几何 `TileShapeDQK` 在此特化采用 `decltype(get<2>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L67)

<a id="type-c46e9dc0821fff-c19b97"></a> tile 几何 `TileShapeDVO` 在此特化采用 `decltype(get<2>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L68)

<a id="type-c46e9dc0821fff-b5cf54"></a> `TensorStrideContiguousK` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<Stride<int,int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L122)

<a id="type-c46e9dc0821fff-e68b5b"></a> `TensorStrideContiguousMN` 的步幅描述在该实例绑定为 `Stride<_1, int, Stride<Stride<int,int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L123)

<a id="type-c46e9dc0821fff-247973"></a> `TensorStrideContiguousK_GQA` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<Stride<_0,int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L124)

<a id="type-c46e9dc0821fff-4ac636"></a> `TensorStrideContiguousMN_GQA` 的步幅描述在该实例绑定为 `Stride<_1, int, Stride<Stride<_0,int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L125)

<a id="type-c46e9dc0821fff-9e782b"></a> tile 几何 `TileShapeKQ` 随 `CollectiveMmaKQ` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L136)

<a id="type-c46e9dc0821fff-8a0388"></a> 矩阵乘加路径 `TiledMmaKQ` 随 `CollectiveMmaKQ` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L137)

<a id="type-c46e9dc0821fff-721d24"></a> tile 几何 `TileShapeVDO` 随 `CollectiveMmaVDO` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L148)

<a id="type-c46e9dc0821fff-aba2b3"></a> 矩阵乘加路径 `TiledMmaVDO` 随 `CollectiveMmaVDO` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L149)

<a id="type-c46e9dc0821fff-0d8511"></a> tile 几何 `TileShapePDO` 随 `CollectiveMmaPDO` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L161)

<a id="type-c46e9dc0821fff-06b9cf"></a> 矩阵乘加路径 `TiledMmaPDO` 在此特化采用 `decltype(to_tiled_mma_sm100_ts(typename CollectiveMmaPDO::TiledMma{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L162)

<a id="type-c46e9dc0821fff-9cad25"></a> tile 几何 `TileShapeDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L174)

<a id="type-c46e9dc0821fff-cb21bf"></a> 矩阵乘加路径 `TiledMmaDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L175)

<a id="type-c46e9dc0821fff-8b43b4"></a> tile 几何 `TileShapeDSK` 随 `CollectiveMmaDSK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L187)

<a id="type-c46e9dc0821fff-3fbd50"></a> 矩阵乘加路径 `TiledMmaDSK` 随 `CollectiveMmaDSK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L188)

<a id="type-c46e9dc0821fff-f54ad4"></a> 矩阵乘加路径 `PipelineLoadMmaQ` 在此特化采用 `PipelineTmaUmmaAsync<2, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L192)

<a id="type-c46e9dc0821fff-53267e"></a> 矩阵乘加路径 `PipelineLoadMmaDO` 在此特化采用 `PipelineTmaUmmaAsync<1, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L193)

<a id="type-c46e9dc0821fff-0f2e0f"></a> 矩阵乘加路径 `PipelineMmaComputeS` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L196)

<a id="type-c46e9dc0821fff-264214"></a> 矩阵乘加路径 `PipelineMmaComputeDP` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L197)

<a id="type-c46e9dc0821fff-177333"></a> 矩阵乘加路径 `PipelineMmaReduceDQ` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L198)

<a id="type-c46e9dc0821fff-14c00c"></a> 矩阵乘加路径 `PipelineComputeMmaP` 在此特化采用 `PipelineUmmaConsumerAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L199)

<a id="type-c46e9dc0821fff-24ab08"></a> 矩阵乘加路径 `PipelineComputeMmaDS` 在此特化采用 `PipelineUmmaConsumerAsync<kStagesComputeSmem>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L200)

<a id="type-c46e9dc0821fff-107649"></a> 矩阵乘加路径 `PipelineMmaComputeDKDV` 在此特化采用 `PipelineUmmaAsync<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L201)

<a id="type-c46e9dc0821fff-d5cad7"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(restage(typename CollectiveMmaKQ::SmemLayoutA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L223)

<a id="type-c46e9dc0821fff-c0d68f"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(restage(typename CollectiveMmaVDO::SmemLayoutA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L224)

<a id="type-c46e9dc0821fff-eaad5d"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(restage(typename CollectiveMmaKQ::SmemLayoutB{}, _2{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L225)

<a id="type-c46e9dc0821fff-864663"></a> 共享内存映射 `SmemLayoutDO` 在此特化采用 `decltype(restage(typename CollectiveMmaVDO::SmemLayoutB{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L226)

<a id="type-c46e9dc0821fff-3219fc"></a> 共享内存映射 `SmemLayoutDS` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L227)

<a id="type-c46e9dc0821fff-916295"></a> `SmemLayoutLSE` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L228)

<a id="type-c46e9dc0821fff-65e53e"></a> `SmemLayoutSumOdO` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L229)

<a id="type-c46e9dc0821fff-971944"></a> 共享内存映射 `SmemLayoutQT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutB{}, _2{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L231)

<a id="type-c46e9dc0821fff-244a64"></a> 共享内存映射 `SmemLayoutKT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L232)

<a id="type-c46e9dc0821fff-e0b844"></a> 共享内存映射 `SmemLayoutDST` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L233)

<a id="type-c46e9dc0821fff-7e3db3"></a> 共享内存映射 `SmemLayoutDOT` 在此特化采用 `decltype(restage(typename CollectiveMmaPDO::SmemLayoutB{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L234)

<a id="type-c46e9dc0821fff-0a0724"></a> tile 几何 `TileShapeDQ` 在此特化采用 `_32`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L236)

<a id="type-c46e9dc0821fff-1854c3"></a> `SmemShapeDQ` 的形状在该实例绑定为 `Shape<TileShapeQ, TileShapeDQ, Int<kStagesReduceTmaStore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L240)

<a id="type-c46e9dc0821fff-814369"></a> 共享内存映射 `SmemLayoutDQ` 在此特化采用 `decltype(tile_to_shape(SmemAtomDQ{}, SmemShapeDQ{}, Step<_2, _1, _3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L241)

<a id="type-c46e9dc0821fff-bf71ae"></a> 坐标步长 `TensorStride` 在此特化采用 `TensorStrideContiguousK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L282)

<a id="type-c46e9dc0821fff-4274d9"></a> 坐标步长 `TensorStride_GQA` 在此特化采用 `TensorStrideContiguousK_GQA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L283)

<a id="type-c46e9dc0821fff-933c8d"></a> `RowTensorStride` 的步幅描述在该实例绑定为 `Stride<_1, Stride<Stride<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L284)

<a id="type-e68d592c6bb4fc"></a> **`Sm100FmhaBwdMlaKernelTmaWarpSpecialized`**。

<a id="type-e68d592c6bb4fc-b6fb98"></a> tile 几何 `TileShapeQ` 在此特化采用 `decltype(get<0>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L63)

<a id="type-e68d592c6bb4fc-b2358e"></a> tile 几何 `TileShapeK` 在此特化采用 `decltype(get<1>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L64)

<a id="type-e68d592c6bb4fc-8878cb"></a> tile 几何 `TileShapeDQK` 在此特化采用 `decltype(get<2>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L65)

<a id="type-e68d592c6bb4fc-14aeb0"></a> tile 几何 `TileShapeDVO` 在此特化采用 `decltype(get<3>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L66)

<a id="type-e68d592c6bb4fc-66d07a"></a> `TensorStrideContiguousK` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L123)

<a id="type-e68d592c6bb4fc-b141b8"></a> `TensorStrideContiguousMN` 的步幅描述在该实例绑定为 `Stride<_1, int, Stride<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L124)

<a id="type-e68d592c6bb4fc-7f67c4"></a> tile 几何 `TileShapeQK` 随 `CollectiveMmaQK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L135)

<a id="type-e68d592c6bb4fc-430d8d"></a> 矩阵乘加路径 `TiledMmaQK` 随 `CollectiveMmaQK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L136)

<a id="type-e68d592c6bb4fc-25969f"></a> tile 几何 `TileShapeDOV` 随 `CollectiveMmaDOV` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L147)

<a id="type-e68d592c6bb4fc-7b95c6"></a> 矩阵乘加路径 `TiledMmaDOV` 随 `CollectiveMmaDOV` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L148)

<a id="type-e68d592c6bb4fc-0d8511"></a> tile 几何 `TileShapePDO` 随 `CollectiveMmaPDO` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L160)

<a id="type-e68d592c6bb4fc-2d69d1"></a> 矩阵乘加路径 `TiledMmaPDO` 随 `CollectiveMmaPDO` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L161)

<a id="type-e68d592c6bb4fc-9cad25"></a> tile 几何 `TileShapeDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L173)

<a id="type-e68d592c6bb4fc-cb21bf"></a> 矩阵乘加路径 `TiledMmaDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L174)

<a id="type-e68d592c6bb4fc-8b43b4"></a> tile 几何 `TileShapeDSK` 随 `CollectiveMmaDSK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L186)

<a id="type-e68d592c6bb4fc-3fbd50"></a> 矩阵乘加路径 `TiledMmaDSK` 随 `CollectiveMmaDSK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L187)

<a id="type-e68d592c6bb4fc-f54ad4"></a> 矩阵乘加路径 `PipelineLoadMmaQ` 在此特化采用 `PipelineTmaUmmaAsync<2, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L191)

<a id="type-e68d592c6bb4fc-53267e"></a> 矩阵乘加路径 `PipelineLoadMmaDO` 在此特化采用 `PipelineTmaUmmaAsync<1, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L192)

<a id="type-e68d592c6bb4fc-0f2e0f"></a> 矩阵乘加路径 `PipelineMmaComputeS` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L195)

<a id="type-e68d592c6bb4fc-264214"></a> 矩阵乘加路径 `PipelineMmaComputeDP` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L196)

<a id="type-e68d592c6bb4fc-177333"></a> 矩阵乘加路径 `PipelineMmaReduceDQ` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L197)

<a id="type-e68d592c6bb4fc-14c00c"></a> 矩阵乘加路径 `PipelineComputeMmaP` 在此特化采用 `PipelineUmmaConsumerAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L198)

<a id="type-e68d592c6bb4fc-24ab08"></a> 矩阵乘加路径 `PipelineComputeMmaDS` 在此特化采用 `PipelineUmmaConsumerAsync<kStagesComputeSmem>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L199)

<a id="type-e68d592c6bb4fc-107649"></a> 矩阵乘加路径 `PipelineMmaComputeDKDV` 在此特化采用 `PipelineUmmaAsync<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L200)

<a id="type-e68d592c6bb4fc-a14099"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(restage(typename CollectiveMmaQK::SmemLayoutB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L222)

<a id="type-e68d592c6bb4fc-0cbba9"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(restage(typename CollectiveMmaDOV::SmemLayoutB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L223)

<a id="type-e68d592c6bb4fc-c82757"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(restage(typename CollectiveMmaQK::SmemLayoutA{}, _2{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L224)

<a id="type-e68d592c6bb4fc-25bb21"></a> 共享内存映射 `SmemLayoutDO` 在此特化采用 `decltype(restage(typename CollectiveMmaDOV::SmemLayoutA{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L225)

<a id="type-e68d592c6bb4fc-3219fc"></a> 共享内存映射 `SmemLayoutDS` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L226)

<a id="type-e68d592c6bb4fc-916295"></a> `SmemLayoutLSE` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L227)

<a id="type-e68d592c6bb4fc-65e53e"></a> `SmemLayoutSumOdO` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L228)

<a id="type-e68d592c6bb4fc-971944"></a> 共享内存映射 `SmemLayoutQT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutB{}, _2{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L230)

<a id="type-e68d592c6bb4fc-244a64"></a> 共享内存映射 `SmemLayoutKT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L231)

<a id="type-e68d592c6bb4fc-e0b844"></a> 共享内存映射 `SmemLayoutDST` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L232)

<a id="type-e68d592c6bb4fc-7e3db3"></a> 共享内存映射 `SmemLayoutDOT` 在此特化采用 `decltype(restage(typename CollectiveMmaPDO::SmemLayoutB{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L233)

<a id="type-e68d592c6bb4fc-3e904b"></a> 共享内存映射 `SmemLayoutP` 在此特化采用 `decltype(restage(typename CollectiveMmaPDO::SmemLayoutA{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L234)

<a id="type-e68d592c6bb4fc-ae4c91"></a> 共享内存映射 `SmemLayoutPT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutA{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L235)

<a id="type-e68d592c6bb4fc-0a0724"></a> tile 几何 `TileShapeDQ` 在此特化采用 `_32`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L237)

<a id="type-e68d592c6bb4fc-1854c3"></a> `SmemShapeDQ` 的形状在该实例绑定为 `Shape<TileShapeQ, TileShapeDQ, Int<kStagesReduceTmaStore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L241)

<a id="type-e68d592c6bb4fc-814369"></a> 共享内存映射 `SmemLayoutDQ` 在此特化采用 `decltype(tile_to_shape(SmemAtomDQ{}, SmemShapeDQ{}, Step<_2, _1, _3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L242)

<a id="type-e68d592c6bb4fc-bf71ae"></a> 坐标步长 `TensorStride` 在此特化采用 `TensorStrideContiguousK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L287)

<a id="type-e68d592c6bb4fc-9ab915"></a> `RowTensorStride` 的步幅描述在该实例绑定为 `Stride<_1, Stride<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L288)

<a id="type-dbbfd58f30f438"></a> **`Sm100FmhaFwdKernelTmaWarpspecialized::SharedStorage`**。

<a id="type-dbbfd58f30f438-aadb58"></a> 回写路径 `MainloopEpilogueStorage` 在此特化采用 `std::conditional_t<IsPersistent, std::conditional_t<IsMla, std::conditional_t<CollectiveMainloop::IsOrderLoadEpilogue, UnionType, StructType>, StructType>, UnionType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L179)

<a id="type-ea77cc2b86053a"></a> **`Sm100FmhaMlaKernelTmaWarpspecialized`**。

<a id="type-ea77cc2b86053a-430c84"></a> tile 几何 `TileShapeH` 在此特化采用 `tuple_element_t<0, TileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L84)

<a id="type-ea77cc2b86053a-9b92be"></a> tile 几何 `TileShapeS` 在此特化采用 `tuple_element_t<1, TileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L85)

<a id="type-ea77cc2b86053a-0fa063"></a> tile 几何 `TileShapeD` 在此特化采用 `tuple_element_t<2, TileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L86)

<a id="type-ea77cc2b86053a-db0382"></a> tile 几何 `TileShapeL` 在此特化采用 `tuple_element_t<0, TileShapeD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L88)

<a id="type-ea77cc2b86053a-585dbd"></a> tile 几何 `TileShapeR` 在此特化采用 `tuple_element_t<1, TileShapeD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L89)

<a id="type-ea77cc2b86053a-894037"></a> `TensorStride` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L93)

<a id="type-ea77cc2b86053a-6331c8"></a> `TileShapeQK` 的形状在该实例绑定为 `Shape<TileShapeH, TileShapeS, decltype(TileShapeR{} / _1{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L115)

<a id="type-ea77cc2b86053a-430d8d"></a> 矩阵乘加路径 `TiledMmaQK` 随 `CollectiveMmaQK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L129)

<a id="type-ea77cc2b86053a-e7ae45"></a> CTA tile `CtaShapeQK` 随 `CollectiveMmaQK` 的关联类型 `CtaShape_MNK` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L130)

<a id="type-ea77cc2b86053a-72761d"></a> `TileShapePV` 的形状在该实例绑定为 `Shape<TileShapeH, _256, _32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L133)

<a id="type-ea77cc2b86053a-6d880b"></a> 坐标步长 `TransposeTensorStride` 在此特化采用 `decltype(select<1,0,2>(TensorStride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L134)

<a id="type-ea77cc2b86053a-5a2c1b"></a> CTA tile `CtaShapePV` 随 `CollectiveMmaPV` 的关联类型 `CtaShape_MNK` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L146)

<a id="type-ea77cc2b86053a-1e0b50"></a> 矩阵乘加路径 `TiledMmaPV` 随 `CollectiveMmaPV` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L149)

<a id="type-ea77cc2b86053a-eecef3"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<IterationsQK>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L182)

<a id="type-ea77cc2b86053a-3c5907"></a> 共享内存映射 `SmemLayoutKC` 随 `CollectiveMmaQK` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L183)

<a id="type-ea77cc2b86053a-46bcba"></a> 共享内存映射 `SmemLayoutVC` 随 `CollectiveMmaPV` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L184)

<a id="type-ea77cc2b86053a-cf56f2"></a> 共享内存映射 `SmemLayoutP` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutA{}, make_shape(Int<IterationsPV_K>{}, _2{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L185)

<a id="type-ea77cc2b86053a-997bfe"></a> 共享内存映射 `SmemLayoutOut` 在此特化采用 `decltype(take<0,2>(typename CollectiveMmaQK::CtaShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L186)

<a id="type-ea77cc2b86053a-b39e42"></a> tile 几何 `TileShapeAcc` 在此特化采用 `decltype(take<0,2>(typename CollectiveMmaPV::CtaShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L187)

<a id="type-ea77cc2b86053a-76ff84"></a> 全局内存映射 `GmemLayout` 在此特化采用 `decltype(make_layout(Shape<int,int,int>{}, Stride<int64_t, _1, int64_t>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L300)

<a id="type-ea77cc2b86053a-d4f258"></a> 共享内存映射 `SmemLayout` 在此特化采用 `decltype(make_layout(TileShapeAcc{}, LayoutRight{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L301)

<a id="type-4ecf4e65ef363f"></a> **`Sm100FmhaMlaKernelTmaWarpspecialized::epilogue`**。条件 `条件分支 (split_kv > 1)`。

<a id="type-4ecf4e65ef363f-00887a"></a> 元素或操作数表示 `ElementOutAcc` 在此特化采用 `ElementAcc`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1841)

<a id="type-3901659e016948"></a> **`Sm100FmhaMlaKernelTmaWarpspecialized::epilogue_reduction`**。

<a id="type-3901659e016948-30746e"></a> 回写路径 `EpilogueLinearCombination` 在此特化采用 `epilogue::thread::LinearCombination<ElementOut, 1, ElementAcc, ElementAcc, epilogue::thread::ScaleType::OnlyAlphaScaling>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2023)

<a id="type-54199c910883de"></a> **`Sm100MixedInputBlockwiseScaleConfig`**。

<a id="type-54199c910883de-43a22d"></a> `ShapeScale` 的形状在该实例绑定为 `Shape<Shape<Int<SFVecSizeMN>, int32_t>, Shape<Int<SFVecSizeK>, int32_t>, int32_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_mixed_dtype_blockwise_layout.hpp#L51)

<a id="type-54199c910883de-bd52b1"></a> 坐标步长 `StrideScale` 在此特化采用 `conditional_t<majorSFA == UMMA::Major::MN, Stride<Stride<_0,_1>,Stride<_0,int32_t>, int32_t>, Stride<Stride<_0,int32_t>,Stride<_0,_1>, int32_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_mixed_dtype_blockwise_layout.hpp#L53)

<a id="type-54199c910883de-07938b"></a> `LayoutScale` 的坐标映射在该实例绑定为 `Layout<ShapeScale, StrideScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_mixed_dtype_blockwise_layout.hpp#L57)

<a id="type-9c7dbeac6c422b"></a> **`Sm10x11xOnly`**。条件 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。

<a id="type-9c7dbeac6c422b-8a72ad"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `\ Sm10x11xOnly<gemm::kernel::GemmUniversal<Shape<int, int, int, int>, \ CollectiveMainloop, CollectiveEpilogue, \ gemm::PersistentScheduler>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L164)

<a id="type-9c7dbeac6c422b-ccd806"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `\ typename Gemm::GemmKernel::CollectiveMainloop::Sm1xxBlkScaledConfig`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L177)

<a id="type-9c7dbeac6c422b-8a6439"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L181)

<a id="type-9c7dbeac6c422b-1173ef"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L182)

<a id="type-9c7dbeac6c422b-ad198b"></a> 元素或操作数表示 `ElementOutput__` 在此特化采用 `\ typename platform::conditional<platform::is_same<T, half>::value, \ half_t, T>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L238)

<a id="type-9c7dbeac6c422b-d38a32"></a> 元素或操作数表示 `ElementOutput_` 在此特化采用 `typename platform::conditional< \ platform::is_same<ElementOutput__, float>::value, float, ElementOutput__>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L241)

<a id="type-9c7dbeac6c422b-d28995"></a> 元素或操作数表示 `ElementOutput` 在此特化采用 `typename platform::conditional< \ platform::is_same<ElementOutput_, SafeBF16>::value, bfloat16_t, \ ElementOutput_>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L243)

<a id="type-d557f88c218ebc"></a> **`Sm10x11xOnly`**。条件 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。

<a id="type-d557f88c218ebc-8a72ad"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `\ Sm10x11xOnly<gemm::kernel::GemmUniversal<Shape<int, int, int, int>, \ CollectiveMainloop, CollectiveEpilogue, \ gemm::PersistentScheduler>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L164)

<a id="type-d557f88c218ebc-ccd806"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `\ typename Gemm::GemmKernel::CollectiveMainloop::Sm1xxBlkScaledConfig`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L177)

<a id="type-d557f88c218ebc-e1c467"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L181)

<a id="type-d557f88c218ebc-f140cc"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L182)

<a id="type-d557f88c218ebc-ad198b"></a> 元素或操作数表示 `ElementOutput__` 在此特化采用 `\ typename platform::conditional<platform::is_same<T, half>::value, \ half_t, T>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L238)

<a id="type-d557f88c218ebc-d38a32"></a> 元素或操作数表示 `ElementOutput_` 在此特化采用 `typename platform::conditional< \ platform::is_same<ElementOutput__, float>::value, float, ElementOutput__>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L241)

<a id="type-d557f88c218ebc-d28995"></a> 元素或操作数表示 `ElementOutput` 在此特化采用 `typename platform::conditional< \ platform::is_same<ElementOutput_, SafeBF16>::value, bfloat16_t, \ ElementOutput_>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L243)

<a id="type-5817a7ecbd2fc2"></a> **`Sm1xxBlockScaledConfig`**。

<a id="type-5817a7ecbd2fc2-085974"></a> 缩放表示 `Sm1xxBlkScaledChunk` 在此特化采用 `Sm1xxBlockScaledBasicChunk<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L66)

<a id="type-5817a7ecbd2fc2-93705c"></a> 坐标到存储偏移的映射 `LayoutSF` 在此特化采用 `decltype(blocked_product(SfAtom{}, make_layout( make_shape(int32_t(0), int32_t(0), int32_t(0)), make_stride(int32_t(0), _1{}, int32_t(0)))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L71)

<a id="type-d7590a1a4f6b14"></a> **`Sm1xxBlockScaledConfig::deduce_smem_layoutSFA`**。

<a id="type-d7590a1a4f6b14-3a93d2"></a> `mnBasicBlockShape` 的形状在该实例绑定为 32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L113)

<a id="type-d7590a1a4f6b14-f40a83"></a> `mnBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_16,_4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L114)

<a id="type-d7590a1a4f6b14-29a51f"></a> `kBasicBlockShape` 的形状在该实例绑定为 `Shape<Int<SFVecSize>, Int<MMA_NSF>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L115)

<a id="type-d7590a1a4f6b14-294be1"></a> `kBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_0, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L116)

<a id="type-d7590a1a4f6b14-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L119)

<a id="type-d7590a1a4f6b14-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L122)

<a id="type-d7590a1a4f6b14-8fcb12"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(make_layout(sSFA_shape{}, sSFA_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L137)

<a id="type-58cf86ddee97c6"></a> **`Sm1xxBlockScaledConfig::deduce_smem_layoutSFB`**。

<a id="type-58cf86ddee97c6-3a93d2"></a> `mnBasicBlockShape` 的形状在该实例绑定为 32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L148)

<a id="type-58cf86ddee97c6-f40a83"></a> `mnBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_16,_4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L149)

<a id="type-58cf86ddee97c6-29a51f"></a> `kBasicBlockShape` 的形状在该实例绑定为 `Shape<Int<SFVecSize>, Int<MMA_NSF>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L150)

<a id="type-58cf86ddee97c6-294be1"></a> `kBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_0, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L151)

<a id="type-58cf86ddee97c6-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L154)

<a id="type-58cf86ddee97c6-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L157)

<a id="type-58cf86ddee97c6-82b1a8"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(make_layout(sSFB_shape{}, sSFB_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L175)

<a id="type-c30b8d6cbb496f"></a> **`Sm1xxBlockScaledOutputConfig`**。

<a id="type-c30b8d6cbb496f-615b38"></a> 缩放表示 `Sm1xxBlkScaledChunk` 在此特化采用 `detail::Sm1xxBlockScaledBasicChunk<SFVecSize, major>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L186)

<a id="type-c30b8d6cbb496f-901b40"></a> 坐标到存储偏移的映射 `LayoutKMajorSF` 在此特化采用 `decltype(blocked_product(SfAtom{}, make_layout(make_shape (int32_t(0), int32_t(0), int32_t(0)), make_stride(int32_t(0), _1{}, int32_t(0)))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L191)

<a id="type-c30b8d6cbb496f-405e11"></a> 坐标到存储偏移的映射 `LayoutMNMajorSF` 在此特化采用 `decltype(blocked_product(SfAtom{}, make_layout(make_shape (int32_t(0), int32_t(0), int32_t(0)), make_stride( _1{}, int32_t(0), int32_t(0)))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L194)

<a id="type-c30b8d6cbb496f-8b82ed"></a> 坐标到存储偏移的映射 `LayoutSF` 在此特化采用 `conditional_t<major == UMMA::Major::K, LayoutKMajorSF, LayoutMNMajorSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L197)

<a id="type-e61bbe4b4aa01c"></a> **`UMMA`**。

<a id="type-e61bbe4b4aa01c-f764fd"></a> 坐标到存储偏移的映射 `Layout_MN_SW128_32B_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<2,5,2>, smem_ptr_flag, Layout<Shape< _1024,_4>,Stride<_1, _1024>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L72)

<a id="type-e61bbe4b4aa01c-f65ce4"></a> 坐标到存储偏移的映射 `Layout_MN_SW128_32B_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_MN_SW128_32B_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L75)

<a id="type-e61bbe4b4aa01c-e64f4f"></a> 坐标到存储偏移的映射 `Layout_INTER_SpAtom` 在此特化采用 `typename conditional<tnsp == UMMA::Major::MN, Layout_MN_INTER_SpAtom<Type,S>, Layout_K_INTER_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L96)

<a id="type-e61bbe4b4aa01c-cc01b5"></a> 坐标到存储偏移的映射 `Layout_SW32_SpAtom` 在此特化采用 `typename conditional<tnsp == UMMA::Major::MN, Layout_MN_SW32_SpAtom<Type,S>, Layout_K_SW32_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L100)

<a id="type-e61bbe4b4aa01c-601322"></a> 坐标到存储偏移的映射 `Layout_SW64_SpAtom` 在此特化采用 `typename conditional<tnsp == UMMA::Major::MN, Layout_MN_SW64_SpAtom<Type,S>, Layout_K_SW64_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L104)

<a id="type-e61bbe4b4aa01c-ff464c"></a> 坐标到存储偏移的映射 `Layout_SW128_SpAtom` 在此特化采用 `typename conditional<tnsp == UMMA::Major::MN, Layout_MN_SW128_SpAtom<Type,S>, Layout_K_SW128_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L108)

<a id="type-7828411d8be3f3"></a> **`UMMA`**。

<a id="type-7828411d8be3f3-f764fd"></a> 坐标到存储偏移的映射 `Layout_MN_SW128_32B_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<2,5,2>, smem_ptr_flag, Layout<Shape< _1024,_4>,Stride<_1, _1024>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L71)

<a id="type-7828411d8be3f3-f65ce4"></a> 坐标到存储偏移的映射 `Layout_MN_SW128_32B_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_MN_SW128_32B_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L74)

<a id="type-db7662bc4ce816"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x128x256_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-db7662bc4ce816-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L66)

<a id="type-db7662bc4ce816-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L67)

<a id="type-db7662bc4ce816-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L112)

<a id="type-db7662bc4ce816-5232d0"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L125)

<a id="type-8edf836f377e5f"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x128x256_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-8edf836f377e5f-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L66)

<a id="type-8edf836f377e5f-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L67)

<a id="type-8edf836f377e5f-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L112)

<a id="type-8edf836f377e5f-5232d0"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L125)

<a id="type-5f4cfeb3d092f0"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x192x256_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-5f4cfeb3d092f0-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L142)

<a id="type-5f4cfeb3d092f0-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L143)

<a id="type-5f4cfeb3d092f0-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L188)

<a id="type-5f4cfeb3d092f0-5232d0"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L201)

<a id="type-0292fc1ccf6e0f"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x192x256_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0292fc1ccf6e0f-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L142)

<a id="type-0292fc1ccf6e0f-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L143)

<a id="type-0292fc1ccf6e0f-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L188)

<a id="type-0292fc1ccf6e0f-5232d0"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L201)

<a id="type-88af8a55c8bf1f"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x256x256_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-88af8a55c8bf1f-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L218)

<a id="type-88af8a55c8bf1f-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L219)

<a id="type-88af8a55c8bf1f-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L264)

<a id="type-88af8a55c8bf1f-5232d0"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L277)

<a id="type-7407fbb1784e5b"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x256x256_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-7407fbb1784e5b-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L218)

<a id="type-7407fbb1784e5b-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L219)

<a id="type-7407fbb1784e5b-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L264)

<a id="type-7407fbb1784e5b-5232d0"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L277)

<a id="type-ce8555aefbe503"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_256x128x256_0_vs32_tnt_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-ce8555aefbe503-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L294)

<a id="type-ce8555aefbe503-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L295)

<a id="type-ce8555aefbe503-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L340)

<a id="type-ce8555aefbe503-5232d0"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L353)

<a id="type-5adc02c35706a9"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_256x128x256_0_vs32_tnt_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-5adc02c35706a9-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L294)

<a id="type-5adc02c35706a9-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L295)

<a id="type-5adc02c35706a9-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L340)

<a id="type-5adc02c35706a9-5232d0"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L353)

<a id="type-6076e705066fe0"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_256x192x256_0_vs32_tnt_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6076e705066fe0-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L370)

<a id="type-6076e705066fe0-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L371)

<a id="type-6076e705066fe0-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L416)

<a id="type-6076e705066fe0-5232d0"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L429)

<a id="type-71e63b7759a7b7"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_256x192x256_0_vs32_tnt_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-71e63b7759a7b7-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L370)

<a id="type-71e63b7759a7b7-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L371)

<a id="type-71e63b7759a7b7-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L416)

<a id="type-71e63b7759a7b7-5232d0"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L429)

<a id="type-bad02f6131a292"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_256x256x256_0_vs32_tnt_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-bad02f6131a292-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L446)

<a id="type-bad02f6131a292-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L447)

<a id="type-bad02f6131a292-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L492)

<a id="type-bad02f6131a292-5232d0"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L505)

<a id="type-d8e0db55a394a3"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_256x256x256_0_vs32_tnt_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d8e0db55a394a3-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L446)

<a id="type-d8e0db55a394a3-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L447)

<a id="type-d8e0db55a394a3-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L492)

<a id="type-d8e0db55a394a3-5232d0"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L505)

<a id="type-5882fdf5010a58"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_128x128x256_0_vs32_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-5882fdf5010a58-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L66)

<a id="type-5882fdf5010a58-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L67)

<a id="type-5882fdf5010a58-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L112)

<a id="type-5882fdf5010a58-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L125)

<a id="type-c9d17ccb3a5d40"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_128x128x256_0_vs32_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c9d17ccb3a5d40-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L66)

<a id="type-c9d17ccb3a5d40-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L67)

<a id="type-c9d17ccb3a5d40-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L112)

<a id="type-c9d17ccb3a5d40-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L125)

<a id="type-83e77491475cfa"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_128x128x256_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-83e77491475cfa-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L66)

<a id="type-83e77491475cfa-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L67)

<a id="type-83e77491475cfa-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L112)

<a id="type-83e77491475cfa-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L125)

<a id="type-d9b87dcb665d87"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_128x128x256_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d9b87dcb665d87-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L66)

<a id="type-d9b87dcb665d87-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L67)

<a id="type-d9b87dcb665d87-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L112)

<a id="type-d9b87dcb665d87-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L125)

<a id="type-a62d9fcbfcf7ea"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_128x192x256_0_vs32_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a62d9fcbfcf7ea-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L142)

<a id="type-a62d9fcbfcf7ea-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L143)

<a id="type-a62d9fcbfcf7ea-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L188)

<a id="type-a62d9fcbfcf7ea-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L201)

<a id="type-d3238e78888661"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_128x192x256_0_vs32_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d3238e78888661-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L142)

<a id="type-d3238e78888661-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L143)

<a id="type-d3238e78888661-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L188)

<a id="type-d3238e78888661-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L201)

<a id="type-e9fe42c956084c"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_128x192x256_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e9fe42c956084c-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L142)

<a id="type-e9fe42c956084c-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L143)

<a id="type-e9fe42c956084c-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L188)

<a id="type-e9fe42c956084c-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L201)

<a id="type-b252f809074fd1"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_128x192x256_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b252f809074fd1-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L142)

<a id="type-b252f809074fd1-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L143)

<a id="type-b252f809074fd1-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L188)

<a id="type-b252f809074fd1-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L201)

<a id="type-597d3d83695daa"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_128x256x256_0_vs32_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-597d3d83695daa-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L218)

<a id="type-597d3d83695daa-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L219)

<a id="type-597d3d83695daa-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L264)

<a id="type-597d3d83695daa-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L277)

[返回SM100 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
