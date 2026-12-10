# PORTABLE · 算法实参和分发对象（17）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-38db5f1da3f80cc"></a> `Runner::run`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `ptrBias != nullptr, "PermuteGemm1 configured with BiasType::Mn requires a non-null bias pointer"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L455)

<a id="operand-bdcd87fec6ff77a"></a> `Runner::run`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `permutedIdxToBiasRowIdx != nullptr, "PermuteGemm1 configured with BiasType::Mn requires a non-null permutedIdxToBiasRowIdx"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L457)

<a id="operand-fb72e0224f869a1"></a> `Runner::run`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `!mUsePerChannelScalingGemm1 && !mUsePerChannelScalingGemm2, "Per-channel scaling is currently not supported."`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L761)

<a id="operand-9cb5dc31b135df8"></a> `Runner::run`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `mPermuteGemm1.mDtypeOutput == btg::Dtype::Bfloat16, "When using explicit quantization, PermuteGemm1 output dtype must be Bfloat16."`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L799)

<a id="operand-5859587e2623a5c"></a> `Runner::run`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `mGemm2.mDtypeAct == btg::Dtype::E2m1, "Currently only support NvFP4 when using explicit quantization."`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L802)

<a id="operand-d22b42488b06bec"></a> `Runner::run`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `workspace.token_scales_fc2 != nullptr, "workspace.token_scales_fc2 must be provided When using explicit quantization."`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L804)

<a id="operand-6c227a5d7fc388c"></a> `SSDKernel._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAccIntra1_fake`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3293)

<a id="operand-047bf3a1e81de75"></a> `SSDKernel._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCrQ_fake`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3297)

<a id="operand-9d2671d0507dd71"></a> `SSDKernel._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAccIntra2_fake`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3311)

<a id="operand-933c16ccc830ca3"></a> `SSDKernel._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAccInter1_fake`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3320)

<a id="operand-8b0057a5589ed75"></a> `SSDKernel._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAccInter2_fake`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3329)

<a id="operand-ad719e7d3587331"></a> `SSDKernel._warp_epilog`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=self.output_stages, producer_group=pipeline.CooperativeGroup(pipeline.Agent.Thread, 32 * len(self.epilog_warp_id))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1852)

<a id="operand-3f0b84fe3393872"></a> `SSDKernel._warp_epilog`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1971)

<a id="operand-349cf348a35faac"></a> `SSDKernel._warp_epilog`。计算自然指数。实参 `tTR_rDeltaA[reg_idx], fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2005)

<a id="operand-52f020cd7182b4e"></a> `SSDKernel._warp_epilog`。计算自然指数。实参 `tTR_rDeltaA[reg_idx + 1], fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2006)

<a id="operand-e0e27196abde9d6"></a> `SSDKernel._warp_epilog`。计算自然指数。实参 `-z0, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2067)

<a id="operand-840d361f92812d3"></a> `SSDKernel._warp_epilog`。计算自然指数。实参 `-z1, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2071)

<a id="operand-664811371624605"></a> `SSDKernel._warp_epilog`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2088)

<a id="operand-d20487b8b3040ef"></a> `SSDKernel._warp_pre_inter`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=self.internal_stages, producer_group=pipeline.CooperativeGroup(pipeline.Agent.Thread, 32 * len(self.pre_inter_warp_id))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1368)

<a id="operand-7c514b6e7964a4a"></a> `SSDKernel._warp_pre_inter`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1430)

<a id="operand-f6e291f3eaa9c26"></a> `SSDKernel._warp_pre_inter`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1486)

<a id="operand-8944365b0f47fa1"></a> `SSDKernel._warp_pre_inter`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1523)

<a id="operand-c13db513e3b76cc"></a> `SSDKernel._warp_pre_inter`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1549)

<a id="operand-14c91eca4c9d67c"></a> `SSDKernel._warp_pre_inter`。计算自然指数。实参 `last_column, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1552)

