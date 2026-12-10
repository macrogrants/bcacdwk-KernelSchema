# Python 调用 · 流水、张量和测试实参（6）

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-0b9095588764f0"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierFwd.PFull)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1306)

<a id="python-fc28f9294393cd"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`。等待已提交的相应 warpgroup 异步组降至允许的在飞数。本处传入 `0`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1281)

<a id="python-668126bb6db776"></a> `FFPAAttnFwdSm90SplitD.mma_wg2`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierFwd.PEmpty)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1543)

<a id="python-0394b4624a91fd"></a> `FFPAAttnFwdSm90SplitD.mma_wg2`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierFwd.PEmpty)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1624)

<a id="python-e18f2ead1c5344"></a> `FFPAAttnSm80SplitDPersistQ._setup_attributes`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cute.nvgpu.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1124)

<a id="python-00dbc611b962e6"></a> `FlashAttentionBackwardPostprocess._setup_attributes`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L140)

<a id="python-0ff508de04e748"></a> `FlashAttentionBackwardPostprocess._setup_attributes`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L140)

<a id="python-3aa902c6c2b962"></a> `FlashAttentionBackwardSm100.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L563)

<a id="python-5e5e0a609b4edd"></a> `FlashAttentionBackwardSm100.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L567)

<a id="python-9f5b424cd273f9"></a> `FlashAttentionBackwardSm100.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `self.cta_group`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L602)

<a id="python-8adc89f6b1f207"></a> `FlashAttentionBackwardSm100.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `self.cta_group`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L606)

<a id="python-a50b7281c689d4"></a> `FlashAttentionBackwardSm100.compute_loop`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3104)

<a id="python-c2745996a2a6d6"></a> `FlashAttentionBackwardSm100.compute_loop`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3095)

<a id="python-3a00665a42ddba"></a> `FlashAttentionBackwardSm100.compute_loop`。在同一 phase 报告到达并增加预期事务字节，完成须满足两套计数。本处传入 `dS_cluster_full_mbar_ptr`，`stage_copy_bytes`，peer_cta_rank_in_cluster `peer_cta_rank_in_cluster`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3285)

<a id="python-11ce5446eccfdc"></a> `FlashAttentionBackwardSm100.compute_loop`。在同一 phase 报告到达并增加预期事务字节，完成须满足两套计数。本处传入 `dS_cluster_full_mbar_ptr`，`stage_copy_bytes`，peer_cta_rank_in_cluster `peer_cta_rank_in_cluster`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3273)

<a id="python-710a6782f1558c"></a> `FlashAttentionBackwardSm100.compute_loop`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `tSrP_r2t_f32`，`self.q_dtype`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3106)

<a id="python-d152cd6654ed66"></a> `FlashAttentionBackwardSm100.compute_loop`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `tSrP_r2t_f32`，`self.q_dtype`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3097)

<a id="python-59701ce766c148"></a> `FlashAttentionBackwardSm100.compute_loop`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `tdPrdS_cvt`，`Float32`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3234)

<a id="python-3a5f3912ffa507"></a> `FlashAttentionBackwardSm100.compute_loop`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `tdPrdS_cvt`，`Float32`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3222)

<a id="python-a4401052f2e71f"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `barrier_id + wg_idx`，number_of_threads `128 + cute.arch.WARP_SIZE`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L4018)

<a id="python-e49177e6eaa2e7"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `barrier_id + wg_idx`，number_of_threads `128 + cute.arch.WARP_SIZE`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3958)

<a id="python-eb74977baeabe8"></a> `FlashAttentionBackwardSm100.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.LSE_mbar_ptr.data_ptr()`，环形缓冲级数 `self.Q_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_group_compute`，该阶段预期事务字节 `self.tma_copy_bytes['LSE']`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1231)

<a id="python-3b0283ac216bb0"></a> `FlashAttentionBackwardSm100.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.LSE_mbar_ptr.data_ptr()`，环形缓冲级数 `self.Q_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_group_compute`，该阶段预期事务字节 `self.tma_copy_bytes['LSE']`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1221)

<a id="python-e22fc371f09d87"></a> `FlashAttentionBackwardSm100.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.dPsum_mbar_ptr.data_ptr()`，环形缓冲级数 `self.dO_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_group_compute`，该阶段预期事务字节 `self.tma_copy_bytes['dPsum']`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1240)

<a id="python-4648bd480502df"></a> `FlashAttentionBackwardSm100.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.dPsum_mbar_ptr.data_ptr()`，环形缓冲级数 `self.dO_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_group_compute`，该阶段预期事务字节 `self.tma_copy_bytes['dPsum']`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1230)

<a id="python-0fb6d374b17b6a"></a> `FlashAttentionBackwardSm100.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `1`，生产参与组 `pipeline_PdS_producer_group`，消费参与组 `pipeline_PdS_consumer_group`，屏障存储 `storage.dS_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1211)

<a id="python-eb93fcf3552695"></a> `FlashAttentionBackwardSm100.kernel`。按阶段连接普通 producer 到 UMMA consumer。本处传入 环形缓冲级数 `1`，生产参与组 `pipeline_PdS_producer_group`，消费参与组 `pipeline_PdS_consumer_group`，屏障存储 `storage.dS_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1201)

