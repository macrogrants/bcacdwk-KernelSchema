# SM90 gemm · 构建器与关联类型（5）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-7006ffeb883d78"></a> **`HostReduce`**。

<a id="type-7006ffeb883d78-c297b0"></a> 标量转换 `ScalarAlpha` 在此特化采用 `HostScalarBroadcast<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_evt_operations.hpp#L170)

<a id="type-7006ffeb883d78-317dd1"></a> 标量转换 `ScalarBeta` 在此特化采用 `HostScalarBroadcast<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_evt_operations.hpp#L173)

<a id="type-d1901859d53f7f"></a> **`HostReduce`**。

<a id="type-d1901859d53f7f-c297b0"></a> 标量转换 `ScalarAlpha` 在此特化采用 `HostScalarBroadcast<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_evt_operations.hpp#L170)

<a id="type-d1901859d53f7f-317dd1"></a> 标量转换 `ScalarBeta` 在此特化采用 `HostScalarBroadcast<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_evt_operations.hpp#L173)

<a id="type-ba1e224c63cb06"></a> **`IsSm120BlockScaled`**。

<a id="type-ba1e224c63cb06-5822f3"></a> 同步对象 `LoadWarpOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L154)

<a id="type-ba1e224c63cb06-b6c1e9"></a> 生产消费流水结构 `TileSchedulerPipeline` 随 `TileScheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L156)

<a id="type-ba1e224c63cb06-be0d2a"></a> 生产消费流水结构 `TileSchedulerPipelineState` 随 `TileSchedulerPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L157)

<a id="type-ba1e224c63cb06-8715bc"></a> 任务分发或静态调度 `TileSchedulerStorage` 随 `TileScheduler` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L158)

<a id="type-ba1e224c63cb06-6c5c08"></a> 生产消费流水结构 `TileSchedulerThrottlePipeline` 随 `TileScheduler` 的关联类型 `ThrottlePipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L159)

<a id="type-ba1e224c63cb06-b49984"></a> 生产消费流水结构 `TileSchedulerThrottlePipelineState` 随 `TileSchedulerThrottlePipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L160)

<a id="type-6934d2ba434f6c"></a> **`IsSm120BlockScaled`**。

<a id="type-6934d2ba434f6c-5822f3"></a> 同步对象 `LoadWarpOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L194)

<a id="type-64092fdc8430ff"></a> **`IsSm120BlockScaled`**。

<a id="type-64092fdc8430ff-5822f3"></a> 同步对象 `LoadWarpOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L154)

<a id="type-64092fdc8430ff-b6c1e9"></a> 生产消费流水结构 `TileSchedulerPipeline` 随 `TileScheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L156)

<a id="type-64092fdc8430ff-be0d2a"></a> 生产消费流水结构 `TileSchedulerPipelineState` 随 `TileSchedulerPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L157)

<a id="type-64092fdc8430ff-8715bc"></a> 任务分发或静态调度 `TileSchedulerStorage` 随 `TileScheduler` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L158)

<a id="type-64092fdc8430ff-6c5c08"></a> 生产消费流水结构 `TileSchedulerThrottlePipeline` 随 `TileScheduler` 的关联类型 `ThrottlePipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L159)

<a id="type-64092fdc8430ff-b49984"></a> 生产消费流水结构 `TileSchedulerThrottlePipelineState` 随 `TileSchedulerThrottlePipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L160)

<a id="type-f869f787ab793a"></a> **`IsSm120BlockScaled`**。

<a id="type-f869f787ab793a-5822f3"></a> 同步对象 `LoadWarpOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L194)

<a id="type-e5b0fe6a0a872f"></a> **`IsSm120BlockScaled`**。

<a id="type-e5b0fe6a0a872f-5822f3"></a> 同步对象 `LoadWarpOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L193)

<a id="type-e5b0fe6a0a872f-cf51fb"></a> 同步对象 `MathWarpGroupOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<StagesPerMathWarpGroup, NumMmaWarpGroups>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L197)

<a id="type-e5b0fe6a0a872f-9cfe08"></a> 同步对象 `MathWarpGroupOrderBarrierSharedStorage` 在此特化采用 `PipelineDetail::OrderedSequenceBarrierSharedStorage< MathWarpGroupOrderBarrier::SequenceDepth, MathWarpGroupOrderBarrier::SequenceLength>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L198)

<a id="type-29641fa2927f0e"></a> **`IsSm120BlockScaled`**。

<a id="type-29641fa2927f0e-5822f3"></a> 同步对象 `LoadWarpOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L154)

<a id="type-29641fa2927f0e-b6c1e9"></a> 生产消费流水结构 `TileSchedulerPipeline` 随 `TileScheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L156)

<a id="type-29641fa2927f0e-be0d2a"></a> 生产消费流水结构 `TileSchedulerPipelineState` 随 `TileSchedulerPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L157)

<a id="type-29641fa2927f0e-8715bc"></a> 任务分发或静态调度 `TileSchedulerStorage` 随 `TileScheduler` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L158)

<a id="type-29641fa2927f0e-6c5c08"></a> 生产消费流水结构 `TileSchedulerThrottlePipeline` 随 `TileScheduler` 的关联类型 `ThrottlePipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L159)

<a id="type-29641fa2927f0e-b49984"></a> 生产消费流水结构 `TileSchedulerThrottlePipelineState` 随 `TileSchedulerThrottlePipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L160)

<a id="type-35decce35dfeea"></a> **`IsSm120BlockScaled`**。

<a id="type-35decce35dfeea-5822f3"></a> 同步对象 `LoadWarpOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L193)

<a id="type-35decce35dfeea-cf51fb"></a> 同步对象 `MathWarpGroupOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<StagesPerMathWarpGroup, NumMmaWarpGroups>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L197)

