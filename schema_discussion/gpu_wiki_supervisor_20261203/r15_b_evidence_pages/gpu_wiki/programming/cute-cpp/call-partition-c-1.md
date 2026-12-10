# partition_C · 调用时的参数与作用域（1）

按所选 MMA 的累加器映射取 C/D 分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-d867e036317097"></a> C/D tensor为 `cC`。 [cooperative_gemm.hpp 第 76 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L76)

<a id="args-8c11cb93f4db1e"></a> C/D tensor为 `cD`。 [utils.cuh 第 301 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L301)

<a id="args-2e66a60ec22fac"></a> C/D tensor为 `caccO`。 [flash_fwd_kernel.h 第 468 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L468)

<a id="args-29f8626f451e66"></a> C/D tensor为 `gD`。 [hgemm_mma_stage_tn_cute.cu 第 55 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L55)

<a id="args-8dcafc82b9bd43"></a> C/D tensor为 `gP`。 [flash_fwd_kernel.h 第 185 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L185)

<a id="args-ef747f6e1deba6"></a> `ALoadTransformOp`：C/D tensor为 `cC`。 [gemm.hpp 第 698 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L698)

<a id="args-29991b9b7df468"></a> `ALoadTransformOp`：C/D tensor为 `rounded_sC`。 [gemm.hpp 第 581 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L581)

<a id="args-5897e943003b79"></a> `Alpha`：C/D tensor为 `gC`。 [sgemm_2.cu 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L142)

<a id="args-e80a9cb9f1ea2b"></a> `Alpha`：C/D tensor为 `gD`。 [01_mma_sm100.cu 第 208 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/01_mma_sm100.cu#L208)

<a id="args-5325c5bd03be68"></a> `BlockCoord`：C/D tensor为 `sScaleAViewAsC`。 [sm120_mma_tma_blockwise_scaling.hpp 第 613 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L613)

<a id="args-b3efade9e6986b"></a> `BlockCoord`：C/D tensor为 `sScaleBViewAsC`。 [sm120_mma_tma_blockwise_scaling.hpp 第 614 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L614)

<a id="args-c23959945a35dc"></a> `CLoadTransformOp`：C/D tensor为 `sC`。 [cooperative_gemm.hpp 第 540 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L540)

<a id="args-7d169f4b389160"></a> `CheckpointingSsuStorage`：C/D tensor为 `decay_bcast`。 [kernel_checkpointing_ssu.cuh 第 567 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L567)

<a id="args-6c7117bd9322f9"></a> `CheckpointingSsuStorage`：C/D tensor为 `gOut_tile`。 [kernel_checkpointing_ssu.cuh 第 612 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L612)

<a id="args-aed1b93de7168b"></a> `CheckpointingSsuStorage`：C/D tensor为 `id_tile`。 [kernel_checkpointing_ssu.cuh 第 356 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L356)

<a id="args-7a02ffa5e98ff8"></a> `CheckpointingSsuStorage8bit`：C/D tensor为 `decay_bcast`。 [kernel_checkpointing_ssu_8bit.cuh 第 1138 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1138)

<a id="args-f48e8b857d38a5"></a> `CheckpointingSsuStorage8bit`：C/D tensor为 `gOut_tile`。 [kernel_checkpointing_ssu_8bit.cuh 第 1201 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1201)

<a id="args-2d9d556b12e6c5"></a> `CheckpointingSsuStorage8bit`：C/D tensor为 `id_tile`。 [kernel_checkpointing_ssu_8bit.cuh 第 794 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L794)

<a id="args-8157a342373301"></a> `CollectiveEpilogue`：C/D tensor为 `cS`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 926 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L926)

<a id="args-59e6ba16a98cd9"></a> `ConsumerStoreCallbacks`：C/D tensor为 `gColReduce`。 [sm90_visitor_topk_softmax.hpp 第 736 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L736)

<a id="args-b605d8c740fcad"></a> `CopyOpT2R`：C/D tensor为 `dummy_gmem_workspace`。 [sm100_tile_scheduler_stream_k.hpp 第 957 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L957)

<a id="args-680b13a991bea8"></a> `FrgTensorC`：C/D tensor为 `sSFA`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 828 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L828)

<a id="args-499e3e8c0f7506"></a> `FrgTensorC`：C/D tensor为 `sSFB`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 829 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L829)

<a id="args-b1944d564541f3"></a> `FrgTensorC`：C/D tensor为 `sScaleAViewAsC`。 [sm120_mma_tma_blockwise_scaling.hpp 第 596 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L596)

<a id="args-392c0adc0669c7"></a> `FrgTensorC`：C/D tensor为 `sScaleBViewAsC`。 [sm120_mma_tma_blockwise_scaling.hpp 第 597 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L597)

<a id="args-c483419c753072"></a> `Fused_Moe_Kernel_routine_sm80`：C/D tensor为 `gBias`。 [fused_moe_kernel_routine.cuh 第 389 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L389)

<a id="args-2e94a988b5ba4e"></a> `Fused_Moe_Kernel_routine_sm80`：C/D tensor为 `gBias_gate`。 [fused_moe_kernel_routine.cuh 第 390 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L390)

