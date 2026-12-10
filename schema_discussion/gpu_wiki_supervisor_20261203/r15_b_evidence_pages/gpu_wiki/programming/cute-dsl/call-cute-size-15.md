# cute.size · 调用时的参数与作用域（15）

读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-9645670c67cd7f"></a> `gemm_ptx`：`tCrA.shape[2]`。 [blackwell_helpers.py 第 172 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L172)

<a id="args-f7d0f8edcddbaa"></a> `gemm_ptx_loop`：`tCrA.shape[2]`。 [blackwell_helpers.py 第 282 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L282)

<a id="args-b55b3ea26e446e"></a> `gemm_ptx_loop`：`tCrB.shape[2]`。 [blackwell_helpers.py 第 294 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L294)

<a id="args-71952f9f66d3b0"></a> `gemm_ptx_partial`：`tCrA.shape[2]`。 [blackwell_helpers.py 第 456 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L456)

<a id="args-8f4fec015e3259"></a> `gemm_ptx_partial`：`tCrB.shape[2]`。 [blackwell_helpers.py 第 458 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L458)

<a id="args-ba5a17b663caac"></a> `gemm_ptx_partial1`：`tCrA.shape[2]`。 [blackwell_helpers.py 第 673 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L673)

<a id="args-cd59055b35d3f3"></a> `gemm_ptx_partial1`：`tCrB.shape[2]`。 [blackwell_helpers.py 第 683 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L683)

<a id="args-6158aa55c14b73"></a> `gemm_ptx_precomputed`：`tCrA_layout.shape[2]`。 [blackwell_helpers.py 第 814 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L814)

<a id="args-e385cca69ac280"></a> `gemm_ptx_precomputed_varname`：`tCrB_layout.shape[2]`。 [blackwell_helpers.py 第 1050 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L1050)

