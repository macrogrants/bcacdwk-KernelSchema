# cute.make_layout · 调用时的参数与作用域（8）

从 shape、stride 构造坐标到偏移的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a81cce6ab9bb1c"></a> `GatedDeltaNetChunkedKernel.__call__`：`(beta.shape[0], (h_r, h_qv))`，`stride=(beta.stride[0], (beta.stride[1], h_r * beta.stride[1]))`。 [gated_delta_net_chunked.py 第 463 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L463)

<a id="args-ae138e513193c4"></a> `GatedDeltaNetChunkedKernel.__call__`：`(gate.shape[0], (h_r, h_qv))`，`stride=(gate.stride[0], (gate.stride[1], h_r * gate.stride[1]))`。 [gated_delta_net_chunked.py 第 456 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L456)

<a id="args-3bc6ee57a46888"></a> `GatedDeltaNetChunkedKernel.__call__`：`(k.shape[0], k.shape[2], (h_r, h_q))`，`stride=(k.stride[0], k.stride[2], (0, k.stride[1]))`。 [gated_delta_net_chunked.py 第 441 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L441)

<a id="args-db00631d84623c"></a> `GatedDeltaNetChunkedKernel.__call__`：`(k.shape[0], k.shape[2], (h_r, h_v))`，`stride=(k.stride[0], k.stride[2], (0, k.stride[1]))`。 [gated_delta_net_chunked.py 第 417 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L417)

<a id="args-ba9571a7954d20"></a> `GatedDeltaNetChunkedKernel.__call__`：`(o.shape[2], o.shape[0], (h_r, h_qv))`，`stride=(o.stride[2], o.stride[0], (o.stride[1], h_r * o.stride[1]))`。 [gated_delta_net_chunked.py 第 470 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L470)

<a id="args-82bf9f39ec1e05"></a> `GatedDeltaNetChunkedKernel.__call__`：`(q.shape[0], q.shape[2], (h_r, h_q))`，`stride=(q.stride[0], q.stride[2], (0, q.stride[1]))`。 [gated_delta_net_chunked.py 第 434 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L434)

<a id="args-0d2d0f5f0a2192"></a> `GatedDeltaNetChunkedKernel.__call__`：`(q.shape[0], q.shape[2], (h_r, h_v))`，`stride=(q.stride[0], q.stride[2], (q.stride[1], h_r * q.stride[1]))`。 [gated_delta_net_chunked.py 第 410 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L410)

<a id="args-82e7094c608468"></a> `GatedDeltaNetChunkedKernel.__call__`：`(s_checkpoints.shape[2], s_checkpoints.shape[3], (h_r, h_qv), s_checkpoints.shape[0])`，`stride=(s_checkpoints.stride[2], s_checkpoints.stride[3], (s_checkpoints.stride[1], h_r * s_checkpoints.stride[1]), s_checkpoints.stride[0])`。 [gated_delta_net_chunked.py 第 504 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L504)

<a id="args-8b1eb438a2651b"></a> `GatedDeltaNetChunkedKernel.__call__`：`(s_in.shape[2], s_in.shape[3], (h_r, h_qv), s_in.shape[0])`，`stride=(s_in.stride[2], s_in.stride[3], (s_in.stride[1], h_r * s_in.stride[1]), s_in.stride[0])`。 [gated_delta_net_chunked.py 第 478 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L478)

<a id="args-29c40978d5a56a"></a> `GatedDeltaNetChunkedKernel.__call__`：`(s_out.shape[2], s_out.shape[3], (h_r, h_qv), s_out.shape[0])`，`stride=(s_out.stride[2], s_out.stride[3], (s_out.stride[1], h_r * s_out.stride[1]), s_out.stride[0])`。 [gated_delta_net_chunked.py 第 491 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L491)

<a id="args-a60c0117b8894b"></a> `GatedDeltaNetChunkedKernel.__call__`：`(self.b_t, 1, self.smem_beta_stages)`。 [gated_delta_net_chunked.py 第 626 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L626)

<a id="args-5cf6c70733d109"></a> `GatedDeltaNetChunkedKernel.__call__`：`(self.b_t, 1, self.smem_gate_stages)`。 [gated_delta_net_chunked.py 第 623 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L623)

