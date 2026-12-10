# Python 调用 · 流水、张量和测试实参（9）

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-221afbd038f377"></a> `KDAChunkwise.kernel`。参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多。本处传入 `self.num_regs_others`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4134)

<a id="python-b2580af3c5252f"></a> `KDAChunkwise.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 环形缓冲级数 `self.acc_stage`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len([self.epilogue_warp_id]))`，屏障存储 `storage.smem_o_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1136)

<a id="python-310e090ee1e763"></a> `KDAChunkwise.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 环形缓冲级数 `self.beta_stage`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * len([self.load_beta_warp_id]))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * (len(self.cuda_warp_ids) + len(self.cuda_subchunk_warp_ids)) if not self.safe_gate else self.threads_per_warp * len(self.cuda_subchunk_warp_ids))`，屏障存储 `storage.load_beta_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1035)

<a id="python-8caed61bcbf14b"></a> `KDAChunkwise.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `tmem_store_rAccKV`，元素表示 `self.io_dtype`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2149)

<a id="python-075855547466eb"></a> `KDAChunkwise.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(32 * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，屏障存储 `storage.kv16_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1087)

<a id="python-95a8cec9e5fd1d"></a> `KDAChunkwise.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，屏障存储 `storage.kv_decay_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1143)

<a id="python-8a32b880161f74"></a> `KDAChunkwise.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `self.acc_stage`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * (len(self.cuda_warp_ids) + len(self.cuda_subchunk_warp_ids)) if not self.safe_gate else self.threads_per_warp * len(self.cuda_subchunk_warp_ids))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，屏障存储 `storage.p_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1095)

<a id="python-b8f969cff712c4"></a> `KDAChunkwise.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `self.acc_stage`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * (len(self.cuda_warp_ids) + len(self.cuda_subchunk_warp_ids)) if not self.safe_gate else self.threads_per_warp * len(self.cuda_subchunk_warp_ids))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，屏障存储 `storage.smem_kk_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1106)

<a id="python-9f391c09118eca"></a> `KDAChunkwise.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `self.g_stage`，生产参与组 `make_thread_cooperative_group(32 * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，屏障存储 `storage.load_kt2_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L987)

<a id="python-e3a2026a292b6d"></a> `KDAChunkwise.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `self.k_stage`，生产参与组 `make_thread_cooperative_group(32 * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，屏障存储 `storage.load_k2_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L981)

<a id="python-4c4e6b20014f3a"></a> `KDAChunkwise.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `self.q_k_scaled_stage`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，屏障存储 `storage.load_k_scaled2_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1058)

<a id="python-758cb906d5a529"></a> `KDAChunkwise.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `self.q_k_scaled_stage`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，屏障存储 `storage.load_k_scaled_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1052)

<a id="python-7877cdd6a72a41"></a> `KDAChunkwise.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `self.q_k_scaled_stage`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，屏障存储 `storage.load_q_scaled_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1046)

<a id="python-bdd683413b94fd"></a> `KDAChunkwise.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `self.q_stage`，生产参与组 `make_thread_cooperative_group(32 * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，屏障存储 `storage.load_q2_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L966)

<a id="python-885e7ea0e17b3e"></a> `KDAChunkwise.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `self.v_stage`，生产参与组 `make_thread_cooperative_group(32 * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，屏障存储 `storage.load_v2_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1001)

<a id="python-e1cdfdb6846f85"></a> `KDAChunkwise.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `self.v_stage`，生产参与组 `make_thread_cooperative_group(32 * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，屏障存储 `storage.load_v3_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1013)

<a id="python-7082f6580c5649"></a> `KDAChunkwise.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，屏障存储 `storage.ks_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1122)

<a id="python-5a0b889f58bcf5"></a> `KDAChunkwise.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，屏障存储 `storage.kv_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1078)

<a id="python-4651cc4fe924a4"></a> `KDAChunkwise.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，屏障存储 `storage.o_inter_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1129)

<a id="python-5773793dfbb05c"></a> `KDAChunkwise.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，屏障存储 `storage.o_intra_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1116)

<a id="python-26a2fcfe7dfadd"></a> `KDAChunkwise.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `self.acc_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，屏障存储 `storage.kk_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1071)

<a id="python-b7429a820a84bf"></a> `KDAChunkwise.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `self.acc_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，屏障存储 `storage.s_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1065)

<a id="python-5a1de1a9b8198c"></a> `KDAChunkwise.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `self.v_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(32 * len(self.cuda_warp_ids))`，屏障存储 `storage.end_v_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1019)

<a id="python-0bd9884ced87c0"></a> `KDAChunkwise.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `self.v_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，屏障存储 `storage.pseudo_v_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1007)

<a id="python-df2e6f5f3d424f"></a> `KDAChunkwise.kernel`。选择支持 FP16/BF16 的 warp 级 MMA atom，形状与累加类型由实例决定。本处传入 ab_dtype `self.q_dtype`，acc_dtype `self.acc_dtype`，shape_mnk `(16, 8, 16)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2258)