<a id="operand-ed0de7f3d1e17c0"></a> `SSDKernel._warp_pre_inter`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `(exp_last_column, exp_last_column), (tState[reg_idx], tState[reg_idx + 1]), (tTR_rP[reg_idx], tTR_rP[reg_idx + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1557)

<a id="operand-9c1cfdbe9170dab"></a> `SSDKernel._warp_pre_inter`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1575)

<a id="operand-6bc14cd88ddc15f"></a> `SSDKernel._warp_pre_inter`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1606)

<a id="operand-c6362d6143ff286"></a> `SSDKernel._warp_pre_inter`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1684)

<a id="operand-cd0072f543e27f1"></a> `SSDKernel._warp_pre_intra`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2343)

<a id="operand-df12e0a683b1dd5"></a> `SSDKernel._warp_pre_intra`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2387)

<a id="operand-61d20abd4ce032e"></a> `SSDKernel.epilog_tmem_load_and_partition_acc`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4293)

<a id="operand-7da2f713aa108f5"></a> `SSDKernel.epilog_tmem_load_and_partition_acc`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(4), tcgen05.Pack.NONE`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4293)

<a id="operand-52a8caa071df6c7"></a> `SSDKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L825)

<a id="operand-8a95c7724d9fb6f"></a> `SSDKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L930)

<a id="operand-961b09fee51c351"></a> `SSDKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L934)

<a id="operand-eeb5b225a277887"></a> `SSDKernel.make_and_init_c_pipeline`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。实参 `num_stages=self.input_stages, producer_group=c_producer_group, consumer_group=c_consumer_group, tx_count=self.num_c_load_bytes, barrier_storage=c_full_mbar_ptr`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3464)

<a id="operand-7dc3b05eb1c52a1"></a> `SSDKernel.make_and_init_d_pipeline`。以 TMA 完成记账衔接生产者和消费者。实参 `num_stages=self.input_stages, producer_group=d_producer_group, consumer_group=d_consumer_group, tx_count=self.num_d_load_bytes, barrier_storage=d_full_mbar_ptr`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3522)

<a id="operand-e869b798da25681"></a> `SSDKernel.make_and_init_inter1_acc_pipeline`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。实参 `num_stages=self.internal_stages, producer_group=inter1_acc_producer_group, consumer_group=inter1_acc_consumer_group, barrier_storage=inter1_acc_full_mbar_ptr`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3593)

<a id="operand-527d3cedd52d365"></a> `SSDKernel.make_and_init_inter1_b_pipeline`。按阶段连接普通 producer 到 UMMA consumer。实参 `num_stages=self.internal_stages, producer_group=inter1_b_producer_group, consumer_group=inter1_b_consumer_group, barrier_storage=inter1_b_full_mbar_ptr`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3579)

<a id="operand-a03fd22eec13995"></a> `SSDKernel.make_and_init_inter2_acc_pipeline`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。实参 `num_stages=self.internal_stages, producer_group=inter2_acc_producer_group, consumer_group=inter2_acc_consumer_group, barrier_storage=inter2_acc_full_mbar_ptr`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3621)

<a id="operand-87c18b9c18cb351"></a> `SSDKernel.make_and_init_inter2_p_pipeline`。按阶段连接普通 producer 到 UMMA consumer。实参 `num_stages=self.internal_stages, producer_group=inter2_p_producer_group, consumer_group=inter2_p_consumer_group, barrier_storage=inter2_p_full_mbar_ptr`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3607)

<a id="operand-1325ddcff15374b"></a> `SSDKernel.make_and_init_intra1_acc_pipeline`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。实参 `num_stages=self.intra1_acc_stages, producer_group=intra1_acc_producer_group, consumer_group=intra1_acc_consumer_group, barrier_storage=intra1_acc_full_mbar_ptr`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3537)

<a id="operand-27626d1495ba54a"></a> `SSDKernel.make_and_init_intra2_acc_pipeline`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。实参 `num_stages=self.internal_stages, producer_group=intra2_acc_producer_group, consumer_group=intra2_acc_consumer_group, barrier_storage=intra2_acc_full_mbar_ptr`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3565)

<a id="operand-71f105017777385"></a> `SSDKernel.make_and_init_intra2_q_pipeline`。按阶段连接普通 producer 到 UMMA consumer。实参 `num_stages=self.internal_stages, producer_group=intra2_q_producer_group, consumer_group=intra2_q_consumer_group, barrier_storage=intra2_q_full_mbar_ptr`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3551)

<a id="operand-2b2de76da0d7ce2"></a> `SSDKernel.make_and_init_x_pipeline`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。实参 `num_stages=self.input_stages, producer_group=x_producer_group, consumer_group=x_consumer_group, tx_count=self.num_x_load_bytes, barrier_storage=x_full_mbar_ptr`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3414)

<a id="operand-b0f540b2dfdc2b2"></a> `SSDKernel.pre_inter_scale_bt_with_delta`。计算自然指数。实参 `last_column - tBrDeltaA_Compute[reg_idx], fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4214)

