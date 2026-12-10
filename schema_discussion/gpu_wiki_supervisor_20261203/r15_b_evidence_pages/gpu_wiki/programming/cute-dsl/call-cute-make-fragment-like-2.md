# cute.make_fragment_like · 调用时的参数与作用域（2）

按参照 tensor 的逻辑布局创建 fragment。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a0af578961f705"></a> `FlashAttentionBackwardSm80.load_V`：`tVpV[None, 0, None]`。 [flash_bwd.py 第 1231 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1231)

<a id="args-2bf4ff713b51ee"></a> `FlashAttentionBackwardSm80.load_dO_dPsum`：`tdOpdO[None, 0, None]`。 [flash_bwd.py 第 1306 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1306)

<a id="args-8a5def2643bb94"></a> `FlashAttentionBackwardSm90.mma_one_m_block`：`acc_S`。 [flash_bwd_sm90.py 第 1506 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1506)

<a id="args-7dd438094e603e"></a> `FlashAttentionForwardBase.epilogue`：`acc_O`，`self.dtype`。 [flash_fwd.py 第 348 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L348)

<a id="args-585039954d8e84"></a> `FlashAttentionForwardBase.epilogue`：`tOsO`，`self.dtype`。 [flash_fwd.py 第 425 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L425)

<a id="args-752c9e6f84065b"></a> `FlashAttentionForwardBase.load_V`：`tVpV[None, 0, None]`。 [flash_fwd.py 第 556 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L556)

<a id="args-5553189ca2bfbc"></a> `FlashAttentionForwardSm100._store_O_to_gmem`：`tOsO`，`self.o_dtype`。 [flash_fwd_sm100.py 第 3016 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3016)

<a id="args-98df9c330e9232"></a> `FlashAttentionForwardSm100Simple._store_O_to_gmem`：`tOsO`，`self.o_dtype`。 [flash_fwd_sm100_trace.py 第 2334 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2334)

<a id="args-bfaeca4eca367b"></a> `FlashAttentionForwardSm80.compute_one_n_block`：`acc_S`，`self.dtype`。 [flash_fwd.py 第 1176 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L1176)

<a id="args-2a8c0e0a2f3887"></a> `FlashAttentionMLAForwardSm100.cpasync_paged_load_KV`：`tXsX[(0, None), m, 0]`，`cute.Boolean`。 [flash_fwd_mla_sm100.py 第 1799 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1799)

<a id="args-6c036f196ca176"></a> `FusedAddRMSNormKernel.kernel`：`tRgR`。 [fused_add_rmsnorm.py 第 337 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L337)

<a id="args-4aa922561d35ff"></a> `FusedAddRMSNormKernel.kernel`：`tWgW`。 [fused_add_rmsnorm.py 第 345 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L345)

<a id="args-3474667e20b612"></a> `FusedAddRMSNormKernel.kernel`：`tXgO`。 [fused_add_rmsnorm.py 第 351 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L351)

<a id="args-935c63c6351973"></a> `FusedAddRMSNormKernel.kernel`：`tXgX`。 [fused_add_rmsnorm.py 第 333 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L333)

<a id="args-5b555edcc6047a"></a> `FusedAddRMSNormQuantKernel.kernel`：`tRgR`。 [fused_add_rmsnorm.py 第 659 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L659)

<a id="args-40e72a27e04d95"></a> `FusedAddRMSNormQuantKernel.kernel`：`tWgW`。 [fused_add_rmsnorm.py 第 667 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L667)

<a id="args-9181b14ce86504"></a> `FusedAddRMSNormQuantKernel.kernel`：`tXgO_r`。 [fused_add_rmsnorm.py 第 673 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L673)

<a id="args-9cba6b0122f818"></a> `FusedAddRMSNormQuantKernel.kernel`：`tXgX`。 [fused_add_rmsnorm.py 第 655 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L655)

<a id="args-429d34c5b23ff2"></a> `KDAChunkwise.kernel`：`tQKrQK_cv`，`dtype=self.inverse_dtype`。 [kda_fully_fused_sm100_wip.py 第 3976 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3976)

<a id="args-f69e16c5f0ba3e"></a> `KDAChunkwise.kernel`：`tQKrQK_cv`，`dtype=self.io_dtype`。 [kda_fully_fused_sm100_wip.py 第 3975 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3975)

<a id="args-c19bfd8ea4d9f5"></a> `KDAChunkwise.kernel`：`tQrQ_half_0`，`dtype=self.g_dtype`。 [kda_fully_fused_sm100_wip.py 第 2446 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2446)

