# Python 调用 · 流水、张量和测试实参（4）

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-9d34addee2f335"></a> `ChunkDeltaRuleFwdH.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 环形缓冲级数 `self.vnew_store_stage`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp)`，屏障存储 `storage.vnew_store_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L737)

<a id="python-1b2c53983b911d"></a> `ChunkDeltaRuleFwdH.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，屏障存储 `storage.state_tmem_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L694)

<a id="python-c76bc7a672a47a"></a> `ChunkDeltaRuleFwdH.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，屏障存储 `storage.vnew_smem_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L708)

<a id="python-f589b7353785a6"></a> `ChunkDeltaRuleFwdH.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `self.k_stage`，生产参与组 `make_thread_cooperative_group(1)`，消费参与组 `make_thread_cooperative_group(1)`，该阶段预期事务字节 `self.tma_kt_bytes`，屏障存储 `storage.load_kt_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L686)

<a id="python-10b0ff01f356fb"></a> `ChunkDeltaRuleFwdH.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `self.w_stage`，生产参与组 `make_thread_cooperative_group(1)`，消费参与组 `make_thread_cooperative_group(1)`，该阶段预期事务字节 `self.tma_w_bytes`，屏障存储 `storage.load_w_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L678)

<a id="python-84a88f349d040e"></a> `ChunkDeltaRuleFwdH.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(1)`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，屏障存储 `storage.kv_done_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L715)

<a id="python-cd58d20d84913b"></a> `ChunkDeltaRuleFwdH.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `self.acc_stage`，生产参与组 `make_thread_cooperative_group(1)`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，屏障存储 `storage.wh_done_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L701)

<a id="python-59ba9dec05d770"></a> `ChunkDeltaRuleMerge.__call__`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L182)

<a id="python-ce3b1b3872b253"></a> `ChunkDeltaRulePreScanFused.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `self.cta_group`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L319)

<a id="python-94bfa07d635b3f"></a> `ChunkDeltaRulePreScanFused.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.gk_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len(self.cuda_warp_ids))`，该阶段预期事务字节 `self.tma_gk_bytes`，屏障存储 `storage.load_gk_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L583)

<a id="python-173ddfa6aca0dd"></a> `ChunkDeltaRulePreScanFused.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.u_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len(self.cuda_warp_ids))`，该阶段预期事务字节 `self.tma_u_bytes`，屏障存储 `storage.load_u_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L574)

<a id="python-98cbaab89c1a03"></a> `ChunkDeltaRulePreScanFused.kernel`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.kv_mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L792)

<a id="python-5e8c1a6c5518ed"></a> `ChunkDeltaRulePreScanFused.kernel`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.kv_mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L841)

<a id="python-4edd0b60e38c1e"></a> `ChunkDeltaRulePreScanFused.kernel`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.wh_mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L809)

<a id="python-f86bc490a747e4"></a> `ChunkDeltaRulePreScanFused.kernel`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.wh_mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L837)

<a id="python-dee7bf8c8682b3"></a> `ChunkDeltaRulePreScanFused.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，屏障存储 `storage.state_tmem_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L542)

<a id="python-8acdb62e63c7d1"></a> `ChunkDeltaRulePreScanFused.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，屏障存储 `storage.vnew_smem_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L558)

<a id="python-7713e8b6dedfa6"></a> `ChunkDeltaRulePreScanFused.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `self.k_stage`，生产参与组 `make_thread_cooperative_group(1)`，消费参与组 `make_thread_cooperative_group(1)`，该阶段预期事务字节 `self.tma_kt_bytes`，屏障存储 `storage.load_kt_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L533)

<a id="python-6a13159f848714"></a> `ChunkDeltaRulePreScanFused.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `self.w_stage`，生产参与组 `make_thread_cooperative_group(1)`，消费参与组 `make_thread_cooperative_group(1)`，该阶段预期事务字节 `self.tma_w_bytes`，屏障存储 `storage.load_w_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L525)

