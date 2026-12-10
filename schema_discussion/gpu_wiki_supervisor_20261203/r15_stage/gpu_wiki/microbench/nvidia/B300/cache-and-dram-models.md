# 缓存和 DRAM 模型

按所需操作选择字段。对应的表给原条件、单位、测量或模型身份及固定版本出典。 [返回主题](memory.md#model-memory-constant-cache) · [Wiki 入口](../../../README.md)

## CycleScope · memory.constant_cache · 模型参数

[memory.constant_cache.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.constant_cache.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-168bc501cc70"></a>memory.constant_cache.root | — | capacity_bytes = 65536 | published model coordinate; attribution by field only ·  · crossings.constant_cache.b300.r2 |
| <a id="v-72f95ed3dafe"></a>memory.constant_cache.root | — | enabled = 1 | configuration/classification ·  · crossings.constant_cache.b300.r2 |
| <a id="v-199f34d39e93"></a>memory.constant_cache.root | — | hit_latency_cycles = 105.17 cycles | published model coordinate; attribution by field only ·  · crossings.constant_cache.b300.r2 |
| <a id="v-221a8dfe011a"></a>memory.constant_cache.root | — | line_bytes = 64 | published model coordinate; attribution by field only ·  · crossings.constant_cache.b300.r2 |
| <a id="v-62cf970dc8df"></a>memory.constant_cache.root | — | miss_latency_cycles = 502.78 cycles | published model coordinate; attribution by field only ·  · crossings.constant_cache.b300.r2 |
| <a id="v-004e9e17ceea"></a>memory.constant_cache.root | — | same_line_latency_cycles = 37.0 cycles | published model coordinate; attribution by field only ·  · crossings.constant_cache.b300.r2 |
| <a id="v-b281e9ebb932"></a>memory.constant_cache.root | — | bank0_access_cycles = 30.0 cycles | published model coordinate; attribution by field only ·  · constant_launch.b300.r3 |
| <a id="v-45f5bba7bcaf"></a>memory.constant_cache.root | — | uniform_first_touch_cycles = 69.05 cycles | published model coordinate; attribution by field only ·  · constant_paths.b300.v1 |
| <a id="v-9858eb0a0107"></a>memory.constant_cache.root | — | uniform_reread_cycles = 19.0 cycles | published model coordinate; attribution by field only ·  · constant_paths.b300.v1 |
| <a id="v-4f0c00484ae9"></a>memory.constant_cache.root | — | uniform_fill_interval_cycles = 20.9 cycles | published model coordinate; attribution by field only ·  · constant_paths.b300.v1.experimental |
| <a id="v-f584e5fd1a9f"></a>memory.constant_cache.root | — | vector_first_touch_cycles = 100.1 cycles | published model coordinate; attribution by field only ·  · constant_paths.b300.v1 |
| <a id="v-c0adc26d06f9"></a>memory.constant_cache.root | — | vector_reread_cycles = 27.5 cycles | published model coordinate; attribution by field only ·  · constant_paths.b300.v1 |
| <a id="v-114b8f96b7b2"></a>memory.constant_cache.root | — | vector_fill_interval_cycles = 20.3 cycles | published model coordinate; attribution by field only ·  · constant_paths.b300.v1.experimental |
| <a id="v-9b5d1d50a9a2"></a>memory.constant_cache.root | — | block_bytes = 256 | published model coordinate; attribution by field only ·  · constant_paths.b300.v1.experimental |
| <a id="v-8626a7b222d8"></a>memory.constant_cache.root | — | block_fetch_cycles = 594.6 cycles | published model coordinate; attribution by field only ·  · constant_paths.b300.v1.experimental |

## CycleScope · memory.dram.capacity · 模型参数

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-7c63bf704253"></a>memory.dram.capacity.root | sm | dram.outstanding_requests = 256 | published model coordinate; attribution by field only · [memory.dram.capacity.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.dram.capacity.json) · memory_request.b300.r2.dram.outstanding_requests&#124;mechtree.w4.mem_outstanding |

## CycleScope · memory.dram.service · 模型参数

[memory.dram.service.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.dram.service.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-bca5b2ec3526"></a>memory.dram.service.root | sm | dram.issue_interval_cycles = 0 cycles | placeholder ·  · placeholder.p0.memory.structure |
| <a id="v-18a38454e739"></a>memory.dram.service.root | sm | dram.latency_cycles = 616 cycles | published model coordinate; attribution by field only ·  · row_gather.b300.r3 |
| <a id="v-6fa9b6cc2133"></a>memory.dram.service.root | sm | dram.sector_bytes_per_cycle = 115.55004542752752 | published model coordinate; attribution by field only ·  · mechtree.sm_dram_port.r1.read&#124;crossings.memory_port.b300.r3.experimental |
| <a id="v-39170024fc00"></a>memory.dram.service.root | sm · shared_utilization=0 | dram.loaded_latency_extra_cycles = 0.0 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b |
| <a id="v-da15e715e192"></a>memory.dram.service.root | sm · shared_utilization=101 | dram.loaded_latency_extra_cycles = 39.9 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b |
| <a id="v-64d0703ede0c"></a>memory.dram.service.root | sm · shared_utilization=127 | dram.loaded_latency_extra_cycles = 44.7 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b |
| <a id="v-055340504d99"></a>memory.dram.service.root | sm · shared_utilization=197 | dram.loaded_latency_extra_cycles = 50.1 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b |
| <a id="v-2031ae46cca8"></a>memory.dram.service.root | sm · shared_utilization=226 | dram.loaded_latency_extra_cycles = 46.5 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b |
| <a id="v-bbab88458de5"></a>memory.dram.service.root | sm · shared_utilization=385 | dram.loaded_latency_extra_cycles = 46.6 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b |
| <a id="v-1630a6c93f0e"></a>memory.dram.service.root | sm · shared_utilization=439 | dram.loaded_latency_extra_cycles = 46.7 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b |
| <a id="v-8bfaccefa06b"></a>memory.dram.service.root | sm · shared_utilization=558 | dram.loaded_latency_extra_cycles = 64.5 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b |
| <a id="v-39a62f7dd607"></a>memory.dram.service.root | sm · shared_utilization=698 | dram.loaded_latency_extra_cycles = 118.7 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b |
| <a id="v-7d477443ea78"></a>memory.dram.service.root | sm · shared_utilization=767 | dram.loaded_latency_extra_cycles = 138.8 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b |

## CycleScope · memory.dram_partition · 模型参数

[memory.dram_partition.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.dram_partition.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-9cf22e91f884"></a>memory.dram_partition.root | device | far_latency_extra_cycles = 395 cycles | published model coordinate; attribution by field only ·  · row_gather.b300.r3 |
| <a id="v-4cc1481c99f8"></a>memory.dram_partition.root | device | far_side_gpc_mask = 228 | published model coordinate; attribution by field only ·  · row_gather.b300.r3 |
| <a id="v-f322fb48975a"></a>memory.dram_partition.root | device | home_page_bytes = 4096 | published model coordinate; attribution by field only ·  · row_gather.b300.r3 |

## CycleScope · memory.global_atomic · 模型参数

[memory.global_atomic.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.global_atomic.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-8fc4fb6b3ecd"></a>memory.global_atomic.root | gpu | dependent_round_trip_ns = 247.055 | published model coordinate; attribution by field only ·  · fullgpu.mechtree.m3.global_atomic.rt |
| <a id="v-f33a4c449164"></a>memory.global_atomic.root | gpu | release_to_acquire_ns = 351.9225166876065 | published model coordinate; attribution by field only ·  · global_atomic.b300.r1.release_to_acquire_fence_corrected&#124;blackwell.derived.release_to_acquire_store_accept&#124;fullgpu.mechtree.m3.global_atomic.r2a |
| <a id="v-3744dcc3c73e"></a>memory.global_atomic.root | gpu | same_address_service_ns = 0.019927454103336805 | published model coordinate; attribution by field only ·  · fullgpu.mechtree.m3.global_atomic |

## CycleScope · memory.l1.capacity · 模型参数

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-7b6c08fbc84e"></a>memory.l1.capacity.root | sm | l1.outstanding_requests = 256 | published model coordinate; attribution by field only · [memory.l1.capacity.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.l1.capacity.json) · memory_request.b300.r2.l1.outstanding_requests&#124;mechtree.w4.mem_outstanding |

## CycleScope · memory.l1.residency · 模型参数

[memory.l1.residency.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.l1.residency.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-3b52999db0c1"></a>memory.l1.residency.root | sm | l1.data_array_bytes = 253952 | published model coordinate; attribution by field only ·  · l1_residency.b300.r2 |
| <a id="v-1d3c1ed76d95"></a>memory.l1.residency.root | sm | l1.reserved_bytes = 0 | published model coordinate; attribution by field only ·  · l1_residency.b300.r2 |
| <a id="v-915eb7cb8007"></a>memory.l1.residency.root | sm | l1.shared_configuration_0_bytes = 0 | published model coordinate; attribution by field only ·  · l1_residency.b300.r2 |
| <a id="v-7810ce787b99"></a>memory.l1.residency.root | sm | l1.shared_configuration_1_bytes = 8192 | published model coordinate; attribution by field only ·  · l1_residency.b300.r2 |
| <a id="v-0cee94aba6ec"></a>memory.l1.residency.root | sm | l1.shared_configuration_2_bytes = 16384 | published model coordinate; attribution by field only ·  · l1_residency.b300.r2 |
| <a id="v-7ae81a29c825"></a>memory.l1.residency.root | sm | l1.shared_configuration_3_bytes = 32768 | published model coordinate; attribution by field only ·  · l1_residency.b300.r2 |
| <a id="v-abb97986aae4"></a>memory.l1.residency.root | sm | l1.shared_configuration_4_bytes = 65536 | published model coordinate; attribution by field only ·  · l1_residency.b300.r2 |
| <a id="v-ae27e0b76f0c"></a>memory.l1.residency.root | sm | l1.shared_configuration_5_bytes = 102400 | published model coordinate; attribution by field only ·  · l1_residency.b300.r2 |
| <a id="v-d1709a51af82"></a>memory.l1.residency.root | sm | l1.shared_configuration_6_bytes = 135168 | published model coordinate; attribution by field only ·  · l1_residency.b300.r2 |
| <a id="v-e048725d34af"></a>memory.l1.residency.root | sm | l1.shared_configuration_7_bytes = 167936 | published model coordinate; attribution by field only ·  · l1_residency.b300.r2 |
| <a id="v-ff5d24a1c4fa"></a>memory.l1.residency.root | sm | l1.shared_configuration_8_bytes = 200704 | published model coordinate; attribution by field only ·  · l1_residency.b300.r2 |
| <a id="v-c9bbf848c507"></a>memory.l1.residency.root | sm | l1.shared_configuration_9_bytes = 233472 | published model coordinate; attribution by field only ·  · l1_residency.b300.r2 |

## CycleScope · memory.l1.service · 模型参数

[memory.l1.service.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.l1.service.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-5a4863a6b808"></a>memory.l1.service.root | sm | l1.issue_interval_cycles = 0 cycles | published model coordinate; attribution by field only ·  · mechtree.w9.memq.l1_issue_interval&#124;crossings.l1_bandwidth.b300.r2 |
| <a id="v-5656bada910b"></a>memory.l1.service.root | sm | l1.latency_cycles = 38.46875 cycles | published model coordinate; attribution by field only ·  · memlat.b300.r2 |
| <a id="v-a4fe2b22dcce"></a>memory.l1.service.root | sm | l1.sector_bytes_per_cycle = 127.70614654937138 | published model coordinate; attribution by field only ·  · mechtree.w3.memory.l1.sector_bytes_per_cycle&#124;crossings.l1_bandwidth.b300.r2 |
| <a id="v-91e4603651d8"></a>memory.l1.service.root | sm | l1.local_frame_interleaved = 1 | published model coordinate; attribution by field only ·  · load_after_copies.b300.v3 |
| <a id="v-de47d747de08"></a>memory.l1.service.root | sm | l1.local_hit_latency_cycles = 32.4 cycles | published model coordinate; attribution by field only ·  · load_after_copies.b300.v3 |

## CycleScope · memory.l2.capacity · 模型参数

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-1b3f33afd7d2"></a>memory.l2.capacity.root | cluster | l2.outstanding_requests = 256 | published model coordinate; attribution by field only · [memory.l2.capacity.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.l2.capacity.json) · memory_request.b300.r2.l2.outstanding_requests&#124;mechtree.w4.mem_outstanding |

## CycleScope · memory.l2.residency · 模型参数

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-316cdba9749b"></a>memory.l2.residency.root | cluster | l2.resident_lines = 652550 | published model coordinate; attribution by field only · [memory.l2.residency.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.l2.residency.json) · mechtree.w4.l2_residency |
| <a id="v-91a2f3d1f195"></a>memory.l2.residency.root | cluster | l2.resident_lines_lower_bound = 0 | published model coordinate; attribution by field only · [memory.l2.residency.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.l2.residency.json) · mechtree.w4.l2_residency |

## CycleScope · memory.l2.service · 模型参数

[memory.l2.service.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.l2.service.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-5d84873ec6ed"></a>memory.l2.service.root | cluster | l2.issue_interval_cycles = 0 cycles | published model coordinate; attribution by field only ·  · mechtree.w9.memq.l2_issue_interval |
| <a id="v-648a23ba9385"></a>memory.l2.service.root | cluster | l2.latency_cycles = 320.726562 cycles | published model coordinate; attribution by field only ·  · memlat.b300.r2.l2 |
| <a id="v-64b52acf64b7"></a>memory.l2.service.root | cluster | l2.sector_bytes_per_cycle = 124.5685775435907 | published model coordinate; attribution by field only ·  · mechtree.w3.memory.l2.sector_bytes_per_cycle&#124;crossings.memory_port.b300.r3 |
| <a id="v-c8ef8dec2c55"></a>memory.l2.service.root | cluster · shared_utilization=0 | l2.loaded_latency_extra_cycles = 0.0 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b.l2 |
| <a id="v-6ca3cadc6105"></a>memory.l2.service.root | cluster · shared_utilization=89 | l2.loaded_latency_extra_cycles = 0.0 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b.l2 |
| <a id="v-ad941fbef966"></a>memory.l2.service.root | cluster · shared_utilization=105 | l2.loaded_latency_extra_cycles = 0.1 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b.l2 |
| <a id="v-1b45313bcdd1"></a>memory.l2.service.root | cluster · shared_utilization=177 | l2.loaded_latency_extra_cycles = 0.2 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b.l2 |
| <a id="v-da1201c6e154"></a>memory.l2.service.root | cluster · shared_utilization=209 | l2.loaded_latency_extra_cycles = 0.1 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b.l2 |
| <a id="v-fe94c1cf5482"></a>memory.l2.service.root | cluster · shared_utilization=352 | l2.loaded_latency_extra_cycles = 0.4 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b.l2 |
| <a id="v-20cdf5625aff"></a>memory.l2.service.root | cluster · shared_utilization=413 | l2.loaded_latency_extra_cycles = 0.7 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b.l2 |
| <a id="v-840ace0ae110"></a>memory.l2.service.root | cluster · shared_utilization=525 | l2.loaded_latency_extra_cycles = 2.0 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b.l2 |
| <a id="v-bb620f2df462"></a>memory.l2.service.root | cluster · shared_utilization=689 | l2.loaded_latency_extra_cycles = 3.7 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b.l2 |
| <a id="v-d09777b8af86"></a>memory.l2.service.root | cluster · shared_utilization=780 | l2.loaded_latency_extra_cycles = 4.8 cycles | published model coordinate; attribution by field only ·  · memlat_loaded.b300.r1b.l2 |

## CycleScope · memory.l2_merge · 模型参数

[memory.l2_merge.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.l2_merge.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-19e499ee8dc1"></a>memory.l2_merge.root | — | delivered_bytes_per_cycle = 14207.31 | published model coordinate; attribution by field only ·  · l2_merge.b300.r4.delivered |
| <a id="v-3d6ca0318e44"></a>memory.l2_merge.root | — | max_requests_per_read = 3 | published model coordinate; attribution by field only ·  · l2_merge.b300.r2 |
| <a id="v-b0d08fbecd4f"></a>memory.l2_merge.root | — | window_cycles = 145.21 cycles | published model coordinate; attribution by field only ·  · l2_merge.b300.r2 |
| <a id="v-3c084a2ca6f9"></a>memory.l2_merge.root | — | domain_sms = 2 | published model coordinate; attribution by field only ·  · ldgsts_loaded.b300.shared_read_domain |
| <a id="v-05ad9f5f8a06"></a>memory.l2_merge.root | — | domain_gpc = 2 | published model coordinate; attribution by field only ·  · l2_merge.b300.read_domain |

## CycleScope · memory.l2_partition · 模型参数

[memory.l2_partition.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.l2_partition.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-998115e21493"></a>memory.l2_partition.root | — | far_hit_cycles = 97.0 cycles | published model coordinate; attribution by field only ·  · blackwell.l2_partition.w4_nearfar |
| <a id="v-c74839128dc0"></a>memory.l2_partition.root | — | pool_count = 2 | published model coordinate; attribution by field only ·  · blackwell.l2_partition.w4_nearfar |
| <a id="v-e76d2a9df70b"></a>memory.l2_partition.root | — | replicate_read_lines = 1 | published model coordinate; attribution by field only ·  · blackwell.l2_partition.w4_nearfar |

## CycleScope · memory.load_port · 模型参数

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-a7c0db8154a1"></a>memory.load_port.root | device | line_granular = 1 | published model coordinate; attribution by field only · [memory.load_port.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.load_port.json) · blackwell.load_port_lines.b300.r1 |
| <a id="v-688f523d8276"></a>memory.load_port.root | device | lane_order = 1 | published model coordinate; attribution by field only · [memory.load_port.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.load_port.json) · gather_hit.b300.r2 |

## CycleScope · memory.shared_service · 模型参数

[memory.shared_service.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.shared_service.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-98e0d204fd23"></a>memory.shared_service.root | gpu | dram_read_bytes_per_ns = 7324.44875 | published model coordinate; attribution by field only ·  · mechtree.m12.l2dram |
| <a id="v-84352ec515a7"></a>memory.shared_service.root | gpu | dram_write_bytes_per_ns = 7047.8575 | published model coordinate; attribution by field only ·  · mechtree.m12.l2dram |
| <a id="v-0c0d80409099"></a>memory.shared_service.root | gpu | l2_read_bytes_per_ns = 20130.9185 | published model coordinate; attribution by field only ·  · mechtree.m12.l2dram |
| <a id="v-441de351ccf1"></a>memory.shared_service.root | gpu | l2_write_bytes_per_ns = 8038.439 | published model coordinate; attribution by field only ·  · mechtree.m12.l2dram |
| <a id="v-d14cefdb0ddb"></a>memory.shared_service.root | gpu | l2_read_gpc_bytes_per_ns = 2790 | published model coordinate; attribution by field only ·  · tma_store_loaded.b300.gpc_scope |

## CycleScope · memory.store_dram.capacity · 模型参数

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-d4ee0af4bb9c"></a>memory.store_dram.capacity.root | sm | store_dram.outstanding_requests = 256 | published model coordinate; attribution by field only · [memory.store_dram.capacity.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.store_dram.capacity.json) · mechtree.w4.store_queue_capacity |

## CycleScope · memory.store_dram.service · 模型参数

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-aad366703cb4"></a>memory.store_dram.service.root | sm | store_dram.sector_bytes_per_cycle = 32.42047658835117 | published model coordinate; attribution by field only · [memory.store_dram.service.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.store_dram.service.json) · mechtree.sm_dram_port.r1.write&#124;crossings.store_dram_port.b300.r2 |

## CycleScope · memory.store_l2.capacity · 模型参数

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-de5150b70121"></a>memory.store_l2.capacity.root | sm | store_l2.outstanding_requests = 59 | published model coordinate; attribution by field only · [memory.store_l2.capacity.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.store_l2.capacity.json) · store_flood.b300.r1 |

## CycleScope · memory.store_l2.service · 模型参数

[memory.store_l2.service.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/memory.store_l2.service.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-c234b849ac76"></a>memory.store_l2.service.root | sm | store_l2.issue_interval_cycles = 2 cycles | published model coordinate; attribution by field only ·  · store_flood.b300.r1 |
| <a id="v-1b06b7466523"></a>memory.store_l2.service.root | sm | store_l2.latency_cycles = 165.0 cycles | published model coordinate; attribution by field only ·  · blackwell.derived.store_accept_near |
| <a id="v-4b21dba91b9a"></a>memory.store_l2.service.root | sm | store_l2.orders_loads = 1 | published model coordinate; attribution by field only ·  · load_after_stores.b300.r1 |
| <a id="v-c77cf4bbaeb2"></a>memory.store_l2.service.root | sm | store_l2.partial_granule_bytes = 4 | published model coordinate; attribution by field only ·  · store_flood.b300.r1 |
| <a id="v-48bc35110901"></a>memory.store_l2.service.root | sm | store_l2.partial_line_cycles = 0 cycles | published model coordinate; attribution by field only ·  · store_flood.b300.r1 |
| <a id="v-1353034764c2"></a>memory.store_l2.service.root | sm | store_l2.sector_bytes_per_cycle = 32.19085796936668 | published model coordinate; attribution by field only ·  · mechtree.w3.memory.store_l2.sector_bytes_per_cycle&#124;crossings.memory_port.b300.r3 |
| <a id="v-83607042bd4f"></a>memory.store_l2.service.root | sm | store_l2.shared_store_shares_fill_port = 1 | published model coordinate; attribution by field only ·  · tma_store_loaded.b300.r6.shared_store |
| <a id="v-0d5d87ffa395"></a>memory.store_l2.service.root | sm | store_l2.shares_fill_port = 1 | published model coordinate; attribution by field only ·  · tma_store_loaded.b300.r6 |