<a id="type-35decce35dfeea-9cfe08"></a> 同步对象 `MathWarpGroupOrderBarrierSharedStorage` 在此特化采用 `PipelineDetail::OrderedSequenceBarrierSharedStorage< MathWarpGroupOrderBarrier::SequenceDepth, MathWarpGroupOrderBarrier::SequenceLength>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L198)

<a id="type-aa15b2801e3aed"></a> **`IsSm120BlockScaled`**。

<a id="type-aa15b2801e3aed-5822f3"></a> 同步对象 `LoadWarpOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L154)

<a id="type-aa15b2801e3aed-b6c1e9"></a> 生产消费流水结构 `TileSchedulerPipeline` 随 `TileScheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L156)

<a id="type-aa15b2801e3aed-be0d2a"></a> 生产消费流水结构 `TileSchedulerPipelineState` 随 `TileSchedulerPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L157)

<a id="type-aa15b2801e3aed-8715bc"></a> 任务分发或静态调度 `TileSchedulerStorage` 随 `TileScheduler` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L158)

<a id="type-aa15b2801e3aed-6c5c08"></a> 生产消费流水结构 `TileSchedulerThrottlePipeline` 随 `TileScheduler` 的关联类型 `ThrottlePipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L159)

<a id="type-aa15b2801e3aed-b49984"></a> 生产消费流水结构 `TileSchedulerThrottlePipelineState` 随 `TileSchedulerThrottlePipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L160)

<a id="type-99da9b450fd7b2"></a> **`LinCombGatedActFunc`**。

<a id="type-99da9b450fd7b2-1a1063"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `ElementOutput`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/sm90_visitor_gated_act.hpp#L338)

<a id="type-99da9b450fd7b2-6c93cd"></a> 全局内存映射 `GmemLayoutTagAux` 在此特化采用 `GmemLayoutTagOutput`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/sm90_visitor_gated_act.hpp#L339)

<a id="type-37a0cf6b1d893e"></a> **`OrderedSequenceBarrier::wait`**。

<a id="type-37a0cf6b1d893e-1abe41"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L1042)

<a id="type-e812efc1094ad0"></a> **`OrderedSequenceBarrierSharedStorage`**。

<a id="type-e812efc1094ad0-1abe41"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L1214)

<a id="type-cfed2fff9c75a5"></a> **`OrderedSequenceBarrierSharedStorage`**。

<a id="type-cfed2fff9c75a5-1abe41"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L1256)

<a id="type-b47a6958ce2e70"></a> **`PersistentTileSchedulerSm90Group::advance_to_next_work`**。

<a id="type-b47a6958ce2e70-f2ee7b"></a> tile 的表示 `WorkTileWithCallbackInfo` 在此特化采用 `decltype(callback_before_commit(work_tile))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L446)

<a id="type-5804632cd2051d"></a> **`PersistentTileSchedulerSm90Group::advance_to_next_work`**。

<a id="type-5804632cd2051d-f2ee7b"></a> tile 的表示 `WorkTileWithCallbackInfo` 在此特化采用 `decltype(callback_before_commit(work_tile))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L470)

<a id="type-8865019a99c1cf"></a> **`PersistentTileSchedulerSm90Group::advance_to_next_work`**。

<a id="type-8865019a99c1cf-f2ee7b"></a> tile 的表示 `WorkTileWithCallbackInfo` 在此特化采用 `decltype(callback_before_commit(work_tile))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L446)

<a id="type-53c4d73277389c"></a> **`PersistentTileSchedulerSm90Group::advance_to_next_work`**。

<a id="type-53c4d73277389c-f2ee7b"></a> tile 的表示 `WorkTileWithCallbackInfo` 在此特化采用 `decltype(callback_before_commit(work_tile))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L470)

<a id="type-e53890feb87829"></a> **`PersistentTileSchedulerSm90Group::initial_work_tile_info`**。

<a id="type-e53890feb87829-f2ee7b"></a> tile 的表示 `WorkTileWithCallbackInfo` 在此特化采用 `decltype(callback_before_commit(work_tile))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L594)

<a id="type-c75017e9cd4cc0"></a> **`PersistentTileSchedulerSm90Group::initial_work_tile_info`**。

<a id="type-c75017e9cd4cc0-f2ee7b"></a> tile 的表示 `WorkTileWithCallbackInfo` 在此特化采用 `decltype(callback_before_commit(work_tile))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L618)

<a id="type-f6c4eb64677ce1"></a> **`PersistentTileSchedulerSm90Group::initial_work_tile_info`**。

<a id="type-f6c4eb64677ce1-f2ee7b"></a> tile 的表示 `WorkTileWithCallbackInfo` 在此特化采用 `decltype(callback_before_commit(work_tile))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L594)

<a id="type-1a79b81b9548fb"></a> **`PersistentTileSchedulerSm90Group::initial_work_tile_info`**。

<a id="type-1a79b81b9548fb-f2ee7b"></a> tile 的表示 `WorkTileWithCallbackInfo` 在此特化采用 `decltype(callback_before_commit(work_tile))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L618)

<a id="type-4beb8badb6cb11"></a> **`PersistentTileSchedulerSm90StreamK`**。

<a id="type-4beb8badb6cb11-dbcae7"></a> 同步对象 `BarrierType` 在此特化采用 `typename NamedBarrierManager<1>::T`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L68)

<a id="type-dd67c7dc6edc7e"></a> **`PersistentTileSchedulerSm90StreamK::else`**。

<a id="type-dd67c7dc6edc7e-dbcae7"></a> 同步对象 `BarrierType` 在此特化采用 `typename NamedBarrierManager<1>::T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L85)

<a id="type-13b8a26665e714"></a> **`PersistentTileSchedulerSm90StreamK::else`**。

<a id="type-13b8a26665e714-dbcae7"></a> 同步对象 `BarrierType` 在此特化采用 `typename NamedBarrierManager<1>::T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L72)

<a id="type-4e9489a2827cc9"></a> **`PersistentTileSchedulerSm90StreamK::else`**。

