# cute.make_layout · 调用时的参数与作用域（15）

从 shape、stride 构造坐标到偏移的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-04301264f8f59b"></a> `gdn_wide_vec_kernel_t1`：`(T, K)`，`stride=(K + 8, 1)`。 [gdn_decode_bf16_state.py 第 2001 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2001)

<a id="args-58f955cdf0128e"></a> `gdn_wide_vec_kernel_t1`：`(vec,)`，`stride=(1,)`。 [gdn_decode_bf16_state.py 第 2015 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2015)

<a id="args-8f9b62c8bef873"></a> `get_cute_packed_mask_aux_vec._mod`：`packed.shape`，`stride=(cute.assume(b_str, divby=4), cute.assume(m_str, divby=4), 1)`。 [mask_mod_definitions.py 第 666 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L666)

<a id="args-4626dce801a674"></a> `go`：`TILE`。 [racecheck_repro_1d_tensor.py 第 70 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_tensor.py#L70)

<a id="args-bd0bd6d6c51dc0"></a> `hooked_PersistentTileSchedulerParams_init`：`((swizzle_size, problem_shape_ncluster_mnl[0] // swizzle_size), problem_shape_ncluster_mnl[1], problem_shape_ncluster_mnl[2])`，`stride=((1, swizzle_size * problem_shape_ncluster_mnl[1]), swizzle_size, problem_shape_ncluster_mnl[0] * problem_shape_ncluster_mnl[1])`，`loc=loc`，`ip=ip`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 205 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L205)

<a id="args-056fea9545630e"></a> `hooked_PersistentTileSchedulerParams_init`：`(problem_shape_ncluster_mnl[0], (swizzle_size, problem_shape_ncluster_mnl[1] // swizzle_size), problem_shape_ncluster_mnl[2])`，`stride=(swizzle_size, (1, swizzle_size * problem_shape_ncluster_mnl[0]), problem_shape_ncluster_mnl[0] * problem_shape_ncluster_mnl[1])`，`loc=loc`，`ip=ip`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 190 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L190)

<a id="args-95705efd2f9467"></a> `hooked_PersistentTileSchedulerParams_init`：`problem_shape_ncluster_mnl`，`stride=(1, problem_shape_ncluster_mnl[0], problem_shape_ncluster_mnl[0] * problem_shape_ncluster_mnl[1])`，`loc=loc`，`ip=ip`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 227 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L227)

<a id="args-29bb60bc025308"></a> `hooked_PersistentTileSchedulerParams_init`：`problem_shape_ncluster_mnl`，`stride=(problem_shape_ncluster_mnl[1], 1, problem_shape_ncluster_mnl[0] * problem_shape_ncluster_mnl[1])`，`loc=loc`，`ip=ip`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 238 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L238)

<a id="args-a7fa0df9a5a5e6"></a> `host_function`：`(*cluster_shape_mn, 1)`。 [dense_gemm_3.py 第 394 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L394)

<a id="args-3faecd5ab519e6"></a> `host_function`：`128`。 [dense_gemm_7min.py 第 618 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L618)

