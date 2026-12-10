# CycleScope 的模型字段如何追到作者依据

先找要核的模型字段，再看作者如何为它取证。同一来源可以支撑多个模型字段，多个登记也可以共同支撑一条曲线。这里只记录字段级联系；原样本仅有私有位置时，本版模型的具体坐标仍属于发布配置。 [返回主题](instructions.md#timing-windows) · [Wiki 入口](../../../README.md)

## 作者列为实验性

[固定版来源登记](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/sources.json)

| 实际使用这些来源的机制与量 | 证据能支持的判断 | 实见来源 ID |
| --- | --- | --- |
| <a id="v-6c2c508b8cc8"></a>storage.atomic.issue：cycles, enabled | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：samples 作者的运行产物,b}/atomic.jsonl; SASS gate checks.json 20/20 ok: exactly U atomics of the expected opcode in the window | atomic_issue.b300.r1 |
| <a id="v-1c33748d569d"></a>memory.global_atomic：release_to_acquire_ns | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | blackwell.derived.release_to_acquire_store_accept，fullgpu.mechtree.m3.global_atomic.r2a |
| <a id="v-b06b79c282bb"></a>memory.store_l2.service：store_l2.latency_cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | blackwell.derived.store_accept_near |
| <a id="v-a248ec07bc19"></a>memory.l2_partition：far_hit_cycles, pool_count, replicate_read_lines | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | blackwell.l2_partition.w4_nearfar |
| <a id="v-c0537771552b"></a>memory.load_port：line_granular | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | blackwell.load_port_lines.b300.r1 |
| <a id="v-7dbbc98ca7fe"></a>memory.constant_cache：block_bytes, block_fetch_cycles, uniform_fill_interval_cycles, vector_fill_interval_cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | constant_paths.b300.v1.experimental |
| <a id="v-37cca6b84bc3"></a>memory.dram.service：dram.sector_bytes_per_cycle | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | crossings.memory_port.b300.r3.experimental，mechtree.sm_dram_port.r1.read |
| <a id="v-6382a4086312"></a>storage.async.service_start：cycles；storage.tma.completion：cycles；synchronization.cluster.release：cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：leaf alignment P4 form pass | form.reexpressed.2026-11-05 |
| <a id="v-e175ba2a305c"></a>memory.global_atomic：dependent_round_trip_ns | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | fullgpu.mechtree.m3.global_atomic.rt |
| <a id="v-b2b7fbe581f7"></a>memory.load_port：lane_order | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | gather_hit.b300.r2 |
| <a id="v-5ed46eae42c9"></a>memory.global_atomic：release_to_acquire_ns | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：analysis 作者的运行产物; release form per saved SASS and sass_checks.json | global_atomic.b300.r1.release_to_acquire_fence_corrected |
| <a id="v-4f78e0ebed9d"></a>memory.l2_merge：domain_gpc | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | l2_merge.b300.read_domain |
| <a id="v-dbed2c5a5219"></a>memory.l2_merge：domain_sms | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | ldgsts_loaded.b300.shared_read_domain |
| <a id="v-3a890f7fe04e"></a>memory.l1.service：l1.local_frame_interleaved, l1.local_hit_latency_cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：run-a/run-b load_after_copies.jsonl; SASS gate + lane-uniform check passed; protocol 配套 protocol-v3.json + addenda；B300 ncu pass | load_after_copies.b300.v3 |
| <a id="v-a3f84bf9c966"></a>blackwell.tmem.alloc：cycles, enabled | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | mechtree.w1.tmem.alloc |
| <a id="v-e22d33fc7718"></a>storage.async.service_start：cycles, enabled | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | mechtree.w2.async.service_start.destination_count.2，mechtree.w4.tma.service_start |
| <a id="v-ae03e49cec0a"></a>storage.tma.completion：enabled | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | mechtree.w2.tma.completion.destination_count.1.shared |
| <a id="v-623cffd7e6fe"></a>storage.tma.completion：cycles, enabled | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | mechtree.w2.tma.completion.destination_count.2，mechtree.w4.tma.completion.shared |
| <a id="v-0b0582e45417"></a>memory.l2.service：l2.sector_bytes_per_cycle | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | mechtree.w3.memory.l2.sector_bytes_per_cycle |
| <a id="v-48f7df373588"></a>memory.store_l2.service：store_l2.sector_bytes_per_cycle | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | mechtree.w3.memory.store_l2.sector_bytes_per_cycle |
| <a id="v-724d28e15874"></a>memory.l2.residency：l2.resident_lines, l2.resident_lines_lower_bound | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | mechtree.w4.l2_residency |
| <a id="v-ad5f64398302"></a>memory.dram.capacity：dram.outstanding_requests；memory.l1.capacity：l1.outstanding_requests；memory.l2.capacity：l2.outstanding_requests | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | mechtree.w4.mem_outstanding |
| <a id="v-84c34730d9af"></a>memory.store_dram.capacity：store_dram.outstanding_requests | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | mechtree.w4.store_queue_capacity |
| <a id="v-423348a1e397"></a>memory.l2.service：l2.issue_interval_cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | mechtree.w9.memq.l2_issue_interval |
| <a id="v-5012403c3cfe"></a>memory.l2.service：l2.latency_cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | memlat.b300.r2.l2 |
| <a id="v-5f1e7e98556e"></a>memory.dram.capacity：dram.outstanding_requests | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：analysis 作者的运行产物 | memory_request.b300.r2.dram.outstanding_requests |
| <a id="v-d88b4f3f6c7c"></a>memory.l1.capacity：l1.outstanding_requests | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：probe 配套 memq.cu v2 dependent chase; analysis 作者的运行产物 | memory_request.b300.r2.l1.outstanding_requests |
| <a id="v-bb153b78be40"></a>memory.l2.capacity：l2.outstanding_requests | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：analysis 作者的运行产物 | memory_request.b300.r2.l2.outstanding_requests |
| <a id="v-a0b1a7f2fbe3"></a>memory.dram.service：dram.latency_cycles；memory.dram_partition：far_latency_extra_cycles, far_side_gpc_mask, home_page_bytes | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：cells/sweep.txt, tables 作者的运行产物,tsv}, tools 作者的运行产物 | row_gather.b300.r3 |
| <a id="v-184d2e197ca7"></a>storage.shared.acceptance_sm：cycles；storage.shared.issue：cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | shared.b300.r1.experimental |
| <a id="v-67cf822c52ae"></a>storage.shared.acceptance_smsp：cycles, enabled | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | shared.b300.store_wave.experimental |
| <a id="v-eae579fe8896"></a>memory.store_l2.capacity：store_l2.outstanding_requests；memory.store_l2.service：store_l2.issue_interval_cycles, store_l2.partial_granule_bytes, store_l2.partial_line_cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：5 kernels passed | store_flood.b300.r1 |
| <a id="v-9f138d89eb08"></a>storage.tma.completion：cold_extra_cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：samples: 作者的运行产物,b}/tma.jsonl, root-owned | tma_cold.b300.r1 |
| <a id="v-02a468292d62"></a>storage.tma.completion：cold_extra_cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | tma_cold.b300.r1.prior |
| <a id="v-ae5347db2e64"></a>storage.async.service_start：cycles；storage.tma.completion：cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：model 作者的运行产物 | tma_forms.b300.r5.experimental |
| <a id="v-baf2d2992746"></a>storage.async.service_start：cut_service_cycles；storage.tma.completion：cut_extra_cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：x = 32 unit of the v1 grid | tma_oob.b300.r1 |
| <a id="v-8309ca2b9943"></a>memory.shared_service：l2_read_gpc_bytes_per_ns | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | tma_store_loaded.b300.gpc_scope |
| <a id="v-6078b19336af"></a>memory.store_l2.service：store_l2.shared_store_shares_fill_port | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | tma_store_loaded.b300.r6.shared_store |

