# SM90 · 内核配置如何取值（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-dd3ef1a4f203a"></a> `FlashAttentionForwardSm90.__call__`。tile 配置 `make_tiled_tma_atom_fn` 取 `partial(make_packgqa_tiled_tma_atom, qhead_per_kvhead=self.qhead_per_kvhead, head_idx=2) if const_expr(self.pack_gqa) else cpasync.make_tiled_tma_atom`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L271)

<a id="rule-5ae0b11aef311"></a> `FlashAttentionForwardSm90.__call__`。tile 配置 `make_tiled_tma_atom_fn` 取 `partial(make_packgqa_tiled_tma_atom, qhead_per_kvhead=self.qhead_per_kvhead, head_idx=2) if const_expr(self.pack_gqa) else cpasync.make_tiled_tma_atom`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L272)

<a id="rule-9d005ef5b01e6"></a> `FlashAttentionForwardSm90.__call__`。坐标布局 `KV_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensK is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L196)

<a id="rule-b5520e78b5e96"></a> `FlashAttentionForwardSm90.__call__`。坐标布局 `KV_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensK is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L197)

<a id="rule-e21e126477bd3"></a> `FlashAttentionForwardSm90.__call__`。坐标布局 `LSE_layout_transpose` 取 `[2, 1, 0] if const_expr(mCuSeqlensQ is None) else [1, 0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L198)

<a id="rule-cc12d84c308ac"></a> `FlashAttentionForwardSm90.__call__`。坐标布局 `LSE_layout_transpose` 取 `[2, 1, 0] if const_expr(mCuSeqlensQ is None) else [1, 0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L199)

<a id="rule-a65a91556c612"></a> `FlashAttentionForwardSm90.__call__`。坐标布局 `QO_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensQ is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L194)

<a id="rule-cad5b867572d7"></a> `FlashAttentionForwardSm90.__call__`。坐标布局 `QO_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensQ is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L195)

<a id="rule-baa033a40fb20"></a> `FlashAttentionForwardSm90.__call__`。坐标布局 `self.sP_layout` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L243)

<a id="rule-2582f8b76cb78"></a> `FlashAttentionForwardSm90.__call__`。坐标布局 `self.sP_layout` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L244)

<a id="rule-7acebc4103deb"></a> `FlashAttentionForwardSm90.__call__`。线程数 `self.num_producer_threads` 取 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L211)

<a id="rule-9c26d3a57114b"></a> `FlashAttentionForwardSm90.__call__`。线程数 `self.num_producer_threads` 取 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L212)

<a id="rule-b00662bd74558"></a> `FlashAttentionForwardSm90.__call__`。线程数 `self.num_threads_per_warp_group` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L207)

<a id="rule-55d591bc9743c"></a> `FlashAttentionForwardSm90.__call__`。线程数 `self.num_threads_per_warp_group` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L208)

<a id="rule-16d5585e9c3a6"></a> `FlashAttentionForwardSm90.__call__`。线程数 `self.num_threads` 取 `self.num_threads_per_warp_group * (self.num_wg_mma + 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L210)

<a id="rule-fb8f612d74de2"></a> `FlashAttentionForwardSm90.__call__`。线程数 `self.num_threads` 取 `self.num_threads_per_warp_group * (self.num_wg_mma + 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L211)

<a id="rule-b3e3204d429bc"></a> `FlashAttentionForwardSm90.__call__`。调度 `self.use_scheduler_barrier` 取 `self.num_wg_mma >= 2 and self.tile_hdim <= 128 if const_expr(self.intra_wg_overlap) else self.num_wg_mma == 2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L219)

<a id="rule-13efe925fd7b6"></a> `FlashAttentionForwardSm90.__call__`。调度 `self.use_scheduler_barrier` 取 `self.num_wg_mma >= 2 and self.tile_hdim <= 128 if const_expr(self.intra_wg_overlap) else self.num_wg_mma == 2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L220)

<a id="rule-66b7649ffce3e"></a> `FlashAttentionForwardSm90.__call__`。分支 `const_expr(self.num_wg_mma == 2 and (not self.use_tma_Q or not self.use_tma_KV))`。寄存器数 `(self.num_mma_regs, self.num_producer_regs)` 取 `(224, 40)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L230)

<a id="rule-fd91a46de33e4"></a> `FlashAttentionForwardSm90.__call__`。分支 `const_expr(self.num_wg_mma == 2 and (not self.use_tma_Q or not self.use_tma_KV))`。寄存器数 `(self.num_mma_regs, self.num_producer_regs)` 取 `(224, 40)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L231)