<a id="type-4e9489a2827cc9-dbcae7"></a> 同步对象 `BarrierType` 在此特化采用 `typename NamedBarrierManager<1>::T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L85)

<a id="type-2d1af87e620c4c"></a> **`PersistentTileSchedulerSm90StreamK::else`**。

<a id="type-2d1af87e620c4c-dbcae7"></a> 同步对象 `BarrierType` 在此特化采用 `typename NamedBarrierManager<1>::T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L85)

<a id="type-04b425f1b9263c"></a> **`PersistentTileSchedulerSm90StreamK::else`**。

<a id="type-04b425f1b9263c-dbcae7"></a> 同步对象 `BarrierType` 在此特化采用 `typename NamedBarrierManager<1>::T`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L85)

<a id="type-064209fedbec0c"></a> **`PersistentTileSchedulerSm90StreamK::else`**。

<a id="type-064209fedbec0c-dbcae7"></a> 同步对象 `BarrierType` 在此特化采用 `typename NamedBarrierManager<1>::T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L85)

<a id="type-337da72310a752"></a> **`PersistentTileSchedulerSm90StreamK::fixup`**。

<a id="type-337da72310a752-98c06b"></a> 同步对象 `BarrierManager` 在此特化采用 `NamedBarrierManager<NumThreadsPerWarpGroup, Offset, MaxNumNamedBarriers>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L375)

<a id="type-54b3becf5d5151"></a> **`PersistentTileSchedulerSm90StreamK::fixup_helper`**。

<a id="type-54b3becf5d5151-adc366"></a> 累加器表示 `AccumulatorArrayT` 在此特化采用 `Array<typename FrgTensorC::value_type, size(FrgTensorC{})>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L421)

<a id="type-aaedc16d6698f5"></a> **`PipelineAsync`**。

<a id="type-aaedc16d6698f5-c3d106"></a> 同步对象 `ProducerBarrierType` 随 `FullBarrier` 的关联类型 `ValueType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L981)

<a id="type-aaedc16d6698f5-ed41e8"></a> 同步对象 `ConsumerBarrierType` 随 `EmptyBarrier` 的关联类型 `ValueType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L982)

<a id="type-f7b7b12c0a555f"></a> **`PipelineAsync`**。

<a id="type-f7b7b12c0a555f-c3d106"></a> 同步对象 `ProducerBarrierType` 随 `FullBarrier` 的关联类型 `ValueType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L1021)

<a id="type-f7b7b12c0a555f-ed41e8"></a> 同步对象 `ConsumerBarrierType` 随 `EmptyBarrier` 的关联类型 `ValueType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L1022)

<a id="type-20ba3e7791acc4"></a> **`PipelineAsync::producer_try_acquire`**。

<a id="type-20ba3e7791acc4-af6385"></a> 同步对象 `FullBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L826)

<a id="type-20ba3e7791acc4-f51d66"></a> 同步对象 `EmptyBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L827)

<a id="type-20ba3e7791acc4-b0558b"></a> 同步对象 `ProducerBarrierType` 在此特化采用 `FullBarrier::ValueType`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L828)

<a id="type-20ba3e7791acc4-c0de6c"></a> 同步对象 `ConsumerBarrierType` 在此特化采用 `EmptyBarrier::ValueType`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L829)

<a id="type-40b61ab2f1d036"></a> **`PipelineAsyncSharedStorage`**。

<a id="type-40b61ab2f1d036-af6385"></a> 同步对象 `FullBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L966)

<a id="type-40b61ab2f1d036-f51d66"></a> 同步对象 `EmptyBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L967)

<a id="type-2fc34a7678dc26"></a> **`PipelineAsyncSharedStorage`**。

<a id="type-2fc34a7678dc26-af6385"></a> 同步对象 `FullBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L1006)

<a id="type-2fc34a7678dc26-f51d66"></a> 同步对象 `EmptyBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L1007)

<a id="type-1bb8d1f492ca8c"></a> **`PipelineDetail`**。

<a id="type-1bb8d1f492ca8c-e017b0"></a> 生产消费流水结构 `PipelineAsyncPipelineState` 在此特化采用 `PipelineState<Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L962)

<a id="type-b091a4a08cbbcd"></a> **`PipelineDetail`**。

<a id="type-b091a4a08cbbcd-e017b0"></a> 生产消费流水结构 `PipelineAsyncPipelineState` 在此特化采用 `PipelineState<Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L1002)

<a id="type-368034c92ab8d8"></a> **`PipelineTmaAsync`**。

<a id="type-368034c92ab8d8-3d2e2a"></a> 同步对象 `FullBarrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L273)

<a id="type-368034c92ab8d8-f51d66"></a> 同步对象 `EmptyBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L274)

<a id="type-368034c92ab8d8-b0558b"></a> 同步对象 `ProducerBarrierType` 在此特化采用 `FullBarrier::ValueType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L275)

<a id="type-368034c92ab8d8-c0de6c"></a> 同步对象 `ConsumerBarrierType` 在此特化采用 `EmptyBarrier::ValueType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L276)

<a id="type-93656e29227ee2"></a> **`PipelineTmaAsync`**。

<a id="type-93656e29227ee2-3d2e2a"></a> 同步对象 `FullBarrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L273)

<a id="type-93656e29227ee2-f51d66"></a> 同步对象 `EmptyBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L274)

<a id="type-93656e29227ee2-b0558b"></a> 同步对象 `ProducerBarrierType` 在此特化采用 `FullBarrier::ValueType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L275)

<a id="type-93656e29227ee2-c0de6c"></a> 同步对象 `ConsumerBarrierType` 在此特化采用 `EmptyBarrier::ValueType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L276)

<a id="type-b43774a78b3582"></a> **`PipelineTmaAsync`**。

<a id="type-b43774a78b3582-3d2e2a"></a> 同步对象 `FullBarrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L205)

