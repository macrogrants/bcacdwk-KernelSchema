# PORTABLE · 内核配置如何取值（85）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-41f45a3fb7cd8"></a> `KernelTmaWarpSpecializedPingpong`。流水级数 `SchedulerPipelineStageCount` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L120)

<a id="rule-b4d9e2a7e89dc"></a> `KernelTmaWarpSpecializedPingpong`。流水级数 `SchedulerPipelineStageCount` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L120)

<a id="rule-26246df09edbe"></a> `KernelTmaWarpSpecializedPingpong`。流水级数 `SchedulerPipelineStageCount` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L120)

<a id="rule-08b2b201dc82d"></a> `KernelTmaWarpSpecializedPingpongBlockScaledSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L602)

<a id="rule-b57df17fdf7d4"></a> `KernelTmaWarpSpecializedPingpongBlockScaledSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L602)

<a id="rule-ec79d88b1f16f"></a> `KernelTmaWarpSpecializedPingpongBlockScaledSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L602)

<a id="rule-a6903504131e1"></a> `KernelTmaWarpSpecializedPingpongBlockScaledSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L602)

<a id="rule-9fb1d0bad59c2"></a> `KernelTmaWarpSpecializedPingpongBlockScaledSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L602)

<a id="rule-db42a1d66a821"></a> `KernelTmaWarpSpecializedPingpongBlockScaledSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L602)

<a id="rule-57b81d603409c"></a> `KernelTmaWarpSpecializedPingpongBlockwiseScalingSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L647)

<a id="rule-6dca6c6695e20"></a> `KernelTmaWarpSpecializedPingpongBlockwiseScalingSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L647)

<a id="rule-2fcbcd877359f"></a> `KernelTmaWarpSpecializedPingpongBlockwiseScalingSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L647)

<a id="rule-64037f65924f7"></a> `KernelTmaWarpSpecializedPingpongBlockwiseScalingSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L647)

<a id="rule-1273f52f8c131"></a> `KernelTmaWarpSpecializedPingpongBlockwiseScalingSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L647)

<a id="rule-41fe4df3ee769"></a> `KernelTmaWarpSpecializedPingpongBlockwiseScalingSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L647)

<a id="rule-2f6834f6abe94"></a> `KernelTmaWarpSpecializedPingpongSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L591)

<a id="rule-ab82319904d32"></a> `KernelTmaWarpSpecializedPingpongSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L591)

<a id="rule-a90716335aded"></a> `KernelTmaWarpSpecializedPingpongSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L591)

<a id="rule-c7ad9803fed95"></a> `KernelTmaWarpSpecializedPingpongSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L591)

<a id="rule-1b2bb900b4a58"></a> `KernelTmaWarpSpecializedPingpongSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L591)

<a id="rule-679c7a653b619"></a> `KernelTmaWarpSpecializedPingpongSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L591)

<a id="rule-e10dfa718e538"></a> `KernelTmaWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L463)

<a id="rule-978236b737f5b"></a> `KernelTmaWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L463)

<a id="rule-b7211ea4a8224"></a> `KernelTmaWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L463)

<a id="rule-2369936dece91"></a> `KernelTmaWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L463)

<a id="rule-26ecebd5910e1"></a> `KernelTmaWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L463)

<a id="rule-2a07efb7f3630"></a> `KernelTmaWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L463)

<a id="rule-c73f4c3b2b8eb"></a> `KernelTmaWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L462)

<a id="rule-0fee5499af15d"></a> `KernelTmaWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L462)

<a id="rule-6604debed3252"></a> `KernelTmaWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L462)

<a id="rule-75f374bf64e61"></a> `KernelTmaWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L462)

<a id="rule-ce2432c4b0b3e"></a> `KernelTmaWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L462)

<a id="rule-5f03c4b5be53d"></a> `KernelTmaWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L462)

<a id="rule-a23437aff6615"></a> `KernelTraits`。MMA 组织 `NUM_MMA_D_QK` 取 `NUM_MMA_D_QK_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L159)

<a id="rule-b948667454b8d"></a> `KernelTraits`。MMA 组织 `NUM_MMA_D_VO` 取 `NUM_MMA_D_VO_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L160)

