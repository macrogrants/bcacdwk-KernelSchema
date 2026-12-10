# cute.make_copy_atom · 调用时的参数与作用域（3）

把拷贝操作与元素表示绑定成 copy atom。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-351d486a3898d1"></a> `FlashAttentionForwardCombine._setup_attributes`：`cute.nvgpu.CopyUniversalOp()`，`Float32`。 [flash_fwd_combine.py 第 165 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L165)

<a id="args-512839f9b46323"></a> `FlashAttentionForwardCombine._setup_attributes`：`cute.nvgpu.CopyUniversalOp()`，`self.dtype`，`num_bits_per_copy=async_copy_elems * self.dtype.width`。 [flash_fwd_combine.py 第 112 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L112)

<a id="args-cc8745fd7b8cf5"></a> `FlashAttentionForwardSm100.__call__`：`cute.nvgpu.CopyUniversalOp()`，`self.o_dtype`，`num_bits_per_copy=universal_copy_bits`。 [flash_fwd_sm100.py 第 660 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L660)

<a id="args-257dd78cbbc382"></a> `FlashAttentionForwardSm100.correction_loop`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(1))`，`self.qk_acc_dtype`。 [flash_fwd_sm100.py 第 2519 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2519)

<a id="args-57903d4e4e8025"></a> `FlashAttentionForwardSm100.correction_rescale`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(corr_tile_size))`，`self.pv_acc_dtype`。 [flash_fwd_sm100.py 第 2844 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2844)

<a id="args-a57bdc060bc874"></a> `FlashAttentionForwardSm100.correction_rescale`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(corr_tile_size))`，`self.pv_acc_dtype`。 [flash_fwd_sm100.py 第 2848 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2848)

<a id="args-3eafa437f3651b"></a> `FlashAttentionForwardSm100.softmax_loop`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(32))`，`self.qk_acc_dtype`。 [flash_fwd_sm100.py 第 1980 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1980)

<a id="args-7bf53d3a759fdd"></a> `FlashAttentionForwardSm100.softmax_loop`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(1))`，`Float32`。 [flash_fwd_sm100.py 第 1986 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1986)

<a id="args-fb77b42cd4a58a"></a> `FlashAttentionForwardSm100.softmax_loop`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(16))`，`Float32`。 [flash_fwd_sm100.py 第 1993 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1993)

<a id="args-0f21827a25923e"></a> `FlashAttentionForwardSm100.softmax_loop`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(8 if const_expr(self.q_dtype.width == 8) else 16))`，`Float32`。 [flash_fwd_sm100.py 第 1936 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1936)

<a id="args-3c56e0be468bf3"></a> `FlashAttentionForwardSm100Simple.__call__`：`cute.nvgpu.CopyUniversalOp()`，`self.o_dtype`，`num_bits_per_copy=universal_copy_bits`。 [flash_fwd_sm100_trace.py 第 454 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L454)

<a id="args-a428eb8c0cdeea"></a> `FlashAttentionForwardSm100Simple.correction_loop`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(1))`，`self.qk_acc_dtype`。 [flash_fwd_sm100_trace.py 第 1962 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1962)

<a id="args-ad350842e0d330"></a> `FlashAttentionForwardSm100Simple.correction_rescale`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(corr_tile_size))`，`self.pv_acc_dtype`。 [flash_fwd_sm100_trace.py 第 2183 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2183)

<a id="args-328fd43e812eaf"></a> `FlashAttentionForwardSm100Simple.correction_rescale`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(corr_tile_size))`，`self.pv_acc_dtype`。 [flash_fwd_sm100_trace.py 第 2187 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2187)

<a id="args-192ffe1e17582f"></a> `FlashAttentionForwardSm100Simple.softmax_loop`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(32))`，`self.qk_acc_dtype`。 [flash_fwd_sm100_trace.py 第 1616 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1616)

<a id="args-5aee5155fb0cc7"></a> `FlashAttentionForwardSm100Simple.softmax_loop`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(1))`，`Float32`。 [flash_fwd_sm100_trace.py 第 1623 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1623)

<a id="args-0f00f48688323e"></a> `FlashAttentionForwardSm100Simple.softmax_loop`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(16))`，`Float32`。 [flash_fwd_sm100_trace.py 第 1631 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1631)

<a id="args-f9cea6a442f041"></a> `FlashAttentionForwardSm80.kernel`：`warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`self.dtype`。 [flash_fwd.py 第 868 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L868)

