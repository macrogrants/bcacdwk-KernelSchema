# PORTABLE · 算法实参和分发对象（4）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-d0f22ed1e83e9bf"></a> `MLAComputeRole.softmax`。对两个 FP32 lane 分别加法。实参 `row_sum_vec, (tTR_rAcc[i], tTR_rAcc[i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L426)

<a id="operand-97f008249be6d4b"></a> `MLAComputeRole.softmax`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L445)

<a id="operand-02e83a5ed0efcc4"></a> `MLACorrectionRole._epilogue_one_iter`。计算近似倒数，精度须以实际误差对照。实参 `row_sum`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L353)

<a id="operand-6e105c9edc3ce18"></a> `MLACorrectionRole._epilogue_one_iter`。计算近似倒数，精度须以实际误差对照。实参 `row_sum`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L359)

<a id="operand-5f3faa3e656321d"></a> `MLACorrectionRole._epilogue_one_iter`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L451)

<a id="operand-78db5b8835489a1"></a> `MLACorrectionRole._rescale_one_iter`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L292)

<a id="operand-f7bf72bd058259d"></a> `MLACorrectionRole._rescale_one_iter`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L292)

<a id="operand-eb21493ca9ef855"></a> `MLACorrectionRole._rescale_one_iter`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L302)

<a id="operand-974a0d005966571"></a> `MLACorrectionRole._tmem_load_partition`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L150)

<a id="operand-9facdaeb3909144"></a> `MLACorrectionRole._tmem_load_partition`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L150)

<a id="operand-8ce539c6b530b12"></a> `MLACorrectionRole.get_correction_factor`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L248)

<a id="operand-42651e26009a367"></a> `MLACorrectionRole.get_correction_factor`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(4)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L248)

<a id="operand-546d3bf00d21efd"></a> `MLAWarpSchedule.make_named_barriers`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.tmem_ptr_sync_bar_id, num_threads=tpw + tpw * n_compute * 2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_warp_schedule.py#L78)

<a id="operand-237ec0a0950dc4e"></a> `MLAWarpSchedule.make_named_barriers`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.softmax_exchange_bar_id, num_threads=tpw * n_compute`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_warp_schedule.py#L83)

<a id="operand-2748553df1734dd"></a> `MLAWarpSchedule.make_named_barriers`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.epilogue_exchange_bar_id, num_threads=tpw * n_compute`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_warp_schedule.py#L88)

<a id="operand-82d00edc9972222"></a> `MLAWarpScheduleFP8.make_named_barriers`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.tmem_ptr_sync_bar_id, num_threads=tpw + tpw * n_compute * 2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_warp_schedule.py#L155)

<a id="operand-3d2033b171c0e41"></a> `MLAWarpScheduleFP8.make_named_barriers`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.softmax_exchange_bar_id, num_threads=tpw * n_compute`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_warp_schedule.py#L159)

<a id="operand-500971a71c6b2aa"></a> `MLAWarpScheduleFP8.make_named_barriers`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.epilogue_exchange_bar_id, num_threads=tpw * n_compute`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_warp_schedule.py#L163)

<a id="operand-38f5bbf63954d16"></a> `PersistentDenseGemmKernel.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `a_op, a, a_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape, internal_type=cutlass.TFloat32 if a.element_type is cutlass.Float32 else None`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L541)

<a id="operand-7a12e627d3dace9"></a> `PersistentDenseGemmKernel.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `b_op, b, b_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape, internal_type=cutlass.TFloat32 if b.element_type is cutlass.Float32 else None`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L558)

<a id="operand-add674be830e29a"></a> `PersistentDenseGemmKernel.epilog_gmem_copy_and_partition`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1674)

<a id="operand-8a631bfaa4074c0"></a> `PersistentDenseGemmKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L705)

<a id="operand-d18bd6cdfe9d929"></a> `PersistentDenseGemmKernel.kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L761)

<a id="operand-cdb8974dc0e88e3"></a> `PersistentDenseGemmKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L765)

<a id="operand-be39ee062159e94"></a> `PersistentDenseGemmKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L876)

<a id="operand-cd7348be6eb92cc"></a> `PersistentDenseGemmKernel.kernel`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=self.num_c_stage, producer_group=c_producer_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1196)

<a id="operand-97f279abb37019f"></a> `PersistentDenseGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1285)

<a id="operand-57d40b80d9ea1d7"></a> `PersistentDenseGemmKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1338)

<a id="operand-d69a3e6bf3e59b3"></a> `PersistentDenseGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'alias'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1347)

<a id="operand-6b0246b0ce19e63"></a> `PersistentDenseGemmKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1409)