<a id="rule-d947910bd44d2"></a> `KernelTraits`。MMA 组织 `NUM_MMA_KV` 取 `NUM_MMA_KV_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L158)

<a id="rule-5a49158e37e24"></a> `KernelTraits`。MMA 组织 `NUM_MMA_Q` 取 `NUM_MMA_Q_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L157)

<a id="rule-34c8a2641cc37"></a> `KernelTraits`。tile 配置 `CTA_TILE_KV` 取 `NUM_MMA_KV * NUM_WARPS_KV * 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L183)

<a id="rule-e694775fb0ccf"></a> `KernelTraits`。tile 配置 `CTA_TILE_Q` 取 `CTA_TILE_Q_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L182)

<a id="rule-2fdb50c2c2f63"></a> `KernelTraits`。tile 配置 `HEAD_DIM_VO_TILE` 取 `NUM_MMA_D_VO_TILE * 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L171)

<a id="rule-e00b61cd7ec3c"></a> `KernelTraits`。tile 配置 `NUM_D_VO_TILES` 取 `NUM_MMA_D_VO / NUM_MMA_D_VO_TILE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L168)

<a id="rule-a9235a6f4f53c"></a> `KernelTraits`。tile 配置 `NUM_MMA_D_VO_TILE` 取 `NUM_MMA_D_VO > 16 ? 16 : NUM_MMA_D_VO`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L167)

<a id="rule-bb37e3a922b0f"></a> `KernelTraits`。warp 数 `NUM_WARPS_KV` 取 `NUM_WARPS_KV_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L162)

<a id="rule-147834734fa2b"></a> `KernelTraits`。warp 数 `NUM_WARPS_Q` 取 `NUM_WARPS_Q_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L161)

<a id="rule-8ec645744e5d9"></a> `KernelTraits`。warp 数 `NUM_WARPS` 取 `NUM_WARPS_Q * NUM_WARPS_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L164)

<a id="rule-9b58588208f9d"></a> `KernelTraits`。坐标布局 `KV_THR_LAYOUT_COL` 取 `SWIZZLE_MODE_KV == SwizzleMode::k128B ? 8 : 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L189)

<a id="rule-2fd60a7b6a25a"></a> `KernelTraits`。坐标布局 `KV_THR_LAYOUT_ROW` 取 `SWIZZLE_MODE_KV == SwizzleMode::k128B ? 4 : 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L188)

<a id="rule-f138e1391eb78"></a> `KernelTraits`。步幅 `REPACK_STRIDE_QK` 取 `HEAD_DIM_QK / upcast_size<DTypeQ_>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L201)

<a id="rule-b8888c7786392"></a> `KernelTraits`。步幅 `REPACK_STRIDE_VO` 取 `HEAD_DIM_VO / upcast_size<DTypeQ_>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L202)

<a id="rule-b7b9af85753ea"></a> `KernelTraits`。步幅 `UPCAST_STRIDE_K` 取 `HEAD_DIM_QK / upcast_size<DTypeKV_>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L179)

<a id="rule-6a8da69dffbba"></a> `KernelTraits`。步幅 `UPCAST_STRIDE_O` 取 `HEAD_DIM_VO / upcast_size<DTypeO_>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L181)

<a id="rule-c0eaa7fa7f381"></a> `KernelTraits`。步幅 `UPCAST_STRIDE_Q` 取 `HEAD_DIM_QK / upcast_size<DTypeQ_>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L178)

<a id="rule-779364c4a9b85"></a> `KernelTraits`。步幅 `UPCAST_STRIDE_V` 取 `HEAD_DIM_VO / upcast_size<DTypeKV_>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L180)

<a id="rule-d42c159f5f3da"></a> `KernelTraits`。流水级数 `NUM_STAGES` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L155)

<a id="rule-88d6d731f257d"></a> `KernelTraits`。线程数 `DEEP_SEEK_ACTIVATION_NUM_THREADS_PER_CTA` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L196)

<a id="rule-8dbab1d11c21c"></a> `KernelTraits`。线程数 `NUM_THREADS` 取 `NUM_WARPS_Q * NUM_WARPS_KV * WARP_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L163)

<a id="rule-e7a6429335d8e"></a> `KernelTraits`。分支 `条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。MMA 组织 `NUM_MMA_D_QK` 取 `KTraits::NUM_MMA_D_QK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1714)

