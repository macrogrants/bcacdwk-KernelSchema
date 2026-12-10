# SM100 · 内核配置如何取值（34）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9f0097401a8fe"></a> `KernelTemplate`。线程数 `NUM_THREADS` 取 `128*4`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/config.h#L56)

<a id="rule-d8d583e3489e4"></a> `KernelTemplate`。线程数 `NUM_THREADS` 取 `256 + 128 + 128`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/config.h#L39)

<a id="rule-d4a7a979f7420"></a> `KernelTemplate`。线程数 `NUM_WORKER_THREADS` 取 `IS_PREFILL ? (128 + 4 + (B_TOPK/8) + 1 + 128)*2 + 1 : (128 + 128 + 1 + 32 + 2 + 128)*2`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/config.h#L57)

<a id="rule-ca8ad5f32fe31"></a> `KernelTemplate`。缩放项 `NUM_SCALES_EACH_TOKEN` 取 `8`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/config.h#L68)

<a id="rule-e2e08bf212c28"></a> `KernelTemplate`。缩放项 `NUM_SCALES_EACH_TOKEN` 取 `MODEL_TYPE == ModelType::V32 ? 4 : 8`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L40)

<a id="rule-ec3325ea6c156"></a> `KernelTemplate::barrier_ids`。warp 配置 `WG2_WARP02_SYNC` 取 `2`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/config.h#L129)

<a id="rule-3bc585a7bb105"></a> `KernelTemplate::barrier_ids`。warp 配置 `WG2_WARP13_SYNC` 取 `3`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/config.h#L130)

<a id="rule-5aadf5d708429"></a> `LinearAttentionChunkwise.__call__`。tile 配置 `self.epi_tile` 取 `(self.vp_mma_tiler[0], self.vp_mma_tiler[1])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L432)

<a id="rule-9f8cc6cf572ad"></a> `LinearAttentionChunkwise.__call__`。tile 配置 `self.qk_epi_tile` 取 `(self.qk_mma_tiler[0], self.qk_mma_tiler[1])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L433)

<a id="rule-687730ae363fc"></a> `LinearAttentionChunkwise.__init__`。cluster 配置 `self.cluster_shape_mnk` 取 `(1, 1, 1)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L142)

<a id="rule-639f79f7c2a09"></a> `LinearAttentionChunkwise.__init__`。tile 配置 `self.kv_mma_tiler` 取 `(D, D, C)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L135)

<a id="rule-b73b4faee4f64"></a> `LinearAttentionChunkwise.__init__`。tile 配置 `self.qk_mma_tiler` 取 `(C, C, D)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L131)

<a id="rule-040b0221cdfd5"></a> `LinearAttentionChunkwise.__init__`。tile 配置 `self.sq_mma_tiler` 取 `(D, C, D)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L139)

<a id="rule-8cd5a6e36844f"></a> `LinearAttentionChunkwise.__init__`。tile 配置 `self.vp_mma_tiler` 取 `(D, C, C)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L133)

<a id="rule-43554945125ea"></a> `LinearAttentionChunkwise.__init__`。warp 数 `self.num_compute_warps` 取 `4`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L119)

<a id="rule-18fdca1764fd3"></a> `LinearAttentionChunkwise.__init__`。warp 数 `self.num_correction_warps` 取 `4`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L120)

<a id="rule-3c4d90c98aa39"></a> `LinearAttentionChunkwise.__init__`。warp 数 `self.num_load_warps` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L118)

<a id="rule-cfdae507a779d"></a> `LinearAttentionChunkwise.__init__`。warp 配置 `self.cuda_warp_ids` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L144)

<a id="rule-e4d0a22c90828"></a> `LinearAttentionChunkwise.__init__`。warp 配置 `self.epilogue_warp_id` 取 `6`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L147)

<a id="rule-ea8c7d64edd3a"></a> `LinearAttentionChunkwise.__init__`。warp 配置 `self.load_warp_id` 取 `5`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L146)

<a id="rule-cfcc5696cc25e"></a> `LinearAttentionChunkwise.__init__`。warp 配置 `self.mma_warp_id` 取 `4`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L145)

<a id="rule-be375de8056bb"></a> `LinearAttentionChunkwise.__init__`。线程数 `self.threads_per_cta` 取 `self.threads_per_warp * len((*self.cuda_warp_ids, self.mma_warp_id, self.load_warp_id, self.epilogue_warp_id))`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L151)

<a id="rule-015665fc0b0a7"></a> `LinearAttentionChunkwise.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L121)

<a id="rule-b6e945475f2a5"></a> `LinearAttentionChunkwise.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L150)

<a id="rule-80b736e287b55"></a> `LinearAttentionChunkwise.kernel`。tile 配置 `kv_mma_tiler2` 取 `(self.kv_mma_tiler[0], self.kv_mma_tiler[1] // 2, self.kv_mma_tiler[2])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L928)

<a id="rule-07dc1f5104802"></a> `LinearAttentionChunkwise.kernel`。warp 数 `self.num_regs_epilogue_warps` 取 `24`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L876)

