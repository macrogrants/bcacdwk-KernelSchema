# SM90 attention · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-1d6bbc142522a1"></a> **`::BatchFP8PrefillWithPagedKVCacheKernelTraitsDispatched`**。条件 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_PREFILL_SM90_CUH_`。

<a id="type-1d6bbc142522a1-0ac7c1"></a> 主循环路径 `CollectiveMainloop` 在此特化采用 `FP8SparseCollectiveMainloop<typename Params::AdditionalParams, KernelTraits, CAUSAL>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/prefill_sm90.cuh#L324)

<a id="type-1d6bbc142522a1-c036a8"></a> 回写路径 `CollectiveEpilogue` 在此特化采用 `FP8CollectiveEpilogue<KernelTraits>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/prefill_sm90.cuh#L326)

<a id="type-263aa21bbe2272"></a> **`::BatchFP8PrefillWithRaggedKVCacheKernelTraitsDispatched`**。条件 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_PREFILL_SM90_CUH_`。

<a id="type-263aa21bbe2272-201693"></a> 主循环路径 `CollectiveMainloop` 在此特化采用 `FP8CollectiveMainloop<typename Params::AdditionalParams, KernelTraits, CAUSAL>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/prefill_sm90.cuh#L488)

<a id="type-263aa21bbe2272-c036a8"></a> 回写路径 `CollectiveEpilogue` 在此特化采用 `FP8CollectiveEpilogue<KernelTraits>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/prefill_sm90.cuh#L490)

<a id="type-88dcab6ccbb17c"></a> **`::BatchPrefillWithPagedKVCacheKernelTraitsDispatched`**。条件 `编译分支 FLASHINFER_ATTENTION_HOPPER_PREFILL_SM90_CUH_`。

<a id="type-88dcab6ccbb17c-1611d3"></a> 主循环路径 `CollectiveMainloop` 在此特化采用 `SparseCollectiveMainloop<typename Params::AdditionalParams, KernelTraits, CAUSAL, MULTIITEMSCORING>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/prefill_sm90.cuh#L363)

<a id="type-88dcab6ccbb17c-a34fa9"></a> 回写路径 `CollectiveEpilogue` 在此特化采用 `CollectiveEpilogue<KernelTraits>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/prefill_sm90.cuh#L365)

<a id="type-66947c555a913f"></a> **`::BatchPrefillWithRaggedKVCacheKernelTraitsDispatched`**。条件 `编译分支 FLASHINFER_ATTENTION_HOPPER_PREFILL_SM90_CUH_`。

<a id="type-66947c555a913f-b9b463"></a> 主循环路径 `CollectiveMainloop` 在此特化采用 `CollectiveMainloop<typename Params::AdditionalParams, KernelTraits, CAUSAL>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/prefill_sm90.cuh#L440)

<a id="type-66947c555a913f-a34fa9"></a> 回写路径 `CollectiveEpilogue` 在此特化采用 `CollectiveEpilogue<KernelTraits>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/prefill_sm90.cuh#L442)

<a id="type-fdcb003a213bab"></a> **`::SingleFP8PrefillWithKVCacheKernelTraitsDispatched`**。条件 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_PREFILL_SM90_CUH_`。

<a id="type-fdcb003a213bab-201693"></a> 主循环路径 `CollectiveMainloop` 在此特化采用 `FP8CollectiveMainloop<typename Params::AdditionalParams, KernelTraits, CAUSAL>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/prefill_sm90.cuh#L259)

<a id="type-fdcb003a213bab-c036a8"></a> 回写路径 `CollectiveEpilogue` 在此特化采用 `FP8CollectiveEpilogue<KernelTraits>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/prefill_sm90.cuh#L261)

<a id="type-91673c9991459f"></a> **`::SinglePrefillWithKVCacheKernelTraitsDispatched`**。条件 `编译分支 FLASHINFER_ATTENTION_HOPPER_PREFILL_SM90_CUH_`。

<a id="type-91673c9991459f-b9b463"></a> 主循环路径 `CollectiveMainloop` 在此特化采用 `CollectiveMainloop<typename Params::AdditionalParams, KernelTraits, CAUSAL>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/prefill_sm90.cuh#L298)

<a id="type-91673c9991459f-a34fa9"></a> 回写路径 `CollectiveEpilogue` 在此特化采用 `CollectiveEpilogue<KernelTraits>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/prefill_sm90.cuh#L300)

<a id="type-6a4bba5ac0499d"></a> **`::launch_smallm_bf16_dim128_static_splitk_kernel`**。

<a id="type-6a4bba5ac0499d-a334fb"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `decltype(make_tiled_mma(qk_mma_atom))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L113)

<a id="type-6a4bba5ac0499d-7fb303"></a> 矩阵乘加路径 `TiledMmaSV` 在此特化采用 `decltype(make_tiled_mma(sv_mma_atom))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L114)

<a id="type-22fddd4ec94422"></a> **`::launch_smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernel`**。

<a id="type-22fddd4ec94422-a334fb"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `decltype(make_tiled_mma(qk_mma_atom))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic.cu#L129)

<a id="type-22fddd4ec94422-7fb303"></a> 矩阵乘加路径 `TiledMmaSV` 在此特化采用 `decltype(make_tiled_mma(sv_mma_atom))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic.cu#L130)

<a id="type-99408b92dbd7da"></a> **`::launch_smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernel`**。

<a id="type-99408b92dbd7da-a334fb"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `decltype(make_tiled_mma(qk_mma_atom))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu#L148)

<a id="type-99408b92dbd7da-7fb303"></a> 矩阵乘加路径 `TiledMmaSV` 在此特化采用 `decltype(make_tiled_mma(sv_mma_atom))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu#L149)

<a id="type-89663497104ba2"></a> **`::launch_smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernel`**。

<a id="type-89663497104ba2-a334fb"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `decltype(make_tiled_mma(qk_mma_atom))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic.cu#L115)

<a id="type-89663497104ba2-7fb303"></a> 矩阵乘加路径 `TiledMmaSV` 在此特化采用 `decltype(make_tiled_mma(sv_mma_atom))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic.cu#L116)

<a id="type-ad189dfedc7de9"></a> **`::launch_smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernel`**。

<a id="type-ad189dfedc7de9-a334fb"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `decltype(make_tiled_mma(qk_mma_atom))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static.cu#L133)

<a id="type-ad189dfedc7de9-7fb303"></a> 矩阵乘加路径 `TiledMmaSV` 在此特化采用 `decltype(make_tiled_mma(sv_mma_atom))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static.cu#L134)

<a id="type-3b4306c373ac39"></a> **`FlashAttnBwdSm90`**。

<a id="type-3b4306c373ac39-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L42)

<a id="type-3b4306c373ac39-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L43)

<a id="type-3b4306c373ac39-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L48)

<a id="type-3b4306c373ac39-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L49)

<a id="type-3b4306c373ac39-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L55)

<a id="type-2049aa38f2b2f6"></a> **`FlashAttnFwdSm90`**。

<a id="type-2049aa38f2b2f6-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L60)

<a id="type-2049aa38f2b2f6-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L61)

<a id="type-2049aa38f2b2f6-416b33"></a> 同步对象 `BarrierQ` 在此特化采用 `std::conditional_t<Use_TMA_Q, arch::ClusterTransactionBarrier, arch::ClusterBarrier>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L62)

<a id="type-2049aa38f2b2f6-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L65)

<a id="type-2049aa38f2b2f6-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L66)

<a id="type-2049aa38f2b2f6-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L72)

[返回SM90 attention 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-2a596255a)