<a id="type-b43774a78b3582-f51d66"></a> 同步对象 `EmptyBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L206)

<a id="type-b43774a78b3582-b0558b"></a> 同步对象 `ProducerBarrierType` 在此特化采用 `FullBarrier::ValueType`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L207)

<a id="type-b43774a78b3582-c0de6c"></a> 同步对象 `ConsumerBarrierType` 在此特化采用 `EmptyBarrier::ValueType`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L208)

<a id="type-8fc56367c5c2b2"></a> **`PipelineTransactionAsync`**。

<a id="type-8fc56367c5c2b2-3d2e2a"></a> 同步对象 `FullBarrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L730)

<a id="type-8fc56367c5c2b2-f51d66"></a> 同步对象 `EmptyBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L731)

<a id="type-8fc56367c5c2b2-b0558b"></a> 同步对象 `ProducerBarrierType` 在此特化采用 `FullBarrier::ValueType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L732)

<a id="type-8fc56367c5c2b2-c0de6c"></a> 同步对象 `ConsumerBarrierType` 在此特化采用 `EmptyBarrier::ValueType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L733)

<a id="type-19303bab12f29f"></a> **`PipelineTransactionAsync`**。

<a id="type-19303bab12f29f-3d2e2a"></a> 同步对象 `FullBarrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L768)

<a id="type-19303bab12f29f-f51d66"></a> 同步对象 `EmptyBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L769)

<a id="type-19303bab12f29f-b0558b"></a> 同步对象 `ProducerBarrierType` 在此特化采用 `FullBarrier::ValueType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L770)

<a id="type-19303bab12f29f-c0de6c"></a> 同步对象 `ConsumerBarrierType` 在此特化采用 `EmptyBarrier::ValueType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L771)

<a id="type-e653fc9395b8f6"></a> **`PipelineTransactionAsync::producer_try_acquire`**。

<a id="type-e653fc9395b8f6-3d2e2a"></a> 同步对象 `FullBarrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L624)

<a id="type-e653fc9395b8f6-f51d66"></a> 同步对象 `EmptyBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L625)

<a id="type-e653fc9395b8f6-b0558b"></a> 同步对象 `ProducerBarrierType` 在此特化采用 `FullBarrier::ValueType`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L626)

<a id="type-e653fc9395b8f6-c0de6c"></a> 同步对象 `ConsumerBarrierType` 在此特化采用 `EmptyBarrier::ValueType`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L627)

<a id="type-c437ba061cdd11"></a> **`PrefetchPipeline::producer_arrive`**。

<a id="type-c437ba061cdd11-169871"></a> 同步对象 `PrefetcherBarrierType` 随 `TransactionBarrier` 的关联类型 `ValueType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/pipeline/prefetch_pipeline_sm90.hpp#L72)

<a id="type-11916863dbe84a"></a> **`PrefetchPipeline::producer_arrive`**。

<a id="type-11916863dbe84a-169871"></a> 同步对象 `PrefetcherBarrierType` 随 `TransactionBarrier` 的关联类型 `ValueType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/pipeline/prefetch_pipeline_sm90.hpp#L72)

<a id="type-e6ecfab71f4dd9"></a> **`PrefetcherPipelineSharedStorage`**。

<a id="type-e6ecfab71f4dd9-bec8d8"></a> 同步对象 `TransactionBarrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/pipeline/prefetch_pipeline_sm90.hpp#L48)

<a id="type-e6ecfab71f4dd9-1abe41"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/pipeline/prefetch_pipeline_sm90.hpp#L49)

<a id="type-3b336ac5d1bb91"></a> **`PrefetcherPipelineSharedStorage`**。

<a id="type-3b336ac5d1bb91-bec8d8"></a> 同步对象 `TransactionBarrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/pipeline/prefetch_pipeline_sm90.hpp#L48)

<a id="type-3b336ac5d1bb91-1abe41"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/pipeline/prefetch_pipeline_sm90.hpp#L49)

<a id="type-d7d43d8bbd46e3"></a> **`SM90`**。

<a id="type-d7d43d8bbd46e3-5f3a02"></a> 坐标到存储偏移的映射 `Layout_INTER_SpAtom` 在此特化采用 `typename conditional<tnsp == GMMA::Major::MN, Layout_MN_INTER_SpAtom<Type,S>, Layout_K_INTER_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L82)

<a id="type-d7d43d8bbd46e3-4fd5bd"></a> 坐标到存储偏移的映射 `Layout_SW32_SpAtom` 在此特化采用 `typename conditional<tnsp == GMMA::Major::MN, Layout_MN_SW32_SpAtom<Type,S>, Layout_K_SW32_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L86)

<a id="type-d7d43d8bbd46e3-86a3b3"></a> 坐标到存储偏移的映射 `Layout_SW64_SpAtom` 在此特化采用 `typename conditional<tnsp == GMMA::Major::MN, Layout_MN_SW64_SpAtom<Type,S>, Layout_K_SW64_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L90)

<a id="type-d7d43d8bbd46e3-f24be4"></a> 坐标到存储偏移的映射 `Layout_SW128_SpAtom` 在此特化采用 `typename conditional<tnsp == GMMA::Major::MN, Layout_MN_SW128_SpAtom<Type,S>, Layout_K_SW128_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L94)

<a id="type-d7d43d8bbd46e3-92bbca"></a> `ELayout_64x64` 的坐标映射在该实例绑定为 `Layout<Shape <Shape <_2, _2,_8, _4>, Shape <_32>>, Stride<Stride<_8,_2048,_1,_16>, Stride<_64>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L131)

<a id="type-d7d43d8bbd46e3-6952ab"></a> `ELayout_64x32` 的坐标映射在该实例绑定为 `Layout<Shape <Shape < _2,_2,_8, _4>, Shape <_16,_2>>, Stride<Stride<_1024,_0,_1,_16>, Stride<_64,_8>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L134)

<a id="type-d7d43d8bbd46e3-306156"></a> `ELayout_64x16` 的坐标映射在该实例绑定为 `Layout<Shape <Shape < _2,_2,_8, _4>, Shape < _8,_2>>, Stride<Stride<_512,_0,_1,_16>, Stride<_64,_8>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L137)

