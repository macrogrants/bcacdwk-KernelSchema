# cute.size · 调用时的参数与作用域（12）

读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-722f19131b5c6e"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tiled_mma.thr_id.shape`。 [dense_blockscaled_gemm_sm103.py 第 626 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L626)

<a id="args-4947dfe4e799b1"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tiled_mma.tv_layout_A[1][0]`。 [dense_blockscaled_gemm_sm103.py 第 801 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L801)

<a id="args-d3bf39587e8ed7"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tiled_mma.tv_layout_B[1][0]`。 [dense_blockscaled_gemm_sm103.py 第 812 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L812)

<a id="args-5c88f337803505"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_a`：`tiled_mma.thr_layout_vmnk.shape[0]`。 [dense_blockscaled_gemm_sm103.py 第 1777 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1777)

<a id="args-79ee48641f7e52"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_b`：`tiled_mma.thr_id.shape`。 [dense_blockscaled_gemm_sm103.py 第 1817 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1817)

<a id="args-df752c66c70c31"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_sfa`：`cute.filter_zeros(sfa_smem_atom_layout)`。 [dense_blockscaled_gemm_sm103.py 第 1896 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1896)

<a id="args-411430ee876a3c"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_sfb`：`cute.filter_zeros(sfb_smem_atom_layout)`。 [dense_blockscaled_gemm_sm103.py 第 1959 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1959)

<a id="args-1741263c348e16"></a> `Sm103BlockScaledPersistentDenseGemmKernel.wrapper`：`mA`，`mode=[0]`。 [dense_blockscaled_gemm_sm103.py 第 2512 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2512)

<a id="args-d409ee0fc6e748"></a> `Sm103BlockScaledPersistentDenseGemmKernel.wrapper`：`mA`，`mode=[1]`。 [dense_blockscaled_gemm_sm103.py 第 2513 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2513)

<a id="args-c68537d5f3f86d"></a> `Sm103BlockScaledPersistentDenseGemmKernel.wrapper`：`mB`，`mode=[0]`。 [dense_blockscaled_gemm_sm103.py 第 2514 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2514)

<a id="args-9951747e8b27bc"></a> `Softmax.finalize`：`row_sum`。 [softmax.py 第 207 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L207)

<a id="args-12432580698d4a"></a> `Softmax.finalize`：`sink_val`。 [softmax.py 第 198 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L198)

<a id="args-18089cb2118ec0"></a> `Softmax.kernel`：`mX`，`mode=[0]`。 [softmax.py 第 102 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L102)

<a id="args-58142c593e47e2"></a> `Softmax.kernel`：`tiled_copy`。 [softmax.py 第 130 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L130)

<a id="args-dbf195188af2f1"></a> `Softmax.online_softmax`：`row_max`。 [softmax.py 第 150 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L150)

<a id="args-21a910eb9c61d1"></a> `Softmax.rescale_O`：`row_scale`。 [softmax.py 第 238 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L238)

<a id="args-498edbe31c8965"></a> `SoftmaxBackward.kernel`：`mdY`，`mode=[0]`。 [softmax.py 第 290 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L290)

<a id="args-94075d059b5ec7"></a> `SoftmaxBackward.kernel`：`tiled_copy`。 [softmax.py 第 323 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L323)

<a id="args-7b2f72eb9f669b"></a> `SoftmaxRole.softmax_epilog`：`tTMrO`。 [softmax.py 第 437 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L437)

<a id="args-4067b2898f03e1"></a> `SoftmaxRole.step`：`tTMEM_LOADrS`。 [softmax.py 第 208 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L208)

<a id="args-f0248ef6990bf8"></a> `SoftmaxRole.step`：`tTMEM_LOADrS_frg`，`mode=[0]`。 [softmax.py 第 216 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L216)

<a id="args-e87ce4fde620d7"></a> `SoftmaxRole.step`：`tTMEM_LOADrS_frg_r`，`mode=[0]`。 [softmax.py 第 330 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L330)

