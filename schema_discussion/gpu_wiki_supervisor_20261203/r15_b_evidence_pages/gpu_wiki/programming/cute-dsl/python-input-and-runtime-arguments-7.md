# Python 调用 · 流水、张量和测试实参（7）

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-888472952a45c6"></a> `FlashAttentionForwardBase.epilogue`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierFwd.Epilogue)`，number_of_threads `self.num_epilogue_threads + cute.arch.WARP_SIZE`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L401)

<a id="python-739bc43ef6c6c4"></a> `FlashAttentionForwardCombine._setup_attributes`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.ALWAYS`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L139)

<a id="python-8c6d5401a1d0af"></a> `FlashAttentionForwardCombine._setup_attributes`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L98)

<a id="python-cbefff76236f6d"></a> `FlashAttentionForwardCombine._setup_attributes`。由所选位段生成 swizzle 映射以重新分布地址。本处传入 `3`，`2`，`3`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L177)

<a id="python-002061804bdfeb"></a> `FlashAttentionForwardCombine._setup_attributes`。由所选位段生成 swizzle 映射以重新分布地址。本处传入 `4`，`0`，`4`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L175)

<a id="python-200f91785657de"></a> `FlashAttentionForwardCombine._setup_attributes`。由所选位段生成 swizzle 映射以重新分布地址。本处传入 `5`，`0`，`5`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L173)

<a id="python-4952a4704a9275"></a> `FlashAttentionForwardCombine.kernel`。取自然对数。本处传入 `lse_sum_cur`，fastmath `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L556)

<a id="python-73329b9bf11555"></a> `FlashAttentionForwardCombine.kernel`。在调用规定的活跃 warp 成员内求最大值。本处传入 `max_valid_idx`，threads_in_group `threads_per_col`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L538)

<a id="python-c9767acd02fa72"></a> `FlashAttentionForwardCombine.kernel`。在调用规定的活跃 warp 成员内求最大值。本处传入 `ts2rrLSE[None, None, m].load().reduce(cute.ReductionOp.MAX, init_val=-Float32.inf, reduction_profile=0)`，threads_in_group `threads_per_col`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L525)

<a id="python-a8c620823738d5"></a> `FlashAttentionForwardSm100.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L617)

<a id="python-afd9b9ef4330a5"></a> `FlashAttentionForwardSm100.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L573)

<a id="python-9887fa8ae77da9"></a> `FlashAttentionForwardSm100.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L486)

<a id="python-7251852b74e3d7"></a> `FlashAttentionForwardSm100.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `cta_group`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L616)

<a id="python-af01c8ddf13682"></a> `FlashAttentionForwardSm100.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `cta_group`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L572)

<a id="python-56e80c34c30ed5"></a> `FlashAttentionForwardSm100.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `cta_group`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L485)

<a id="python-cc2f85766589c4"></a> `FlashAttentionForwardSm100.correction_loop`。取以 2 为底的对数。本处传入 `row_sum`，fastmath `True`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2796)

<a id="python-abb4b46434ac27"></a> `FlashAttentionForwardSm100.correction_loop`。取以 2 为底的对数。本处传入 `row_sum`，fastmath `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2641)

<a id="python-d4167473ebaffe"></a> `FlashAttentionForwardSm100.correction_loop`。取以 2 为底的对数。本处传入 `row_sum`，fastmath `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2407)

<a id="python-6542208990b222"></a> `FlashAttentionForwardSm100.correction_loop`。按参与 lane 对谓词投票并返回位掩码。本处传入 `scale < 1.0`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2616)

<a id="python-39904c8e866f3a"></a> `FlashAttentionForwardSm100.correction_loop`。按参与 lane 对谓词投票并返回位掩码。本处传入 `scale < 1.0`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2490)

<a id="python-4025bb4a9eaace"></a> `FlashAttentionForwardSm100.correction_loop`。按参与 lane 对谓词投票并返回位掩码。本处传入 `scale < 1.0`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2259)

<a id="python-b923cdda4a3fc1"></a> `FlashAttentionForwardSm100.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 屏障存储 `storage.mbar_load_KV.data_ptr()`，环形缓冲级数 `self.kv_stage`，生产参与组 `cpasync_producer_group`，消费参与组 `mma_warp`，参与 CTA 排布 `cta_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1002)

<a id="python-96094c2dae44c4"></a> `FlashAttentionForwardSm100.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。本处传入 屏障编号 `int(NamedBarrierFwdSm100.TmemPtr)`，参与线程数 `cute.arch.WARP_SIZE * len((self.mma_warp_id, *self.softmax0_warp_ids, *self.softmax1_warp_ids, *self.correction_warp_ids))`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L875)

<a id="python-fd2b60fa83fcfc"></a> `FlashAttentionForwardSm100.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。本处传入 屏障编号 `int(NamedBarrierFwdSm100.TmemPtr)`，参与线程数 `cute.arch.WARP_SIZE * len((self.mma_warp_id, *self.softmax0_warp_ids, *self.softmax1_warp_ids, *self.correction_warp_ids))`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L770)

