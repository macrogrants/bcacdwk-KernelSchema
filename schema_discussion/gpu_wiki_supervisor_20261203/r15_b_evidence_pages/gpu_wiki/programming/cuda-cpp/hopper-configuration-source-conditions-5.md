# HOPPER · 内核配置如何取值（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-32a2fa2db3376"></a> `FP8CollectiveMainloop`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_MAINLOOP_CUH_`。线程数 `NUM_MMA_THREADS` 取 `Ktraits::NUM_MMA_THREADS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_load.cuh#L36)

<a id="rule-02a25a14aeb48"></a> `FP8SparseCollectiveMainloop`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_SPARSE_MAINLOOP_CUH_`。对齐要求 `AlignmentKV` 取 `128 / cutlass::sizeof_bits<DTypeKV>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_sparse_load.cuh#L51)

<a id="rule-e3401eb69d29e"></a> `FP8SparseCollectiveMainloop`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_SPARSE_MAINLOOP_CUH_`。流水级数 `NUM_STAGES` 取 `Ktraits::NUM_STAGES`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_sparse_load.cuh#L46)

<a id="rule-b345a4327ccc2"></a> `FP8SparseCollectiveMainloop`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_SPARSE_MAINLOOP_CUH_`。线程数 `NUM_MMA_THREADS` 取 `Ktraits::NUM_MMA_THREADS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_sparse_load.cuh#L48)

<a id="rule-97c8d7fd4e3bc"></a> `FP8SparseCollectiveMainloop::load`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_SPARSE_MAINLOOP_CUH_`。步幅 `KV_STRIDE` 取 `CTA_KV / NUM_KV_PER_ITER`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_sparse_load.cuh#L267)

<a id="rule-b49a3abb722e2"></a> `FP8SparseCollectiveMainloop::load`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_SPARSE_MAINLOOP_CUH_`。线程数 `NUM_COPY_THREADS` 取 `Ktraits::NUM_PRODUCER_THREADS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_sparse_load.cuh#L265)

<a id="rule-260aebeed03ea"></a> `FP8SparseCollectiveMainloop::load`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_SPARSE_MAINLOOP_CUH_`。线程数 `THREADS_PER_GROUP` 取 `NUM_COPY_THREADS / NUM_GROUPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_sparse_load.cuh#L269)

<a id="rule-8d5adc96bb443"></a> `FlashAttnBwdPostprocessConvertdQ`。几何形状 `MmaShapeN` 取 `get<1>(typename TiledMma::AtomShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L65)

<a id="rule-2d7d9b1832106"></a> `FlashAttnBwdPostprocessConvertdQ`。参与组或分组 `NumdQWarpGgroups` 取 `kNThreads / cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L40)

<a id="rule-2e8b226b530c7"></a> `FlashAttnBwdPostprocessConvertdQ`。块配置 `MinBlocksPerMultiprocessor` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L35)

<a id="rule-f137041e0d57d"></a> `FlashAttnBwdPostprocessConvertdQ`。块配置 `kBlockKSmem` 取 `MmaShapeN % 64 == 0 ? 64 : (MmaShapeN % 32 == 0 ? 32 : 16)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L66)

<a id="rule-3f571aaed9534"></a> `FlashAttnBwdPostprocessConvertdQ`。块配置 `kBlockM` 取 `get<0>(TileShape_MK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L37)

<a id="rule-fa83d8563b726"></a> `FlashAttnBwdPostprocessConvertdQ`。线程数 `MaxThreadsPerBlock` 取 `kNThreads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L34)

<a id="rule-760544bd0f809"></a> `FlashAttnBwdPostprocessConvertdQ`。线程数 `kGmemThreadsPerRow` 取 `cutlass::gcd(kHeadDim / kGmemElemsPerLoad, int(MaxThreadsPerBlock))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L88)

