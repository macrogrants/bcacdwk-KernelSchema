# SM100 · 算法实参和分发对象（5）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-c7049153c84f59d"></a> `GemmSm100.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierGemm.Epilogue), num_threads=self.num_epi_warps * cute.arch.WARP_SIZE`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L208)

<a id="operand-991f1225d8a4d73"></a> `GemmSm100._setup_attributes`。向上对齐到给定粒度后再分配或切块。实参 `self.mma_inst_shape_mnk[1], 128`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L270)

<a id="operand-cdf1b13a759deda"></a> `GemmSm100._setup_attributes`。在兼容的形状与 stride 上合并相邻 mode。实参 `epi_tile_n_layout`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L398)

<a id="operand-2f6b5edcae5bb5c"></a> `GemmSm100._setup_attributes`。查询该接口用于 TMEM 分配的最大列数。实参 `'sm_100'`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L486)

<a id="operand-af522897406a17e"></a> `GemmSm100.epi_load_acc_subtile`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1971)

<a id="operand-48eb9ca38cccb70"></a> `GemmSm100.epilog_smem_load_and_partition`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2091)

<a id="operand-0a6ee0593de32ac"></a> `GemmSm100.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L920)

<a id="operand-9393d09758c39b9"></a> `GemmSm100.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierGemm.TmemPtr), num_threads=cute.arch.WARP_SIZE * len((self.mma_warp_id, *self.epilog_warp_id))`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L960)

<a id="operand-3cb4d189de80048"></a> `GemmSm100.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierGemm.EpilogueLoad), num_threads=(self.num_ab_load_warps + 1) * cute.arch.WARP_SIZE`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1031)

<a id="operand-59be47c3bb18998"></a> `GemmSm100.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1046)

<a id="operand-a9574bb435ddf0a"></a> `GemmSm100.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1267)

<a id="operand-4f1a20b5f53a7ef"></a> `GemmSm100.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1272)

<a id="operand-0a70f2bbe83670a"></a> `GemmSm100.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1364)

<a id="operand-afa60b93a3856dd"></a> `GemmSm100.kernel`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAcc_base if const_expr(not self.overlap_accum_sf) else tCtAcc_base[None, None, None, 0]`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1439)

<a id="operand-f0ec8db1200557d"></a> `GemmSm100.kernel`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtSFA`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1457)

<a id="operand-7ffc5d5ccd50d47"></a> `GemmSm100.kernel`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `acc_tmem_col_offset * (acc_producer_state.phase * 2 - 1), divby=acc_tmem_col_offset`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1534)

<a id="operand-309a703b62fe278"></a> `GemmSm100.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1551)

<a id="operand-9594b0eecd330fc"></a> `dKGemmKernel.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `dS_op, dS_mkl, self.dS_smem_layout, self.mma_tiler_dK, self.tiled_mma_dK, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L283)

<a id="operand-94390770394aabf"></a> `dKGemmKernel.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `Q_op, Q_nkl, self.Q_smem_layout, self.mma_tiler_dK, self.tiled_mma_dK, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L297)

<a id="operand-3bdb42e219894ec"></a> `dKGemmKernel.__call__`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L316)

<a id="operand-2dcf315de0671a0"></a> `dKGemmKernel.epilogue_scatter_reduce`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.epilog_sync_bar_id, num_threads=32 * len(self.epilogue_warp_id)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1076)

<a id="operand-a54f5eb7e752cbd"></a> `dKGemmKernel.epilogue_scatter_reduce`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1106)

<a id="operand-3281174c4ab3fdb"></a> `dKGemmKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L451)

<a id="operand-061271708b04c3a"></a> `dKGemmKernel.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.tmem_alloc_sync_bar_id, num_threads=32 * len((self.mma_warp_id, *self.epilogue_warp_id))`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L526)

<a id="operand-7ae00c21f71ae4a"></a> `dKGemmKernel.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.I_load_bar_id, num_threads=32 * len(self.epilogue_warp_id)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L893)

<a id="operand-cfbe2dd0eeeeb57"></a> `dQdQvGemmKernel.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `dS_op, mdS, dS_smem_layout, self.mma_tiler_dQv, tiled_mma_v, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L306)

<a id="operand-80f1ae8da650e22"></a> `dQdQvGemmKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.epilog_sync_bar_id, num_threads=self.threads_per_warp * len(self.epilogue_warp_ids)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L102)

<a id="operand-2093f64efd730f7"></a> `dQdQvGemmKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.kv_load_sync_bar_id, num_threads=self.threads_per_warp * len(self.kv_load_warp_ids)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L106)

<a id="operand-1e55af46d9e18f4"></a> `dQdQvGemmKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L487)

<a id="operand-e7c1dc0aac3af94"></a> `dQdQvGemmKernel.kernel`。按阶段连接普通 producer 到 UMMA consumer。实参 `barrier_storage=storage.mbar_ptr_KV.data_ptr(), num_stages=self.num_stages_KV, producer_group=kv_commit_group, consumer_group=mma_warp, defer_sync=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L527)

<a id="operand-73114e0518e9937"></a> `dQdQvGemmKernel.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。实参 `barrier_storage=storage.mbar_ptr_dQ_dQv.data_ptr(), num_stages=self.num_stages_acc, producer_group=mma_warp, consumer_group=epilogue_warps, defer_sync=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L535)

<a id="operand-9b7bbeb0c15df63"></a> `dQdQvGemmKernel.kernel`。按指定组的到达/释放轮换缓冲 stage。实参 `barrier_storage=storage.mbar_ptr_load_kv_epi.data_ptr(), num_stages=1, producer_group=epilogue_warps, consumer_group=load_warps, defer_sync=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L555)

<a id="operand-118e6cac5703fa3"></a> `dQdQvGemmKernel.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.tmem_alloc_sync_bar_id, num_threads=32 * len((self.mma_warp_id, *self.epilogue_warp_ids))`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L566)

<a id="operand-027d023b7cec1b2"></a> `dQdQvGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L837)

<a id="operand-1da4f2c1900c53c"></a> `dQdQvGemmKernel.kernel`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tdQtAcc_base`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L869)

<a id="operand-e929654babae5f8"></a> `dQdQvGemmKernel.kernel`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tdQtAcc_base`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L967)

<a id="operand-6a499758190f6f4"></a> `dQdQvGemmKernel.kernel`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=self.num_stages_acc, producer_group=epi_producer_group`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1051)

<a id="operand-e058f9dd7d6a985"></a> `dQdQvGemmKernel.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1096)

<a id="operand-3e2efb7760c1a6a"></a> `dQdQvGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1107)

<a id="operand-f1705dcac630a43"></a> `dQdQvGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1141)

<a id="operand-606040c1336d650"></a> `elem_pointer`。按对应 layout 将逻辑坐标映成线性偏移。实参 `coord, x.layout, loc=loc, ip=ip`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L63)

<a id="operand-949b8e2e6e45ee4"></a> `make_smem_layout_atom_tma_gather_a`。组合外/内布局及偏移形成新的坐标映射。实参 `swizzle, 0, cute.make_layout((gather_size, smem_layout.shape[1]), stride=smem_layout.stride, loc=loc, ip=ip), loc=loc, ip=ip`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L98)

<a id="operand-1fbf3834dfafeb4"></a> `make_smem_layout_atom_tma_gather_a`。组合外/内布局及偏移形成新的坐标映射。实参 `swizzle, 0, cute.make_layout((smem_layout.shape[0], gather_size), stride=smem_layout.stride, loc=loc, ip=ip), loc=loc, ip=ip`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L109)

[返回SM100 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-14ced4b88)
