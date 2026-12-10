# cute.local_tile · 调用时的参数与作用域（10）

由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f79aefba400b21"></a> `gdn_wide_vec_kernel`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec)`，tile 坐标为 `(flat_idx, v2, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1321 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1321)

<a id="args-f089ae4f4395ac"></a> `gdn_wide_vec_kernel`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec)`，tile 坐标为 `(flat_idx, v3, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1324 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1324)

<a id="args-e1334f4d29dd6b"></a> `gdn_wide_vec_kernel`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec)`，tile 坐标为 `(flat_idx_fla, v0, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1334 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1334)

<a id="args-4c41ca58b736cd"></a> `gdn_wide_vec_kernel`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec)`，tile 坐标为 `(flat_idx_fla, v1, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1337 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1337)

<a id="args-e0c2fb222ca078"></a> `gdn_wide_vec_kernel`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec)`，tile 坐标为 `(flat_idx_fla, v2, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1340 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1340)

<a id="args-dcad06c5210b97"></a> `gdn_wide_vec_kernel`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec)`，tile 坐标为 `(flat_idx_fla, v3, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1343 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1343)

<a id="args-95ec651db36e34"></a> `gdn_wide_vec_kernel`：原 tensor为 `k`，tile为 `(1, 1, 1, vec)`，tile 坐标为 `(i_n, i_t_pre, i_h, member_pre)`。 [gdn_decode_bf16_state.py 第 1116 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1116)

<a id="args-3d6a88a97f1657"></a> `gdn_wide_vec_kernel`：原 tensor为 `o`，tile为 `(1, 1, 1, ILP_ROWS)`，tile 坐标为 `(i_n, i_t, i_hv, v_base // ILP_ROWS)`。 [gdn_decode_bf16_state.py 第 1531 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1531)

<a id="args-a5fa16fc9be32f"></a> `gdn_wide_vec_kernel`：原 tensor为 `q`，tile为 `(1, 1, 1, vec)`，tile 坐标为 `(i_n, i_t_pre, i_h, member_pre)`。 [gdn_decode_bf16_state.py 第 1112 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1112)

<a id="args-1c996abd2577ec"></a> `gdn_wide_vec_kernel_t1`：原 tensor为 `h0_slot_r`，tile为 `(1, vec)`，tile 坐标为 `(v0, lane_in_group)`。 [gdn_decode_bf16_state.py 第 2176 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2176)

<a id="args-e4b13a145a8f8f"></a> `gdn_wide_vec_kernel_t1`：原 tensor为 `h0_slot_r`，tile为 `(1, vec)`，tile 坐标为 `(v1, lane_in_group)`。 [gdn_decode_bf16_state.py 第 2177 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2177)

<a id="args-909e29935760e3"></a> `gdn_wide_vec_kernel_t1`：原 tensor为 `h0_slot_r`，tile为 `(1, vec)`，tile 坐标为 `(v2, lane_in_group)`。 [gdn_decode_bf16_state.py 第 2178 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2178)

<a id="args-85f90e6c46459e"></a> `gdn_wide_vec_kernel_t1`：原 tensor为 `h0_slot_r`，tile为 `(1, vec)`，tile 坐标为 `(v3, lane_in_group)`。 [gdn_decode_bf16_state.py 第 2179 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2179)

<a id="args-597575b67b025e"></a> `gdn_wide_vec_kernel_t1`：原 tensor为 `h0_slot_w`，tile为 `(1, vec)`，tile 坐标为 `(v0, lane_in_group)`。 [gdn_decode_bf16_state.py 第 2191 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2191)

<a id="args-6c1089f261724f"></a> `gdn_wide_vec_kernel_t1`：原 tensor为 `h0_slot_w`，tile为 `(1, vec)`，tile 坐标为 `(v1, lane_in_group)`。 [gdn_decode_bf16_state.py 第 2192 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2192)

<a id="args-b1114f8bf3fed8"></a> `gdn_wide_vec_kernel_t1`：原 tensor为 `h0_slot_w`，tile为 `(1, vec)`，tile 坐标为 `(v2, lane_in_group)`。 [gdn_decode_bf16_state.py 第 2193 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2193)

<a id="args-d0914ad49fa7ba"></a> `gdn_wide_vec_kernel_t1`：原 tensor为 `h0_slot_w`，tile为 `(1, vec)`，tile 坐标为 `(v3, lane_in_group)`。 [gdn_decode_bf16_state.py 第 2194 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2194)

<a id="args-d8503f1defba50"></a> `gdn_wide_vec_kernel_t1`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec)`，tile 坐标为 `(flat_idx, v0, lane_in_group)`。 [gdn_decode_bf16_state.py 第 2372 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2372)

<a id="args-f8371429a54807"></a> `gdn_wide_vec_kernel_t1`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec)`，tile 坐标为 `(flat_idx, v1, lane_in_group)`。 [gdn_decode_bf16_state.py 第 2377 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2377)

