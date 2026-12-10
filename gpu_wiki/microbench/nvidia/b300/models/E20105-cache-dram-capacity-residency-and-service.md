# E20105 缓存与 DRAM 服务模型

模型将常量缓存命中时延登记为 105.17 cycles，将 DRAM 在途容量字段列为 256 requests。二者分属不同存储层和量纲。模拟缓存驻留、服务或容量时匹配相应层级及读写请求。

**容量、驻留、服务及分区字段如何依层级和载入/存储选择？**

<a id="memory-constant-cache"></a>

## memory.constant.cache

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 | 字段性质 |
| --- | --- | --- |
| memory.constant_cache.root | capacity_bytes = 65536 | 发布模型值，来源按字段登记 |
| memory.constant_cache.root | enabled = 1 | configuration/classification |
| memory.constant_cache.root | hit_latency_cycles = 105.17 cycles | 发布模型值，来源按字段登记 |
| memory.constant_cache.root | line_bytes = 64 | 发布模型值，来源按字段登记 |
| memory.constant_cache.root | miss_latency_cycles = 502.78 cycles | 发布模型值，来源按字段登记 |
| memory.constant_cache.root | same_line_latency_cycles = 37.0 cycles | 发布模型值，来源按字段登记 |
| memory.constant_cache.root | bank0_access_cycles = 30.0 cycles | 发布模型值，来源按字段登记 |
| memory.constant_cache.root | uniform_first_touch_cycles = 69.05 cycles | 发布模型值，来源按字段登记 |
| memory.constant_cache.root | uniform_reread_cycles = 19.0 cycles | 发布模型值，来源按字段登记 |
| memory.constant_cache.root | uniform_fill_interval_cycles = 20.9 cycles | 发布模型值，来源按字段登记 |
| memory.constant_cache.root | vector_first_touch_cycles = 100.1 cycles | 发布模型值，来源按字段登记 |
| memory.constant_cache.root | vector_reread_cycles = 27.5 cycles | 发布模型值，来源按字段登记 |
| memory.constant_cache.root | vector_fill_interval_cycles = 20.3 cycles | 发布模型值，来源按字段登记 |
| memory.constant_cache.root | block_bytes = 256 | 发布模型值，来源按字段登记 |
| memory.constant_cache.root | block_fetch_cycles = 594.6 cycles | 发布模型值，来源按字段登记 |

<a id="memory-dram-capacity"></a>

## memory.dram.capacity

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| memory.dram.capacity.root | sm | dram.outstanding_requests = 256 | 发布模型值，来源按字段登记 |

<a id="memory-dram-service"></a>

## memory.dram.service

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| memory.dram.service.root | sm | dram.issue_interval_cycles = 0 cycles | placeholder |
| memory.dram.service.root | sm | dram.latency_cycles = 616 cycles | 发布模型值，来源按字段登记 |
| memory.dram.service.root | sm | dram.sector_bytes_per_cycle = 115.55004542752752 | 发布模型值，来源按字段登记 |
| memory.dram.service.root | sm · shared_utilization=0 | dram.loaded_latency_extra_cycles = 0.0 cycles | 发布模型值，来源按字段登记 |
| memory.dram.service.root | sm · shared_utilization=101 | dram.loaded_latency_extra_cycles = 39.9 cycles | 发布模型值，来源按字段登记 |
| memory.dram.service.root | sm · shared_utilization=127 | dram.loaded_latency_extra_cycles = 44.7 cycles | 发布模型值，来源按字段登记 |
| memory.dram.service.root | sm · shared_utilization=197 | dram.loaded_latency_extra_cycles = 50.1 cycles | 发布模型值，来源按字段登记 |
| memory.dram.service.root | sm · shared_utilization=226 | dram.loaded_latency_extra_cycles = 46.5 cycles | 发布模型值，来源按字段登记 |
| memory.dram.service.root | sm · shared_utilization=385 | dram.loaded_latency_extra_cycles = 46.6 cycles | 发布模型值，来源按字段登记 |
| memory.dram.service.root | sm · shared_utilization=439 | dram.loaded_latency_extra_cycles = 46.7 cycles | 发布模型值，来源按字段登记 |
| memory.dram.service.root | sm · shared_utilization=558 | dram.loaded_latency_extra_cycles = 64.5 cycles | 发布模型值，来源按字段登记 |
| memory.dram.service.root | sm · shared_utilization=698 | dram.loaded_latency_extra_cycles = 118.7 cycles | 发布模型值，来源按字段登记 |
| memory.dram.service.root | sm · shared_utilization=767 | dram.loaded_latency_extra_cycles = 138.8 cycles | 发布模型值，来源按字段登记 |

