# partition_D · 调用时的参数与作用域（6）

以同一 Copy 的目标 TV 布局取得目标分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-41dfa757362a07"></a> `TiledBMM2`：目标 tensor为 `tCsAcc1`。 [tgv_gqa.cuh 第 973 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L973)

<a id="args-66dc105c55d20c"></a> `TiledBMM2`：目标 tensor为 `tCsS`。 [tgv_gqa.cuh 第 964 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L964)

<a id="args-2205474ec6e024"></a> `TiledCopy`：目标 tensor为 `cCD`。 [sm100_epilogue_nosmem.hpp 第 410 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L410)

<a id="args-be03626bd5a737"></a> `TiledCopy`：目标 tensor为 `cD`。 [sm100_epilogue_array_nosmem.hpp 第 453 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L453)

<a id="args-c853221972ffe3"></a> `TiledCopy`：目标 tensor为 `cT_epi`。 [sm90_visitor_tma_warpspecialized.hpp 第 81 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L81)

<a id="args-d6d1b1b5907f16"></a> `TiledCopy`：目标 tensor为 `gC`。 [sm100_epilogue_nosmem.hpp 第 404 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L404)

<a id="args-c2b98e46ded961"></a> `TiledCopy`：目标 tensor为 `gD`。 [sm100_epilogue_nosmem.hpp 第 405 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L405)

<a id="args-3f4be5c1a79c4f"></a> `TiledCopyT2R`：目标 tensor为 `flat_divide(cD_mn, EpilogueTile{})`。 [sm100_epilogue_tma_warpspecialized.hpp 第 1066 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1066)

<a id="args-2dfe5ecf7858db"></a> `TiledCopyT2R`：目标 tensor为 `gD_epi`。 [sm100_epilogue_tma_warpspecialized.hpp 第 1060 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1060)

<a id="args-c2358d04a5522c"></a> `TiledCopyT2R`：目标 tensor为 `sD_epi`。 [sm100_epilogue_tma_warpspecialized.hpp 第 1055 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1055)

<a id="args-526c4e5a12f641"></a> `TiledCopyT2R`：目标 tensor为 `sD_epi(_,_,_0{})`。 [sm100_epilogue_tma_warpspecialized.hpp 第 1027 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1027)

<a id="args-2d3079c0cea26b"></a> `TiledMMA`：目标 tensor为 `cKV`。 [flash_bwd_kernel.h 第 297 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L297)

<a id="args-bc889635f5143c"></a> `TiledMMA`：目标 tensor为 `cQ`。 [flash_bwd_kernel.h 第 296 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L296)

<a id="args-9f24ac19ae5e2d"></a> `TiledMMA`：目标 tensor为 `cdKV`。 [flash_bwd_kernel.h 第 353 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L353)

<a id="args-1ab1a6c51e54eb"></a> `TiledMMA`：目标 tensor为 `cdQ`。 [flash_bwd_kernel.h 第 715 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L715)

<a id="args-e6a2c7ba5d2da3"></a> `TiledMMA`：目标 tensor为 `gdK`。 [flash_bwd_kernel.h 第 346 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L346)

<a id="args-158d3a6a525384"></a> `TiledMMA`：目标 tensor为 `gdQ`。 [flash_bwd_kernel.h 第 208 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L208)

<a id="args-d761226c185fdd"></a> `TiledMMA`：目标 tensor为 `gdQaccum`。 [flash_bwd_kernel.h 第 209 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L209)

<a id="args-ecd1a57c5fdcde"></a> `TiledMMA`：目标 tensor为 `gdV`。 [flash_bwd_kernel.h 第 347 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L347)

<a id="args-0d5e982f90e213"></a> `TiledMMA`：目标 tensor为 `sK`。 [flash_bwd_kernel.h 第 204 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L204)

<a id="args-43e5b8f3b141ba"></a> `TiledMMA`：目标 tensor为 `sP`。 [flash_bwd_kernel.h 第 260 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L260)

<a id="args-22cd75a280bb28"></a> `TiledMMA`：目标 tensor为 `sQ`。 [flash_bwd_kernel.h 第 199 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L199)

<a id="args-cb655c6f48651f"></a> `TiledMMA`：目标 tensor为 `sV`。 [flash_bwd_kernel.h 第 206 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L206)

<a id="args-753850e42ad2a0"></a> `TiledMMA`：目标 tensor为 `sdK`。 [flash_bwd_kernel.h 第 746 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L746)

<a id="args-cd47bf35e02532"></a> `TiledMMA`：目标 tensor为 `sdO`。 [flash_bwd_kernel.h 第 201 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L201)

<a id="args-7b19c1d8d75aa2"></a> `TiledMMA`：目标 tensor为 `sdQ`。 [flash_bwd_kernel.h 第 288 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L288)

<a id="args-b440c0da4ca2c7"></a> `TiledMMA`：目标 tensor为 `sdS`。 [flash_bwd_kernel.h 第 266 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L266)

<a id="args-777d50597bd995"></a> `TiledMMA`：目标 tensor为 `sdV`。 [flash_bwd_kernel.h 第 748 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L748)

<a id="args-ca24fb481aa02e"></a> `TiledMma`：目标 tensor为 `gD_epi`。 [sm90_epilogue_tma_warpspecialized.hpp 第 646 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L646)

<a id="args-68c1fe2b62c106"></a> `TiledMma`：目标 tensor为 `sC_epi`。 [sm90_epilogue_tma_warpspecialized.hpp 第 461 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L461)

<a id="args-9554b1b6a89259"></a> `TiledMma`：目标 tensor为 `sC_imag_epi`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 446 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L446)

<a id="args-9ceb9fb330f31b"></a> `TiledMma`：目标 tensor为 `sC_real_epi`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 445 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L445)

