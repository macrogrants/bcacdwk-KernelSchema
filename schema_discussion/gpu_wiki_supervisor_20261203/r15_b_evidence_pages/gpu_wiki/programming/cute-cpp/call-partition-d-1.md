# partition_D · 调用时的参数与作用域（1）

以同一 Copy 的目标 TV 布局取得目标分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a6190deac87543"></a> 目标 tensor为 `cD`。 [utils.cuh 第 360 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L360)

<a id="args-c73aff3fc2f492"></a> 目标 tensor为 `cO`。 [flash_fwd_kernel.h 第 112 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L112)

<a id="args-abc0db5575c9d2"></a> 目标 tensor为 `cdKV`。 [flash_bwd_preprocess_kernel.h 第 370 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L370)

<a id="args-ec80560941d071"></a> 目标 tensor为 `cdQ`。 [flash_bwd_preprocess_kernel.h 第 260 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L260)

<a id="args-fe630e7c89180e"></a> 目标 tensor为 `dst`。 [helpers.cuh 第 67 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm90/helpers.cuh#L67)

<a id="args-045e3c778c0654"></a> 目标 tensor为 `gCT`。 [group_gemm_fp8.cu 第 126 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L126)

<a id="args-e146bfc6fcf54a"></a> 目标 tensor为 `gD`。 [hgemm_mma_stage_tn_cute.cu 第 181 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L181)

<a id="args-6cfde086750a19"></a> 目标 tensor为 `gD_epi(_, _, epi_m, epi_n)`。 [utils.cuh 第 466 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L466)

<a id="args-79f8b1da8ec995"></a> 目标 tensor为 `gO`。 [flash_fwd_kernel.h 第 106 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L106)

<a id="args-dd5a5fa0208e5f"></a> 目标 tensor为 `gOaccum`。 [flash_fwd_kernel.h 第 554 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L554)

<a id="args-1dde4af971c409"></a> 目标 tensor为 `gYY`。 [gemm_bf16xfp32.cu 第 359 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L359)

<a id="args-f5272d0afd2d84"></a> 目标 tensor为 `gdK`。 [flash_bwd_preprocess_kernel.h 第 333 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L333)

<a id="args-91e28c7e1e52b7"></a> 目标 tensor为 `gdKaccum`。 [flash_bwd_preprocess_kernel.h 第 172 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L172)

<a id="args-547be850313dca"></a> 目标 tensor为 `gdQ`。 [flash_bwd_preprocess_kernel.h 第 235 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L235)

<a id="args-a4243b3e663f86"></a> 目标 tensor为 `gdQaccum`。 [flash_bwd_preprocess_kernel.h 第 109 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L109)

<a id="args-83d8be829acbed"></a> 目标 tensor为 `gdV`。 [flash_bwd_preprocess_kernel.h 第 335 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L335)

<a id="args-79a5ec4b35547a"></a> 目标 tensor为 `gdVaccum`。 [flash_bwd_preprocess_kernel.h 第 173 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L173)

<a id="args-2daa58e53cd0fa"></a> 目标 tensor为 `my_tma_gO`。 [splitkv_mla.cuh 第 655 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L655)

<a id="args-91334d697413e2"></a> 目标 tensor为 `sA`。 [test_tma.cu 第 66 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/test_tma.cu#L66)

<a id="args-c11ef6af5a299d"></a> 目标 tensor为 `sB`。 [group_gemm_fp8.cu 第 120 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L120)

<a id="args-e694be156afc4c"></a> 目标 tensor为 `sC`。 [hgemm_mma_stage_tn_cute.cu 第 176 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L176)

<a id="args-84a0d11d3088e0"></a> 目标 tensor为 `sCT`。 [group_gemm_fp8.cu 第 211 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L211)

<a id="args-7260a0296bb651"></a> 目标 tensor为 `sD`。 [utils.cuh 第 331 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L331)

<a id="args-dc69fd51f36e81"></a> 目标 tensor为 `sD_epi`。 [utils.cuh 第 399 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L399)

<a id="args-755e52b236bee0"></a> 目标 tensor为 `sK`。 [flash_fwd_kernel.h 第 175 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L175)

<a id="args-d64cc02e83b2b7"></a> 目标 tensor为 `sKV`。 [splitkv_mla.cuh 第 46 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L46)

<a id="args-12c91c73c87c72"></a> 目标 tensor为 `sMyOutputBuf`。 [splitkv_mla.cuh 第 642 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L642)

<a id="args-86e7472f4899cd"></a> 目标 tensor为 `sO`。 [flash_fwd_kernel.h 第 442 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L442)

<a id="args-7946cd76a8b85f"></a> 目标 tensor为 `sOaccum`。 [flash_fwd_kernel.h 第 1011 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1011)

<a id="args-1611b10d2f1895"></a> 目标 tensor为 `sP`。 [splitkv_mla.cuh 第 495 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L495)

<a id="args-f26de1e8453d2e"></a> 目标 tensor为 `sQ`。 [splitkv_mla.cuh 第 706 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L706)

<a id="args-7f739c2b5fd848"></a> 目标 tensor为 `sV`。 [flash_fwd_kernel.h 第 177 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L177)

<a id="args-b378a8236e6796"></a> 目标 tensor为 `sW`。 [gemm_bf16xfp32.cu 第 135 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L135)

<a id="args-61364e45270b58"></a> 目标 tensor为 `sX`。 [gemm_bf16xfp32.cu 第 132 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L132)

<a id="args-9f14f2d5d6ea54"></a> 目标 tensor为 `sY`。 [gemm_bf16xfp32.cu 第 333 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L333)

<a id="args-ce007e870e4fc2"></a> 目标 tensor为 `sdK`。 [flash_bwd_preprocess_kernel.h 第 329 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L329)

<a id="args-137e1fbcc3636c"></a> 目标 tensor为 `sdQ`。 [flash_bwd_preprocess_kernel.h 第 232 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L232)

<a id="args-ea0bf08acaaeb8"></a> 目标 tensor为 `sdV`。 [flash_bwd_preprocess_kernel.h 第 330 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L330)

<a id="args-8bb4504c889e78"></a> 目标 tensor为 `t_g_out`。 [movm.cu 第 76 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/turing/movm.cu#L76)

<a id="args-ed51047df0a3a8"></a> 目标 tensor为 `t_smem`。 [stsm.cu 第 91 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L91)

<a id="args-13e3d224b9ff0d"></a> 目标 tensor为 `tile_D`。 [tiled_copy.cu 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy.cu#L111)

<a id="args-b09ebd82a9b11a"></a> `AccEngine`：目标 tensor为 `cCD`。 [sm100_epilogue_nosmem.hpp 第 268 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L268)

<a id="args-950acdf4e14734"></a> `AccEngine`：目标 tensor为 `cD`。 [sm100_epilogue_array_planar_complex_nosmem.hpp 第 229 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_nosmem.hpp#L229)

<a id="args-b4101c3f39cb63"></a> `AccEngine`：目标 tensor为 `cD_epi`。 [sm100_epilogue_nosmem.hpp 第 627 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L627)

<a id="args-089ddc19d05031"></a> `AccEngine`：目标 tensor为 `gC`。 [sm100_epilogue_nosmem.hpp 第 260 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L260)

<a id="args-829f49ca5c73ba"></a> `AccEngine`：目标 tensor为 `gC_imag`。 [sm100_epilogue_array_planar_complex_nosmem.hpp 第 216 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_nosmem.hpp#L216)

<a id="args-2230a81704577d"></a> `AccEngine`：目标 tensor为 `gC_real`。 [sm100_epilogue_array_planar_complex_nosmem.hpp 第 215 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_nosmem.hpp#L215)

<a id="args-e6da0c5026c2ed"></a> `AccEngine`：目标 tensor为 `gD`。 [sm100_epilogue_nosmem.hpp 第 261 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L261)

<a id="args-a332edc8a1169c"></a> `AccEngine`：目标 tensor为 `gD_imag`。 [sm100_epilogue_array_planar_complex_nosmem.hpp 第 219 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_nosmem.hpp#L219)

<a id="args-679a41603bb27c"></a> `AccEngine`：目标 tensor为 `gD_real`。 [sm100_epilogue_array_planar_complex_nosmem.hpp 第 218 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_nosmem.hpp#L218)

<a id="args-c446bd519fc6a9"></a> `AccLayout`：目标 tensor为 `flat_divide(cD, EpilogueTile{})`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 660 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L660)

<a id="args-077195554ca4ee"></a> `AccLayout`：目标 tensor为 `flat_divide(cD_mn, EpilogueTile{})`。 [sm100_epilogue_tma_warpspecialized.hpp 第 696 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L696)

<a id="args-118162e28ea214"></a> `AccLayout`：目标 tensor为 `gD_epi`。 [sm100_epilogue_tma_warpspecialized.hpp 第 690 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L690)

<a id="args-4afc064b906b2c"></a> `AccLayout`：目标 tensor为 `gD_imag_epi`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 647 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L647)

<a id="args-8dfc41b4a9f74b"></a> `AccLayout`：目标 tensor为 `gD_real_epi`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 645 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L645)

<a id="args-2a11d1986bf80a"></a> `AccLayout`：目标 tensor为 `sD_epi`。 [sm100_epilogue_tma_warpspecialized.hpp 第 674 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L674)

<a id="args-ad70824dd93182"></a> `AccLayout`：目标 tensor为 `sD_epi(_,_,_0{})`。 [sm100_epilogue_tma_warpspecialized.hpp 第 635 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L635)

<a id="args-d2a1816ade5d2d"></a> `AccLayout`：目标 tensor为 `sD_imag_epi`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 640 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L640)

<a id="args-a28dc250325fbe"></a> `AccLayout`：目标 tensor为 `sD_imag_epi(_,_,_0{})`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 604 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L604)

<a id="args-686168ce669f75"></a> `AccLayout`：目标 tensor为 `sD_real_epi`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 639 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L639)

<a id="args-ad81dfe1f48c70"></a> `AccLayout`：目标 tensor为 `sD_real_epi(_,_,_0{})`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 602 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L602)

<a id="args-46b5b03d50030f"></a> `AdaBlockwiseGemmKernel`：目标 tensor为 `cO`。 [sm89_fp8_gemm_1d1d.cuh 第 161 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L161)

<a id="args-0958c9122c9089"></a> `AdaBlockwiseGemmKernel`：目标 tensor为 `gO`。 [sm89_fp8_gemm_1d1d.cuh 第 160 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L160)

<a id="args-17087a42d47a83"></a> `AdaBlockwiseGemmKernel`：目标 tensor为 `sA`。 [sm89_fp8_gemm_1d1d.cuh 第 215 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L215)

<a id="args-cb4251550edc6f"></a> `AdaBlockwiseGemmKernel`：目标 tensor为 `sB`。 [sm89_fp8_gemm_1d1d.cuh 第 217 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L217)

[返回partition_D 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