<a id="type-d7e57a3fdc3fcd"></a> **`SM90`**。

<a id="type-d7e57a3fdc3fcd-653cac"></a> 坐标到存储偏移的映射 `CLayout_64x24` 在此特化采用 `CLayout_64xN< 24>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L41)

<a id="type-d7e57a3fdc3fcd-2739f0"></a> 坐标到存储偏移的映射 `CLayout_64x40` 在此特化采用 `CLayout_64xN< 40>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L42)

<a id="type-d7e57a3fdc3fcd-1540fb"></a> 坐标到存储偏移的映射 `CLayout_64x48` 在此特化采用 `CLayout_64xN< 48>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L43)

<a id="type-d7e57a3fdc3fcd-07a3b8"></a> 坐标到存储偏移的映射 `CLayout_64x56` 在此特化采用 `CLayout_64xN< 56>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L44)

<a id="type-d7e57a3fdc3fcd-dad7c7"></a> 坐标到存储偏移的映射 `CLayout_64x72` 在此特化采用 `CLayout_64xN< 72>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L45)

<a id="type-d7e57a3fdc3fcd-f0137a"></a> 坐标到存储偏移的映射 `CLayout_64x80` 在此特化采用 `CLayout_64xN< 80>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L46)

<a id="type-d7e57a3fdc3fcd-5c8497"></a> 坐标到存储偏移的映射 `CLayout_64x88` 在此特化采用 `CLayout_64xN< 88>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L47)

<a id="type-d7e57a3fdc3fcd-d36a87"></a> 坐标到存储偏移的映射 `CLayout_64x104` 在此特化采用 `CLayout_64xN<104>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L48)

<a id="type-d7e57a3fdc3fcd-c745c4"></a> 坐标到存储偏移的映射 `CLayout_64x112` 在此特化采用 `CLayout_64xN<112>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L49)

<a id="type-d7e57a3fdc3fcd-b213ca"></a> 坐标到存储偏移的映射 `CLayout_64x120` 在此特化采用 `CLayout_64xN<120>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L50)

<a id="type-d7e57a3fdc3fcd-c43f71"></a> 坐标到存储偏移的映射 `CLayout_64x136` 在此特化采用 `CLayout_64xN<136>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L51)

<a id="type-d7e57a3fdc3fcd-aac349"></a> 坐标到存储偏移的映射 `CLayout_64x144` 在此特化采用 `CLayout_64xN<144>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L52)

<a id="type-d7e57a3fdc3fcd-6164a6"></a> 坐标到存储偏移的映射 `CLayout_64x152` 在此特化采用 `CLayout_64xN<152>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L53)

<a id="type-d7e57a3fdc3fcd-3509f5"></a> 坐标到存储偏移的映射 `CLayout_64x160` 在此特化采用 `CLayout_64xN<160>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L54)

<a id="type-d7e57a3fdc3fcd-25090a"></a> 坐标到存储偏移的映射 `CLayout_64x168` 在此特化采用 `CLayout_64xN<168>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L55)

<a id="type-d7e57a3fdc3fcd-f685d1"></a> 坐标到存储偏移的映射 `CLayout_64x176` 在此特化采用 `CLayout_64xN<176>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L56)

<a id="type-d7e57a3fdc3fcd-5a2aa1"></a> 坐标到存储偏移的映射 `CLayout_64x184` 在此特化采用 `CLayout_64xN<184>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L57)

<a id="type-d7e57a3fdc3fcd-bc2496"></a> 坐标到存储偏移的映射 `CLayout_64x200` 在此特化采用 `CLayout_64xN<200>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L58)

<a id="type-d7e57a3fdc3fcd-648bbc"></a> 坐标到存储偏移的映射 `CLayout_64x208` 在此特化采用 `CLayout_64xN<208>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L59)

<a id="type-d7e57a3fdc3fcd-951930"></a> 坐标到存储偏移的映射 `CLayout_64x216` 在此特化采用 `CLayout_64xN<216>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L60)

<a id="type-d7e57a3fdc3fcd-13f7ce"></a> 坐标到存储偏移的映射 `CLayout_64x224` 在此特化采用 `CLayout_64xN<224>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L61)

<a id="type-d7e57a3fdc3fcd-e01999"></a> 坐标到存储偏移的映射 `CLayout_64x232` 在此特化采用 `CLayout_64xN<232>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L62)

<a id="type-d7e57a3fdc3fcd-dfdd24"></a> 坐标到存储偏移的映射 `CLayout_64x240` 在此特化采用 `CLayout_64xN<240>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L63)

<a id="type-d7e57a3fdc3fcd-c2900d"></a> 坐标到存储偏移的映射 `CLayout_64x248` 在此特化采用 `CLayout_64xN<248>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L64)

<a id="type-d5b064a5094c07"></a> **`SM90`**。

<a id="type-d5b064a5094c07-c4dfb4"></a> 坐标到存储偏移的映射 `Layout_MN_INTER_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_ptr_flag, Layout<Shape< _128,_8>,Stride<_1, _128>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L75)

<a id="type-d5b064a5094c07-5ab1cb"></a> 坐标到存储偏移的映射 `Layout_MN_SW32_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<1,4,3>, smem_ptr_flag, Layout<Shape< _256,_8>,Stride<_1, _256>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L76)

<a id="type-d5b064a5094c07-e9b7e3"></a> 坐标到存储偏移的映射 `Layout_MN_SW64_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<2,4,3>, smem_ptr_flag, Layout<Shape< _512,_8>,Stride<_1, _512>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L77)

<a id="type-d5b064a5094c07-184445"></a> 坐标到存储偏移的映射 `Layout_MN_SW128_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<3,4,3>, smem_ptr_flag, Layout<Shape<_1024,_8>,Stride<_1,_1024>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L78)

