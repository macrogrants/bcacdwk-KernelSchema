# 片上资源模型

按所需操作选择字段。对应的表给原条件、单位、测量或模型身份及固定版本出典。 [返回主题](instructions.md#model-instruction-fetch) · [Wiki 入口](../../../README.md)

## CycleScope · instruction.fetch · 模型参数

[instruction.fetch.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/instruction.fetch.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-1297f0c8017b"></a>instruction.fetch.root | — | enabled = 1 | structural convention ·  · mechtree.ifetch.enabled |
| <a id="v-07b331c72e76"></a>instruction.fetch.root | — | line_bytes = 128 | structural convention ·  · mechtree.ifetch.structural |
| <a id="v-533510cadf98"></a>instruction.fetch.root | — | prefetch_depth_lines = 4 | structural convention ·  · ifetch.prefetch_depth.engine_default |
| <a id="v-b87b5e47aa0a"></a>instruction.fetch.root | — | capacity_l0_bytes = 32768 | published model coordinate; attribution by field only ·  · ifetch.b300.v3 |
| <a id="v-24584b31bfef"></a>instruction.fetch.root | — | capacity_l1_bytes = 114688 | published model coordinate; attribution by field only ·  · ifetch.b300.r1.experimental |
| <a id="v-812c4fe1df22"></a>instruction.fetch.root | — | stream_l1_cycles_per_line = 18.384151785714284 | published model coordinate; attribution by field only ·  · ifetch.b300.r3.v2 |
| <a id="v-5edfa758a17b"></a>instruction.fetch.root | — | stream_l2_cycles_per_line = 49.248088968211206 | published model coordinate; attribution by field only ·  · ifetch.b300.r3.v2 |
| <a id="v-eff86a833ea5"></a>instruction.fetch.root | — | stream_cold_cycles_per_line = 142.57037421094384 | published model coordinate; attribution by field only ·  · ifetch.b300.r3.v2 |
| <a id="v-7dc70b030233"></a>instruction.fetch.root | — | launch_prefetch_bytes = 65536 | published model coordinate; attribution by field only ·  · ifetch.b300.r1&#124;ifetch.b300.r3 |
| <a id="v-423f0abf2f7d"></a>instruction.fetch.root | — | sharing = 0 | configuration/classification ·  · ifetch.b300.r1&#124;ifetch.b300.r3 |
| <a id="v-7b80322d5468"></a>instruction.fetch.root | — | fetch_parallelism = 8 | published model coordinate; attribution by field only ·  · mechtree.ifetch.r3 |
| <a id="v-1ed5b6531718"></a>instruction.fetch.root | — | l0_ways = 4 | published model coordinate; attribution by field only ·  · ifetch.b300.v3 |
| <a id="v-fcf08fe54e8e"></a>instruction.fetch.root | — | launch_first_line_cycles = 546.3 cycles | published model coordinate; attribution by field only ·  · kernel_boundary.b300.v1 |
| <a id="v-a8d3fdeb060b"></a>instruction.fetch.root | — | launch_stream_cycles_per_line = 3.75 | published model coordinate; attribution by field only ·  · ifetch_gpc.b300.v1 |
| <a id="v-fadebba5d78a"></a>instruction.fetch.root | — | gcc_cycles_per_line = 1.0 | published model coordinate; attribution by field only ·  · ifetch_gpc.b300.v1 |

## CycleScope · register_file.operand_read · 模型参数

[register_file.operand_read.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/register_file.operand_read.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-3db8318950d5"></a>register_file.operand_read.root | smsp | collector = 5 | configuration/classification ·  · read_stage_queue.b300.v2 |
| <a id="v-0b52cda91046"></a>register_file.operand_read.root | smsp | enabled = 1 | configuration/classification ·  · operand_basic.b300.v1 |
| <a id="v-fdcb583ea41c"></a>register_file.operand_read.root | smsp | queue_entries = 6 | published model coordinate; attribution by field only ·  · operand_basic.b300.v1 |
| <a id="v-a07b2fb1ecbf"></a>register_file.operand_read.root | smsp | read_latency_cycles = 5 cycles | published model coordinate; attribution by field only ·  · operand_basic.b300.v1 |
| <a id="v-241309f5a1f9"></a>register_file.operand_read.root | smsp | reads_per_cycle = 1 | published model coordinate; attribution by field only ·  · operand_basic.b300.v1 |

## CycleScope · blackwell.tmem.alloc · 模型参数

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-99c8bb040e7d"></a>root | cta | cycles = 114.0 cycles | published model coordinate; attribution by field only · [blackwell.tmem.alloc.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/mechanisms/blackwell.tmem.alloc.json) · mechtree.w1.tmem.alloc |
| <a id="v-7e53700d2bed"></a>root | cta | enabled = 1 | configuration/classification · [blackwell.tmem.alloc.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/mechanisms/blackwell.tmem.alloc.json) · mechtree.w1.tmem.alloc |

## CycleScope · blackwell.tmem.columns_live · 模型参数

[blackwell.tmem.columns_live.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/mechanisms/blackwell.tmem.columns_live.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-cf4b96fd9ea1"></a>root | sm | columns_live = 512 | published model coordinate; attribution by field only ·  · mechtree.w6.tmem.live_column_budget |
| <a id="v-897725111ffa"></a>root | sm | empty_fence_cycles = 11.0 cycles | published model coordinate; attribution by field only ·  · tmem_basic.b300.v1 |
| <a id="v-8aa7c7456a24"></a>root | sm | sttm_read_barrier_lead_cycles = 3.0 cycles | published model coordinate; attribution by field only ·  · tmem_basic.b300.v1 |
| <a id="v-213f05ddc136"></a>root | sm | tcgen05_l1_depth = 4 | published model coordinate; attribution by field only ·  · tmem_basic.b300.v1 |
| <a id="v-dc8923c55d94"></a>root | sm | tcgen05_l2_depth = 2 | published model coordinate; attribution by field only ·  · tmem_basic.b300.v1 |
| <a id="v-62fd8be19b8c"></a>root | sm | tcgen05_l1_latency_cycles = 13.0 cycles | published model coordinate; attribution by field only ·  · tcgen05_queue.b300.v1 |
| <a id="v-45fce1b94b3f"></a>root | sm | tcgen05_l1_drain_mma_cycles = 6.0 cycles | published model coordinate; attribution by field only ·  · tmem_basic.b300.v1 |
| <a id="v-594557f8ac4b"></a>root | sm | tcgen05_l1_drain_copy_cycles = 4.0 cycles | published model coordinate; attribution by field only ·  · tmem_basic.b300.v1 |
| <a id="v-289d98c18158"></a>root | sm | tcgen05_l1_drain_commit_cycles = 6.0 cycles | published model coordinate; attribution by field only ·  · tmem_basic.b300.v1 |
| <a id="v-ccc96539ca27"></a>root | sm | tcgen05_mma_l2_release_cycles = 36.0 cycles | published model coordinate; attribution by field only ·  · tmem_2cta.b300.v1 |
| <a id="v-837b6f05c255"></a>root | sm | tcgen05_l1_latency_copy_cycles = 11.0 cycles | published model coordinate; attribution by field only ·  · tcgen05_queue.b300.v1 |
| <a id="v-abf99fe979ac"></a>root | sm | tcgen05_l1_drain_mma_pair_cycles = 7.0 cycles | published model coordinate; attribution by field only ·  · tcgen05_queue.b300.v1 |
| <a id="v-ee45985e8974"></a>root | sm | tcgen05_l1_drain_block_scaled_pair_cycles = 8.0 cycles | published model coordinate; attribution by field only ·  · tcgen05_queue.b300.v1 |
| <a id="v-a951171a4566"></a>root | sm | tcgen05_l1_drain_commit_pair_cycles = 5.0 cycles | published model coordinate; attribution by field only ·  · tcgen05_queue.b300.v1 |
| <a id="v-9f078470031b"></a>root | sm | tcgen05_pair_queue_depth = 15 | published model coordinate; attribution by field only ·  · tcgen05_queue.b300.v1 |
| <a id="v-ab46a0a4116e"></a>root | sm | tcgen05_pair_staging_depth = 2 | published model coordinate; attribution by field only ·  · tcgen05_queue.b300.v1 |
| <a id="v-03a573ef04c0"></a>root | sm | tcgen05_pair_release_mma_cycles = 86.0 cycles | published model coordinate; attribution by field only ·  · tcgen05_queue.b300.v1 |
| <a id="v-caaad05238ae"></a>root | sm | tcgen05_pair_release_mma_operand_read_ratio = 0.75 | published model coordinate; attribution by field only ·  · tcgen05_queue.b300.v1 |
| <a id="v-03c3c9774bb2"></a>root | sm | tcgen05_pair_release_copy_cycles = 40.0 cycles | published model coordinate; attribution by field only ·  · tcgen05_queue.b300.v1 |

## CycleScope · blackwell.tmem.copy · 模型参数

[blackwell.tmem.copy.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/mechanisms/blackwell.tmem.copy.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-e20317c35c32"></a>root | cta_group=1 · tmem_shape=copy_default | cycles = 64.01543598790323 cycles | published model coordinate; attribution by field only ·  · tmem_pipeline.b300.r5.cg1 |
| <a id="v-7305820ad65b"></a>root | cta_group=1 · tmem_shape=4dp256bit | cycles = 4.33863289125504 cycles | published model coordinate; attribution by field only ·  · tmem_pipeline.b300.r5.cg1 |
| <a id="v-48225aa489ea"></a>root | cta_group=1 · tmem_shape=128dp128bit | cycles = 32.30434097782258 cycles | published model coordinate; attribution by field only ·  · tmem_pipeline.b300.r5.cg1 |
| <a id="v-466c9f7eed61"></a>root | cta_group=1 · tmem_shape=2x64dp128bit_lw02_lw13 | cycles = 16.225177067582326 cycles | published model coordinate; attribution by field only ·  · tmem_pipeline.b300.r5.cg1 |
| <a id="v-fc2c47923f6f"></a>root | cta_group=1 · tmem_shape=4x32dp128bit | cycles = 8.372779309368337 cycles | published model coordinate; attribution by field only ·  · tmem_pipeline.b300.r5.cg1 |
| <a id="v-a951222249b3"></a>root | cta_group=1 | enabled = 1 | configuration/classification ·  · tmem_pipeline.b300.r5.cg1 |
| <a id="v-a711784e0e58"></a>root | cta_group=2 · tmem_shape=copy_default | cycles = 63.48742478893649 cycles | published model coordinate; attribution by field only ·  · tmem_pipeline.b300.r5.cg2 |
| <a id="v-29abad9f134f"></a>root | cta_group=2 · tmem_shape=4dp256bit | cycles = 4.41934827578965 cycles | published model coordinate; attribution by field only ·  · tmem_pipeline.b300.r5.cg2 |
| <a id="v-95e47a2a0069"></a>root | cta_group=2 · tmem_shape=128dp128bit | cycles = 31.71375430527554 cycles | published model coordinate; attribution by field only ·  · tmem_pipeline.b300.r5.cg2 |
| <a id="v-8a8246807ea9"></a>root | cta_group=2 · tmem_shape=2x64dp128bit_lw02_lw13 | cycles = 16.069841282342068 cycles | published model coordinate; attribution by field only ·  · tmem_pipeline.b300.r5.cg2 |
| <a id="v-1f4c62b07839"></a>root | cta_group=2 · tmem_shape=4x32dp128bit | cycles = 8.259262074116027 cycles | published model coordinate; attribution by field only ·  · tmem_pipeline.b300.r5.cg2 |
| <a id="v-ccf5ec66a717"></a>root | cta_group=2 | enabled = 1 | configuration/classification ·  · tmem_pipeline.b300.r5.cg2 |

## CycleScope · blackwell.tmem.load · 模型参数

[blackwell.tmem.load.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/mechanisms/blackwell.tmem.load.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-11746b0b51f2"></a>root | tmem_shape=x1 | cycles = 11.440653873489694 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.load.tmem_shape.x1 |
| <a id="v-64b649431695"></a>root | tmem_shape=x1 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.load.tmem_shape.x1 |
| <a id="v-eb32e3ecf6c2"></a>root | tmem_shape=x1 | pipe_service_cycles = 1.9043478260869566 cycles | published model coordinate; attribution by field only ·  · mechtree.w5.tmem_ii |
| <a id="v-6896e46ee88a"></a>root | tmem_shape=x2 | cycles = 11.578535891968729 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.load.tmem_shape.x2 |
| <a id="v-3c07c2616c24"></a>root | tmem_shape=x2 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.load.tmem_shape.x2 |
| <a id="v-a793cf062618"></a>root | tmem_shape=x2 | pipe_service_cycles = 1.9043478260869566 cycles | published model coordinate; attribution by field only ·  · mechtree.w5.tmem_ii |
| <a id="v-322973f3ece5"></a>root | tmem_shape=x4 | cycles = 12.45273631840796 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.load.tmem_shape.x4 |
| <a id="v-881e18135e6d"></a>root | tmem_shape=x4 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.load.tmem_shape.x4 |
| <a id="v-e27c357c01ed"></a>root | tmem_shape=x4 | pipe_service_cycles = 2.4434782608695653 cycles | published model coordinate; attribution by field only ·  · mechtree.w5.tmem_ii |
| <a id="v-6563677b6783"></a>root | tmem_shape=x8 | cycles = 14.377398720682303 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.load.tmem_shape.x8 |
| <a id="v-90243ea1db55"></a>root | tmem_shape=x8 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.load.tmem_shape.x8 |
| <a id="v-148247c176b9"></a>root | tmem_shape=x8 | pipe_service_cycles = 4.443478260869565 cycles | published model coordinate; attribution by field only ·  · mechtree.w5.tmem_ii |
| <a id="v-69bd4ca88dee"></a>root | tmem_shape=x16 | cycles = 18.250888415067518 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.load.tmem_shape.x16 |
| <a id="v-6b215b65eaf1"></a>root | tmem_shape=x16 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.load.tmem_shape.x16 |
| <a id="v-73c3df8e2743"></a>root | tmem_shape=x16 | pipe_service_cycles = 8.357142857142858 cycles | published model coordinate; attribution by field only ·  · mechtree.w5.tmem_ii |
| <a id="v-34798e8184c5"></a>root | tmem_shape=x32 | cycles = 26.994314143567873 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.load.tmem_shape.x32 |
| <a id="v-50c6e40ec0b3"></a>root | tmem_shape=x32 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.load.tmem_shape.x32 |
| <a id="v-84f058bf06ab"></a>root | tmem_shape=x32 | pipe_service_cycles = 16.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w5.tmem_ii |
| <a id="v-de28afe5957d"></a>root | tmem_shape=x64 | cycles = 43.72850035536603 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.load.tmem_shape.x64 |
| <a id="v-e612e0f5cf07"></a>root | tmem_shape=x64 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.load.tmem_shape.x64 |
| <a id="v-199f28f8653a"></a>root | tmem_shape=x64 | pipe_service_cycles = 32.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w8.tmem2.ld_thru |
| <a id="v-86c9f63b01ed"></a>root | tmem_shape=16dp256bit，tmem_repeat=x1 | cycles = 18.108742004264393 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.load.tmem_shape.16dp256bit.tmem_repeat.x1 |
| <a id="v-83e44bfae0d1"></a>root | tmem_shape=16dp256bit，tmem_repeat=x1 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.load.tmem_shape.16dp256bit.tmem_repeat.x1 |
| <a id="v-e444c69319ac"></a>root | tmem_shape=16dp256bit，tmem_repeat=x1 | pipe_service_cycles = 8.147826086956522 cycles | published model coordinate; attribution by field only ·  · mechtree.w5.tmem_ii |
| <a id="v-1824446c6817"></a>root | tmem_shape=16dp256bit，tmem_repeat=x2 | cycles = 26.033404406538736 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.load.tmem_shape.16dp256bit.tmem_repeat.x2 |
| <a id="v-d0e76dda96d2"></a>root | tmem_shape=16dp256bit，tmem_repeat=x2 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.load.tmem_shape.16dp256bit.tmem_repeat.x2 |
| <a id="v-24797543c0e3"></a>root | tmem_shape=16dp256bit，tmem_repeat=x2 | pipe_service_cycles = 16.14782608695652 cycles | published model coordinate; attribution by field only ·  · mechtree.w5.tmem_ii |
| <a id="v-fd435eee419b"></a>root | tmem_shape=16dp256bit，tmem_repeat=x4 | cycles = 42.033404406538736 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.load.tmem_shape.16dp256bit.tmem_repeat.x4 |
| <a id="v-e55ad99554a0"></a>root | tmem_shape=16dp256bit，tmem_repeat=x4 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.load.tmem_shape.16dp256bit.tmem_repeat.x4 |
| <a id="v-1d018927059f"></a>root | tmem_shape=16dp256bit，tmem_repeat=x4 | pipe_service_cycles = 32.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w5.tmem_ii |
| <a id="v-d87901356268"></a>root | tmem_shape=16dp256bit，tmem_repeat=x8 | cycles = 74.4051172707889 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.load.tmem_shape.16dp256bit.tmem_repeat.x8 |
| <a id="v-c3a42be98ee9"></a>root | tmem_shape=16dp256bit，tmem_repeat=x8 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.load.tmem_shape.16dp256bit.tmem_repeat.x8 |
| <a id="v-8ef057af1a76"></a>root | tmem_shape=16dp256bit，tmem_repeat=x8 | pipe_service_cycles = 64.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w5.tmem_ii |
| <a id="v-0edf526f2b51"></a>root | tmem_shape=16dp256bit，tmem_repeat=x16 | cycles = 139.17128642501777 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.load.tmem_shape.16dp256bit.tmem_repeat.x16 |
| <a id="v-e3697b8cd664"></a>root | tmem_shape=16dp256bit，tmem_repeat=x16 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.load.tmem_shape.16dp256bit.tmem_repeat.x16 |
| <a id="v-8861453da2ca"></a>root | tmem_shape=16dp256bit，tmem_repeat=x16 | pipe_service_cycles = 128.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w8.tmem2.ld_thru |
| <a id="v-3bf9c8584781"></a>root | tmem_shape=16dp32bit，tmem_repeat=x1 | cycles = 11.43695652173913 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-f5b8a029635a"></a>root | tmem_shape=16dp32bit，tmem_repeat=x1 | enabled = 1 | configuration/classification ·  · mechtree.tmem.16x32bx2 |
| <a id="v-c4635eb8ac58"></a>root | tmem_shape=16dp32bit，tmem_repeat=x1 | pipe_service_cycles = 1.2217391304347827 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-2dc3de7bcf7e"></a>root | tmem_shape=16dp32bit，tmem_repeat=x2 | cycles = 11.515217391304349 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-8f190c6a0189"></a>root | tmem_shape=16dp32bit，tmem_repeat=x2 | enabled = 1 | configuration/classification ·  · mechtree.tmem.16x32bx2 |
| <a id="v-eed67baf3762"></a>root | tmem_shape=16dp32bit，tmem_repeat=x2 | pipe_service_cycles = 1.2217391304347827 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-1e2607755f41"></a>root | tmem_shape=16dp32bit，tmem_repeat=x4 | cycles = 12.330434782608696 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-d9043a835f0b"></a>root | tmem_shape=16dp32bit，tmem_repeat=x4 | enabled = 1 | configuration/classification ·  · mechtree.tmem.16x32bx2 |
| <a id="v-6a6bdd096956"></a>root | tmem_shape=16dp32bit，tmem_repeat=x4 | pipe_service_cycles = 2.2217391304347824 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-38725762d7f9"></a>root | tmem_shape=16dp32bit，tmem_repeat=x8 | cycles = 14.123913043478261 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-a03cfb8791c5"></a>root | tmem_shape=16dp32bit，tmem_repeat=x8 | enabled = 1 | configuration/classification ·  · mechtree.tmem.16x32bx2 |
| <a id="v-4ab3fe34dbb5"></a>root | tmem_shape=16dp32bit，tmem_repeat=x8 | pipe_service_cycles = 4.3 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-fa59106a2ca4"></a>root | tmem_shape=16dp32bit，tmem_repeat=x16 | cycles = 18.284472049689438 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-2a7e7f290e3a"></a>root | tmem_shape=16dp32bit，tmem_repeat=x16 | enabled = 1 | configuration/classification ·  · mechtree.tmem.16x32bx2 |
| <a id="v-1c835a27df86"></a>root | tmem_shape=16dp32bit，tmem_repeat=x16 | pipe_service_cycles = 8.17857142857143 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-758b22b20ce5"></a>root | tmem_shape=16dp32bit，tmem_repeat=x32 | cycles = 27.002173913043478 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-24168243f110"></a>root | tmem_shape=16dp32bit，tmem_repeat=x32 | enabled = 1 | configuration/classification ·  · mechtree.tmem.16x32bx2 |
| <a id="v-d2b15044c450"></a>root | tmem_shape=16dp32bit，tmem_repeat=x32 | pipe_service_cycles = 16.0 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-4185a8032fb5"></a>root | tmem_shape=16dp32bit，tmem_repeat=x64 | cycles = 43.70652173913044 cycles | published model coordinate; attribution by field only ·  · tmem.b300.r2.x64 |
| <a id="v-8c9c1862ced5"></a>root | tmem_shape=16dp32bit，tmem_repeat=x64 | enabled = 1 | configuration/classification ·  · tmem.b300.r2.x64 |
| <a id="v-238e6998b375"></a>root | tmem_shape=16dp32bit，tmem_repeat=x64 | pipe_service_cycles = 32.25 cycles | published model coordinate; attribution by field only ·  · tmem.b300.r2.x64 |
| <a id="v-0647b0619232"></a>root | tmem_shape=x128 | cycles = 76.41435678749112 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.load.tmem_shape.x128 |
| <a id="v-ab239ad3080b"></a>root | tmem_shape=x128 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.load.tmem_shape.x128 |
| <a id="v-b8d44cb7292e"></a>root | tmem_shape=x128 | pipe_service_cycles = 64.0 cycles | published model coordinate; attribution by field only ·  · tmem_basic.b300.v1 |

## CycleScope · blackwell.tmem.load_stat · 模型参数

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-877157bb3a5d"></a>root | warp | cycles = 1.992892679459846 cycles | published model coordinate; attribution by field only · [blackwell.tmem.load_stat.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/mechanisms/blackwell.tmem.load_stat.json) · mechtree.w2.tmem.load_stat |
| <a id="v-ccb349f40552"></a>root | warp | enabled = 1 | configuration/classification · [blackwell.tmem.load_stat.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/mechanisms/blackwell.tmem.load_stat.json) · mechtree.w2.tmem.load_stat |

## CycleScope · blackwell.tmem.store · 模型参数

[blackwell.tmem.store.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/mechanisms/blackwell.tmem.store.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-efc7898cb405"></a>root | tmem_shape=x1 | cycles = 11.976086956521739 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.store.tmem_shape.x1 |
| <a id="v-97bb3a44bb37"></a>root | tmem_shape=x1 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.store.tmem_shape.x1 |
| <a id="v-8f0d423bbb2f"></a>root | tmem_shape=x1 | pipe_service_cycles = 0.9341397849462363 cycles | published model coordinate; attribution by field only ·  · mechtree.w5.tmem_ii |
| <a id="v-bf4ccff344fb"></a>root | tmem_shape=x2 | cycles = 12.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.store.tmem_shape.x2 |
| <a id="v-13db97368c5d"></a>root | tmem_shape=x2 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.store.tmem_shape.x2 |
| <a id="v-bd143a0d45bb"></a>root | tmem_shape=x2 | pipe_service_cycles = 0.9999999999999998 cycles | published model coordinate; attribution by field only ·  · mechtree.w5.tmem_ii |
| <a id="v-733c790fba3f"></a>root | tmem_shape=x4 | cycles = 13.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.store.tmem_shape.x4 |
| <a id="v-0cace58d3ab1"></a>root | tmem_shape=x4 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.store.tmem_shape.x4 |
| <a id="v-2e5747fa607a"></a>root | tmem_shape=x4 | pipe_service_cycles = 1.9999999999999996 cycles | published model coordinate; attribution by field only ·  · mechtree.w5.tmem_ii |
| <a id="v-abfbe048b16d"></a>root | tmem_shape=x8 | cycles = 15.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.store.tmem_shape.x8 |
| <a id="v-6b4bd05cf841"></a>root | tmem_shape=x8 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.store.tmem_shape.x8 |
| <a id="v-a6a937f22f29"></a>root | tmem_shape=x8 | pipe_service_cycles = 3.999999999999999 cycles | published model coordinate; attribution by field only ·  · mechtree.w5.tmem_ii |
| <a id="v-dfc8d75ac985"></a>root | tmem_shape=x16 | cycles = 19.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.store.tmem_shape.x16 |
| <a id="v-e1ae23396ba6"></a>root | tmem_shape=x16 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.store.tmem_shape.x16 |
| <a id="v-3630fd7d9284"></a>root | tmem_shape=x16 | pipe_service_cycles = 8.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w5.tmem_ii |
| <a id="v-51ba3a344b55"></a>root | tmem_shape=x32 | cycles = 27.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.store.tmem_shape.x32 |
| <a id="v-00af5f575c66"></a>root | tmem_shape=x32 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.store.tmem_shape.x32 |
| <a id="v-9f9fed97e40d"></a>root | tmem_shape=x32 | pipe_service_cycles = 16.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w5.tmem_ii |
| <a id="v-21376043088e"></a>root | tmem_shape=x64 | cycles = 43.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.store.tmem_shape.x64 |
| <a id="v-b90d3775ff71"></a>root | tmem_shape=x64 | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.store.tmem_shape.x64 |
| <a id="v-916106c6db43"></a>root | tmem_shape=x64 | pipe_service_cycles = 32.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w5.tmem_ii |
| <a id="v-4ba88da122f4"></a>root | tmem_shape=16dp256bit | cycles = 19.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tmem.store.tmem_shape.16dp256bit |
| <a id="v-6594621acc1f"></a>root | tmem_shape=16dp256bit | enabled = 1 | configuration/classification ·  · mechtree.w1.tmem.store.tmem_shape.16dp256bit |
| <a id="v-2897dc794bed"></a>root | tmem_shape=16dp256bit | pipe_service_cycles = 8.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w5.tmem_ii |
| <a id="v-38f957d96f93"></a>root | tmem_shape=16dp32bit，tmem_repeat=x1 | cycles = 11.976086956521739 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-5cc0f857cdbe"></a>root | tmem_shape=16dp32bit，tmem_repeat=x1 | enabled = 1 | configuration/classification ·  · mechtree.tmem.16x32bx2 |
| <a id="v-9ed3ba9cbaa1"></a>root | tmem_shape=16dp32bit，tmem_repeat=x1 | pipe_service_cycles = 1.0 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-85a6bcecc133"></a>root | tmem_shape=16dp32bit，tmem_repeat=x2 | cycles = 12.0 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-237c25b07554"></a>root | tmem_shape=16dp32bit，tmem_repeat=x2 | enabled = 1 | configuration/classification ·  · mechtree.tmem.16x32bx2 |
| <a id="v-5b222ef27c30"></a>root | tmem_shape=16dp32bit，tmem_repeat=x2 | pipe_service_cycles = 1.0 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-50a60cd057ee"></a>root | tmem_shape=16dp32bit，tmem_repeat=x4 | cycles = 13.0 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-8d3d11e448ed"></a>root | tmem_shape=16dp32bit，tmem_repeat=x4 | enabled = 1 | configuration/classification ·  · mechtree.tmem.16x32bx2 |
| <a id="v-7514be6d819c"></a>root | tmem_shape=16dp32bit，tmem_repeat=x4 | pipe_service_cycles = 2.0000000000000004 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-b7dd9f981aad"></a>root | tmem_shape=16dp32bit，tmem_repeat=x8 | cycles = 15.0 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-74c58a53cf72"></a>root | tmem_shape=16dp32bit，tmem_repeat=x8 | enabled = 1 | configuration/classification ·  · mechtree.tmem.16x32bx2 |
| <a id="v-079444901e42"></a>root | tmem_shape=16dp32bit，tmem_repeat=x8 | pipe_service_cycles = 4.000000000000001 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-66bb1884d31a"></a>root | tmem_shape=16dp32bit，tmem_repeat=x16 | cycles = 19.0 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-8a2a3fee7d54"></a>root | tmem_shape=16dp32bit，tmem_repeat=x16 | enabled = 1 | configuration/classification ·  · mechtree.tmem.16x32bx2 |
| <a id="v-b36536642a1b"></a>root | tmem_shape=16dp32bit，tmem_repeat=x16 | pipe_service_cycles = 8.0 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-5ae42bbd15f8"></a>root | tmem_shape=16dp32bit，tmem_repeat=x32 | cycles = 27.0 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-327787f56f4a"></a>root | tmem_shape=16dp32bit，tmem_repeat=x32 | enabled = 1 | configuration/classification ·  · mechtree.tmem.16x32bx2 |
| <a id="v-3dbafdf82cae"></a>root | tmem_shape=16dp32bit，tmem_repeat=x32 | pipe_service_cycles = 16.0 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-d8d44f2b3ec7"></a>root | tmem_shape=16dp32bit，tmem_repeat=x64 | cycles = 43.0 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-7fc25ad26e44"></a>root | tmem_shape=16dp32bit，tmem_repeat=x64 | enabled = 1 | configuration/classification ·  · mechtree.tmem.16x32bx2 |
| <a id="v-a755e1d77fc1"></a>root | tmem_shape=16dp32bit，tmem_repeat=x64 | pipe_service_cycles = 32.0 cycles | published model coordinate; attribution by field only ·  · mechtree.tmem.16x32bx2 |
| <a id="v-a0f998567947"></a>root | tmem_shape=x128 | cycles = 75.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w8.tmem2.st_w |
| <a id="v-a8c9c89b57d7"></a>root | tmem_shape=x128 | enabled = 1 | configuration/classification ·  · mechtree.w8.tmem2.st_w |
| <a id="v-63aa887f53b0"></a>root | tmem_shape=x128 | pipe_service_cycles = 64.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w5.tmem_ii |
