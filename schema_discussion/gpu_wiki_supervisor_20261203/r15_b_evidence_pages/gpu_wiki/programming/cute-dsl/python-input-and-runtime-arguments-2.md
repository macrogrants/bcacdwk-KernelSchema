# Python 调用 · 流水、张量和测试实参（2）

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-8ea4f0fd6f39dc"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多。本处传入 `self.num_regs_other`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2049)

<a id="python-5f97288ac6e3dd"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.ALWAYS`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1077)

<a id="python-4d055226fc5a3b"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `self.dsk_acc_stage`，生产参与组 `make_thread_cooperative_group(len(self.compute_warp_ids) * self.threads_per_warp * self.cluster_shape_mnk[0])`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，屏障存储 `storage.ds_mma_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L714)

<a id="python-3e779578c41e21"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `self.do_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，该阶段预期事务字节 `self.tma_copy_do_bytes`，屏障存储 `storage.load_do_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L676)

<a id="python-c263eacb627a71"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `self.k_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，该阶段预期事务字节 `self.tma_copy_k_bytes`，屏障存储 `storage.load_k_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L658)

<a id="python-099bfefbbdc660"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `self.kt_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，该阶段预期事务字节 `self.tma_copy_kt_bytes`，屏障存储 `storage.load_kt_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L685)

<a id="python-d52168652325a7"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `self.q_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，该阶段预期事务字节 `self.tma_copy_q_bytes`，屏障存储 `storage.load_q_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L649)

<a id="python-833ec5c4196b4d"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `self.v_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，该阶段预期事务字节 `self.tma_copy_v_bytes`，屏障存储 `storage.load_v_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L667)

<a id="python-073435ab96e531"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `self.dov_acc_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(len(self.compute_warp_ids) * self.threads_per_warp * self.cluster_shape_mnk[0])`，屏障存储 `storage.mma_dp_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L704)

<a id="python-7ecb67a1e065e1"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `self.epi_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(len(self.epilogue_warp_ids) * self.threads_per_warp * self.cluster_shape_mnk[0])`，屏障存储 `storage.mma_dq_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L724)

<a id="python-bf44baf0e8dc8d"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `self.qk_acc_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(len(self.compute_warp_ids) * self.threads_per_warp * self.cluster_shape_mnk[0])`，屏障存储 `storage.mma_s_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L694)

<a id="python-52091c40d0167d"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `cta_group`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L454)

<a id="python-699a24d00ac887"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `(s_q, d, ((h_r, h_k), b))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L159)

<a id="python-df5f7088a87306"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。参与 warpgroup 申请额外寄存器预算，需满足配套资源释放。本处传入 `self.num_regs_softmax`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1287)

<a id="python-eb2aa9d723d171"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。参与 warpgroup 申请额外寄存器预算，需满足配套资源释放。本处传入 `self.schedule.num_regs_softmax`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L549)

<a id="python-f54a8a08fcfc9f"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。参与 warpgroup 申请额外寄存器预算，需满足配套资源释放。本处传入 `self.schedule.num_regs_softmax`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L583)

<a id="python-991e93b66929cc"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多。本处传入 `self.num_regs_correction`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1407)

<a id="python-d986d82cd6b9b3"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多。本处传入 `self.num_regs_other`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L785)

<a id="python-2d1e4853649b4f"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多。本处传入 `self.num_regs_other`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L809)

<a id="python-e6eaa0c2edfab2"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多。本处传入 `self.num_regs_other`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1037)

<a id="python-995dd8c9b19501"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多。本处传入 `self.num_regs_other`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1501)

<a id="python-776e68c3bb52cc"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多。本处传入 `self.num_regs_other`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1513)

<a id="python-11d80f29df7add"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多。本处传入 `self.num_regs_other`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1516)

<a id="python-4f03a0af13f9bc"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多。本处传入 `self.schedule.num_regs_correction`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L617)

<a id="python-99110fff6fcc49"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多。本处传入 `self.schedule.num_regs_empty`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L472)

<a id="python-f6c37ec5fbf189"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多。本处传入 `self.schedule.num_regs_other`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L478)

<a id="python-618ba2e012b212"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多。本处传入 `self.schedule.num_regs_other`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L502)

<a id="python-b7c137dd9da33e"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。参与 warpgroup 降低寄存器预算，使同 CTA 其他参与角色可分配更多。本处传入 `self.schedule.num_regs_other`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L532)

<a id="python-0cb24165b2d5c4"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.softmax_warp_ids))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.correction_warp_ids))`，屏障存储 `storage.sum_mbar_ptr.data_ptr()`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L656)

<a id="python-c5d4a88542875f"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 环形缓冲级数 `self.qk_acc_stage`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.softmax_warp_ids))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.correction_warp_ids))`，屏障存储 `storage.s_corr_mbar_ptr.data_ptr()`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L645)

