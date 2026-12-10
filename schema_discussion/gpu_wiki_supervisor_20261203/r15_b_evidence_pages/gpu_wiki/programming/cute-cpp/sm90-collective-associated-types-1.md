# SM90 collective · 构建器与关联类型（1）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-1d2a0a1a177f87"></a> **`::copy_A_and_extra_info`**。条件 `条件分支 (kNumKIterationsPerWarpBLoad == 1)，前项的 else 分支`。

<a id="type-1d2a0a1a177f87-6186d2"></a> `reshape_layout` 的坐标映射在该实例绑定为 `Layout<Shape<Int<16>, Int<1>, Int<2>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1309)

<a id="type-c093c2bf2cdc48"></a> **`::load`**。

<a id="type-c093c2bf2cdc48-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L780)

<a id="type-6688b02a3d6aa2"></a> **`::load`**。

<a id="type-6688b02a3d6aa2-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L690)

<a id="type-b9bf2a514e13e3"></a> **`::load`**。

<a id="type-b9bf2a514e13e3-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L690)

<a id="type-c5ca0df0053f37"></a> **`::load`**。

<a id="type-c5ca0df0053f37-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L695)

<a id="type-0045757989cb9f"></a> **`::load`**。

<a id="type-0045757989cb9f-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L793)

<a id="type-4dbc08da3fd5f5"></a> **`::load`**。

<a id="type-4dbc08da3fd5f5-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L483)

<a id="type-c4bfdf3e69e45c"></a> **`::load`**。

<a id="type-c4bfdf3e69e45c-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L780)

<a id="type-f78c533362184b"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-f78c533362184b-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L476)

<a id="type-f369aca4008bd4"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-f369aca4008bd4-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L380)

<a id="type-7fab840fdda8d1"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-7fab840fdda8d1-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L618)

<a id="type-15d138a17c17b6"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-15d138a17c17b6-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L378)

<a id="type-f41cf7b641a613"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-f41cf7b641a613-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L549)

<a id="type-0e6c26c32a917f"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-0e6c26c32a917f-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L464)

<a id="type-909febbc1a8485"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-909febbc1a8485-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L601)

<a id="type-f945f3951313aa"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-f945f3951313aa-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L402)

<a id="type-b948a7b3156c37"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-b948a7b3156c37-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L548)

<a id="type-079ba69d4f82da"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-079ba69d4f82da-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L439)

<a id="type-88cd85131787b5"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-88cd85131787b5-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L428)

<a id="type-7ada2b79ac985e"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-7ada2b79ac985e-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L428)

<a id="type-006e2c7f232a96"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-006e2c7f232a96-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized_fp8.hpp#L396)

<a id="type-3f50b960a03adf"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-3f50b960a03adf-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L431)

<a id="type-4b2531768418bb"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-4b2531768418bb-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L431)

<a id="type-8a756770f8b7b7"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-8a756770f8b7b7-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L475)

<a id="type-477fa9e5d4b902"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-477fa9e5d4b902-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L771)

<a id="type-69e0767a94f24e"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-69e0767a94f24e-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L378)

<a id="type-da9ee31f8e3d10"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-da9ee31f8e3d10-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L446)

<a id="type-e05147cd4f93a7"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-e05147cd4f93a7-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L431)

<a id="type-a9bcd8da0687f7"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-a9bcd8da0687f7-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L464)

<a id="type-f67899ea00a42d"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-f67899ea00a42d-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L362)

<a id="type-944fe7fbef90ed"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-944fe7fbef90ed-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L364)

<a id="type-b103afa7483152"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-b103afa7483152-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L428)

<a id="type-1fdec17dc6ce97"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-1fdec17dc6ce97-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L439)

<a id="type-00b7dd6b76d4bb"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-00b7dd6b76d4bb-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L440)

<a id="type-fefa9e0ea21a97"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-fefa9e0ea21a97-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L546)

<a id="type-3c9b142335b944"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-3c9b142335b944-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L464)

<a id="type-f368709eda4a85"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-f368709eda4a85-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L378)

<a id="type-bf6e3a15a22771"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-bf6e3a15a22771-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L475)

<a id="type-887945f8189fa0"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-887945f8189fa0-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L465)

<a id="type-3843202fd3d8bc"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-3843202fd3d8bc-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L475)

<a id="type-3236466769154d"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-3236466769154d-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L761)

<a id="type-a6de5c87fe747d"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-a6de5c87fe747d-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L618)

<a id="type-1bdc7918b89430"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-1bdc7918b89430-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L381)

<a id="type-da270232d8ef5b"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-da270232d8ef5b-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L379)

<a id="type-f0b5aa70534e95"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-f0b5aa70534e95-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L380)

<a id="type-c082cfcd7e5218"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-c082cfcd7e5218-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L548)

<a id="type-71b9b8279ed2f3"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-71b9b8279ed2f3-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L463)

<a id="type-96df0ea53ee056"></a> **`::load`**。条件 `条件分支 (lane_predicate)`。

<a id="type-96df0ea53ee056-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L463)

<a id="type-289007dbd6e462"></a> **`::load_MK`**。条件 `条件分支 (lane_predicate)`。

<a id="type-289007dbd6e462-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L528)

<a id="type-dee07e28f33e40"></a> **`::load_MK`**。条件 `条件分支 (lane_predicate)`。

<a id="type-dee07e28f33e40-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L528)

<a id="type-b7ac08888f056c"></a> **`::load_MK`**。条件 `条件分支 (lane_predicate)`。

<a id="type-b7ac08888f056c-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L529)

<a id="type-6004c2a94dec98"></a> **`::load_NK`**。条件 `条件分支 (lane_predicate)`。

<a id="type-6004c2a94dec98-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L615)

<a id="type-2318ee9b616ab7"></a> **`::load_NK`**。条件 `条件分支 (lane_predicate)`。

<a id="type-2318ee9b616ab7-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L615)

<a id="type-ab221308981ef2"></a> **`::load_NK`**。条件 `条件分支 (lane_predicate)`。

<a id="type-ab221308981ef2-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L616)

<a id="type-fd849919b21c8a"></a> **`::make_cp_async_gmem_tiled_copy`**。

<a id="type-fd849919b21c8a-f1d3f9"></a> 对齐要求 `AlignmentType` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(Element)) * Alignment>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L126)

<a id="type-361c5a71c42e7a"></a> **`::mma`**。

<a id="type-361c5a71c42e7a-7b6e32"></a> 缩放表示 `NumSplitsM_Scale` 在此特化采用 `conditional_t<ScaleMsPerTile == 1, _1, NumSplitsM>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L831)