<a id="args-4155279f5458fb"></a> `GatedDeltaNetChunkedKernel.__call__`：`(v.shape[2], v.shape[0], (h_r, h_q))`，`stride=(v.stride[2], v.stride[0], (v.stride[1], h_r * v.stride[1]))`。 [gated_delta_net_chunked.py 第 448 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L448)

<a id="args-4e82983bbd3361"></a> `GatedDeltaNetChunkedKernel.__call__`：`(v.shape[2], v.shape[0], (h_r, h_v))`，`stride=(v.stride[2], v.stride[0], (0, v.stride[1]))`。 [gated_delta_net_chunked.py 第 424 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L424)

<a id="args-9c961dfd5e4598"></a> `GatedDeltaNetChunkedKernel.__call__`：`self.cluster_shape_mnk`。 [gated_delta_net_chunked.py 第 583 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L583)

<a id="args-d63cfbf989cb6e"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：`(1, 1, 1)`。 [gated_delta_net_chunked.py 第 2759 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2759)

<a id="args-a1889e3ffa6d2f"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：`(1, 1, 1)`。 [gated_delta_net_chunked.py 第 2850 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2850)

<a id="args-15ec8ce6ac955f"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`(1, 1, 1)`。 [gated_delta_net_chunked.py 第 2651 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2651)

<a id="args-4b7b008cb3d1e5"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`(2,)`，`stride=(0,)`。 [gated_delta_net_chunked.py 第 2698 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2698)

<a id="args-a81d52d6d1c638"></a> `GatedDeltaNetChunkedKernel._make_acc_tensor_into_a_view`：`((acc_layout_divided.shape[0], acc_layout_divided.shape[2][0]), acc_layout_divided.shape[1], acc_layout_divided.shape[2][1])`，`stride=((acc_layout_divided.stride[0], acc_layout_divided.stride[2][0]), acc_layout_divided.stride[1], acc_layout_divided.stride[2][1])`。 [gated_delta_net_chunked.py 第 2597 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2597)

<a id="args-527b071fb198e2"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`(16,)`，`stride=(0,)`。 [gated_delta_net_chunked.py 第 2380 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2380)

<a id="args-b9c5e30c27f928"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`(2,)`，`stride=(0,)`。 [gated_delta_net_chunked.py 第 2540 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2540)

<a id="args-e7b533f1a824d4"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`(self.tmem_shared_acc_stages,)`，`stride=(1,)`。 [gated_delta_net_chunked.py 第 2293 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2293)

<a id="args-41a0bd7ce0592d"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`(self.tmem_shared_acc_stages,)`。 [gated_delta_net_chunked.py 第 3225 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3225)

<a id="args-57ff7dc14435aa"></a> `GatedDeltaNetChunkedKernel.epilogue_warp`：`1`。 [gated_delta_net_chunked.py 第 3609 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3609)

<a id="args-d8fa5c7040e1ba"></a> `GatedDeltaNetChunkedKernel.initialize_workspace`：`(grid_dim[0] * grid_dim[1] * grid_dim[2], GatedDeltaNetChunkedKernel.num_tensormaps, GatedDeltaNetChunkedKernel.bytes_per_tensormap)`，`stride=(GatedDeltaNetChunkedKernel.num_tensormaps * GatedDeltaNetChunkedKernel.bytes_per_tensormap, GatedDeltaNetChunkedKernel.bytes_per_tensormap, 1)`。 [gated_delta_net_chunked.py 第 3721 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3721)

<a id="args-4586404429d1c7"></a> `GatedDeltaNetChunkedKernel.kernel`：`(batch_end, mK.shape[1], mK.shape[2])`，`stride=(mK.stride[0], mK.stride[1], mK.stride[2])`。 [gated_delta_net_chunked.py 第 1507 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1507)

<a id="args-db56933a25e4e7"></a> `GatedDeltaNetChunkedKernel.kernel`：`(batch_end, mQ.shape[1], mQ.shape[2])`，`stride=(mQ.stride[0], mQ.stride[1], mQ.stride[2])`。 [gated_delta_net_chunked.py 第 1500 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1500)