<a id="memory-dram-partition"></a>

## memory.dram.partition

守卫和坐标：device。 字段证据：published model coordinate，attribution by field only。

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 |
| --- | --- |
| memory.dram_partition.root | far_latency_extra_cycles = 395 cycles |
| memory.dram_partition.root | far_side_gpc_mask = 228 |
| memory.dram_partition.root | home_page_bytes = 4096 |

<a id="memory-global-atomic"></a>

## memory.global.atomic

守卫和坐标：gpu。

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 | 字段性质 |
| --- | --- | --- |
| memory.global_atomic.root | dependent_round_trip_ns = 247.055 | 发布模型值，来源按字段登记 |
| memory.global_atomic.root | release_to_acquire_ns = 351.9225166876065 | 发布模型值，来源按字段登记 |
| memory.global_atomic.root | same_address_service_ns = 0.019927454103336805 | 发布模型值，来源按字段登记 |

<a id="memory-l1-capacity"></a>

## memory.l1.capacity

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| memory.l1.capacity.root | sm | l1.outstanding_requests = 256 | 发布模型值，来源按字段登记 |

<a id="memory-l1-residency"></a>

## memory.l1.residency

守卫和坐标：sm。 字段证据：published model coordinate，attribution by field only · l1_residency.b300.r2。

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 |
| --- | --- |
| memory.l1.residency.root | l1.data_array_bytes = 253952 |
| memory.l1.residency.root | l1.reserved_bytes = 0 |
| memory.l1.residency.root | l1.shared_configuration_0_bytes = 0 |
| memory.l1.residency.root | l1.shared_configuration_1_bytes = 8192 |
| memory.l1.residency.root | l1.shared_configuration_2_bytes = 16384 |
| memory.l1.residency.root | l1.shared_configuration_3_bytes = 32768 |
| memory.l1.residency.root | l1.shared_configuration_4_bytes = 65536 |
| memory.l1.residency.root | l1.shared_configuration_5_bytes = 102400 |
| memory.l1.residency.root | l1.shared_configuration_6_bytes = 135168 |
| memory.l1.residency.root | l1.shared_configuration_7_bytes = 167936 |
| memory.l1.residency.root | l1.shared_configuration_8_bytes = 200704 |
| memory.l1.residency.root | l1.shared_configuration_9_bytes = 233472 |

<a id="memory-l1-service"></a>

## memory.l1.service

守卫和坐标：sm。

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 | 字段性质 |
| --- | --- | --- |
| memory.l1.service.root | l1.issue_interval_cycles = 0 cycles | 发布模型值，来源按字段登记 |
| memory.l1.service.root | l1.latency_cycles = 38.46875 cycles | 发布模型值，来源按字段登记 |
| memory.l1.service.root | l1.sector_bytes_per_cycle = 127.70614654937138 | 发布模型值，来源按字段登记 |
| memory.l1.service.root | l1.local_frame_interleaved = 1 | 发布模型值，来源按字段登记 |
| memory.l1.service.root | l1.local_hit_latency_cycles = 32.4 cycles | 发布模型值，来源按字段登记 |