<a id="args-cacd766dd2d099"></a> `gdn_wide_vec_kernel_t1`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec)`，tile 坐标为 `(flat_idx, v2, lane_in_group)`。 [gdn_decode_bf16_state.py 第 2382 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2382)

<a id="args-3220455f3f0ce6"></a> `gdn_wide_vec_kernel_t1`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec)`，tile 坐标为 `(flat_idx, v3, lane_in_group)`。 [gdn_decode_bf16_state.py 第 2387 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2387)

<a id="args-5b53be78ddef16"></a> `gdn_wide_vec_kernel_t1`：原 tensor为 `k`，tile为 `(1, 1, 1, vec)`，tile 坐标为 `(i_n, i_t_pre, i_h, member_pre)`。 [gdn_decode_bf16_state.py 第 2085 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2085)

<a id="args-c74b19923703b5"></a> `gdn_wide_vec_kernel_t1`：原 tensor为 `q`，tile为 `(1, 1, 1, vec)`，tile 坐标为 `(i_n, i_t_pre, i_h, member_pre)`。 [gdn_decode_bf16_state.py 第 2082 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2082)

<a id="args-67738217c01110"></a> `kernel`：原 tensor为 `g_dst`，tile为 `(TILE,)`，tile 坐标为 `(None,)`。 [racecheck_repro_1d_bulk.py 第 38 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_bulk.py#L38)

<a id="args-89bffc4cfee8b4"></a> `kernel`：原 tensor为 `g_src`，tile为 `(TILE,)`，tile 坐标为 `(None,)`。 [racecheck_repro_1d_bulk.py 第 37 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_bulk.py#L37)

<a id="args-b0df6abbcf3d97"></a> `kernel`：原 tensor为 `mA_mk`，tile为 `cute.select(mma_tiler_mnk, mode=[0, 2])`，tile 坐标为 `(None, None)`。 [dense_gemm_7min.py 第 259 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L259)

<a id="args-b6a2c35e2b5c2d"></a> `kernel`：原 tensor为 `mA_mk`，tile为 `cute.slice_(mma_tiler_mnk, (None, 0, None))`，tile 坐标为 `(None, None)`。 [dense_gemm_7.py 第 290 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L290)

<a id="args-82bb5f4432a1ab"></a> `kernel`：原 tensor为 `mA_mk`，tile为 `mma_tiler_mnk`，tile 坐标为 `mma_coord_mnk`，模式投影为 `proj=(1, None, 1)`。 [dense_gemm_4.py 第 227 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L227)

<a id="args-232de1970d4f20"></a> `kernel`：原 tensor为 `mA_mkl`，tile为 `cute.slice_(mma_tiler_mnk, (None, 0, None))`，tile 坐标为 `(None, None)`。 [dense_gemm_1.py 第 192 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L192)

<a id="args-4c5ef6ab841b57"></a> `kernel`：原 tensor为 `mA_mkl`，tile为 `mma_tiler_mnk`，tile 坐标为 `mma_coord_mnk`，模式投影为 `proj=(1, None, 1)`。 [dense_gemm_2.py 第 171 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L171)

<a id="args-e290e72132874e"></a> `kernel`：原 tensor为 `mB_nk`，tile为 `cute.slice_(mma_tiler_mnk, (0, None, None))`，tile 坐标为 `(None, None)`。 [dense_gemm_7.py 第 294 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L294)

<a id="args-5a111ef1f43098"></a> `kernel`：原 tensor为 `mB_nk`，tile为 `mma_tiler_mnk`，tile 坐标为 `mma_coord_mnk`，模式投影为 `proj=(None, 1, 1)`。 [dense_gemm_4.py 第 229 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L229)

<a id="args-d28c3a308c4901"></a> `kernel`：原 tensor为 `mB_nkl`，tile为 `cute.slice_(mma_tiler_mnk, (0, None, None))`，tile 坐标为 `(None, None)`。 [dense_gemm_1.py 第 198 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L198)

<a id="args-e7b7f43284f498"></a> `kernel`：原 tensor为 `mB_nkl`，tile为 `mma_tiler_mnk`，tile 坐标为 `mma_coord_mnk`，模式投影为 `proj=(None, 1, 1)`。 [dense_gemm_2.py 第 173 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L173)

<a id="args-397dced42064e2"></a> `kernel`：原 tensor为 `mC_mn`，tile为 `cute.slice_(mma_tiler_mnk, (None, None, 0))`，tile 坐标为 `(None, None)`。 [dense_gemm_7.py 第 298 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L298)

<a id="args-9288c827f55331"></a> `kernel`：原 tensor为 `mC_mn`，tile为 `mma_tiler_mnk`，tile 坐标为 `mma_coord_mnk`，模式投影为 `proj=(1, 1, None)`。 [dense_gemm_4.py 第 231 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L231)

<a id="args-e3aa487b418242"></a> `kernel`：原 tensor为 `mC_mnl`，tile为 `cute.slice_(mma_tiler_mnk, (None, None, 0))`，tile 坐标为 `(None, None)`。 [dense_gemm_1.py 第 204 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L204)

<a id="args-f588e5569cfb30"></a> `kernel`：原 tensor为 `mC_mnl`，tile为 `mma_tiler_mnk`，tile 坐标为 `mma_coord_mnk`，模式投影为 `proj=(1, 1, None)`。 [dense_gemm_2.py 第 175 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L175)

<a id="args-09f6b242fff383"></a> `kernel`：原 tensor为 `tma_tensor`，tile为 `(TILE,)`，tile 坐标为 `(None,)`。 [racecheck_repro_1d_tensor.py 第 40 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_tensor.py#L40)

<a id="args-29722dbd291737"></a> `la_decode_kernel_big_batch_pretranspose`：原 tensor为 `gSrc_batch`，tile为 `(TILE_V, TILE_K)`，tile 坐标为 `(None, 0)`。 [la_decode.py 第 298 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L298)

<a id="args-6a99bf261f334e"></a> `la_decode_kernel_big_batch_pretranspose`：原 tensor为 `h0_source`，tile为 `(1, TILE_V, TILE_K)`，tile 坐标为 `(pool_idx, None, 0)`。 [la_decode.py 第 295 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L295)

<a id="args-5acb7c206f88b1"></a> `la_decode_kernel_small_batch_pretranspose`：原 tensor为 `gSrc_batch`，tile为 `(TILE_V, TILE_K)`，tile 坐标为 `(None, 0)`。 [la_decode.py 第 135 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L135)

<a id="args-8900f90f3cc841"></a> `la_decode_kernel_small_batch_pretranspose`：原 tensor为 `h0_source`，tile为 `(1, TILE_V, TILE_K)`，tile 坐标为 `(pool_idx, None, 0)`。 [la_decode.py 第 132 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L132)

<a id="args-92abb787cd3cc0"></a> `load_h_chunk_async`：原 tensor为 `h_global`，tile为 `(16, 64)`，tile 坐标为 `(row_iter + row_offset // 16, col_iter)`。 [recurrent_kda.py 第 184 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L184)

<a id="args-86576ab4a654b2"></a> `load_h_chunk_async`：原 tensor为 `h_global`，tile为 `(8, 64)`，tile 坐标为 `(row_iter + row_offset // 8, 0)`。 [recurrent_kda.py 第 162 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L162)

<a id="args-5c9ae08e28f08c"></a> `load_h_chunk_async`：原 tensor为 `h_sh_chunk`，tile为 `(16, 64)`，tile 坐标为 `(row_iter, col_iter)`。 [recurrent_kda.py 第 187 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L187)

<a id="args-e251b5b1936187"></a> `load_h_chunk_async`：原 tensor为 `h_sh_chunk`，tile为 `(8, 64)`，tile 坐标为 `(row_iter, 0)`。 [recurrent_kda.py 第 165 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L165)

<a id="args-ea42a31c274c58"></a> `sgemm_kernel`：原 tensor为 `A`，tile为 `cta_tiler`，tile 坐标为 `tiler_coord`，模式投影为 `proj=(1, None, 1)`。 [mma_atom.py 第 32 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L32)

<a id="args-efd9c359a97411"></a> `sgemm_kernel`：原 tensor为 `B`，tile为 `cta_tiler`，tile 坐标为 `tiler_coord`，模式投影为 `proj=(None, 1, 1)`。 [mma_atom.py 第 33 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L33)

<a id="args-1e2c0801f2625a"></a> `sgemm_kernel`：原 tensor为 `C`，tile为 `cta_tiler`，tile 坐标为 `tiler_coord`，模式投影为 `proj=(1, 1, None)`。 [mma_atom.py 第 34 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L34)

<a id="args-069889141fa199"></a> `store_h_smem_to_gmem`：原 tensor为 `h_out`，tile为 `(16, 64)`，tile 坐标为 `(row_iter + v_row_offset // 16, col_iter)`。 [recurrent_kda.py 第 121 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L121)

<a id="args-194db3aa39f9cc"></a> `store_h_smem_to_gmem`：原 tensor为 `h_out`，tile为 `(8, 64)`，tile 坐标为 `(row_iter + v_row_offset // 8, 0)`。 [recurrent_kda.py 第 103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L103)

<a id="args-418c6bc661de74"></a> `store_h_smem_to_gmem`：原 tensor为 `h_sh_chunk`，tile为 `(16, 64)`，tile 坐标为 `(row_iter, col_iter)`。 [recurrent_kda.py 第 120 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L120)

<a id="args-0d081248820b06"></a> `store_h_smem_to_gmem`：原 tensor为 `h_sh_chunk`，tile为 `(8, 64)`，tile 坐标为 `(row_iter, 0)`。 [recurrent_kda.py 第 102 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L102)

[返回cute.local_tile 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
