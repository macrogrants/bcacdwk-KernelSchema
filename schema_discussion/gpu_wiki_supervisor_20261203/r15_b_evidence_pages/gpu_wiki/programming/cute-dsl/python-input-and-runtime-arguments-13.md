# Python 调用 · 流水、张量和测试实参（13）

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-150f0d2a1cef44"></a> `_FullyFusedDeltaRuleSm90.run_aux_math_role`。构造具名矩阵运算的基础 atom。本处传入 `warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (self.BLK_Q, self.BLK_KV, 16), warpgroup.OperandSource.SMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.K)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1586)

<a id="python-0c77a0b1bed32f"></a> `_FullyFusedDeltaRuleSm90.run_aux_math_role`。用给定 atom、布局及可选排列建立 warp/warpgroup 到 MMA tile 的映射。本处传入 `cute.make_mma_atom(warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (self.BLK_KV, self.BLK_KV, 16), warpgroup.OperandSource.SMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.K))`，`cute.make_layout((1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1598)

<a id="python-62535c5ed7c130"></a> `_FullyFusedDeltaRuleSm90.run_aux_math_role`。用给定 atom、布局及可选排列建立 warp/warpgroup 到 MMA tile 的映射。本处传入 `cute.make_mma_atom(warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (self.BLK_Q, self.BLK_KV, 16), warpgroup.OperandSource.SMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.K))`，`cute.make_layout((1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1585)

<a id="python-30e239f52d1161"></a> `_FullyFusedDeltaRuleSm90.run_state_math_role`。构造具名矩阵运算的基础 atom。本处传入 `warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (64, self.D, 16), warpgroup.OperandSource.RMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.MN)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1179)

<a id="python-7168958e5cb7e9"></a> `_FullyFusedDeltaRuleSm90.run_state_math_role`。用给定 atom、布局及可选排列建立 warp/warpgroup 到 MMA tile 的映射。本处传入 `cute.make_mma_atom(warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (64, self.D, 16), warpgroup.OperandSource.RMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.MN))`，`cute.make_layout((2, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1178)

<a id="python-2e7eb512d65782"></a> `_as_bshkrd_tensor`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `tensor.iterator`，`cute.make_layout((tensor.shape[0], tensor.shape[1], h_k, h_r, tensor.shape[3]), stride=(tensor.stride[0], tensor.stride[1], tensor.stride[2] * h_r, tensor.stride[2], tensor.stride[3]))`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L38)

<a id="python-d97e3665c650b3"></a> `_define_kernels.kda_kernel_large_batch`。取自然对数。本处传入 `log_input`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L869)

<a id="python-a1990c5d3fcbcb"></a> `_define_kernels.kda_kernel_large_batch_varlen`。取自然对数。本处传入 `log_input`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1084)

<a id="python-deb1194668d082"></a> `_define_kernels.kda_kernel_small_batch`。取自然对数。本处传入 `log_input`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L436)

<a id="python-cea03cb049a93f"></a> `_define_kernels.kda_kernel_small_batch_varlen`。取自然对数。本处传入 `log_input`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L641)

<a id="python-25252ae00179af"></a> `_ffpa_attn_backward_sm90`。按提供的 host 签名、constexpr 和目标编译 DSL，可运行输入仍须满足编译时假设。本处传入 `ffpa_dkdv`，`q_t`，`k_t`，`v_t`，`do_t`，`lse_log2_t`，`dpsum_t`，`dk_t`，`dv_t`，`softmax_scale`，`cu_seqlens_q_t`，`cu_seqlens_k_t`，`current_stream`，options `"--enable-tvm-ffi --ptxas-options '--verbose --warn-on-spills --warn-on-local-memory-usage'"`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm90.py#L364)

<a id="python-1dfac2c9210ff2"></a> `_ffpa_attn_backward_sm90`。按提供的 host 签名、constexpr 和目标编译 DSL，可运行输入仍须满足编译时假设。本处传入 `ffpa_dq`，`q_t2`，`k_t2`，`v_t2`，`do_t2`，`lse_log2_t2`，`dpsum_t2`，`dq_t`，`softmax_scale`，`cu_seqlens_q_t2`，`cu_seqlens_k_t2`，`current_stream`，options `"--enable-tvm-ffi --ptxas-options '--verbose --warn-on-spills --warn-on-local-memory-usage'"`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm90.py#L412)

<a id="python-8c131f90e268d1"></a> `_gated_epi_tile_fn`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `2`，`1`，`epi_tile[1]`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L207)

<a id="python-1e5a0dde66c960"></a> `_get_compiled_fused_add_rmsnorm_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `kernel_obj.vec_size`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L909)

<a id="python-4f6715ca38c7d0"></a> `_get_compiled_fused_add_rmsnorm_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `kernel_obj.vec_size`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L910)

