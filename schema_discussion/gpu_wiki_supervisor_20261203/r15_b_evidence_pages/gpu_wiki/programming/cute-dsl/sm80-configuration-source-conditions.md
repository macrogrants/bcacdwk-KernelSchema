# SM80 · 内核配置如何取值

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-d9a70d4a9fd8e"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.__init__`。数据类型 `self.dkdv_storage_dtype` 取 `dtype if dkdv_storage_dtype is None else dkdv_storage_dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L53)

<a id="rule-a50589553bfdf"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._get_tiled_mma`。warp 数 `num_mma_warps` 取 `self.num_threads // cute.arch.WARP_SIZE`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L212)

<a id="rule-165fe354ebbe3"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._get_tiled_mma`。坐标布局 `atom_layout` 取 `(num_mma_warps, 1, 1)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L213)

<a id="rule-3b31b142633d8"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._setup_attributes`。几何形状 `tQK_shape_dim_1` 取 `sQ_layout_atom.outer.shape[1] // async_copy_elems`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L195)

<a id="rule-4c2304683385a"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._setup_attributes`。几何形状 `tVdO_shape_dim_1` 取 `sV_layout_atom.outer.shape[1] // async_copy_elems`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L199)

<a id="rule-68de47a845d76"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`。缩放项 `softmax_scale_log2` 取 `softmax_scale * 1.4426950408889634`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L317)

<a id="rule-0b75eed1a6ca1"></a> `FFPAAttnBwdDQSm80SplitDGeneric._get_tiled_mma`。warp 数 `num_mma_warps` 取 `self.num_threads // cute.arch.WARP_SIZE`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L193)

<a id="rule-d5007c7b509eb"></a> `FFPAAttnBwdDQSm80SplitDGeneric._get_tiled_mma`。坐标布局 `atom_layout` 取 `(num_mma_warps, 1, 1)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L194)

<a id="rule-600a04415365e"></a> `FFPAAttnBwdDQSm80SplitDGeneric._setup_attributes`。几何形状 `tQK_shape_dim_1` 取 `sQ_layout_atom.outer.shape[1] // async_copy_elems`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L176)

<a id="rule-f066a2d291e34"></a> `FFPAAttnBwdDQSm80SplitDGeneric._setup_attributes`。几何形状 `tVdO_shape_dim_1` 取 `sV_layout_atom.outer.shape[1] // async_copy_elems`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L180)

<a id="rule-8037a5ac80602"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`。缩放项 `softmax_scale_log2` 取 `softmax_scale * 1.4426950408889634`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L295)

<a id="rule-55eae8cfb2017"></a> `FFPAAttnFwdSm80SplitD.__call__`。tile 调度方式 `TileScheduler` 取 `SingleTileVarlenScheduler if const_expr(mCuSeqlensQ is not None) else SingleTileScheduler`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L343)

<a id="rule-95037c7513f03"></a> `FFPAAttnFwdSm80SplitD._setup_attributes`。几何形状 `tQK_shape_dim_1` 取 `sQ_layout_atom.outer.shape[1] // async_copy_elems`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L243)

<a id="rule-43e188b1952f5"></a> `FFPAAttnFwdSm80SplitD._setup_attributes`。几何形状 `tV_shape_dim_1` 取 `sV_layout_atom.outer.shape[1] // async_copy_elems`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L248)

<a id="rule-63ee46e969184"></a> `FFPAAttnFwdSm80SplitD.kernel`。分支 `work_tile.is_valid_tile and n_block_max > 0`。块配置 `n_block` 取 `n_iter + 1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L642)

<a id="rule-bc33e75d80c1a"></a> `FFPAAttnSm80SplitDPersistQ.__call__`。tile 调度方式 `TileScheduler` 取 `SingleTileVarlenScheduler if const_expr(mCuSeqlensQ is not None) else SingleTileScheduler`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1236)

<a id="rule-97d6de7a6ee0a"></a> `FFPAAttnSm80SplitDPersistQ._setup_attributes`。几何形状 `tQK_shape_dim_1` 取 `sQ_layout_atom.outer.shape[1] // async_copy_elems`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1133)

<a id="rule-574fcc65c3b96"></a> `FFPAAttnSm80SplitDPersistQ._setup_attributes`。几何形状 `tV_shape_dim_1` 取 `sV_layout_atom.outer.shape[1] // async_copy_elems`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1138)

<a id="rule-ff4ec22cc73f4"></a> `FFPAAttnSm80SplitDPersistQ.kernel`。分支 `work_tile.is_valid_tile and n_block_max > 0`。块配置 `n_block` 取 `n_iter + 1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1529)

<a id="rule-61ef3d0e5c153"></a> `GemmSm80.__init__`。MMA 组织 `self.mma_inst_mnk` 取 `(16, 8, 16)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L65)

