# SM90 gemm · 构建器与关联类型（6）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-986476a22c6026"></a> **`SharedStorage`**。

<a id="type-986476a22c6026-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L122)

<a id="type-986476a22c6026-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L123)

<a id="type-ea582d7f2e4126"></a> **`SharedStorage`**。

<a id="type-ea582d7f2e4126-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized.hpp#L99)

<a id="type-ea582d7f2e4126-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized.hpp#L100)

<a id="type-6a4204bb67c748"></a> **`SharedStorage`**。

<a id="type-6a4204bb67c748-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L108)

<a id="type-6a4204bb67c748-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L109)

<a id="type-8ba2670bfd14a1"></a> **`SharedStorage`**。

<a id="type-8ba2670bfd14a1-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L110)

<a id="type-8ba2670bfd14a1-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L111)

<a id="type-6c9d3003cee23b"></a> **`SharedStorage`**。

<a id="type-6c9d3003cee23b-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L123)

<a id="type-6c9d3003cee23b-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L124)

<a id="type-908e3b9afe3829"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-908e3b9afe3829-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L130)

<a id="type-82e04ae35d59eb"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-82e04ae35d59eb-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L128)

<a id="type-57a4f923b5d64b"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-57a4f923b5d64b-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L165)

<a id="type-57a4f923b5d64b-d2c5b4"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 在此特化采用 `MathWarpGroupOrderBarrierSharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L167)

<a id="type-a43b454830656c"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-a43b454830656c-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L167)

<a id="type-a43b454830656c-d2c5b4"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 在此特化采用 `MathWarpGroupOrderBarrierSharedStorage`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L169)

<a id="type-6fe12081f8f6f4"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-6fe12081f8f6f4-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L135)

<a id="type-6fe12081f8f6f4-385da1"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 随 `MathWarpGroupOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L137)

<a id="type-d89029d7a6f414"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-d89029d7a6f414-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L127)

<a id="type-5a7639f6b21c24"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-5a7639f6b21c24-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L165)

<a id="type-6701da375aa224"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-6701da375aa224-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L128)

<a id="type-fc9938cf1c5736"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-fc9938cf1c5736-7b9531"></a> 生产消费流水结构 `TileSchedulerPipelineStorage` 随 `TileScheduler` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L207)

<a id="type-fc9938cf1c5736-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L208)

<a id="type-45ba8ab57da433"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-45ba8ab57da433-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L114)

<a id="type-44e2f3f3d77f43"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-44e2f3f3d77f43-7b9531"></a> 生产消费流水结构 `TileSchedulerPipelineStorage` 随 `TileScheduler` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L195)

<a id="type-44e2f3f3d77f43-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L196)

<a id="type-44e2f3f3d77f43-d2c5b4"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 在此特化采用 `MathWarpGroupOrderBarrierSharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L198)

<a id="type-4a1d753aead913"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-4a1d753aead913-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L127)

<a id="type-a468f74c89ee21"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-a468f74c89ee21-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L128)

<a id="type-5f57245285ea8f"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-5f57245285ea8f-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L130)

<a id="type-06513ca9ae82f8"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-06513ca9ae82f8-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L138)

<a id="type-06513ca9ae82f8-385da1"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 随 `MathWarpGroupOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L140)

<a id="type-c5b52911e2b9f6"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-c5b52911e2b9f6-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L130)

<a id="type-7165a4cb6b43e8"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-7165a4cb6b43e8-7b9531"></a> 生产消费流水结构 `TileSchedulerPipelineStorage` 随 `TileScheduler` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L189)

<a id="type-7165a4cb6b43e8-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L190)

<a id="type-74493dfcff3637"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-74493dfcff3637-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L165)

<a id="type-761972090bf083"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-761972090bf083-7b9531"></a> 生产消费流水结构 `TileSchedulerPipelineStorage` 随 `TileScheduler` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L207)

<a id="type-761972090bf083-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L208)

<a id="type-9fa61c1c263639"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-9fa61c1c263639-7b9531"></a> 生产消费流水结构 `TileSchedulerPipelineStorage` 随 `TileScheduler` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L213)

<a id="type-9fa61c1c263639-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L214)

