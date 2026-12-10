# SM100 · 读具名调用的输入

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-95dc8c0b46b199"></a> `cute.arch.block_dim`。读取执行坐标或选择执行者；warp leader 与整个参与 warp 的集体操作需分别核对。。本调用没有显式数据实参。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2806 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2806)

<a id="read-d4031ba0b620ae"></a> `cute.arch.make_warp_uniform`。将值以 warp 一致形式供后续运算使用。实际传入 `cute.arch.warp_idx()`。 [flash_fwd_sm100.py 第 901 行等 6 处](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L901)

<a id="read-061817552a8ec3"></a> `cute.arch.make_warp_uniform`。将值以 warp 一致形式供后续运算使用。实际传入 `cute.arch.warp_idx()`。 [flash_fwd_sm100_trace.py 第 651 行等 7 处](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L651)

<a id="read-a1c3f2ef49bcd5"></a> `cute.arch.make_warp_uniform`。将值以 warp 一致形式供后续运算使用。实际传入 `cute.arch.warp_idx()`。 [flash_fwd_sm100.py 第 852 行等 6 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L852)

<a id="read-73abc3907d08aa"></a> `cute.arch.make_warp_uniform`。将值以 warp 一致形式供后续运算使用。实际传入 `cute.arch.warp_idx()`。 [flash_fwd_sm100_simple.py 第 639 行等 7 处](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L639)

<a id="read-65e25f102c308d"></a> `cute.arch.make_warp_uniform`。将值以 warp 一致形式供后续运算使用。实际传入 `cute.arch.warp_idx()`。 [flash_fwd_sm100.py 第 747 行等 6 处](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L747)

<a id="read-308a147f1cd547"></a> `cute.arch.make_warp_uniform`。将值以 warp 一致形式供后续运算使用。实际传入 `cute.arch.warp_idx()`。 将值以 warp 一致形式供后续运算使用。实际传入 `cute.arch.block_idx_in_cluster()`。 [flash_fwd_mla_sm100.py 第 805 行等 8 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L805)

<a id="read-62557f4e20f037"></a> `cute.arch.make_warp_uniform`。将值以 warp 一致形式供后续运算使用。实际传入 `cute.arch.warp_idx()`。 将值以 warp 一致形式供后续运算使用。实际传入 `cute.arch.block_idx_in_cluster()`。 [flash_bwd_mla_sm100.py 第 697 行等 9 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L697)

<a id="read-17bb62538d1fd5"></a> `cute.arch.thread_idx`。读取线程在 CTA 的坐标。本调用没有显式数据实参。 [flash_fwd_mla_sm100.py 第 1245 行等 4 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1245)

<a id="read-12e7f27502b81f"></a> `cute.arch.thread_idx`。读取线程在 CTA 的坐标。本调用没有显式数据实参。 [flash_fwd_sm100.py 第 1347 行等 5 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1347)

<a id="read-e10a5c772ad661"></a> `cute.arch.thread_idx`。读取线程在 CTA 的坐标。本调用没有显式数据实参。 [flash_bwd_mla_sm100.py 第 1080 行等 4 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1080)

<a id="read-57ddc99608e59d"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 626 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L626)

<a id="read-01bfe374461a09"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [flash_fwd_sm100.py 第 901 行等 6 处](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L901)

<a id="read-19025a0c2260ab"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [flash_fwd_sm100_trace.py 第 651 行等 7 处](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L651)

<a id="read-d9f790c95f174b"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [linear_attn_sm100.py 第 721 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L721)

<a id="read-6fdd63d60bd3fd"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [flash_fwd_mla_sm100.py 第 805 行等 4 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L805)

<a id="read-b49a7ed658b9db"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [flash_bwd_sm100.py 第 1083 行等 4 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1083)

<a id="read-c7885360002eba"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [gemm_sm100.py 第 898 行等 3 处](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L898)

<a id="read-9e1beee8a376ca"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 843 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L843)

<a id="read-378ae259bac1fe"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [lightning_attn_sm100.py 第 828 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L828)

<a id="read-64a9c1aa6f21ed"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [fwd_o_sm100.py 第 726 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L726)

<a id="read-fbab39338c929c"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [flash_fwd_sm100.py 第 852 行等 6 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L852)

<a id="read-39d3bfa5eae9b1"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [kda_fully_fused_sm100_wip.py 第 942 行等 2 处](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L942)

<a id="read-2d0a00b2d739f4"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [flash_fwd_sm100_simple.py 第 639 行等 7 处](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L639)

<a id="read-34e160e107960c"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [sm100_hd256_2cta_fmha_forward.py 第 588 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L588)

<a id="read-24d931cc645692"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [chunk_delta_h_sm100.py 第 662 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L662)

<a id="read-421648be1e3fd5"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [flash_bwd_mla_sm100.py 第 697 行等 4 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L697)

<a id="read-f5eb9e22abd95a"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [chunk_wy_dqkg_sm100.py 第 1190 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1190)

<a id="read-c366f6ccc1090f"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [flash_bwd_sm100.py 第 1073 行等 4 处](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1073)

<a id="read-223b722b867d37"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [flash_fwd_sm100.py 第 747 行等 6 处](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L747)

