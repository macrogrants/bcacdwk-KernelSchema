# Python 调用 · 流水、张量和测试实参（8）

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-eacbe8aba1196c"></a> `GatedDeltaNetChunkedKernel.compute_group_0`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 num_matrices `4`，transpose `False`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2330)

<a id="python-c925bc79f30923"></a> `GatedDeltaNetChunkedKernel.compute_group_0`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 num_matrices `4`，transpose `False`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2321)

<a id="python-e3725cf6b0f0c9"></a> `GatedDeltaNetChunkedKernel.compute_group_0`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 num_matrices `4`，transpose `False`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2337)

<a id="python-c0f895d6326995"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 num_matrices `4`，transpose `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3309)

<a id="python-40838981d6cbf6"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 num_matrices `4`，transpose `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3328)

<a id="python-52d5a855277f66"></a> `GatedDeltaNetChunkedKernel.initialize_workspace`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `workspace.iterator`，`cute.make_layout`（`(grid_dim[0] * grid_dim[1] * grid_dim[2], GatedDeltaNetChunkedKernel.num_tensormaps, GatedDeltaNetChunkedKernel.bytes_per_tensormap)`, `stride`=`(GatedDeltaNetChunkedKernel.num_tensormaps * GatedDeltaNetChunkedKernel.bytes_per_tensormap, GatedDeltaNetChunkedKernel.bytes_per_tensormap, 1)`）。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3719)

<a id="python-934635cd3ba892"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cute.nvgpu.cpasync.LoadCacheMode.ALWAYS`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1855)

<a id="python-950b87a5be3fb2"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`。取以 2 为底的对数。本处传入 `tGrGate[i] + 1e-10`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1902)

<a id="python-2b802c49d925f4"></a> `GemmGatedMixin.epi_visit_subtile`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `2`，`1`，`tRS_rD.layout`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L256)

<a id="python-4728c4a3da2e3b"></a> `GemmNormGatedMixin.epi_visit_subtile`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `2`，`1`，`tRS_rD.layout`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L135)

<a id="python-1b944884fee5c8"></a> `GemmSm100.__call__`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `tma_tensor_sfb.iterator`，`cute.make_layout`（`((tma_tensor_sfb.shape[0][0], ((2, 2), y)), tma_tensor_sfb.shape[1], tma_tensor_sfb.shape[2])`, `stride`=`((tma_tensor_sfb.stride[0][0], ((x, x), 3 * x)), tma_tensor_sfb.stride[1], tma_tensor_sfb.stride[2])`）。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L690)

<a id="python-a1a29359b4e2ff"></a> `GemmSm100.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。本处传入 `a_op`，`copy_utils.create_ragged_tensor_for_tma(mA, ragged_dim=1, ptr_shift=False) if varlen_k and (not self.gather_A) else mA`，`a_smem_layout`，`self.mma_tiler`，`self.tiled_mma`，`self.cluster_layout_vmnk.shape`，internal_type `cutlass.TFloat32 if mA.element_type is Float32 else None`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L616)

<a id="python-69554542995c4a"></a> `GemmSm100.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。本处传入 `b_op`，`copy_utils.create_ragged_tensor_for_tma(mB, ragged_dim=1) if varlen_k else mB`，`b_smem_layout`，`self.mma_tiler`，`self.tiled_mma`，`self.cluster_layout_vmnk.shape`，internal_type `cutlass.TFloat32 if mB.element_type is Float32 else None`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L644)

<a id="python-735cc794c06498"></a> `GemmSm100.kernel`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1291)

<a id="python-2cc78692bdf29b"></a> `GemmSm100.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `cute.recast_ptr(cute.recast_ptr(mT.iterator, dtype=Float32) + cute.assume(acc_tmem_col_offset * (acc_producer_state.phase * 2 - 1), divby=acc_tmem_col_offset), dtype=self.sf_dtype)`，`mT.layout`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1530)

<a id="python-efac3ab0919bc7"></a> `GemmSm100.make_ab_pipeline`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `ab_pipeline_mbar_ptr`，环形缓冲级数 `self.ab_stage`，生产参与组 `ab_pipeline_producer_group`，消费参与组 `ab_pipeline_consumer_group`，该阶段预期事务字节 `self.num_tma_load_bytes`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2131)

<a id="python-76713bb18b521a"></a> `GemmSm100.make_acc_pipeline`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `acc_pipeline_mbar_ptr`，环形缓冲级数 `self.num_acc_stage`，生产参与组 `acc_pipeline_producer_group`，消费参与组 `acc_pipeline_consumer_group`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2173)

<a id="python-59db34591e6eff"></a> `GemmSm100.make_sched_pipeline`。按指定组的到达/释放轮换缓冲 stage。本处传入 屏障存储 `sched_pipeline_mbar_ptr`，环形缓冲级数 `self.sched_stage`，生产参与组 `sched_pipeline_producer_group`，消费参与组 `sched_pipeline_consumer_group`，consumer_mask `None if const_expr(cluster_size == 1) else 0`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2202)

<a id="python-5c46a53261ad31"></a> `GemmSm90._compute_stages`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `epi_tile`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1274)

<a id="python-46a6facb78c011"></a> `GemmSm90._setup_tiled_mma`。构造具名矩阵运算的基础 atom。本处传入 `self.tiled_mma.op`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L285)

<a id="python-51bf4ecfee3d03"></a> `GemmSm90.make_sched_pipeline`。按指定组的到达/释放轮换缓冲 stage。本处传入 屏障存储 `sched_pipeline_mbar_ptr`，环形缓冲级数 `self.sched_stage`，生产参与组 `sched_pipeline_producer_group`，消费参与组 `sched_pipeline_consumer_group`，consumer_mask `None if const_expr(cluster_size == 1) else 0`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1227)

<a id="python-35c5cb878b7fef"></a> `GemmSm90.pingpong_barrier_arrive`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(barrier) + warp_group_idx`，number_of_threads `2 * self.num_threads_per_warp_group`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1207)