<a id="args-67feffdf241e07"></a> `GatedDeltaNetChunkedKernel.kernel`：`(mO.shape[0], batch_end, mO.shape[2])`，`stride=(mO.stride[0], mO.stride[1], mO.stride[2])`。 [gated_delta_net_chunked.py 第 1624 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1624)

<a id="args-7af3ddab240dd4"></a> `GatedDeltaNetChunkedKernel.kernel`：`(mV.shape[0], batch_end, mV.shape[2])`，`stride=(mV.stride[0], mV.stride[1], mV.stride[2])`。 [gated_delta_net_chunked.py 第 1514 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1514)

<a id="args-951b421b51809e"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`(1,)`，`stride=(1,)`。 [gated_delta_net_chunked.py 第 1843 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1843)

<a id="args-aa29071e4abd42"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`(self.threads_per_warp,)`，`stride=(1,)`。 [gated_delta_net_chunked.py 第 1842 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1842)

<a id="args-3fca7e5318b653"></a> `GatedDeltaNetChunkedKernel.tma_qkv_warp`：`1`。 [gated_delta_net_chunked.py 第 1692 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1692)

<a id="args-18386dbb0e5614"></a> `GatedDeltaNetChunkedKernel.transform_partitioned_tensor_layout`：`shape=new_shape`，`stride=new_stride`。 [gated_delta_net_chunked.py 第 3677 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3677)

<a id="args-782c929225f43b"></a> `GemmBase.epilogue`：`self.cta_tile_shape_mnk[:2]`。 [gemm_base.py 第 112 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L112)

<a id="args-02e5926a334ecd"></a> `GemmDGatedMixin.epi_visit_subtile`：`2`。 [gemm_dact.py 第 160 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L160)

<a id="args-67f588e3b3f24a"></a> `GemmGatedMixin.epi_visit_subtile`：`2`。 [gemm_act.py 第 259 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L259)

<a id="args-9fe17fb7cf2f18"></a> `GemmGatedSm120Mixin.epi_make_aux_out_tiled_copy_r2s`：`self.atom_layout_mnk`。 [gemm_act.py 第 329 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L329)

<a id="args-fc95c3c2a067cc"></a> `GemmNormGatedMixin.epi_visit_subtile`：`2`。 [gemm_norm_act.py 第 137 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L137)

<a id="args-9014a9a5d404e1"></a> `GemmSm100.__call__`：`((tma_tensor_sfb.shape[0][0], ((2, 2), y)), tma_tensor_sfb.shape[1], tma_tensor_sfb.shape[2])`，`stride=((tma_tensor_sfb.stride[0][0], ((x, x), 3 * x)), tma_tensor_sfb.stride[1], tma_tensor_sfb.stride[2])`。 [gemm_sm100.py 第 692 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L692)

<a id="args-d49f1a323d9fe1"></a> `GemmSm100._setup_attributes`：`(epi_tile_n // warp_n, warp_n)`，`stride=(1, self.cta_tile_shape_mnk[1] // warp_n)`。 [gemm_sm100.py 第 395 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L395)

<a id="args-5f1bae6cee066d"></a> `GemmSm100._setup_attributes`：`self.cluster_shape_mnk`。 [gemm_sm100.py 第 346 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L346)

<a id="args-45a336e9f50dc0"></a> `GemmSm100.kernel`：`(a_idx_smem_dim, self.a_prefetch_stage)`。 [gemm_sm100.py 第 985 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L985)

<a id="args-7407547f93b9aa"></a> `GemmSm100.kernel`：`cute.slice_(cluster_layout_sfb_vmnk, (0, None, 0, 0)).shape`。 [gemm_sm100.py 第 1206 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1206)

<a id="args-bb400f8f71f467"></a> `GemmSm100.kernel`：`cute.slice_(cluster_layout_vmnk, (0, 0, None, 0)).shape`。 [gemm_sm100.py 第 1136 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1136)