<a id="args-95d759a73b2bbb"></a> `kernel`：`(TILE, N_STG)`。 [racecheck_repro_1d_bulk.py 第 26 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_bulk.py#L26)

<a id="args-9bebe0aade466c"></a> `kernel`：`1`。 [dense_gemm_2.py 第 195 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L195)

<a id="args-9cea4795e8c6aa"></a> `kernel`：`2 * N_STG`。 [racecheck_repro_1d_bulk.py 第 27 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_bulk.py#L27)

<a id="args-d77036fbb754e6"></a> `kernel`：`cute.select(cluster_layout_vmnk, mode=[1]).shape`。 [dense_gemm_7min.py 第 278 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L278)

<a id="args-26f5a4cc9f2d2e"></a> `kernel`：`cute.select(cluster_layout_vmnk, mode=[2]).shape`。 [dense_gemm_7min.py 第 277 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L277)

<a id="args-fa1059d49ad8a2"></a> `kernel`：`cute.slice_(cluster_layout_vmnk, (0, 0, None, 0)).shape`。 [dense_gemm_3.py 第 223 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L223)

<a id="args-e64a64a75ccea9"></a> `kernel`：`cute.slice_(cluster_layout_vmnk, (0, None, 0, 0)).shape`。 [dense_gemm_3.py 第 226 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L226)

<a id="args-e2908dcd77a51d"></a> `la_decode_kernel_big_batch_pretranspose`：`(V,)`。 [la_decode.py 第 283 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L283)

<a id="args-54763b7163f58c"></a> `la_decode_kernel_big_batch_pretranspose`：`(vec_size,)`，`stride=(1,)`。 [la_decode.py 第 285 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L285)

<a id="args-dac16ac622981c"></a> `la_decode_kernel_small_batch_pretranspose`：`(V,)`。 [la_decode.py 第 118 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L118)

<a id="args-e3b15427635c83"></a> `la_decode_kernel_small_batch_pretranspose`：`(vec_size,)`，`stride=(1,)`。 [la_decode.py 第 120 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L120)

<a id="args-bbdb1360175f71"></a> `load_h_chunk_async`：`(1, copy_elems)`。 [recurrent_kda.py 第 151 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L151)

<a id="args-1093f5ddc3406d"></a> `load_h_chunk_async`：`(16, 8)`，`stride=(8, 1)`。 [recurrent_kda.py 第 171 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L171)

<a id="args-a2c7a09371c614"></a> `load_h_chunk_async`：`(8, 8)`，`stride=(8, 1)`。 [recurrent_kda.py 第 150 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L150)

<a id="args-1b8fd783be91a4"></a> `load_qkvg_async`：`(N_THR_PER_VEC,)`。 [recurrent_kda.py 第 233 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L233)

<a id="args-6e994587acfb16"></a> `load_qkvg_async`：`(copy_elems,)`。 [recurrent_kda.py 第 234 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L234)

<a id="args-cb09ef97ab4172"></a> `load_scalar_or_pointer`：`1`。 [utils.py 第 22 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/utils.py#L22)

<a id="args-b056941af6525a"></a> `make_cotiled_copy`：`(inv_layout_.shape, 1)`，`stride=(inv_layout_.stride, 0)`，`loc=loc`，`ip=ip`。 [utils.py 第 876 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L876)

<a id="args-ceeab763e938e6"></a> `make_cotiled_copy`：`atom_layout_tv.shape[1]`，`stride=atom_layout_tv.stride[1]`，`loc=loc`，`ip=ip`。 [utils.py 第 882 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L882)

<a id="args-7817deb6b97ea6"></a> `make_cotiled_copy`：`flat_data_shape`，`loc=loc`，`ip=ip`。 [utils.py 第 922 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L922)

<a id="args-b520bdd4de9b65"></a> `make_cotiled_copy`：`flat_data_shape`，`stride=tuple((0 if j != i else 1 for j in range(cute.rank(flat_data_shape))))`，`loc=loc`，`ip=ip`。 [utils.py 第 906 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L906)

<a id="args-4cbf73690ee252"></a> `make_cotiled_copy`：`layout_tv_data.shape[1]`，`stride=layout_tv_data.stride[1]`，`loc=loc`，`ip=ip`。 [utils.py 第 889 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L889)

<a id="args-d1b844ab345cd3"></a> `make_fused_smem_layout_epi`：`(epi_tile[0].shape, 8)`，`stride=(1, epi_tile[0].shape + pad)`。 [grouped_gemm_masked_blackwell.py 第 438 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L438)

<a id="args-c83fc80204c0ab"></a> `make_packgqa_tiled_tma_atom`：`shape_packed`，`stride=stride_packed`。 [pack_gqa.py 第 82 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L82)

<a id="args-be294829419457"></a> `make_smem_layout_atom_tma_gather_a`：`(gather_size, smem_layout.shape[1])`，`stride=smem_layout.stride`，`loc=loc`，`ip=ip`。 [sm100_utils.py 第 101 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L101)

<a id="args-34c2ac8aee61f6"></a> `make_smem_layout_atom_tma_gather_a`：`(smem_layout.shape[0], gather_size)`，`stride=smem_layout.stride`，`loc=loc`，`ip=ip`。 [sm100_utils.py 第 112 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L112)

<a id="args-e12005b0fe1c80"></a> `make_smem_layout_kmajor`：`((atom_rows, k_inst), rest_rows, cols // k_inst, stages)`，`stride=((cols, 1), atom_rows * cols if rest_rows > 1 else 0, k_inst, rows * cols)`。 [smem.py 第 40 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/smem.py#L40)

<a id="args-bce07f4f5c0c47"></a> `make_smem_layout_mnmajor`：`(((mn_contiguous, atom_rows // mn_contiguous), k_inst), rest_rows, cols // k_inst, stages)`，`stride=(((1, mn_contiguous * cols), mn_contiguous), atom_rows * cols if rest_rows > 1 else 0, k_inst * mn_contiguous, rows * cols)`。 [smem.py 第 95 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/smem.py#L95)

<a id="args-c9e41194c28281"></a> `make_smem_layout_mnmajor`：`((atom_rows, k_inst), rest_rows, cols // k_inst, stages)`，`stride=((1, atom_rows), atom_rows * cols if rest_rows > 1 else 0, k_inst * atom_rows, rows * cols)`。 [smem.py 第 82 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/smem.py#L82)

<a id="args-45208755d8bd8c"></a> `make_tiled_mma_for_arch`：`atom_layout_mnk`。 [mma.py 第 118 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/mma.py#L118)

<a id="args-19a2ab8660e023"></a> `make_tmem_copy`：`((32, 4, num_wg), (num_rep, 32))`，`stride=((0, 1, 4 * num_rep), (4, 4 * num_rep * num_wg))`。 [copy_utils.py 第 59 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L59)

<a id="args-611cac809c5d9a"></a> `make_tmem_copy`：`(128 * num_rep * num_wg // 32, 32)`，`stride=(32, 1)`。 [copy_utils.py 第 58 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L58)

<a id="args-399fe0414b2bcb"></a> `make_tmem_layout`：`((16, 4), cols, stage)`，`stride=((dp_stride, 32 * dp_stride), 1, 0 if stage == 1 else stage_stride)`。 [tmem.py 第 91 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L91)

<a id="args-4369064dc9e456"></a> `make_tmem_layout`：`((16, 4), cols, stage_shape)`，`stride=((dp_stride, 32 * dp_stride), 1, stage_stride)`。 [tmem.py 第 87 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L87)

<a id="args-72947df4ff923b"></a> `make_tmem_layout`：`cute.append(shape, stage)`，`stride=(dp_stride, 1, 0 if stage == 1 else stage_stride)`。 [tmem.py 第 95 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L95)

<a id="args-56d55d498d6f4b"></a> `mma_partition_A_vec`：`shape`，`stride=stride`。 [layout_utils.py 第 309 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L309)

<a id="args-7bbc482f7a994e"></a> `mma_partition_C_vec`：`shape`，`stride=stride`。 [layout_utils.py 第 292 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L292)

<a id="args-ea2318b06ce471"></a> `pack_gqa_layout`：`shape_packed`，`stride=stride_packed`。 [pack_gqa.py 第 40 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L40)

<a id="args-278b9b08ba535b"></a> `predicate_k`：`(cute.size(tAcA, mode=[0, 1]), cute.size(tAcA, mode=[1]), cute.size(tAcA, mode=[2]))`，`stride=(cute.size(tAcA, mode=[2]), 0, 1)`。 [copy_utils.py 第 271 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L271)

<a id="args-6b7ff79ca13f0e"></a> `predicate_k`：`(cute.size(tXcX, mode=[0, 1]), cute.size(tXcX, mode=[1]), cute.size(tXcX, mode=[2]))`，`stride=(cute.size(tXcX, mode=[2]), 0, 1)`。 [utils.py 第 590 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L590)

<a id="args-64f3a764ce8f1f"></a> `predicate_k_3d`：`(cute.size(tXcX, mode=[0, 1]), cute.size(tXcX, mode=[1]), cute.size(tXcX, mode=[2]))`，`stride=(cute.size(tXcX, mode=[2]), 0, 1)`。 [utils.py 第 615 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L615)

<a id="args-1d2a8f1d6229f9"></a> `recurrent_kda_decode_kernel`：`(32, HEAD_DIM)`，`stride=(HEAD_DIM + H_SMEM_PADDING, 1)`。 [recurrent_kda.py 第 695 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L695)

<a id="args-9a8b9161af7ed0"></a> `recurrent_kda_decode_kernel`：`(HEAD_DIM // 32, 32)`。 [recurrent_kda.py 第 709 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L709)

<a id="args-c1f8491136ac79"></a> `recurrent_kda_decode_vtile_kernel`：`(32, HEAD_DIM)`，`stride=(HEAD_DIM + H_SMEM_PADDING, 1)`。 [recurrent_kda.py 第 1205 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1205)

<a id="args-25cb9206dc68dc"></a> `recurrent_kda_decode_vtile_kernel`：`(HEAD_DIM // 32, 32)`。 [recurrent_kda.py 第 1213 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1213)

<a id="args-bd4099b37791da"></a> `run_gdn_decode_kernel_big_batch_nontranspose`：`(1, 4)`。 [gdn_decode_nontranspose.py 第 636 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L636)

<a id="args-30e53c66a4be58"></a> `run_gdn_decode_kernel_big_batch_nontranspose`：`(32, 8)`，`stride=(8, 1)`。 [gdn_decode_nontranspose.py 第 635 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L635)

<a id="args-0b52befc9c63a2"></a> `run_gdn_decode_kernel_big_batch_nontranspose`：`(TILE_K_NT, TILE_V_NT, NUM_STAGES_NT)`，`stride=(TILE_V_PADDED_NT, 1, TILE_K_NT * TILE_V_PADDED_NT)`。 [gdn_decode_nontranspose.py 第 631 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L631)

<a id="args-4f2bb5b1b4d20d"></a> `run_gdn_decode_kernel_big_batch_pretranspose`：`(1, 4)`。 [gdn_decode_pretranspose.py 第 834 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L834)

<a id="args-b3b15a4b11f676"></a> `run_gdn_decode_kernel_big_batch_pretranspose`：`(4, 32)`，`stride=(32, 1)`。 [gdn_decode_pretranspose.py 第 830 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L830)

<a id="args-65f92208a0d2ae"></a> `run_gdn_decode_kernel_big_batch_pretranspose`：`(TILE_V, TILE_K, NUM_STAGES)`，`stride=(TILE_K, 1, TILE_V * TILE_K)`。 [gdn_decode_pretranspose.py 第 846 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L846)

<a id="args-e53b06339566b7"></a> `run_gdn_decode_kernel_small_batch_nontranspose`：`(1, 4)`。 [gdn_decode_nontranspose.py 第 556 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L556)

<a id="args-b0894a04198ede"></a> `run_gdn_decode_kernel_small_batch_nontranspose`：`(32, 4)`，`stride=(4, 1)`。 [gdn_decode_nontranspose.py 第 555 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L555)

<a id="args-bcc2513ed685f6"></a> `run_gdn_decode_kernel_small_batch_nontranspose`：`(TILE_K_NT, TILE_V_SMALL_NT, NUM_STAGES_NT)`，`stride=(TILE_V_SMALL_PADDED_NT, 1, TILE_K_NT * TILE_V_SMALL_PADDED_NT)`。 [gdn_decode_nontranspose.py 第 551 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L551)

<a id="args-dabc711561396a"></a> `run_gdn_decode_kernel_small_batch_pretranspose`：`(1, 4)`。 [gdn_decode_pretranspose.py 第 727 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L727)

[返回cute.make_layout 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