<a id="args-50d29a41ba6bc8"></a> `KDAChunkwise.kernel`：`tQrQ_half_0`，`dtype=self.k_dtype`。 [kda_fully_fused_sm100_wip.py 第 2714 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2714)

<a id="args-5908c9ea2490af"></a> `KDAChunkwise.kernel`：`tQrQ_half_0`，`self.q_dtype`。 [kda_fully_fused_sm100_wip.py 第 2480 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2480)

<a id="args-ea26c86998c68d"></a> `KDAChunkwise.kernel`：`tv_layout_mma_B`，`dtype=self.g_dtype`。 [kda_fully_fused_sm100_wip.py 第 3516 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3516)

<a id="args-010786b891a439"></a> `KDAChunkwise.r2s_subchunk_acc`：`tRsrc`，`dtype=out_dtype`。 [kda_fully_fused_sm100_wip.py 第 5713 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5713)

<a id="args-7b3e5e66880fd2"></a> `KDAChunkwise.s2r_compute_subchunk_operand_A`：`tv_layout_mma_A`，`dtype=self.g_dtype`。 [kda_fully_fused_sm100_wip.py 第 5616 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5616)

<a id="args-d04ed4fea9d3d8"></a> `KDAChunkwise.s2r_compute_subchunk_operand_A`：`tv_layout_mma_A`，`dtype=self.k_dtype`。 [kda_fully_fused_sm100_wip.py 第 5637 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5637)

<a id="args-edc699b761605b"></a> `KDAChunkwise.s2r_compute_subchunk_operand_A`：`tv_layout_mma_A`，`dtype=self.q_dtype`。 [kda_fully_fused_sm100_wip.py 第 5636 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5636)

<a id="args-f2f2c3bdc00c1e"></a> `KDAChunkwise.s2r_compute_subchunk_operand_B`：`tv_layout_mma_B`，`dtype=self.g_dtype`。 [kda_fully_fused_sm100_wip.py 第 5674 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5674)

<a id="args-aff3bb2633c418"></a> `KDAChunkwise.s2r_compute_subchunk_operand_B`：`tv_layout_mma_B`，`dtype=self.k_dtype`。 [kda_fully_fused_sm100_wip.py 第 5686 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5686)

<a id="args-1aadbd3d3b51e9"></a> `LinearAttentionChunkwiseDecay.kernel`：`tKrK_half_proto`，`self.io_dtype`。 [lightning_attn_sm100.py 第 1825 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1825)

<a id="args-893281357c0183"></a> `LinearAttentionChunkwiseDecay.kernel`：`tOsO`，`self.io_dtype`。 [lightning_attn_sm100.py 第 2081 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2081)

<a id="args-3e22a24dd27deb"></a> `MLAComputeRole.exchange_p_cor_metadata`：`cCor_for_copy[None, None, None, 0]`，`self.acc_dtype`。 [mla_compute.py 第 154 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L154)

<a id="args-c4eba17a62c29c"></a> `MLAComputeRole.softmax`：`tTR_tS`，`self.acc_dtype`。 [mla_compute.py 第 254 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L254)

<a id="args-4edb00d3aa70d8"></a> `MLAComputeRole.softmax`：`tTR_tS`，`self.q_dtype`。 [mla_compute.py 第 378 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L378)

<a id="args-470b621f5869bd"></a> `MLAComputeRole.softmax`：`tTR_tS_red`，`self.acc_dtype`。 [mla_compute.py 第 283 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L283)

<a id="args-a6e25b234105ae"></a> `MLACorrectionRole._epilogue_one_iter`：`tTR_gO`，`self.o_dtype`。 [mla_correction.py 第 378 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L378)

<a id="args-7429983ad7393f"></a> `MLACorrectionRole._tmem_load_partition`：`tTR_gO`，`self.acc_dtype`。 [mla_correction.py 第 214 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L214)

<a id="args-78c90a7efc3ede"></a> `MLACorrectionRole.get_correction_factor`：`cCor_for_copy[None, None, None, 0]`，`self.acc_dtype`。 [mla_correction.py 第 254 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L254)

<a id="args-a9d634835e7cf8"></a> `PagedKVManager.load_KV`：`tXsX[(0, None), m, 0]`，`cute.Boolean`。 [paged_kv.py 第 234 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L234)

<a id="args-82b1544a4ac827"></a> `QKRMSNormKernel.kernel`：`tWgW`。 [rmsnorm.py 第 617 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L617)

<a id="args-adf476a9d00d54"></a> `QKRMSNormKernel.kernel`：`tXgO`。 [rmsnorm.py 第 622 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L622)

