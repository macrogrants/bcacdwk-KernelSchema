# PORTABLE · 内核配置如何取值（17）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-d0d0c07f399e4"></a> `score_mod_block_diagonal`。块配置 `q_block` 取 `q_idx // 64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L125)

<a id="rule-ea51e00d680f8"></a> `score_mod_block_diagonal`。块配置 `q_block` 取 `q_idx // 64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L125)

<a id="rule-e39f84cc0086e"></a> `score_mod_rel_bias_x2`。缩放项 `scaled` 取 `abs_diff * cute.full_like(abs_diff, 2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L63)

<a id="rule-4240ecfdb79f1"></a> `score_mod_rel_bias_x2`。缩放项 `scaled` 取 `abs_diff * cute.full_like(abs_diff, 2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L63)

<a id="rule-2e5c1f6ebf241"></a> `score_mod_stress_complex_arithmetic`。缩放项 `scale_f32` 取 `scale.to(cutlass.Float32) * 0.001`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L335)

<a id="rule-0f31c331a66f6"></a> `score_mod_stress_complex_arithmetic`。缩放项 `scale_f32` 取 `scale.to(cutlass.Float32) * 0.001`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L335)

<a id="rule-04b4b2c38d16c"></a> `score_mod_stress_complex_arithmetic`。缩放项 `scale` 取 `(b_idx + cute.full_like(b_idx, 1)) * (h_idx + cute.full_like(h_idx, 1))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L334)

<a id="rule-1ae33d1065ae4"></a> `score_mod_stress_complex_arithmetic`。缩放项 `scale` 取 `(b_idx + cute.full_like(b_idx, 1)) * (h_idx + cute.full_like(h_idx, 1))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L334)

<a id="rule-f344c1112b792"></a> `sgemm_host`。块配置 `block_dim` 取 `[threads, 1, 1]`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L162)

<a id="rule-4f5fdec565e4c"></a> `sgemm_host`。块配置 `block_dim` 取 `[threads, 1, 1]`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L235)

<a id="rule-02e49385e01fd"></a> `sgemm_host`。线程数 `threads` 取 `mma_m * mma_n`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L120)

<a id="rule-d2957b441d280"></a> `sgemm_host`。线程数 `threads` 取 `mma_m * mma_n`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L192)

<a id="rule-8b623f8e4d396"></a> `sgemm_kernel`。MMA 组织 `mma_k_next` 取 `(mma_k_idx + 1) % num_mma_k`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L131)

<a id="rule-99a90a6993a44"></a> `sgemm_kernel`。tile 配置 `tiler_coord` 取 `(bid_x, bid_y, None)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L30)

<a id="rule-b4048d3acf047"></a> `sgemm_kernel`。tile 配置 `tiler_coord` 取 `(bid_x, bid_y, None)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L32)

<a id="rule-2cec33ba807ee"></a> `sm120_make_smem_layout_sfa`。MMA 组织 `mma_nsf` 取 `tiled_mma.shape_mnk[2] // sf_vec_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L521)

<a id="rule-1dc5ef496dd1f"></a> `sm120_make_smem_layout_sfa`。几何形状 `k_basic_block_shape` 取 `(sf_vec_size, mma_nsf)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L525)

<a id="rule-3a9c3609c32c4"></a> `sm120_make_smem_layout_sfa`。几何形状 `mn_basic_block_shape` 取 `(32, 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L523)

<a id="rule-d91ba754433b2"></a> `sm120_make_smem_layout_sfa`。几何形状 `sSFA_shapeK` 取 `(k_basic_block_shape, blk_sf // mma_nsf, tile_shape_mnk[2] // sf_vec_size // blk_sf)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L547)

<a id="rule-427f5fb2d6446"></a> `sm120_make_smem_layout_sfa`。几何形状 `sSFA_shapeM` 取 `(mn_basic_block_shape, sfa_tile_m // blk_mn)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L536)

<a id="rule-74448eeb88922"></a> `sm120_make_smem_layout_sfa`。几何形状 `sSFA_shape` 取 `(sSFA_shapeM, sSFA_shapeK)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L558)

<a id="rule-59ff283ba69e4"></a> `sm120_make_smem_layout_sfa`。步幅 `k_basic_block_stride` 取 `(0, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L526)

<a id="rule-32488665dfa17"></a> `sm120_make_smem_layout_sfa`。步幅 `mn_basic_block_stride` 取 `(16, 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L524)

<a id="rule-c2d212ccfed3b"></a> `sm120_make_smem_layout_sfa`。步幅 `sSFA_stride` 取 `(sSF_strideM, sSF_strideK)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L559)