<a id="python-01de5523214850"></a> `ChunkDeltaRulePreScanFused.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(1)`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，屏障存储 `storage.kv_done_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L566)

<a id="python-dcb90bc45559df"></a> `ChunkDeltaRulePreScanFused.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `self.acc_stage`，生产参与组 `make_thread_cooperative_group(1)`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，屏障存储 `storage.wh_done_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L550)

<a id="python-c7ffefa3cb7f8d"></a> `ChunkGlaFwdO.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L406)

<a id="python-a9e628524c952e"></a> `ChunkGlaFwdO.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `self.cta_group`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L405)

<a id="python-6bcca23f20324a"></a> `ChunkGlaFwdO.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.a_stage`，生产参与组 `make_thread_cooperative_group(1)`，消费参与组 `make_thread_cooperative_group(num_cuda_warps)`，该阶段预期事务字节 `self.tma_bytes_a`，屏障存储 `storage.load_a_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L807)

<a id="python-fe03bd4767d939"></a> `ChunkGlaFwdO.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.g_stage`，生产参与组 `make_thread_cooperative_group(1)`，消费参与组 `make_thread_cooperative_group(num_cuda_warps)`，该阶段预期事务字节 `self.tma_bytes_g`，屏障存储 `storage.load_g_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L799)

<a id="python-13e0c965c99769"></a> `ChunkGlaFwdO.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.q_stage`，生产参与组 `make_thread_cooperative_group(1)`，消费参与组 `make_thread_cooperative_group(num_cuda_warps)`，该阶段预期事务字节 `self.tma_bytes_q`，屏障存储 `storage.load_q_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L791)

<a id="python-44271edccbd362"></a> `ChunkGlaFwdO.kernel`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.qh_mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1159)

<a id="python-82cdd6b57c369d"></a> `ChunkGlaFwdO.kernel`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.qh_mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1165)

<a id="python-f110ea779abc7e"></a> `ChunkGlaFwdO.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(num_cuda_threads)`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp)`，屏障存储 `storage.o_ready_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L852)

<a id="python-96ee36f2554ed1"></a> `ChunkGlaFwdO.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `self.h_stage`，生产参与组 `make_thread_cooperative_group(1)`，消费参与组 `make_thread_cooperative_group(1)`，该阶段预期事务字节 `self.tma_bytes_h`，屏障存储 `storage.load_h_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L815)

<a id="python-68bccf1704c7a2"></a> `ChunkGlaFwdO.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `self.v_stage`，生产参与组 `make_thread_cooperative_group(1)`，消费参与组 `make_thread_cooperative_group(1)`，该阶段预期事务字节 `self.tma_bytes_v`，屏障存储 `storage.load_v_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L823)

<a id="python-91500eb69af0bb"></a> `ChunkGlaFwdO.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `self.acc_stage`，生产参与组 `make_thread_cooperative_group(1)`，消费参与组 `make_thread_cooperative_group(num_cuda_threads)`，屏障存储 `storage.acc_done_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L845)

<a id="python-f6e6a83a57b7fb"></a> `ChunkKdaBwdWyDqkgFused.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L686)

<a id="python-484a712cc036fa"></a> `ChunkKdaBwdWyDqkgFused.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `self.cta_group`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L685)

<a id="python-0ec8bf7b37afed"></a> `ChunkKdaBwdWyDqkgFused.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.bar_load_g.data_ptr()`，环形缓冲级数 `self.kloop_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(num_cuda_warps_total + len(self.aux_warp_ids))`，该阶段预期事务字节 `self.tma_bytes_g`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1261)

<a id="python-0e7c5049bac877"></a> `ChunkKdaBwdWyDqkgFused.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.bar_load_k.data_ptr()`，环形缓冲级数 `self.kloop_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(num_cuda_warps_total)`，该阶段预期事务字节 `self.tma_bytes_k`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1268)

