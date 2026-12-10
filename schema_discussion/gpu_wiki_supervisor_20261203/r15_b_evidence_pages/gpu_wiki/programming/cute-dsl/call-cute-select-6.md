# cute.select · 调用时的参数与作用域（6）

按 mode 序号选择子结构，顺序影响输出坐标。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-e797adcc61ae32"></a> `PagedKVManager.load_KV`：`sX_pi.layout`，`mode=[1, 0]`。 [paged_kv.py 第 195 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/paged_kv.py#L195)

<a id="args-1bf44dbbf3dee5"></a> `PersistentDenseGemmKernel.__call__`：`self.c_smem_layout_staged`，`mode=[0, 1]`。 [dense_gemm_persistent.py 第 502 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L502)

<a id="args-80dd5d47a36f7c"></a> `RotaryKernel.__call__`：`t.layout`，`mode=x_layout_transpose`。 [rotary.py 第 98 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L98)

<a id="args-c55264e8555302"></a> `TensorSpec._make_tma_atom`：`self.smem_layout()`，`mode=[0, 1]`。 [tensor_spec.py 第 329 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L329)

<a id="args-1fed3bf8c258bd"></a> `TensorSpec._make_tma_atom`：`self.smem_layout()`，`mode=modes`。 [tensor_spec.py 第 318 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L318)

<a id="args-08639f62acfea7"></a> `TensorSpec.tma_copy_bytes`：`self.smem_layout()`，`mode=modes`。 [tensor_spec.py 第 306 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L306)

<a id="args-e293112d04ce1a"></a> `TileScheduler.Params.create`：`args.problem_shape_ntile_mnl`，`mode=[0, 1]`。 [tile_scheduler.py 第 93 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L93)

<a id="args-49ef61ed8855cf"></a> `TriangularTileScheduler.Params.create`：`args.problem_shape_ntile_mnl`，`mode=[0, 1]`。 [tile_scheduler.py 第 618 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L618)

<a id="args-9cedffb422731f"></a> `VarlenMTileScheduler.Params.create`：`args.problem_shape_ntile_mnl`，`mode=[0, 1]`。 [tile_scheduler.py 第 852 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L852)

<a id="args-84aa3f9b2d5ad4"></a> `_FullyFusedDeltaRuleSm120.__call__`：`k_storage_layout_sd`，`[1, 0, 2]`。 [delta_rule_sm120.py 第 1498 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1498)

<a id="args-0bdb54fa844679"></a> `_FullyFusedDeltaRuleSm120.__call__`：`v_storage_layout_sd`，`[1, 0, 2]`。 [delta_rule_sm120.py 第 1507 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1507)

<a id="args-7a5e1e6efd318e"></a> `_FullyFusedDeltaRuleSm120.kernel`：`k_layout_sd`，`[1, 0, 2]`。 [delta_rule_sm120.py 第 1738 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1738)

<a id="args-7aba2c59744eae"></a> `_FullyFusedDeltaRuleSm120.kernel`：`v_layout_sd`，`[1, 0, 2]`。 [delta_rule_sm120.py 第 1750 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1750)

<a id="args-0429b3333c6def"></a> `_FullyFusedDeltaRuleSm90.__call__`：`k_storage_layout_sd`，`[1, 0, 2]`。 [delta_rule_sm90.py 第 1779 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1779)

<a id="args-1ac00fddb3a230"></a> `_FullyFusedDeltaRuleSm90.__call__`：`v_storage_layout_sd`，`[1, 0, 2]`。 [delta_rule_sm90.py 第 1788 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1788)

<a id="args-4d933627e1ccf2"></a> `_FullyFusedDeltaRuleSm90.kernel`：`k_layout_sd`，`[1, 0, 2]`。 [delta_rule_sm90.py 第 2026 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2026)

<a id="args-14fd391b377d3c"></a> `_FullyFusedDeltaRuleSm90.kernel`：`v_layout_sd`，`[1, 0, 2]`。 [delta_rule_sm90.py 第 2038 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2038)

<a id="args-9ac8ece8283fd6"></a> `_get_lane_warp_layouts`：`ref2lane`，`[0]`。 [epi_ops.py 第 121 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L121)

<a id="args-354389fe6652cd"></a> `_get_lane_warp_layouts`：`ref2lane`，`[1]`。 [epi_ops.py 第 122 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L122)

