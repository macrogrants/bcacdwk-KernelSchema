# SM100 pipeline · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-fcddc89bb65a9a"></a> **`PipelineCLCFetchAsyncSharedStorage`**。

<a id="type-fcddc89bb65a9a-3d2e2a"></a> 同步对象 `FullBarrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L925)

<a id="type-fcddc89bb65a9a-f51d66"></a> 同步对象 `EmptyBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L926)

<a id="type-7b9ee970f83200"></a> **`PipelineCLCFetchAsyncSharedStorage`**。

<a id="type-7b9ee970f83200-3d2e2a"></a> 同步对象 `FullBarrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L913)

<a id="type-7b9ee970f83200-f51d66"></a> 同步对象 `EmptyBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L914)

<a id="type-2965336f9d7742"></a> **`PipelineDetail`**。

<a id="type-2965336f9d7742-aa07f6"></a> 生产消费流水结构 `PipelineCLCFetchAsyncPipelineState` 在此特化采用 `PipelineState<Stages_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L921)

<a id="type-dbd3c9700fb455"></a> **`PipelineDetail`**。

<a id="type-dbd3c9700fb455-aa07f6"></a> 生产消费流水结构 `PipelineCLCFetchAsyncPipelineState` 在此特化采用 `PipelineState<Stages_>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L909)

[返回SM100 pipeline 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
