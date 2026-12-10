# BLACKWELL pipeline · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-0b580eb0bf9f8e"></a> **`::256, 1) __global__ static void`**。

<a id="type-0b580eb0bf9f8e-4f186a"></a> 生产消费流水结构 `TileSchedulingPipeline` 在此特化采用 `PipelineCLCFetchAsync<Stages, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L89)

[返回BLACKWELL pipeline 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-75e5a3051)