<a id="rule-9bc8a585d6a71"></a> `FlashAttentionForwardSm90.__call__`。分支 `非（const_expr(mCuSeqlensQ is not None or mSeqUsedQ is not None)）`。tile 调度方式 `TileScheduler` 取 `SingleTileScheduler if const_expr(not self.is_causal or self.is_local) else SingleTileLPTScheduler`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L317)

<a id="rule-4c059ba7716c4"></a> `FlashAttentionForwardSm90.__call__`。分支 `非（const_expr(mCuSeqlensQ is not None or mSeqUsedQ is not None)）`。tile 调度方式 `TileScheduler` 取 `SingleTileScheduler if const_expr(not self.is_causal or self.is_local) else SingleTileLPTScheduler`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L318)

<a id="rule-0407122294bc7"></a> `FlashAttentionForwardSm90.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L68)

<a id="rule-218c639b18147"></a> `FlashAttentionForwardSm90.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L69)

<a id="rule-a0b0250a37f9a"></a> `FlashAttentionForwardSm90._get_smem_layout_atom`。分支 `非（not self.mma_pv_is_rs）`。坐标布局 `sP_layout_atom` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L92)

<a id="rule-30ce6e1c9e08c"></a> `FlashAttentionForwardSm90._get_smem_layout_atom`。分支 `非（not self.mma_pv_is_rs）`。坐标布局 `sP_layout_atom` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L93)

<a id="rule-7f711f6d8aa2d"></a> `FlashAttentionForwardSm90.load`。warp 配置 `warp_idx_in_wg` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L651)

<a id="rule-2be79d38bb846"></a> `FlashAttentionForwardSm90.load`。warp 配置 `warp_idx_in_wg` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L660)

<a id="rule-39c435223bced"></a> `FlashAttentionForwardSm90.load`。分支 `is_load_warp；const_expr(not self.use_block_sparsity)`。块配置 `n_block` 取 `n_block_max - 1 if const_expr(self.use_tma_KV) else cutlass.max(n_block_max - 1, 0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L764)

<a id="rule-f5bb993df00ec"></a> `FlashAttentionForwardSm90.load`。分支 `is_load_warp；const_expr(not self.use_block_sparsity)`。块配置 `n_block` 取 `n_block_max - 1 if const_expr(self.use_tma_KV) else cutlass.max(n_block_max - 1, 0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L773)

<a id="rule-49f14aa6c5da2"></a> `FlashAttentionForwardSm90.load`。分支 `is_load_warp；const_expr(not self.use_block_sparsity)；is_kv_load_warp；const_expr(not self.intra_wg_overlap or not self.use_tma_KV)`。块配置 `n_block` 取 `n_block_max - 1 - i - 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L803)

<a id="rule-bc4765a7eb6ca"></a> `FlashAttentionForwardSm90.load`。分支 `is_load_warp；const_expr(not self.use_block_sparsity)；is_kv_load_warp；const_expr(not self.intra_wg_overlap or not self.use_tma_KV)`。块配置 `n_block` 取 `n_block_max - 1 - i - 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L812)

<a id="rule-d52f8d152727b"></a> `FlashAttentionForwardSm90.load`。分支 `is_load_warp；const_expr(not self.use_block_sparsity)；is_kv_load_warp；非（const_expr(not self.intra_wg_overlap or not self.use_tma_KV)）`。块配置 `n_block_prev` 取 `n_block_max - i - 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L826)

<a id="rule-a2c574f0e633c"></a> `FlashAttentionForwardSm90.load`。分支 `is_load_warp；const_expr(not self.use_block_sparsity)；is_kv_load_warp；非（const_expr(not self.intra_wg_overlap or not self.use_tma_KV)）`。块配置 `n_block_prev` 取 `n_block_max - i - 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L835)