<a id="args-3aa9d5b9b87506"></a> `SoftmaxSm100.apply_exp2_convert`：`acc_S_row`。 [softmax.py 第 359 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L359)

<a id="args-2399087346830a"></a> `SoftmaxSm100.apply_exp2_convert`：`acc_S_row.shape`。 [softmax.py 第 356 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L356)

<a id="args-0f7a486ac9e65a"></a> `SoftmaxSm100.apply_exp2_convert`：`acc_S_row_frg`，`mode=[0]`。 [softmax.py 第 366 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L366)

<a id="args-a7bd03c88b7f25"></a> `SoftmaxSm100.scale_apply_exp2_convert`：`acc_S_row`。 [softmax.py 第 418 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L418)

<a id="args-8cd4dace891d51"></a> `SoftmaxSm100.scale_apply_exp2_convert`：`acc_S_row.shape`。 [softmax.py 第 398 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L398)

<a id="args-2f7c3db33aa93e"></a> `SoftmaxSm100.scale_apply_exp2_convert`：`acc_S_row_frg`，`mode=[0]`。 [softmax.py 第 425 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L425)

<a id="args-06f39aa9da9485"></a> `SoftmaxSm100.scale_subtract_rowmax`：`acc_S_row.shape`。 [softmax.py 第 336 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L336)

<a id="args-ed1c4d194071fd"></a> `StaticPersistentTileScheduler.Params.create`：`args.cluster_shape_mn`。 [tile_scheduler.py 第 299 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L299)

<a id="args-a0c196ee8a90b9"></a> `TF32.convert_fp32_to_tf32_residual`：`residual`。 [helpers.py 第 68 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L68)

<a id="args-9206061d92f074"></a> `TF32.convert_tf32_c_to_kpermuted_a`：`tCrA`。 [helpers.py 第 76 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L76)

<a id="args-dec7477bb68cf0"></a> `TF32.convert_tf32_c_to_kpermuted_a`：`tCrA`，`mode=[1]`。 [helpers.py 第 78 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L78)

<a id="args-91b3618889f73d"></a> `TF32.convert_tf32_c_to_kpermuted_a`：`tCrA`，`mode=[2]`。 [helpers.py 第 79 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L79)

<a id="args-2433b1ef24932a"></a> `TF32.load_tf32_kpermuted_b`：`tCrB`，`mode=[1]`。 [helpers.py 第 94 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L94)

<a id="args-7220e1d192e438"></a> `TF32.load_tf32_kpermuted_b`：`tCrB`，`mode=[2]`。 [helpers.py 第 95 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L95)

<a id="args-aedfb6ebae9e8d"></a> `TileLoad.smem_bytes`：`cute.shape(epi_tile)`。 [epi_ops.py 第 624 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L624)

<a id="args-291addf7be2c3e"></a> `TileScheduler.Params.create`：`problem_shape_ncluster_mn`。 [tile_scheduler.py 第 101 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L101)

<a id="args-6d228e0aadd008"></a> `TileScheduler._delinearize_work_idx`：`params.cluster_shape_mnk`，`loc=loc`，`ip=ip`。 [tile_scheduler.py 第 338 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L338)

<a id="args-40deef70937068"></a> `TileScheduler._delinearize_work_idx`：`params.problem_shape_ncluster_mnl`。 [tile_scheduler.py 第 331 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L331)

<a id="args-c593f370856d85"></a> `TileScheduler._delinearize_work_idx`：`params.problem_shape_ncluster_mnl[:2]`。 [tile_scheduler.py 第 329 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L329)

<a id="args-a3413add0597f9"></a> `TileScheduler._fetch_next_work_idx`：`params.cluster_shape_mnk`，`loc=loc`，`ip=ip`。 [tile_scheduler.py 第 396 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L396)

<a id="args-d7ba0424a45da1"></a> `TileScheduler._fetch_next_work_idx`：`params.problem_shape_ncluster_mnl`。 [tile_scheduler.py 第 419 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L419)

