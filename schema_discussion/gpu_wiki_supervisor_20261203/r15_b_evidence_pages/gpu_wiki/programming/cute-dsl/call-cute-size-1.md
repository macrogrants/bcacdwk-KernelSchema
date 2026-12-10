# cute.size · 调用时的参数与作用域（1）

读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-79d7a2cb93bb13"></a> `AlphaProcessor.run`：`vecs.shape[0]`。 [alpha.py 第 24 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/alpha.py#L24)

<a id="args-df617f5f5b9aa2"></a> `AttentionMask.apply_mask`：`acc_S_mn.shape[0]`。 [mask.py 第 295 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L295)

<a id="args-64df60c31af4c6"></a> `AttentionMask.apply_mask`：`tScS_mn.shape[0]`。 [mask.py 第 218 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L218)

<a id="args-7e6a492a436db7"></a> `AttentionMask.apply_mask`：`tScS_mn.shape[1]`。 [mask.py 第 216 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L216)

<a id="args-c781f57870cb81"></a> `AttentionMask.apply_mask_mod_sm100_scalar`：`tScS_t2r.shape`。 [mask.py 第 453 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L453)

<a id="args-990e83e59e3671"></a> `AttentionMask.apply_mask_mod_sm100_vector`：`tScS_t2r.shape`。 [mask.py 第 524 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L524)

<a id="args-950dcd0fef70ac"></a> `AttentionMask.apply_mask_sm100`：`rBitmask.shape[0]`。 [mask.py 第 650 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L650)

<a id="args-61b8649241ddf4"></a> `AttentionMask.apply_mask_sm100`：`tScS_t2r.shape`。 [mask.py 第 662 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L662)

<a id="args-2e4575333eef79"></a> `AttentionMask.apply_mask_sm100_transposed`：`acc_S.shape`。 [mask.py 第 826 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L826)

<a id="args-362a72c370f8d2"></a> `AttentionMask.apply_mask_sm100_transposed`：`tScS_t2r`，`mode=[0]`。 [mask.py 第 914 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L914)

<a id="args-0d1dd4775f45da"></a> `AttentionMask.apply_mask_sm100_transposed`：`tScS_t2r.shape`。 [mask.py 第 830 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L830)

<a id="args-72280a6d83fbc5"></a> `AttentionMask.apply_mask_sm100_transposed.mask_gen_fn`：`tScS_t2r`，`mode=[0]`。 [mask.py 第 943 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L943)

<a id="args-06005d78a8136e"></a> `BlackwellDenseGemmBf16Fp4Kernel._compute_stages`：`a_shape`。 [dense_gemm_bf16_fp4_blackwell.py 第 1109 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1109)

<a id="args-10de346dc0cf2e"></a> `BlackwellDenseGemmBf16Fp4Kernel._compute_stages`：`epi_tile`。 [dense_gemm_bf16_fp4_blackwell.py 第 1105 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1105)

<a id="args-709c380ce98d7c"></a> `BlackwellDenseGemmBf16Fp4Kernel._cvt_a_bf16_to_fp16_one_k_block`：`bf_u32`。 [dense_gemm_bf16_fp4_blackwell.py 第 1292 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1292)

<a id="args-cd61b4b16aa5e0"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`gA_mkl`，`mode=[3]`。 [dense_gemm_bf16_fp4_blackwell.py 第 647 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L647)

<a id="args-03c18b7393acda"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`mC_mnl`，`mode=[0]`。 [dense_gemm_bf16_fp4_blackwell.py 第 969 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L969)

<a id="args-40fcfe3daa9f58"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tCrA`，`mode=[2]`。 [dense_gemm_bf16_fp4_blackwell.py 第 665 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L665)

<a id="args-12ba7cc5ff4aad"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tRS_rAcc`，`mode=[1]`。 [dense_gemm_bf16_fp4_blackwell.py 第 954 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L954)

<a id="args-afb078d32b4cbb"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tRS_rAcc`，`mode=[2]`。 [dense_gemm_bf16_fp4_blackwell.py 第 955 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L955)

<a id="args-959734546caeae"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tRS_rD_slice`。 [dense_gemm_bf16_fp4_blackwell.py 第 994 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L994)

<a id="args-dd9b731cae68ef"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tRS_sD`，`mode=[3]`。 [dense_gemm_bf16_fp4_blackwell.py 第 1010 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1010)

<a id="args-f065a246f56d35"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tcgc_for_tma_partition`，`mode=[1, 0]`。 [dense_gemm_bf16_fp4_blackwell.py 第 947 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L947)