<a id="python-e0382d3f83fd46"></a> `KDAChunkwise.kernel`。选择支持 FP16/BF16 的 warp 级 MMA atom，形状与累加类型由实例决定。本处传入 ab_dtype `self.q_dtype`，acc_dtype `self.acc_dtype`，shape_mnk `(16, 8, 16)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3364)

<a id="python-a37799ecd85b80"></a> `KDAChunkwise.tmem_load_and_partition_kk`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.kk_mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4389)

<a id="python-5defe3d6c133e8"></a> `KDAChunkwise.tmem_load_and_partition_qk`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.qk_mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4429)

<a id="python-024780ad7178a0"></a> `KDAChunkwise.tmem_load_kv16`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.kv_mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4212)

<a id="python-dcb1f6ac0fbed3"></a> `KDAChunkwise.tmem_load_partition_kv`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.kv_mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4331)

<a id="python-6c67f9a3b99249"></a> `LinearAttentionChunkwise.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L484)

<a id="python-b6068e627b3026"></a> `LinearAttentionChunkwise.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `self.cta_group`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L483)

<a id="python-86ede63c2ba03d"></a> `LinearAttentionChunkwise.__call__`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `o`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L636)

<a id="python-f9cc6b069b7a86"></a> `LinearAttentionChunkwise.epilog_tmem_copy_and_partition`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1823)

<a id="python-0ddf1c4f0dcaf5"></a> `LinearAttentionChunkwise.kernel`。参与 warpgroup 申请额外寄存器预算，需满足配套资源释放。本处传入 `self.num_regs_cuda`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L959)

<a id="python-158a2b1d13625c"></a> `LinearAttentionChunkwise.kernel`。参与 warpgroup 申请额外寄存器预算，需满足配套资源释放。本处传入 `self.num_regs_cuda`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1143)

<a id="python-0eb85a50a5ea9d"></a> `LinearAttentionChunkwise.kernel`。参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多。本处传入 `self.num_regs_epilogue_warps`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1392)

<a id="python-3c1abb74d5e758"></a> `LinearAttentionChunkwise.kernel`。参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多。本处传入 `self.num_regs_mma`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1054)

<a id="python-1431bc132588f8"></a> `LinearAttentionChunkwise.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 环形缓冲级数 `self.acc_stage`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len([self.epilogue_warp_id]))`，屏障存储 `storage.smem_o_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L799)

<a id="python-b7da69f80f92b1"></a> `LinearAttentionChunkwise.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 环形缓冲级数 `self.acc_stage`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len([self.mma_warp_id]))`，屏障存储 `storage.p_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L780)

<a id="python-13631f1b808119"></a> `LinearAttentionChunkwise.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `tmem_store_rAccKV`，元素表示 `self.io_dtype`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1286)

<a id="python-a4f9d117aea3d3"></a> `LinearAttentionChunkwise.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `self.k_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，该阶段预期事务字节 `self.tma_copy_k_bytes`，屏障存储 `storage.load_k_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L742)

<a id="python-c97c535fc0fd45"></a> `LinearAttentionChunkwise.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `self.q_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，该阶段预期事务字节 `self.tma_copy_q_bytes`，屏障存储 `storage.load_q_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L735)

<a id="python-e34e23d329b6c7"></a> `LinearAttentionChunkwise.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `self.v_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，该阶段预期事务字节 `self.tma_copy_v_bytes`，屏障存储 `storage.load_v_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L749)

<a id="python-b5f01b84b04d8c"></a> `LinearAttentionChunkwise.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，屏障存储 `storage.kv_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L763)

<a id="python-55e21c5956288f"></a> `LinearAttentionChunkwise.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，屏障存储 `storage.o_inter_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L792)

<a id="python-c56a674514ada3"></a> `LinearAttentionChunkwise.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len([self.mma_warp_id]))`，屏障存储 `storage.kv16_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L772)

<a id="python-eb3c9f4959b8ed"></a> `LinearAttentionChunkwise.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `self.acc_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，屏障存储 `storage.o_intra_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L786)

<a id="python-fa92283d6becec"></a> `LinearAttentionChunkwise.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `self.acc_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，屏障存储 `storage.s_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L756)

<a id="python-132be708481a33"></a> `LinearAttentionChunkwise.tmem_load_and_partition_qk`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.qk_mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1654)

<a id="python-91f171b9425f13"></a> `LinearAttentionChunkwise.tmem_load_kv16`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.kv_mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1449)

<a id="python-30ea24ac4c8678"></a> `LinearAttentionChunkwise.tmem_load_partition_kv`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.kv_mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1561)

<a id="python-252afe07bdbe2c"></a> `LinearAttentionChunkwiseDecay.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L577)

<a id="python-6e5c7da541f4e7"></a> `LinearAttentionChunkwiseDecay.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `self.cta_group`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L576)

<a id="python-f8b3f3c1f273ab"></a> `LinearAttentionChunkwiseDecay.__call__`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `o`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L746)

<a id="python-ed64ae45345c34"></a> `LinearAttentionChunkwiseDecay.epilog_tmem_copy_and_partition`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2503)

<a id="python-eaa71b611565ad"></a> `LinearAttentionChunkwiseDecay.kernel`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `False`，num_matrices `4`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1161)

