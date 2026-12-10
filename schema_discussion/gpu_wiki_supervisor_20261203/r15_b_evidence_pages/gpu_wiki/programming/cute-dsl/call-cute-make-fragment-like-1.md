# cute.make_fragment_like · 调用时的参数与作用域（1）

按参照 tensor 的逻辑布局创建 fragment。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-1c1e8707ff366b"></a> `AddRMSNormFP4QuantKernel.kernel`：`tRgO`。 [add_rmsnorm_fp4quant.py 第 496 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L496)

<a id="args-7036e6b31136de"></a> `AddRMSNormFP4QuantKernel.kernel`：`tRgR`。 [add_rmsnorm_fp4quant.py 第 495 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L495)

<a id="args-a7dba3b2d8bab7"></a> `AddRMSNormFP4QuantKernel.kernel`：`tXgX`。 [add_rmsnorm_fp4quant.py 第 494 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L494)

<a id="args-727a66556582e5"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tCrA`，`BFloat16`。 [dense_gemm_bf16_fp4_blackwell.py 第 684 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L684)

<a id="args-c54e8554147dcb"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._tmem_load_partition`：`tTR_gO`，`self.acc_dtype`。 [mla_decode_fp16.py 第 3003 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3003)

<a id="args-85a6367a255aa8"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.epilogue`：`tTR_gO`，`self.o_dtype`。 [mla_decode_fp16.py 第 3190 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3190)

<a id="args-5fff9df28a8559"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.exchange_p_cor_metadata`：`cCor_for_copy[None, None, None, 0]`，`self.acc_dtype`。 [mla_decode_fp16.py 第 2573 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2573)

<a id="args-c9774849d7be1e"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.get_correction_factor`：`cCor_for_copy[None, None, None, 0]`，`self.acc_dtype`。 [mla_decode_fp16.py 第 3048 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3048)

<a id="args-885bd7d969adc5"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`tTR_tS`，`self.acc_dtype`。 [mla_decode_fp16.py 第 2680 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2680)

<a id="args-15e299200f6571"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`tTR_tS`，`self.q_dtype`。 [mla_decode_fp16.py 第 2805 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2805)

<a id="args-1e6dddea8ab33f"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`tTR_tS_red`，`self.acc_dtype`。 [mla_decode_fp16.py 第 2731 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2731)

<a id="args-7ea68c5d511993"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._tmem_load_partition`：`tTR_gO`，`self.acc_dtype`。 [mla_decode_fp8.py 第 3429 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3429)

<a id="args-de3d05074b5589"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.epilogue`：`tTR_gO`，`self.o_dtype`。 [mla_decode_fp8.py 第 3616 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3616)

<a id="args-9fa8d5aac8d31e"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.exchange_p_cor_metadata`：`cCor_for_copy[None, None, None, 0]`，`self.acc_dtype`。 [mla_decode_fp8.py 第 2747 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2747)

<a id="args-be1d0e01558b4c"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.get_correction_factor`：`cCor_for_copy[None, None, None, 0]`，`self.acc_dtype`。 [mla_decode_fp8.py 第 3474 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3474)

<a id="args-ccb162f670792f"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.init_p_cor_metadata`：`init_cCor_part[None, None, None, 0]`，`self.acc_dtype`。 [mla_decode_fp8.py 第 2817 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2817)

<a id="args-ada3fc53be1c39"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_other_group_metadata`：`cCor_part[None, None, None, 0]`，`self.acc_dtype`。 [mla_decode_fp8.py 第 2884 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2884)

<a id="args-17a514c438afda"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`tTR_tS`，`self.acc_dtype`。 [mla_decode_fp8.py 第 3028 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3028)

<a id="args-ecc390abf14000"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`tTR_tS`，`self.q_dtype`。 [mla_decode_fp8.py 第 3206 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3206)

<a id="args-bc3619d3b9b747"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`tTR_tS_red`，`self.acc_dtype`。 [mla_decode_fp8.py 第 3082 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3082)

<a id="args-2176746bdd6f55"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.store_p_cor_row_sum`：`cCor_for_copy[None, None, None, 0]`，`self.acc_dtype`。 [mla_decode_fp8.py 第 2926 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2926)

<a id="args-2a0dadac9c5fe2"></a> `CPDeltaRuleMNPrecomputeSm90.store_acc_to_smem`：`tCrC`，`self.dtype`。 [delta_rule_cp_sm90.py 第 655 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L655)