<a id="type-d9bdf722596dd8"></a> **`::mma`**。

<a id="type-d9bdf722596dd8-7b6e32"></a> 缩放表示 `NumSplitsM_Scale` 在此特化采用 `conditional_t<ScaleMsPerTile == 1, _1, NumSplitsM>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L830)

<a id="type-1f3d7cff82bf8e"></a> **`::mma`**。

<a id="type-1f3d7cff82bf8e-7b6e32"></a> 缩放表示 `NumSplitsM_Scale` 在此特化采用 `conditional_t<ScaleMsPerTile == 1, _1, NumSplitsM>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L830)

<a id="type-5da28e4b760597"></a> **`::operator()`**。条件 `条件分支 (warp_idx == 0 && lane_predicate == 1 && (k_tile_count_tma > 0) )`。

<a id="type-5da28e4b760597-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L507)

<a id="type-65ea05b497c00b"></a> **`::operator()`**。条件 `条件分支 (warp_idx == 0 && lane_predicate == 1 && (k_tile_count_tma > 0) )`。

<a id="type-65ea05b497c00b-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L508)

<a id="type-a8c2a6b76fb08b"></a> **`::operator()`**。条件 `条件分支 (warp_idx == 0 && lane_predicate == 1 && (k_tile_count_tma > 0) )`。

<a id="type-a8c2a6b76fb08b-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L486)

<a id="type-749ade3913886b"></a> **`::operator()`**。条件 `条件分支 (warp_idx == 0 && lane_predicate == 1 && (k_tile_count_tma > 0) )`。

<a id="type-749ade3913886b-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L507)

<a id="type-aba43da992523a"></a> **`::operator()`**。条件 `条件分支 (warp_idx == 0 && lane_predicate == 1)`。

<a id="type-aba43da992523a-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L386)