<a id="python-5c90da6d93ffe1"></a> `FlashAttentionBackwardSm100.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.Kt_mbar_ptr.data_ptr()`，环形缓冲级数 `self.single_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_group`，该阶段预期事务字节 `self.tma_copy_bytes['K']`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1272)

<a id="python-7297b3fca51d86"></a> `FlashAttentionBackwardSm100.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.Kt_mbar_ptr.data_ptr()`，环形缓冲级数 `self.single_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_group`，该阶段预期事务字节 `self.tma_copy_bytes['K']`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1262)

<a id="python-2f7f320afd4897"></a> `FlashAttentionBackwardSm100.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.Q_mbar_ptr.data_ptr()`，环形缓冲级数 `self.Q_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_group`，该阶段预期事务字节 `self.tma_copy_bytes['Q']`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1249)

<a id="python-9e9be88f190c83"></a> `FlashAttentionBackwardSm100.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.Q_mbar_ptr.data_ptr()`，环形缓冲级数 `self.Q_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_group`，该阶段预期事务字节 `self.tma_copy_bytes['Q']`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1239)

<a id="python-febe5848924145"></a> `FlashAttentionBackwardSm100.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.Qt_mbar_ptr.data_ptr()`，环形缓冲级数 `self.Q_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_group`，该阶段预期事务字节 `self.tma_copy_bytes['Q']`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1263)

<a id="python-570be2e8ef0b96"></a> `FlashAttentionBackwardSm100.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.Qt_mbar_ptr.data_ptr()`，环形缓冲级数 `self.Q_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_group`，该阶段预期事务字节 `self.tma_copy_bytes['Q']`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1253)

<a id="python-e4d0f7ef0e1d5e"></a> `FlashAttentionBackwardSm100.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.dO_mbar_ptr.data_ptr()`，环形缓冲级数 `self.dO_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_group`，该阶段预期事务字节 `self.tma_copy_bytes['dO']`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `False`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1284)

<a id="python-f3e015a577467e"></a> `FlashAttentionBackwardSm100.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.dO_mbar_ptr.data_ptr()`，环形缓冲级数 `self.dO_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_group`，该阶段预期事务字节 `self.tma_copy_bytes['dO']`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `False`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1274)

<a id="python-412480a7b6144f"></a> `FlashAttentionBackwardSm100.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `1`，生产参与组 `pipeline_producer_group_MMA_AsyncThread`，消费参与组 `pipeline_consumer_group_MMA_AsyncThread_dQ`，屏障存储 `storage.dQ_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1194)

<a id="python-46166059f94ce0"></a> `FlashAttentionBackwardSm100.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `1`，生产参与组 `pipeline_producer_group_MMA_AsyncThread`，消费参与组 `pipeline_consumer_group_MMA_AsyncThread_dQ`，屏障存储 `storage.dQ_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1184)