<a id="rule-4819bed889b51"></a> `FlashAttentionForwardSm90.load`。分支 `is_load_warp；const_expr(not self.use_block_sparsity)；is_kv_load_warp；非（const_expr(not self.intra_wg_overlap or not self.use_tma_KV)）`。块配置 `n_block` 取 `n_block_prev - 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L827)

<a id="rule-901291659a1b7"></a> `FlashAttentionForwardSm90.load`。分支 `is_load_warp；const_expr(not self.use_block_sparsity)；is_kv_load_warp；非（const_expr(not self.intra_wg_overlap or not self.use_tma_KV)）`。块配置 `n_block` 取 `n_block_prev - 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L836)

<a id="rule-1c8fc4e04ee21"></a> `FlashAttentionForwardSm90.mma`。缩放项 `scores_scale` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L999)

<a id="rule-2eb26e23e5b46"></a> `FlashAttentionForwardSm90.mma`。缩放项 `scores_scale` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1010)

<a id="rule-4c160340a5acf"></a> `GemmSm90.__call__`。坐标布局 `self.c_layout` 取 `LayoutEnum.from_tensor(mC) if mC is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L409)

<a id="rule-77fdc054998a6"></a> `GemmSm90.__call__`。坐标布局 `self.d_layout` 取 `LayoutEnum.from_tensor(mD) if mD is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L408)

<a id="rule-e85690bf83cef"></a> `GemmSm90.__call__`。数据类型 `self.c_dtype` 取 `mC.element_type if mC is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L405)

<a id="rule-d11a1d049326a"></a> `GemmSm90.__call__`。数据类型 `self.d_dtype` 取 `mD.element_type if mD is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L404)

<a id="rule-1ff85a5ce54a5"></a> `GemmSm90.__init__`。tile 配置 `(tile_M, tile_N)` 取 `(self.cta_tile_shape_mnk[0], self.cta_tile_shape_mnk[1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L162)

<a id="rule-2e7c8639aa5a0"></a> `GemmSm90.__init__`。tile 配置 `self.epi_tile` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L254)

<a id="rule-23c1ca4a97b62"></a> `GemmSm90.__init__`。warp 数 `self.num_ab_load_warps` 取 `1 if not self.gather_A else 4`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L225)

<a id="rule-38119237b492a"></a> `GemmSm90.__init__`。warp 数 `self.num_epi_warps` 取 `(self.mma_warp_groups if not self.pingpong else 1) * 4`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L220)

<a id="rule-6557f2cf73b34"></a> `GemmSm90.__init__`。warp 配置 `self.ab_load_warp_id` 取 `self.mma_warp_groups * 4`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L226)

<a id="rule-23bd706ea276e"></a> `GemmSm90.__init__`。几何形状 `self.cta_tile_shape_mnk` 取 `tuple(tile_shape_mnk) if len(tile_shape_mnk) == 3 else (*tile_shape_mnk, 0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L159)

<a id="rule-c86a29c892682"></a> `GemmSm90.__init__`。参与组或分组 `self.mma_warp_groups` 取 `math.prod(self.atom_layout_mnk) * (1 if not self.pingpong else 2)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L213)

<a id="rule-138a924ee56c6"></a> `GemmSm90.__init__`。坐标布局 `self.a_smem_layout_staged` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L251)

<a id="rule-3985f2daa322a"></a> `GemmSm90.__init__`。坐标布局 `self.atom_layout_mnk` 取 `(atom_layout_m, atom_layout_n, 1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L203)

<a id="rule-a28f3d1538ade"></a> `GemmSm90.__init__`。坐标布局 `self.b_smem_layout_staged` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L252)

<a id="rule-b1c44eef1a7e9"></a> `GemmSm90.__init__`。坐标布局 `self.epi_smem_layout_staged` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L253)

<a id="rule-398f6aece8dba"></a> `GemmSm90.__init__`。线程布局 `regs_per_thread` 取 `math.prod(self.cta_tile_shape_mnk[:2]) // (math.prod(self.atom_layout_mnk) * self.num_threads_per_warp_group)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L228)

<a id="rule-bdbfea3958cbe"></a> `GemmSm90.__init__`。线程数 `self.num_threads_per_warp_group` 取 `128`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L217)

<a id="rule-3e0659e20a027"></a> `GemmSm90.__init__`。线程数 `self.threads_per_cta` 取 `(self.mma_warp_groups + 1) * self.num_threads_per_warp_group`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L218)

<a id="rule-e445d7dcbddff"></a> `GemmSm90.__init__`。分支 `not self.gather_A；self.mma_warp_groups == 3`。寄存器数 `(self.num_regs_load, self.num_regs_mma)` 取 `(32, 160)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L235)