<a id="python-04b1a9e62f6ea0"></a> `ChunkKdaBwdWyDqkgFused.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.bar_load_q.data_ptr()`，环形缓冲级数 `self.kloop_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(num_cuda_warps_total)`，该阶段预期事务字节 `self.tma_bytes_q`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1275)

<a id="python-cdac3cb1f05ef3"></a> `ChunkKdaBwdWyDqkgFused.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `cute.recast_ptr(cute.make_ptr(self.g_dtype, storage.buf_g.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128), swizzle_=g_epi_smem_layout.inner, dtype=self.g_dtype)`，`g_epi_smem_layout.outer`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1560)

<a id="python-fca43a63891fda"></a> `ChunkKdaBwdWyDqkgFused.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `cute.recast_ptr(cute.make_ptr(self.io_dtype, storage.buf_A.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128), swizzle_=A_k_opB_smem.inner, dtype=self.io_dtype)`，`A_k_opB_smem.outer`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1526)

<a id="python-e6a683f915dcac"></a> `ChunkKdaBwdWyDqkgFused.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `cute.recast_ptr(cute.make_ptr(self.io_dtype, storage.buf_A.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128), swizzle_=A_mn_opA_smem.inner, dtype=self.io_dtype)`，`A_mn_opA_smem.outer`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1473)

<a id="python-fb3d69e7a1087d"></a> `ChunkKdaBwdWyDqkgFused.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `cute.recast_ptr(cute.make_ptr(self.io_dtype, storage.buf_dh.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128), swizzle_=vloop_opB_smem.inner, dtype=self.io_dtype)`，`vloop_opB_smem.outer`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1510)

<a id="python-cba5662d012c7d"></a> `ChunkKdaBwdWyDqkgFused.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `cute.recast_ptr(cute.make_ptr(self.io_dtype, storage.buf_do.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128), swizzle_=vloop_opA_smem.inner, dtype=self.io_dtype)`，`vloop_opA_smem.outer`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1486)

<a id="python-74cca9e24e0aad"></a> `ChunkKdaBwdWyDqkgFused.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `cute.recast_ptr(cute.make_ptr(self.io_dtype, storage.buf_dv.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128), swizzle_=dv_mn_opB_smem.inner, dtype=self.io_dtype)`，`dv_mn_opB_smem.outer`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1408)

<a id="python-5c4e5bf99461bf"></a> `ChunkKdaBwdWyDqkgFused.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `cute.recast_ptr(cute.make_ptr(self.io_dtype, storage.buf_dv.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128), swizzle_=vloop_opA_smem.inner, dtype=self.io_dtype)`，`vloop_opA_smem.outer`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1447)

<a id="python-bbefb934e15542"></a> `ChunkKdaBwdWyDqkgFused.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `cute.recast_ptr(cute.make_ptr(self.io_dtype, storage.buf_dw.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128), swizzle_=dw_k_opA_smem.inner, dtype=self.io_dtype)`，`dw_k_opA_smem.outer`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1434)

<a id="python-6ca2e856d52cf5"></a> `ChunkKdaBwdWyDqkgFused.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `cute.recast_ptr(cute.make_ptr(self.io_dtype, storage.buf_dw.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128), swizzle_=dw_mn_opB_smem.inner, dtype=self.io_dtype)`，`dw_mn_opB_smem.outer`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1421)

<a id="python-50f6efd4905ad7"></a> `ChunkKdaBwdWyDqkgFused.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `cute.recast_ptr(cute.make_ptr(self.io_dtype, storage.buf_h.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128), swizzle_=vloop_opB_smem.inner, dtype=self.io_dtype)`，`vloop_opB_smem.outer`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1502)

<a id="python-a4863272106678"></a> `ChunkKdaBwdWyDqkgFused.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `cute.recast_ptr(cute.make_ptr(self.io_dtype, storage.buf_k.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128), swizzle_=k_epi_smem_layout.inner, dtype=self.io_dtype)`，`k_epi_smem_layout.outer`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1574)

<a id="python-21784338ee9c7d"></a> `ChunkKdaBwdWyDqkgFused.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `cute.recast_ptr(cute.make_ptr(self.io_dtype, storage.buf_k.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128), swizzle_=kg_k_opB_smem.inner, dtype=self.io_dtype)`，`kg_k_opB_smem.outer`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1518)