<a id="rule-867bdb186386b"></a> `FlashAttnBwdPostprocessConvertdQ::operator()`。块配置 `kBlockM` 取 `get<0>(TileShape_MK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L157)

<a id="rule-48e3887d35070"></a> `FlashAttnBwdPreprocess`。块配置 `MinBlocksPerMultiprocessor` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L35)

<a id="rule-0b73a14a5e93f"></a> `FlashAttnBwdPreprocess`。块配置 `kBlockKGmem` 取 `kHeadDim % 128 == 0 ? 128 : (kHeadDim % 64 == 0 ? 64 : 32)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L44)

<a id="rule-dbbea92838f0c"></a> `FlashAttnBwdPreprocess`。块配置 `kBlockM` 取 `get<0>(TileShape_MK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L40)

<a id="rule-8c3a6b3f139d0"></a> `FlashAttnBwdPreprocess`。线程数 `MaxThreadsPerBlock` 取 `256`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L34)

<a id="rule-f84ba493b0910"></a> `FlashAttnBwdPreprocess`。线程数 `kGmemThreadsPerRow` 取 `kBlockKGmem / kGmemElemsPerLoad`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L45)

<a id="rule-c449246ebc516"></a> `FlashAttnBwdPreprocess::operator()`。块配置 `kBlockM` 取 `get<0>(TileShape_MK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L146)

<a id="rule-796646cf99239"></a> `FlashAttnFunc.forward`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `(q.shape[-1] + (qv.shape[-1] if qv is not None else 0)) ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_attn_interface.py#L574)

<a id="rule-e7aefd441e814"></a> `FlashAttnFwdCombine`。块配置 `MinBlocksPerMultiprocessor` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L42)

<a id="rule-119253ce85884"></a> `FlashAttnFwdCombine`。块配置 `kBlockKGmem` 取 `kBlockK % 128 == 0 ? 128 : (kBlockK % 64 == 0 ? 64 : 32)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L49)

<a id="rule-d462e1a505ba1"></a> `FlashAttnFwdCombine`。块配置 `kBlockK` 取 `get<1>(TileShape_MK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L45)

<a id="rule-563228671db95"></a> `FlashAttnFwdCombine`。块配置 `kBlockMSmem` 取 `kBlockM % 128 == 0 ? 128 : (kBlockM % 64 == 0 ? 64 : (kBlockM % 32 == 0 ? 32 : (kBlockM % 16 == 0 ? 16 : 8)))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L73)

<a id="rule-a92f24151c05a"></a> `FlashAttnFwdCombine`。块配置 `kBlockM` 取 `get<0>(TileShape_MK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L44)

<a id="rule-3fd19a159c64f"></a> `FlashAttnFwdCombine`。对齐要求 `AlignmentLSE` 取 `std::min(AlignmentLSE_, int(128 / 8 / sizeof(float)))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L34)

<a id="rule-e7b896a83534e"></a> `FlashAttnFwdCombine`。流水级数 `kStages` 取 `4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L36)

<a id="rule-21aad631fede5"></a> `FlashAttnFwdCombine`。线程数 `MaxThreadsPerBlock` 取 `kNThreads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L41)

<a id="rule-652aa12e77ffa"></a> `FlashAttnFwdCombine`。线程数 `kGmemThreadsPerRowLSE` 取 `kBlockMSmem / kGmemElemsPerLoadLSE`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L74)

<a id="rule-e4929ed9d74ca"></a> `FlashAttnFwdCombine`。线程数 `kGmemThreadsPerRow` 取 `kBlockKGmem / kGmemElemsPerLoad`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L50)

<a id="rule-656eaa3977816"></a> `FlashAttnFwdCombine`。线程数 `kSmemThreadsPerColLSEt` 取 `MaxThreadsPerBlock / kBlockMSmem`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L111)

<a id="rule-cf5a6bbba7ce5"></a> `FlashAttnQKVPackedFunc.backward`。分支 `ctx.ndim == 5`。几何形状 `qkv_shape` 取 `q.shape[:-2] + (3, *q.shape[-2:])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_attn_interface.py#L518)

<a id="rule-153210b1d660c"></a> `FlashAttnQKVPackedFunc.backward`。分支 `非（ctx.ndim == 5）`。几何形状 `qkv_shape` 取 `q.shape[:-2] + (num_heads_q + num_heads_k * 2, *q.shape[-1:])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_attn_interface.py#L524)

