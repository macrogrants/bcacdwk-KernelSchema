# SM100 gemm · 构建器与关联类型（7）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-648cc1d098f905"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-648cc1d098f905-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L218)

<a id="type-648cc1d098f905-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L221)

<a id="type-7ebdef69d7b59a"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-7ebdef69d7b59a-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L190)

<a id="type-7ebdef69d7b59a-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L192)

<a id="type-48ef5a9805f1fe"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-48ef5a9805f1fe-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L180)

<a id="type-48ef5a9805f1fe-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L182)

<a id="type-172f6ffacdf894"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-172f6ffacdf894-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L181)

<a id="type-172f6ffacdf894-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L183)

<a id="type-6c39f6d35dbc55"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-6c39f6d35dbc55-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L191)

<a id="type-6c39f6d35dbc55-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L193)

<a id="type-5267942c09ebdd"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-5267942c09ebdd-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L202)

<a id="type-5267942c09ebdd-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L204)

<a id="type-922e01cde05ec0"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-922e01cde05ec0-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L218)

<a id="type-922e01cde05ec0-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L221)

<a id="type-28f52055712a6a"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-28f52055712a6a-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L170)

<a id="type-28f52055712a6a-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L172)

<a id="type-28f52055712a6a-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L174)

<a id="type-065b7aec27e1bc"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-065b7aec27e1bc-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L186)

<a id="type-065b7aec27e1bc-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L188)

<a id="type-065b7aec27e1bc-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L190)

<a id="type-9b501b0755a13b"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-9b501b0755a13b-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L219)

<a id="type-9b501b0755a13b-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L222)

<a id="type-acd61c70413165"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-acd61c70413165-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L191)

<a id="type-acd61c70413165-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L193)

<a id="type-effa0f2697dc44"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-effa0f2697dc44-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L191)

<a id="type-effa0f2697dc44-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L193)

<a id="type-effa0f2697dc44-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L195)

<a id="type-2df9f0912f4dcd"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-2df9f0912f4dcd-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L232)

<a id="type-2df9f0912f4dcd-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L235)

<a id="type-252c4451baa516"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-252c4451baa516-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L191)

<a id="type-252c4451baa516-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L193)

<a id="type-252c4451baa516-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L195)

<a id="type-a11ba7096bba6b"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-a11ba7096bba6b-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L164)

<a id="type-a11ba7096bba6b-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L166)

<a id="type-a11ba7096bba6b-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L168)

<a id="type-bcfc197200b783"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-bcfc197200b783-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L202)

<a id="type-bcfc197200b783-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L204)

<a id="type-d0a28baff766c2"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-d0a28baff766c2-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L180)

<a id="type-d0a28baff766c2-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L182)

<a id="type-b712109bb56354"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-b712109bb56354-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L193)

<a id="type-b712109bb56354-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L195)

<a id="type-b712109bb56354-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L197)

<a id="type-39760b0fcbd79a"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-39760b0fcbd79a-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L184)

<a id="type-39760b0fcbd79a-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L186)

<a id="type-39760b0fcbd79a-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L188)

<a id="type-923395470eff95"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-923395470eff95-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L181)

<a id="type-923395470eff95-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L183)

<a id="type-c3129c37896839"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-c3129c37896839-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L165)

<a id="type-c3129c37896839-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L168)

<a id="type-76a699c657d690"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-76a699c657d690-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L191)

<a id="type-76a699c657d690-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L193)

<a id="type-76a699c657d690-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L195)

<a id="type-49976f87db06ec"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-49976f87db06ec-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L177)

<a id="type-49976f87db06ec-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L179)

<a id="type-74d5f1b1bec559"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-74d5f1b1bec559-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L180)

<a id="type-74d5f1b1bec559-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L182)

<a id="type-ff0ba6a69f2fa3"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-ff0ba6a69f2fa3-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L165)

<a id="type-ff0ba6a69f2fa3-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L168)

<a id="type-9123153dce031a"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-9123153dce031a-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L184)

<a id="type-9123153dce031a-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L186)

<a id="type-9123153dce031a-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L188)

<a id="type-d053ad57d5d10e"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-d053ad57d5d10e-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L164)

<a id="type-d053ad57d5d10e-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L166)

<a id="type-d053ad57d5d10e-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L168)

<a id="type-86ae185b0ccd94"></a> **`SharedStorage::PipelineStorageImplWithAsyncUpdate`**。

<a id="type-86ae185b0ccd94-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L253)

<a id="type-86ae185b0ccd94-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L255)

<a id="type-86ae185b0ccd94-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L257)

<a id="type-86ae185b0ccd94-6ad4b9"></a> 生产消费流水结构 `TensorMapReadyPipelineStorage` 随 `TensorMapReadyPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L269)

<a id="type-b3af4dfe127744"></a> **`SharedStorage::PipelineStorageImplWithAsyncUpdate`**。

<a id="type-b3af4dfe127744-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L253)

<a id="type-b3af4dfe127744-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L255)

<a id="type-b3af4dfe127744-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L257)

<a id="type-b3af4dfe127744-6ad4b9"></a> 生产消费流水结构 `TensorMapReadyPipelineStorage` 随 `TensorMapReadyPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L269)

