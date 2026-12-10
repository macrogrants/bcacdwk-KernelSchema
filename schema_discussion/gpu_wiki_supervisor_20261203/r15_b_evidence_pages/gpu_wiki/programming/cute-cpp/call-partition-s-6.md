# partition_S · 调用时的参数与作用域（6）

以 Copy 的线程/值布局取得源端分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-ff793bfb871b2b"></a> `ProblemShape_MNKL`：源 tensor为 `as_position_independent_swizzle_tensor(sSFB)`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 1080 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1080)

<a id="args-0adb52b568cc3b"></a> `ProblemShape_MNKL`：源 tensor为 `cB`。 [sm100_mma_mixed_tma_cpasync_warpspecialized.hpp 第 611 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L611)

<a id="args-49e17101aa662d"></a> `ProblemShape_MNKL`：源 tensor为 `cgB_nk_in`。 [sm100_mma_mixed_tma_cpasync_warpspecialized.hpp 第 610 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L610)

<a id="args-1cac0e8885759e"></a> `ProblemShape_MNKL`：源 tensor为 `gB`。 [sm100_mma_mixed_tma_cpasync_warpspecialized.hpp 第 605 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L605)

<a id="args-21b909f9a86fd3"></a> `ProducerLoadCallbacks`：源 tensor为 `gAux_epi`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 368 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L368)

<a id="args-42c4eb4c9f3da9"></a> `QLoader`：源 tensor为 `gQ`。 [load_q.cuh 第 83 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_q.cuh#L83)

<a id="args-7801dd07ba4d4a"></a> `QLoader`：源 tensor为 `gSFQ`。 [load_q.cuh 第 87 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_q.cuh#L87)

<a id="args-b506bd9e63fc89"></a> `ResidueMNK`：源 tensor为 `cA`。 [sm70_mma_twostage.hpp 第 462 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L462)

<a id="args-9e86d30ca31411"></a> `ResidueMNK`：源 tensor为 `cB`。 [sm70_mma_twostage.hpp 第 463 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L463)

<a id="args-55bd6eff6533e6"></a> `ResidueMNK`：源 tensor为 `gA`。 [sm70_mma_twostage.hpp 第 192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L192)

<a id="args-d410e116fc27fd"></a> `ResidueMNK`：源 tensor为 `gB`。 [sm70_mma_twostage.hpp 第 194 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L194)

<a id="args-35009698d09880"></a> `ResidueMNK`：源 tensor为 `sA`。 [sm70_mma_twostage.hpp 第 219 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L219)

<a id="args-aa11b471bde819"></a> `ResidueMNK`：源 tensor为 `sAcc`。 [sm70_epilogue_vectorized.hpp 第 340 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L340)

<a id="args-435586d3fc465a"></a> `ResidueMNK`：源 tensor为 `sB`。 [sm70_mma_twostage.hpp 第 225 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L225)

<a id="args-6024dd20bb245e"></a> `ResidueMNK`：源 tensor为 `sC`。 [sm70_epilogue_vectorized.hpp 第 222 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L222)

<a id="args-0cbfd9dfe0b13c"></a> `RingState`：源 tensor为 `tma_sO(_, _, col_base/64 + (D_V/4)/64)`。 [kernel.cuh 第 380 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L380)

<a id="args-89f734f16cd31f"></a> `RingState`：源 tensor为 `tma_sO(_, _, col_base/64)`。 [kernel.cuh 第 373 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L373)

<a id="args-4d212e507ed027"></a> `Rotary`：源 tensor为 `cute::make_identity_tensor(Shape<Int<kBlockMN>, Int<kHeadDim / 2>>{})`。 [rotary.h 第 317 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L317)

<a id="args-b029002eb4b7f8"></a> `Rotary`：源 tensor为 `cute::make_identity_tensor(Shape<Int<kBlockMN>, Int<kHeadDim>>{})`。 [rotary.h 第 277 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L277)

<a id="args-b246793b4e153d"></a> `Rotary`：源 tensor为 `gCos`。 [rotary.h 第 169 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L169)

<a id="args-c38d9945bb9610"></a> `Rotary`：源 tensor为 `gK`。 [rotary.h 第 367 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L367)

<a id="args-6ce4ff149cbb03"></a> `Rotary`：源 tensor为 `gSin`。 [rotary.h 第 170 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L170)

<a id="args-a434a9b434481d"></a> `Rotary`：源 tensor为 `sK`。 [rotary.h 第 366 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L366)

<a id="args-8fc5475a3344e6"></a> `Rotary`：源 tensor为 `sQ`。 [rotary.h 第 276 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L276)

<a id="args-bfc63b6c381b5d"></a> `SharedStorage`：源 tensor为 `gA`。 [tma_load_testbed.hpp 第 88 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load_testbed.hpp#L88)

<a id="args-25cf4414fbb433"></a> `SharedStorage`：源 tensor为 `sA`。 [kernel_impl.cuh 第 244 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L244)

<a id="args-eff7ee5afb56fc"></a> `SharedStorage`：源 tensor为 `sB`。 [tma_store_testbed.hpp 第 85 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_store_testbed.hpp#L85)

<a id="args-a5fd6032517fba"></a> `SharedStorage`：源 tensor为 `sSFA`。 [kernel_impl.cuh 第 255 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L255)

<a id="args-1b2c09eb09de69"></a> `SharedStorage`：源 tensor为 `sSFB`。 [kernel_impl.cuh 第 264 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L264)

<a id="args-d3e5702b02d347"></a> `SharedStorage`：源 tensor为 `tCtAcc`。 [tgv_gemm.cuh 第 662 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L662)

<a id="args-57f9d57f0392d6"></a> `SmemCopyLdOpC`：源 tensor为 `sC`。 [cooperative_gemm.hpp 第 138 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L138)

<a id="args-6bda00c8b06768"></a> `SmemCopyOpA`：源 tensor为 `sA`。 [cooperative_gemm.hpp 第 314 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L314)

<a id="args-de02c472915520"></a> `SmemCopyOpA`：源 tensor为 `sB`。 [cooperative_gemm.hpp 第 321 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L321)

<a id="args-743e5cc02829a6"></a> `SmemSwizzle`：源 tensor为 `gState`。 [kernel_checkpointing_ssu_common.cuh 第 425 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L425)

<a id="args-0e300b957bb3a7"></a> `SmemSwizzle`：源 tensor为 `g_full`。 [kernel_checkpointing_ssu_common.cuh 第 378 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L378)

<a id="args-51039be9b28d4d"></a> `SmemSwizzle`：源 tensor为 `id`。 [kernel_checkpointing_ssu_common.cuh 第 372 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L372)

<a id="args-c5067ee3a33461"></a> `SmemTransposeFP8_64x64`：源 tensor为 `s_in`。 [kernel_traits.cuh 第 131 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L131)

<a id="args-2c16e6b89be48a"></a> `SrcTensor`：源 tensor为 `tOcV`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 264 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L264)

<a id="args-77f5ddcd9ed865"></a> `SrcTensor`：源 tensor为 `tOgV`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 263 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L263)

<a id="args-835f152431b53c"></a> `SrcTensor`：源 tensor为 `tScK`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 238 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L238)

<a id="args-d5a3ed14997448"></a> `SrcTensor`：源 tensor为 `tScQ`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 185 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L185)