<a id="python-639ecf68ea6620"></a> `_get_compiled_fused_add_rmsnorm_quant_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `kernel_obj.vec_size`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L974)

<a id="python-ae24add97700e9"></a> `_get_compiled_fused_add_rmsnorm_quant_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `kernel_obj.vec_size`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L975)

<a id="python-fe6d72da776cac"></a> `_get_compiled_fused_add_rmsnorm_quant_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `kernel_obj.vec_size`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L976)

<a id="python-d1b58db3469ef6"></a> `_get_compiled_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `16`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1651)

<a id="python-74495a90e739e2"></a> `_get_compiled_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `16`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1663)

<a id="python-9ccfd5387d343b"></a> `_get_compiled_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `16`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1664)

<a id="python-3acb454832e5f7"></a> `_get_compiled_layernorm_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `kernel_obj.vec_size`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L276)

<a id="python-c3dbe59fece101"></a> `_get_compiled_layernorm_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `kernel_obj.vec_size`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L277)

<a id="python-848495ebf45701"></a> `_get_compiled_qk_rmsnorm_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `kernel_obj.vec_size`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1177)

<a id="python-359351066b672f"></a> `_get_compiled_qk_rmsnorm_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `kernel_obj.vec_size`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1178)

<a id="python-1889dde1a07c27"></a> `_get_compiled_qk_rmsnorm_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `kernel_obj.vec_size`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1179)

<a id="python-c2862a8cebb328"></a> `_get_compiled_qk_rmsnorm_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `kernel_obj.vec_size`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1180)

<a id="python-6f5691f8e29303"></a> `_get_compiled_rmsnorm_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `kernel_obj.vec_size`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1135)

<a id="python-c29af23184d5c6"></a> `_get_compiled_rmsnorm_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `kernel_obj.vec_size`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1136)

<a id="python-e8a40ddf8defad"></a> `_get_compiled_rmsnorm_quant_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `kernel_obj.vec_size`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1248)

<a id="python-ec4dc5b886d052"></a> `_get_compiled_rmsnorm_quant_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `kernel_obj.vec_size`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1249)

<a id="python-233d750b4529f0"></a> `_get_compiled_vtile_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `16`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1734)

<a id="python-33d3eb8a7c5a32"></a> `_get_compiled_vtile_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `16`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1742)

<a id="python-b6a190781460e6"></a> `_get_compiled_vtile_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `16`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1743)

<a id="python-ea983d3262a9d9"></a> `_get_compiled_vtile_spec_decode_d128_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `16`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1810)

<a id="python-2ff62c8b70dd00"></a> `_get_compiled_vtile_spec_decode_d128_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `16`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1818)

<a id="python-caea4fe9f138bc"></a> `_get_compiled_vtile_spec_decode_d128_kernel`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `16`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1819)

<a id="python-e561f49221700a"></a> `_get_lane_warp_layouts`。在可逆的映射域上构造右逆，使用时需核逻辑与存储坐标所在方向。本处传入 `layout_tv`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L109)

<a id="python-02ffd7cb83c45f"></a> `_make_tma_atom_operand`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `cg`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L299)

<a id="python-72a058ac52c0b0"></a> `_process_v_chunk`。将两个 FP32 lane 各自做一次 fused multiply-add。本处传入 src_a `(h_sh_src[lane_idx, k_base + i].to(cutlass.Float32), h_sh_src[lane_idx, k_base + i + 1].to(cutlass.Float32))`，src_b `(g_sh[k_base + i], g_sh[k_base + i + 1])`，src_c `(cutlass.Float32(0.0), cutlass.Float32(0.0))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L561)

<a id="python-11c34fa1e04718"></a> `_sm100_dense_tma_cta_v_map`。构造层级坐标的基向量。本处传入 `0`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L169)

<a id="python-21f6b5fb0e206d"></a> `_sm100_dense_tma_cta_v_map`。构造层级坐标的基向量。本处传入 `0`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L174)

<a id="python-a6409f15372157"></a> `_sm100_dense_tma_cta_v_map`。构造层级坐标的基向量。本处传入 `1`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L176)

<a id="python-56b172ca4a07b9"></a> `_sm100_dense_tma_cta_v_map_from_shape`。构造层级坐标的基向量。本处传入 `0`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L198)

<a id="python-c8cc926e7f6f81"></a> `_sm100_dense_tma_cta_v_map_from_shape`。构造层级坐标的基向量。本处传入 `0`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L202)

<a id="python-a6896cc10936c9"></a> `_sm100_dense_tma_cta_v_map_from_shape`。构造层级坐标的基向量。本处传入 `1`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L204)

<a id="python-b3ddeeb58f0a5a"></a> `_sm100_dense_tma_flat_cta_v_map`。构造层级坐标的基向量。本处传入 `0`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L223)

<a id="python-f2c94ad203a1e8"></a> `_sm100_dense_tma_flat_cta_v_map`。构造层级坐标的基向量。本处传入 `1`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L227)