<a id="python-ed8bfef7880eda"></a> `FlashAttentionForwardSm100Simple.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L421)

<a id="python-5fec8b2007fa25"></a> `FlashAttentionForwardSm100Simple.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L412)

<a id="python-9957182e4f09a7"></a> `FlashAttentionForwardSm100Simple.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `cta_group`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L420)

<a id="python-fdf86afd549da0"></a> `FlashAttentionForwardSm100Simple.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `cta_group`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L411)

<a id="python-c84afb8aaebb24"></a> `FlashAttentionForwardSm100Simple.correction_loop`。取以 2 为底的对数。本处传入 `row_sum`，fastmath `True`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2133)

<a id="python-7cadff3edec522"></a> `FlashAttentionForwardSm100Simple.correction_loop`。取以 2 为底的对数。本处传入 `row_sum`，fastmath `True`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L2033)

<a id="python-8e2888f6eb5046"></a> `FlashAttentionForwardSm100Simple.correction_loop`。按参与 lane 对谓词投票并返回位掩码。本处传入 `scale < 1.0`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2039)

<a id="python-f21c8bcb90819d"></a> `FlashAttentionForwardSm100Simple.correction_loop`。按参与 lane 对谓词投票并返回位掩码。本处传入 `scale < 1.0`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1943)

<a id="python-5461dd7a5a88ee"></a> `FlashAttentionForwardSm90.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L262)

<a id="python-f4663c44acb381"></a> `FlashAttentionForwardSm90.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L263)

<a id="python-efb9848565e4de"></a> `FlashAttentionForwardSm90.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L260)

<a id="python-0b9bb7187a6ddb"></a> `FlashAttentionForwardSm90.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L261)

<a id="python-f83a3971139bdc"></a> `FlashAttentionForwardSm90.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L261)

<a id="python-0a94289a48fb31"></a> `FlashAttentionForwardSm90.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L262)

<a id="python-4569f5fd74dc70"></a> `FlashAttentionForwardSm90.mma_init`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierFwd.WarpSchedulerWG1)`，number_of_threads `2 * self.num_threads_per_warp_group`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L1473)

<a id="python-06930c6122d43d"></a> `FlashAttentionForwardSm90.mma_init`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierFwd.WarpSchedulerWG1)`，number_of_threads `2 * self.num_threads_per_warp_group`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1484)

<a id="python-3102eb4ebb46e6"></a> `FlashAttentionForwardSm90.warp_scheduler_barrier_arrive`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierFwd.WarpSchedulerWG1) + next_wg`，number_of_threads `2 * self.num_threads_per_warp_group`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L1531)

<a id="python-a0645ddedd2783"></a> `FlashAttentionForwardSm90.warp_scheduler_barrier_arrive`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierFwd.WarpSchedulerWG1) + next_wg`，number_of_threads `2 * self.num_threads_per_warp_group`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1542)

<a id="python-b57b74accc53f9"></a> `FlashAttentionMLAForwardSm100.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L556)

<a id="python-bef2cd814bb982"></a> `FlashAttentionMLAForwardSm100.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `self.cta_group`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L521)

<a id="python-7d2371afdad3bf"></a> `FlashAttentionMLAForwardSm100.correction_loop`。取以 2 为底的对数。本处传入 `row_sum`，fastmath `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3073)

<a id="python-a94c293e99f1f8"></a> `FlashAttentionMLAForwardSm100.correction_loop`。按参与 lane 对谓词投票并返回位掩码。本处传入 `scale < 1.0`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2988)

<a id="python-5d341e3832f233"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L535)

<a id="python-bee99f2cbf3c34"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `self.cta_group`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L499)

<a id="python-4b3606b242e591"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L528)

<a id="python-2c0ec902ad6149"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 `True`，`4`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1789)

<a id="python-8096e7201c24e9"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 `True`，`4`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1790)

<a id="python-695a8e8e680deb"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`。在每个指定层级分别求维度乘积。本处传入 `sdV.shape[:2]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2031)

<a id="python-5812fd7bba7615"></a> `FlashAttentionSparseMLABackwardSm100.load`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1320)

<a id="python-6095197e439981"></a> `FlashAttentionSparseMLABackwardSm100.mma`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1532)

<a id="python-5ed0c14db88e43"></a> `FusedAddRMSNormKernel.kernel`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L315)

<a id="python-2ace3ed3a76929"></a> `FusedAddRMSNormQuantKernel.kernel`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L637)

<a id="python-204d4ad55e12d8"></a> `GDNTileSchedulerParams.__init__`。为复用的除数预计算快速 divmod 所需参数。本处传入 `num_seqs`，loc `loc`，ip `ip`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_tile_scheduler.py#L85)

<a id="python-863e6d82fe314e"></a> `GDNTileSchedulerParams.__init__`。为复用的除数预计算快速 divmod 所需参数。本处传入 `self.num_o_heads`，loc `loc`，ip `ip`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_tile_scheduler.py#L89)

<a id="python-a21c40bf15f6c9"></a> `GatedDeltaNetChunkedKernel.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L591)