<a id="args-f4e48ee9c2d096"></a> `TileScheduler._init_clc_mbarrier`：`sched_smem`，`mode=[0]`。 [tile_scheduler.py 第 175 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L175)

<a id="args-93408cc9ad501f"></a> `TileScheduler.create`：`sched_smem`，`mode=[1]`。 [tile_scheduler.py 第 222 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L222)

<a id="args-cdb83ebad25130"></a> `TileScheduler.get_grid_shape`：`params.cluster_shape_mnk`。 [tile_scheduler.py 第 257 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L257)

<a id="args-424751d9d52258"></a> `TileScheduler.get_grid_shape`：`params.cluster_shape_mnk`，`loc=loc`，`ip=ip`。 [tile_scheduler.py 第 258 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L258)

<a id="args-a7bed50a619269"></a> `TileScheduler.get_grid_shape`：`params.problem_shape_ncluster_mnl`，`loc=loc`，`ip=ip`。 [tile_scheduler.py 第 255 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L255)

<a id="args-2541a3ef3a95cd"></a> `TileScheduler.get_grid_shape`：`params.problem_shape_ncluster_mnl[:2]`。 [tile_scheduler.py 第 250 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L250)

<a id="args-61cdd6dceab5d8"></a> `TileStore.smem_bytes`：`cute.shape(epi_tile)`。 [epi_ops.py 第 509 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L509)

<a id="args-362faa3022c506"></a> `TmemOperandA.view`：`self.mma.tiled_mma.thr_id.shape`。 [tmem.py 第 189 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L189)

<a id="args-f8eccf54861cef"></a> `TopK.kernel`：`tXrX_i32`。 [topk.py 第 118 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L118)

<a id="args-04e39d3d51f94a"></a> `TopK.kernel`：`topk_vals_i32`。 [topk.py 第 159 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L159)

<a id="args-cedd8348e590f3"></a> `TopK.kernel`：`topk_vals_out.shape`，`[1]`。 [topk.py 第 210 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L210)

<a id="args-f642c9fbee90cc"></a> `TopK.kernel`：`topk_vals_split`，`mode=[1]`。 [topk.py 第 171 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L171)

<a id="args-a125a2db01f469"></a> `TopK.kernel`：`tv_layout.shape[1]`。 [topk.py 第 115 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L115)

<a id="args-bc06770c997c36"></a> `TriangularTileScheduler._delinearize_work_idx`：`params.cluster_shape_mnk`，`loc=loc`，`ip=ip`。 [tile_scheduler.py 第 796 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L796)

<a id="args-480822dacb1be2"></a> `TriangularTileScheduler.create`：`sched_smem`，`mode=[1]`。 [tile_scheduler.py 第 680 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L680)

<a id="args-a3c5d9abc26d10"></a> `TriangularTileScheduler.get_grid_shape`：`num_ctas_mnl`，`loc=loc`，`ip=ip`。 [tile_scheduler.py 第 715 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L715)

<a id="args-0fa6d57f9763ec"></a> `TriangularTileScheduler.get_grid_shape`：`params.cluster_shape_mnk`，`loc=loc`，`ip=ip`。 [tile_scheduler.py 第 716 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L716)

<a id="args-8c95c62775af97"></a> `VarlenMTileScheduler.create`：`sched_smem`，`mode=[1]`。 [tile_scheduler.py 第 967 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L967)

<a id="args-d4751c440e9ee3"></a> `VecLoad.begin`：`mVec`，`mode=[0]`。 [epi_ops.py 第 358 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L358)

<a id="args-fca599bea6a887"></a> `VecLoad.begin`：`tVsV.shape[1]`。 [epi_ops.py 第 359 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L359)

<a id="args-a447676f4c4530"></a> `_FullyFusedDeltaRuleSm120.__call__`：`k_smem_layout`。 [delta_rule_sm120.py 第 1539 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1539)

<a id="args-18f8a79c79be57"></a> `_FullyFusedDeltaRuleSm120.__call__`：`q_smem_layout`。 [delta_rule_sm120.py 第 1538 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1538)

[返回cute.size 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