<a id="args-f7fcf8b51b082a"></a> `CPDeltaRulePrefillSm90.cp_qk_and_t_epi`：`tKKsKK`，`self.dtype`。 [delta_rule_cp_sm90.py 第 2517 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2517)

<a id="args-136e14bdb7a91c"></a> `CPDeltaRuleTPrecomputeSm90.store_ikk_to_smem`：`tKKrKK_cv`，`self.inverse_dtype`。 [delta_rule_cp_sm90.py 第 135 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L135)

<a id="args-97a06742a9286d"></a> `ChunkDeltaRuleFwdH.kernel`：`tOsVnew`，`self.io_dtype`。 [chunk_delta_h_sm100.py 第 1595 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1595)

<a id="args-2f58dce7775b82"></a> `ChunkGlaFwdO.kernel`：`tOsO`，`self.io_dtype`。 [fwd_o_sm100.py 第 988 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L988)

<a id="args-72d208b2f01327"></a> `CollectiveInverse.blockwise_16x16_to_32x32`：`tOrO`，`cutlass.Float16`。 [collective_inverse_hmma.py 第 231 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L231)

<a id="args-e81aec7238931a"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：`tOrO`，`cutlass.Float16`。 [collective_inverse_hmma.py 第 349 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L349)

<a id="args-70b6b0fff349ac"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：`tOrO_f16`。 [collective_inverse_hmma.py 第 363 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L363)

<a id="args-5a1c01c774916c"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：`tOrO`，`cutlass.Float16`。 [collective_inverse_hmma.py 第 150 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L150)

<a id="args-dfc85d2ab7c67d"></a> `CpasyncGatherKVManager.load_X`：`tXsX[(0, None), m, 0]`，`Boolean`。 [topk_gather_kv.py 第 255 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L255)

<a id="args-48731ed02dcfcc"></a> `DenseGemmKernel._partition_fragment_SFA`：`partitioned_sfa`。 [dense_blockscaled_gemm_sm120_b12x.py 第 549 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L549)

<a id="args-8c954c6dd19b6e"></a> `DenseGemmKernel._partition_fragment_SFB`：`partitioned_sfb`。 [dense_blockscaled_gemm_sm120_b12x.py 第 564 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L564)

<a id="args-ef37442f7dee5e"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：`acc_S`，`self.dtype`。 [_dkdv_generic_sm80.py 第 584 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L584)

<a id="args-05d8bd48e2b8b2"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：`acc_dP`，`self.dtype`。 [_dkdv_generic_sm80.py 第 585 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L585)

<a id="args-b8f53caf29972f"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.store_dkdv_tile`：`tRgDK`，`self.dkdv_storage_dtype`。 [_dkdv_generic_sm80.py 第 894 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L894)

<a id="args-4e294faf7335c1"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.store_dkdv_tile`：`tRgDV`，`self.dkdv_storage_dtype`。 [_dkdv_generic_sm80.py 第 895 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L895)

<a id="args-c2b27c0b798106"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：`acc_dP`，`self.dtype`。 [_dq_generic_sm80.py 第 530 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L530)

<a id="args-020ce193b056b9"></a> `FFPAAttnBwdDQSm80SplitDGeneric.store_dq_tile`：`tRgDQ`，`self.dtype`。 [_dq_generic_sm80.py 第 764 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L764)

<a id="args-fdf6ec02c85070"></a> `FFPAAttnFwdSm80SplitD.kernel`：`acc_S`，`self.dtype`。 [_fwd_generic_sm80.py 第 595 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L595)

<a id="args-59dea9bfbb4303"></a> `FFPAAttnFwdSm80SplitD.store_O_and_lse`：`acc_O`，`self.dtype`。 [_fwd_generic_sm80.py 第 917 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L917)

<a id="args-cafefa8b617931"></a> `FFPAAttnFwdSm80SplitD.store_O_and_lse`：`tOsO`，`self.dtype`。 [_fwd_generic_sm80.py 第 964 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L964)

<a id="args-5ea33b73e3f214"></a> `FFPAAttnFwdSm90SplitD._mma_wg1_one_n_block`：`tOrP_acc`，`self.dtype`。 [_fwd_d512_sm90.py 第 1452 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1452)

<a id="args-6586955b8cc3e0"></a> `FFPAAttnFwdSm90SplitD.epilogue_wg`：`acc_O`，`self.dtype`。 [_fwd_d512_sm90.py 第 1761 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1761)