<a id="python-0a3ce403c45453"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `self.qk_acc_stage`，生产参与组 `make_thread_cooperative_group(len(self.softmax_warp_ids) * self.threads_per_warp * self.cluster_shape_mnk[0])`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，屏障存储 `storage.p_mma_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L635)

<a id="python-47b9f0172a2336"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `self.kv_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，该阶段预期事务字节 `self.tma_copy_kv_bytes`，屏障存储 `storage.load_kv_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L616)

<a id="python-d8c94eb5b752b8"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `self.q_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，该阶段预期事务字节 `self.tma_copy_q_bytes`，屏障存储 `storage.load_q_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L607)

<a id="python-efdbba164dea69"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `self.mma_corr_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(len(self.correction_warp_ids) * self.threads_per_warp * self.cluster_shape_mnk[0])`，屏障存储 `storage.mma_corr_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L667)

<a id="python-257969e626ee61"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `self.qk_acc_stage`，生产参与组 `make_thread_cooperative_group(len([self.mma_warp_id]))`，消费参与组 `make_thread_cooperative_group(len(self.softmax_warp_ids) * self.threads_per_warp * self.cluster_shape_mnk[0])`，屏障存储 `storage.mma_s_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L625)

<a id="python-28bf523df4806d"></a> `BlackwellFusedMultiHeadAttentionForward.store_sum_max`。取自然对数。本处传入 `row_sum`，fastmath `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1880)

<a id="python-40cb094d2e1e57"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `cta_group`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L581)

<a id="python-70638e8e7c110d"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.epilogue`。取以 2 为底的对数。本处传入 `row_sum`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3262)

<a id="python-80b8d9909244d0"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_page_table`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.ALWAYS`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1596)

<a id="python-132c363d35180f"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_load_qkv_pipeline`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `load_qkv_mbar_ptr`，环形缓冲级数 `load_stages`，生产参与组 `load_qkv_producer_group`，消费参与组 `load_qkv_consumer_group`，该阶段预期事务字节 `tx_count`，参与 CTA 排布 `cta_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3329)

<a id="python-78c734745bc896"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_mma_o_pipeline`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `mma_o_mbar_ptr`，环形缓冲级数 `self.mma_o_stage`，生产参与组 `mma_o_producer_group`，消费参与组 `mma_o_consumer_group`，参与 CTA 排布 `cta_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3464)

<a id="python-93e41e1667b46b"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_mma_s_pipeline`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `mma_s_mbar_ptr`，环形缓冲级数 `self.mma_s_stage`，生产参与组 `mma_s_producer_group`，消费参与组 `mma_s_consumer_group`，参与 CTA 排布 `cta_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3365)

<a id="python-1c41bff9bde08f"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_p_mma_pipeline`。按阶段连接普通 producer 到 UMMA consumer。本处传入 屏障存储 `p_mma_mbar_ptr`，环形缓冲级数 `self.p_mma_stage`，生产参与组 `p_mma_producer_group`，消费参与组 `p_mma_consumer_group`，参与 CTA 排布 `cta_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3400)

<a id="python-bab96d4182d2c8"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_paged_tiled_tma_atom`。按相同逻辑形状产生用于坐标识别的布局。本处传入 `gmem.shape`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L785)

<a id="python-7e71457b768a3e"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`。取以 2 为底的对数。本处传入 `sum_lse`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1450)

<a id="python-aa9d38e7447530"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `4`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1469)

<a id="python-577d7e22fdd3c8"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`。在调用规定的活跃 warp 成员内求最大值。本处传入 `lse_max`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1441)

<a id="python-073249825a23ff"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `sP.iterator`，`cute.make_layout(((sP.shape[0][0], sP.shape[1]), (sP.shape[0][1], sP.shape[2], sP.shape[3])), stride=((sP.stride[0][0], sP.stride[1]), (sP.stride[0][1], sP.stride[2], sP.stride[3])))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2812)

<a id="python-9e0afbf894ff9b"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`。由所选位段生成 swizzle 映射以重新分布地址。本处传入 `swizzle_bits`，`swizzle_base`，`3`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2834)

<a id="python-31c6bb0242bfc5"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `cta_group`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L661)