<a id="args-d49b85b68e4d9e"></a> `gemm_rs`：`tCrA.shape[2]`。 [ampere_helpers.py 第 98 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/ampere_helpers.py#L98)

<a id="args-7ec61e49b47472"></a> `gemm_sm100`：`frag_A`，`mode=[2]`。 [mma.py 第 31 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/mma.py#L31)

<a id="args-29d882ad7d0d81"></a> `gemm_w_idx`：`tCrA.shape[2]`。 [blackwell_helpers.py 第 55 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L55)

<a id="args-953b1e336ce646"></a> `get_batch_from_cu_tensor`：`cu_tensor`。 [utils.py 第 946 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L946)

<a id="args-132ea09168f990"></a> `hooked_PersistentTileSchedulerParams_init`：`self.problem_layout_ncluster_mnl`，`loc=loc`，`ip=ip`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 248 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L248)

<a id="args-55144f5a1a8238"></a> `host_function`：`cluster_layout_vmnk.shape[1]`。 [dense_gemm_3.py 第 402 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L402)

<a id="args-2a621ad87b74a2"></a> `host_function`：`cluster_layout_vmnk.shape[2]`。 [dense_gemm_3.py 第 399 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L399)

<a id="args-ba076ede0e2c2b"></a> `host_function`：`tiled_mma.thr_id.shape`。 [dense_gemm_4.py 第 426 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L426)

<a id="args-53e1ca700d7d01"></a> `kernel`：`gA`，`mode=[2]`。 [dense_gemm_2.py 第 245 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L245)

<a id="args-3c91c6e88ca68b"></a> `kernel`：`gA`，`mode=[3]`。 [dense_gemm_1.py 第 325 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L325)

<a id="args-4a02765c315209"></a> `kernel`：`tCrA`，`mode=[2]`。 [dense_gemm_2.py 第 267 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L267)

<a id="args-18d8947bf07d87"></a> `kernel`：`tCtAcc`，`mode=[0, 0]`。 [dense_gemm_2.py 第 217 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L217)

<a id="args-70325d55008255"></a> `kernel`：`tCtAcc`，`mode=[0, 1]`。 [dense_gemm_1.py 第 276 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L276)

<a id="args-3778285aed4adb"></a> `kernel`：`tDtC`，`mode=[2]`。 [dense_gemm_2.py 第 297 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L297)

<a id="args-d904226aca0204"></a> `kernel`：`tDtC`，`mode=[3]`。 [dense_gemm_4.py 第 398 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L398)

<a id="args-a06d3b8b0cfb2b"></a> `kernel`：`tTR_tAcc.shape`，`mode=[3]`。 [dense_gemm_5.py 第 469 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L469)

<a id="args-bc2d4abaeead36"></a> `kernel`：`tTRtC`，`mode=[3]`。 [dense_gemm_1.py 第 410 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L410)

<a id="args-37cdde4ed91def"></a> `kernel`：`tiled_mma.thr_id.shape`。 [dense_gemm_4.py 第 133 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L133)

<a id="args-599dd7c4ad51d5"></a> `load_tensor_as_a`：`tArA`。 [helpers.py 第 207 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L207)

<a id="args-1f1e7a7c0a9bde"></a> `load_tensor_as_c`：`tCrC`。 [helpers.py 第 173 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L173)

<a id="args-14daf71cfd981f"></a> `make_smem_layout_atom_tma_gather_a`：`a_smem_shape[0][0]`，`loc=loc`，`ip=ip`。 [sm100_utils.py 第 81 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L81)

<a id="args-b4622211d4e3c4"></a> `make_smem_layout_atom_tma_gather_a`：`a_smem_shape[0][1]`，`loc=loc`，`ip=ip`。 [sm100_utils.py 第 82 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L82)

<a id="args-2e2ac8c344672b"></a> `make_smem_layout_cpasync_a`：`a_smem_shape[0][0]`，`loc=loc`，`ip=ip`。 [sm100_utils.py 第 40 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L40)

<a id="args-f25017327f63c9"></a> `make_smem_layout_cpasync_a`：`a_smem_shape[0][1]`，`loc=loc`，`ip=ip`。 [sm100_utils.py 第 41 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L41)

<a id="args-6f721b4a42cf45"></a> `make_smem_layout_tma_gather_a`：`a_smem_shape[0][0]`，`loc=loc`，`ip=ip`。 [sm100_utils.py 第 137 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L137)

<a id="args-dbc615d6557b28"></a> `make_smem_layout_tma_gather_a`：`a_smem_shape[0][1]`，`loc=loc`，`ip=ip`。 [sm100_utils.py 第 138 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L138)

<a id="args-079249acded268"></a> `mask_r2p_lambda`：`X.shape[0]`。 [mask.py 第 99 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L99)

<a id="args-50aa4dc8aee13e"></a> `mask_r2p_lambda`：`X.shape[cute.rank(X) - 1]`。 [mask.py 第 87 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L87)

<a id="args-27b808cf2aedfa"></a> `offset_ragged_tensor`：`T`，`mode=[ragged_dim]`。 [copy_utils.py 第 389 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L389)

<a id="args-48bd0649776de1"></a> `packed_row_sum`：`scores`。 [softmax_math.py 第 36 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax_math.py#L36)

<a id="args-84c9c66dc60fc5"></a> `permute_Cregs_b32_for_ldsm`：`t.shape`。 [layout_utils.py 第 128 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L128)

<a id="args-4fb31f16c7a9c6"></a> `permute_Cregs_b32_for_stsm`：`t.shape`。 [layout_utils.py 第 85 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L85)

<a id="args-d8b0a0e18a0555"></a> `permute_gated_Cregs_b16`：`t.shape`。 [layout_utils.py 第 43 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L43)

<a id="args-031caffebee161"></a> `permute_gated_Cregs_b16`：`t_u32.shape`。 [layout_utils.py 第 63 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L63)

<a id="args-77621a94bdf4c2"></a> `predicate_k`：`tAcA`，`mode=[0, 1]`。 [copy_utils.py 第 272 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L272)

<a id="args-297a98a17e0c2b"></a> `predicate_k`：`tAcA`，`mode=[2]`。 [copy_utils.py 第 273 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L273)

<a id="args-b077c8027fdb87"></a> `predicate_k`：`tXcX`，`mode=[0, 1]`。 [utils.py 第 592 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L592)

<a id="args-f38163346d4eac"></a> `predicate_k`：`tXcX`，`mode=[1]`。 [utils.py 第 593 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L593)

<a id="args-d2f592ff36ffde"></a> `predicate_k`：`tXcX`，`mode=[2]`。 [utils.py 第 594 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L594)

<a id="args-a15d95ef9de0c5"></a> `predicate_k_3d`：`tXcX`，`mode=[0, 1]`。 [utils.py 第 617 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L617)

<a id="args-1f295431d50cb5"></a> `predicate_k_3d`：`tXcX`，`mode=[1]`。 [utils.py 第 618 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L618)

<a id="args-9b619f245c9dbb"></a> `predicate_k_3d`：`tXcX`，`mode=[2]`。 [utils.py 第 619 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L619)

<a id="args-15c27953e3d252"></a> `print_tensor`：`tensor`，`mode=[0]`。 [utils.py 第 170 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L170)

<a id="args-d4683e668c1916"></a> `print_tensor`：`tensor`，`mode=[1]`。 [utils.py 第 171 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L171)

<a id="args-22883b1926ba48"></a> `print_tensor_2d`：`tensor`，`mode=[0]`。 [utils.py 第 145 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L145)

<a id="args-39c20362ecb15c"></a> `print_tensor_2d`：`tensor`，`mode=[1]`。 [utils.py 第 146 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L146)

<a id="args-cad5c87bdd58d1"></a> `print_tensor_flat`：`tensor`。 [utils.py 第 194 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L194)

<a id="args-bf6fcc3f6eb747"></a> `print_tensor_partial`：`tensor`，`mode=[0]`。 [utils.py 第 215 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L215)

<a id="args-338c80e03d5fca"></a> `print_tensor_partial`：`tensor`，`mode=[1]`。 [utils.py 第 216 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L216)

<a id="args-55925f96f76c42"></a> `rescale_O_with_external_scale`：`row_scale`。 [softmax.py 第 248 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L248)

<a id="args-fcd7e27f714a00"></a> `rowvec_reduce_accumulate`：`tDrReduce`。 [epi_ops.py 第 774 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L774)

<a id="args-c5c6cd53edb65d"></a> `rowvec_reduce_accumulate`：`tRS_rInput`。 [epi_ops.py 第 783 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L783)

<a id="args-a38659ed1e6b97"></a> `run_gdn_decode_bf16state_mtp_ilp4`：`q.shape[0]`。 [gdn_decode_bf16_state.py 第 2471 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2471)

<a id="args-47a22470816bb3"></a> `run_gdn_decode_kernel_big_batch_pretranspose`：`q.shape[0]`。 [gdn_decode_pretranspose.py 第 819 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L819)

<a id="args-3a6956b9354e5d"></a> `run_gdn_decode_kernel_small_batch_pretranspose`：`q.shape[0]`。 [gdn_decode_pretranspose.py 第 712 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L712)

<a id="args-ab355016f37a2f"></a> `score_mod_alibi_vectorized`：`abs_diff.shape`。 [score_mod_definitions.py 第 109 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L109)

[返回cute.size 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