<a id="args-4bf4c8a3dd7b13"></a> `TiledMma`：目标 tensor为 `sD_epi`。 [sm90_epilogue_tma_warpspecialized.hpp 第 611 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L611)

<a id="args-4efc9424a6a7bb"></a> `TmaParams`：目标 tensor为 `gKg`。 [kda_fwd_recomp_w_u_mainloop_sm100.hpp 第 488 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L488)

<a id="args-20f81ac84a2343"></a> `TmaParams`：目标 tensor为 `gO`。 [kda_fwd_intra_mainloop_sm100.hpp 第 848 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L848)

<a id="args-7a79b6949839fc"></a> `TmaParams`：目标 tensor为 `gQg`。 [kda_fwd_recomp_w_u_mainloop_sm100.hpp 第 601 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L601)

<a id="args-f429529cd3d595"></a> `TmaParams`：目标 tensor为 `make_identity_tensor(Shape<Int<TileT>, Int<TileK>>{})`。 [kda_fwd_recomp_w_u_mainloop_sm100.hpp 第 489 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L489)

<a id="args-78434f05662fe8"></a> `TmaParams`：目标 tensor为 `make_identity_tensor(select<0, 1>(TileShapeKK{}))`。 [kda_fwd_intra_mainloop_sm100.hpp 第 841 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L841)

<a id="args-b1eea725134475"></a> `TmaParams`：目标 tensor为 `sP`。 [config.h 第 134 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L134)

<a id="args-a52990697558ab"></a> `VLoader`：目标 tensor为 `sSFVt`。 [load_v.cuh 第 93 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_v.cuh#L93)

<a id="args-564685e4a1a713"></a> `VLoader`：目标 tensor为 `sVt`。 [load_v.cuh 第 89 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_v.cuh#L89)

<a id="args-7551dcca38b820"></a> `VShape`：目标 tensor为 `sA`。 [copy_traits_sm90_tma.hpp 第 1320 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L1320)

<a id="args-83b7e3ab70913a"></a> `ValLayout`：目标 tensor为 `gD`。 [mixed_dtype_utils.hpp 第 460 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L460)

<a id="args-c12dfa1492b0f4"></a> `alignas`：目标 tensor为 `gY`。 [util_kernels.cuh 第 613 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/util_kernels.cuh#L613)

<a id="args-65a9c27f53f110"></a> `alignas`：目标 tensor为 `sY(_, _, iwarpgroup)`。 [util_kernels.cuh 第 603 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/util_kernels.cuh#L603)

<a id="args-f2287eefe4b033"></a> `has_decay`：目标 tensor为 `cB`。 [kernel_checkpointing_ssu_common.cuh 第 1660 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1660)

<a id="args-1d7d8eef9bed67"></a> `has_decay`：目标 tensor为 `cX`。 [kernel_checkpointing_ssu_common.cuh 第 1592 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1592)

<a id="args-caccba0f69a41e"></a> `has_decay`：目标 tensor为 `gB`。 [kernel_checkpointing_ssu_common.cuh 第 1644 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1644)

<a id="args-9f8c084d9e76eb"></a> `has_decay`：目标 tensor为 `gState`。 [kernel_checkpointing_ssu_common.cuh 第 1543 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1543)

<a id="args-55cf2a39ba84fa"></a> `has_decay`：目标 tensor为 `gX`。 [kernel_checkpointing_ssu_common.cuh 第 1587 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1587)

<a id="args-26dc7d388cb3e9"></a> `if (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`：目标 tensor为 `tma_gO(_, _, epi_chunk_idx)`。 [phase1.cuh 第 340 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/phase1.cuh#L340)

<a id="args-fc7f15ebb02d86"></a> `if (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`：目标 tensor为 `tma_gO(_, _, k)`。 [phase1.cuh 第 371 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/phase1.cuh#L371)

<a id="args-90296d66388793"></a> `if (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`：目标 tensor为 `tma_gO(_, _, k2)`。 [phase1.cuh 第 379 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/phase1.cuh#L379)

<a id="args-ed12a84f0e6750"></a> `ifndef FLASHINFER_ATTENTION_HOPPER_EPILOGUE_CUH_`：目标 tensor为 `cO`。 [epilogue.cuh 第 36 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L36)

<a id="args-e30f4ecb1ae61c"></a> `ifndef FLASHINFER_ATTENTION_HOPPER_EPILOGUE_CUH_`：目标 tensor为 `gO`。 [epilogue.cuh 第 34 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L34)

<a id="args-5c0eeaa0ee00f2"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sK`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh 第 109 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L109)

<a id="args-0f7a7dbd6f0343"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sP(_, _, kIWarpgroup)`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh 第 251 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L251)

<a id="args-26269e0b5cd80d"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sQ`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh 第 108 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L108)

<a id="args-72ae7a53511e3a"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sVTma`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh 第 110 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L110)

<a id="args-55771f2412fbb3"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QKPERTOKEN_PERHEAD_VPERHEAD_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sVTma(_, _, 0)`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh 第 256 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L256)

<a id="args-632d1e15f7d753"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sK`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh 第 100 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L100)

<a id="args-6952e24c7b05fc"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sP(_, _, kIWarpgroup)`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh 第 240 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L240)

<a id="args-e8d579d6ab8708"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sQ`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh 第 99 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L99)

<a id="args-70b4fbd410e3a8"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sVTma`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh 第 101 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L101)

<a id="args-543332fdb54c6f"></a> `ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PERHEAD_KVPERTENSOR_DIM128_DYNAMIC_SPLITK_KERNELS_CUH_`：目标 tensor为 `sVTma(_, _, 0)`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh 第 245 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L245)

[返回partition_D 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