<a id="args-6f24d78631ede5"></a> `FlashAttentionForwardSm80.kernel`：`warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`self.dtype`。 [flash_fwd.py 第 872 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L872)

<a id="args-c3a9c0f3ba0f63"></a> `FlashAttentionMLAForwardSm100.__call__`：`cute.nvgpu.CopyUniversalOp()`，`self.dtype_O`，`num_bits_per_copy=universal_copy_bits`。 [flash_fwd_mla_sm100.py 第 617 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L617)

<a id="args-97bb4b79ab6254"></a> `FlashAttentionMLAForwardSm100.correction_loop`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(corr_tile_size))`，`self.dtype_acc`。 [flash_fwd_mla_sm100.py 第 2919 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2919)

<a id="args-f10af28f6d1072"></a> `FlashAttentionMLAForwardSm100.correction_loop`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(corr_tile_size))`，`self.dtype_acc`。 [flash_fwd_mla_sm100.py 第 2923 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2923)

<a id="args-2f0ad1039fea0a"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：`cute.nvgpu.CopyUniversalOp()`，`self.dtype_P`，`num_bits_per_copy=universal_copy_bits`。 [flash_fwd_mla_sm100.py 第 2541 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2541)

<a id="args-276882736ed0ef"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(32))`，`self.dtype_acc`。 [flash_fwd_mla_sm100.py 第 2525 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2525)

<a id="args-3990e738483777"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`smem_load_op`，`self.dtype`。 [flash_bwd_mla_sm100.py 第 1791 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1791)

<a id="args-2b880fab535cb5"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`smem_store_op`，`self.dtype`。 [flash_bwd_mla_sm100.py 第 1792 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1792)

<a id="args-838a4d271a8d1b"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`tcgen05.copy.Ld16x256bOp(tcgen05.copy.Repetition(tmem_rep))`，`self.dtype_acc`。 [flash_bwd_mla_sm100.py 第 1771 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1771)

<a id="args-0aa58f11db8475"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(32))`，`self.dtype_acc`。 [flash_bwd_mla_sm100.py 第 2005 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2005)

<a id="args-7a7f0468c25214"></a> `FlashAttentionSparseMLABackwardSm100.load`：`cpasync.CopyBulkG2SOp()`，`Float32`。 [flash_bwd_mla_sm100.py 第 1333 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1333)

<a id="args-41cb5e9ab9a5c4"></a> `FusedAddRMSNormKernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`mX.element_type`，`num_bits_per_copy=copy_bits`。 [fused_add_rmsnorm.py 第 302 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L302)

<a id="args-a9eae0664ee27d"></a> `FusedAddRMSNormKernel.kernel`：`cute.nvgpu.cpasync.CopyG2SOp()`，`mX.element_type`，`num_bits_per_copy=copy_bits`。 [fused_add_rmsnorm.py 第 314 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L314)

<a id="args-97828f388da7e4"></a> `FusedAddRMSNormQuantKernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`mX.element_type`，`num_bits_per_copy=copy_bits`。 [fused_add_rmsnorm.py 第 624 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L624)

<a id="args-036b3fa4b3c6dc"></a> `FusedAddRMSNormQuantKernel.kernel`：`cute.nvgpu.cpasync.CopyG2SOp()`，`mX.element_type`，`num_bits_per_copy=copy_bits`。 [fused_add_rmsnorm.py 第 636 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L636)

<a id="args-7331ca50c611b7"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(num_matrices=4, transpose=False)`，`mat_32x32.element_type`。 [gated_delta_net_chunked.py 第 2764 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2764)

<a id="args-07cabf219f8534"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(num_matrices=4, transpose=True)`，`mat_32x32.element_type`。 [gated_delta_net_chunked.py 第 2771 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2771)

<a id="args-cc0ea524781220"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：`cute.nvgpu.warp.StMatrix8x8x16bOp(num_matrices=4, transpose=False)`，`mat_32x32.element_type`。 [gated_delta_net_chunked.py 第 2785 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2785)

<a id="args-3fad479edcf375"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(num_matrices=4, transpose=False)`，`mat_64x64.element_type`。 [gated_delta_net_chunked.py 第 2855 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2855)

<a id="args-599f916e6dda15"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(num_matrices=4, transpose=True)`，`mat_64x64.element_type`。 [gated_delta_net_chunked.py 第 2862 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2862)

<a id="args-54a1590e133bea"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：`cute.nvgpu.warp.StMatrix8x8x16bOp(num_matrices=4, transpose=False)`，`mat_64x64.element_type`。 [gated_delta_net_chunked.py 第 2876 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2876)

<a id="args-9be92402d413b6"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(num_matrices=1, transpose=False)`，`mat_16x16.element_type`。 [gated_delta_net_chunked.py 第 2655 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2655)

<a id="args-80b4c46a95e666"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(num_matrices=1, transpose=True)`，`mat_16x16.element_type`。 [gated_delta_net_chunked.py 第 2662 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2662)

<a id="args-414d537baa8bdd"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`cute.nvgpu.warp.StMatrix8x8x16bOp(num_matrices=1, transpose=False)`，`mat_16x16.element_type`。 [gated_delta_net_chunked.py 第 2676 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2676)

<a id="args-0b962119d91037"></a> `GatedDeltaNetChunkedKernel._load_initial_state`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(32))`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 2967 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2967)