<a id="type-9fa61c1c263639-d2c5b4"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 在此特化采用 `MathWarpGroupOrderBarrierSharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L216)

<a id="type-a8ed99549085cb"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-a8ed99549085cb-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L134)

<a id="type-a8ed99549085cb-385da1"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 随 `MathWarpGroupOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L136)

<a id="type-935d6df535e14a"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-935d6df535e14a-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L131)

<a id="type-6e305f32d1823d"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-6e305f32d1823d-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L117)

<a id="type-dc2c858a360f16"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-dc2c858a360f16-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L138)

<a id="type-dc2c858a360f16-385da1"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 随 `MathWarpGroupOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L140)

<a id="type-b673b6d0371510"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-b673b6d0371510-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L118)

<a id="type-c35c4bfe75706b"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-c35c4bfe75706b-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L165)

<a id="type-c3186c45c9f594"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-c3186c45c9f594-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L131)

<a id="type-856359d8788364"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-856359d8788364-7b9531"></a> 生产消费流水结构 `TileSchedulerPipelineStorage` 随 `TileScheduler` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L213)

<a id="type-856359d8788364-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L214)

<a id="type-856359d8788364-d2c5b4"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 在此特化采用 `MathWarpGroupOrderBarrierSharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L216)

<a id="type-8692f2e06fe11c"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-8692f2e06fe11c-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L128)

<a id="type-f21d7e290c4fc9"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-f21d7e290c4fc9-7b9531"></a> 生产消费流水结构 `TileSchedulerPipelineStorage` 随 `TileScheduler` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L189)

<a id="type-f21d7e290c4fc9-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L190)

<a id="type-90a241c4d143b8"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-90a241c4d143b8-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L167)

<a id="type-90a241c4d143b8-d2c5b4"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 在此特化采用 `MathWarpGroupOrderBarrierSharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L169)

<a id="type-02a1f25b2f641b"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-02a1f25b2f641b-7b9531"></a> 生产消费流水结构 `TileSchedulerPipelineStorage` 随 `TileScheduler` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L195)

<a id="type-02a1f25b2f641b-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L196)

<a id="type-02a1f25b2f641b-d2c5b4"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 在此特化采用 `MathWarpGroupOrderBarrierSharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L198)

<a id="type-e42871959865c4"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-e42871959865c4-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L118)

<a id="type-93411fe08553c3"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-93411fe08553c3-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L130)

<a id="type-542f1afcbe4cfc"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-542f1afcbe4cfc-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L167)

<a id="type-542f1afcbe4cfc-d2c5b4"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 在此特化采用 `MathWarpGroupOrderBarrierSharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L169)

<a id="type-368defae934067"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-368defae934067-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L131)

<a id="type-f56ce6f7c29f0e"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-f56ce6f7c29f0e-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L138)

<a id="type-f56ce6f7c29f0e-385da1"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 随 `MathWarpGroupOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L140)

<a id="type-bbd08d6aa4b198"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-bbd08d6aa4b198-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L165)

<a id="type-04ce5ac8a7f941"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-04ce5ac8a7f941-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized_pingpong.hpp#L122)

<a id="type-04ce5ac8a7f941-d2c5b4"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 在此特化采用 `MathWarpGroupOrderBarrierSharedStorage`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized_pingpong.hpp#L124)

<a id="type-dd9e65de07c779"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-dd9e65de07c779-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L131)

<a id="type-e430980adabd58"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-e430980adabd58-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L136)

<a id="type-e430980adabd58-385da1"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 随 `MathWarpGroupOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L138)

<a id="type-d61024787cd115"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-d61024787cd115-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L146)

<a id="type-d61024787cd115-d2c5b4"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 在此特化采用 `MathWarpGroupOrderBarrierSharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L148)

<a id="type-1e0771c852f37e"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-1e0771c852f37e-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L130)

<a id="type-ae65a7b09e8728"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-ae65a7b09e8728-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L135)

<a id="type-22c1ad6b443e8c"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-22c1ad6b443e8c-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L151)

<a id="type-9f030c6b151a70"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-9f030c6b151a70-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L138)