<a id="operand-56d8a460d58db0f"></a> `SSDKernel.pre_inter_scale_bt_with_delta`。计算自然指数。实参 `last_column - tBrDeltaA_Compute[reg_idx + 1], fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4217)

<a id="operand-22ef49610a9d724"></a> `SSDKernel.pre_inter_scale_bt_with_delta`。对两个 FP32 lane 分别乘法。实参 `(tCompute[reg_idx], tCompute[reg_idx + 1]), (tBrB_Compute[reg_idx], tBrB_Compute[reg_idx + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4223)

<a id="operand-35c270f9faeba3d"></a> `SSDKernel.pre_inter_smem_load_and_partition_b`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4000)

<a id="operand-de4916a23ba8182"></a> `SSDKernel.pre_inter_smem_store_and_partition_b`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4039)

<a id="operand-1e31b69f439b455"></a> `SSDKernel.pre_inter_tmem_load_and_partition_p`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `8`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4071)

<a id="operand-3f97bdf13e41e69"></a> `SSDKernel.pre_inter_tmem_load_and_partition_p`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(8), tcgen05.Pack.NONE`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4071)

<a id="operand-277a36f43579170"></a> `SSDKernel.pre_intra_segsum`。对两个 FP32 lane 分别加法。实参 `(tCrDeltaA_Col[subtile_idx], tCrDeltaA_Col[subtile_idx + 1]), (-tCrDeltaA_Row[subtile_idx], -tCrDeltaA_Row[subtile_idx + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3962)

<a id="operand-e6b58ed1ec9dd48"></a> `SSDKernel.pre_intra_segsum`。对两个 FP32 lane 分别乘法。实参 `(tCompute[subtile_idx], tCompute[subtile_idx + 1]), (LOG2_E, LOG2_E)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3973)

<a id="operand-84ece1e596bea1d"></a> `SSDKernel.pre_intra_segsum`。对两个 FP32 lane 分别乘法。实参 `(cute.math.exp2(tCompute_log2e[0], fastmath=True), cute.math.exp2(tCompute_log2e[1], fastmath=True)), (tCrDelta[subtile_idx], tCrDelta[subtile_idx + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3979)

<a id="operand-bdca44de9f555b6"></a> `SSDKernel.pre_intra_segsum`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `tCompute_log2e[0], fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3981)

<a id="operand-3122dfd225d5190"></a> `SSDKernel.pre_intra_segsum`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `tCompute_log2e[1], fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3982)

<a id="operand-814a147716a9255"></a> `SSDKernel.pre_intra_segsum`。对两个 FP32 lane 分别乘法。实参 `(tCompute[subtile_idx], tCompute[subtile_idx + 1]), (tTR_rQ[subtile_idx], tTR_rQ[subtile_idx + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3989)

<a id="operand-4d0de4778fbb504"></a> `SSDKernel.pre_intra_tmem_load_and_partition_q`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3880)

<a id="operand-f2781e643120faa"></a> `SSDKernel.pre_intra_tmem_load_and_partition_q`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(16), tcgen05.Pack.NONE`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3880)

<a id="operand-f7194c8588a11b3"></a> `SSDKernel.pre_intra_tmem_store_and_partition_q`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3924)