<a id="rule-b5f6ae932181f"></a> `GemmSm90.__init__`。分支 `not self.gather_A；非（self.mma_warp_groups == 3）`。寄存器数 `(self.num_regs_load, self.num_regs_mma)` 取 `(40, 232) if not heavy_register_pressure else (24, 240)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L238)

<a id="rule-a70b3d7a98740"></a> `GemmSm90.__init__`。分支 `not self.pingpong；tile_M == 320`。坐标布局 `(atom_layout_m, atom_layout_n)` 取 `(1, 2)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L189)

<a id="rule-abc4d9bd9ecac"></a> `GemmSm90.__init__`。分支 `not self.pingpong；tile_M in [192, 320]`。tile 配置 `tile_N_max` 取 `256 if tile_M == 192 else 160`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L168)

<a id="rule-6876f39359688"></a> `GemmSm90.__init__`。分支 `not self.pingpong；非（tile_M == 320）；tile_M == 192；tile_N <= 128`。坐标布局 `(atom_layout_m, atom_layout_n)` 取 `(3, 1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L192)

<a id="rule-846b4818949f4"></a> `GemmSm90.__init__`。分支 `not self.pingpong；非（tile_M == 320）；tile_M == 192；非（tile_N <= 128）`。坐标布局 `(atom_layout_m, atom_layout_n)` 取 `(1, 2)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L194)

<a id="rule-606b480321e92"></a> `GemmSm90.__init__`。分支 `not self.pingpong；非（tile_M == 320）；非（tile_M == 192）`。坐标布局 `atom_layout_m` 取 `self.cta_tile_shape_mnk[0] // 64 if self.cta_tile_shape_mnk[0] < 256 else 2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L196)

<a id="rule-54a221721a923"></a> `GemmSm90.__init__`。分支 `not self.pingpong；非（tile_M == 320）；非（tile_M == 192）`。坐标布局 `atom_layout_n` 取 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L199)

<a id="rule-8ffb02fecff4c"></a> `GemmSm90.__init__`。分支 `非（not self.gather_A）；self.mma_warp_groups == 3`。寄存器数 `(self.num_regs_load, self.num_regs_mma)` 取 `(56, 152)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L243)

<a id="rule-afa89a6509556"></a> `GemmSm90.__init__`。分支 `非（not self.gather_A）；非（self.mma_warp_groups == 3）`。寄存器数 `(self.num_regs_load, self.num_regs_mma)` 取 `(56, 224)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L245)

<a id="rule-0e119e6fdc8d8"></a> `GemmSm90.__init__`。分支 `非（not self.pingpong）`。tile 配置 `tile_N_max` 取 `256 if tile_M == 64 else 208 if tile_M == 128 else 128`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L183)

<a id="rule-871001929e4c1"></a> `GemmSm90.__init__`。分支 `非（not self.pingpong）`。坐标布局 `(atom_layout_m, atom_layout_n)` 取 `(1, 1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L202)

<a id="rule-a632dd0876b5d"></a> `GemmSm90._make_smem_layouts`。坐标布局 `epi_c_smem_layout_staged` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1422)

<a id="rule-30a8ff7a1f5d7"></a> `GemmSm90._make_smem_layouts`。坐标布局 `epi_smem_layout_staged` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1416)

<a id="rule-dd86b0dcfb5a6"></a> `GemmSm90._setup_tiled_mma`。tile 配置 `tile_k` 取 `self.cta_tile_shape_mnk[2] if self.cta_tile_shape_mnk[2] > 0 else mma_inst_shape_k * 4`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L290)

<a id="rule-89d2e63fa1c98"></a> `GemmSm90._setup_tiled_mma`。几何形状 `self.cta_tile_shape_mnk` 取 `(self.cta_tile_shape_mnk[0], self.cta_tile_shape_mnk[1], tile_k)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L297)

<a id="rule-23215a50c7f24"></a> `GemmSm90.epi_retile_acc`。几何形状 `epi_acc_shape` 取 `(acc_reshaped.shape[0], *cute.ceil_div(acc_reshaped.shape[1:], self.epi_tile_shape))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1130)