<a id="operand-c7a091eea209fd7"></a> `PersistentDenseGemmKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1423)

<a id="operand-61e592a11c9ceef"></a> `PipelineTmaCpAsyncUmma.create`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/pipeline.py#L685)

<a id="operand-4890442e4bc0d63"></a> `RMSNorm.kernel`。计算倒平方根。实参 `sum_sq_x_sub_mean / shape[1] + eps, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L305)

<a id="operand-d5218127ec9a4ee"></a> `RMSNorm.kernel`。计算倒平方根。实参 `sum_sq_x / shape[1] + eps, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L318)

<a id="operand-c7c373be60f8eee"></a> `RMSNormBackward.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L826)

<a id="operand-8887144f2942094"></a> `RMSNormBackward.kernel`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1019)

<a id="operand-1df0576fdf5fd17"></a> `RMSNormFP4QuantKernel.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L331)

<a id="operand-4534414d2324545"></a> `RMSNormFP4QuantKernel.kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L390)

<a id="operand-b3ce3a0ea991a12"></a> `RMSNormFP4QuantKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L391)

<a id="operand-bcc762b924a7c68"></a> `RMSNormFP4QuantKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L392)

<a id="operand-d7c9df4cb91fd61"></a> `RMSNormFP4QuantKernel.kernel`。计算倒平方根。实参 `mean_sq + eps, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L471)

<a id="operand-5268b44d8060cb2"></a> `RMSNormFP4QuantKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L479)

<a id="operand-97302d4af434f18"></a> `RMSNormFP4QuantKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L480)

<a id="operand-dc4b89c669eb54c"></a> `RMSNormFP4QuantKernel.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L655)

<a id="operand-9a96a655dcf3416"></a> `ReductionBase._initialize_cluster`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduction_base.py#L95)

<a id="operand-a83aa9942ba7261"></a> `ReductionBase._initialize_cluster`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduction_base.py#L97)

<a id="operand-363695da5ae789a"></a> `RmsFinalReduce.kernel`。用给定值填充整个目标范围。实参 `0`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rms_final_reduce.py#L94)

<a id="operand-e0e395c49e90f9d"></a> `RmsFinalReduce.kernel`。计算倒平方根。实参 `sum_x * scale + eps, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rms_final_reduce.py#L116)

<a id="operand-e7294a1cbe8f503"></a> `RotaryKernel.compile`。为编译或测试构造张量描述。实参 `seqlen_offsets_dtype, (batch_sym,), stride=(cute.sym_int64(divisibility=1),)`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L319)

<a id="operand-70c2fb74663e0cb"></a> `RotaryKernel.compile`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L335)

<a id="operand-fce011eddfee702"></a> `RowVecReduce.end_loop`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(reduction_rows, 0), lane_layout_MN`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L1045)

<a id="operand-236f3e8439b3f55"></a> `SeqlenInfo.create`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `(offset + batch_idx * tile) // tile * tile, divby=tile`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/seqlen_info.py#L37)

<a id="operand-d517948244738d0"></a> `SeqlenInfo.create`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `(offset + batch_idx * tile) // tile * tile, divby=tile`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/seqlen_info.py#L37)

<a id="operand-08e6aefe43bf0f5"></a> `SeqlenInfo.create`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `(offset + batch_idx * tile) // tile * tile, divby=tile`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/seqlen_info.py#L47)

<a id="operand-c5c9a4f1bc74d6c"></a> `SeqlenInfoQK.create`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `(offset_q + batch_idx * tile_m) // tile_m * tile_m, divby=tile_m`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/seqlen_info.py#L96)

<a id="operand-8ff0f3516a6ca16"></a> `SeqlenInfoQK.create`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `(offset_k + batch_idx * tile_n) // tile_n * tile_n, divby=tile_n`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/seqlen_info.py#L101)

<a id="operand-3f7453d3466e106"></a> `SeqlenInfoQK.create`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `(offset_q + batch_idx * tile_m) // tile_m * tile_m, divby=tile_m`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/seqlen_info.py#L101)

<a id="operand-1946b1072ec1460"></a> `SeqlenInfoQK.create`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `(offset_k + batch_idx * tile_n) // tile_n * tile_n, divby=tile_n`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/seqlen_info.py#L106)

<a id="operand-78ea5ed6e4a5cf2"></a> `SeqlenInfoQK.create`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `(offset_q + batch_idx * tile_m) // tile_m * tile_m, divby=tile_m`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/seqlen_info.py#L104)

