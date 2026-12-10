# __shfl_xor_sync · 调用时的参数与作用域（2）

在参与 mask 和 width 指定的分区内从与 lane id 按位异或后的 lane取寄存器值。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-0fc7a2c3aec72e"></a> `CheckpointingSsuStorage8bit`：mask为 `constants::MASK_ALL_LANES`，本 lane 的值为 `per_thread_amax[i]`，delta 或异或掩码为 `2`。 [kernel_checkpointing_ssu_8bit.cuh 第 490 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L490)

<a id="args-b2fefc25652bb9"></a> `CollectiveSoftmax`：mask为 `uint32_t(-1)`，本 lane 的值为 `a_sum(i)`，delta 或异或掩码为 `stride<r>(reduction_target) * j`。 [fmha_collective_softmax.hpp 第 281 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_softmax.hpp#L281)

<a id="args-658e5d7e64c644"></a> `CollectiveSoftmax`：mask为 `uint32_t(-1)`，本 lane 的值为 `overload_to_native(s_max(i))`，delta 或异或掩码为 `stride<r>(reduction_target_qk) * j`。 [fmha_collective_softmax.hpp 第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_softmax.hpp#L116)

<a id="args-a2c557af0fc50a"></a> `CollectiveSoftmax`：mask为 `uint32_t(-1)`，本 lane 的值为 `s_max(i)`，delta 或异或掩码为 `stride<r>(reduction_target_qk) * j`。 [fmha_collective_softmax.hpp 第 173 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_softmax.hpp#L173)

<a id="args-2264ad7edb6334"></a> `CompileTimeArray`：mask为 `mask`，本 lane 的值为 `send_val`，delta 或异或掩码为 `NUM_ENTRIES`，可选 width为 `LOGICAL_WARP_THREADS`。 [warp_exchange_shfl.cuh 第 188 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_exchange_shfl.cuh#L188)

<a id="args-8e491c9f007c14"></a> `ConsumerStoreCallbacks`：mask为 `0xFFFFFFFF`，本 lane 的值为 `frg_shfl`，delta 或异或掩码为 `lane_layout_MN(m, _0{})`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 1355 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1355)

<a id="args-6fb37601eea662"></a> `ConsumerStoreCallbacks`：mask为 `0xffffffff`，本 lane 的值为 `amax`，delta 或异或掩码为 `(i * NumThreadsPerQuad)`。 [sm120_visitor_store_tma_warpspecialized.hpp 第 754 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L754)

<a id="args-598f631fcf7bd7"></a> `ConsumerStoreCallbacks`：mask为 `0xffffffff`，本 lane 的值为 `amax`，delta 或异或掩码为 `i`。 [sm120_visitor_store_tma_warpspecialized.hpp 第 350 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L350)

<a id="args-cf00ef09e30ca9"></a> `DecodeDsv3_2Smem`：mask为 `0xffffffff`，本 lane 的值为 `local_max[0]`，delta 或异或掩码为 `s`。 [decode_dsv3_2_kernel.cuh 第 411 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L411)

<a id="args-5a18e4f191957e"></a> `DecodeDsv3_2Smem`：mask为 `0xffffffff`，本 lane 的值为 `local_max[1]`，delta 或异或掩码为 `s`。 [decode_dsv3_2_kernel.cuh 第 412 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L412)

<a id="args-d85d495ebf9b5b"></a> `DecodeDsv3_2Smem`：mask为 `0xffffffff`，本 lane 的值为 `local_sum[0]`，delta 或异或掩码为 `s`。 [decode_dsv3_2_kernel.cuh 第 429 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L429)

<a id="args-133f2323ae475e"></a> `DecodeDsv3_2Smem`：mask为 `0xffffffff`，本 lane 的值为 `local_sum[1]`，delta 或异或掩码为 `s`。 [decode_dsv3_2_kernel.cuh 第 430 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L430)

<a id="args-1ddb97bef868c0"></a> `DecodeDsv4Smem`：mask为 `0xffffffff`，本 lane 的值为 `local_max`，delta 或异或掩码为 `s`。 [decode_dsv4_kernel.cuh 第 837 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L837)

<a id="args-bd3dc01cfa7ea6"></a> `DecodeDsv4Smem`：mask为 `0xffffffff`，本 lane 的值为 `local_max[0]`，delta 或异或掩码为 `s`。 [decode_dsv4_kernel.cuh 第 468 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L468)

<a id="args-be4097721df09b"></a> `DecodeDsv4Smem`：mask为 `0xffffffff`，本 lane 的值为 `local_max[1]`，delta 或异或掩码为 `s`。 [decode_dsv4_kernel.cuh 第 469 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L469)

<a id="args-5b3a7e34d3311c"></a> `DecodeDsv4Smem`：mask为 `0xffffffff`，本 lane 的值为 `local_sum`，delta 或异或掩码为 `s`。 [decode_dsv4_kernel.cuh 第 848 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L848)

<a id="args-942afff2accada"></a> `DecodeDsv4Smem`：mask为 `0xffffffff`，本 lane 的值为 `local_sum[0]`，delta 或异或掩码为 `s`。 [decode_dsv4_kernel.cuh 第 484 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L484)

<a id="args-72969c4c4f4e52"></a> `DecodeDsv4Smem`：mask为 `0xffffffff`，本 lane 的值为 `local_sum[1]`，delta 或异或掩码为 `s`。 [decode_dsv4_kernel.cuh 第 485 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L485)

<a id="args-27665073767f61"></a> `EpilogueGemmKReduction`：mask为 `0xffffffff`，本 lane 的值为 `sum[i]`，delta 或异或掩码为 `1`。 [epilogue_gemm_k_reduction.h 第 158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_gemm_k_reduction.h#L158)

<a id="args-ffbee4d0b7834b"></a> `EpilogueGemmKReduction`：mask为 `0xffffffff`，本 lane 的值为 `sum[i]`，delta 或异或掩码为 `2`。 [epilogue_gemm_k_reduction.h 第 159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_gemm_k_reduction.h#L159)

<a id="args-9fc28a5bdb31a2"></a> `FP4Converter`：mask为 `uint32_t(-1)`，本 lane 的值为 `localMax`，delta 或异或掩码为 `1`。 [fused_dit_layernorm.cuh 第 336 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L336)

<a id="args-e59f763b4dda76"></a> `FP8Converter`：mask为 `uint32_t(-1)`，本 lane 的值为 `localMax`，delta 或异或掩码为 `1`。 [fused_dit_layernorm.cuh 第 426 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L426)

<a id="args-c884b07be29e3b"></a> `FP8Converter`：mask为 `uint32_t(-1)`，本 lane 的值为 `localMax`，delta 或异或掩码为 `2`。 [fused_dit_layernorm.cuh 第 428 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L428)

<a id="args-e30c5f5f343d8b"></a> `FlashAttnConfig`：mask为 `0xffffffff`，本 lane 的值为 `global_row_denominator(row_idx, row_rep_idx)`，delta 或异或掩码为 `1`。 [flash_attn_cute.cu 第 398 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L398)

<a id="args-ea436a3089e8a0"></a> `FlashAttnConfig`：mask为 `0xffffffff`，本 lane 的值为 `global_row_denominator(row_idx, row_rep_idx)`，delta 或异或掩码为 `2`。 [flash_attn_cute.cu 第 400 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L400)

<a id="args-a3bafda87e1068"></a> `FlashAttnConfig`：mask为 `0xffffffff`，本 lane 的值为 `new_row_max(row_idx, row_rep_idx)`，delta 或异或掩码为 `1`。 [flash_attn_cute.cu 第 295 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L295)

<a id="args-71d0b550090eb6"></a> `FlashAttnConfig`：mask为 `0xffffffff`，本 lane 的值为 `new_row_max(row_idx, row_rep_idx)`，delta 或异或掩码为 `2`。 [flash_attn_cute.cu 第 299 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L299)

<a id="args-02af450f584b4f"></a> `FusedOp`：mask为 `0xffffffff`，本 lane 的值为 `local_absmax`，delta 或异或掩码为 `offset`。 [trtllm_allreduce_fusion.cuh 第 1041 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L1041)

<a id="args-8aabceb7a62d32"></a> `HeadState`：mask为 `~0U`，本 lane 的值为 `x`，delta 或异或掩码为 `xorMask`。 [mha_sm90.cu 第 1829 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1829)

<a id="args-364915efc17b45"></a> `HopperKernelTraits`：mask为 `0x11111111`，本 lane 的值为 `d[j]`，delta 或异或掩码为 `0x1`。 [mla_hopper.cuh 第 1194 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L1194)

<a id="args-22adee8ee716ec"></a> `HopperKernelTraits`：mask为 `0x11111111`，本 lane 的值为 `d[j]`，delta 或异或掩码为 `0x2`。 [mla_hopper.cuh 第 1193 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L1193)

<a id="args-b36ea8497fb2d3"></a> `IsExtraBlock`：mask为 `0xFFFFFFFF`，本 lane 的值为 `valid_mask`，delta 或异或掩码为 `0x1`。 [kernel.cuh 第 719 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L719)

<a id="args-cce0bb0c99c6e6"></a> `IsExtraBlock`：mask为 `0xFFFFFFFF`，本 lane 的值为 `valid_mask`，delta 或异或掩码为 `0x2`。 [kernel.cuh 第 720 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L720)

<a id="args-a992e6794a9a80"></a> `LamportBufferLayout`：mask为 `active_mask`，本 lane 的值为 `val`，delta 或异或掩码为 `mask`，可选 width为 `kWARP_SIZE`。 [trtllm_mnnvl_allreduce.cuh 第 625 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L625)

<a id="args-0be0404720d6a9"></a> `LamportBufferLayout`：mask为 `kFINAL_MASK`，本 lane 的值为 `val`，delta 或异或掩码为 `mask`，可选 width为 `kWARP_SIZE`。 [trtllm_mnnvl_allreduce.cuh 第 610 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L610)

<a id="args-16ae953290e30e"></a> `MainloopArgs`：mask为 `0xffffffff`，本 lane 的值为 `rL[0]`，delta 或异或掩码为 `1`。 [splitkv_mla.cuh 第 288 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/splitkv_mla.cuh#L288)

<a id="args-b3cd431bc535ec"></a> `MainloopArgs`：mask为 `0xffffffff`，本 lane 的值为 `rL[0]`，delta 或异或掩码为 `2`。 [splitkv_mla.cuh 第 289 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/splitkv_mla.cuh#L289)

<a id="args-4651699b67924e"></a> `MainloopArgs`：mask为 `0xffffffff`，本 lane 的值为 `rL[1]`，delta 或异或掩码为 `1`。 [splitkv_mla.cuh 第 290 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/splitkv_mla.cuh#L290)

<a id="args-6a96f731b8f832"></a> `MainloopArgs`：mask为 `0xffffffff`，本 lane 的值为 `rL[1]`，delta 或异或掩码为 `2`。 [splitkv_mla.cuh 第 291 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/splitkv_mla.cuh#L291)

<a id="args-8b61786e7fe30d"></a> `NoOpRefill`：mask为 `int32_t(-1)`，本 lane 的值为 `local_sfp`，delta 或异或掩码为 `2`。 [mainloop.cuh 第 734 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L734)

<a id="args-2f9925f5bb43d3"></a> `OutputFragments`：mask为 `0xffffffff`，本 lane 的值为 `delta_value`，delta 或异或掩码为 `i`。 [kernel_backward.h 第 2533 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L2533)

<a id="args-af9f8dc1418bda"></a> `PVGemmComputer`：mask为 `int32_t(-1)`，本 lane 的值为 `local_sfp`，delta 或异或掩码为 `2`。 [pv_gemm.cuh 第 110 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/consumer/pv_gemm.cuh#L110)

<a id="args-6b65947f13e915"></a> `PackedVec`：mask为 `0xffffffff`，本 lane 的值为 `localMax`，delta 或异或掩码为 `1`，可选 width为 `32`。 [nvfp4_attention_sm120_quantize.cu 第 163 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L163)

<a id="args-28274ac4eb680f"></a> `PackedVec`：mask为 `uint32_t(-1)`，本 lane 的值为 `error4`，delta 或异或掩码为 `1`。 [quantization_utils.cuh 第 640 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L640)

<a id="args-1532eaa7f10c2e"></a> `PackedVec`：mask为 `uint32_t(-1)`，本 lane 的值为 `error4`，delta 或异或掩码为 `2`。 [quantization_utils.cuh 第 644 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L644)

<a id="args-6e847008b40024"></a> `PackedVec`：mask为 `uint32_t(-1)`，本 lane 的值为 `error6`，delta 或异或掩码为 `1`。 [quantization_utils.cuh 第 641 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L641)

<a id="args-8213cb9e15ceb9"></a> `PackedVec`：mask为 `uint32_t(-1)`，本 lane 的值为 `error6`，delta 或异或掩码为 `2`。 [quantization_utils.cuh 第 645 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L645)

<a id="args-7262d66579dd2c"></a> `PackedVec`：mask为 `uint32_t(-1)`，本 lane 的值为 `localMax`，delta 或异或掩码为 `1`。 [quantization_utils.cuh 第 459 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L459)

<a id="args-6e8bbbcea08fbb"></a> `PackedVec`：mask为 `uint32_t(-1)`，本 lane 的值为 `localMax`，delta 或异或掩码为 `2`。 [quantization_utils.cuh 第 462 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L462)

<a id="args-1b6ca3abe0ec35"></a> `PartialSoftmaxResult`：mask为 `0xffffffff`，本 lane 的值为 `thread_exclusive_prefix_sum`，delta 或异或掩码为 `offset`。 [sampling.cuh 第 211 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/sampling.cuh#L211)

<a id="args-e3448001e758c2"></a> `PartialSoftmaxResult`：mask为 `0xffffffff`，本 lane 的值为 `warp_exclusive_prefix_sum`，delta 或异或掩码为 `offset`。 [sampling.cuh 第 241 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/sampling.cuh#L241)

<a id="args-04643e460f99b4"></a> `PatternVisitor`：mask为 `mask`，本 lane 的值为 `value`，delta 或异或掩码为 `1`。 [utils.cuh 第 538 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L538)

<a id="args-5396ec7be60fd5"></a> `PatternVisitor`：mask为 `mask`，本 lane 的值为 `value`，delta 或异或掩码为 `16`。 [utils.cuh 第 542 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L542)

<a id="args-e192a1a41d93aa"></a> `PatternVisitor`：mask为 `mask`，本 lane 的值为 `value`，delta 或异或掩码为 `2`。 [utils.cuh 第 539 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L539)

<a id="args-97b866635f0b1e"></a> `PatternVisitor`：mask为 `mask`，本 lane 的值为 `value`，delta 或异或掩码为 `4`。 [utils.cuh 第 540 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L540)

<a id="args-2b8fd7cc3ea9c2"></a> `PatternVisitor`：mask为 `mask`，本 lane 的值为 `value`，delta 或异或掩码为 `8`。 [utils.cuh 第 541 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L541)

<a id="args-809aa262c275a1"></a> `RmemTensor`：mask为 `0xffffffff`，本 lane 的值为 `acc`，delta 或异或掩码为 `i`，可选 width为 `32`。 [tgv_gqa.cuh 第 484 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L484)

<a id="args-257bc00b147969"></a> `SM120_16x32x64_TN_VS_NVFP4`：mask为 `int32_t(-1)`，本 lane 的值为 `_pd`，delta 或异或掩码为 `1`。 [cute_extension.h 第 125 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L125)

<a id="args-0ce7f8f2c86aa1"></a> `SM50_Shuffle_U32_2x2Trans_XOR1`：mask为 `0xffffffff`，本 lane 的值为 `x0`，delta 或异或掩码为 `1`。 [copy_sm50.hpp 第 54 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm50.hpp#L54)

<a id="args-8462f2d2b09c34"></a> `SM50_Shuffle_U32_2x2Trans_XOR1`：mask为 `0xffffffff`，本 lane 的值为 `x1`，delta 或异或掩码为 `1`。 [copy_sm50.hpp 第 57 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm50.hpp#L57)

<a id="args-3b6061d613ab26"></a> `SM50_Shuffle_U32_2x2Trans_XOR4`：mask为 `0xffffffff`，本 lane 的值为 `x0`，delta 或异或掩码为 `4`。 [copy_sm50.hpp 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm50.hpp#L82)

<a id="args-af808e107caf50"></a> `SharedStorage`：mask为 `0xFFFFFFFF`，本 lane 的值为 `accum_sum_element_`，delta 或异或掩码为 `i`。 [gemm_with_layernorm.h 第 551 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L551)

<a id="args-e2e9bb1ec9c15b"></a> `SharedStorage`：mask为 `0xFFFFFFFF`，本 lane 的值为 `accum_sum_square_`，delta 或异或掩码为 `i`。 [gemm_with_layernorm.h 第 552 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L552)

<a id="args-de5a8949be7621"></a> `SharedStorage`：mask为 `0xFFFFFFFF`，本 lane 的值为 `static_cast<float>(accum)`，delta 或异或掩码为 `mask`，可选 width为 `32`。 [gemv_blockscaled.h 第 499 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L499)

<a id="args-95b98c619c59a5"></a> `SoftmaxFused`：mask为 `int32_t(-1)`，本 lane 的值为 `chunk_max`，delta 或异或掩码为 `1`。 [softmax.cuh 第 495 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/consumer/softmax.cuh#L495)

[返回__shfl_xor_sync 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