<a id="python-2f3a69d6dbd552"></a> `ChunkKdaBwdWyDqkgFused.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `cute.recast_ptr(cute.make_ptr(self.io_dtype, storage.buf_q.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128), swizzle_=dA_k_opA_smem.inner, dtype=self.io_dtype)`，`dA_k_opA_smem.outer`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1547)

<a id="python-1145b51113a7f7"></a> `ChunkKdaBwdWyDqkgFused.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `cute.recast_ptr(cute.make_ptr(self.io_dtype, storage.buf_q.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128), swizzle_=dA_mn_opB_smem.inner, dtype=self.io_dtype)`，`dA_mn_opB_smem.outer`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1539)

<a id="python-456ba66260710f"></a> `ChunkKdaBwdWyDqkgFused.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `cute.recast_ptr(cute.make_ptr(self.io_dtype, storage.buf_q.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128), swizzle_=q_epi_smem_layout.inner, dtype=self.io_dtype)`，`q_epi_smem_layout.outer`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1589)

<a id="python-8c5008fc894f8d"></a> `ChunkKdaBwdWyDqkgFused.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `cute.recast_ptr(cute.make_ptr(self.io_dtype, storage.buf_vnew.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128), swizzle_=vloop_opA_smem.inner, dtype=self.io_dtype)`，`vloop_opA_smem.outer`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1494)

<a id="python-9a6cb12189b2e2"></a> `ChunkKdaBwdWyDqkgFused.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 屏障存储 `storage.bar_load_beta.data_ptr()`，环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(len(self.aux_warp_ids) * 32)`，消费参与组 `make_thread_cooperative_group(num_cuda_warps_total * 32)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1354)

<a id="python-a39ad70b4f390a"></a> `ChunkKdaBwdWyDqkgFused.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 屏障存储 `storage.bar_store_dg.data_ptr()`，环形缓冲级数 `self.kloop_stage`，生产参与组 `make_thread_cooperative_group(num_cuda_warps_total * 32)`，消费参与组 `make_thread_cooperative_group(len(self.aux_warp_ids) * 32)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1360)

<a id="python-5b1e7cd915d500"></a> `ChunkKdaBwdWyDqkgFused.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 屏障存储 `storage.bar_prologue_dA2.data_ptr()`，环形缓冲级数 `self.mma_stage`，生产参与组 `make_thread_cooperative_group(num_cuda_warps_total * 32)`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1336)

<a id="python-2813d52436c090"></a> `ChunkKdaBwdWyDqkgFused.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 屏障存储 `storage.bar_prologue_dA3.data_ptr()`，环形缓冲级数 `self.mma_stage`，生产参与组 `make_thread_cooperative_group(num_cuda_warps_total * 32)`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1342)

<a id="python-077c87503f7e76"></a> `ChunkKdaBwdWyDqkgFused.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 屏障存储 `storage.bar_prologue_dw.data_ptr()`，环形缓冲级数 `self.kloop_stage`，生产参与组 `make_thread_cooperative_group(num_cuda_warps_total * 32)`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1324)

<a id="python-79044f4e304b7d"></a> `ChunkKdaBwdWyDqkgFused.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 屏障存储 `storage.bar_prologue_kg.data_ptr()`，环形缓冲级数 `self.kloop_stage`，生产参与组 `make_thread_cooperative_group(num_cuda_warps_total * 32)`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1330)

<a id="python-66171add0c278c"></a> `ChunkKdaBwdWyDqkgFused.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.bar_load_A.data_ptr()`，环形缓冲级数 `self.a_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，该阶段预期事务字节 `self.tma_bytes_A`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1233)