<a id="rule-c9d6476fcc80f"></a> `FlashAttnQKVPackedFunc.forward`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `qkv.shape[-1] ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_attn_interface.py#L470)

<a id="rule-211b6ebd1be19"></a> `FlashAttnVarlenFunc.forward`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `(q.shape[-1] + (qv.shape[-1] if qv is not None else 0)) ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_attn_interface.py#L670)

<a id="rule-f5edf92c0370b"></a> `FmhaBwdEpilogueKV`。对齐要求 `Alignment` 取 `16 / sizeof(Element)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_epilogue_bwd.hpp#L44)

<a id="rule-e371adbb0f820"></a> `FmhaBwdEpilogueKV`。对齐要求 `Alignment` 取 `16 / sizeof(Element)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_epilogue_bwd.hpp#L44)

<a id="rule-d63fb8f30a48e"></a> `FmhaBwdMainloopTmaWarpSpecialized`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L59)

<a id="rule-d205303e34b1d"></a> `FmhaBwdMainloopTmaWarpSpecialized`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L59)

<a id="rule-554422f5fa672"></a> `FmhaBwdMainloopTmaWarpSpecialized`。参与组或分组 `NumMmaWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L60)

<a id="rule-eee5fd774a866"></a> `FmhaBwdMainloopTmaWarpSpecialized`。参与组或分组 `NumMmaWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L60)

<a id="rule-5bcebeeee1172"></a> `FmhaBwdMainloopTmaWarpSpecialized`。对齐要求 `Alignment` 取 `16 / sizeof(Element)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L72)

<a id="rule-d07ba4f3fbaff"></a> `FmhaBwdMainloopTmaWarpSpecialized`。对齐要求 `Alignment` 取 `16 / sizeof(Element)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L72)

<a id="rule-1450a8301cdfb"></a> `FmhaBwdMainloopTmaWarpSpecialized`。流水级数 `StageCountQ` 取 `2 /*K, V*/ * NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L61)

<a id="rule-906b0491487fd"></a> `FmhaBwdMainloopTmaWarpSpecialized`。流水级数 `StageCountQ` 取 `2 /*K, V*/ * NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L61)

<a id="rule-f031e541c6ea5"></a> `FmhaBwdMainloopTmaWarpSpecialized`。流水级数 `StageCount` 取 `2 /*Q, dO*/ * 2 /* actual stages */`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L62)

<a id="rule-65c223a25276b"></a> `FmhaBwdMainloopTmaWarpSpecialized`。流水级数 `StageCount` 取 `2 /*Q, dO*/ * 2 /* actual stages */`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L62)

<a id="rule-9596359885de6"></a> `FmhaFwdEpilogue`。对齐要求 `Alignment` 取 `16 / sizeof(Element)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_epilogue.hpp#L46)

<a id="rule-bc6f97cdc65dd"></a> `FmhaFwdEpilogue`。对齐要求 `Alignment` 取 `16 / sizeof(Element)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_epilogue.hpp#L46)

<a id="rule-ab22c5adbf841"></a> `FmhaKernelBwdConvert`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_convert.hpp#L67)

<a id="rule-518f6451de1fc"></a> `FmhaKernelBwdConvert`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_convert.hpp#L67)

<a id="rule-69ad08165aee5"></a> `FmhaKernelBwdConvert`。块配置 `kBlockSeq` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_convert.hpp#L71)

<a id="rule-6b7aaf8eba5a9"></a> `FmhaKernelBwdConvert`。块配置 `kBlockSeq` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_convert.hpp#L71)

<a id="rule-fc10df9d6f543"></a> `FmhaKernelBwdConvert`。线程数 `MaxThreadsPerBlock` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_convert.hpp#L68)

<a id="rule-28e81f646c86b"></a> `FmhaKernelBwdConvert`。线程数 `MaxThreadsPerBlock` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_convert.hpp#L68)