<a id="operand-2a77772afa69994"></a> `SeqlenInfoQK.create`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `(offset_k + batch_idx * tile_n) // tile_n * tile_n, divby=tile_n`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/seqlen_info.py#L109)

<a id="operand-2603ce31ef50959"></a> `SigmoidAttention.transform_logits`。计算近似倒数，精度须以实际误差对照。实参 `1 + cute.arch.exp2(-(score * self.scale + self.bias))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/fusion/variant.py#L555)

<a id="operand-51e27cbd9dae35d"></a> `SigmoidAttention.transform_logits`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `-(score * self.scale + self.bias)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/fusion/variant.py#L556)

<a id="operand-01a2be59046b9a6"></a> `SigmoidAttention.transform_logits_vec`。计算近似倒数，精度须以实际误差对照。实参 `1 + cute.arch.exp2(-(scores[i] * self.scale + self.bias))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/fusion/variant.py#L562)

<a id="operand-52cb3086affc58c"></a> `SigmoidAttention.transform_logits_vec`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `-(scores[i] * self.scale + self.bias)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/fusion/variant.py#L563)

<a id="operand-cb51fe4b5317acd"></a> `SigmoidAttention.transform_logits_vec`。计算近似倒数，精度须以实际误差对照。实参 `1 + cute.arch.exp2(-(scores[i + 1] * self.scale + self.bias))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/fusion/variant.py#L565)

<a id="operand-af3d6f297129504"></a> `SigmoidAttention.transform_logits_vec`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `-(scores[i + 1] * self.scale + self.bias)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/fusion/variant.py#L566)

<a id="operand-44e95805402d1e1"></a> `SigmoidTanhAttention.transform_logits_vec`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `(scores[i], scores[i + 1]), (self.half_scale, self.half_scale), (self.half_bias, self.half_bias)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/fusion/variant.py#L604)

<a id="operand-e8bc06b9f7a7a46"></a> `SigmoidTanhAttention.transform_logits_vec`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `(scores[i], scores[i + 1]), (0.5, 0.5), (0.5, 0.5)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/fusion/variant.py#L611)

<a id="operand-1e17cd48b8756c2"></a> `SingleTileLPTScheduler._clc_grid_shape`。向上对齐到给定粒度后再分配或切块。实参 `params.num_block, params.cluster_shape_m`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L505)

<a id="operand-431f86bd055d916"></a> `SingleTileScheduler.get_grid_shape`。向上对齐到给定粒度后再分配或切块。实参 `params.num_block, params.cluster_shape_mn[0]`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L240)

<a id="operand-4e071d2ed3821c7"></a> `SingleTileScheduler.get_grid_shape`。向上对齐到给定粒度后再分配或切块。实参 `params.num_block, params.cluster_shape_mn[0]`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L118)

<a id="operand-c31d59fc83d5e74"></a> `SingleTileVarlenScheduler._varlen_coord_map`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `num_m_blocks_cumulative, cute.arch.WARP_SIZE - 1`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L956)

<a id="operand-834d42cf3141a3e"></a> `SingleTileVarlenScheduler._varlen_coord_map`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `num_m_blocks_cumulative, cute.arch.WARP_SIZE - 1`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L970)

<a id="operand-e384761f3bc7352"></a> `SingleTileVarlenScheduler._varlen_coord_map`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `num_m_blocks_cumulative, batch_idx_in_group - 1`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L991)

<a id="operand-7c1742c9b8ee020"></a> `SingleTileVarlenScheduler._varlen_coord_map`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `num_m_blocks, batch_idx_in_group`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L993)

<a id="operand-a49292339005322"></a> `SingleTileVarlenScheduler._varlen_coord_map`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `num_m_blocks_cumulative, cute.arch.WARP_SIZE - 1`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L637)

<a id="operand-8fc36bbe3397c63"></a> `SingleTileVarlenScheduler._varlen_coord_map`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `num_m_blocks_cumulative, cute.arch.WARP_SIZE - 1`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L653)

<a id="operand-5db9299e6027045"></a> `SingleTileVarlenScheduler._varlen_coord_map`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `num_m_blocks_cumulative, batch_idx_in_group - 1`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L673)

<a id="operand-02be9e0dba8b01c"></a> `SingleTileVarlenScheduler._varlen_coord_map`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `num_m_blocks, batch_idx_in_group`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L675)

<a id="operand-66fa557c931b5e9"></a> `SingleTileVarlenScheduler.get_current_work`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `num_m_blocks_cumulative, cute.arch.WARP_SIZE - 1`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L619)

<a id="operand-8fbc0e098e0553b"></a> `SingleTileVarlenScheduler.get_current_work`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `num_m_blocks_cumulative, cute.arch.WARP_SIZE - 1`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L633)

