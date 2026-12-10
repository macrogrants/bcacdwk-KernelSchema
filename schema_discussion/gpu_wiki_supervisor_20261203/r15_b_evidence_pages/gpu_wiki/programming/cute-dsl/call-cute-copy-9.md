# cute.copy · 调用时的参数与作用域（9）

以具体 atom、src 和 dst 发出搬运，参与线程与完成协议由该 atom 决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-ed737329d969c1"></a> `MLAComputeRole.softmax`：`tmem_red_tiled_copy`，`tTR_tAcc_red`，`(tTR_rAcc_red, tTR_rMax)`。 [mla_compute.py 第 288 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L288)

<a id="args-f9976d875739c8"></a> `MLAComputeRole.softmax`：`tmem_tiled_copy`，`tTR_tAcc`，`tTR_rAcc`。 [mla_compute.py 第 259 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L259)

<a id="args-bb24774c264f63"></a> `MLACorrectionRole._epilogue_one_iter`：`tmem_load_tiled_copy`，`tTR_tAcc`，`tTR_rAcc`。 [mla_correction.py 第 344 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L344)

<a id="args-878e71c7465d04"></a> `MLACorrectionRole._rescale_one_iter`：`tmem_load_tiled_copy`，`tTR_tAcc`，`tTR_rAcc`。 [mla_correction.py 第 295 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L295)

<a id="args-dc10ec284aae2a"></a> `MLACorrectionRole._rescale_one_iter`：`tmem_store_tiled_copy`，`tTR_rAcc`，`tTR_tAcc`。 [mla_correction.py 第 300 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L300)

<a id="args-741f0e974625fc"></a> `MLACorrectionRole.get_correction_factor`：`corr_tmem_load_tiled_copy`，`tCor_for_copy[None, None, None, p_cor_handle.index]`，`rCor`。 [mla_correction.py 第 260 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L260)

<a id="args-c8a4c955189252"></a> `MLAFP8LoaderKRole._load_k_one_tile`：`qk_params.tma_atom_c_latent`，`qk_params.tCLgCL[None, i, k_idx[k]]`，`qk_params.tKCsKC[None, k, 0, (i, k_stage_index)]`，`tma_bar_ptr=k_barrier`。 [mla_loader_fp8.py 第 230 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L230)

<a id="args-3962e112145731"></a> `MLAFP8LoaderKRole._load_k_one_tile`：`qk_params.tma_atom_c_rope`，`qk_params.tKRgKR[None, i, k_idx[k]]`，`qk_params.tKCsKC_rope[None, k, 0, k_stage_index]`，`tma_bar_ptr=k_barrier`。 [mla_loader_fp8.py 第 239 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L239)

<a id="args-02d4548082cf1d"></a> `MLAFP8LoaderKRole._load_q_tma`：`qk_params.tma_atom_q_latent`，`qk_params.tQLgQL[None, 0, i]`，`qk_params.tQsQ[None, (i, 0)]`，`tma_bar_ptr=q_barrier`。 [mla_loader_fp8.py 第 170 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L170)

<a id="args-663f8808bb268f"></a> `MLAFP8LoaderKRole._load_q_tma`：`qk_params.tma_atom_q_rope`，`qk_params.tQRgQR[None, 0, i]`，`qk_params.tQsQ_rope[None, i]`，`tma_bar_ptr=q_barrier`。 [mla_loader_fp8.py 第 177 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L177)

<a id="args-a7bd4e1a8645d5"></a> `MLAFP8LoaderVRole._load_v_one_tile`：`v_params.tma_atom_c_latent_transpose`，`v_params.tCLTgCLT[None, j, 0, k_idx_i]`，`v_params.tVCsVC[None, 0, k, ((j, i), v_stage_index)]`，`tma_bar_ptr=v_barrier`。 [mla_loader_fp8.py 第 400 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L400)

<a id="args-d71133f62b0934"></a> `MLAFP8LoaderVRole._load_v_one_tile`：`v_params.tma_atom_c_latent_transpose`，`v_params.tCLTgCLT[None, j, i, k_idx[0]]`，`v_params.tVCsVC[None, 0, 0, ((j, i), v_stage_index)]`，`tma_bar_ptr=v_barrier`。 [mla_loader_fp8.py 第 407 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L407)

<a id="args-0f4fadff576270"></a> `MLALoaderRole._load_kv_latent_one_iter`：`qk_params.tma_atom_c_latent`，`qk_params.tCLgCL[None, iteration, k_idx[k]]`，`qk_params.tKCsKC[None, k, 0, kv_stage_index]`，`tma_bar_ptr=kv_barrier`。 [mla_loader.py 第 143 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L143)