<a id="args-da024926d5326f"></a> `_get_lane_warp_layouts`：`ref2warp`，`[0]`。 [epi_ops.py 第 128 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L128)

<a id="args-88f33e13ec1d2f"></a> `_get_lane_warp_layouts`：`ref2warp`，`[1]`。 [epi_ops.py 第 129 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L129)

<a id="args-cd6683cd629c3d"></a> `_make_tiled_tma_atom_from_cta_v_map`：`smem_layout`，`mode=list(range(map_rank))`。 [tma.py 第 56 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L56)

<a id="args-b0029b08d1840c"></a> `_sm100_smem_tile_shape`：`smem_layout`，`mode=[0, 1, 2]`。 [smem.py 第 114 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/smem.py#L114)

<a id="args-c39feae887e0d3"></a> `bmm`：`a.layout`，`mode=[1, 2, 0]`。 [dense_gemm_persistent.py 第 1401 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1401)

<a id="args-1a08fc69c26236"></a> `bmm`：`b.layout`，`mode=[2, 1, 0]`。 [dense_gemm_persistent.py 第 1403 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1403)

<a id="args-a3daad99092be7"></a> `bmm`：`c.layout`，`mode=[1, 2, 0]`。 [dense_gemm_persistent.py 第 1405 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1405)

<a id="args-8e70990d231042"></a> `build_fmha_launch_params`：`k_smem_layout_staged`，`mode=[0, 1, 2]`。 [collective_builder.py 第 138 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L138)

<a id="args-c30a3b57993907"></a> `build_fmha_launch_params`：`o_smem_layout_staged`，`mode=[0, 1]`。 [collective_builder.py 第 156 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L156)

<a id="args-a3869f16eedc01"></a> `build_fmha_launch_params`：`q_smem_layout_staged`，`mode=[0, 1, 2]`。 [collective_builder.py 第 129 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L129)

<a id="args-e9d2f089f74df0"></a> `build_fmha_launch_params`：`v_smem_layout_staged`，`mode=[0, 1, 2]`。 [collective_builder.py 第 147 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L147)

<a id="args-028a078672bbb8"></a> `build_mla_fp8_launch_params`：`kc_latent_smem_layout_for_tma`，`mode=[0]`。 [collective_builder.py 第 773 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L773)

<a id="args-343e4fd2eed9d8"></a> `build_mla_fp8_launch_params`：`kc_latent_smem_layout_staged`，`mode=[0, 1, 2]`。 [collective_builder.py 第 823 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L823)

<a id="args-294ed1da1d6eaf"></a> `build_mla_fp8_launch_params`：`kc_rope_smem_layout_for_tma`，`mode=[0]`。 [collective_builder.py 第 783 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L783)

<a id="args-03c938ce57143a"></a> `build_mla_fp8_launch_params`：`kc_rope_smem_layout_staged`，`mode=[0, 1, 2]`。 [collective_builder.py 第 831 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L831)

<a id="args-a9a503c262b840"></a> `build_mla_fp8_launch_params`：`q_latent_smem_layout_staged`，`mode=[0, 1, 2]`。 [collective_builder.py 第 754 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L754)

<a id="args-39276d5a8fa727"></a> `build_mla_fp8_launch_params`：`q_rope_smem_layout_staged`，`mode=[0, 1, 2]`。 [collective_builder.py 第 763 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L763)

<a id="args-e4ae7bef3eb08c"></a> `build_mla_fp8_launch_params`：`vc_smem_layout_for_tma`，`mode=[0]`。 [collective_builder.py 第 794 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L794)

<a id="args-4f914d4c93bf2e"></a> `build_mla_fp8_launch_params`：`vc_smem_layout_staged`，`mode=[0, 1, 2]`。 [collective_builder.py 第 841 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L841)

<a id="args-c70aafde25db4c"></a> `build_mla_launch_params`：`kc_smem_layout_for_tma`，`mode=[0]`。 [collective_builder.py 第 450 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L450)

<a id="args-fc5c01d11252e4"></a> `build_mla_launch_params`：`kc_smem_layout_staged`，`mode=[0, 1, 2]`。 [collective_builder.py 第 496 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L496)

<a id="args-4dd5cb33cff8b0"></a> `build_mla_launch_params`：`q_latent_smem_layout_staged`，`mode=[0, 1, 2]`。 [collective_builder.py 第 431 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L431)

<a id="args-34af9ff05d989a"></a> `build_mla_launch_params`：`q_rope_smem_layout_staged`，`mode=[0, 1, 2]`。 [collective_builder.py 第 440 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L440)

<a id="args-da290faf3a8a2d"></a> `build_mla_launch_params`：`vc_smem_layout_for_tma`，`mode=[0]`。 [collective_builder.py 第 470 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L470)

<a id="args-d9ad8c50a0704e"></a> `dKGemmKernel.__call__`：`I.layout`，`[1, 0]`。 [flash_bwd_mla_dk_sm100.py 第 162 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L162)

<a id="args-3fd2566a9c63a2"></a> `dKGemmKernel.__call__`：`Q.layout`，`[2, 1, 0]`。 [flash_bwd_mla_dk_sm100.py 第 163 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L163)

<a id="args-b4670f3b52cab6"></a> `dKGemmKernel.__call__`：`dKaccum.layout`，`[1, 0]`。 [flash_bwd_mla_dk_sm100.py 第 164 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L164)

<a id="args-0f28d63a7558e2"></a> `dKGemmKernel.__call__`：`dS.layout`，`[2, 1, 0]`。 [flash_bwd_mla_dk_sm100.py 第 161 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L161)

<a id="args-6bed34071e2896"></a> `dKGemmKernel.epilogue_scatter_reduce`：`sC.layout`，`[1, 0, 2]`。 [flash_bwd_mla_dk_sm100.py 第 1053 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1053)

<a id="args-81ed98a7552d2d"></a> `dQdQvGemmKernel.__call__`：`sdQ_layout`，`mode=[0, 1]`。 [flash_bwd_mla_dq_dqv_sm100.py 第 325 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L325)

<a id="args-2b6907218503d4"></a> `dQdQvGemmKernel.__call__`：`sdQv_layout`，`mode=[0, 1]`。 [flash_bwd_mla_dq_dqv_sm100.py 第 319 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L319)

<a id="args-91771b1b7d577a"></a> `host_function`：`a_smem_layout`，`mode=[0, 1, 2]`。 [dense_gemm_2.py 第 335 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L335)

<a id="args-edc3f7ae0859a6"></a> `host_function`：`b_smem_layout`，`mode=[0, 1, 2]`。 [dense_gemm_2.py 第 336 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L336)

<a id="args-fddc8ad666fe32"></a> `host_function`：`c_smem_layout`，`mode=[0, 1]`。 [dense_gemm_7min.py 第 626 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L626)

<a id="args-ebadda8b2beb24"></a> `host_function`：`cta_tile_shape_mnk`，`mode=[0, 1]`。 [dense_gemm_7min.py 第 654 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L654)

<a id="args-be16c25b3e1065"></a> `kernel`：`a_smem_layout`，`mode=[0, 1, 2]`。 [dense_gemm_2.py 第 150 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L150)

<a id="args-bcf8e97b78e23e"></a> `kernel`：`b_smem_layout`，`mode=[0, 1, 2]`。 [dense_gemm_2.py 第 151 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L151)

<a id="args-1ed22252cc651b"></a> `kernel`：`cluster_layout_vmnk`，`mode=[1]`。 [dense_gemm_7min.py 第 278 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L278)

<a id="args-7d0cf140e7f6d9"></a> `kernel`：`cluster_layout_vmnk`，`mode=[2]`。 [dense_gemm_7min.py 第 277 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L277)

<a id="args-b7c0af79762877"></a> `kernel`：`mma_tiler_mnk`，`mode=[0, 2]`。 [dense_gemm_7min.py 第 260 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L260)

<a id="args-820e496a13bc87"></a> `make_paged_tiled_tma_atom`：`cta_v_map`，`mode=[0, 2]`。 [collective_builder.py 第 267 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L267)

<a id="args-4bc7a06f28afec"></a> `make_paged_tiled_tma_atom`：`cta_v_map`，`mode=[0]`。 [collective_builder.py 第 275 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L275)

<a id="args-9e3d999f976838"></a> `select`：`a.layout`，`mode`。 [layout_utils.py 第 18 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L18)

[返回cute.select 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
