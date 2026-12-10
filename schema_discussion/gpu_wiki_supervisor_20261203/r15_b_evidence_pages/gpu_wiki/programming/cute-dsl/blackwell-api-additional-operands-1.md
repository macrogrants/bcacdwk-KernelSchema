# BLACKWELL · 算法实参和分发对象（1）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-d3a581a56d71bf0"></a> `BlackwellDenseGemmBf16Fp4Kernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=self.num_mma_warps * self.num_threads_per_warp`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L240)

<a id="operand-f629a77771721ac"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L498)

<a id="operand-203bc7672c04a0e"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L545)

<a id="operand-58b310a99b5ba54"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L639)

<a id="operand-40313c5287863bf"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L645)

<a id="operand-cdb3717dd644a4f"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=self.epi_stage, producer_group=tma_store_producer_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L963)

<a id="operand-fb6cd2caf783d18"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1016)

<a id="operand-8bfc44725a397ec"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1086)

<a id="operand-e94d11731a392a5"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `b_op, b, b_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L862)

<a id="operand-747d9ad5b9d377b"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `sfb_op, sfb, sfb_smem_layout, self.mma_tiler_sfb, tiled_mma_sfb, self.cluster_layout_sfb_vmnk.shape, internal_type=cutlass.Int16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L878)

<a id="operand-f4eaa3600e96449"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=1, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L507)

<a id="operand-b4454c2d9089973"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=32 * len(self.epilog_warp_id)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L511)

<a id="operand-806fa7ecd7b542e"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=3, num_threads=32 * len((self.mma_warp_id, *self.epilog_warp_id))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L515)

<a id="operand-2fbac895f404fc7"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=4, num_threads=self.threads_per_warp`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L519)

<a id="operand-c61e9277a076dd5"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`。向上对齐到给定粒度后再分配或切块。实参 `self.mma_inst_shape_mn[1], 128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L552)

<a id="operand-a5408f8220443d5"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1193)

<a id="operand-9896078487a6523"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1309)

<a id="operand-a8ff123d9493295"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1470)

<a id="operand-b2634eec76308e9"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1519)

<a id="operand-e96340880c22eb2"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1555)

<a id="operand-30465c906f7a703"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1576)

<a id="operand-0b04b6be35663a0"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1677)

<a id="operand-c7cd358f21cd175"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `tidx_in_warpgroup % 8 * 32, divby=32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1724)

<a id="operand-a02ebee9e9cffee"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `a_token_offset_tensor[i] * tAgA_ktile.layout[0].stride, divby=32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1786)

<a id="operand-76a6520bd07997d"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `A_gmem_slice_offset, divby=32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1790)

<a id="operand-7ecb1d74624324c"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1853)

<a id="operand-aeded7021421bc7"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1895)

<a id="operand-9165d17c3960972"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1936)

<a id="operand-17e1583ab48d2d0"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1979)

<a id="operand-00a3affef43bf6c"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2064)

<a id="operand-61b8dfd6e3311d6"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2167)

<a id="operand-d0238deea6d3088"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2385)

<a id="operand-19f0913839e5db7"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=self.num_c_stage, producer_group=c_producer_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2481)

<a id="operand-a1663bdee6cd354"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2499)

<a id="operand-073fbb111874eb0"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2612)

<a id="operand-a463259036d8f15"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。对两个 FP32 lane 分别乘法。实参 `(acc_vec[i], acc_vec[i + 1]), (cutlass.Float32(alpha_val), cutlass.Float32(alpha_val))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2623)

<a id="operand-a5eb5a4970a8783"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。按所选浮点规则取较大值。实参 `acc_alpha[0], cutlass.Float32(0.0)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2630)

<a id="operand-630c8cde6469304"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。按所选浮点规则取较大值。实参 `acc_alpha[1], cutlass.Float32(0.0)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2631)

<a id="operand-afc5d5a5c7cdd8f"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。对两个 FP32 lane 分别乘法。实参 `(r0, r1), (r0, r1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2635)

