# BLACKWELL · 算法实参和分发对象（2）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-0278f32dedb97e4"></a> `MoEStaticKernel.kernel`。计算自然指数。实参 `-g, fastmath=self.fast_math`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1788)

<a id="operand-325a04005034e9b"></a> `MoEStaticKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1809)

<a id="operand-169358803a48a01"></a> `MoEStaticKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1872)

<a id="operand-8a8732a308bd610"></a> `MoEStaticKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2025)

<a id="operand-a6c2a49a31b713d"></a> `MoEStaticKernel.kernel`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `tok, Int32(0)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2063)

<a id="operand-3af89e40f3fc2e9"></a> `MoEStaticKernel.kernel`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `wv, Int32(0)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2064)

<a id="operand-c1a137c6bf1c37d"></a> `PersistentDenseGemmKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L550)

<a id="operand-1bde573dd5d2ad7"></a> `PersistentDenseGemmKernel.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.tmem_alloc_sync_bar_id, num_threads=32 * len((self.mma_warp_id, *self.epilogue_warp_id))`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L625)

<a id="operand-a87dd82c5665bf1"></a> `PersistentDenseGemmKernel.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.tmem_dealloc_sync_bar_id, num_threads=32 * len(self.epilogue_warp_id)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L631)

<a id="operand-768d9db597e6cda"></a> `PersistentDenseGemmKernel.kernel`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=self.num_c_stage, producer_group=c_producer_group`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L954)

<a id="operand-537f67c4c614674"></a> `PipelineCpAsyncUmma._compute_leading_cta_rank`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L426)

<a id="operand-49b150cd0d9e043"></a> `PipelineCpAsyncUmma._compute_peer_cta_mask`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L450)

<a id="operand-655f5c0676456f4"></a> `PipelineTmaUmma._compute_mcast_arrival_mask`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L103)

<a id="operand-052370f3610f571"></a> `PipelineUmmaAsync._compute_peer_cta_rank`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L308)

<a id="operand-bfdec3693c0fa92"></a> `PipelineUmmaAsync._compute_tmem_sync_mask`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L298)

<a id="operand-869c1779dce1c94"></a> `PipelineUmmaAsync.producer_tail`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L390)

<a id="operand-dabbdce91f4f3f4"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `a_op, a, a_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L729)

<a id="operand-08256d629030d8b"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `b_op, b, b_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L743)

<a id="operand-dee1dd7a0261a7c"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `sfa_op, sfa, sfa_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape, internal_type=cutlass.Int16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L759)

<a id="operand-d262870210378c3"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `sfb_op, sfb, sfb_smem_layout, self.mma_tiler_sfb, tiled_mma_sfb, self.cluster_layout_sfb_vmnk.shape, internal_type=cutlass.Int16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L776)

<a id="operand-3f3b793551adf57"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=1, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L422)

<a id="operand-1ada7e26fbd6c0e"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=32 * len(self.epilog_warp_id)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L426)

<a id="operand-183685f00b4e422"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=3, num_threads=32 * len((self.mma_warp_id, *self.epilog_warp_id))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L430)

<a id="operand-c57fdd99906459e"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=4, num_threads=self.threads_per_warp`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L434)

<a id="operand-7d0c534d7e4a73e"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._setup_attributes`。向上对齐到给定粒度后再分配或切块。实参 `self.mma_inst_shape_mn[1], 128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L463)

<a id="operand-f707f8a057a1e04"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.epilog_smem_copy_and_partition`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2223)

<a id="operand-02cc9ea1cbb22f1"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1067)