<a id="type-e5b19508589459"></a> **`::operator()`**。条件 `条件分支 (warp_idx == 0 && lane_predicate == 1)`。

<a id="type-e5b19508589459-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L387)

<a id="type-ac2d8948c71e93"></a> **`::operator()`**。条件 `条件分支 (warp_idx == 0 && lane_predicate == 1)`。

<a id="type-ac2d8948c71e93-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L386)

<a id="type-98f5edbd03ec94"></a> **`::operator()`**。条件 `条件分支 (warp_idx == 0 && lane_predicate == 1)`。

<a id="type-98f5edbd03ec94-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L386)

<a id="type-03ed1462a829f8"></a> **`::prefetch_MK`**。条件 `条件分支 (lane_predicate)`。

<a id="type-03ed1462a829f8-95fe83"></a> 同步对象 `BarrierType` 随 `PrefetcherPipeline` 的关联类型 `PrefetcherBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L710)

<a id="type-9199d231404e9d"></a> **`::prefetch_MK`**。条件 `条件分支 (lane_predicate)`。

<a id="type-9199d231404e9d-95fe83"></a> 同步对象 `BarrierType` 随 `PrefetcherPipeline` 的关联类型 `PrefetcherBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L710)

<a id="type-eb7f5b631a760c"></a> **`::prefetch_MK`**。条件 `条件分支 (lane_predicate)`。

<a id="type-eb7f5b631a760c-95fe83"></a> 同步对象 `BarrierType` 随 `PrefetcherPipeline` 的关联类型 `PrefetcherBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L711)

<a id="type-dd49597c3e0bd1"></a> **`::thrfrg_E`**。

<a id="type-dd49597c3e0bd1-1bde4c"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA<MMA_Atom, AtomLayoutMNK, PermutationMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L699)

<a id="type-dd49597c3e0bd1-35e7ec"></a> 坐标到存储偏移的映射 `AtomLayoutE_TV` 随 `TiledMma::Atom::Traits` 的关联类型 `ELayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L714)

<a id="type-199a39c18fd5db"></a> **`::thrfrg_E`**。

<a id="type-199a39c18fd5db-1bde4c"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA<MMA_Atom, AtomLayoutMNK, PermutationMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L672)

<a id="type-199a39c18fd5db-35e7ec"></a> 坐标到存储偏移的映射 `AtomLayoutE_TV` 随 `TiledMma::Atom::Traits` 的关联类型 `ELayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L687)

<a id="type-167e1eb1462166"></a> **`::thrfrg_E`**。

<a id="type-167e1eb1462166-1bde4c"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA<MMA_Atom, AtomLayoutMNK, PermutationMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L698)

<a id="type-167e1eb1462166-35e7ec"></a> 坐标到存储偏移的映射 `AtomLayoutE_TV` 随 `TiledMma::Atom::Traits` 的关联类型 `ELayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L713)

<a id="type-dcbc6d48b9047c"></a> **`::thrfrg_E`**。

<a id="type-dcbc6d48b9047c-1bde4c"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA<MMA_Atom, AtomLayoutMNK, PermutationMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L672)

<a id="type-dcbc6d48b9047c-35e7ec"></a> 坐标到存储偏移的映射 `AtomLayoutE_TV` 随 `TiledMma::Atom::Traits` 的关联类型 `ELayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L687)

<a id="type-dd8a9b70fb359d"></a> **`::thrfrg_E`**。

<a id="type-dd8a9b70fb359d-1bde4c"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA<MMA_Atom, AtomLayoutMNK, PermutationMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L698)

<a id="type-dd8a9b70fb359d-35e7ec"></a> 坐标到存储偏移的映射 `AtomLayoutE_TV` 随 `TiledMma::Atom::Traits` 的关联类型 `ELayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L713)

<a id="type-3f8152a8893910"></a> **`::thrfrg_E`**。

<a id="type-3f8152a8893910-1bde4c"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA<MMA_Atom, AtomLayoutMNK, PermutationMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L673)

<a id="type-3f8152a8893910-35e7ec"></a> 坐标到存储偏移的映射 `AtomLayoutE_TV` 随 `TiledMma::Atom::Traits` 的关联类型 `ELayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L688)

[返回SM90 collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-2a596255a)