<a id="operand-d80aaad7c0941ea"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。按所选浮点规则取较大值。实参 `v, cutlass.Float32(0.0)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2639)

<a id="operand-25f60f589723399"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。对两个 FP32 lane 分别乘法。实参 `(acc_vec_up[i], acc_vec_up[i + 1]), (cutlass.Float32(alpha_val), cutlass.Float32(alpha_val))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2653)

<a id="operand-7bd53d36c743806"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。对两个 FP32 lane 分别乘法。实参 `(acc_vec_gate[i], acc_vec_gate[i + 1]), (cutlass.Float32(alpha_val), cutlass.Float32(alpha_val))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2660)

<a id="operand-bc18dc1d2f2af8c"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。对两个 FP32 lane 分别乘法。实参 `(acc_vec_gate_alpha[0], acc_vec_gate_alpha[1]), (-LOG2_E, -LOG2_E)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2667)

<a id="operand-b4779bfc3721506"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。对两个 FP32 lane 分别加法。实参 `(cute.math.exp2(tCompute_log2e[0], fastmath=True), cute.math.exp2(tCompute_log2e[1], fastmath=True)), (1.0, 1.0)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2674)

<a id="operand-cd6f0a28374ef54"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `tCompute_log2e[0], fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2676)

<a id="operand-411c08385f59c9c"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `tCompute_log2e[1], fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2679)

<a id="operand-12cecdd1f18d1c1"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。计算近似倒数，精度须以实际误差对照。实参 `tCompute[i]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2685)

<a id="operand-1858dbc5168c0f1"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。计算近似倒数，精度须以实际误差对照。实参 `tCompute[i + 1]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2686)

<a id="operand-42278469e5367d4"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。对两个 FP32 lane 分别乘法。实参 `(tCompute[i], tCompute[i + 1]), (acc_vec_gate_alpha[0], acc_vec_gate_alpha[1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2690)

<a id="operand-b15186772ced329"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。对两个 FP32 lane 分别乘法。实参 `(tCompute[i], tCompute[i + 1]), (acc_vec_up_alpha[0], acc_vec_up_alpha[1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2697)

<a id="operand-6aba7730a1facc5"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。对两个 FP32 lane 分别乘法。实参 `(tCrSFC_pvscale[vi], tCrSFC_pvscale[vi + 1]), (self.get_dtype_rcp_limits(self.c_dtype), self.get_dtype_rcp_limits(self.c_dtype))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2761)

<a id="operand-50e5b1f1b60eeac"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。对两个 FP32 lane 分别乘法。实参 `(tCrSFC_pvscale[vi], tCrSFC_pvscale[vi + 1]), (norm_const, norm_const)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2770)

<a id="operand-d1f93ab2e5ae048"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。对两个 FP32 lane 分别乘法。实参 `(cute.arch.rcp_approx(tCrSFC_qpvscale_up[vi]), cute.arch.rcp_approx(tCrSFC_qpvscale_up[vi + 1])), (norm_const, norm_const)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2805)

<a id="operand-9f380bfad88cadb"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。计算近似倒数，精度须以实际误差对照。实参 `tCrSFC_qpvscale_up[vi]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2807)

<a id="operand-3234fcf3067b80c"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。计算近似倒数，精度须以实际误差对照。实参 `tCrSFC_qpvscale_up[vi + 1]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2808)

<a id="operand-7dccb2f0b8dd8f9"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。对两个 FP32 lane 分别乘法。实参 `(vec0[ei], vec1[ei]), (acc_scale_min0, acc_scale_min1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2820)

<a id="operand-d41f9c248ee9dd2"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。计算近似倒数，精度须以实际误差对照。实参 `tCrSFC_qpvscale_up[vi]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2827)

<a id="operand-d214067e7005b02"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2858)