<a id="operand-4e791d88bf629e4"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。按指定组的到达/释放轮换缓冲 stage。实参 `barrier_storage=storage.meta_mbar_ptr.data_ptr(), num_stages=self.num_meta_stage, producer_group=meta_pipeline_producer_group, consumer_group=meta_pipeline_consumer_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1144)

<a id="operand-2b64a350861727f"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1162)

<a id="operand-613e3b0e2be7cfa"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1362)

<a id="operand-ae5a31a25ce5aee"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1411)

<a id="operand-2149d428df94eb6"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1447)

<a id="operand-cda5c2ebf188d70"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1469)

<a id="operand-33b92010924cd6c"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1498)

<a id="operand-1038bf063d13873"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1606)

<a id="operand-43e5715a370937a"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1694)

<a id="operand-ddafcbb652a23ac"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1855)

<a id="operand-d7e2547dc4c337a"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1885)

<a id="operand-9ca9a839f742854"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1921)

<a id="operand-3634ac461261f4b"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1931)

<a id="operand-30aba8646bf85b3"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1994)

<a id="operand-186893da7013183"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2059)

<a id="operand-269a49f7b9cece8"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2076)

<a id="operand-13dd671a2e0e809"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2084)

<a id="operand-ba11831dc4bdb2f"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2130)

<a id="operand-aa7740c95200303"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.mainloop_s2t_copy_and_partition`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `self.cta_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L992)

<a id="operand-a77566e6310aecb"></a> `W4A16ActivationKernel.kernel`。计算自然指数。实参 `-gate, fastmath=False`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3013)

<a id="operand-421cd3fdd1efeed"></a> `W4A16FusedMoeKernel._run_activation`。计算自然指数。实参 `-gate, fastmath=False`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L2939)

<a id="operand-74ace96de4a73d1"></a> `cluster_reduce`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L3606)

<a id="operand-b3759a7ff1120d8"></a> `declare_ptx_smem_desc`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), tCrA_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L995)

<a id="operand-d6d957d1b5f28c6"></a> `declare_ptx_smem_desc`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), tCrA_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L970)

<a id="operand-257dd0729598951"></a> `elem_pointer`。按对应 layout 将逻辑坐标映成线性偏移。实参 `coord, x.layout, loc=loc, ip=ip`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L279)

<a id="operand-0eda186341eda70"></a> `gemm_ptx`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), sA_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L175)

<a id="operand-ae4d0a6be9e724c"></a> `gemm_ptx`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), sB_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L178)

<a id="operand-b19d62fb003f523"></a> `gemm_ptx`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), sA_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L154)

<a id="operand-4ee0445a0121c7f"></a> `gemm_ptx`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), sB_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L157)

<a id="operand-bcea32ab3e0fa29"></a> `gemm_ptx_loop`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), sA_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L281)

<a id="operand-94b22427ab0a2a5"></a> `gemm_ptx_loop`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), sA_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L286)

<a id="operand-bc3b6e3e561e0f4"></a> `gemm_ptx_loop`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), sB_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L293)

<a id="operand-d8304d240b54ed2"></a> `gemm_ptx_loop`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), sA_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L259)

<a id="operand-db3c0c23503a90e"></a> `gemm_ptx_loop`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), sA_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L264)

<a id="operand-11725a44966ee0b"></a> `gemm_ptx_loop`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), sB_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L271)

<a id="operand-93282c8352c8124"></a> `gemm_ptx_partial`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), tCrA_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L456)

<a id="operand-3ed74eba1fa74ad"></a> `gemm_ptx_partial`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), tCrB.layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L458)

<a id="operand-bfe46d5b093dc63"></a> `gemm_ptx_partial`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), tCrA_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L433)

<a id="operand-e43967350c8b1d6"></a> `gemm_ptx_partial`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), tCrB.layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L435)

<a id="operand-92d8daf580a20de"></a> `gemm_ptx_partial1`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), sA_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L672)

<a id="operand-4674bd0702fc89a"></a> `gemm_ptx_partial1`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), sA_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L677)

<a id="operand-efebc58090970ea"></a> `gemm_ptx_partial1`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), sB_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L682)

<a id="operand-ded48a5f6c4f10d"></a> `gemm_ptx_partial1`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), sA_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L648)

<a id="operand-d81bc19d9e056a5"></a> `gemm_ptx_partial1`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), sA_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L653)

<a id="operand-6eecb16461cbb58"></a> `gemm_ptx_partial1`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), sB_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L658)

<a id="operand-cf3729af220f7ee"></a> `gemm_ptx_precomputed`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), tCrA_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L828)

<a id="operand-c89675d314d63c5"></a> `gemm_ptx_precomputed`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), tCrB_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L830)

<a id="operand-bc5192fa91084e9"></a> `gemm_ptx_precomputed`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), tCrA_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L803)

<a id="operand-22f557ab62bddf2"></a> `gemm_ptx_precomputed`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), tCrB_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L805)

<a id="operand-94530b2a3f5396e"></a> `gemm_ptx_precomputed_varname`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), tCrB_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L1052)

<a id="operand-0c684af8914e6d5"></a> `gemm_ptx_precomputed_varname`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(0, 0, k), tCrB_layout`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L1026)

<a id="operand-6aff4738eb9d697"></a> `hooked_PersistentTileSchedulerParams_init`。向上对齐到给定粒度后再分配或切块。实参 `self.problem_layout_ncluster_mnl.shape, (1, swizzle_size, 1) if raster_along_m else (swizzle_size, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L184)

<a id="operand-ad68654f90ff7d0"></a> `hooked_PersistentTileSchedulerParams_init`。向上对齐到给定粒度后再分配或切块。实参 `self.problem_layout_ncluster_mnl.shape, (1, swizzle_size, 1) if raster_along_m else (swizzle_size, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L184)

<a id="operand-93f32f1f297f4b8"></a> `pipeline_init_wait`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L71)

<a id="operand-f31dace7ab6ade9"></a> `predicate_k`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `tXcX[(0, rest_v), 0, rest_k][1], limit`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L3702)

<a id="operand-6ab915c84789372"></a> `run`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `c_storage.to(dtype=torch.float32), ref, atol=tolerance, rtol=0.001`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L1626)

<a id="operand-d21efdbbe8dd0b5"></a> `sigmoid_f32`。计算自然指数。实参 `-a, fastmath=fastmath`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/utils.py#L234)

<a id="operand-f6d238ea7db89f9"></a> `sigmoid_f32`。计算近似倒数，精度须以实际误差对照。实参 `1.0 + cute.math.exp(-a, fastmath=fastmath)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/utils.py#L234)

<a id="operand-fc73ec31dea8a3b"></a> `silu_mul_16`。计算近似倒数，精度须以实际误差对照。实参 `Float32(1.0) + cute.math.exp(-g, fastmath=False)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L3929)

<a id="operand-e81bfc06fb83ecd"></a> `silu_mul_16`。计算自然指数。实参 `-g, fastmath=False`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L3930)

[返回BLACKWELL 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-9a9112e5e)