<a id="python-3cbf353dc7d945"></a> `ChunkKdaBwdWyDqkgFused.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.bar_load_do.data_ptr()`，环形缓冲级数 `self.vloop_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，该阶段预期事务字节 `self.tma_bytes_do`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1247)

<a id="python-8d421b65329be0"></a> `ChunkKdaBwdWyDqkgFused.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.bar_load_dv.data_ptr()`，环形缓冲级数 `self.vloop_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，该阶段预期事务字节 `self.tma_bytes_dv`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1240)

<a id="python-7c9741a4a31dec"></a> `ChunkKdaBwdWyDqkgFused.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.bar_load_vnew.data_ptr()`，环形缓冲级数 `self.vloop_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，该阶段预期事务字节 `self.tma_bytes_vnew`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1254)

<a id="python-a06dd1d22252f3"></a> `ChunkKdaBwdWyDqkgFused.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.bar_mma_dA.data_ptr()`，环形缓冲级数 `self.mma_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(num_cuda_warps_total * 32)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1306)

<a id="python-18b9c73dbfcd53"></a> `ChunkKdaBwdWyDqkgFused.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.bar_mma_dA2.data_ptr()`，环形缓冲级数 `self.mma_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(num_cuda_warps_total * 32)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1312)

<a id="python-6de555eaff6934"></a> `ChunkKdaBwdWyDqkgFused.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.bar_mma_dA3.data_ptr()`，环形缓冲级数 `self.mma_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(num_cuda_warps_total * 32)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1318)

<a id="python-f06c7ae9ca8a10"></a> `ChunkKdaBwdWyDqkgFused.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.bar_mma_dk.data_ptr()`，环形缓冲级数 `self.mma_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(num_cuda_warps_total * 32)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1294)

<a id="python-1378ec2ecaf2bb"></a> `ChunkKdaBwdWyDqkgFused.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.bar_mma_dkgb.data_ptr()`，环形缓冲级数 `self.mma_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(num_cuda_warps_total * 32)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1348)

<a id="python-c93b3549cac2a3"></a> `ChunkKdaBwdWyDqkgFused.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.bar_mma_dq.data_ptr()`，环形缓冲级数 `self.mma_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(num_cuda_warps_total * 32)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1288)

<a id="python-dc9473116bc07b"></a> `ChunkKdaBwdWyDqkgFused.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.bar_mma_dvb.data_ptr()`，环形缓冲级数 `self.mma_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(num_cuda_warps_total * 32)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1282)

<a id="python-d85d0a377fb2f0"></a> `ChunkKdaBwdWyDqkgFused.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.bar_mma_dw.data_ptr()`，环形缓冲级数 `self.mma_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(num_cuda_warps_total * 32)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1300)

<a id="python-1a08796b233b6a"></a> `ColVecReduce.end_loop`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L910)

<a id="python-2ba99d008eb5c5"></a> `CollectiveInverse.blockwise_16x16_to_32x32`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L179)

<a id="python-2ac7aaf2cd85ad"></a> `CollectiveInverse.blockwise_32x32_to_64x64`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L258)

<a id="python-f58fe5f34efff1"></a> `CollectiveInverse.blockwise_8x8_to_16x16`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L81)

<a id="python-b63d3d54cd8d55"></a> `CpasyncGatherKVManager.compute_bitmask`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L171)

<a id="python-e11675d3e75f5b"></a> `CpasyncGatherKVManager.create`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L91)

<a id="python-739aac282b9a64"></a> `CrossEntropy.kernel`。取自然对数。本处传入 `denom`，fastmath `True`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L233)

<a id="python-252d366d688813"></a> `CrossEntropyBackward.compile`。把 64 位动态整数作为 DSL 编译签名的一部分。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L556)

<a id="python-5c41e86d67d5e6"></a> `CrossEntropyBackward.kernel`。对每个谓词元素从两组候选数据中选择。本处传入 `mask.load()`，`prob_shifted`，`probs`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L541)

[返回Python 调用 专题](layout-and-pipelines.md#stages) · [GPU Wiki 目录](../../README.md)