<a id="python-1498c9731241c0"></a> `GatedDeltaNetChunkedKernel.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `self.cta_group`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L590)

<a id="python-c885d0eaf147e2"></a> `GatedDeltaNetChunkedKernel.__call__`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `s_checkpoints.iterator`，`cute.make_layout`（`(s_checkpoints.shape[2], s_checkpoints.shape[3], (h_r, h_qv), s_checkpoints.shape[0])`, `stride`=`(s_checkpoints.stride[2], s_checkpoints.stride[3], (s_checkpoints.stride[1], h_r * s_checkpoints.stride[1]), s_checkpoints.stride[0])`）。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L502)

<a id="python-f09c48be0a41fe"></a> `GatedDeltaNetChunkedKernel.__call__`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `s_in.iterator`，`cute.make_layout((s_in.shape[2], s_in.shape[3], (h_r, h_qv), s_in.shape[0]), stride=(s_in.stride[2], s_in.stride[3], (s_in.stride[1], h_r * s_in.stride[1]), s_in.stride[0]))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L476)

<a id="python-d3a6aeaea7b36a"></a> `GatedDeltaNetChunkedKernel.__call__`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `s_out.iterator`，`cute.make_layout((s_out.shape[2], s_out.shape[3], (h_r, h_qv), s_out.shape[0]), stride=(s_out.stride[2], s_out.stride[3], (s_out.stride[1], h_r * s_out.stride[1]), s_out.stride[0]))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L489)

<a id="python-644820d9432408"></a> `GatedDeltaNetChunkedKernel.__call__._mma_op`。选择支持 FP16/BF16 的 warp 级 MMA atom，形状与累加类型由实例决定。本处传入 `self.io_dtype`，`self.acc_dtype`，`(mma_tiler[0], mma_tiler[1], 16)`，`self.cta_group`，`OperandSourceA`，`a_major`，`b_major`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L526)

<a id="python-7d39abcf827a6b"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 num_matrices `4`，transpose `False`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2765)

<a id="python-0ff7b3c34fe845"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 num_matrices `4`，transpose `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2772)

<a id="python-0d64991da95101"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 num_matrices `4`，transpose `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2779)

<a id="python-de89a94bf8ee76"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 num_matrices `4`，transpose `False`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2786)

<a id="python-2b7f2de60e43b4"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`。选择支持 FP16/BF16 的 warp 级 MMA atom，形状与累加类型由实例决定。本处传入 `self.io_dtype`，`self.acc_dtype`，`(16, 8, 16)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2755)

<a id="python-866e582899f70e"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 num_matrices `4`，transpose `False`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2856)

<a id="python-0f7ede78f619b2"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 num_matrices `4`，transpose `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2863)

<a id="python-b2f96f0bb66152"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 num_matrices `4`，transpose `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2870)

<a id="python-94caaf8b6c96a8"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 num_matrices `4`，transpose `False`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2877)

<a id="python-50d805c2f776bb"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`。选择支持 FP16/BF16 的 warp 级 MMA atom，形状与累加类型由实例决定。本处传入 `self.io_dtype`，`self.acc_dtype`，`(16, 8, 16)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2846)

<a id="python-41aa8ae8d984fc"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 num_matrices `1`，transpose `False`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2656)

<a id="python-c6b99a429d6040"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 num_matrices `1`，transpose `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2663)

<a id="python-963975feb39e51"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 num_matrices `1`，transpose `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2670)

<a id="python-4794d164767a45"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 num_matrices `1`，transpose `False`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2677)

<a id="python-5762be0e6588bd"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`。选择支持 FP16/BF16 的 warp 级 MMA atom，形状与累加类型由实例决定。本处传入 `self.io_dtype`，`self.acc_dtype`，`(16, 8, 8)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2648)

<a id="python-79ea549c44aa0b"></a> `GatedDeltaNetChunkedKernel._transform_to_position_independent_layout`。由所选位段生成 swizzle 映射以重新分布地址。本处传入 `swizzle_inner.num_bits`，`pisl_swizzle_base`，`swizzle_inner.num_shift`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3693)

[返回Python 调用 专题](layout-and-pipelines.md#stages) · [GPU Wiki 目录](../../README.md)