<a id="python-60662bdc71618d"></a> `FlashAttentionBackwardSm100.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `1`，生产参与组 `pipeline_producer_group_MMA_AsyncThread`，消费参与组 `pipeline_consumer_group_MMA_AsyncThread`，屏障存储 `storage.S_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1169)

<a id="python-2b39648caeada2"></a> `FlashAttentionBackwardSm100.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `1`，生产参与组 `pipeline_producer_group_MMA_AsyncThread`，消费参与组 `pipeline_consumer_group_MMA_AsyncThread`，屏障存储 `storage.S_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1159)

<a id="python-7337a09f70b437"></a> `FlashAttentionBackwardSm100.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `1`，生产参与组 `pipeline_producer_group_MMA_AsyncThread`，消费参与组 `pipeline_consumer_group_MMA_AsyncThread`，屏障存储 `storage.dP_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1176)

<a id="python-15f4468da74dba"></a> `FlashAttentionBackwardSm100.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `1`，生产参与组 `pipeline_producer_group_MMA_AsyncThread`，消费参与组 `pipeline_consumer_group_MMA_AsyncThread`，屏障存储 `storage.dP_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1166)

<a id="python-79fd1b2177420d"></a> `FlashAttentionBackwardSm100.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `2`，生产参与组 `pipeline_producer_group_MMA_AsyncThread`，消费参与组 `pipeline_consumer_group_MMA_AsyncThread`，屏障存储 `storage.dKV_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1183)

<a id="python-33e8f69a6db129"></a> `FlashAttentionBackwardSm100.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `2`，生产参与组 `pipeline_producer_group_MMA_AsyncThread`，消费参与组 `pipeline_consumer_group_MMA_AsyncThread`，屏障存储 `storage.dKV_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1173)

<a id="python-654cd3294cac0a"></a> `FlashAttentionBackwardSm100.split_wg`。在每个指定层级分别求维度乘积。本处传入 `t.shape`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2708)

<a id="python-e0f3a308487bee"></a> `FlashAttentionBackwardSm100.split_wg`。在每个指定层级分别求维度乘积。本处传入 `t.shape`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L2705)

<a id="python-f9029ea0f87c63"></a> `FlashAttentionBackwardSm80._setup_attributes`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L232)

<a id="python-36a4fccbd72bca"></a> `FlashAttentionBackwardSm80._setup_attributes`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L273)

<a id="python-e3a752acf1952e"></a> `FlashAttentionBackwardSm80._setup_attributes`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L239)

<a id="python-f804aa9ba87ea9"></a> `FlashAttentionBackwardSm80._setup_attributes`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L280)

<a id="python-65d7f529b7456a"></a> `FlashAttentionBackwardSm90.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L498)

<a id="python-617e7cda8113c5"></a> `FlashAttentionBackwardSm90.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L504)

<a id="python-355be9da94e944"></a> `FlashAttentionBackwardSm90.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L489)

<a id="python-763e8356cef3f2"></a> `FlashAttentionBackwardSm90.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L495)

<a id="python-b7f7a64f170ca7"></a> `FlashAttentionBackwardSm90.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L463)

<a id="python-4e47529af23f10"></a> `FlashAttentionBackwardSm90.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L469)

<a id="python-0d4b80fb96ed0f"></a> `FlashAttentionBackwardSm90.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L475)

<a id="python-e077364700f500"></a> `FlashAttentionBackwardSm90.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L481)

<a id="python-ffdf61dd969035"></a> `FlashAttentionBackwardSm90.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L454)

<a id="python-0b2783bbc8842b"></a> `FlashAttentionBackwardSm90.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L460)

<a id="python-cc06ecc78b2cb6"></a> `FlashAttentionBackwardSm90.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L466)

<a id="python-80ecaabcc3588e"></a> `FlashAttentionBackwardSm90.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L472)