<a id="type-d5b064a5094c07-341c94"></a> 坐标到存储偏移的映射 `Layout_K_INTER_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_ptr_flag, Layout<Shape<_8, _128>,Stride< _128,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L81)

<a id="type-d5b064a5094c07-bcd23c"></a> 坐标到存储偏移的映射 `Layout_K_SW32_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<1,4,3>, smem_ptr_flag, Layout<Shape<_8, _256>,Stride< _256,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L82)

<a id="type-d5b064a5094c07-2092b7"></a> 坐标到存储偏移的映射 `Layout_K_SW64_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<2,4,3>, smem_ptr_flag, Layout<Shape<_8, _512>,Stride< _512,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L83)

<a id="type-d5b064a5094c07-9fa665"></a> 坐标到存储偏移的映射 `Layout_K_SW128_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<3,4,3>, smem_ptr_flag, Layout<Shape<_8,_1024>,Stride<_1024,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L84)

<a id="type-d5b064a5094c07-09453e"></a> 坐标到存储偏移的映射 `Layout_MN_INTER_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_MN_INTER_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L88)

<a id="type-d5b064a5094c07-31896f"></a> 坐标到存储偏移的映射 `Layout_MN_SW32_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_MN_SW32_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L90)

<a id="type-d5b064a5094c07-6abab2"></a> 坐标到存储偏移的映射 `Layout_MN_SW64_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_MN_SW64_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L92)

<a id="type-d5b064a5094c07-9ca00a"></a> 坐标到存储偏移的映射 `Layout_MN_SW128_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_MN_SW128_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L94)

<a id="type-d5b064a5094c07-16d24a"></a> 坐标到存储偏移的映射 `Layout_K_INTER_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_K_INTER_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L98)

<a id="type-d5b064a5094c07-f1b404"></a> 坐标到存储偏移的映射 `Layout_K_SW32_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_K_SW32_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L100)

<a id="type-d5b064a5094c07-cfd1e3"></a> 坐标到存储偏移的映射 `Layout_K_SW64_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_K_SW64_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L102)

<a id="type-d5b064a5094c07-fa6055"></a> 坐标到存储偏移的映射 `Layout_K_SW128_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_K_SW128_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L104)

<a id="type-d5b064a5094c07-f0c89a"></a> 坐标到存储偏移的映射 `Layout_INTER_Atom` 在此特化采用 `typename conditional<tnsp == Major::MN, Layout_MN_INTER_Atom<Type>, Layout_K_INTER_Atom<Type>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L108)

<a id="type-d5b064a5094c07-177a32"></a> 坐标到存储偏移的映射 `Layout_SW32_Atom` 在此特化采用 `typename conditional<tnsp == Major::MN, Layout_MN_SW32_Atom<Type>, Layout_K_SW32_Atom<Type>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L112)

<a id="type-d5b064a5094c07-f503e2"></a> 坐标到存储偏移的映射 `Layout_SW64_Atom` 在此特化采用 `typename conditional<tnsp == Major::MN, Layout_MN_SW64_Atom<Type>, Layout_K_SW64_Atom<Type>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L116)

<a id="type-d5b064a5094c07-2913f0"></a> 坐标到存储偏移的映射 `Layout_SW128_Atom` 在此特化采用 `typename conditional<tnsp == Major::MN, Layout_MN_SW128_Atom<Type>, Layout_K_SW128_Atom<Type>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L120)

<a id="type-dc459ff9f48c86"></a> **`SM90`**。

<a id="type-dc459ff9f48c86-c4dfb4"></a> 坐标到存储偏移的映射 `Layout_MN_INTER_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_ptr_flag, Layout<Shape< _128,_8>,Stride<_1, _128>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L75)

<a id="type-dc459ff9f48c86-5ab1cb"></a> 坐标到存储偏移的映射 `Layout_MN_SW32_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<1,4,3>, smem_ptr_flag, Layout<Shape< _256,_8>,Stride<_1, _256>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L76)

<a id="type-dc459ff9f48c86-e9b7e3"></a> 坐标到存储偏移的映射 `Layout_MN_SW64_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<2,4,3>, smem_ptr_flag, Layout<Shape< _512,_8>,Stride<_1, _512>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L77)

<a id="type-dc459ff9f48c86-184445"></a> 坐标到存储偏移的映射 `Layout_MN_SW128_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<3,4,3>, smem_ptr_flag, Layout<Shape<_1024,_8>,Stride<_1,_1024>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L78)

<a id="type-dc459ff9f48c86-341c94"></a> 坐标到存储偏移的映射 `Layout_K_INTER_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_ptr_flag, Layout<Shape<_8, _128>,Stride< _128,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L81)

<a id="type-dc459ff9f48c86-bcd23c"></a> 坐标到存储偏移的映射 `Layout_K_SW32_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<1,4,3>, smem_ptr_flag, Layout<Shape<_8, _256>,Stride< _256,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L82)

<a id="type-dc459ff9f48c86-2092b7"></a> 坐标到存储偏移的映射 `Layout_K_SW64_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<2,4,3>, smem_ptr_flag, Layout<Shape<_8, _512>,Stride< _512,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L83)

<a id="type-dc459ff9f48c86-9fa665"></a> 坐标到存储偏移的映射 `Layout_K_SW128_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<3,4,3>, smem_ptr_flag, Layout<Shape<_8,_1024>,Stride<_1024,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L84)

<a id="type-dc459ff9f48c86-09453e"></a> 坐标到存储偏移的映射 `Layout_MN_INTER_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_MN_INTER_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L88)

<a id="type-dc459ff9f48c86-31896f"></a> 坐标到存储偏移的映射 `Layout_MN_SW32_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_MN_SW32_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L90)

<a id="type-dc459ff9f48c86-6abab2"></a> 坐标到存储偏移的映射 `Layout_MN_SW64_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_MN_SW64_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L92)

<a id="type-dc459ff9f48c86-9ca00a"></a> 坐标到存储偏移的映射 `Layout_MN_SW128_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_MN_SW128_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L94)