<a id="rule-204fe28277b9b"></a> `FmhaKernelBwdConvert`。线程数 `kNumThreadsD` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_convert.hpp#L78)

<a id="rule-0e28b232d6326"></a> `FmhaKernelBwdConvert`。线程数 `kNumThreadsD` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_convert.hpp#L78)

<a id="rule-e653f8c9ee006"></a> `FmhaKernelBwdConvert`。线程数 `kNumThreadsSeq` 取 `MaxThreadsPerBlock / kNumThreadsD`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_convert.hpp#L79)

<a id="rule-e745bf3c2204f"></a> `FmhaKernelBwdConvert`。线程数 `kNumThreadsSeq` 取 `MaxThreadsPerBlock / kNumThreadsD`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_convert.hpp#L79)

<a id="rule-005e6e710f241"></a> `FmhaKernelBwdSumOdO`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L61)

<a id="rule-af95a6acfab9f"></a> `FmhaKernelBwdSumOdO`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L61)

<a id="rule-52bff796863b4"></a> `FmhaKernelBwdSumOdO`。块配置 `kBlockQ` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L70)

<a id="rule-42e2418988069"></a> `FmhaKernelBwdSumOdO`。块配置 `kBlockQ` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L70)

<a id="rule-5c94d60f67c40"></a> `FmhaKernelBwdSumOdO`。线程数 `MaxThreadsPerBlock` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L62)

<a id="rule-5a10e809231ac"></a> `FmhaKernelBwdSumOdO`。线程数 `MaxThreadsPerBlock` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L62)

<a id="rule-f9c3dc57a3e77"></a> `FmhaKernelBwdSumOdO`。线程数 `kNumThreadsD` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L72)

<a id="rule-70877fc2f6994"></a> `FmhaKernelBwdSumOdO`。线程数 `kNumThreadsD` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L72)

<a id="rule-c3b2401b16aa7"></a> `FmhaKernelBwdSumOdO`。线程数 `kNumThreadsQ` 取 `MaxThreadsPerBlock / kNumThreadsD`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L73)

<a id="rule-4936f7c968039"></a> `FmhaKernelBwdSumOdO`。线程数 `kNumThreadsQ` 取 `MaxThreadsPerBlock / kNumThreadsD`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L73)

<a id="rule-187ceb5415c6a"></a> `FmhaKernelTma`。块配置 `MinBlocksPerMultiprocessor` 取 `kBlocksPerSM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_tma.hpp#L108)

<a id="rule-cdfc887ee2ca4"></a> `FmhaKernelTma`。块配置 `MinBlocksPerMultiprocessor` 取 `kBlocksPerSM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/88_hopper_fmha/kernel/fmha_kernel_tma.hpp#L108)

<a id="rule-bb05040170c9f"></a> `FmhaKernelTma`。块配置 `MinBlocksPerMultiprocessor` 取 `kBlocksPerSM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_tma.hpp#L108)

<a id="rule-cc9f69b508b5e"></a> `FmhaKernelTma`。线程数 `MaxThreadsPerBlock` 取 `CollectiveMainloop::MaxThreadsPerBlock`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_tma.hpp#L109)

<a id="rule-864fecf772818"></a> `FmhaKernelTma`。线程数 `MaxThreadsPerBlock` 取 `CollectiveMainloop::MaxThreadsPerBlock`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/88_hopper_fmha/kernel/fmha_kernel_tma.hpp#L109)

<a id="rule-d768478fafe46"></a> `FmhaKernelTma`。线程数 `MaxThreadsPerBlock` 取 `CollectiveMainloop::MaxThreadsPerBlock`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_tma.hpp#L109)

<a id="rule-f370854d881b7"></a> `FmhaKernelTmaWarpSpecialized`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L58)

<a id="rule-064b9aecacc0e"></a> `FmhaKernelTmaWarpSpecialized`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L58)

<a id="rule-98119d282e3c0"></a> `FmhaKernelTmaWarpSpecialized`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L58)

<a id="rule-153bd1c69c4d2"></a> `FmhaKernelTmaWarpSpecialized`。参与组或分组 `NumMmaWarpGroups` 取 `CollectiveMainloop::NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L59)