<a id="args-3eab0f175d9033"></a> `FFPAAttnSm80SplitDPersistQ.kernel`：`acc_S`，`self.dtype`。 [_fwd_generic_sm80.py 第 1482 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1482)

<a id="args-51f62c8189f0d6"></a> `FFPAAttnSm80SplitDPersistQ.store_O_and_lse`：`acc_O`，`self.dtype`。 [_fwd_generic_sm80.py 第 1788 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1788)

<a id="args-cf24990f33f8b4"></a> `FFPAAttnSm80SplitDPersistQ.store_O_and_lse`：`tOsO`，`self.dtype`。 [_fwd_generic_sm80.py 第 1835 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1835)

<a id="args-7bba7be5731f49"></a> `FlashAttentionBackwardPostprocess.kernel`：`acc`，`self.dtype`。 [flash_bwd_postprocess.py 第 531 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L531)

<a id="args-0b898eaa96f76b"></a> `FlashAttentionBackwardPostprocess.kernel`：`tdQsdQ`，`self.dtype`。 [flash_bwd_postprocess.py 第 573 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L573)

<a id="args-be5062826ab0fa"></a> `FlashAttentionBackwardSm100.compute_loop`：`tSrS_t2r`。 [flash_bwd_sm100.py 第 3073 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3073)

<a id="args-e41f8f6cb1ba25"></a> `FlashAttentionBackwardSm100.compute_loop`：`tSsdPsum_cur`，`Float32`。 [flash_bwd_sm100.py 第 3175 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3175)

<a id="args-aac74219e490a1"></a> `FlashAttentionBackwardSm100.compute_loop`：`tdKgdK[None, 0, 0]`。 [flash_bwd_sm100.py 第 3410 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3410)

<a id="args-be6a849c4fdd5b"></a> `FlashAttentionBackwardSm100.compute_loop`：`tdPrdP_cur`，`self.ds_dtype`。 [flash_bwd_sm100.py 第 3225 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3225)

<a id="args-1b38d7866619df"></a> `FlashAttentionBackwardSm100.compute_loop`：`tdPrdS_cvt`，`self.ds_dtype`。 [flash_bwd_sm100.py 第 3230 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3230)

<a id="args-53c3f7d543645b"></a> `FlashAttentionBackwardSm80.compute_one_m_block`：`acc_S`。 [flash_bwd.py 第 905 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L905)

<a id="args-53a8122e13b11a"></a> `FlashAttentionBackwardSm80.compute_one_m_block`：`acc_S`，`self.dtype`。 [flash_bwd.py 第 973 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L973)

<a id="args-5c3e5f4f6078dc"></a> `FlashAttentionBackwardSm80.compute_one_m_block`：`acc_dP`，`self.dtype`。 [flash_bwd.py 第 978 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L978)

<a id="args-16c757662bb3c9"></a> `FlashAttentionBackwardSm80.compute_one_m_block`：`smem_copy_params.tSsLSEMma[None, 0]`。 [flash_bwd.py 第 907 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L907)

<a id="args-d3ce6f087c18a3"></a> `FlashAttentionBackwardSm80.compute_one_m_block`：`smem_copy_params.tSsdPsumMma[None, 0]`。 [flash_bwd.py 第 950 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L950)

<a id="args-bed7748ec8178c"></a> `FlashAttentionBackwardSm80.epilogue`：`acc_dK`，`self.dtype`。 [flash_bwd.py 第 1071 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1071)

<a id="args-f324792ac87ec2"></a> `FlashAttentionBackwardSm80.epilogue`：`acc_dV`，`self.dtype`。 [flash_bwd.py 第 1069 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1069)

<a id="args-59bb614a561ce9"></a> `FlashAttentionBackwardSm80.epilogue`：`tdKgdK`，`self.dtype`。 [flash_bwd.py 第 1110 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1110)

<a id="args-67a6f6b666ebe2"></a> `FlashAttentionBackwardSm80.epilogue`：`tdVgdV`，`self.dtype`。 [flash_bwd.py 第 1111 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1111)

<a id="args-723d6a3ee8ab18"></a> `FlashAttentionBackwardSm80.load_K`：`tKpK[None, 0, None]`。 [flash_bwd.py 第 1202 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1202)

<a id="args-21f8f69c3d8963"></a> `FlashAttentionBackwardSm80.load_Q_LSE`：`tQpQ[None, 0, None]`。 [flash_bwd.py 第 1262 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1262)

[返回cute.make_fragment_like 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