<a id="type-dc459ff9f48c86-16d24a"></a> 坐标到存储偏移的映射 `Layout_K_INTER_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_K_INTER_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L98)

<a id="type-dc459ff9f48c86-f1b404"></a> 坐标到存储偏移的映射 `Layout_K_SW32_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_K_SW32_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L100)

<a id="type-dc459ff9f48c86-cfd1e3"></a> 坐标到存储偏移的映射 `Layout_K_SW64_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_K_SW64_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L102)

<a id="type-dc459ff9f48c86-fa6055"></a> 坐标到存储偏移的映射 `Layout_K_SW128_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_K_SW128_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L104)

<a id="type-dc459ff9f48c86-f0c89a"></a> 坐标到存储偏移的映射 `Layout_INTER_Atom` 在此特化采用 `typename conditional<tnsp == Major::MN, Layout_MN_INTER_Atom<Type>, Layout_K_INTER_Atom<Type>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L108)

<a id="type-dc459ff9f48c86-177a32"></a> 坐标到存储偏移的映射 `Layout_SW32_Atom` 在此特化采用 `typename conditional<tnsp == Major::MN, Layout_MN_SW32_Atom<Type>, Layout_K_SW32_Atom<Type>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L112)

<a id="type-dc459ff9f48c86-f503e2"></a> 坐标到存储偏移的映射 `Layout_SW64_Atom` 在此特化采用 `typename conditional<tnsp == Major::MN, Layout_MN_SW64_Atom<Type>, Layout_K_SW64_Atom<Type>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L116)

<a id="type-dc459ff9f48c86-2913f0"></a> 坐标到存储偏移的映射 `Layout_SW128_Atom` 在此特化采用 `typename conditional<tnsp == Major::MN, Layout_MN_SW128_Atom<Type>, Layout_K_SW128_Atom<Type>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L120)

<a id="type-d587cfdc0dd9d9"></a> **`SM90StructuredSparseCompressor`**。

<a id="type-d587cfdc0dd9d9-0b2f2e"></a> 元素或操作数表示 `ElementAUint` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L69)

<a id="type-d587cfdc0dd9d9-7e473f"></a> 元素或操作数表示 `ElementAMmaRawUnit` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementAMmaRaw>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L72)

<a id="type-d587cfdc0dd9d9-e51f3c"></a> 元素或操作数表示 `ElementAUintCompressed` 在此特化采用 `sparse_elem<ElementASparsity{}, ElementAUint>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L75)

<a id="type-d587cfdc0dd9d9-779055"></a> 元素或操作数表示 `ElementEChunk` 在此特化采用 `uint_bit_t<ElementEBitsPerChunk>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L87)

<a id="type-d587cfdc0dd9d9-29c732"></a> `ElementESparsityPerChunk` 的编译期表示在该实例绑定为 `Int<ElementEMmaSparsity{} / (sizeof_bits_v<ElementEMmaRaw> / ElementEBitsPerChunk)>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L89)

<a id="type-bd0c522538384d"></a> **`SM90StructuredSparseCompressor`**。

<a id="type-bd0c522538384d-0b2f2e"></a> 元素或操作数表示 `ElementAUint` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L69)

<a id="type-bd0c522538384d-7e473f"></a> 元素或操作数表示 `ElementAMmaRawUnit` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementAMmaRaw>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L72)

<a id="type-bd0c522538384d-e51f3c"></a> 元素或操作数表示 `ElementAUintCompressed` 在此特化采用 `sparse_elem<ElementASparsity{}, ElementAUint>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L75)

<a id="type-bd0c522538384d-779055"></a> 元素或操作数表示 `ElementEChunk` 在此特化采用 `uint_bit_t<ElementEBitsPerChunk>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L87)

<a id="type-bd0c522538384d-29c732"></a> `ElementESparsityPerChunk` 的编译期表示在该实例绑定为 `Int<ElementEMmaSparsity{} / (sizeof_bits_v<ElementEMmaRaw> / ElementEBitsPerChunk)>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L89)

<a id="type-aa575779eede45"></a> **`SM90StructuredSparseCompressor`**。

<a id="type-aa575779eede45-0b2f2e"></a> 元素或操作数表示 `ElementAUint` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L68)

<a id="type-aa575779eede45-7e473f"></a> 元素或操作数表示 `ElementAMmaRawUnit` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementAMmaRaw>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L71)

<a id="type-aa575779eede45-e51f3c"></a> 元素或操作数表示 `ElementAUintCompressed` 在此特化采用 `sparse_elem<ElementASparsity{}, ElementAUint>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L74)

<a id="type-aa575779eede45-779055"></a> 元素或操作数表示 `ElementEChunk` 在此特化采用 `uint_bit_t<ElementEBitsPerChunk>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L86)

<a id="type-aa575779eede45-29c732"></a> `ElementESparsityPerChunk` 的编译期表示在该实例绑定为 `Int<ElementEMmaSparsity{} / (sizeof_bits_v<ElementEMmaRaw> / ElementEBitsPerChunk)>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L88)

<a id="type-77ccfd50d071a9"></a> **`SM90StructuredSparseCompressor`**。

<a id="type-77ccfd50d071a9-0b2f2e"></a> 元素或操作数表示 `ElementAUint` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L69)

<a id="type-77ccfd50d071a9-7e473f"></a> 元素或操作数表示 `ElementAMmaRawUnit` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementAMmaRaw>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L72)

<a id="type-77ccfd50d071a9-e51f3c"></a> 元素或操作数表示 `ElementAUintCompressed` 在此特化采用 `sparse_elem<ElementASparsity{}, ElementAUint>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L75)

<a id="type-77ccfd50d071a9-779055"></a> 元素或操作数表示 `ElementEChunk` 在此特化采用 `uint_bit_t<ElementEBitsPerChunk>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L87)

<a id="type-77ccfd50d071a9-29c732"></a> `ElementESparsityPerChunk` 的编译期表示在该实例绑定为 `Int<ElementEMmaSparsity{} / (sizeof_bits_v<ElementEMmaRaw> / ElementEBitsPerChunk)>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L89)

