# partition_S · 调用时的参数与作用域（1）

以 Copy 的线程/值布局取得源端分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-1a10ecb52d7330"></a> 源 tensor为 `cKV`。 [flash_fwd_kernel.h 第 233 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L233)

<a id="args-dce1e576e50baf"></a> 源 tensor为 `cOaccum`。 [flash_fwd_kernel.h 第 1238 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1238)

<a id="args-d1262bfc895b43"></a> 源 tensor为 `cQ`。 [flash_fwd_kernel.h 第 232 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L232)

<a id="args-07508f7c9e204e"></a> 源 tensor为 `cdO`。 [flash_bwd_preprocess_kernel.h 第 112 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L112)

<a id="args-b8a875fa53a37e"></a> 源 tensor为 `gA`。 [test_tma.cu 第 65 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/test_tma.cu#L65)

<a id="args-c7320f65103634"></a> 源 tensor为 `gABPre`。 [hgemv_cute.cu 第 77 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L77)

<a id="args-79b924a2f886b3"></a> 源 tensor为 `gB`。 [group_gemm_fp8.cu 第 119 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L119)

<a id="args-dec50c0cfec376"></a> 源 tensor为 `gCos`。 [flash_fwd_kernel.h 第 701 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L701)

<a id="args-51846f470f5709"></a> 源 tensor为 `gCosCont`。 [flash_fwd_kernel.h 第 703 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L703)

<a id="args-25325c79ea1520"></a> 源 tensor为 `gK`。 [flash_fwd_kernel.h 第 174 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L174)

<a id="args-cef533311d6d25"></a> 源 tensor为 `gKV`。 [splitkv_mla.cuh 第 45 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L45)

<a id="args-eb814c4c51514c"></a> 源 tensor为 `gKnew`。 [flash_fwd_kernel.h 第 727 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L727)

<a id="args-efda5197eae0aa"></a> 源 tensor为 `gO`。 [flash_bwd_preprocess_kernel.h 第 108 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L108)

<a id="args-320dbb64acb095"></a> 源 tensor为 `gOaccum`。 [flash_fwd_kernel.h 第 1230 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1230)

<a id="args-be550f8d2c03fc"></a> 源 tensor为 `gQ`。 [flash_fwd_kernel.h 第 172 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L172)

<a id="args-89812560a2e690"></a> 源 tensor为 `gSFA`。 [utils.cuh 第 260 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L260)

<a id="args-e486eb3c341cbc"></a> 源 tensor为 `gSFB`。 [utils.cuh 第 261 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L261)

<a id="args-cc267fb07ddc7c"></a> 源 tensor为 `gSin`。 [flash_fwd_kernel.h 第 702 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L702)

<a id="args-bbe8bb683fbaf9"></a> 源 tensor为 `gSinCont`。 [flash_fwd_kernel.h 第 704 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L704)

<a id="args-adad68f8def11b"></a> 源 tensor为 `gV`。 [flash_fwd_kernel.h 第 176 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L176)

<a id="args-8bdc869c0e8379"></a> 源 tensor为 `gVnew`。 [flash_fwd_kernel.h 第 728 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L728)

<a id="args-d8387a5006478b"></a> 源 tensor为 `gWH`。 [gemm_bf16xfp32.cu 第 134 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L134)

<a id="args-7e7c183d7fe93c"></a> 源 tensor为 `gWL`。 [gemm_bf16xfp32.cu 第 137 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L137)

<a id="args-90ba7358ea58a1"></a> 源 tensor为 `gX`。 [gemm_bf16xfp32.cu 第 131 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L131)

<a id="args-2b12bf2fa17e57"></a> 源 tensor为 `gdKaccum`。 [flash_bwd_preprocess_kernel.h 第 336 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L336)

<a id="args-d7e99a20ba1326"></a> 源 tensor为 `gdO`。 [flash_bwd_preprocess_kernel.h 第 107 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L107)

<a id="args-a60cec42be4e2f"></a> 源 tensor为 `gdQaccum`。 [flash_bwd_preprocess_kernel.h 第 236 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L236)

<a id="args-d24216f4e68aa2"></a> 源 tensor为 `gdVaccum`。 [flash_bwd_preprocess_kernel.h 第 337 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L337)

<a id="args-e89724eaebe515"></a> 源 tensor为 `make_identity_tensor(make_shape(Int<kTileM>{}, Int<kTileK>{}))`。 [group_gemm_fp8.cu 第 137 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L137)

<a id="args-7630c1d1e51dac"></a> 源 tensor为 `make_identity_tensor(make_shape(Int<kTileN>{}, Int<kTileM>{}))`。 [group_gemm_fp8.cu 第 139 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L139)

<a id="args-0a4aae0323aa0e"></a> 源 tensor为 `my_tma_gQ`。 [splitkv_mla.cuh 第 705 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L705)

<a id="args-9e8a24459aecc0"></a> 源 tensor为 `sA`。 [hgemm_mma_stage_tn_cute.cu 第 90 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L90)

<a id="args-224470f73d9226"></a> 源 tensor为 `sB`。 [hgemm_mma_stage_tn_cute.cu 第 95 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L95)

<a id="args-1c7b430443dd97"></a> 源 tensor为 `sC`。 [hgemm_mma_stage_tn_cute.cu 第 180 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L180)

<a id="args-f8c94cfd48c88b"></a> 源 tensor为 `sCT`。 [group_gemm_fp8.cu 第 125 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L125)

<a id="args-775ad5f84ac239"></a> 源 tensor为 `sD`。 [utils.cuh 第 337 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L337)

<a id="args-d41d6cb9c3573a"></a> 源 tensor为 `sD_epi`。 [utils.cuh 第 404 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L404)

<a id="args-973d7cc48a6da6"></a> 源 tensor为 `sD_stage`。 [utils.cuh 第 465 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L465)

<a id="args-bcc473f7ec99c5"></a> 源 tensor为 `sK`。 [flash_fwd_kernel.h 第 201 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L201)

<a id="args-418fbcdbd83db5"></a> 源 tensor为 `sO`。 [flash_fwd_kernel.h 第 459 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L459)

<a id="args-b8c6aa0543f78a"></a> 源 tensor为 `sOaccum`。 [flash_fwd_kernel.h 第 1036 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1036)

<a id="args-da0323b96ce109"></a> 源 tensor为 `sOutputBuf`。 [splitkv_mla.cuh 第 654 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L654)

<a id="args-dc1b7d7693b730"></a> 源 tensor为 `sP`。 [splitkv_mla.cuh 第 516 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L516)

<a id="args-ad101fb55ed751"></a> 源 tensor为 `sQ`。 [flash_fwd_kernel.h 第 196 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L196)

<a id="args-72c10f56b33df1"></a> 源 tensor为 `sVt`。 [flash_fwd_kernel.h 第 205 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L205)

<a id="args-d2329ee8545a4e"></a> 源 tensor为 `sY`。 [gemm_bf16xfp32.cu 第 358 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L358)

<a id="args-1c58af665b2e47"></a> 源 tensor为 `sdK`。 [flash_bwd_preprocess_kernel.h 第 332 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L332)

<a id="args-7395041e752da5"></a> 源 tensor为 `sdQ`。 [flash_bwd_preprocess_kernel.h 第 234 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L234)

<a id="args-210ec7b976dc89"></a> 源 tensor为 `sdV`。 [flash_bwd_preprocess_kernel.h 第 334 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L334)

<a id="args-94d5e270eed22b"></a> 源 tensor为 `src`。 [helpers.cuh 第 66 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm90/helpers.cuh#L66)

<a id="args-b8487a0ed4cb53"></a> 源 tensor为 `t_g_in`。 [movm.cu 第 75 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/turing/movm.cu#L75)

<a id="args-c8b0a3c9a6aa14"></a> 源 tensor为 `t_smem`。 [ldsm.cu 第 102 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L102)

<a id="args-834b2640443759"></a> 源 tensor为 `tile_P`。 [tiled_copy_if.cu 第 117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy_if.cu#L117)

<a id="args-03e962a0605088"></a> 源 tensor为 `tile_S`。 [tiled_copy.cu 第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy.cu#L110)

<a id="args-0ba234d845cd33"></a> `AccEngine`：源 tensor为 `tAcc`。 [sm100_epilogue_nosmem.hpp 第 328 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L328)

<a id="args-408db139e6ca93"></a> `AccEngine`：源 tensor为 `tAccImag`。 [sm100_epilogue_nosmem.hpp 第 311 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L311)

<a id="args-a1ffa009fc819d"></a> `AccEngine`：源 tensor为 `tAccReal`。 [sm100_epilogue_nosmem.hpp 第 310 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L310)

<a id="args-592a8b313587ce"></a> `AccEngine`：源 tensor为 `tAcc_epi`。 [sm100_epilogue_nosmem.hpp 第 620 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L620)

<a id="args-b1489177d80ce3"></a> `AccEngine`：源 tensor为 `tAcc_imag`。 [sm100_epilogue_array_planar_complex_nosmem.hpp 第 237 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_nosmem.hpp#L237)

<a id="args-f0d49c3ce8fdb3"></a> `AccEngine`：源 tensor为 `tAcc_real`。 [sm100_epilogue_array_planar_complex_nosmem.hpp 第 236 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_nosmem.hpp#L236)

<a id="args-2ab61f4369b2c0"></a> `AccLayout`：源 tensor为 `sC_epi`。 [sm100_epilogue_tma_warpspecialized.hpp 第 653 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L653)

<a id="args-a925ea7560a1fd"></a> `AccLayout`：源 tensor为 `sC_imag_epi`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 621 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L621)

<a id="args-456e4551b61132"></a> `AccLayout`：源 tensor为 `sC_real_epi`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 620 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L620)

<a id="args-efa42b685444e6"></a> `AccLayout`：源 tensor为 `sD_epi`。 [sm100_epilogue_tma_warpspecialized.hpp 第 689 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L689)

<a id="args-53baa8240bf2ec"></a> `AccLayout`：源 tensor为 `sD_imag_epi`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 646 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L646)

[返回partition_S 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