<a id="rule-0dd89e174bf49"></a> `sm120_make_smem_layout_sfa`。步幅 `sSF_strideK` 取 `(k_basic_block_stride, mma_nsf, sfa_tile_m // blk_mn * blk_elems)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L552)

<a id="rule-2f9e6a5565fd8"></a> `sm120_make_smem_layout_sfa`。步幅 `sSF_strideM` 取 `(mn_basic_block_stride, blk_elems)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L537)

<a id="rule-b633996452688"></a> `sm120_make_smem_layout_sfb`。MMA 组织 `mma_nsf` 取 `tiled_mma.shape_mnk[2] // sf_vec_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L611)

<a id="rule-8973df326b7c0"></a> `sm120_make_smem_layout_sfb`。几何形状 `k_basic_block_shape` 取 `(sf_vec_size, mma_nsf)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L615)

<a id="rule-5f8cbe6939ec6"></a> `sm120_make_smem_layout_sfb`。几何形状 `mn_basic_block_shape` 取 `(32, 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L613)

<a id="rule-fc90ccb3fe86b"></a> `sm120_make_smem_layout_sfb`。几何形状 `sSFB_shapeK` 取 `(k_basic_block_shape, blk_sf // mma_nsf, tile_shape_mnk[2] // sf_vec_size // blk_sf)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L633)

<a id="rule-b6d6704a0a967"></a> `sm120_make_smem_layout_sfb`。几何形状 `sSFB_shapeN` 取 `(mn_basic_block_shape, sfb_tile_n // blk_mn)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L622)

<a id="rule-34b9f4f7f31cf"></a> `sm120_make_smem_layout_sfb`。几何形状 `sSFB_shape` 取 `(sSFB_shapeN, sSFB_shapeK)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L644)

<a id="rule-33c2c3365fb0a"></a> `sm120_make_smem_layout_sfb`。步幅 `k_basic_block_stride` 取 `(0, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L616)

<a id="rule-57bd0323ee0dc"></a> `sm120_make_smem_layout_sfb`。步幅 `mn_basic_block_stride` 取 `(16, 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L614)

<a id="rule-4358604bb2cad"></a> `sm120_make_smem_layout_sfb`。步幅 `sSFB_stride` 取 `(sSF_strideN, sSF_strideK)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L645)

<a id="rule-d6f8fa23e37b4"></a> `sm120_make_smem_layout_sfb`。步幅 `sSF_strideK` 取 `(k_basic_block_stride, mma_nsf, sfb_tile_n // blk_mn * blk_elems)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L638)

<a id="rule-9c977b70593ca"></a> `sm120_make_smem_layout_sfb`。步幅 `sSF_strideN` 取 `(mn_basic_block_stride, blk_elems)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L623)

<a id="rule-f572af91ab527"></a> `softmax_block_sparse_sm100`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L775)

<a id="rule-0fac242da0505"></a> `softmax_block_sparse_sm100`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L881)

<a id="rule-7c200020961d9"></a> `softmax_block_sparse_sm100`。块配置 `split_full_block_cnt` 取 `full_end - full_begin`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L900)

<a id="rule-dbef7c74fd3bb"></a> `softmax_block_sparse_sm100`。块配置 `split_mask_block_cnt` 取 `mask_end - mask_begin`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L899)

<a id="rule-3f608359cb9db"></a> `softmax_block_sparse_sm100`。块配置 `total_block_cnt` 取 `curr_mask_block_cnt + curr_full_block_cnt`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L790)

<a id="rule-79f4fb35c2f47"></a> `softmax_block_sparse_sm100`。块配置 `total_block_cnt` 取 `split_mask_block_cnt + split_full_block_cnt`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L901)

<a id="rule-691cf3e67cc27"></a> `softmax_block_sparse_sm100`。分支 `非（const_expr(full_block_cnt is not None)）`。块配置 `curr_full_block_idx` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L788)

<a id="rule-ef72f39aa7ea2"></a> `sparse_tensor_m_block`。分支 `const_expr(q_subtile_factor != 1)`。块配置 `block` 取 `block // q_subtile_factor`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L155)

<a id="rule-61fcc578602d6"></a> `sparse_tensor_m_block`。分支 `const_expr(q_subtile_factor != 1)`。块配置 `block` 取 `block // q_subtile_factor`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L217)

<a id="rule-e045483292bb2"></a> `sparse_tensor_m_block`。分支 `const_expr(qhead_per_kvhead != 1)`。块配置 `block` 取 `block // qhead_per_kvhead`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L153)