<a id="operand-4aacfff08f99ae7"></a> `SSDKernel.pre_intra_tmem_store_and_partition_q`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(16), tcgen05.Unpack.NONE`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3924)

<a id="operand-232502831b9f235"></a> `SSDKernel.smem_load_and_partition_delta_d`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4058)

<a id="operand-20b8fed97453587"></a> `ScalarEncoder`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `Element`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L239)

<a id="operand-97388d80d35c542"></a> `ScalarEncoder`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `Element`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L239)

<a id="operand-62f5d2408fbdffa"></a> `SequentialCTPerftest.run`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/test/sequential_custom_traffic_perftest.py#L197)

<a id="operand-fba05b25c092d8c"></a> `SequentialCTPerftest.run`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/test/sequential_custom_traffic_perftest.py#L209)

<a id="operand-6cb6ad758f64906"></a> `SequentialCTPerftest.run`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `timeout_sec=None`。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/test/sequential_custom_traffic_perftest.py#L261)

<a id="operand-2c606fc9d0523f0"></a> `SymmBuffer.__init__`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/mega/__init__.py#L51)

<a id="operand-c4306632f69f487"></a> `THRUST_RUNTIME_FUNCTION device_to_device`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `policy, first, last, result, ::cuda::proclaim_copyable_arguments(::cuda::std::identity{})`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy.h#L205)

<a id="operand-701a892da2a7bfa"></a> `THRUST_RUNTIME_FUNCTION doit_step`。向上取整的商计算 tile/block 数，最后一块可能不满。实参 `num_items, reduce_plan.items_per_tile`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/extrema.h#L255)

<a id="operand-3af76005dc95cae"></a> `TensorAdd`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L115)

<a id="operand-f1fe296e6e6926f"></a> `TensorAdd`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L116)

<a id="operand-af2f2e4527f1ee8"></a> `TensorAdd`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementB, LayoutB`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L117)

<a id="operand-95265900a3fe8be"></a> `TensorAdd`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L143)

<a id="operand-a57be5887944e4c"></a> `TensorAdd`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L144)

<a id="operand-cfa2effc54278b3"></a> `TensorAdd`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L115)

<a id="operand-85c80586bfb24aa"></a> `TensorAdd`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L116)

<a id="operand-ff868063ab3c481"></a> `TensorAdd`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementB, LayoutB`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L117)

<a id="operand-52deb1bc8ef2dbe"></a> `TensorAdd`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L143)

<a id="operand-d7659122804e023"></a> `TensorAdd`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L144)

<a id="operand-6054ae8655cafbe"></a> `TensorContains`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L570)

<a id="operand-d2f454d9a5c9058"></a> `TensorContains`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L377)

<a id="operand-7a478727c7056e1"></a> `TensorContains`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L570)

<a id="operand-a84e7f845aad394"></a> `TensorContainsFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L539)

<a id="operand-58f28040163f040"></a> `TensorContainsFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L346)

<a id="operand-9bf331fc9e45fc8"></a> `TensorContainsFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L539)

<a id="operand-20cad266244f5d7"></a> `TensorDiv`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L256)

<a id="operand-50ea2d007902ae4"></a> `TensorDiv`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L257)

<a id="operand-f751aa0daedf822"></a> `TensorDiv`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementB, LayoutB`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L258)

<a id="operand-91dbbecab2f809b"></a> `TensorDiv`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L284)

<a id="operand-62f869a400fabd4"></a> `TensorDiv`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L285)

<a id="operand-534080faf12027e"></a> `TensorDiv`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L256)

<a id="operand-f4409481dc2e5bf"></a> `TensorDiv`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L257)

<a id="operand-35a1e5765ffee5a"></a> `TensorDiv`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementB, LayoutB`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L258)

<a id="operand-b1bd6db8219f47e"></a> `TensorDiv`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L284)

<a id="operand-8d2d7b39e33634a"></a> `TensorDiv`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L285)

<a id="operand-36ec00445760faf"></a> `TensorEquals`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L345)

<a id="operand-f1012100798ff35"></a> `TensorEquals`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L346)

<a id="operand-1d2252f4a943de1"></a> `TensorEquals`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L152)

<a id="operand-0fdd3803e9108a1"></a> `TensorEquals`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L153)

<a id="operand-fba5c6f933cf4b4"></a> `TensorEquals`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L345)

<a id="operand-d2061c258232b49"></a> `TensorEquals`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L346)

<a id="operand-09272f46ec246e9"></a> `TensorEquals`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `lhs`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.hpp#L70)

<a id="operand-4146de9a56ed87d"></a> `TensorEquals`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `lhs`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.hpp#L74)

<a id="operand-d7c1b4f562615fc"></a> `TensorEquals`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `lhs`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.hpp#L70)

<a id="operand-25cc16be0b871c7"></a> `TensorEquals`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `lhs`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.hpp#L74)

<a id="operand-9f08bd85ffa079a"></a> `TensorEqualsFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L194)

<a id="operand-f4605b7c78b7133"></a> `TensorEqualsFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L195)

<a id="operand-0cf5d005fd0f711"></a> `TensorEqualsFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L76)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