<a id="operand-93df00b52ac8b90"></a> `SingleTileVarlenScheduler.get_current_work`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `num_m_blocks_cumulative, batch_idx_in_group - 1`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L654)

<a id="operand-d193e0b76fef40c"></a> `SingleTileVarlenScheduler.get_current_work`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `num_m_blocks, batch_idx_in_group`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L656)

<a id="operand-249ae3fa3440f20"></a> `Sm100FmhaClcDynamicTileScheduler.work_tile_info_from_clc_response`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1576)

<a id="operand-a36f1f88101febe"></a> `Sm100FmhaClcDynamicTileSchedulerParams.get_grid_shape`。向上对齐到给定粒度后再分配或切块。实参 `self.problem_shape_ntile_mnl, self._cluster_shape_mnk`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1466)

<a id="operand-8676fa96b5754f5"></a> `Softmax.compile`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L188)

<a id="operand-63f31cacdcb9102"></a> `Softmax.finalize`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `sink_val_cur * LOG2_E - row_max[r] * scale_log2, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L211)

<a id="operand-22023e5bad36a8a"></a> `Softmax.finalize`。计算近似倒数，精度须以实际误差对照。实参 `row_sum[r] if not acc_O_mn_row_is_zero_or_nan else 1.0`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L218)

<a id="operand-85eebb2c7cabc09"></a> `Softmax.finalize`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `sink_val_cur * LOG2_E - row_max[r] * scale_log2, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L137)

<a id="operand-beaf7cb82d142e0"></a> `Softmax.finalize`。计算近似倒数，精度须以实际误差对照。实参 `row_sum[r] if not acc_O_mn_row_is_zero_or_nan else 1.0`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L144)

<a id="operand-4289f3422199de3"></a> `Softmax.finalize`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `sink_val_cur * LOG2_E - row_max[r] * scale_log2, fastmath=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L147)

<a id="operand-4797253c5f63a89"></a> `Softmax.finalize`。计算近似倒数，精度须以实际误差对照。实参 `row_sum[r] if not acc_O_mn_row_is_zero_or_nan else 1.0`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L154)

<a id="operand-cc8d776a61bb7ff"></a> `Softmax.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `x * log2_e - max_x * log2_e, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L154)

<a id="operand-d178d1e361f823a"></a> `Softmax.kernel`。计算近似倒数，精度须以实际误差对照。实参 `denom`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L173)

<a id="operand-7976b1ec3484f5b"></a> `Softmax.online_softmax`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_row * scale_log2 - row_max_cur_scaled, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L169)

<a id="operand-1698d9bfb659b65"></a> `Softmax.online_softmax`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_row * scale_log2 - row_max_cur_scaled, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L176)

<a id="operand-8ad8789469f9cc1"></a> `Softmax.online_softmax`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `(row_max_prev - row_max_cur) * scale_log2, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L180)

<a id="operand-d84bcde003882a6"></a> `Softmax.online_softmax`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_row * scale_log2 - row_max_cur_scaled, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L95)

<a id="operand-507a7fac6cb0572"></a> `Softmax.online_softmax`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_row * scale_log2 - row_max_cur_scaled, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L102)

<a id="operand-0568a9c486f655d"></a> `Softmax.online_softmax`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `(row_max_prev - row_max_cur) * scale_log2, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L106)

<a id="operand-df548d08d00aa09"></a> `Softmax.online_softmax`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_row * scale_log2 - row_max_cur_scaled, fastmath=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L101)

<a id="operand-53abc535c3afc99"></a> `Softmax.online_softmax`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_row * scale_log2 - row_max_cur_scaled, fastmath=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L108)

<a id="operand-01caab08d01eaf3"></a> `Softmax.online_softmax`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `(row_max_prev - row_max_cur) * scale_log2, fastmath=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L112)

<a id="operand-7ed19c9e24a7678"></a> `SoftmaxBackward.compile`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L368)

<a id="operand-baabb898ecfe127"></a> `SoftmaxRole.run`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L507)

<a id="operand-edc38d0f97b7c2d"></a> `SoftmaxRole.run`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L507)

<a id="operand-452a7e12a451bb1"></a> `SoftmaxRole.run`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L522)

<a id="operand-4a49ef5a8953d0c"></a> `SoftmaxRole.run`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L522)

<a id="operand-cc4b508efba6cd9"></a> `SoftmaxRole.run`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L530)

<a id="operand-197a8f241f4b6ef"></a> `SoftmaxRole.run`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L530)

[返回PORTABLE 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-48e870b2a)