<a id="python-6bc5034364f226"></a> `LinearAttentionChunkwiseDecay.kernel`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 transpose `False`，num_matrices `4`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1162)

<a id="python-5431501d405b4a"></a> `LinearAttentionChunkwiseDecay.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len([self.mma_warp_id]))`，屏障存储 `storage.k_weighted_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L913)

<a id="python-d19f14e5ef4282"></a> `LinearAttentionChunkwiseDecay.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 环形缓冲级数 `self.acc_stage`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len([self.epilogue_warp_id]))`，屏障存储 `storage.smem_o_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L906)

<a id="python-1948cf26c7e743"></a> `LinearAttentionChunkwiseDecay.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 环形缓冲级数 `self.acc_stage`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len([self.mma_warp_id]))`，屏障存储 `storage.p_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L887)

<a id="python-d57cf21fdffd7e"></a> `LinearAttentionChunkwiseDecay.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `tmem_store_rAccKV`，元素表示 `self.io_dtype`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1632)

<a id="python-5802d3bbb0654b"></a> `LinearAttentionChunkwiseDecay.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `self.k_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，该阶段预期事务字节 `self.tma_copy_k_bytes`，屏障存储 `storage.load_k_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L849)

<a id="python-e4522e372e8f06"></a> `LinearAttentionChunkwiseDecay.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `self.q_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，该阶段预期事务字节 `self.tma_copy_q_bytes`，屏障存储 `storage.load_q_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L842)

<a id="python-99d511f61c2842"></a> `LinearAttentionChunkwiseDecay.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `self.v_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，该阶段预期事务字节 `self.tma_copy_v_bytes`，屏障存储 `storage.load_v_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L856)

<a id="python-b50ae9e53157af"></a> `LinearAttentionChunkwiseDecay.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，屏障存储 `storage.o_inter_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L899)

<a id="python-a985f6f8a70830"></a> `LinearAttentionChunkwiseDecay.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `self.acc_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，屏障存储 `storage.o_intra_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L893)

<a id="python-57231ee30ea6e9"></a> `LinearAttentionChunkwiseDecay.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `self.acc_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，屏障存储 `storage.s_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L863)

<a id="python-60af5af1378fa0"></a> `LinearAttentionChunkwiseDecay.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `self.kv_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，屏障存储 `storage.kv_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L870)

<a id="python-5995f869de5415"></a> `LinearAttentionChunkwiseDecay.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `self.kv_stage`，生产参与组 `make_thread_cooperative_group(len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len([self.mma_warp_id]))`，屏障存储 `storage.kv16_mbar_ptr.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L879)

<a id="python-097659a63d275a"></a> `LinearAttentionChunkwiseDecay.kernel`。选择支持 FP16/BF16 的 warp 级 MMA atom，形状与累加类型由实例决定。本处传入 ab_dtype `self.io_dtype`，acc_dtype `self.acc_dtype`，shape_mnk `(16, 8, 16)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1152)

<a id="python-57ec702372b528"></a> `LinearAttentionChunkwiseDecay.tmem_load_and_partition_qk`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.qk_mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2350)

<a id="python-c15ab448a1a39b"></a> `LinearAttentionChunkwiseDecay.tmem_load_partition_kv`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.kv_mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2268)

<a id="python-74abcc367ea4b5"></a> `MLAComputeRole.softmax`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `sP.iterator`，`cute.make_layout(((sP.shape[0][0], sP.shape[1]), (sP.shape[0][1], sP.shape[2], sP.shape[3])), stride=((sP.stride[0][0], sP.stride[1]), (sP.stride[0][1], sP.stride[2], sP.stride[3])))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L384)

<a id="python-7c3207516c7479"></a> `MLAComputeRole.softmax`。由所选位段生成 swizzle 映射以重新分布地址。本处传入 `swizzle_bits`，`swizzle_base`，`3`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L402)

<a id="python-ab8d3920c71537"></a> `MLACorrectionRole._epilogue_one_iter`。取以 2 为底的对数。本处传入 `row_sum`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L444)

<a id="python-bc8acb7915948b"></a> `MLAPageTableLoaderRole.run`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.ALWAYS`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_pt_loader.py#L71)

<a id="python-56f21e8622d3db"></a> `MLAStaticTileSchedulerParams.__init__`。为复用的除数预计算快速 divmod 所需参数。本处传入 `problem_shape_b`，loc `loc`，ip `ip`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/scheduler/mla_persistent.py#L50)

<a id="python-362bb7ba4fbc32"></a> `MLAStaticTileSchedulerParams.__init__`。为复用的除数预计算快速 divmod 所需参数。本处传入 `problem_shape_b`，loc `loc`，ip `ip`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_helpers.py#L70)

<a id="python-57412253e0e78b"></a> `MLAStaticTileSchedulerParams.__init__`。为复用的除数预计算快速 divmod 所需参数。本处传入 `problem_shape_s`，loc `loc`，ip `ip`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/scheduler/mla_persistent.py#L54)

[返回Python 调用 专题](layout-and-pipelines.md#stages) · [GPU Wiki 目录](../../README.md)