<a id="type-5cb8fe8f031f8a"></a> **`SharedStorage::PipelineStorageImplWithAsyncUpdate`**。

<a id="type-5cb8fe8f031f8a-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L253)

<a id="type-5cb8fe8f031f8a-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L255)

<a id="type-5cb8fe8f031f8a-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L257)

<a id="type-5cb8fe8f031f8a-6ad4b9"></a> 生产消费流水结构 `TensorMapReadyPipelineStorage` 随 `TensorMapReadyPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L269)

<a id="type-4954ee744ed0bc"></a> **`SharedStorage::PipelineStorageImplWithAsyncUpdate`**。

<a id="type-4954ee744ed0bc-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L253)

<a id="type-4954ee744ed0bc-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L255)

<a id="type-4954ee744ed0bc-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L257)

<a id="type-4954ee744ed0bc-6ad4b9"></a> 生产消费流水结构 `TensorMapReadyPipelineStorage` 随 `TensorMapReadyPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L269)

<a id="type-74aa8e22051a13"></a> **`SharedStorage::PipelineStorageImplWithAsyncUpdate`**。

<a id="type-74aa8e22051a13-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L253)

<a id="type-74aa8e22051a13-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L255)

<a id="type-74aa8e22051a13-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L257)

<a id="type-74aa8e22051a13-6ad4b9"></a> 生产消费流水结构 `TensorMapReadyPipelineStorage` 随 `TensorMapReadyPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L269)

<a id="type-78cf45f825fc07"></a> **`SharedStorage::PipelineStorageImplWithoutAsyncUpdate`**。

<a id="type-78cf45f825fc07-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L236)

<a id="type-78cf45f825fc07-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L238)

<a id="type-78cf45f825fc07-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L240)

<a id="type-ff8dd6ba7f9f4c"></a> **`SharedStorage::PipelineStorageImplWithoutAsyncUpdate`**。

<a id="type-ff8dd6ba7f9f4c-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L236)

<a id="type-ff8dd6ba7f9f4c-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L238)

<a id="type-ff8dd6ba7f9f4c-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L240)

<a id="type-a1308f0d86f63d"></a> **`SharedStorage::PipelineStorageImplWithoutAsyncUpdate`**。

<a id="type-a1308f0d86f63d-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L236)

<a id="type-a1308f0d86f63d-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L238)

<a id="type-a1308f0d86f63d-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L240)

<a id="type-eae9c3fd67ba01"></a> **`SharedStorage::PipelineStorageImplWithoutAsyncUpdate`**。

<a id="type-eae9c3fd67ba01-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L236)

<a id="type-eae9c3fd67ba01-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L238)

<a id="type-eae9c3fd67ba01-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L240)

<a id="type-40cf902c2d4254"></a> **`SharedStorage::PipelineStorageImplWithoutAsyncUpdate`**。

<a id="type-40cf902c2d4254-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L236)

<a id="type-40cf902c2d4254-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L238)

<a id="type-40cf902c2d4254-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L240)

<a id="type-a06c0fa895acc6"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-a06c0fa895acc6-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L221)

<a id="type-a06c0fa895acc6-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L222)

<a id="type-11c516ec743e66"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-11c516ec743e66-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L212)

<a id="type-11c516ec743e66-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L213)

<a id="type-3101737de70edf"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-3101737de70edf-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L210)

<a id="type-3101737de70edf-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L211)

<a id="type-f4f02a87404685"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-f4f02a87404685-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L281)

<a id="type-f4f02a87404685-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L282)

<a id="type-cb601370522b12"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-cb601370522b12-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L210)

<a id="type-cb601370522b12-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L211)

<a id="type-dc1fb319991bd5"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-dc1fb319991bd5-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L221)

<a id="type-dc1fb319991bd5-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L222)

<a id="type-97caa252ef9400"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-97caa252ef9400-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L209)

<a id="type-97caa252ef9400-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L210)

<a id="type-382dcacd1602cd"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-382dcacd1602cd-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L281)

<a id="type-382dcacd1602cd-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L282)

<a id="type-2297cee55278da"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-2297cee55278da-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L281)

<a id="type-2297cee55278da-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L282)

<a id="type-f309107da8017a"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-f309107da8017a-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L221)

<a id="type-f309107da8017a-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L222)

<a id="type-fad3b1cd54f58e"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-fad3b1cd54f58e-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L203)

<a id="type-fad3b1cd54f58e-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L204)

<a id="type-f4513c623b2b40"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-f4513c623b2b40-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L209)

<a id="type-f4513c623b2b40-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L210)

<a id="type-fe999f4e58deed"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-fe999f4e58deed-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L209)

<a id="type-fe999f4e58deed-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L210)

<a id="type-c271f5c8bbba29"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-c271f5c8bbba29-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L221)

<a id="type-c271f5c8bbba29-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L222)

<a id="type-207e7531877f66"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-207e7531877f66-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L221)

<a id="type-207e7531877f66-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L222)

<a id="type-013d737ff0840a"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-013d737ff0840a-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L281)

<a id="type-013d737ff0840a-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L282)

<a id="type-4ed59628ec5062"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-4ed59628ec5062-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L213)

<a id="type-4ed59628ec5062-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L214)

<a id="type-c06572a92a879b"></a> **`SharedStorage::TensorMapStorage`**。

<a id="type-c06572a92a879b-4c1be1"></a> 回写路径 `EpilogueTensorMapStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L281)