<a id="type-9f030c6b151a70-385da1"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 随 `MathWarpGroupOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L140)

<a id="type-ef077d4d701c62"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-ef077d4d701c62-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L167)

<a id="type-ef077d4d701c62-d2c5b4"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 在此特化采用 `MathWarpGroupOrderBarrierSharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L169)

<a id="type-d4a0a2dbfb23c9"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-d4a0a2dbfb23c9-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized.hpp#L107)

<a id="type-2c41dc4f1d415c"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-2c41dc4f1d415c-7b9531"></a> 生产消费流水结构 `TileSchedulerPipelineStorage` 随 `TileScheduler` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L195)

<a id="type-2c41dc4f1d415c-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L196)

<a id="type-2c41dc4f1d415c-d2c5b4"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 在此特化采用 `MathWarpGroupOrderBarrierSharedStorage`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L198)

<a id="type-166fdcef49e60b"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-166fdcef49e60b-7b9531"></a> 生产消费流水结构 `TileSchedulerPipelineStorage` 随 `TileScheduler` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L189)

<a id="type-166fdcef49e60b-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L190)

<a id="type-99d3ec7f8bf0df"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-99d3ec7f8bf0df-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L116)

<a id="type-302be037b3c04d"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-302be037b3c04d-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L118)

<a id="type-f7bbb9d265c58a"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-f7bbb9d265c58a-7b9531"></a> 生产消费流水结构 `TileSchedulerPipelineStorage` 随 `TileScheduler` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L188)

<a id="type-f7bbb9d265c58a-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L189)

<a id="type-86d57005b07e84"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-86d57005b07e84-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L131)

<a id="type-7d79c661d433b1"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-7d79c661d433b1-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L128)

<a id="type-89f40c10878bb4"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-89f40c10878bb4-7b9531"></a> 生产消费流水结构 `TileSchedulerPipelineStorage` 随 `TileScheduler` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L194)

<a id="type-89f40c10878bb4-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L195)

<a id="type-89f40c10878bb4-d2c5b4"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 在此特化采用 `MathWarpGroupOrderBarrierSharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L197)

<a id="type-d5a0f4c0f2a2ce"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-d5a0f4c0f2a2ce-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L220)

<a id="type-d5a0f4c0f2a2ce-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L221)

<a id="type-0ae0ec4cedc0f9"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-0ae0ec4cedc0f9-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L210)

<a id="type-0ae0ec4cedc0f9-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L211)

<a id="type-71b5a55abe1182"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-71b5a55abe1182-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L202)

<a id="type-71b5a55abe1182-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L203)

<a id="type-6676f3a8f7df66"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-6676f3a8f7df66-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L220)

<a id="type-6676f3a8f7df66-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L221)

<a id="type-be52e19a889aad"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-be52e19a889aad-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L228)

<a id="type-be52e19a889aad-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L229)

<a id="type-43d014dd390fe7"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-43d014dd390fe7-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L228)

<a id="type-43d014dd390fe7-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L229)

<a id="type-d71acd7e421982"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-d71acd7e421982-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L202)

<a id="type-d71acd7e421982-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L203)

<a id="type-3d3b8c09be973d"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-3d3b8c09be973d-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L210)

<a id="type-3d3b8c09be973d-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L211)

<a id="type-ccc6c07f7d15ce"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-ccc6c07f7d15ce-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L210)

<a id="type-ccc6c07f7d15ce-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L211)

<a id="type-cbc103a47947a0"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-cbc103a47947a0-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L202)

<a id="type-cbc103a47947a0-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L203)

<a id="type-8e2516f8e91595"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-8e2516f8e91595-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L201)

<a id="type-8e2516f8e91595-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L202)

<a id="type-60d06510d5d28f"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-60d06510d5d28f-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L209)

<a id="type-60d06510d5d28f-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L210)

<a id="type-c5440a6d24f5f9"></a> **`SharedStorage::TensorStorage`**。

<a id="type-c5440a6d24f5f9-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L120)

<a id="type-c5440a6d24f5f9-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L121)

<a id="type-251534c85eadf6"></a> **`SharedStorage::TensorStorage`**。

<a id="type-251534c85eadf6-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L178)

<a id="type-251534c85eadf6-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L179)

[返回SM90 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-2a596255a)
