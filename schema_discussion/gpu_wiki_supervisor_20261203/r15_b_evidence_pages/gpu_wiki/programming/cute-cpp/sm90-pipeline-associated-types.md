# SM90 pipeline · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-f76d656e896a47"></a> **`OrderedSequenceBarrierSharedStorage`**。

<a id="type-f76d656e896a47-1abe41"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L1256)

<a id="type-2e2c31e3cc978a"></a> **`PipelineAsync`**。

<a id="type-2e2c31e3cc978a-c3d106"></a> 同步对象 `ProducerBarrierType` 随 `FullBarrier` 的关联类型 `ValueType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L1021)

<a id="type-2e2c31e3cc978a-ed41e8"></a> 同步对象 `ConsumerBarrierType` 随 `EmptyBarrier` 的关联类型 `ValueType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L1022)

<a id="type-2f9a1fa6250364"></a> **`PipelineAsyncSharedStorage`**。

<a id="type-2f9a1fa6250364-af6385"></a> 同步对象 `FullBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L1006)

<a id="type-2f9a1fa6250364-f51d66"></a> 同步对象 `EmptyBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L1007)

<a id="type-62b34467735914"></a> **`PipelineDetail`**。

<a id="type-62b34467735914-e017b0"></a> 生产消费流水结构 `PipelineAsyncPipelineState` 在此特化采用 `PipelineState<Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L1002)

<a id="type-b6b92c810f5e4e"></a> **`PipelineTmaAsync`**。

<a id="type-b6b92c810f5e4e-3d2e2a"></a> 同步对象 `FullBarrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L273)

<a id="type-b6b92c810f5e4e-f51d66"></a> 同步对象 `EmptyBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L274)

<a id="type-b6b92c810f5e4e-b0558b"></a> 同步对象 `ProducerBarrierType` 在此特化采用 `FullBarrier::ValueType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L275)

<a id="type-b6b92c810f5e4e-c0de6c"></a> 同步对象 `ConsumerBarrierType` 在此特化采用 `EmptyBarrier::ValueType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L276)

<a id="type-1c7ecb68973003"></a> **`PipelineTransactionAsync`**。

<a id="type-1c7ecb68973003-3d2e2a"></a> 同步对象 `FullBarrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L768)

<a id="type-1c7ecb68973003-f51d66"></a> 同步对象 `EmptyBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L769)

<a id="type-1c7ecb68973003-b0558b"></a> 同步对象 `ProducerBarrierType` 在此特化采用 `FullBarrier::ValueType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L770)

<a id="type-1c7ecb68973003-c0de6c"></a> 同步对象 `ConsumerBarrierType` 在此特化采用 `EmptyBarrier::ValueType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L771)

[返回SM90 pipeline 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-2a596255a)