<a id="args-bbcfc87fbc66d2"></a> `SrcTensor`：源 tensor为 `tSgK`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 237 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L237)

<a id="args-abf461fb74ee6e"></a> `SrcTensor`：源 tensor为 `tSgQ`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 184 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L184)

<a id="args-938fcc732a9f0c"></a> `TensorA`：源 tensor为 `tBulkAcc_epi`。 [sm100_mma_warpspecialized_emulated.hpp 第 944 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L944)

<a id="args-f47c4a70e361b4"></a> `TensorMapC`：源 tensor为 `gC_epi`。 [sm100_epilogue_array_tma_warpspecialized.hpp 第 533 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L533)

<a id="args-4e4b029b384979"></a> `TensorMapC`：源 tensor为 `gC_imag_epi`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 498 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L498)

<a id="args-a3b4165368e228"></a> `TensorMapC`：源 tensor为 `gC_real_epi`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 497 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L497)

<a id="args-7993dc5353b973"></a> `TensorMapD`：源 tensor为 `flat_divide(cD_mn, EpilogueTile{})`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 745 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L745)

<a id="args-221db83c8efbb8"></a> `TensorMapD`：源 tensor为 `sC_epi`。 [sm100_epilogue_array_tma_warpspecialized.hpp 第 721 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L721)

<a id="args-0758cbf5d7dbc9"></a> `TensorMapD`：源 tensor为 `sC_imag_epi`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 707 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L707)

<a id="args-209f7c331a01d0"></a> `TensorMapD`：源 tensor为 `sC_real_epi`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 706 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L706)

<a id="args-07674d0c529601"></a> `TensorMapD`：源 tensor为 `sD_epi`。 [sm100_epilogue_array_tma_warpspecialized.hpp 第 757 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L757)

<a id="args-58d26921ef1889"></a> `TensorMapD`：源 tensor为 `sD_imag_epi`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 732 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L732)

<a id="args-e44e7c7c3a83ee"></a> `TensorMapD`：源 tensor为 `sD_real_epi`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 730 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L730)

<a id="args-247f2eeff39709"></a> `TensorMapD`：源 tensor为 `tAcc_epi`。 [sm100_epilogue_array_tma_warpspecialized.hpp 第 702 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L702)

<a id="args-9772e5fca46cd9"></a> `TensorMapD`：源 tensor为 `tAcc_imag_epi`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 689 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L689)

<a id="args-b5cf5e05520910"></a> `TensorMapD`：源 tensor为 `tAcc_real_epi`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 687 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L687)

<a id="args-b94b00cf6ea2a0"></a> `TensorMaps`：源 tensor为 `tCsSFA_compact`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 861 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L861)

<a id="args-144c835d55b9cf"></a> `TensorMaps`：源 tensor为 `tCsSFB_compact`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 867 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L867)

<a id="args-0b60674aeebcd9"></a> `TensorStorage`：源 tensor为 `flat_divide(sX_epi, EpilogueTile{})`。 [sm90_ssd_epilogue.hpp 第 551 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L551)

<a id="args-61835dabe24682"></a> `TensorStorage`：源 tensor为 `flat_divide(sZ_epi, EpilogueTile{})`。 [sm90_ssd_epilogue.hpp 第 559 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L559)

<a id="args-c13aee53d0bacd"></a> `TensorStorage`：源 tensor为 `gB`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 425 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L425)

<a id="args-ddca11959eecb5"></a> `TensorStorage`：源 tensor为 `gC`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 437 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L437)

<a id="args-518d0a5d7d98ca"></a> `TensorStorage`：源 tensor为 `gS`。 [mixed_input_utils.hpp 第 1118 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1118)

<a id="args-4a03685a0da3e4"></a> `TensorStorage`：源 tensor为 `gX`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 315 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L315)

[返回partition_S 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