<a id="python-76fbde401d2b07"></a> `GemmTmaBase._make_gmem_tiled_copy_A`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L540)

<a id="python-06a91975e83cda"></a> `GemmTmaBase._make_tma_atoms_and_tensors`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L728)

<a id="python-9a95eaf54d9523"></a> `GemmTmaBase._make_tma_epi_atoms_and_tensors`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L711)

<a id="python-e5b83684201d82"></a> `GemmTmaBase._make_tma_epi_atoms_and_tensors`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L710)

<a id="python-ccc3fac7eae2b8"></a> `GemmTmaBase._make_tma_epi_atoms_and_tensors`。按相同逻辑形状产生用于坐标识别的布局。本处传入 `tensor_d.shape`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L708)

<a id="python-b557da7c6b4c9a"></a> `GemmTmaBase.make_epi_pipeline`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `epi_pipeline_mbar_ptr`，环形缓冲级数 `self.epi_c_stage`，生产参与组 `epi_pipeline_producer_group`，消费参与组 `epi_pipeline_consumer_group`，该阶段预期事务字节 `tx_count`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L682)

<a id="python-bb9d7848993001"></a> `GroupedQueryAttentionDecode.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L377)

<a id="python-165929ad465280"></a> `GroupedQueryAttentionDecode.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L373)

<a id="python-5996f2b17f24f6"></a> `GroupedQueryAttentionDecode.decode`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L608)

<a id="python-26bf27c24cf04e"></a> `GroupedQueryAttentionDecode.decode`。在同一 phase 报告到达并增加预期事务字节，完成须满足两套计数。本处传入 `mbar_ptr`，`expect_tx_bytes`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L694)

<a id="python-0f8b0796bc6126"></a> `GroupedQueryAttentionDecode.decode`。在同一 phase 报告到达并增加预期事务字节，完成须满足两套计数。本处传入 `q_load_mbar`，`expect_tx_bytes`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L705)

<a id="python-8443921f1c84e5"></a> `GroupedQueryAttentionDecode.reduction_cluster`。取以 2 为底的对数。本处传入 `tRrL_final.load()`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1811)

<a id="python-e25e4aa1169c4a"></a> `GroupedQueryAttentionDecode.reduction_kernel`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1913)

<a id="python-dfdd17e4834b49"></a> `GroupedQueryAttentionDecode.reduction_kernel`。取以 2 为底的对数。本处传入 `sum_final`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1968)

<a id="python-b7d36200a43661"></a> `GroupedQueryAttentionDecode.reduction_none`。取以 2 为底的对数。本处传入 `colsum`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1636)

<a id="python-be397322c902a4"></a> `GroupedQueryAttentionDecodePaged.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L367)

<a id="python-c6d9b52281d2e1"></a> `GroupedQueryAttentionDecodePaged.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L363)

<a id="python-591be227893192"></a> `GroupedQueryAttentionDecodePaged.__call__`。取以 2 为底的对数。本处传入 `threshold_scale_factor`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L424)

<a id="python-43ba3226c58c7a"></a> `GroupedQueryAttentionDecodePaged.decode`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L641)

<a id="python-ca9ace8e91cd47"></a> `GroupedQueryAttentionDecodePaged.decode`。取以 2 为底的对数。本处传入 `Float32(seqlen)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1453)

<a id="python-8cb43ae053f723"></a> `GroupedQueryAttentionDecodePaged.decode`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L621)

<a id="python-c8b5c1353a8864"></a> `GroupedQueryAttentionDecodePaged.decode`。在同一 phase 报告到达并增加预期事务字节，完成须满足两套计数。本处传入 `mbar_ptr`，`expect_tx_bytes`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L731)

<a id="python-6b8e3caa5fe353"></a> `GroupedQueryAttentionDecodePaged.decode`。在同一 phase 报告到达并增加预期事务字节，完成须满足两套计数。本处传入 `q_load_mbar`，`expect_tx_bytes`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L742)

<a id="python-0eb4d341d13e3b"></a> `KDAChunkwise.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L668)