<a id="args-855c6854d2d16f"></a> `LSEWriter`：C/D tensor为 `caccO`。 [lse_writer.cuh 第 56 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/lse_writer.cuh#L56)

<a id="args-78bdd56182c55f"></a> `Mask`：C/D tensor为 `cS`。 [mask.h 第 58 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mask.h#L58)

<a id="args-f015d1ae68dbe2"></a> `NoOpRefill`：C/D tensor为 `cS`。 [mainloop.cuh 第 687 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L687)

<a id="args-fa6fc846849771"></a> `PackGQAManager`：C/D tensor为 `caccO`。 [pack_gqa.h 第 136 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L136)

<a id="args-855fcad3edc6df"></a> `Params`：C/D tensor为 `cMkk`。 [mainloop_kda_fwd.hpp 第 823 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L823)

<a id="args-61ccc96d4b7bf6"></a> `Params`：C/D tensor为 `cMqk`。 [mainloop_kda_fwd.hpp 第 1447 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1447)

<a id="args-c6392c27cd556f"></a> `Params`：C/D tensor为 `cMqk_subchunk`。 [mainloop_kda_fwd.hpp 第 1499 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1499)

<a id="args-aaaacfcbf18621"></a> `Params`：C/D tensor为 `cO`。 [fmha_epilogue.hpp 第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_epilogue.hpp#L116)

<a id="args-e3703571b6cdfb"></a> `Params`：C/D tensor为 `cP`。 [fmha_collective_tma.hpp 第 307 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L307)

<a id="args-5b6019ba437336"></a> `Params`：C/D tensor为 `cS`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 653 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L653)

<a id="args-ce3c650af07553"></a> `Params`：C/D tensor为 `caccO`。 [epilogue.cuh 第 136 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L136)

<a id="args-5538a42b68be0b"></a> `Params`：C/D tensor为 `cute::make_identity_tensor(select<0, 1>(TileShape_MNK_PV{}))`。 [epilogue_fwd.hpp 第 284 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L284)

<a id="args-1ba67c6a3544f0"></a> `Params`：C/D tensor为 `gLSE`。 [fmha_epilogue.hpp 第 114 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_epilogue.hpp#L114)

<a id="args-fafad5864d91b0"></a> `Params`：C/D tensor为 `gO`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 814 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L814)

<a id="args-bb0023ce9379e2"></a> `Params`：C/D tensor为 `gOpartial`。 [epilogue_fwd.hpp 第 382 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L382)

<a id="args-b4fb896b2a254e"></a> `Params`：C/D tensor为 `sDQ`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 669 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L669)

<a id="args-c870386a9abdaa"></a> `Params`：C/D tensor为 `sDSp`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 661 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L661)

<a id="args-55a3be57d3a51d"></a> `Params`：C/D tensor为 `sLSE`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 647 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L647)

<a id="args-46d1e4385dfca2"></a> `Params`：C/D tensor为 `sLSEMma`。 [mainloop_bwd_sm80.hpp 第 517 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L517)

<a id="args-f768b23e9f5531"></a> `Params`：C/D tensor为 `sO`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 813 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L813)

<a id="args-09c9178ba7771d"></a> `Params`：C/D tensor为 `sODO`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 650 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L650)

<a id="args-a0186c23737215"></a> `Params`：C/D tensor为 `sdPsumMma`。 [mainloop_bwd_sm80.hpp 第 521 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L521)

<a id="args-5d83963fed8052"></a> `ProblemShape`：C/D tensor为 `cO`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 760 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L760)

<a id="args-7f5836cb61b849"></a> `ProblemShape`：C/D tensor为 `cS`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 500 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L500)

<a id="args-0a5e9d6b99fe1e"></a> `ProblemShape`：C/D tensor为 `gO`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 756 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L756)

<a id="args-750d511a72b05a"></a> `ProblemShape`：C/D tensor为 `sO`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 761 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L761)

<a id="args-3959df43335ee0"></a> `QKGemmComputer`：C/D tensor为 `cS`。 [qk_gemm.cuh 第 147 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/consumer/qk_gemm.cuh#L147)

<a id="args-4b6022ffc99b1a"></a> `ResidueMNK`：C/D tensor为 `cD`。 [scatter_epilogue.hpp 第 195 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L195)

<a id="args-7e6623eafc64f2"></a> `ResidueMNK`：C/D tensor为 `cD_mn`。 [default_epilogue.hpp 第 216 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L216)

<a id="args-3e8d5cb5b954ef"></a> `ResidueMNK`：C/D tensor为 `gBias`。 [epilogue_tensor_broadcast.hpp 第 229 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L229)

<a id="args-b41bea28de9560"></a> `ResidueMNK`：C/D tensor为 `gC`。 [default_epilogue.hpp 第 203 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L203)

<a id="args-e44fe4b927ae91"></a> `ResidueMNK`：C/D tensor为 `gC0`。 [epilogue_tensor_broadcast.hpp 第 227 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L227)

<a id="args-69eeefb3af3e06"></a> `ResidueMNK`：C/D tensor为 `gC1`。 [epilogue_tensor_broadcast.hpp 第 228 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L228)

<a id="args-cd55e273d62f4a"></a> `ResidueMNK`：C/D tensor为 `gD`。 [default_epilogue.hpp 第 202 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L202)

<a id="args-e036170a575f6e"></a> `SMemCopyOpB`：C/D tensor为 `cC`。 [cooperative_gemm_common.hpp 第 321 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L321)

<a id="args-3b81f538c9531e"></a> `SMemCopyOpB`：C/D tensor为 `g_c_out_tensor`。 [cooperative_gemm_common.hpp 第 316 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L316)

<a id="args-039c47addaff69"></a> `SMemCopyOpB`：C/D tensor为 `g_c_tensor`。 [cooperative_gemm_common.hpp 第 315 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L315)

<a id="args-3465a678b44d23"></a> `SharedStorage`：C/D tensor为 `cC`。 [tgv_gemm.cuh 第 722 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L722)

[返回partition_C 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