<a id="operand-5d44b54f613cf8c"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2893)

<a id="operand-118e18490f5c13f"></a> `BlockScaledContiguousGatherGroupedGemmKernel.mainloop_s2t_copy_and_partition`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `self.cta_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1120)

<a id="operand-f37f31f954c6558"></a> `MoEDirectMicroKernel._m1_fc2_rowpair_narrow`。在选定 warp 参与范围内归约和。实参 `out_acc0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L652)

<a id="operand-f3b495c94c199b7"></a> `MoEDirectMicroKernel._m1_fc2_rowpair_narrow`。在选定 warp 参与范围内归约和。实参 `out_acc1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L653)

<a id="operand-d1b0a62201fda16"></a> `MoEDirectMicroKernel._m1_fc2_rowpair_wide`。在选定 warp 参与范围内归约和。实参 `out_acc0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L784)

<a id="operand-a25cd2533792d8e"></a> `MoEDirectMicroKernel._m1_fc2_rowpair_wide`。在选定 warp 参与范围内归约和。实参 `out_acc1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L785)

<a id="operand-b909f10e431144f"></a> `MoEDirectMicroKernel._m2_fc2_rowpair_narrow`。在选定 warp 参与范围内归约和。实参 `out_acc0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L888)

<a id="operand-46b64107ae04f69"></a> `MoEDirectMicroKernel._m2_fc2_rowpair_narrow`。在选定 warp 参与范围内归约和。实参 `out_acc1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L889)

<a id="operand-a67c2b27ce52a78"></a> `MoEDirectMicroKernel._m2_fc2_rowquad_narrow`。在选定 warp 参与范围内归约和。实参 `out_acc0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1047)

<a id="operand-075fc32872c2c92"></a> `MoEDirectMicroKernel._m2_fc2_rowquad_narrow`。在选定 warp 参与范围内归约和。实参 `out_acc1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1048)

<a id="operand-cf2c3503efb4ca2"></a> `MoEDirectMicroKernel._m2_fc2_rowquad_narrow`。在选定 warp 参与范围内归约和。实参 `out_acc2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1049)

<a id="operand-ddc1fdf17a4e1e5"></a> `MoEDirectMicroKernel._m2_fc2_rowquad_narrow`。在选定 warp 参与范围内归约和。实参 `out_acc3`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1050)

<a id="operand-456a7c20699eb56"></a> `MoEDirectMicroKernel._m2_fc2_rowquad_wide`。在选定 warp 参与范围内归约和。实参 `out_acc0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1268)

<a id="operand-0c680c37ed9b251"></a> `MoEDirectMicroKernel._m2_fc2_rowquad_wide`。在选定 warp 参与范围内归约和。实参 `out_acc1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1269)

<a id="operand-a977757bd1ac655"></a> `MoEDirectMicroKernel._m2_fc2_rowquad_wide`。在选定 warp 参与范围内归约和。实参 `out_acc2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1270)

<a id="operand-f852a3b840d2aeb"></a> `MoEDirectMicroKernel._m2_fc2_rowquad_wide`。在选定 warp 参与范围内归约和。实参 `out_acc3`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1271)

<a id="operand-1131fda688941d8"></a> `MoEDirectMicroKernel.kernel`。在选定 warp 参与范围内归约和。实参 `partial_gate`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2143)

<a id="operand-3ae894e9a25e2bc"></a> `MoEDirectMicroKernel.kernel`。在选定 warp 参与范围内归约和。实参 `partial_up`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2145)

<a id="operand-5479e58150ab983"></a> `MoEDirectMicroKernel.kernel`。计算自然指数。实参 `-gate_red, fastmath=False`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2149)

<a id="operand-03d272805c6d193"></a> `MoEDynamicKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=1, num_threads=self.num_mma_warps * self.num_threads_per_warp`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L304)

<a id="operand-5b4a0635eec3b38"></a> `MoEDynamicKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L308)