<a id="args-3f4dbb99fc5d88"></a> `GemmSm100.kernel`：`cute.slice_(cluster_layout_vmnk, (0, None, 0, 0)).shape`。 [gemm_sm100.py 第 1186 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1186)

<a id="args-f7f14e98ce9f14"></a> `GemmSm100.kernel`：`self.cta_tile_shape_mnk[:2]`。 [gemm_sm100.py 第 1404 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1404)

<a id="args-488f5778e082a9"></a> `GemmSm120._setup_tiled_mma`：`self.atom_layout_mnk`。 [gemm_sm120.py 第 133 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L133)

<a id="args-d51b9ea2c97d14"></a> `GemmSm120.kernel`：`(1, *cluster_layout_mnk.shape)`。 [gemm_sm120.py 第 203 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L203)

<a id="args-b543df95bcd503"></a> `GemmSm120.kernel`：`cute.slice_(cluster_layout_mnk, (0, None, 0)).shape`。 [gemm_sm120.py 第 299 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L299)

<a id="args-d5f4a08a8eefd2"></a> `GemmSm120.kernel`：`cute.slice_(cluster_layout_mnk, (None, 0, 0)).shape`。 [gemm_sm120.py 第 320 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L320)

<a id="args-8f3dac096cb886"></a> `GemmSm80._setup_tiled_mma`：`self.atom_layout_mnk`。 [gemm_sm80.py 第 128 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L128)

<a id="args-6b50ace7a49818"></a> `GemmSm90._setup_attributes`：`self.cluster_shape_mnk`。 [gemm_sm90.py 第 319 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L319)

<a id="args-0273df7cc6c31a"></a> `GemmSm90.kernel`：`(1, *cluster_layout_mnk.shape)`。 [gemm_sm90.py 第 600 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L600)

<a id="args-fdd39674d088b2"></a> `GemmSm90.kernel`：`cute.slice_(cluster_layout_mnk, (0, None, 0)).shape`。 [gemm_sm90.py 第 699 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L699)

<a id="args-e2fc2d9c6945ad"></a> `GemmSm90.kernel`：`cute.slice_(cluster_layout_mnk, (None, 0, 0)).shape`。 [gemm_sm90.py 第 720 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L720)

<a id="args-5f56825f2c16c2"></a> `GemmSm90.kernel`：`self.mma_warp_groups if const_expr(not self.pingpong) else 1`，`stride=self.num_threads_per_warp_group`。 [gemm_sm90.py 第 768 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L768)

<a id="args-53c8f1d21ffdae"></a> `GemmSymmetricMixin.epilogue`：`self.cta_tile_shape_mnk[:2]`。 [gemm_symmetric.py 第 92 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L92)

<a id="args-0e15d71dbb84f3"></a> `GemmTmaBase._make_gmem_tiled_copy_A`：`(1, copy_elems)`。 [gemm_base.py 第 562 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L562)

<a id="args-28ec2f2794703d"></a> `GemmTmaBase._make_gmem_tiled_copy_A`：`(copy_elems, 1)`。 [gemm_base.py 第 564 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L564)

<a id="args-cb83350d3c8924"></a> `GemmTmaBase._make_gmem_tiled_copy_A`：`(num_threads // shape_dim_1, shape_dim_1)`，`stride=(shape_dim_1, 1)`。 [gemm_base.py 第 550 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L550)

<a id="args-59a0b5d721fc7a"></a> `GemmTmaBase._make_gmem_tiled_copy_A`：`(shape_dim_0, num_threads // shape_dim_0)`，`stride=(1, shape_dim_0)`。 [gemm_base.py 第 557 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L557)

<a id="args-64026fbcf4b62c"></a> `GemmTmaBase.epilog_gmem_copy_and_partition`：`1`。 [gemm_base.py 第 640 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L640)

<a id="args-d51a46525fd382"></a> `GroupedQueryAttentionDecode.decode`：`(1, 1, 1, 1)`。 [gqa_decode.py 第 542 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L542)

<a id="args-2af41c6f1030a2"></a> `GroupedQueryAttentionDecode.decode`：`(blk_tile_n, max_reduction_iters, 2)`。 [gqa_decode.py 第 832 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L832)

[返回cute.make_layout 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
