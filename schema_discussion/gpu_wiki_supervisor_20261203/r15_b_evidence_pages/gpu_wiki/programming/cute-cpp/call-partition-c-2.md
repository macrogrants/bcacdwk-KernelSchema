# partition_C · 调用时的参数与作用域（2）

按所选 MMA 的累加器映射取 C/D 分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a38b895f8bd34e"></a> `SharedStorage`：C/D tensor为 `gBias`。 [tgv_gemm.cuh 第 744 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L744)

<a id="args-848b3059fe6f81"></a> `SharedStorage`：C/D tensor为 `gC`。 [tgv_gemm.cuh 第 425 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L425)

<a id="args-8c5d5483899da6"></a> `SmemCopyLdOpC`：C/D tensor为 `sC`。 [cooperative_gemm.hpp 第 407 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L407)

<a id="args-e7d17c53bdcb8f"></a> `SmemCopyOpC`：C/D tensor为 `sC`。 [cooperative_gemm.hpp 第 387 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L387)

<a id="args-d1e6557788e35a"></a> `TensorStorage`：C/D tensor为 `coord_tensor`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 694 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L694)

<a id="args-84315e52a97743"></a> `TensorStorage`：C/D tensor为 `sDeltaA_col`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 693 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L693)

<a id="args-646a254b1f4991"></a> `TensorStorage`：C/D tensor为 `sDeltaA_row`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 692 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L692)

<a id="args-4fc3aed3d5307d"></a> `TensorStorage`：C/D tensor为 `sDelta_row`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 691 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L691)

<a id="args-f5542cf302299f"></a> `TensorStorageEpi`：C/D tensor为 `cS`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 988 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L988)

<a id="args-4605675939348d"></a> `ThrMMA`：C/D tensor为 `CTensor&& ctensor`。 [mma_atom.hpp 第 467 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L467)

<a id="args-ed0c3b9faa58d0"></a> `ThrMMA`：C/D tensor为 `ctensor`。 [mma_atom.hpp 第 502 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L502)

<a id="args-c7d2cf30e5ed9c"></a> `TiledBMM2`：C/D tensor为 `gO`。 [tgv_gqa.cuh 第 792 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L792)

<a id="args-5a80921a9ac3d3"></a> `TiledBMM2`：C/D tensor为 `sAcc1(_,_,0)`。 [tgv_gqa.cuh 第 972 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L972)

<a id="args-d48f0adc3d644d"></a> `TiledBMM2`：C/D tensor为 `sS(_,_,0)`。 [tgv_gqa.cuh 第 775 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L775)

<a id="args-123d63289b4b70"></a> `TiledMMA`：C/D tensor为 `caccS`。 [flash_bwd_kernel.h 第 403 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L403)

<a id="args-412039fcf4829c"></a> `WarpGroupLayout`：C/D tensor为 `coord_tensor`。 [warpgroup.cuh 第 110 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/warpgroup.cuh#L110)

<a id="args-c39291c58786ec"></a> `has_decay`：C/D tensor为 `id_half`。 [kernel_checkpointing_ssu_common.cuh 第 936 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L936)

<a id="args-26001c6359e9ac"></a> `has_decay`：C/D tensor为 `smem_CB_half`。 [kernel_checkpointing_ssu_common.cuh 第 944 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L944)

<a id="args-47b7a1ea645dd2"></a> `has_decay`：C/D tensor为 `smem_x_tile`。 [kernel_checkpointing_ssu_common.cuh 第 1311 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1311)

<a id="args-169aa3803ad913"></a> `has_decay`：C/D tensor为 `smem_z_tile`。 [kernel_checkpointing_ssu_common.cuh 第 1332 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1332)

<a id="args-d72b238b226294"></a> `ifndef FLASHINFER_ATTENTION_HOPPER_FP8_MAINLOOP_MMA_CUH_`：C/D tensor为 `cS`。 [mainloop_mma.cuh 第 98 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_mma.cuh#L98)

<a id="args-07be495223b2ed"></a> `ifndef FLASHINFER_ATTENTION_HOPPER_MAINLOOP_MMA_CUH_`：C/D tensor为 `cS`。 [mainloop_mma.cuh 第 148 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop_mma.cuh#L148)

<a id="args-2448a2644dfde3"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：C/D tensor为 `denom_broadcast_mat`。 [decode_mla_cute_sm80.cuh 第 321 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L321)

<a id="args-ed239d5ba93c2e"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：C/D tensor为 `gmem_output_chunk`。 [decode_mla_cute_sm80.cuh 第 314 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L314)

<a id="args-0a9f01843dbebe"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：C/D tensor为 `o_scale_broadcast_mat`。 [decode_mla_cute_sm80.cuh 第 320 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L320)

<a id="args-59ce0c45171493"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：C/D tensor为 `smem_att`。 [decode_mla_cute_sm80.cuh 第 278 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L278)

<a id="args-97b44a01df654c"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：C/D tensor为 `gI`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh 第 232 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L232)

<a id="args-2a5ab0e3452614"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：C/D tensor为 `gI`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh 第 225 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L225)

<a id="args-c016369dba932a"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_BF16_DIM128_STATIC_SPLITK_KERNELS_CUH_`：C/D tensor为 `gI`。 [smallm_bf16_dim128_static_splitk_kernels.cuh 第 229 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static_splitk_kernels.cuh#L229)

<a id="args-594dd313fca5a1"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_STATIC_SPLITK_KERNELS_CUH_`：C/D tensor为 `gI`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh 第 249 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L249)

<a id="args-d0a8cb7a8b577f"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_STATIC_SPLITK_KERNELS_CUH_`：C/D tensor为 `gI`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh 第 238 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L238)

<a id="args-298721346b3821"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：C/D tensor为 `gAtt`。 [kernels.cuh 第 408 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L408)

<a id="args-ce2a6a1af4fd01"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：C/D tensor为 `gI`。 [kernels.cuh 第 413 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L413)

<a id="args-f5d0ad306f4556"></a> `ifndef SRC_GROUP_GEMM_KERNELS_CUH_`：C/D tensor为 `gI`。 [kernels.cuh 第 761 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L761)

<a id="args-4bbb8689d02084"></a> `ifndef SRC_STEM_STEM_KERNELS_CUH_`：C/D tensor为 `gI`。 [stem_kernels.cuh 第 852 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L852)

[返回partition_C 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