<a id="python-0f93ca1e3815b7"></a> `KDAChunkwise.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `self.cta_group`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L667)

<a id="python-d3d908f51f70ae"></a> `KDAChunkwise.__call__`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `o`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L841)

<a id="python-b6634a718062ed"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `False`，num_matrices `2`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5156)

<a id="python-44586f57fa62a8"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `True`，num_matrices `2`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5160)

<a id="python-3e0f8064574629"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 transpose `False`，num_matrices `2`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5164)

<a id="python-70a1027a1ae66c"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5184)

<a id="python-742b2eee4e59af"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`。选择支持 FP16/BF16 的 warp 级 MMA atom，形状与累加类型由实例决定。本处传入 ab_dtype `dtype`，acc_dtype `self.acc_dtype`，shape_mnk `mma_atom_shape`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5144)

<a id="python-92e682d894b069"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `False`，num_matrices `4`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5292)

<a id="python-a9150512e0a75f"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `True`，num_matrices `4`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5296)

<a id="python-9b15ccdc571e1b"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 transpose `False`，num_matrices `4`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5300)

<a id="python-4e9a177a7a62e0"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`。选择支持 FP16/BF16 的 warp 级 MMA atom，形状与累加类型由实例决定。本处传入 ab_dtype `mat.element_type`，acc_dtype `self.acc_dtype`，shape_mnk `mma_atom_shape`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5272)

<a id="python-35ed76f91f93be"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `False`，num_matrices `1`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5017)

<a id="python-ffb35db220658b"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `True`，num_matrices `1`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5018)

<a id="python-fbf958347bd010"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 transpose `False`，num_matrices `1`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5019)

<a id="python-f30479e37b8b4a"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `mma_atom_shape`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5057)

<a id="python-04b974ad3453c4"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `mma_atom_shape`，`(1, None, 1)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5056)

<a id="python-273e27005e4f3c"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`。选择支持 FP16/BF16 的 warp 级 MMA atom，形状与累加类型由实例决定。本处传入 ab_dtype `dtype`，acc_dtype `self.acc_dtype`，shape_mnk `mma_atom_shape`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5007)

<a id="python-e7ad9ae71a0192"></a> `KDAChunkwise.epilog_tmem_copy_and_partition`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4631)

<a id="python-f41f9880390b15"></a> `KDAChunkwise.kernel`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `False`，num_matrices `4`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2267)

<a id="python-b8dddd370c657c"></a> `KDAChunkwise.kernel`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `False`，num_matrices `4`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3371)

<a id="python-09173ed82c8496"></a> `KDAChunkwise.kernel`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `False`，num_matrices `4`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3372)

<a id="python-4d1db327d2065f"></a> `KDAChunkwise.kernel`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `False`，num_matrices `4`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3409)

<a id="python-23f70f7804c7dd"></a> `KDAChunkwise.kernel`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 transpose `False`，num_matrices `2`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3373)

<a id="python-b06d924f84b95b"></a> `KDAChunkwise.kernel`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 transpose `False`，num_matrices `4`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2268)

<a id="python-088bba9fe0c154"></a> `KDAChunkwise.kernel`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 transpose `False`，num_matrices `4`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3410)

<a id="python-90de5e3b183c16"></a> `KDAChunkwise.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.g_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([*self.cuda_warp_ids, *self.cuda_subchunk_warp_ids]))`，该阶段预期事务字节 `self.tma_copy_g_bytes`，屏障存储 `storage.load_g_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1026)

<a id="python-d3bdfa3e4b6387"></a> `KDAChunkwise.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.k_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([*self.cuda_warp_ids, *self.cuda_subchunk_warp_ids]))`，该阶段预期事务字节 `self.tma_copy_k_bytes`，屏障存储 `storage.load_k_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L972)

<a id="python-1027a42a30edab"></a> `KDAChunkwise.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.q_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([*self.cuda_warp_ids, *self.cuda_subchunk_warp_ids]))`，该阶段预期事务字节 `self.tma_copy_q_bytes`，屏障存储 `storage.load_q_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L957)

<a id="python-f33f132e82336d"></a> `KDAChunkwise.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.v_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len(self.cuda_warp_ids))`，该阶段预期事务字节 `self.tma_copy_v_bytes`，屏障存储 `storage.load_v_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L994)

<a id="python-2ae2ec3bc11eff"></a> `KDAChunkwise.kernel`。参与 warpgroup 申请额外寄存器预算，需满足配套资源释放。本处传入 `self.num_regs_cuda`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1958)

<a id="python-fee1ca8376c3f8"></a> `KDAChunkwise.kernel`。参与 warpgroup 申请额外寄存器预算，需满足配套资源释放。本处传入 `self.num_regs_subchunk`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3356)

<a id="python-61fc7fe4c3eb49"></a> `KDAChunkwise.kernel`。参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多。本处传入 `self.num_regs_others`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1520)

<a id="python-7e59252158e0ed"></a> `KDAChunkwise.kernel`。参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多。本处传入 `self.num_regs_others`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1639)

<a id="python-328ae9a8245739"></a> `KDAChunkwise.kernel`。参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多。本处传入 `self.num_regs_others`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4049)

[返回Python 调用 专题](layout-and-pipelines.md#stages) · [GPU Wiki 目录](../../README.md)