<a id="rule-ee3cbb3f5f4b8"></a> `FmhaKernelTmaWarpSpecialized`。参与组或分组 `NumMmaWarpGroups` 取 `CollectiveMainloop::NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L59)

<a id="rule-fc0af689d3246"></a> `FmhaKernelTmaWarpSpecialized`。参与组或分组 `NumMmaWarpGroups` 取 `CollectiveMainloop::NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L59)

<a id="rule-49b6a2d8e1468"></a> `FmhaKernelTmaWarpSpecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L127)

<a id="rule-ba6aec3a4c2d7"></a> `FmhaKernelTmaWarpSpecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L127)

<a id="rule-f4ad4cb3f175a"></a> `FmhaKernelTmaWarpSpecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L127)

<a id="rule-d40f8d2840b83"></a> `FmhaKernelTmaWarpSpecialized`。寄存器项 `LoadRegisterRequirement` 取 `40 - 2 * 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L131)

<a id="rule-42d2f4a444dfa"></a> `FmhaKernelTmaWarpSpecialized`。寄存器项 `LoadRegisterRequirement` 取 `40 - 2 * 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L131)

<a id="rule-6b7acda4f4607"></a> `FmhaKernelTmaWarpSpecialized`。寄存器项 `LoadRegisterRequirement` 取 `40 - 2 * 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L131)

<a id="rule-46250fa894da2"></a> `FmhaKernelTmaWarpSpecialized`。寄存器项 `MmaRegisterRequirement` 取 `((TotalRegisterSupply - LoadRegisterRequirement) / NumMmaWarpGroups / 8) * 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L133)

<a id="rule-30bd157cd54bf"></a> `FmhaKernelTmaWarpSpecialized`。寄存器项 `MmaRegisterRequirement` 取 `((TotalRegisterSupply - LoadRegisterRequirement) / NumMmaWarpGroups / 8) * 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L133)

<a id="rule-b6e018a8c274a"></a> `FmhaKernelTmaWarpSpecialized`。寄存器项 `MmaRegisterRequirement` 取 `((TotalRegisterSupply - LoadRegisterRequirement) / NumMmaWarpGroups / 8) * 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L133)

<a id="rule-207d6ba69d2ad"></a> `FmhaKernelTmaWarpSpecialized`。寄存器项 `TotalRegisterSupply` 取 `(64*1024 / MaxThreadsPerBlock / MinBlocksPerMultiprocessor / 8) * 8 * MaxThreadsPerBlock / cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L132)

<a id="rule-a935706896dec"></a> `FmhaKernelTmaWarpSpecialized`。寄存器项 `TotalRegisterSupply` 取 `(64*1024 / MaxThreadsPerBlock / MinBlocksPerMultiprocessor / 8) * 8 * MaxThreadsPerBlock / cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L132)

<a id="rule-2f8bf19d46f01"></a> `FmhaKernelTmaWarpSpecialized`。寄存器项 `TotalRegisterSupply` 取 `(64*1024 / MaxThreadsPerBlock / MinBlocksPerMultiprocessor / 8) * 8 * MaxThreadsPerBlock / cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L132)

<a id="rule-05b7a33cd446c"></a> `FmhaKernelTmaWarpSpecialized`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L68)

<a id="rule-460096d45486c"></a> `FmhaKernelTmaWarpSpecialized`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L68)

<a id="rule-62ac33096e6b9"></a> `FmhaKernelTmaWarpSpecialized`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L68)

<a id="rule-0c6c08e23fe64"></a> `FmhaKernelTmaWarpSpecialized`。线程数 `MaxThreadsPerBlock` 取 `(NumMmaWarpGroups + NumLoadWarpGroups) * cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L128)

<a id="rule-cb7ef53874a28"></a> `FmhaKernelTmaWarpSpecialized`。线程数 `MaxThreadsPerBlock` 取 `(NumMmaWarpGroups + NumLoadWarpGroups) * cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L128)

[返回HOPPER 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-c81fd6164)