<a id="args-43386ba21995f3"></a> `QKRMSNormKernel.kernel`：`tXgX`。 [rmsnorm.py 第 609 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L609)

<a id="args-6d8792d8c8e2fd"></a> `RMSNormFP4QuantKernel.kernel`：`tXgX`。 [rmsnorm_fp4quant.py 第 432 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L432)

<a id="args-c268d8342651c7"></a> `RMSNormKernel.kernel`：`tWgW`。 [rmsnorm.py 第 351 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L351)

<a id="args-01fcec3d2adaea"></a> `RMSNormKernel.kernel`：`tXgO`。 [rmsnorm.py 第 356 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L356)

<a id="args-3d6c9ae2875e0d"></a> `RMSNormKernel.kernel`：`tXgX`。 [rmsnorm.py 第 344 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L344)

<a id="args-02db559855d220"></a> `RMSNormQuantKernel.kernel`：`tWgW`。 [rmsnorm.py 第 902 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L902)

<a id="args-eb70bc1041ad03"></a> `RMSNormQuantKernel.kernel`：`tXgX`。 [rmsnorm.py 第 895 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L895)

<a id="args-2b6a10068bcbdf"></a> `SM80.make_acc_into_op`：`SM80.convert_c_layout_to_a_layout(acc.layout, tiled_mma)`，`dtype`。 [helpers.py 第 241 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L241)

<a id="args-07053cea728543"></a> `Softmax.finalize`：`row_max`，`Float32`。 [softmax.py 第 205 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L205)

<a id="args-3225befbf9a918"></a> `Softmax.online_softmax`：`self.row_max`，`Float32`。 [softmax.py 第 142 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L142)

<a id="args-5186130f2cd504"></a> `_FullyFusedDeltaRuleSm120._kk_store_and_inv`：`tKKrKK`，`self.inverse_dtype`。 [delta_rule_sm120.py 第 229 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L229)

<a id="args-65cdeea72928d8"></a> `_FullyFusedDeltaRuleSm120._kk_store_and_inv`：`tKKrKK_inv`。 [delta_rule_sm120.py 第 246 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L246)

<a id="args-69b37c278ba9ef"></a> `_FullyFusedDeltaRuleSm120._kk_store_and_inv`：`tKKrKK_inv`，`self.dtype`。 [delta_rule_sm120.py 第 247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L247)

<a id="args-849e0e4ccd1813"></a> `_FullyFusedDeltaRuleSm120.o_store`：`tOrO`，`self.dtype`。 [delta_rule_sm120.py 第 454 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L454)

<a id="args-01199e2598e619"></a> `_FullyFusedDeltaRuleSm120.qk_store`：`tQKrQK`，`self.dtype`。 [delta_rule_sm120.py 第 354 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L354)

<a id="args-a9a52a2801b1c2"></a> `_FullyFusedDeltaRuleSm120.sk_load_v`：`tSKrSK`，`self.dtype`。 [delta_rule_sm120.py 第 407 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L407)

<a id="args-30d85e2a158c9f"></a> `_FullyFusedDeltaRuleSm90._kk_store_and_inv`：`tKKrKK_cv`，`self.inverse_dtype`。 [delta_rule_sm90.py 第 244 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L244)

<a id="args-ccbdcbd7fa4402"></a> `_FullyFusedDeltaRuleSm90._kk_store_and_inv`：`tKKrKK_inv`。 [delta_rule_sm90.py 第 260 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L260)

<a id="args-0edaf98a958e7f"></a> `_FullyFusedDeltaRuleSm90._kk_store_and_inv`：`tKKrKK_inv`，`self.dtype`。 [delta_rule_sm90.py 第 261 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L261)

<a id="args-de0f04172b0a1e"></a> `_FullyFusedDeltaRuleSm90.o_store`：`tOrO`，`self.dtype`。 [delta_rule_sm90.py 第 443 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L443)

<a id="args-47112e046efba0"></a> `_FullyFusedDeltaRuleSm90.qk_store`：`tQKrQK`，`self.dtype`。 [delta_rule_sm90.py 第 343 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L343)

<a id="args-8d5c518c1c137e"></a> `_FullyFusedDeltaRuleSm90.sk_load_v`：`tSKrSK`，`self.dtype`。 [delta_rule_sm90.py 第 396 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L396)

<a id="args-da5807fb94c1a4"></a> `cvt_copy`：`src`，`dst.element_type`，`loc=loc`，`ip=ip`。 [copy_utils.py 第 29 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L29)

[返回cute.make_fragment_like 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