<a id="python-20fea1bdc781ed"></a> `FlashAttentionBackwardSm90._get_stat`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `tSrS`，选择 mode `[0, 1]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1457)

<a id="python-4cf4fe824a32b5"></a> `FlashAttentionBackwardSm90._get_stat`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `tSrS`，选择 mode `[0, 1]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1438)

<a id="python-b22c8426f00a91"></a> `FlashAttentionBackwardSm90.dQaccum_store`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.dQEmptyWG0) + warp_group_idx`，number_of_threads `self.num_threads_per_warp_group + cute.arch.WARP_SIZE`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1845)

<a id="python-2f26ed564c3c91"></a> `FlashAttentionBackwardSm90.dQaccum_store`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.dQEmptyWG0) + warp_group_idx`，number_of_threads `self.num_threads_per_warp_group + cute.arch.WARP_SIZE`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1810)

<a id="python-2b621b65102b6f"></a> `FlashAttentionBackwardSm90.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.mbar_ptr_Q.data_ptr()`，环形缓冲级数 `self.Q_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_group`，该阶段预期事务字节 `self.tma_copy_bytes['Q'] + self.tma_copy_bytes['LSE']`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L686)

<a id="python-c031c757e48d72"></a> `FlashAttentionBackwardSm90.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.mbar_ptr_Q.data_ptr()`，环形缓冲级数 `self.Q_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_group`，该阶段预期事务字节 `self.tma_copy_bytes['Q'] + self.tma_copy_bytes['LSE']`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L673)

<a id="python-f13cb2727cfb44"></a> `FlashAttentionBackwardSm90.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.mbar_ptr_dO.data_ptr()`，环形缓冲级数 `self.dO_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_group`，该阶段预期事务字节 `self.tma_copy_bytes['dO'] + self.tma_copy_bytes['dPsum']`，是否推迟初始化同步 `False`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L694)

<a id="python-5e9307f05db753"></a> `FlashAttentionBackwardSm90.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.mbar_ptr_dO.data_ptr()`，环形缓冲级数 `self.dO_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_group`，该阶段预期事务字节 `self.tma_copy_bytes['dO'] + self.tma_copy_bytes['dPsum']`，是否推迟初始化同步 `False`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L681)

<a id="python-168b9941ce3525"></a> `FlashAttentionBackwardSm90.mma`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1245)

<a id="python-0cbe8d18cdf6a5"></a> `FlashAttentionBackwardSm90.mma`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1249)

<a id="python-ea498132222bc2"></a> `FlashAttentionBackwardSm90.mma`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1230)

<a id="python-66ca0f3295621f"></a> `FlashAttentionBackwardSm90.mma`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1234)

<a id="python-377fa39f2c3c96"></a> `FlashAttentionBackwardSm90.mma_one_m_block`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1516)

<a id="python-2877dcc3e0a71a"></a> `FlashAttentionBackwardSm90.mma_one_m_block`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1497)

<a id="python-288ad5b709ceb7"></a> `FlashAttentionBackwardSm90.mma_one_m_block`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.dQFullWG0) + warp_group_idx`，number_of_threads `self.num_threads_per_warp_group + cute.arch.WARP_SIZE`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1597)

<a id="python-f30c06bb1be269"></a> `FlashAttentionBackwardSm90.mma_one_m_block`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.dQFullWG0) + warp_group_idx`，number_of_threads `self.num_threads_per_warp_group + cute.arch.WARP_SIZE`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1578)

<a id="python-63b75c7ea55421"></a> `FlashAttentionForwardBase._setup_attributes`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L243)

<a id="python-c3b93d126b3581"></a> `FlashAttentionForwardBase._setup_attributes`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L250)

<a id="python-15ce94e0e97ebe"></a> `FlashAttentionForwardBase.epilogue`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierFwd.Epilogue)`，number_of_threads `self.num_epilogue_threads + cute.arch.WARP_SIZE`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L394)

[返回Python 调用 专题](layout-and-pipelines.md#stages) · [GPU Wiki 目录](../../README.md)