<a id="args-4cd2b5c932944d"></a> `GatedDeltaNetChunkedKernel._store_final_state`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(32))`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 3055 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3055)

<a id="args-de51c1e11d6ac0"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(num_matrices=4, transpose=False)`，`self.io_dtype`。 [gated_delta_net_chunked.py 第 2329 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2329)

<a id="args-248af7378d11be"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`cute.nvgpu.warp.StMatrix8x8x16bOp(num_matrices=4, transpose=False)`，`self.io_dtype`。 [gated_delta_net_chunked.py 第 2320 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2320)

<a id="args-96800f16df1795"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`tcgen05.copy.Ld16x256bOp(tcgen05.copy.Repetition(8))`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 2303 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2303)

<a id="args-bc6cb8cc1c8108"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(num_matrices=4, transpose=True)`，`self.io_dtype`。 [gated_delta_net_chunked.py 第 3308 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3308)

<a id="args-9676894f2eb06d"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`cute.nvgpu.warp.StMatrix8x8x16bOp(num_matrices=4, transpose=True)`，`self.io_dtype`。 [gated_delta_net_chunked.py 第 3327 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3327)

<a id="args-849e6860fad251"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tcgen05.copy.Ld16x256bOp(tcgen05.copy.Repetition(8))`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 3233 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3233)

<a id="args-edebe464792fab"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(32))`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 3172 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3172)

<a id="args-07a1dca2a64e94"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tcgen05.copy.St16x128bOp(tcgen05.copy.Repetition(8))`，`self.io_dtype`。 [gated_delta_net_chunked.py 第 3258 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3258)

<a id="args-5e976fb097b731"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tcgen05.copy.St16x256bOp(tcgen05.copy.Repetition(8))`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 3288 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3288)

<a id="args-3bc83ed9682736"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(16))`，`self.io_dtype`。 [gated_delta_net_chunked.py 第 3203 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3203)

<a id="args-37019a9768a466"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(32))`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 3175 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3175)

<a id="args-d41f0084139522"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`cute.nvgpu.CopyUniversalOp()`，`cutlass.Float32`，`num_bits_per_copy=32`。 [gated_delta_net_chunked.py 第 1846 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1846)

<a id="args-692ab8ae34712b"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`cute.nvgpu.cpasync.CopyG2SOp(cache_mode=cute.nvgpu.cpasync.LoadCacheMode.ALWAYS)`，`cutlass.Float32`，`num_bits_per_copy=32`。 [gated_delta_net_chunked.py 第 1854 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1854)

<a id="args-2883851561851e"></a> `GemmSm100.epilog_smem_load_and_partition`：`op`，`dtype`。 [gemm_sm100.py 第 2092 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2092)

<a id="args-58f7c6e9b03995"></a> `GemmSm120.kernel`：`warp.LdMatrix8x8x16bOp(self.a_layout.is_m_major_a(), 4)`，`self.a_dtype`。 [gemm_sm120.py 第 372 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L372)

<a id="args-325dc45968cd4e"></a> `GemmSm120.kernel`：`warp.LdMatrix8x8x16bOp(self.b_layout.is_n_major_b(), 4)`，`self.b_dtype`。 [gemm_sm120.py 第 376 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L376)

<a id="args-1e05225c90caba"></a> `GemmSm90.epilog_smem_copy_atom`：`warp.StMatrix8x8x16bOp(self.d_layout.is_m_major_c() if self.d_layout is not None else False, num_matrices=4 if self.epi_tile[1] % 16 == 0 else 2)`，`Float16`。 [gemm_sm90.py 第 1143 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1143)

<a id="args-e9a248eee52922"></a> `GemmTmaBase._make_gmem_tiled_copy_A`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.GLOBAL)`，`dtype`，`num_bits_per_copy=copy_bits`。 [gemm_base.py 第 539 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L539)

<a id="args-f6adf7640f1b96"></a> `GroupedQueryAttentionDecode.decode`：`tmem_load_op_l`，`acc_dtype`。 [gqa_decode.py 第 1205 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1205)

<a id="args-0db8fceffe2e99"></a> `GroupedQueryAttentionDecode.decode`：`tmem_load_op_o`，`acc_dtype`。 [gqa_decode.py 第 1373 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1373)

<a id="args-9dd7664615bf2e"></a> `GroupedQueryAttentionDecode.decode`：`tmem_load_op_s`，`acc_dtype`。 [gqa_decode.py 第 1188 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1188)

[返回cute.make_copy_atom 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