<a id="rule-bfb389d639afe"></a> `sparse_tensor_m_block`。分支 `const_expr(qhead_per_kvhead != 1)`。块配置 `block` 取 `block // qhead_per_kvhead`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L215)

<a id="rule-10bb2826db66d"></a> `store_shared_remote_x4`。数据类型 `dtype` 取 `Float32 if isinstance(val0, Float32) else Int32`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/utils.py#L77)

<a id="rule-406f69f0ae08b"></a> `stress_complex_arithmetic_factory.mod`。缩放项 `scale` 取 `(b + 1) * (h + 1) * 0.001`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L611)

<a id="rule-cc2144e9840cb"></a> `stress_complex_arithmetic_factory.mod`。缩放项 `scale` 取 `(b + 1) * (h + 1) * 0.001`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L611)

<a id="rule-1a31f1028a46a"></a> `test_batch_decode_wrapper_cute_dsl_return_lse`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(HEAD_DIM)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L778)

<a id="rule-e8632dd3af030"></a> `test_block_sparse_bwd_deterministic`。tile 配置 `tile_m` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2111)

<a id="rule-c02c57de51479"></a> `test_block_sparse_bwd_deterministic`。tile 配置 `tile_n` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2112)

<a id="rule-77ef36b7e3c72"></a> `test_block_sparse_bwd_deterministic`。块配置 `block_mask_nheads` 取 `1 if pack_gqa else nheads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2135)

<a id="rule-3b0e4556c3658"></a> `test_block_sparse_splitkv_matches_unsplit`。tile 配置 `sparse_tile_m` 取 `2 * tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2407)

<a id="rule-3c860d708e242"></a> `test_block_sparse_splitkv_matches_unsplit`。tile 配置 `tile_m` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2404)

<a id="rule-c6f2deaebd17c"></a> `test_block_sparse_splitkv_matches_unsplit`。tile 配置 `tile_n` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2405)

<a id="rule-10ead002cb529"></a> `test_block_sparse_splitkv_oversplit_sparse_blocks`。tile 配置 `sparse_tile_m` 取 `2 * tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2481)

<a id="rule-2f8847c15e1a1"></a> `test_block_sparse_splitkv_oversplit_sparse_blocks`。tile 配置 `tile_m` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2478)

<a id="rule-7620b0294c392"></a> `test_block_sparse_splitkv_oversplit_sparse_blocks`。tile 配置 `tile_n` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2479)

<a id="rule-2dd8cbb0ed987"></a> `test_compact_block_sparse_indices`。tile 配置 `sparse_tile_m` 取 `2 * tile_m if COMPUTE_CAPABILITY == 10 else tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2555)

<a id="rule-678f95bd113de"></a> `test_compact_block_sparse_indices`。tile 配置 `tile_m` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2551)

<a id="rule-328c683d18be4"></a> `test_compact_block_sparse_indices`。tile 配置 `tile_n` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2552)

<a id="rule-97ef8cfa326f1"></a> `test_cute_dsl_decode_paged_wrapper`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(HEAD_DIM)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L207)

<a id="rule-6d8bd3244979b"></a> `test_cute_dsl_decode_paged_wrapper_lse_both_reductions`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(HEAD_DIM)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L818)

<a id="rule-a7fdc9d055ec5"></a> `test_cute_dsl_decode_paged_wrapper_reduction_none`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(HEAD_DIM)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L874)

<a id="rule-fc958da13c5e9"></a> `test_cute_dsl_decode_paged_wrapper_reuses_workspace`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(HEAD_DIM)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L948)

<a id="rule-82dd6b8b47ae1"></a> `test_cute_dsl_decode_paged_wrapper_speculative_runtime`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(HEAD_DIM)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L433)

<a id="rule-f646dffbc1204"></a> `test_cute_dsl_decode_ragged`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(HEAD_DIM)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L145)

<a id="rule-c60dc74676f77"></a> `test_cute_dsl_mla_decode_alibi`。缩放项 `output_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L910)

<a id="rule-5790467bd66df"></a> `test_cute_dsl_mla_decode_alibi`。缩放项 `softmax_scale` 取 `1.0 / latent_dim ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L909)

<a id="rule-d10c41f70142e"></a> `test_cute_dsl_mla_decode_attention_sink`。缩放项 `output_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1071)

<a id="rule-039a0ae53ffb8"></a> `test_cute_dsl_mla_decode_attention_sink`。缩放项 `softmax_scale` 取 `1.0 / latent_dim ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1070)