<a id="args-5cb2dc9422bbb0"></a> `MLALoaderRole._load_kv_rope_one_iter`：`qk_params.tma_atom_c_rope`，`qk_params.tKRgKR[None, iteration, k_idx[k]]`，`qk_params.tKCsKC[None, k, 0, kv_stage_index]`，`tma_bar_ptr=kv_barrier`。 [mla_loader.py 第 165 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L165)

<a id="args-6f98dd35dbfd16"></a> `MLALoaderRole._load_q_tma`：`qk_params.tma_atom_q_latent`，`qk_params.tQLgQL[None, 0, i]`，`qk_params.tQsQ[None, (i, 0)]`，`tma_bar_ptr=q_barrier`。 [mla_loader.py 第 114 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L114)

<a id="args-7f16436830abeb"></a> `MLALoaderRole._load_q_tma`：`qk_params.tma_atom_q_rope`，`qk_params.tQRgQR[None, 0, i]`，`qk_params.tQsQ_rope[None, i]`，`tma_bar_ptr=q_barrier`。 [mla_loader.py 第 121 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L121)

<a id="args-111fc8bbb68da2"></a> `MLALoaderRole._load_v_one_iter`：`v_params.tma_atom_c_latent_transpose`，`v_params.tCLTgCLT[None, j, i % ceil_div(self.iterations_pv_k, page_per_tile), k_idx_i]`，`v_params.tVCsVC[None, 0, k, kv_stage_index]`，`tma_bar_ptr=kv_barrier`。 [mla_loader.py 第 207 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L207)