<a id="rule-af2af80ffecbe"></a> `LinearAttentionChunkwise.kernel`。寄存器数 `self.num_regs_cuda` 取 `160`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L878)

<a id="rule-85835a3e7afd6"></a> `LinearAttentionChunkwise.kernel`。寄存器数 `self.num_regs_mma` 取 `24`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L877)

<a id="rule-0d7a07bfbeb1a"></a> `LinearAttentionChunkwiseDecay.__call__`。tile 配置 `self.epi_tile` 取 `(self.vp_mma_tiler[0], self.vp_mma_tiler[1])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L518)

<a id="rule-7e1c298c81eed"></a> `LinearAttentionChunkwiseDecay.__call__`。tile 配置 `self.qk_epi_tile` 取 `(self.qk_mma_tiler[0], self.qk_mma_tiler[1])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L519)

<a id="rule-76db66e4ad9c6"></a> `LinearAttentionChunkwiseDecay.__init__`。cluster 配置 `self.cluster_shape_mnk` 取 `(1, 1, 1)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L175)

<a id="rule-1150dfd05561b"></a> `LinearAttentionChunkwiseDecay.__init__`。tile 配置 `self.kv_mma_tiler` 取 `(D, D, C)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L168)

<a id="rule-9059175853369"></a> `LinearAttentionChunkwiseDecay.__init__`。tile 配置 `self.qk_mma_tiler` 取 `(C, C, D)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L164)

<a id="rule-3ef2fbd61a587"></a> `LinearAttentionChunkwiseDecay.__init__`。tile 配置 `self.sq_mma_tiler` 取 `(D, C, D)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L172)

<a id="rule-5eb4f4384ac08"></a> `LinearAttentionChunkwiseDecay.__init__`。tile 配置 `self.vp_mma_tiler` 取 `(D, C, C)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L166)

<a id="rule-e3829eaa7c938"></a> `LinearAttentionChunkwiseDecay.__init__`。warp 数 `self.num_compute_warps` 取 `4`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L155)

<a id="rule-a489037886da2"></a> `LinearAttentionChunkwiseDecay.__init__`。warp 数 `self.num_correction_warps` 取 `4`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L156)

<a id="rule-b4a736cad1632"></a> `LinearAttentionChunkwiseDecay.__init__`。warp 数 `self.num_load_warps` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L154)

<a id="rule-ec39ca62374b6"></a> `LinearAttentionChunkwiseDecay.__init__`。warp 配置 `self.cuda_warp_ids` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L177)

<a id="rule-f125b54d267db"></a> `LinearAttentionChunkwiseDecay.__init__`。warp 配置 `self.empty_warp_id` 取 `7`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L181)

<a id="rule-4f7eb6ed8c6b7"></a> `LinearAttentionChunkwiseDecay.__init__`。warp 配置 `self.epilogue_warp_id` 取 `6`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L180)

<a id="rule-c3bc3455a2ee9"></a> `LinearAttentionChunkwiseDecay.__init__`。warp 配置 `self.load_warp_id` 取 `5`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L179)

<a id="rule-9f393fa104fd9"></a> `LinearAttentionChunkwiseDecay.__init__`。warp 配置 `self.mma_warp_id` 取 `4`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L178)

<a id="rule-f7f8ec259c599"></a> `LinearAttentionChunkwiseDecay.__init__`。线程数 `self.threads_per_cta` 取 `self.threads_per_warp * len((*self.cuda_warp_ids, self.mma_warp_id, self.load_warp_id, self.epilogue_warp_id, self.empty_warp_id))`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L184)

<a id="rule-9d4eeea57151e"></a> `LinearAttentionChunkwiseDecay.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L157)

<a id="rule-ea966510c3fec"></a> `LinearAttentionChunkwiseDecay.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L183)

<a id="rule-51221650f9c3b"></a> `LinearAttentionChunkwiseDecay.kernel`。tile 配置 `k_s2r_tiler_half` 取 `(_C, _C, HALF_D)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1153)

<a id="rule-3786bf9170f53"></a> `LinearAttentionChunkwiseDecay.kernel`。tile 配置 `kv_mma_tiler2` 取 `(self.kv_mma_tiler[0], self.kv_mma_tiler[1] // 2, self.kv_mma_tiler[2])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1101)

<a id="rule-ace4178ec75e3"></a> `LinearAttentionChunkwiseDecay.kernel`。几何形状 `k_shape_half` 取 `(_C, HALF_D)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1212)

<a id="rule-7da7e939931e7"></a> `LinearAttentionChunkwiseDecay.kernel`。寄存器数 `self.num_regs_cuda` 取 `256`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1000)

<a id="rule-14af6c05725a3"></a> `LinearAttentionChunkwiseDecay.kernel`。分支 `非（warp_idx == self.load_warp_id）；warp_idx == self.mma_warp_id；cutlass.const_expr(self.is_varlen and self.persistent)`。MMA 组织 `bidx_mma` 取 `work_idx // H`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1387)