<a id="rule-9b4799951486c"></a> `test_cute_dsl_mla_decode_fold_sq`。块配置 `block_tables[b, p]` 取 `b * num_pages_per_batch + p`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L320)

<a id="rule-03bfe902c1508"></a> `test_cute_dsl_mla_decode_fold_sq`。缩放项 `output_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L286)

<a id="rule-569c828eb2fe5"></a> `test_cute_dsl_mla_decode_fold_sq`。缩放项 `softmax_scale` 取 `1.0 / latent_dim ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L285)

<a id="rule-3173ff59152e7"></a> `test_cute_dsl_mla_decode_fp16`。块配置 `block_tables[b, p]` 取 `b * num_pages_per_batch + p`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L184)

<a id="rule-28a364270a22d"></a> `test_cute_dsl_mla_decode_fp16`。缩放项 `output_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L161)

<a id="rule-a3572cc51c7a9"></a> `test_cute_dsl_mla_decode_fp16`。缩放项 `softmax_scale` 取 `1.0 / latent_dim ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L160)

<a id="rule-6437c9487cf3d"></a> `test_cute_dsl_mla_decode_fp8`。块配置 `block_tables[b, p]` 取 `b * num_pages_per_batch + p`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L672)

<a id="rule-e9f628b4eb1e2"></a> `test_cute_dsl_mla_decode_fp8`。缩放项 `output_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L649)

<a id="rule-a109405cbd0bb"></a> `test_cute_dsl_mla_decode_fp8`。缩放项 `softmax_scale` 取 `1.0 / latent_dim ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L648)

<a id="rule-1e8dbc2efd3fe"></a> `test_cute_dsl_mla_decode_fp8_alibi`。缩放项 `output_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1420)

<a id="rule-c5724c703b9fb"></a> `test_cute_dsl_mla_decode_fp8_alibi`。缩放项 `softmax_scale` 取 `1.0 / latent_dim ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1419)

<a id="rule-9c95d8ca61b31"></a> `test_cute_dsl_mla_decode_fp8_attention_sink`。缩放项 `output_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1568)

<a id="rule-53745fea0644c"></a> `test_cute_dsl_mla_decode_fp8_attention_sink`。缩放项 `softmax_scale` 取 `1.0 / latent_dim ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1567)

<a id="rule-50589a0a446b3"></a> `test_cute_dsl_mla_decode_fp8_soft_capping`。缩放项 `output_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1495)

<a id="rule-287c2e5c9854e"></a> `test_cute_dsl_mla_decode_fp8_soft_capping`。缩放项 `softmax_scale` 取 `1.0 / latent_dim ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1494)

<a id="rule-e8e7649765248"></a> `test_cute_dsl_mla_decode_rpe`。缩放项 `output_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1309)

<a id="rule-353036ce01767"></a> `test_cute_dsl_mla_decode_rpe`。缩放项 `softmax_scale` 取 `1.0 / latent_dim ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1308)

<a id="rule-3c2be8a345bf1"></a> `test_cute_dsl_mla_decode_soft_capping`。缩放项 `output_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L990)

<a id="rule-0c604615139b9"></a> `test_cute_dsl_mla_decode_soft_capping`。缩放项 `softmax_scale` 取 `1.0 / latent_dim ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L989)

<a id="rule-498d0312bf904"></a> `test_cute_dsl_mla_decode_soft_capping_small_cap`。缩放项 `output_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1660)

<a id="rule-6e349cedb7aed"></a> `test_cute_dsl_mla_decode_soft_capping_small_cap`。缩放项 `softmax_scale` 取 `1.0 / latent_dim ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1659)

<a id="rule-0d411ae9ee3fe"></a> `test_cute_dsl_mla_decode_variable_seq_len`。块配置 `block_tables[b, p]` 取 `b * max_pages_per_batch + p`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L452)

<a id="rule-688c7b59021e0"></a> `test_cute_dsl_mla_decode_variable_seq_len`。缩放项 `output_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L433)

<a id="rule-8a52e2c0d2e99"></a> `test_cute_dsl_mla_decode_variable_seq_len`。缩放项 `softmax_scale` 取 `1.0 / latent_dim ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L432)

<a id="rule-f1544d375e58f"></a> `test_cute_dsl_mla_decode_via_api`。块配置 `block_tables[b, p]` 取 `b * num_pages_per_batch + p`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L528)

<a id="rule-1f50721670b5b"></a> `test_cute_dsl_mla_decode_via_api`。缩放项 `softmax_scale` 取 `1.0 / latent_dim ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L510)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