<a id="rule-6dc0f6dcf1867"></a> `KernelTraits`。分支 `条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。MMA 组织 `NUM_MMA_D_VO` 取 `KTraits::NUM_MMA_D_VO`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1715)

<a id="rule-a6e135251cc38"></a> `KernelTraits`。分支 `条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。MMA 组织 `NUM_MMA_KV` 取 `KTraits::NUM_MMA_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1713)

<a id="rule-5d6a73a0819b4"></a> `KernelTraits`。分支 `条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。MMA 组织 `NUM_MMA_Q` 取 `KTraits::NUM_MMA_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1712)

<a id="rule-8124c502c2c3f"></a> `KernelTraits`。分支 `条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。tile 配置 `CTA_TILE_KV` 取 `KTraits::CTA_TILE_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1723)

<a id="rule-4fd52adbc2dde"></a> `KernelTraits`。分支 `条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。tile 配置 `CTA_TILE_Q` 取 `KTraits::CTA_TILE_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1722)

<a id="rule-032ca367ae473"></a> `KernelTraits`。分支 `条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。warp 数 `NUM_WARPS_KV` 取 `KTraits::NUM_WARPS_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1725)

<a id="rule-8fdc50a2a889f"></a> `KernelTraits`。分支 `条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。warp 数 `NUM_WARPS_Q` 取 `KTraits::NUM_WARPS_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1724)

<a id="rule-24d8a44b34aed"></a> `KernelTraits`。分支 `条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。坐标布局 `KV_THR_LAYOUT_COL` 取 `KTraits::KV_THR_LAYOUT_COL`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1729)

<a id="rule-52ad9b7fe1471"></a> `KernelTraits`。分支 `条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。坐标布局 `KV_THR_LAYOUT_ROW` 取 `KTraits::KV_THR_LAYOUT_ROW`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1728)

<a id="rule-73a67bd6c289c"></a> `KernelTraits`。分支 `条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。步幅 `UPCAST_STRIDE_K` 取 `KTraits::UPCAST_STRIDE_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1719)

<a id="rule-a96169f0e4989"></a> `KernelTraits`。分支 `条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。步幅 `UPCAST_STRIDE_O` 取 `KTraits::UPCAST_STRIDE_O`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1721)

<a id="rule-e7c9c5e0d2a97"></a> `KernelTraits`。分支 `条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。步幅 `UPCAST_STRIDE_Q` 取 `KTraits::UPCAST_STRIDE_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1718)

<a id="rule-2c28ac467e780"></a> `KernelTraits`。分支 `条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。步幅 `UPCAST_STRIDE_V` 取 `KTraits::UPCAST_STRIDE_V`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1720)

<a id="rule-c965d2a862d5d"></a> `KernelTraits`。分支 `编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。MMA 组织 `NUM_MMA_D_QK` 取 `KTraits::NUM_MMA_D_QK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2214)

<a id="rule-f0d6514eda01e"></a> `KernelTraits`。分支 `编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。MMA 组织 `NUM_MMA_D_VO` 取 `KTraits::NUM_MMA_D_VO`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2215)

<a id="rule-3081579044059"></a> `KernelTraits`。分支 `编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。MMA 组织 `NUM_MMA_KV` 取 `KTraits::NUM_MMA_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2213)

<a id="rule-409cc36a47599"></a> `KernelTraits`。分支 `编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。MMA 组织 `NUM_MMA_Q` 取 `KTraits::NUM_MMA_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2212)

<a id="rule-443c159dd1443"></a> `KernelTraits`。分支 `编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。tile 配置 `CTA_TILE_KV` 取 `KTraits::CTA_TILE_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2223)

<a id="rule-ac19fea689856"></a> `KernelTraits`。分支 `编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。tile 配置 `CTA_TILE_Q` 取 `KTraits::CTA_TILE_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2222)

<a id="rule-15196cc81c679"></a> `KernelTraits`。分支 `编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。warp 数 `NUM_WARPS_KV` 取 `KTraits::NUM_WARPS_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2225)

<a id="rule-edcbc097c83e0"></a> `KernelTraits`。分支 `编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。warp 数 `NUM_WARPS_Q` 取 `KTraits::NUM_WARPS_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2224)

