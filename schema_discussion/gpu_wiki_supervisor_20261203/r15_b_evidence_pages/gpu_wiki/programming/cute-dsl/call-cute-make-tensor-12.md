# cute.make_tensor · 调用时的参数与作用域（12）

把给定指针/引擎和布局组成 view。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-6f4e749f09b121"></a> `SoftmaxRole.run`：`tStS.iterator + tmem_vec_offset`，`tStS_vec_layout`。 [softmax.py 第 498 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L498)

<a id="args-b9449a87721b3e"></a> `SoftmaxRole.step`：`cute.recast_ptr(tTMEM_STORErS_x4.iterator, dtype=self.q_dtype)`，`tTMEM_LOADrS.layout`。 [softmax.py 第 257 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L257)

<a id="args-550067dd983d54"></a> `SoftmaxRole.step`：`tScS.iterator`，`tScS_P_layout`。 [softmax.py 第 188 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L188)

<a id="args-5f620ac022dc4b"></a> `SoftmaxRole.step`：`tScS.iterator`，`tScS_vec_layout`。 [softmax.py 第 183 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L183)

<a id="args-8ddfb40f354eec"></a> `Tcgen05SmemDescriptor.__add__`：`cute.recast_ptr(res.iterator, dtype=cute.Int64)`，`(1,)`。 [ptx_umma_ext.py 第 232 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/ptx_umma_ext.py#L232)

<a id="args-7bfac3263e93f4"></a> `Tcgen05SmemDescriptor.__init__`：`cute.recast_ptr(self.desc.iterator, dtype=cute.Int64)`，`(1,)`。 [ptx_umma_ext.py 第 220 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/ptx_umma_ext.py#L220)

<a id="args-01421eb8fb6b33"></a> `TensorSpec.with_tmem`：`ptr`，`self.tmem_layout(cta_group=cta_group)`。 [tensor_spec.py 第 243 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L243)

<a id="args-5103d0e3fcc153"></a> `TmemAcc.view`：`base_ptr + col_offset`，`self._make_frag().layout`。 [tmem.py 第 137 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L137)

<a id="args-711e33d16f1c5a"></a> `TmemOperandA.view`：`ptr`，`make_tmem_layout(A.dtype, (rows, cols), stage)`。 [tmem.py 第 202 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L202)

<a id="args-d84c8e4ecef1aa"></a> `VecLoad.begin`：`smem_tensor.iterator`，`cute.make_layout((ctx.tile_M, ctx.tile_N), stride=self._broadcast_stride())`。 [epi_ops.py 第 365 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L365)

<a id="args-c23a2f2b241c00"></a> `_DynamicMoELaunch.__call__`：`a_ptr`，`layout=cute.make_layout((num_tokens, self._k), stride=(self._k, 1))`。 [moe_dispatch.py 第 1393 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1393)

<a id="args-a5ae27e5b65bc3"></a> `_DynamicMoELaunch.__call__`：`packed_a_ptr`，`layout=cute.make_layout((rows_padded, self._k, 1), stride=(self._k, 1, rows_padded * self._k))`。 [moe_dispatch.py 第 1408 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1408)

<a id="args-73d59b83540352"></a> `_DynamicMoELaunch.__call__`：`packed_a_storage_ptr`，`layout=cute.make_layout((rows_padded * self._packed_storage_cols,), stride=(1,))`。 [moe_dispatch.py 第 1414 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1414)

<a id="args-bc04dcae3cbcda"></a> `_DynamicMoELaunch.__call__`：`scale_storage_ptr`，`layout=cute.make_layout((rows_padded * self._cols_pad_k,), stride=(1,))`。 [moe_dispatch.py 第 1420 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1420)

<a id="args-680c6ebc99343d"></a> `_DynamicMoELaunch.__call__`：`scatter_ptr`，`layout=cute.make_layout((num_tokens, self._k), stride=(self._k, 1))`。 [moe_dispatch.py 第 1404 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1404)

<a id="args-31fe8dd4ea4d62"></a> `_DynamicMoELaunch.__call__`：`task_expert_ptr`，`layout=cute.make_layout((max_tasks,), stride=(1,))`。 [moe_dispatch.py 第 1433 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1433)

<a id="args-ee67bf9eec0dca"></a> `_DynamicMoELaunch.__call__`：`task_m_tile_ptr`，`layout=cute.make_layout((max_tasks,), stride=(1,))`。 [moe_dispatch.py 第 1436 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1436)

<a id="args-c258dcfcbd9475"></a> `_DynamicMoELaunch.__call__`：`task_ready_ptr`，`layout=cute.make_layout((max_tasks,), stride=(1,))`。 [moe_dispatch.py 第 1430 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1430)

<a id="args-81b18526c65007"></a> `_DynamicMoELaunch.__call__`：`task_slice_begin_ptr`，`layout=cute.make_layout((max_tasks,), stride=(1,))`。 [moe_dispatch.py 第 1439 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1439)

<a id="args-a735fa69ed0e00"></a> `_DynamicMoELaunch.__call__`：`task_slice_count_ptr`，`layout=cute.make_layout((max_tasks,), stride=(1,))`。 [moe_dispatch.py 第 1442 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1442)

<a id="args-ccac1596f94938"></a> `_DynamicMoELaunch.__call__`：`task_valid_rows_ptr`，`layout=cute.make_layout((max_tasks,), stride=(1,))`。 [moe_dispatch.py 第 1445 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1445)

<a id="args-44db822397324c"></a> `_DynamicMoELaunch.__call__`：`tile_write_count_ptr`，`layout=cute.make_layout((max_phys_tiles,), stride=(1,))`。 [moe_dispatch.py 第 1448 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1448)

<a id="args-d07aae2b997d02"></a> `_DynamicMoELaunch.__call__`：`token_map_ptr`，`layout=cute.make_layout((rows_padded,), stride=(1,))`。 [moe_dispatch.py 第 1424 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1424)

<a id="args-5096d74bb18f8f"></a> `_DynamicMoELaunch.__call__`：`token_weights_ptr`，`layout=cute.make_layout((rows_padded,), stride=(1,))`。 [moe_dispatch.py 第 1427 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1427)

<a id="args-891ab622dddc3e"></a> `_DynamicMoELaunch.__call__`：`topk_ids_ptr`，`layout=cute.make_layout((num_tokens * self._num_topk,), stride=(1,))`。 [moe_dispatch.py 第 1396 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1396)

<a id="args-a2845a379bc0a2"></a> `_DynamicMoELaunch.__call__`：`topk_weights_ptr`，`layout=cute.make_layout((num_tokens * self._num_topk,), stride=(1,))`。 [moe_dispatch.py 第 1400 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1400)

<a id="args-d31fff59866d01"></a> `_FullyFusedDeltaRuleSm120.kernel`：`kk_opd_ptr`，`kk_layout`。 [delta_rule_sm120.py 第 1764 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1764)

<a id="args-36bbe64a3a9818"></a> `_FullyFusedDeltaRuleSm120.maybe_store_checkpoint`：`g_state_checkpoints.iterator`，`checkpoint_layout`。 [delta_rule_sm120.py 第 676 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L676)

<a id="args-bf7b68ef648c23"></a> `_FullyFusedDeltaRuleSm120.run_math_role`：`g_init_state.iterator`，`state_layout`。 [delta_rule_sm120.py 第 1239 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1239)

<a id="args-bc9478f9ec1741"></a> `_FullyFusedDeltaRuleSm120.run_math_role`：`g_state.iterator`，`state_layout`。 [delta_rule_sm120.py 第 1236 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1236)

<a id="args-1992aad3f1295b"></a> `_FullyFusedDeltaRuleSm90.kernel`：`kk_opd_ptr`，`kk_layout`。 [delta_rule_sm90.py 第 2052 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2052)

<a id="args-ae75aa0ca7cd0a"></a> `_FullyFusedDeltaRuleSm90.maybe_store_checkpoint`：`g_state_checkpoints.iterator`，`checkpoint_layout`。 [delta_rule_sm90.py 第 672 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L672)

<a id="args-2f25600d908d21"></a> `_FullyFusedDeltaRuleSm90.run_state_math_role`：`g_init_state.iterator`，`state_layout`。 [delta_rule_sm90.py 第 1204 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1204)

<a id="args-185db34d9d8940"></a> `_FullyFusedDeltaRuleSm90.run_state_math_role`：`g_state.iterator`，`state_layout`。 [delta_rule_sm90.py 第 1201 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1201)

<a id="args-7bd12b1f1dadfe"></a> `_Kernel.kernel`：`A_in.iterator`，`cute.make_layout(2 * M_DIM * K_DIM)`。 [test_ptx_umma_masked.py 第 127 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L127)

<a id="args-6581a7260161a4"></a> `_Kernel.kernel`：`A_in.iterator`，`cute.make_layout(M_DIM * K_DIM)`。 [test_ptx_umma_masked.py 第 129 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L129)

<a id="args-a115853c2e3c2e"></a> `_Kernel.kernel`：`B_in.iterator`，`cute.make_layout(K * N)`。 [test_ptx_umma_masked.py 第 132 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L132)

<a id="args-7286ab862736a5"></a> `_Kernel.kernel`：`C_out.iterator`，`cute.make_layout((M, N), stride=(N, 1))`。 [test_ptx_umma_masked.py 第 225 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L225)

<a id="args-485a666bb5e916"></a> `_Kernel.kernel`：`cute.make_ptr(Float32, 0, cute.AddressSpace.smem)`，`cute.make_layout((M, N))`。 [test_ptx_umma_masked.py 第 213 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L213)

<a id="args-141295fc097377"></a> `_Kernel.kernel`：`tmem_hold_ptr`，`cute.make_layout(1)`。 [test_ptx_umma_masked.py 第 152 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L152)

<a id="args-cd63e1bd74a583"></a> `_Kernel.kernel`：`tmem_ptr_f32`，`tiled_mma.make_fragment_C(acc_shape_staged).layout`。 [test_ptx_umma_masked.py 第 151 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L151)

<a id="args-0418392c0918c3"></a> `_WsSsF16Kernel.kernel`：`A_in.iterator`，`cute.make_layout(M * K)`。 [test_ptx_umma_ws.py 第 301 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L301)

<a id="args-fa9cddfc907aab"></a> `_WsSsF16Kernel.kernel`：`B_in.iterator`，`cute.make_layout(K * N)`。 [test_ptx_umma_ws.py 第 302 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L302)

<a id="args-ae0520e4401281"></a> `_WsSsF16Kernel.kernel`：`tmem_hold_ptr`，`cute.make_layout(1)`。 [test_ptx_umma_ws.py 第 325 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L325)

<a id="args-14ad837c081b83"></a> `_WsSsTf32CollectorKernel.kernel`：`A_in.iterator`，`cute.make_layout(M * K)`。 [test_ptx_umma_ws.py 第 457 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L457)

<a id="args-f97ac8d111848d"></a> `_WsSsTf32CollectorKernel.kernel`：`B_in.iterator`，`cute.make_layout(K * N)`。 [test_ptx_umma_ws.py 第 458 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L458)

<a id="args-fa94bc101e9fb2"></a> `_WsSsTf32CollectorKernel.kernel`：`tmem_hold_ptr`，`cute.make_layout(1)`。 [test_ptx_umma_ws.py 第 474 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L474)

<a id="args-b9396c636f3237"></a> `_WsSsTf32Kernel.kernel`：`A_in.iterator`，`cute.make_layout(M * K)`。 [test_ptx_umma_ws.py 第 145 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L145)

<a id="args-418b2d9c4d18af"></a> `_WsSsTf32Kernel.kernel`：`B_in.iterator`，`cute.make_layout(K * N)`。 [test_ptx_umma_ws.py 第 146 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L146)

<a id="args-e9526b53b02cd8"></a> `_WsSsTf32Kernel.kernel`：`tmem_hold_ptr`，`cute.make_layout(1)`。 [test_ptx_umma_ws.py 第 169 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L169)

<a id="args-34f82f967626b7"></a> `_as_bshkrd_tensor`：`tensor.iterator`，`cute.make_layout((1, tensor.shape[0], h_k, h_r, tensor.shape[2]), stride=(0, tensor.stride[0], tensor.stride[1] * h_r, tensor.stride[1], tensor.stride[2]))`。 [sm100_hd256_2cta_fmha_backward.py 第 53 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L53)

<a id="args-ec5fb966615b56"></a> `_as_shhb_tensor`：`tensor.iterator`，`cute.make_layout((tensor.shape[1], ((h_r, h_k), b)), stride=(tensor.stride[1], ((tensor.stride[0], tensor.stride[0] * h_r), 0)))`。 [sm100_hd256_2cta_fmha_backward.py 第 89 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L89)

<a id="args-1bc73adb7e90ff"></a> `_as_shhb_tensor`：`tensor.iterator`，`cute.make_layout((tensor.shape[2], ((h_r, h_k), tensor.shape[0])), stride=(tensor.stride[2], ((tensor.stride[1], tensor.stride[1] * h_r), tensor.stride[0])))`。 [sm100_hd256_2cta_fmha_backward.py 第 77 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L77)

<a id="args-d88e26cd84cce9"></a> `_reshape_acc_to_mn`：`acc.iterator`，`_convert_layout_acc_mn(acc.layout, transpose=transpose)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 166 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L166)

<a id="args-ae962445cd077d"></a> `alias_acc_as_tmem`：`cute.recast_ptr(acc.iterator, dtype=dtype)`，`layout`。 [tmem.py 第 242 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L242)

<a id="args-030fef21319985"></a> `as_position_independent_swizzle_tensor`：`cute.recast_ptr(tensor.iterator, dtype=tensor.element_type)`，`new_layout`。 [copy_utils.py 第 427 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L427)

<a id="args-7bc03d0b8aa63d"></a> `assume_stride_divisibility`：`tensor.iterator`，`cute.make_layout(tensor.shape, stride=new_stride)`。 [epi_utils.py 第 24 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_utils.py#L24)

<a id="args-a88b1059c4ef62"></a> `assume_tensor_aligned`：`t.iterator`，`cute.make_layout(t.shape, stride=assume_strides_aligned(t))`。 [cute_dsl_utils.py 第 59 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/cute_dsl_utils.py#L59)

<a id="args-7a5cc86d44b66a"></a> `bmm`：`a.iterator`，`cute.select(a.layout, mode=[1, 2, 0])`。 [dense_gemm_persistent.py 第 1401 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1401)

<a id="args-62351d7f26c4a8"></a> `bmm`：`b.iterator`，`cute.select(b.layout, mode=[2, 1, 0])`。 [dense_gemm_persistent.py 第 1403 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1403)

<a id="args-aaa1a3e61400b2"></a> `bmm`：`c.iterator`，`cute.select(c.layout, mode=[1, 2, 0])`。 [dense_gemm_persistent.py 第 1405 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1405)

<a id="args-0041ca9f30ab53"></a> `concat_to_interleave`：`a.iterator`，`cute.make_layout(shape, stride=stride)`。 [layout_utils.py 第 31 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L31)

<a id="args-ad5c875daa5b3c"></a> `convert_layout_zero_stride`：`input.iterator`，`out_layout`。 [layout_utils.py 第 275 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L275)

<a id="args-90d97c9e9c6237"></a> `copy_partition_D_vec`：`sVec.iterator`，`cute.make_layout(shape, stride=stride)`。 [layout_utils.py 第 343 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L343)

<a id="args-d4c4aa6e30f371"></a> `copy_partition_S_vec`：`sVec.iterator`，`cute.make_layout(shape, stride=stride)`。 [layout_utils.py 第 326 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L326)

[返回cute.make_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