## 登记为实测依据

[固定版来源登记](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/sources.json)

| 实际使用这些来源的机制与量 | 证据能支持的判断 | 实见来源 ID |
| --- | --- | --- |
| <a id="v-196ed3147852"></a>storage.atomic.issue：cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：samples 作者的运行产物,b}/atomic.jsonl; SASS gate checks.json 32/32 ok | atomic_issue.b300.r2，atomic_issue.b300.r3，atomic_issue.b300.r5 |
| <a id="v-392fee7241ba"></a>storage.shared.issue：cycles, enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | blackwell.derived.shared_wavefront_affine |
| <a id="v-8bfa40488bfd"></a>memory.constant_cache：bank0_access_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：samples 作者的运行产物,3}/run-{a,b}/launches.log, SASS gates checks.json | constant_launch.b300.r3 |
| <a id="v-38f7ca673eb7"></a>memory.constant_cache：uniform_first_touch_cycles, uniform_reread_cycles, vector_first_touch_cycles, vector_reread_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | constant_paths.b300.v1 |
| <a id="v-ace28fdf9129"></a>memory.constant_cache：capacity_bytes, enabled, hit_latency_cycles, line_bytes, miss_latency_cycles, same_line_latency_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：samples 作者的运行产物,b}/ldc_chain.jsonl, SASS gate checks.json: exactly U register-indexed LDC R, c[0x3][R] in the window | crossings.constant_cache.b300.r2 |
| <a id="v-130a46bd0f2b"></a>storage.tma.descriptor_refetch：cycles, enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：samples 作者的运行产物,b}/tmap.jsonl, --launches 64 --reps 33; SASS gate checks.json | crossings.descriptor_refetch.b300.r2 |
| <a id="v-a103febe9fd4"></a>memory.l1.service：l1.issue_interval_cycles, l1.sector_bytes_per_cycle | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：samples 作者的运行产物,b}/{mem,memq}.jsonl; SASS gate checks.json mem 48 / memq 62 ok | crossings.l1_bandwidth.b300.r2 |
| <a id="v-0d0526b709c6"></a>memory.l2.service：l2.sector_bytes_per_cycle；memory.store_l2.service：store_l2.sector_bytes_per_cycle | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | crossings.memory_port.b300.r3 |
| <a id="v-501321ec44c1"></a>memory.store_dram.service：store_dram.sector_bytes_per_cycle | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：samples 作者的运行产物,b}/mem.jsonl, mem --cells smport | crossings.store_dram_port.b300.r2 |
| <a id="v-5de8c350551a"></a>memory.global_atomic：same_address_service_ns | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | fullgpu.mechtree.m3.global_atomic |
| <a id="v-b9104787e6cc"></a>memory.l1.residency：l1.data_array_bytes, l1.reserved_bytes, l1.shared_configuration_0_bytes, l1.shared_configuration_1_bytes, l1.shared_configuration_2_bytes, l1.shared_configuration_3_bytes, l1.shared_configuration_4_bytes, l1.shared_configuration_5_bytes, l1.shared_configuration_6_bytes, l1.shared_configuration_7_bytes, l1.shared_configuration_8_bytes, l1.shared_configuration_9_bytes | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：samples 作者的运行产物,b}/l1cap.jsonl; checks.json | l1_residency.b300.r2 |
| <a id="v-1d07e0069e8f"></a>memory.l2_merge：max_requests_per_read, window_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：runs 作者的运行产物,b}/{results.json,m6_summary.md,ncu/}; image ncu 2026.1.1 | l2_merge.b300.r2 |
| <a id="v-603778f35b87"></a>memory.l2_merge：delivered_bytes_per_cycle | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：runs 作者的运行产物,b}/ | l2_merge.b300.r4.delivered |
| <a id="v-0c7c3848ef73"></a>memory.store_l2.service：store_l2.orders_loads | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | load_after_stores.b300.r1 |
| <a id="v-3367715330e9"></a>storage.global.store_issue：cycles, enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：samples 作者的运行产物,b}/store_queue.jsonl; SASS gate checks.json 4/4 kernels ok | lsu_accept.b300.v5r1 |
| <a id="v-3592b2af4eb2"></a>memory.shared_service：dram_read_bytes_per_ns, dram_write_bytes_per_ns, l2_read_bytes_per_ns, l2_write_bytes_per_ns | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.m12.l2dram |
| <a id="v-40431eac79b5"></a>memory.store_dram.service：store_dram.sector_bytes_per_cycle | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.sm_dram_port.r1.write |
| <a id="v-aa6e319f62bd"></a>storage.tma.completion：enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.tma_bytes.completion.dc1，mechtree.tma_store.completion.utmaredg，mechtree.tma_store.completion.utmastg |
| <a id="v-98d32883f742"></a>storage.async.service_start：enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.tma_bytes.service.dc1 |
| <a id="v-0ce47ea4c9e4"></a>storage.tma.completion：cycles, enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.tma_store.completion.ublkcp |
| <a id="v-f16562960d4d"></a>blackwell.tmem.load：cycles, enabled, pipe_service_cycles；blackwell.tmem.store：cycles, enabled, pipe_service_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.tmem.16x32bx2 |
| <a id="v-241350156fb3"></a>blackwell.tmem.load：cycles, enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.w1.tmem.load.tmem_shape.16dp256bit.tmem_repeat.x1，mechtree.w1.tmem.load.tmem_shape.16dp256bit.tmem_repeat.x16，mechtree.w1.tmem.load.tmem_shape.16dp256bit.tmem_repeat.x2，mechtree.w1.tmem.load.tmem_shape.16dp256bit.tmem_repeat.x4，mechtree.w1.tmem.load.tmem_shape.16dp256bit.tmem_repeat.x8，mechtree.w1.tmem.load.tmem_shape.x1，mechtree.w1.tmem.load.tmem_shape.x128，mechtree.w1.tmem.load.tmem_shape.x16，mechtree.w1.tmem.load.tmem_shape.x2，mechtree.w1.tmem.load.tmem_shape.x32，mechtree.w1.tmem.load.tmem_shape.x4，mechtree.w1.tmem.load.tmem_shape.x64，mechtree.w1.tmem.load.tmem_shape.x8 |
| <a id="v-4ad182b61fa1"></a>blackwell.tmem.store：cycles, enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.w1.tmem.store.tmem_shape.16dp256bit，mechtree.w1.tmem.store.tmem_shape.x1，mechtree.w1.tmem.store.tmem_shape.x16，mechtree.w1.tmem.store.tmem_shape.x2，mechtree.w1.tmem.store.tmem_shape.x32，mechtree.w1.tmem.store.tmem_shape.x4，mechtree.w1.tmem.store.tmem_shape.x64，mechtree.w1.tmem.store.tmem_shape.x8，mechtree.w8.tmem2.st_w |
| <a id="v-21f9a5eac492"></a>blackwell.tmem.load_stat：cycles, enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.w2.tmem.load_stat |
| <a id="v-d98ff1590cc9"></a>memory.l1.service：l1.sector_bytes_per_cycle | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.w3.memory.l1.sector_bytes_per_cycle |
| <a id="v-a5f60ba66d32"></a>blackwell.tmem.load：pipe_service_cycles；blackwell.tmem.store：pipe_service_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.w5.tmem_ii |
| <a id="v-ec093eb568af"></a>blackwell.tmem.columns_live：columns_live | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.w6.tmem.live_column_budget |
| <a id="v-a565147cd15e"></a>blackwell.tmem.load：pipe_service_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.w8.tmem2.ld_thru |
| <a id="v-bab53344458e"></a>memory.l1.service：l1.issue_interval_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.w9.memq.l1_issue_interval |
| <a id="v-434cd61f7468"></a>memory.l1.service：l1.latency_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | memlat.b300.r2 |
| <a id="v-6691d77eae49"></a>memory.dram.service：dram.loaded_latency_extra_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | memlat_loaded.b300.r1b |
| <a id="v-8171409ff906"></a>memory.l2.service：l2.loaded_latency_extra_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | memlat_loaded.b300.r1b.l2 |
| <a id="v-0f57927c405a"></a>storage.shared.acceptance_sm：enabled；storage.shared.issue：enabled；storage.shared.visibility：enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：samples 作者的运行产物,b}/smem.jsonl; checks shared-model/b300-r1/checks.json | shared.b300.r1 |
| <a id="v-21ed69134d84"></a>storage.shared.acceptance_sm：cycles；storage.shared.issue：cycles；storage.shared.visibility：cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | shared.b300.r2 |
| <a id="v-f3a9652a516b"></a>storage.shared.acceptance_smsp：cycles, enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | shared.b300.store_wave |
| <a id="v-3c35f5103739"></a>storage.global.store_issue：cycles, enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：5 kernels passed | store_scatter.b300.r1 |
| <a id="v-e7bb3e62680b"></a>storage.async.service_start：cycles；storage.tma.completion：cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | tma_forms.b300.r2 |
| <a id="v-433b46dc8ca1"></a>storage.async.service_start：cycles, enabled；storage.ldgsts.completion：cycles, enabled；storage.tma.completion：cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | tma_forms.b300.r3 |
| <a id="v-3a0896ab364e"></a>storage.async.service_start：cycles, enabled；storage.tma.completion：cycles, enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：model 作者的运行产物 | tma_forms.b300.r5 |
| <a id="v-7f85ee49ff2b"></a>memory.store_l2.service：store_l2.shares_fill_port | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | tma_store_loaded.b300.r6 |
| <a id="v-9cd41371435b"></a>storage.tma.reduce：enabled, sector_cost_ratio | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | tma_store_loaded.b300.store_dest |
| <a id="v-57ff75b21899"></a>blackwell.tmem.load：cycles, enabled, pipe_service_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：runs run-{a,b}/tmem_ldst_x64.jsonl; SASS 作者的运行产物 | tmem.b300.r2.x64 |
| <a id="v-af34519ed4c1"></a>blackwell.tmem.copy：cycles, enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | tmem_pipeline.b300.r5.cg1，tmem_pipeline.b300.r5.cg2 |
| <a id="v-1f0038119af6"></a>instruction.warp_queue：enabled, has_chain_turn, is_global_entry, queue_depth_count, release_interval_cycles, result_after_release_cycles, sm_depth_count, sm_start_interval_cycles, start_interval_ratio, start_latency_cycles；storage.global.store_issue：enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：readings: 配套 protocol.json and protocol-v2.json addenda | queue_basic.b300.v1 |
| <a id="v-c358929009ad"></a>blackwell.tmem.columns_live：empty_fence_cycles, sttm_read_barrier_lead_cycles, tcgen05_l1_depth, tcgen05_l1_drain_commit_cycles, tcgen05_l1_drain_copy_cycles, tcgen05_l1_drain_mma_cycles, tcgen05_l2_depth；blackwell.tmem.load：pipe_service_cycles；instruction.service：issue_interval_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：57/57 cells, capture/reference-a/reference-b/replay; protocol 配套 protocol.json addendum 3 and 配套 protocol-timing-v1.json | tmem_basic.b300.v1 |
| <a id="v-580ebb8749ff"></a>blackwell.tmem.columns_live：tcgen05_mma_l2_release_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：20/20 cells, capture/reference-a/reference-b/replay; protocol 配套 protocol.json addendum 2 and 配套 protocol-timing-v2.json | tmem_2cta.b300.v1 |
| <a id="v-dce62a55c845"></a>blackwell.tmem.columns_live：tcgen05_l1_drain_block_scaled_pair_cycles, tcgen05_l1_drain_commit_pair_cycles, tcgen05_l1_drain_mma_pair_cycles, tcgen05_l1_latency_copy_cycles, tcgen05_l1_latency_cycles, tcgen05_pair_queue_depth, tcgen05_pair_release_copy_cycles, tcgen05_pair_release_mma_cycles, tcgen05_pair_release_mma_operand_read_ratio, tcgen05_pair_staging_depth | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：24/24 cells, capture/reference-a/reference-b/replay; protocol 配套 protocol.json addenda 1-3 and 配套 protocol-timing-v1.json | tcgen05_queue.b300.v1 |
| <a id="v-cbe231e309b1"></a>storage.ldgsts.completion：cycles；storage.tma.completion：cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | tma_basic.b300.s5.v1 |
| <a id="v-e1c4a8d674ad"></a>instruction.service：completion_latency_cycles, issue_interval_cycles, result_latency_cycles；storage.shared.fence：cycles, enabled, service_interval_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | membar_fence_drain.b300.v1 |