<a id="python-7d43ec7db4307b"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.epilogue`。取以 2 为底的对数。本处传入 `row_sum`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3688)

<a id="python-ecf66ddab1d9d3"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_and_init_load_qkv_pipeline`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `load_qkv_mbar_ptr`，环形缓冲级数 `load_stages`，生产参与组 `load_qkv_producer_group`，消费参与组 `load_qkv_consumer_group`，该阶段预期事务字节 `tx_count`，参与 CTA 排布 `cta_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3730)

<a id="python-cf1bd690b41623"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_and_init_mma_o_pipeline`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `mma_o_mbar_ptr`，环形缓冲级数 `self.mma_o_stage`，生产参与组 `mma_o_producer_group`，消费参与组 `mma_o_consumer_group`，参与 CTA 排布 `cta_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3865)

<a id="python-e58bcb061066d8"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_and_init_mma_s_pipeline`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `mma_s_mbar_ptr`，环形缓冲级数 `self.mma_s_stage`，生产参与组 `mma_s_producer_group`，消费参与组 `mma_s_consumer_group`，参与 CTA 排布 `cta_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3766)

<a id="python-4c69480e4dad78"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_and_init_p_mma_pipeline`。按阶段连接普通 producer 到 UMMA consumer。本处传入 屏障存储 `p_mma_mbar_ptr`，环形缓冲级数 `self.p_mma_stage`，生产参与组 `p_mma_producer_group`，消费参与组 `p_mma_consumer_group`，参与 CTA 排布 `cta_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3801)

<a id="python-7c64b62aaba060"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_paged_tiled_tma_atom`。按相同逻辑形状产生用于坐标识别的布局。本处传入 `gmem.shape`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L896)

<a id="python-f2a01a4c6e3210"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`。取以 2 为底的对数。本处传入 `sum_lse`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1680)

<a id="python-50ce72a6e90f32"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `4`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1699)

<a id="python-351a571d2b230d"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`。在调用规定的活跃 warp 成员内求最大值。本处传入 `lse_max`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1671)

<a id="python-29312f784ea26b"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `sP.iterator`，`cute.make_layout(((sP.shape[0][0], sP.shape[1]), (sP.shape[0][1], sP.shape[2], sP.shape[3])), stride=((sP.stride[0][0], sP.stride[1]), (sP.stride[0][1], sP.stride[2], sP.stride[3])))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3213)

<a id="python-feb6dcfcf3d408"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`。由所选位段生成 swizzle 映射以重新分布地址。本处传入 `swizzle_bits`，`swizzle_base`，`3`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3235)

<a id="python-9b83253491fc77"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`。取以 2 为底的对数。本处传入 `sum_lse`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L669)

<a id="python-5dab6f9ad70d27"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `4`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L682)

<a id="python-bdcc1946732c97"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`。在调用规定的活跃 warp 成员内求最大值。本处传入 `lse_max`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L662)

<a id="python-549e31220f6fbd"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`。取以 2 为底的对数。本处传入 `sum_lse`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L687)

<a id="python-f9580a782623b7"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `4`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L700)

<a id="python-9a210eb7c97ae4"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`。在调用规定的活跃 warp 成员内求最大值。本处传入 `lse_max`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L680)

<a id="python-55fa4250f521e3"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L920)

<a id="python-fd2be6d14116a2"></a> `BlockScaledContiguousGatherGroupedGemmKernel._get_tma_atom_kind`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `tcgen05.CtaGroup.ONE`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3250)

<a id="python-d5998b789e77b3"></a> `BlockScaledContiguousGatherGroupedGemmKernel._get_tma_atom_kind`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `tcgen05.CtaGroup.TWO`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3246)

<a id="python-8f39547284e7e6"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1600)

<a id="python-98f348e52a1ba0"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1613)

<a id="python-09ca6c462a64b6"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `sA.iterator`，layout `cute.make_layout((self.cta_tile_shape_mnk[0], self.cta_tile_shape_mnk[2], self.num_ab_stage), stride=(self.cta_tile_shape_mnk[2], 1, self.cta_tile_shape_mnk[0] * self.cta_tile_shape_mnk[2]))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1619)

<a id="python-f4b398b573fb4d"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `tCtAcc_fake.iterator`，`cute.make_layout(tCtAcc_fake.shape, stride=(tCtAcc_fake.stride[0], tCtAcc_fake.stride[1], tCtAcc_fake.stride[2], (256 - self.num_sf_tmem_cols) * tCtAcc_fake.stride[0][1]))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1448)

<a id="python-c51d3c487b3dc7"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 屏障存储 `storage.tile_info_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_tile_stage`，生产参与组 `tile_info_pipeline_producer_group`，消费参与组 `tile_info_pipeline_consumer_group`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1291)

<a id="python-aaee91716b005d"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 屏障存储 `storage.a_sync_transform_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_ab_stage`，生产参与组 `a_sync_transform_pipeline_producer_group`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread)`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1237)

<a id="python-0f9b92fbe49f31"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.b_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_ab_stage`，生产参与组 `b_pipeline_producer_group`，消费参与组 `b_pipeline_consumer_group`，该阶段预期事务字节 `self.num_tma_load_bytes`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1255)

<a id="python-cf45c576c52187"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.acc_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_acc_stage`，生产参与组 `acc_pipeline_producer_group`，消费参与组 `acc_pipeline_consumer_group`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1274)

<a id="python-4521057d00b53f"></a> `BlockSparsityKernel.kernel`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/compute_block_sparsity.py#L100)

<a id="python-fa87f4db8fbb0b"></a> `BlockSparsityKernel.kernel`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L137)

[返回Python 调用 专题](layout-and-pipelines.md#stages) · [GPU Wiki 目录](../../README.md)