<a id="args-58e9b30f82bde0"></a> `MLAPageTableLoaderRole.run`：`atom_async_copy`，`mPT_for_copy[None, k_index * page_per_tile + idx]`，`sPT_for_copy[None, idx, handle.index]`。 [mla_pt_loader.py 第 94 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_pt_loader.py#L94)

<a id="args-678f4010aafa18"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`：`A_tiled_copy`，`tOsAInv`，`tOrAInv_cv`。 [inv.py 第 422 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L422)

<a id="args-9f04509f308b4e"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`：`C_tiled_copy`，`tOsC`，`tOrC_cv`。 [inv.py 第 414 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L414)

<a id="args-590521a5b41a89"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`：`D_tiled_copy`，`tOsDInv`，`tOrDInv_cv`。 [inv.py 第 413 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L413)

<a id="args-8ae028ea9d0f44"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`：`O_tiled_copy`，`tOrO_f16`，`tOsO`。 [inv.py 第 429 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L429)

<a id="args-30a9d4bfdaa872"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：`A_tiled_copy`，`tOsAInv`，`tOrAInv_cv`。 [inv.py 第 544 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L544)

<a id="args-61f0a7f4aeada6"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：`C_tiled_copy`，`tOsC`，`tOrC_cv`。 [inv.py 第 535 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L535)

<a id="args-39f6599e1c6560"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：`D_tiled_copy`，`tOsDInv`，`tOrDInv_cv`。 [inv.py 第 534 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L534)

<a id="args-6231ba1cd6e798"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：`O_tiled_r2s`，`tOrO_cvt_cv`，`tOsO`。 [inv.py 第 561 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L561)

<a id="args-4728b01ed0056c"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：`O_tiled_s2r`，`tOsO_s`，`tOrO_red_cv`。 [inv.py 第 570 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L570)

<a id="args-4bfc1b83e39a40"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`A_tiled_copy`，`tOsAInv`，`tOrAInv_cv`。 [inv.py 第 294 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L294)

<a id="args-429a371b62b877"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`C_tiled_copy`，`tOsC`，`tOrC_cv`。 [inv.py 第 279 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L279)

<a id="args-1cf48e9d93789d"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`D_tiled_copy`，`tDInv_src`，`tDInv_dst`。 [inv.py 第 283 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L283)

<a id="args-8fd7cb5087a90b"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`O_tiled_copy`，`tOrO_src`，`tOsO_dst`。 [inv.py 第 319 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L319)

<a id="args-0ad5cc845b78ac"></a> `MatrixInverse64x64.load_row_mat8x8`：`copy_atom_s2r_x`，`mat[idx, None]`，`row_tensor[None]`。 [inv.py 第 181 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L181)

<a id="args-0c83bd0515f4f1"></a> `MatrixInverse64x64.store_row_mat8x8`：`copy_atom`，`row_bf16[None]`，`mat[idx, None]`。 [inv.py 第 200 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L200)

<a id="args-b9b3c582f9e970"></a> `MoEDynamicKernel.kernel`：`smem_copy_A`，`csA_p[None, None, 0]`，`crA[None, None, 0]`。 [moe_dynamic_kernel.py 第 1900 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1900)

<a id="args-ed0b7a38518b25"></a> `MoEDynamicKernel.kernel`：`smem_copy_A`，`csA_p[None, None, k_next]`，`crA[None, None, k_next]`。 [moe_dynamic_kernel.py 第 1949 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1949)

<a id="args-691237cbac468c"></a> `MoEDynamicKernel.kernel`：`smem_copy_A`，`csA_phase2[None, None, 0]`，`crA[None, None, 0]`。 [moe_dynamic_kernel.py 第 2313 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2313)

<a id="args-c34e706a6abcfb"></a> `MoEDynamicKernel.kernel`：`smem_copy_A`，`csA_phase2[None, None, k_pre]`，`crA[None, None, k_pre]`。 [moe_dynamic_kernel.py 第 2324 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2324)

<a id="args-6b067edfc56519"></a> `MoEDynamicKernel.kernel`：`smem_copy_B`，`csB_p[None, None, 0]`，`crB[None, None, 0]`。 [moe_dynamic_kernel.py 第 1901 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1901)

<a id="args-75f9acd18217f9"></a> `MoEDynamicKernel.kernel`：`smem_copy_B`，`csB_p[None, None, k_next]`，`crB[None, None, k_next]`。 [moe_dynamic_kernel.py 第 1954 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1954)

<a id="args-4ed5cbed7482dc"></a> `MoEDynamicKernel.kernel`：`smem_copy_B`，`csB_phase2[None, None, 0]`，`crB[None, None, 0]`。 [moe_dynamic_kernel.py 第 2345 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2345)

<a id="args-ce38dc06ad7517"></a> `MoEDynamicKernel.kernel`：`smem_copy_B`，`csB_phase2[None, None, k_next]`，`crB[None, None, k_next]`。 [moe_dynamic_kernel.py 第 2364 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2364)

<a id="args-9183782baab677"></a> `MoEDynamicKernel.kernel`：`smem_copy_SFA`，`fz_csSFA_cur[None, None, k_next]`，`fz_crSFA[None, None, k_next]`。 [moe_dynamic_kernel.py 第 1965 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1965)

<a id="args-43b299bab24216"></a> `MoEDynamicKernel.kernel`：`smem_copy_SFA`，`fz_csSFA_p2[None, None, 0]`，`fz_crSFA_p2[None, None, 0]`。 [moe_dynamic_kernel.py 第 2317 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2317)

<a id="args-be2a8e49e56023"></a> `MoEDynamicKernel.kernel`：`smem_copy_SFA`，`fz_csSFA_p2[None, None, k_pre]`，`fz_crSFA_p2[None, None, k_pre]`。 [moe_dynamic_kernel.py 第 2329 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2329)

<a id="args-920e94b7648363"></a> `MoEDynamicKernel.kernel`：`smem_copy_SFA`，`fz_csSFA_p[None, None, 0]`，`fz_crSFA[None, None, 0]`。 [moe_dynamic_kernel.py 第 1904 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1904)

<a id="args-62f5b4262a4a5d"></a> `MoEDynamicKernel.kernel`：`smem_copy_SFA`，`fz_csSFA_p[None, None, k_next]`，`fz_crSFA[None, None, k_next]`。 [moe_dynamic_kernel.py 第 1993 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1993)

<a id="args-f36114fc5344d3"></a> `MoEDynamicKernel.kernel`：`smem_copy_SFB`，`f2[None, None, 0]`，`f4[None, None, 0]`。 [moe_dynamic_kernel.py 第 2350 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2350)

<a id="args-f6a16086fd16ae"></a> `MoEDynamicKernel.kernel`：`smem_copy_SFB`，`f2[None, None, k_next]`，`f4[None, None, k_next]`。 [moe_dynamic_kernel.py 第 2371 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2371)

<a id="args-14bfbe03a616d6"></a> `MoEDynamicKernel.kernel`：`smem_copy_SFB`，`fz_csSFB_cur[None, None, k_next]`，`fz_crSFB[None, None, k_next]`。 [moe_dynamic_kernel.py 第 1970 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1970)

<a id="args-844924699b5d0d"></a> `MoEDynamicKernel.kernel`：`smem_copy_SFB`，`fz_csSFB_p[None, None, 0]`，`fz_crSFB[None, None, 0]`。 [moe_dynamic_kernel.py 第 1909 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1909)

<a id="args-f490eef1fb101e"></a> `MoEDynamicKernel.kernel`：`smem_copy_SFB`，`fz_csSFB_p[None, None, k_next]`，`fz_crSFB[None, None, k_next]`。 [moe_dynamic_kernel.py 第 1998 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1998)

<a id="args-390e38f9bf5f18"></a> `MoEDynamicKernel.kernel`：`tiled_copy_r2s`，`tRS_rD_out`，`tRS_sD[None, None, None, epi_buffer]`。 [moe_dynamic_kernel.py 第 2421 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2421)

<a id="args-6cb95e83486402"></a> `MoEDynamicKernel.kernel`：`tiled_copy_r2s`，`tRS_rD_out`，`tRS_sD[None, None, None, silu_epi_buffer]`。 [moe_dynamic_kernel.py 第 2210 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2210)

<a id="args-2698ac53196848"></a> `MoEDynamicKernel.kernel`：`tma_a`，`tAgA_mk[None, k_tile]`，`tAsA[None, prod_state.index]`，`tma_bar_ptr=ml_pipeline.producer_get_barrier(prod_state)`。 [moe_dynamic_kernel.py 第 2571 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2571)

<a id="args-0c371ccdef20b9"></a> `MoEDynamicKernel.kernel`：`tma_a`，`tAgA_mk[None, k_tile]`，`tAsA[None, up_prod_state.index]`，`tma_bar_ptr=up_pipeline.producer_get_barrier(up_prod_state)`。 [moe_dynamic_kernel.py 第 2607 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2607)

<a id="args-7204ab0c6c2bcd"></a> `MoEDynamicKernel.kernel`：`tma_b_down`，`tBgB_down[None, output_tile_idx, intermediate_slice, task_expert_idx]`，`tBsB_down[None, phase2_prod_state.index]`，`tma_bar_ptr=phase2_pipeline.producer_get_barrier(phase2_prod_state)`。 [moe_dynamic_kernel.py 第 2652 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2652)

<a id="args-beecf2707d7040"></a> `MoEDynamicKernel.kernel`：`tma_b_w13`，`tBgB_w13_gate_nk[None, k_tile]`，`tBsB_w13[None, prod_state.index]`，`tma_bar_ptr=ml_pipeline.producer_get_barrier(prod_state)`。 [moe_dynamic_kernel.py 第 2577 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2577)

<a id="args-52e563c015e7c9"></a> `MoEDynamicKernel.kernel`：`tma_b_w13`，`tBgB_w13_up_nk[None, k_tile]`，`tBsB_w13_up[None, up_prod_state.index]`，`tma_bar_ptr=up_pipeline.producer_get_barrier(up_prod_state)`。 [moe_dynamic_kernel.py 第 2615 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2615)

<a id="args-2fcbf114da55ec"></a> `MoEDynamicKernel.kernel`：`tma_sfa`，`tAgSFA_mk[None, k_tile]`，`tAsSFA[None, prod_state.index]`，`tma_bar_ptr=ml_pipeline.producer_get_barrier(prod_state)`。 [moe_dynamic_kernel.py 第 2583 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2583)

<a id="args-1f372613b5cb62"></a> `MoEDynamicKernel.kernel`：`tma_sfa`，`tAgSFA_mk[None, k_tile]`，`tAsSFA[None, up_prod_state.index]`，`tma_bar_ptr=up_pipeline.producer_get_barrier(up_prod_state)`。 [moe_dynamic_kernel.py 第 2623 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2623)

<a id="args-8e2be1d3116fb1"></a> `MoEDynamicKernel.kernel`：`tma_sfb_down`，`tBgSFB_down[None, output_tile_idx, intermediate_slice, task_expert_idx]`，`tBsSFB_down[None, phase2_prod_state.index]`，`tma_bar_ptr=phase2_pipeline.producer_get_barrier(phase2_prod_state)`。 [moe_dynamic_kernel.py 第 2667 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2667)

<a id="args-5059a065f9bfa2"></a> `MoEDynamicKernel.kernel`：`tma_sfb_w13`，`tBgSFB_w13_gate_nk[None, k_tile]`，`tBsSFB_w13[None, prod_state.index]`，`tma_bar_ptr=ml_pipeline.producer_get_barrier(prod_state)`。 [moe_dynamic_kernel.py 第 2589 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2589)

<a id="args-8f8bdcc9f3243d"></a> `MoEDynamicKernel.kernel`：`tma_sfb_w13`，`tBgSFB_w13_up_nk[None, k_tile]`，`tBsSFB_w13_up[None, up_prod_state.index]`，`tma_bar_ptr=up_pipeline.producer_get_barrier(up_prod_state)`。 [moe_dynamic_kernel.py 第 2631 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2631)

<a id="args-c5e60d36542767"></a> `MoEMicroKernel.kernel`：`smem_copy_A`，`csA_p[None, None, 0]`，`crA_tile[None, None, 0]`。 [moe_micro_kernel.py 第 1581 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1581)

<a id="args-326eebbe0083fb"></a> `MoEMicroKernel.kernel`：`smem_copy_A`，`csA_p[None, None, k_next]`，`crA_tile[None, None, k_next]`。 [moe_micro_kernel.py 第 1624 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1624)

[返回cute.copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