<a id="memory-l2-capacity"></a>

## memory.l2.capacity

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| memory.l2.capacity.root | cluster | l2.outstanding_requests = 256 | 发布模型值，来源按字段登记 |

<a id="memory-l2-residency"></a>

## memory.l2.residency

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| memory.l2.residency.root | cluster | l2.resident_lines = 652550 | 发布模型值，来源按字段登记 |
| memory.l2.residency.root | cluster | l2.resident_lines_lower_bound = 0 | 发布模型值，来源按字段登记 |

<a id="memory-l2-service"></a>

## memory.l2.service

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| memory.l2.service.root | cluster | l2.issue_interval_cycles = 0 cycles | 发布模型值，来源按字段登记 |
| memory.l2.service.root | cluster | l2.latency_cycles = 320.726562 cycles | 发布模型值，来源按字段登记 |
| memory.l2.service.root | cluster | l2.sector_bytes_per_cycle = 124.5685775435907 | 发布模型值，来源按字段登记 |
| memory.l2.service.root | cluster · shared_utilization=0 | l2.loaded_latency_extra_cycles = 0.0 cycles | 发布模型值，来源按字段登记 |
| memory.l2.service.root | cluster · shared_utilization=89 | l2.loaded_latency_extra_cycles = 0.0 cycles | 发布模型值，来源按字段登记 |
| memory.l2.service.root | cluster · shared_utilization=105 | l2.loaded_latency_extra_cycles = 0.1 cycles | 发布模型值，来源按字段登记 |
| memory.l2.service.root | cluster · shared_utilization=177 | l2.loaded_latency_extra_cycles = 0.2 cycles | 发布模型值，来源按字段登记 |
| memory.l2.service.root | cluster · shared_utilization=209 | l2.loaded_latency_extra_cycles = 0.1 cycles | 发布模型值，来源按字段登记 |
| memory.l2.service.root | cluster · shared_utilization=352 | l2.loaded_latency_extra_cycles = 0.4 cycles | 发布模型值，来源按字段登记 |
| memory.l2.service.root | cluster · shared_utilization=413 | l2.loaded_latency_extra_cycles = 0.7 cycles | 发布模型值，来源按字段登记 |
| memory.l2.service.root | cluster · shared_utilization=525 | l2.loaded_latency_extra_cycles = 2.0 cycles | 发布模型值，来源按字段登记 |
| memory.l2.service.root | cluster · shared_utilization=689 | l2.loaded_latency_extra_cycles = 3.7 cycles | 发布模型值，来源按字段登记 |
| memory.l2.service.root | cluster · shared_utilization=780 | l2.loaded_latency_extra_cycles = 4.8 cycles | 发布模型值，来源按字段登记 |

<a id="memory-l2-merge"></a>

## memory.l2.merge

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 | 字段性质 |
| --- | --- | --- |
| memory.l2_merge.root | delivered_bytes_per_cycle = 14207.31 | 发布模型值，来源按字段登记 |
| memory.l2_merge.root | max_requests_per_read = 3 | 发布模型值，来源按字段登记 |
| memory.l2_merge.root | window_cycles = 145.21 cycles | 发布模型值，来源按字段登记 |
| memory.l2_merge.root | domain_sms = 2 | 发布模型值，来源按字段登记 |
| memory.l2_merge.root | domain_gpc = 2 | 发布模型值，来源按字段登记 |

<a id="memory-l2-partition"></a>

## memory.l2.partition

字段证据：published model coordinate，attribution by field only · blackwell.l2_partition.w4_nearfar。

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 |
| --- | --- |
| memory.l2_partition.root | far_hit_cycles = 97.0 cycles |
| memory.l2_partition.root | pool_count = 2 |
| memory.l2_partition.root | replicate_read_lines = 1 |

<a id="memory-load-port"></a>