<a id="rule-0db7978cab540"></a> `KernelTraits`。分支 `编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。坐标布局 `KV_THR_LAYOUT_COL` 取 `KTraits::KV_THR_LAYOUT_COL`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2229)

<a id="rule-a7ac60e6bc3c0"></a> `KernelTraits`。分支 `编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。坐标布局 `KV_THR_LAYOUT_ROW` 取 `KTraits::KV_THR_LAYOUT_ROW`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2228)

<a id="rule-99bd264f1134d"></a> `KernelTraits`。分支 `编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。步幅 `UPCAST_STRIDE_K` 取 `KTraits::UPCAST_STRIDE_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2219)

<a id="rule-7fa15b4e3e248"></a> `KernelTraits`。分支 `编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。步幅 `UPCAST_STRIDE_O` 取 `KTraits::UPCAST_STRIDE_O`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2221)

<a id="rule-79e3a144389ef"></a> `KernelTraits`。分支 `编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。步幅 `UPCAST_STRIDE_Q` 取 `KTraits::UPCAST_STRIDE_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2218)

<a id="rule-e31d8c8169d6e"></a> `KernelTraits`。分支 `编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支`。步幅 `UPCAST_STRIDE_V` 取 `KTraits::UPCAST_STRIDE_V`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2220)

<a id="rule-c59600124b321"></a> `KernelTraits`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。MMA 组织 `NUM_MMA_D_CKV` 取 `HEAD_DIM_CKV / 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L85)

<a id="rule-80aa20f9c842b"></a> `KernelTraits`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。MMA 组织 `NUM_MMA_D_KPE` 取 `HEAD_DIM_KPE / 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L86)

<a id="rule-9c76f95da1868"></a> `KernelTraits`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。MMA 组织 `NUM_MMA_KV` 取 `CTA_TILE_KV_ / 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L81)

<a id="rule-fcfd868660f78"></a> `KernelTraits`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。tile 配置 `CTA_TILE_KV` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L1085)

<a id="rule-4e92acc3bbf0b"></a> `KernelTraits`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。tile 配置 `CTA_TILE_KV` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L1080)

<a id="rule-37d8a6c3b5a47"></a> `KernelTraits`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。tile 配置 `CTA_TILE_KV` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L1075)

<a id="rule-9b7c18b72b26d"></a> `KernelTraits`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。tile 配置 `CTA_TILE_KV` 取 `CTA_TILE_KV_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L89)

<a id="rule-095e575a4df85"></a> `KernelTraits`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。tile 配置 `CTA_TILE_Q` 取 `CTA_TILE_Q_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L88)

<a id="rule-54e57e8f4c76a"></a> `KernelTraits`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。步幅 `UPCAST_STRIDE_CKV` 取 `HEAD_DIM_CKV / upcast_size<DTypeKV_>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L100)

<a id="rule-10d9e3471959c"></a> `KernelTraits`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。步幅 `UPCAST_STRIDE_FINAL_O` 取 `HEAD_DIM_CKV / upcast_size<DTypeO_>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L102)

<a id="rule-2ca4333eb56ac"></a> `KernelTraits`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。步幅 `UPCAST_STRIDE_KPE` 取 `HEAD_DIM_KPE / upcast_size<DTypeKV_>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L101)

<a id="rule-cff42aa040c67"></a> `KernelTraits`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。步幅 `UPCAST_STRIDE_P` 取 `CTA_TILE_KV / upcast_size<DTypeKV_>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L103)

<a id="rule-9bdfef622c077"></a> `KernelTraits`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。步幅 `UPCAST_STRIDE_Q_NOPE` 取 `HEAD_DIM_CKV / upcast_size<DTypeQ_>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L98)

<a id="rule-c6b32939af3d7"></a> `KernelTraits`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。步幅 `UPCAST_STRIDE_Q_PE` 取 `HEAD_DIM_KPE / upcast_size<DTypeQ_>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L99)

<a id="rule-3fe48e12241e2"></a> `KernelTraits`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。流水级数 `NUM_STAGES` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L1084)

<a id="rule-b7fb321bce915"></a> `KernelTraits`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。流水级数 `NUM_STAGES` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L1074)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