<a id="rule-3b3a7eda555e8"></a> `GemmSm80.__init__`。cluster 配置 `self.cluster_shape_mnk` 取 `(1, 1, 1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L64)

<a id="rule-3c79283947ef9"></a> `GemmSm80.__init__`。tile 配置 `self.epi_tile` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L114)

<a id="rule-2522d95107912"></a> `GemmSm80.__init__`。tile 配置 `self.mma_inst_tile_k` 取 `tile_k // self.mma_inst_mnk[2]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L87)

<a id="rule-65b7b099d502b"></a> `GemmSm80.__init__`。warp 数 `self.num_warps` 取 `num_warps if num_warps is not None else 8 if (tile_m, tile_n) in ((128, 256), (128, 192)) else 4`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L79)

<a id="rule-99fc41f9c18f5"></a> `GemmSm80.__init__`。几何形状 `self.cta_tile_shape_mnk` 取 `(tile_m, tile_n, tile_k)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L77)

<a id="rule-12886b726efcf"></a> `GemmSm80.__init__`。坐标布局 `self.a_smem_layout_staged` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L110)

<a id="rule-3ff4d58b3f056"></a> `GemmSm80.__init__`。坐标布局 `self.atom_layout_mnk` 取 `(2, self.num_warps // 2, 1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L86)

<a id="rule-11894918b2ed3"></a> `GemmSm80.__init__`。坐标布局 `self.b_smem_layout_staged` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L111)

<a id="rule-77d2facb0847a"></a> `GemmSm80.__init__`。坐标布局 `self.epi_c_smem_layout_staged` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L113)

<a id="rule-758bf592eaa85"></a> `GemmSm80.__init__`。坐标布局 `self.epi_smem_layout_staged` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L112)

<a id="rule-47916fff4bfe1"></a> `GemmSm80.__init__`。线程数 `self.threads_per_cta` 取 `self.num_warps * cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L88)

<a id="rule-b5328dd71bf25"></a> `GemmSm80.__init__`。分支 `非（len(tile_shape_mnk) == 3）；len(tile_shape_mnk) == 2`。tile 配置 `tile_k` 取 `4 * self.mma_inst_mnk[2]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L70)

<a id="rule-d0adb1b47a5b6"></a> `_ffpa_attn_backward_sm80`。几何形状 `q_batch_seqlen_shape` 取 `(batch_size, seqlen_q)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm80.py#L645)

<a id="rule-884fcb8abc7ba"></a> `_ffpa_attn_backward_sm80`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm80.py#L536)

<a id="rule-8f6fb24a49e66"></a> `_ffpa_attn_backward_sm80_dense`。分支 `seqlen_k % dkdv_tile_n != 0`。几何形状 `dkdv_shape[1]` 取 `(seqlen_k + dkdv_tile_n - 1) // dkdv_tile_n * dkdv_tile_n`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm80.py#L316)

<a id="rule-d0e72de5242b6"></a> `_ffpa_attn_backward_sm80_dense`。分支 `seqlen_q % dq_tile_m != 0`。几何形状 `dq_shape[1]` 取 `(seqlen_q + dq_tile_m - 1) // dq_tile_m * dq_tile_m`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm80.py#L312)

<a id="rule-34d07327edf93"></a> `_ffpa_attn_forward_sm80`。几何形状 `lse_shape` 取 `(batch_size, num_head, seqlen_q) if cu_seqlens_q is None else (num_head, total_q)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_fwd_sm80.py#L161)

<a id="rule-a8f9effdf2354"></a> `_ffpa_attn_forward_sm80`。几何形状 `q_batch_seqlen_shape` 取 `(batch_size, seqlen_q) if cu_seqlens_q is None else (total_q,)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_fwd_sm80.py#L159)

<a id="rule-45385a3084a96"></a> `_ffpa_attn_forward_sm80`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_fwd_sm80.py#L123)

<a id="rule-9a7756258fe6f"></a> `_make_fake_bwd_preprocess_tensors`。几何形状 `q_shape` 取 `(batch, seqlen_q) if not varlen_q else (total_q,)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm80.py#L51)

<a id="rule-94db9f7f57ef1"></a> `test_sm80_cutedsl_dense_autograd_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute_sm80.py#L90)

<a id="rule-e34fda40ba75b"></a> `test_sm80_cutedsl_dkdv_fp32_buffer_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute_sm80.py#L135)

<a id="rule-3212afd00a3ce"></a> `test_sm80_cutedsl_forward_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute_sm80.py#L48)

<a id="rule-6d54a57882ff8"></a> `test_sm80_cutedsl_forward_zeroes_v_tail_smem_after_dirty_kernel`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute_sm80.py#L75)

<a id="rule-385e5381b2a61"></a> `test_sm80_cutedsl_varlen_autograd_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute_sm80.py#L251)

<a id="rule-c27f542de8c7d"></a> `test_sm80_cutedsl_varlen_forward_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute_sm80.py#L206)

[返回SM80 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-4df04178c)