<a id="rule-71dc438dd030c"></a> `GemmSm90.epilog_smem_store_and_partition`。几何形状 `sD_shape` 取 `sD.shape[:2] if sD is not None else self.epi_tile`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1173)

<a id="rule-393c0213ab99f"></a> `GemmSm90.kernel`。分支 `warp_idx < self.ab_load_warp_id`。坐标布局 `d_dtype_for_layout` 取 `self.d_dtype if self.d_dtype is not None else cutlass.BFloat16`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L872)

<a id="rule-36355f7a2f479"></a> `GemmSm90.kernel`。分支 `warp_idx < self.ab_load_warp_id；非（const_expr(has_C)）`。tile 配置 `(tiled_copy_s2r, tSR_sC, tRS_rC, tSR_rC)` 取 `(None, None, None, None)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L884)

<a id="rule-91fc5565e7689"></a> `GemmSm90.load_AB_gather_A`。分支 `0 < k_tile_cnt`。tile 配置 `k_tile` 取 `k_tile_cnt - 1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L996)

<a id="rule-133de235edac4"></a> `GemmSm90.mma`。MMA 组织 `k_pipe_mmas` 取 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1071)

<a id="rule-7976e483517d9"></a> `GemmSm90.pingpong_barrier_arrive`。屏障 `barrier` 取 `NamedBarrierGemm.MmaWG0 if stage == 'mma' else NamedBarrierGemm.EpiWG0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1206)

<a id="rule-5b9d7683776da"></a> `GemmSm90.pingpong_barrier_sync`。屏障 `barrier` 取 `NamedBarrierGemm.MmaWG0 if stage == 'mma' else NamedBarrierGemm.EpiWG0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1198)

<a id="rule-863ede44b8342"></a> `_check_fwd_config`。tile 配置 `tile_m` 取 `num_wg * 64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm90_config_search.py#L262)

<a id="rule-30fc93996a72b"></a> `_check_mma`。坐标布局 `atom_layout_n` 取 `num_wg // atom_layout_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm90_config_search.py#L38)

<a id="rule-6bf4398a488fe"></a> `_check_mma`。分支 `swap_AB`。坐标布局 `atom_layout_m` 取 `num_wg // atom_layout_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm90_config_search.py#L37)

<a id="rule-9eb4fb26b66e0"></a> `_ffpa_attn_backward_sm90`。分支 `cu_seqlens_q is not None`。几何形状 `lse_shape` 取 `(num_head, total_q)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm90.py#L229)

<a id="rule-d53d585b2f98f"></a> `_ffpa_attn_backward_sm90`。分支 `cu_seqlens_q is not None`。几何形状 `out_shape` 取 `(total_q, num_head, head_dim_v)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm90.py#L228)

<a id="rule-4e36c1f579cd8"></a> `_ffpa_attn_backward_sm90`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm90.py#L240)

<a id="rule-af47e7d0deeb9"></a> `_ffpa_attn_backward_sm90`。分支 `非（cu_seqlens_q is not None）`。几何形状 `lse_shape` 取 `(batch_size, num_head, seqlen_q)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm90.py#L232)

<a id="rule-a9b49ff6ed4d3"></a> `_ffpa_attn_backward_sm90`。分支 `非（cu_seqlens_q is not None）`。几何形状 `out_shape` 取 `(batch_size, seqlen_q, num_head, head_dim_v)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm90.py#L231)

<a id="rule-ddcef7c7becdf"></a> `_ffpa_attn_forward_sm90`。几何形状 `lse_shape` 取 `(batch_size, num_head, seqlen_q) if cu_seqlens_q is None else (num_head, total_q)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_fwd_sm90.py#L109)

<a id="rule-6f5398cb0e001"></a> `_ffpa_attn_forward_sm90`。几何形状 `q_batch_seqlen_shape` 取 `(batch_size, seqlen_q) if cu_seqlens_q is None else (total_q,)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_fwd_sm90.py#L107)

<a id="rule-a4ae8bb31bcdb"></a> `_ffpa_attn_forward_sm90`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_fwd_sm90.py#L98)

[返回SM90 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-907c823e8)