<a id="rule-31ddd7b23d0b4"></a> `LinearAttentionChunkwiseDecay.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；warp_idx in self.cuda_warp_ids；cutlass.const_expr(self.has_initial_state)`。步幅 `_SMEM_STRIDE` 取 `_D + _PAD`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1724)

<a id="rule-dbde9b1366310"></a> `LinearAttentionChunkwiseDecay.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；warp_idx in self.cuda_warp_ids；cutlass.const_expr(self.has_initial_state)`。线程布局 `_COLS_PER_THREAD` 取 `_D // _VEC`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1726)

<a id="rule-fe88f7cee8c73"></a> `LinearAttentionChunkwiseDecay.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；warp_idx in self.cuda_warp_ids；cutlass.const_expr(self.has_initial_state)`。线程数 `_CE_THREADS` 取 `self.threads_per_warp * len(self.cuda_warp_ids)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1725)

<a id="rule-d485c8d4542f1"></a> `LinearAttentionChunkwiseDecay.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；warp_idx in self.cuda_warp_ids；cutlass.const_expr(self.output_final_state)`。步幅 `_SMEM_STRIDE` 取 `_D + _PAD`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1935)

<a id="rule-e7f23174158e5"></a> `LinearAttentionChunkwiseDecay.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；warp_idx in self.cuda_warp_ids；cutlass.const_expr(self.output_final_state)`。线程布局 `_COLS_PER_THREAD` 取 `_D // _VEC`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1937)

<a id="rule-e5eecd5e79a11"></a> `LinearAttentionChunkwiseDecay.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；warp_idx in self.cuda_warp_ids；cutlass.const_expr(self.output_final_state)`。线程数 `_CE_THREADS` 取 `self.threads_per_warp * len(self.cuda_warp_ids)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1936)

<a id="rule-da1d196cab203"></a> `LinearAttentionChunkwiseDecay.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；非（warp_idx in self.cuda_warp_ids）；warp_idx == self.epilogue_warp_id；cutlass.const_expr(self.is_varlen)；非（remaining >= C）`。步幅 `o_stride_c` 取 `D * H`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2091)

<a id="rule-6cebc28487a3c"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L597)

<a id="rule-6bf26be14602d"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L736)

<a id="rule-c43c2b9529c00"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L427)

<a id="rule-68bca0094787a"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L539)

<a id="rule-e22ec2816e7f6"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L597)

<a id="rule-08acc05fdf67c"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L597)

<a id="rule-e6c3dae21693e"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L600)

<a id="rule-3f0e96cade99f"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L599)

<a id="rule-eb781ecd8d863"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L736)

<a id="rule-d23e8cefa6dcd"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L736)

<a id="rule-7ea1382e5ff07"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L739)

<a id="rule-387bb922c41c6"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L430)

<a id="rule-ec371c227a9cd"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L428)

<a id="rule-0b395c0ffe6b5"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L427)

<a id="rule-9eb04ba4c7f95"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L542)

<a id="rule-4c98feb5dbac0"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L539)

<a id="rule-55f8dd02873d0"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L598)

<a id="rule-7ffb34ce2e01f"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L737)

<a id="rule-9f39a1aa9a408"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L428)

<a id="rule-b98a126ce644a"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L540)

<a id="rule-975b124c543d1"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L598)

<a id="rule-00b64d6208a8e"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L598)

<a id="rule-c86cb12f74a7b"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L601)

<a id="rule-209a43fa5b35e"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L600)

<a id="rule-4667ae6afc51e"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L737)

<a id="rule-dd05a86c3e370"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L737)

<a id="rule-7a5be5e251004"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L740)

<a id="rule-47a31c778e695"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L431)

<a id="rule-02bdaa9890cb3"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L429)

<a id="rule-3dbeb8b02e80a"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L428)

<a id="rule-4cc12c9be21d0"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L543)

<a id="rule-72de323f343fd"></a> `LoadParams::MmaParams::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L540)

<a id="rule-452239a2b636d"></a> `MmaParams::AccumTransformParams::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L561)

<a id="rule-49cf1b4075466"></a> `MmaParams::AccumTransformParams::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L561)

<a id="rule-5f233803bca47"></a> `MmaParams::AccumTransformParams::can_implement`。对齐要求 `tma_alignment_bits_A` 取 `cutlass::detail::get_input_alignment_bits<ElementA, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L564)

<a id="rule-2caf4923bf001"></a> `MmaParams::AccumTransformParams::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L562)

<a id="rule-c50df8876d17e"></a> `MmaParams::AccumTransformParams::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L562)

<a id="rule-690fd35d04985"></a> `MmaParams::AccumTransformParams::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L565)

<a id="rule-74d7ec6701dcf"></a> `PersistentTileSchedulerSm100`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_tile_scheduler.hpp#L70)

<a id="rule-bcbf8c837617a"></a> `PersistentTileSchedulerSm100`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler.hpp#L71)

<a id="rule-de3821e0ac877"></a> `PersistentTileSchedulerSm100`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_tile_scheduler.hpp#L70)

<a id="rule-20a8d59012d36"></a> `PersistentTileSchedulerSm100`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_tile_scheduler.hpp#L70)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