## 占位值

| 实际使用这些来源的机制与量 | 证据能支持的判断 | 实见来源 ID | 出处 |
| --- | --- | --- | --- |
| <a id="v-8c89fac6fd69"></a>memory.dram.service：dram.issue_interval_cycles | 当前字段只填占位，使用模拟输出时须把这一分支单独标示。 | placeholder.p0.memory.structure | [固定版来源登记](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/sources.json) |

## 模型结构约定

[固定版来源登记](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/sources.json)

| 实际使用这些来源的机制与量 | 证据能支持的判断 | 实见来源 ID |
| --- | --- | --- |
| <a id="v-e79af0d35e61"></a>storage.shared.acceptance_sm：cycles, enabled；storage.shared.acceptance_smsp：cycles, enabled；storage.shared.issue：cycles, enabled；storage.shared.visibility：cycles, enabled | 这些字段供模拟器决定路由、开关或模型回退；不能把结构值解释为设备测得的周期。 | structural.generic_shared_alias |
| <a id="v-ff197033d94d"></a>storage.async.service_start：cycles, enabled | 这些字段供模拟器决定路由、开关或模型回退；不能把结构值解释为设备测得的周期。 | structural.v10.ldgsts_service_start |
| <a id="v-07ffd25822a0"></a>storage.shared.acceptance_sm：cycles, enabled；storage.shared.visibility：cycles, enabled | 这些字段供模拟器决定路由、开关或模型回退；不能把结构值解释为设备测得的周期。 | structural.v10.lds_sts_cta_window |