<a id="type-aae26184b039c9"></a> **`SM90StructuredSparseCompressor`**。

<a id="type-aae26184b039c9-0b2f2e"></a> 元素或操作数表示 `ElementAUint` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L69)

<a id="type-aae26184b039c9-7e473f"></a> 元素或操作数表示 `ElementAMmaRawUnit` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementAMmaRaw>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L72)

<a id="type-aae26184b039c9-e51f3c"></a> 元素或操作数表示 `ElementAUintCompressed` 在此特化采用 `sparse_elem<ElementASparsity{}, ElementAUint>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L75)

<a id="type-aae26184b039c9-779055"></a> 元素或操作数表示 `ElementEChunk` 在此特化采用 `uint_bit_t<ElementEBitsPerChunk>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L87)

<a id="type-aae26184b039c9-29c732"></a> `ElementESparsityPerChunk` 的编译期表示在该实例绑定为 `Int<ElementEMmaSparsity{} / (sizeof_bits_v<ElementEMmaRaw> / ElementEBitsPerChunk)>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L89)

<a id="type-862d2ae7073954"></a> **`SM90StructuredSparseCompressorLegacy`**。

<a id="type-862d2ae7073954-0b2f2e"></a> 元素或操作数表示 `ElementAUint` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L222)

<a id="type-862d2ae7073954-6a6327"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, uint_bit_t<sizeof_bits_v<ElementA>>, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L224)

<a id="type-6ee7939c19846f"></a> **`SM90StructuredSparseCompressorLegacy`**。

<a id="type-6ee7939c19846f-0b2f2e"></a> 元素或操作数表示 `ElementAUint` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L224)

<a id="type-6ee7939c19846f-6a6327"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, uint_bit_t<sizeof_bits_v<ElementA>>, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L226)

<a id="type-4dd096eed69db7"></a> **`SM90StructuredSparseCompressorLegacy`**。

<a id="type-4dd096eed69db7-0b2f2e"></a> 元素或操作数表示 `ElementAUint` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L224)

<a id="type-4dd096eed69db7-6a6327"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, uint_bit_t<sizeof_bits_v<ElementA>>, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L226)

<a id="type-832a42b44a8b20"></a> **`SM90StructuredSparseCompressorLegacy::do_compress_device_host`**。

<a id="type-832a42b44a8b20-63962d"></a> `TileStepA` 的编译期表示在该实例绑定为 `Int<LogicalElemsAPerChunk * 2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L434)

<a id="type-832a42b44a8b20-3b76b8"></a> `TileStepAc` 的编译期表示在该实例绑定为 `Int<TileStepA{} / 2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L435)

<a id="type-7c7e915f40146d"></a> **`SM90StructuredSparseCompressorLegacy::do_compress_device_host`**。

<a id="type-7c7e915f40146d-63962d"></a> `TileStepA` 的编译期表示在该实例绑定为 `Int<LogicalElemsAPerChunk * 2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L436)

<a id="type-7c7e915f40146d-3b76b8"></a> `TileStepAc` 的编译期表示在该实例绑定为 `Int<TileStepA{} / 2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L437)

<a id="type-8fe16419673566"></a> **`SM90StructuredSparseCompressorLegacy::do_compress_device_host`**。

<a id="type-8fe16419673566-63962d"></a> `TileStepA` 的编译期表示在该实例绑定为 `Int<LogicalElemsAPerChunk * 2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L436)

<a id="type-8fe16419673566-3b76b8"></a> `TileStepAc` 的编译期表示在该实例绑定为 `Int<TileStepA{} / 2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L437)

<a id="type-f89855478cd2cb"></a> **`SharedStorage`**。

<a id="type-f89855478cd2cb-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L122)

<a id="type-f89855478cd2cb-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L123)

<a id="type-0ab8330217cb26"></a> **`SharedStorage`**。

<a id="type-0ab8330217cb26-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L106)

<a id="type-0ab8330217cb26-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L107)

<a id="type-f8443d1ebb19a2"></a> **`SharedStorage`**。

<a id="type-f8443d1ebb19a2-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L122)

<a id="type-f8443d1ebb19a2-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L123)

<a id="type-523c6c93426bd7"></a> **`SharedStorage`**。

<a id="type-523c6c93426bd7-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L122)

<a id="type-523c6c93426bd7-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L123)

<a id="type-f3d02758ff3f45"></a> **`SharedStorage`**。

<a id="type-f3d02758ff3f45-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L123)

<a id="type-f3d02758ff3f45-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L124)

<a id="type-7cf6b49dc312d9"></a> **`SharedStorage`**。

<a id="type-7cf6b49dc312d9-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L109)

<a id="type-7cf6b49dc312d9-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L110)

<a id="type-7b7833a2013185"></a> **`SharedStorage`**。

<a id="type-7b7833a2013185-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L110)

<a id="type-7b7833a2013185-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L111)

<a id="type-328f869f469b40"></a> **`SharedStorage`**。

<a id="type-328f869f469b40-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L123)

<a id="type-328f869f469b40-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L124)

<a id="type-e596394e16feda"></a> **`SharedStorage`**。

<a id="type-e596394e16feda-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L110)

<a id="type-e596394e16feda-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L111)

<a id="type-e9e57ff70425ae"></a> **`SharedStorage`**。

<a id="type-e9e57ff70425ae-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L122)

<a id="type-e9e57ff70425ae-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L123)

<a id="type-4e26766d38a416"></a> **`SharedStorage`**。

<a id="type-4e26766d38a416-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L123)

<a id="type-4e26766d38a416-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L124)

<a id="type-5266644dad97ad"></a> **`SharedStorage`**。

<a id="type-5266644dad97ad-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L123)

<a id="type-5266644dad97ad-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L124)

[返回SM90 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-2a596255a)
