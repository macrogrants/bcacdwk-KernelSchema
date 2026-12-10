# PORTABLE pipeline · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-e22934236cdcee"></a> **`::384, 1) __global__ static void`**。

<a id="type-e22934236cdcee-70abe0"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `typename PipelineTmaAsync<Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L201)

<a id="type-e22934236cdcee-22a650"></a> 同步对象 `PingPongBarrier` 在此特化采用 `typename OrderedSequenceBarrier<StagesPerMathWarpGroup, MathWarpGroupCountPersistent>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L207)

<a id="type-584c2a6e48f27d"></a> **`::384, 1) __global__ static void`**。

<a id="type-584c2a6e48f27d-70abe0"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `typename PipelineTmaAsync<Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L84)

<a id="type-c85ba895393a97"></a> **`::ordered_sequence_device`**。

<a id="type-c85ba895393a97-a01db2"></a> 同步对象 `SequenceBarrier` 在此特化采用 `typename OrderedSequenceBarrier<Stages, GroupCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/sequence_barrier.cu#L73)

<a id="type-4662e4cb65b66a"></a> **`::pipeline_async_basic_device`**。

<a id="type-4662e4cb65b66a-25aeab"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `typename PipelineAsync<NumStages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L76)

<a id="type-8cbe9d8539cd4f"></a> **`::pipeline_device`**。

<a id="type-8cbe9d8539cd4f-e47394"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<NumStages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L76)

<a id="type-80a21ac3ec8c12"></a> **`CollectiveSimulation`**。

<a id="type-80a21ac3ec8c12-70abe0"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `typename PipelineTmaAsync<Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L74)

<a id="type-b000569cfa1845"></a> **`PipelineTest`**。

<a id="type-b000569cfa1845-a01db2"></a> 同步对象 `SequenceBarrier` 在此特化采用 `typename OrderedSequenceBarrier<Stages, GroupCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/sequence_barrier.cu#L138)

<a id="type-37fe8df51f4b7f"></a> **`PipelineTest::run`**。

<a id="type-37fe8df51f4b7f-3fe658"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `typename PipelineAsync<Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L168)

<a id="type-c67c0be8f650cf"></a> **`PipelineTest::run`**。

<a id="type-c67c0be8f650cf-70abe0"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `typename PipelineTmaAsync<Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L295)

[返回PORTABLE pipeline 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