## memory.load.port

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| memory.load_port.root | device | line_granular = 1 | 发布模型值，来源按字段登记 |
| memory.load_port.root | device | lane_order = 1 | 发布模型值，来源按字段登记 |

<a id="memory-shared-service"></a>

## memory.shared.service

守卫和坐标：gpu。

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 | 字段性质 |
| --- | --- | --- |
| memory.shared_service.root | dram_read_bytes_per_ns = 7324.44875 | 发布模型值，来源按字段登记 |
| memory.shared_service.root | dram_write_bytes_per_ns = 7047.8575 | 发布模型值，来源按字段登记 |
| memory.shared_service.root | l2_read_bytes_per_ns = 20130.9185 | 发布模型值，来源按字段登记 |
| memory.shared_service.root | l2_write_bytes_per_ns = 8038.439 | 发布模型值，来源按字段登记 |
| memory.shared_service.root | l2_read_gpc_bytes_per_ns = 2790 | 发布模型值，来源按字段登记 |

<a id="memory-store-dram-capacity"></a>

## memory.store.dram.capacity

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| memory.store_dram.capacity.root | sm | store_dram.outstanding_requests = 256 | 发布模型值，来源按字段登记 |

<a id="memory-store-dram-service"></a>

## memory.store.dram.service

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| memory.store_dram.service.root | sm | store_dram.sector_bytes_per_cycle = 32.42047658835117 | 发布模型值，来源按字段登记 |

<a id="memory-store-l2-capacity"></a>

## memory.store.l2.capacity

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| memory.store_l2.capacity.root | sm | store_l2.outstanding_requests = 59 | 发布模型值，来源按字段登记 |

<a id="memory-store-l2-service"></a>

## memory.store.l2.service

守卫和坐标：sm。

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 | 字段性质 |
| --- | --- | --- |
| memory.store_l2.service.root | store_l2.issue_interval_cycles = 2 cycles | 发布模型值，来源按字段登记 |
| memory.store_l2.service.root | store_l2.latency_cycles = 165.0 cycles | 发布模型值，来源按字段登记 |
| memory.store_l2.service.root | store_l2.orders_loads = 1 | 发布模型值，来源按字段登记 |
| memory.store_l2.service.root | store_l2.partial_granule_bytes = 4 | 发布模型值，来源按字段登记 |
| memory.store_l2.service.root | store_l2.partial_line_cycles = 0 cycles | 发布模型值，来源按字段登记 |
| memory.store_l2.service.root | store_l2.sector_bytes_per_cycle = 32.19085796936668 | 发布模型值，来源按字段登记 |
| memory.store_l2.service.root | store_l2.shared_store_shares_fill_port = 1 | 发布模型值，来源按字段登记 |
| memory.store_l2.service.root | store_l2.shares_fill_port = 1 | 发布模型值，来源按字段登记 |

<a id="field-status"></a>

## 字段等级与未测项

先找要核的模型字段，再看作者如何为它取证。 同一来源可以支撑多个模型字段，多个登记也可以共同支撑一条曲线。 这里只记录字段级联系，对应原始样本未发布时，各形状的值按该版模型配置解释。