<a id="read-9e7220157a861c"></a> `cute.make_copy_atom`。将拷贝操作与元素表示合为 atom。实际传入 `cute.nvgpu.CopyUniversalOp(), self.g_dtype, num_bits_per_copy=64`。 将拷贝操作与元素表示合为 atom。实际传入 `copy_op_qk_s2r, self.io_dtype`。 将拷贝操作与元素表示合为 atom。实际传入 `copy_op_qk_r2s, self.io_dtype`。 将拷贝操作与元素表示合为 atom。实际传入 `copy_op_A_s2r, self.q_dtype`。 将拷贝操作与元素表示合为 atom。实际传入 `copy_op_B_s2r, self.k_dtype`。 将拷贝操作与元素表示合为 atom。实际传入 `copy_op_r2s, self.q_dtype`。 将拷贝操作与元素表示合为 atom。实际传入 `copy_op_r2s, self.inverse_dtype`。 将拷贝操作与元素表示合为 atom。实际传入 `copy_op_epi_s2r, self.io_dtype`。 将拷贝操作与元素表示合为 atom。实际传入 `copy_op_epi_s2r, self.inverse_dtype`。 将拷贝操作与元素表示合为 atom。实际传入 `copy_op_epi_r2s, self.io_dtype`。 将拷贝操作与元素表示合为 atom。实际传入 `copy_op_epi_r2s, self.inverse_dtype`。 将拷贝操作与元素表示合为 atom。实际传入 `tcgen05.Ld32x32bOp(tcgen05.Repetition(32), tcgen05.Pack.NONE), self.acc_dtype`。 将拷贝操作与元素表示合为 atom。实际传入 `tcgen05.St32x32bOp(tcgen05.Repetition(32), tcgen05.Unpack.NONE), dtype`。 将拷贝操作与元素表示合为 atom。实际传入 `tcgen05.Ld16x256bOp(tcgen05.Repetition(8), tcgen05.Pack.NONE), self.acc_dtype`。 将拷贝操作与元素表示合为 atom。实际传入 `cute.nvgpu.CopyUniversalOp(), sM_f16.element_type, num_bits_per_copy=num_bits_per_copy`。 将拷贝操作与元素表示合为 atom。实际传入 `cute.nvgpu.CopyUniversalOp(), sM.element_type, num_bits_per_copy=num_bits_per_copy`。 将拷贝操作与元素表示合为 atom。实际传入 `cute.nvgpu.CopyUniversalOp(), mat.element_type, num_bits_per_copy=mat.element_type.width * 8`。 将拷贝操作与元素表示合为 atom。实际传入 `copy_op_s2r, mat.element_type`。 将拷贝操作与元素表示合为 atom。实际传入 `copy_op_s2r_t, mat.element_type`。 将拷贝操作与元素表示合为 atom。实际传入 `copy_op_r2s, mat.element_type`。 将拷贝操作与元素表示合为 atom。实际传入 `cute.nvgpu.warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=2), mat.element_type`。 将拷贝操作与元素表示合为 atom。实际传入 `cute.nvgpu.warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=2), mat.element_type`。 将拷贝操作与元素表示合为 atom。实际传入 `cute.nvgpu.warp.StMatrix8x8x16bOp(transpose=False, num_matrices=2), mat.element_type`。 将拷贝操作与元素表示合为 atom。实际传入 `cute.nvgpu.warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=4), mat.element_type`。 将拷贝操作与元素表示合为 atom。实际传入 `cute.nvgpu.warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=4), mat.element_type`。 将拷贝操作与元素表示合为 atom。实际传入 `cute.nvgpu.warp.StMatrix8x8x16bOp(transpose=False, num_matrices=4), mat.element_type`。 将拷贝操作与元素表示合为 atom。实际传入 `cute.nvgpu.CopyUniversalOp(), dtype, num_bits_per_copy=dtype.width * 1`。 将拷贝操作与元素表示合为 atom。实际传入 `cute.nvgpu.CopyUniversalOp(), dtype, num_bits_per_copy=dtype.width`。 [kda_fully_fused_sm100_wip.py 第 2270 行等 33 处](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2270)

<a id="read-507b1d56ae915c"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `tensor.layout`。 [sm100_hd256_2cta_fmha_backward.py 第 35 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L35)

<a id="read-6328c36e161227"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `tensor.layout`。 [sm100_hd256_2cta_fmha_backward.py 第 37 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L37)

<a id="read-f5b190cd154e1a"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `tensor.layout`。 [sm100_hd256_2cta_fmha_backward.py 第 51 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L51)

<a id="read-9408a41e20c2cb"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `tensor.layout`。 [sm100_hd256_2cta_fmha_backward.py 第 76 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L76)

<a id="read-ed5a459fc062a7"></a> `cute.rank`。取得所选层级的 mode 数。实际传入 `tensor.layout`。 [sm100_hd256_2cta_fmha_backward.py 第 87 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L87)

<a id="read-9e882b6a771347"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `layout.shape[0]`。 [mma_sm100_desc.py 第 253 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L253)

<a id="read-3fe2879ac41279"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `layout.shape[0]`。 [mma_sm100_desc.py 第 253 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L253)

<a id="read-2a226040126d3d"></a> `from_dlpack`。运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `Q`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `K`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `V`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `G`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `beta_tensor`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `torch.empty_like(Q)`。 [kda_fully_fused_sm100_wip.py 第 5907 行等 6 处](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5907)

<a id="read-5334e1c2e57e4a"></a> `from_dlpack`。运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `Q`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `K`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `V`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `decay`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `torch.zeros_like(Q)`。 [linear_attn_sm100.py 第 2086 行等 5 处](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L2086)

[返回SM100 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