<a id="operand-38ac4c566f3a63c"></a> `MoEDynamicKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=3, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L312)

<a id="operand-09d0e3a643cfdee"></a> `MoEDynamicKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L750)

<a id="operand-5cbdb227159040a"></a> `MoEDynamicKernel.kernel`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `row, Int32(0)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1322)

<a id="operand-2b53461f840635d"></a> `MoEDynamicKernel.kernel`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `phys_tile, Int32(0)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1323)

<a id="operand-cf0b2749e552024"></a> `MoEDynamicKernel.kernel`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `expert_id, Int32(0)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1324)

<a id="operand-ef77589c75bf258"></a> `MoEDynamicKernel.kernel`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `token_idx, Int32(0)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1325)

<a id="operand-ac8a9aef2b9a2dc"></a> `MoEDynamicKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1697)

<a id="operand-72784e9dda09f9d"></a> `MoEDynamicKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1844)

<a id="operand-693f2eee0c0a3ab"></a> `MoEDynamicKernel.kernel`。计算近似倒数，精度须以实际误差对照。实参 `cutlass.Float32(1.0) + cute.math.exp(-g, fastmath=self.fast_math)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2192)

<a id="operand-808915de80042bb"></a> `MoEDynamicKernel.kernel`。计算自然指数。实参 `-g, fastmath=self.fast_math`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2194)

<a id="operand-a414bcdaff39713"></a> `MoEDynamicKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2215)

<a id="operand-da9fa547f091522"></a> `MoEDynamicKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2282)

<a id="operand-2cac7f72de64b3d"></a> `MoEDynamicKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2426)

<a id="operand-5d779a52992ec7b"></a> `MoEMicroKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=1, num_threads=self.num_mma_warps * self.num_threads_per_warp`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L409)

<a id="operand-8c2c2cc23cb7a31"></a> `MoEMicroKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L413)

<a id="operand-5dfa74ad3f6e142"></a> `MoEMicroKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L830)

<a id="operand-c33299417b597b6"></a> `MoEMicroKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1348)

<a id="operand-0a8d16b7d585e60"></a> `MoEMicroKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1526)

<a id="operand-b1f208f43f0b913"></a> `MoEMicroKernel.kernel`。计算近似倒数，精度须以实际误差对照。实参 `cutlass.Float32(1.0) + cute.math.exp(-g, fastmath=self.fast_math)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1869)

<a id="operand-3db53ba83d0f446"></a> `MoEMicroKernel.kernel`。计算自然指数。实参 `-g, fastmath=self.fast_math`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1871)

<a id="operand-0d2406891a0efa2"></a> `MoEMicroKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1892)

<a id="operand-0a8acc1a5ce0dd0"></a> `MoEMicroKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1955)

<a id="operand-f147534c2d67e5c"></a> `MoEMicroKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2108)

<a id="operand-f456f112acfe4f9"></a> `MoEMicroKernel.kernel`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `tok, Int32(0)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2150)

<a id="operand-8c79980046f9918"></a> `MoEMicroKernel.kernel`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `wv, Int32(0)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2151)

<a id="operand-1bb558858b45296"></a> `MoEStaticKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=1, num_threads=self.num_mma_warps * self.num_threads_per_warp`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L379)

<a id="operand-c6a1c1044adb27a"></a> `MoEStaticKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L383)

<a id="operand-e859673f6f95d8c"></a> `MoEStaticKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L800)

<a id="operand-24d6dd95773c1ef"></a> `MoEStaticKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1297)

<a id="operand-24edbe1303554c9"></a> `MoEStaticKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1453)

<a id="operand-dc72226c072e1b6"></a> `MoEStaticKernel.kernel`。计算近似倒数，精度须以实际误差对照。实参 `cutlass.Float32(1.0) + cute.math.exp(-g, fastmath=self.fast_math)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1786)

[返回BLACKWELL 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-9a9112e5e)