| 模型分支与量 | 证据能支持的判断 |
| --- | --- |
| memory.global_atomic：release_to_acquire_ns | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.store_l2.service：store_l2.latency_cycles | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.l2_partition：far_hit_cycles, pool_count, replicate_read_lines | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.load_port：line_granular | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.constant_cache：block_bytes, block_fetch_cycles, uniform_fill_interval_cycles, vector_fill_interval_cycles | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.dram.service：dram.sector_bytes_per_cycle | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.global_atomic：dependent_round_trip_ns | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.load_port：lane_order | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.l2_merge：domain_gpc | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.l2_merge：domain_sms | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.l1.service：l1.local_frame_interleaved, l1.local_hit_latency_cycles | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.l2.service：l2.sector_bytes_per_cycle | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.store_l2.service：store_l2.sector_bytes_per_cycle | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.l2.residency：l2.resident_lines, l2.resident_lines_lower_bound | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.dram.capacity：dram.outstanding_requests，memory.l1.capacity：l1.outstanding_requests，memory.l2.capacity：l2.outstanding_requests | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.store_dram.capacity：store_dram.outstanding_requests | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.l2.service：l2.issue_interval_cycles | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.l2.service：l2.latency_cycles | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.dram.capacity：dram.outstanding_requests | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.l1.capacity：l1.outstanding_requests | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.l2.capacity：l2.outstanding_requests | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.dram.service：dram.latency_cycles，memory.dram_partition：far_latency_extra_cycles, far_side_gpc_mask, home_page_bytes | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.store_l2.capacity：store_l2.outstanding_requests，memory.store_l2.service：store_l2.issue_interval_cycles, store_l2.partial_granule_bytes, store_l2.partial_line_cycles | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.shared_service：l2_read_gpc_bytes_per_ns | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.store_l2.service：store_l2.shared_store_shares_fill_port | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| memory.constant_cache：bank0_access_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| memory.constant_cache：uniform_first_touch_cycles, uniform_reread_cycles, vector_first_touch_cycles, vector_reread_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| memory.constant_cache：capacity_bytes, enabled, hit_latency_cycles, line_bytes, miss_latency_cycles, same_line_latency_cycles | 作者以常量依赖链标定这些字段。指定展开数 U 后，SASS 计时窗应恰有 U 条寄存器索引的 `LDC R, c[0x3][R]`。原样本未随字段逐点给出。 |
| memory.l1.service：l1.issue_interval_cycles, l1.sector_bytes_per_cycle | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| memory.l2.service：l2.sector_bytes_per_cycle，memory.store_l2.service：store_l2.sector_bytes_per_cycle | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| memory.store_dram.service：store_dram.sector_bytes_per_cycle | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| memory.global_atomic：same_address_service_ns | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| memory.l1.residency：l1.data_array_bytes, l1.reserved_bytes, l1.shared_configuration_0_bytes, l1.shared_configuration_1_bytes, l1.shared_configuration_2_bytes, l1.shared_configuration_3_bytes, l1.shared_configuration_4_bytes, l1.shared_configuration_5_bytes, l1.shared_configuration_6_bytes, l1.shared_configuration_7_bytes, l1.shared_configuration_8_bytes, l1.shared_configuration_9_bytes | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| memory.l2_merge：max_requests_per_read, window_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 条件：runs 作者的运行产物,,,，image ncu 2026.1.1 |
| memory.l2_merge：delivered_bytes_per_cycle | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| memory.store_l2.service：store_l2.orders_loads | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| memory.shared_service：dram_read_bytes_per_ns, dram_write_bytes_per_ns, l2_read_bytes_per_ns, l2_write_bytes_per_ns | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| memory.l1.service：l1.sector_bytes_per_cycle | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| memory.l1.service：l1.issue_interval_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| memory.l1.service：l1.latency_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| memory.dram.service：dram.loaded_latency_extra_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| memory.l2.service：l2.loaded_latency_extra_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| memory.store_l2.service：store_l2.shares_fill_port | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| memory.dram.service：dram.issue_interval_cycles | 当前字段只填占位，使用模拟输出时须把这一分支单独标示。 |

证据能支持的判断：这些字段供模拟器决定路由、开关或模型回退，不能把结构值解释为设备测得的周期。

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [依赖、发射、差分与负对照](../measurement/E20050-dependency-chain-and-independent-issue-windows.md#dependency-and-issue)

存储模型字段与校准条件来自 CycleScope Blackwell 发布模型。Copyright (c) 2026 The CycleScope authors。[本地 MIT 许可全文](../../../../profile/nsight-compute/nvidia-sm103/2026.1.1.0/CycleScope-LICENSE.txt)