<a id="args-d43a0563b0cef2"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tcgc_for_tma_partition`，`mode=[1, 1]`。 [dense_gemm_bf16_fp4_blackwell.py 第 948 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L948)

<a id="args-8b0efb90e68322"></a> `BlackwellDenseGemmBf16Fp4Kernel.wrapper`：`mA`，`mode=[0]`。 [dense_gemm_bf16_fp4_blackwell.py 第 1432 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1432)

<a id="args-36e14dcfc41c74"></a> `BlackwellDenseGemmBf16Fp4Kernel.wrapper`：`mA`，`mode=[1]`。 [dense_gemm_bf16_fp4_blackwell.py 第 1433 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1433)

<a id="args-ad5512e0b23354"></a> `BlackwellDenseGemmBf16Fp4Kernel.wrapper`：`mC`，`mode=[1]`。 [dense_gemm_bf16_fp4_blackwell.py 第 1434 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1434)

<a id="args-996d85c4f4cf71"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`B`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 720 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L720)

<a id="args-01f9cb6cbb7041"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`H_K`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 721 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L721)

<a id="args-165d789c504ee9"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`KQ_tiled_mma.thr_id.shape`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 424 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L424)

<a id="args-0e30d8a4020033"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`a_smem_shape[0][0]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 476 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L476)

<a id="args-65be1ad4b6c02b"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`a_smem_shape[0][1]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 477 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L477)

<a id="args-f11e82bbbdf0ec"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel._compute_bwd_grid`：`H_K`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3176 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3176)

<a id="args-84431c5a352257"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel._compute_sum_OdO_grid`：`problem_shape[0]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3162 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3162)

<a id="args-b8ec494c777f0d"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel._compute_sum_OdO_grid`：`problem_shape[3][0]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3163 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3163)

<a id="args-2523add059b7dd"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel._compute_sum_OdO_grid`：`problem_shape[3][1]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3164 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3164)

<a id="args-d6155795d96c13"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.compute`：`tTR_rST`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2592 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2592)

<a id="args-a09dcd3c19e525"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.compute`：`tTR_rdPT`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2670 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2670)

<a id="args-b456feaffe514e"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`KQ_tiled_mma.thr_id.shape`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 846 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L846)

<a id="args-d3926b433a2371"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`self.cluster_shape_mnk`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1051 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1051)

<a id="args-3d32656591ee99"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`tTR_cdK_local`，`mode=[2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3077 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3077)

<a id="args-ccda62e7844595"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`tTR_cdK_local[None, 0, _i]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3078 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3078)

<a id="args-8b5b903559c623"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`tTR_cdV_local`，`mode=[2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3031 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3031)

<a id="args-24aa789b8f1f20"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`tTR_cdV_local[None, 0, _i]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3032 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3032)

<a id="args-b1ee6e38d97103"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`tTR_rdK`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3070 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3070)

<a id="args-26b52909fdbd5d"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue_clear`：`tRG_gdK.shape[1]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2855 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2855)

<a id="args-41dd920641c6ad"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue_clear`：`tRG_gdV.shape[1]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2859 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2859)

<a id="args-a5c1c28d58d44b"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue_clear`：`tRG_gdV[None, 0, None]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2851 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2851)

<a id="args-f37a0182363f41"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue_clear`：`zero_frg`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2852 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2852)

<a id="args-8cbbdacd6e21c7"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.get_workspace_tensor`：`problem_shape[3][0]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3119 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3119)

<a id="args-2e3a465da7eaf1"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`KQ_tiled_mma.thr_id.shape`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1811 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1811)

<a id="args-611291077c9eea"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`cta_layout_vmnk`，`mode=[1]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1872 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1872)

<a id="args-e6c37603fafea4"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`cta_layout_vmnk`，`mode=[2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1865 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1865)

<a id="args-5e2925a4ae1a94"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.mma_2cta`：`tSTrQ`，`mode=[2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2139 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2139)

<a id="args-85b7152bcab5bb"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.mma_2cta`：`tdKrdST`，`mode=[2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2218 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2218)

<a id="args-96cddc41f999d9"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.mma_2cta`：`tdPTrV`，`mode=[2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2160 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2160)

<a id="args-cc8b250f1f4296"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.mma_2cta`：`tdVrP`，`mode=[2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2179 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2179)

<a id="args-80574ccfffe996"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.store`：`coord`，`mode=[2]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2788 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2788)

<a id="args-eb605108ac7c22"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`qk_tiled_mma.thr_id.shape`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 472 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L472)

<a id="args-4156ff34f9cfea"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`tTMEM_LOADrS`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2110 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2110)

<a id="args-afb92efa970f9e"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`tTMEM_LOADrdP`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2141 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2141)

<a id="args-0af1c565f1a321"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：`tTMEM_LOADcdQ_i_local`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2251 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2251)

<a id="args-177f4ab15b8611"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：`tTMEM_LOADtdQ`，`mode=[1]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2243 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2243)

<a id="args-963ae8be652f92"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue_write_zero`：`gdQ_staged.shape[1]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2302 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2302)

<a id="args-ac21755cc6ce2f"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue_write_zero`：`tdQgdQ.shape[1]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2315 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2315)

[返回cute.size 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