<a id="type-c06572a92a879b-9e98c3"></a> 主循环路径 `MainloopTensorMapStorage` 随 `CollectiveMainloop` 的关联类型 `TensorMapStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L282)

<a id="type-71fd8ce6474640"></a> **`SharedStorage::TensorStorage`**。

<a id="type-71fd8ce6474640-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L228)

<a id="type-71fd8ce6474640-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L229)

<a id="type-a1980afee5bbf1"></a> **`SharedStorage::TensorStorage`**。

<a id="type-a1980afee5bbf1-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L219)

<a id="type-a1980afee5bbf1-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L220)

<a id="type-bf2e30745ed1a6"></a> **`SharedStorage::TensorStorage`**。

<a id="type-bf2e30745ed1a6-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L217)

<a id="type-bf2e30745ed1a6-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L218)

<a id="type-5c38b0181f1fd2"></a> **`SharedStorage::TensorStorage`**。

<a id="type-5c38b0181f1fd2-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L210)

<a id="type-5c38b0181f1fd2-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L211)

<a id="type-b47ca92722e9f6"></a> **`SharedStorage::TensorStorage`**。

<a id="type-b47ca92722e9f6-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L196)

<a id="type-b47ca92722e9f6-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L197)

<a id="type-693949b88f349d"></a> **`SharedStorage::TensorStorage`**。

<a id="type-693949b88f349d-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L288)

<a id="type-693949b88f349d-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L289)

<a id="type-835b4dbcadecea"></a> **`SharedStorage::TensorStorage`**。

<a id="type-835b4dbcadecea-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L181)

<a id="type-835b4dbcadecea-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L182)

<a id="type-2513700f2d990b"></a> **`SharedStorage::TensorStorage`**。

<a id="type-2513700f2d990b-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L199)

<a id="type-2513700f2d990b-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L200)

<a id="type-58fd3ecb50e5f4"></a> **`SharedStorage::TensorStorage`**。

<a id="type-58fd3ecb50e5f4-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L217)

<a id="type-58fd3ecb50e5f4-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L218)

<a id="type-fdcec8caa8faa8"></a> **`SharedStorage::TensorStorage`**。

<a id="type-fdcec8caa8faa8-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L228)

<a id="type-fdcec8caa8faa8-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L229)

<a id="type-bd0ad63ea74582"></a> **`SharedStorage::TensorStorage`**。

<a id="type-bd0ad63ea74582-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L182)

<a id="type-bd0ad63ea74582-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L183)

<a id="type-2e232ad9631064"></a> **`SharedStorage::TensorStorage`**。

<a id="type-2e232ad9631064-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L204)

<a id="type-2e232ad9631064-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L205)

<a id="type-49168a2e062126"></a> **`SharedStorage::TensorStorage`**。

<a id="type-49168a2e062126-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L216)

<a id="type-49168a2e062126-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L217)

<a id="type-c4865bd77c1cdf"></a> **`SharedStorage::TensorStorage`**。

<a id="type-c4865bd77c1cdf-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L288)

<a id="type-c4865bd77c1cdf-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L289)

<a id="type-20bbffdf02f5d5"></a> **`SharedStorage::TensorStorage`**。

<a id="type-20bbffdf02f5d5-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L182)

<a id="type-20bbffdf02f5d5-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L183)

<a id="type-8ce8b99070012a"></a> **`SharedStorage::TensorStorage`**。

<a id="type-8ce8b99070012a-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L288)

<a id="type-8ce8b99070012a-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L289)

<a id="type-8b8b9610264107"></a> **`SharedStorage::TensorStorage`**。

<a id="type-8b8b9610264107-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L204)

<a id="type-8b8b9610264107-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L205)

<a id="type-c6a55a79c0c545"></a> **`SharedStorage::TensorStorage`**。

<a id="type-c6a55a79c0c545-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L196)

<a id="type-c6a55a79c0c545-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L197)

<a id="type-3c3037587d7c4e"></a> **`SharedStorage::TensorStorage`**。

<a id="type-3c3037587d7c4e-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L196)

<a id="type-3c3037587d7c4e-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L197)

<a id="type-860ebb8129e186"></a> **`SharedStorage::TensorStorage`**。

<a id="type-860ebb8129e186-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L182)

<a id="type-860ebb8129e186-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L183)

[返回SM100 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