<a id="python-7b494ed7441714"></a> `_store_one_dQaccum_sm90`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.dQEmptyWG0) + warp_group_idx`，number_of_threads `num_threads_per_warp_group + cute.arch.WARP_SIZE`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L1358)

<a id="python-d4c5941f846d44"></a> `_store_one_dQaccum_sm90`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.dQEmptyWG0) + warp_group_idx`，number_of_threads `num_threads_per_warp_group + cute.arch.WARP_SIZE`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1467)

<a id="python-85695c034c483c"></a> `as_position_independent_swizzle_tensor`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `8`，`width`，`outer`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L424)

<a id="python-a059180db8b5a9"></a> `as_position_independent_swizzle_tensor`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `width`，`8`，`cute.make_composed_layout(inner, 0, cute.recast_layout(8, width, outer))`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L423)

<a id="python-9a5634805f4e84"></a> `as_position_independent_swizzle_tensor`。由所选位段生成 swizzle 映射以重新分布地址。本处传入 `swizzle_type.num_bits`，`swizzle_type.num_base`，`swizzle_type.num_shift`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L420)

<a id="python-21e06d9a3c90d4"></a> `block_reduce`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L422)

<a id="python-719e31cf28aec3"></a> `block_reduce`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L1188)

<a id="python-1fcc63fd7ae01a"></a> `block_reduce`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L58)

<a id="python-a40f2393a5f85f"></a> `block_reduce`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L3580)

<a id="python-e916755fdbfb78"></a> `block_reduce_multirow`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L470)

<a id="python-3e823dd20e90b3"></a> `build_fmha_launch_params`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L127)

<a id="python-7740c4bdc9e3df"></a> `build_fmha_launch_params`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `cta_group`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L126)

<a id="python-5067e7dbe2d874"></a> `build_mla_fp8_launch_params`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `cta_group`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L752)

<a id="python-6ef67d34a8989c"></a> `build_mla_launch_params`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `cta_group`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L429)

<a id="python-c7729eae643bb6"></a> `cluster_reduce`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L1215)

<a id="python-a9cbfcf7392572"></a> `cluster_reduce`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L82)

<a id="python-e6afa5f11b79cf"></a> `cluster_reduce`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L3607)

<a id="python-fd66581c46e2bd"></a> `cluster_reduce`。在同一 phase 报告到达并增加预期事务字节，完成须满足两套计数。本处传入 `mbar_ptr`，`expected_bytes`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L1229)

<a id="python-097c8d7756b505"></a> `cluster_reduce`。在同一 phase 报告到达并增加预期事务字节，完成须满足两套计数。本处传入 `mbar_ptr`，`expected_bytes`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L3621)

<a id="python-29ca1fd127625f"></a> `cluster_reduce`。在同一 phase 报告到达并增加预期事务字节，完成须满足两套计数。本处传入 `mbar_ptr`，`num_warps * cluster_n * reduction_buffer.element_type.width // 8`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L88)

<a id="python-81a53b9f7c4148"></a> `cluster_reduce_multirow`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L502)

<a id="python-23daf5d1e8d2e8"></a> `cluster_reduce_multirow`。在同一 phase 报告到达并增加预期事务字节，完成须满足两套计数。本处传入 `mbar_ptr`，`expected_bytes`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L515)

<a id="python-62b39341544e0a"></a> `compute_gate_to_smem`。取以 2 为底的对数。本处传入 `one + exp_g`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L448)

<a id="python-38dce3f666b5a8"></a> `copy_torch_fp4_tensor_kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `a`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_tensor_torch_cute.py#L14)

<a id="python-75e3c864def307"></a> `copy_torch_fp4_tensor_kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `b`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_tensor_torch_cute.py#L15)

<a id="python-99d06541999442"></a> `cvt_f16`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `dst`，`cutlass.Int32`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L592)

<a id="python-8887ad733381a9"></a> `cvt_f16`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `dst`，`cutlass.Int32`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L673)

<a id="python-77bfcf2319160b"></a> `cvt_f16`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `dst`，`cutlass.Int32`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/__init__.py#L594)

<a id="python-0d23e0a103bd52"></a> `dKGemmKernel.__call__`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L327)

<a id="python-21bac527c3798f"></a> `dKGemmKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.Q_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_Q_stage`，生产参与组 `Q_pipeline_producer_group`，消费参与组 `Q_pipeline_consumer_group`，该阶段预期事务字节 `self.Q_load_bytes`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L484)

<a id="python-8cf37f539d930f"></a> `dKGemmKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.dS_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_dS_stage`，生产参与组 `dS_pipeline_producer_group`，消费参与组 `dS_pipeline_consumer_group`，该阶段预期事务字节 `self.dS_load_bytes`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L470)

<a id="python-7503a59d15d954"></a> `dKGemmKernel.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.acc_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_acc_stage`，生产参与组 `acc_pipeline_producer_group`，消费参与组 `acc_pipeline_consumer_group`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L500)

[返回Python 调用 专题](layout-and-pipelines.md#stages) · [GPU Wiki 目录](../../README.md)
