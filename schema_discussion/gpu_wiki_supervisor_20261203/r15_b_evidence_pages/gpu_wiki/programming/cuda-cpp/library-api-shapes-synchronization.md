# 接口的参数、形状和实际转调

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-08bbc6443e1a25"></a> 在本实现 `barrier_t`。绑定 cuda::barrier（剩余模板参数见原行）。 [barrier_expect_tx.rst，49](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/barrier/barrier_expect_tx.rst#L49)

<a id="source-f9fc22e2f1c4cd"></a> 在本实现 `barrier_t`。绑定 cuda::barrier（剩余模板参数见原行）。 [st.async.rst，24](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/examples/st.async.rst#L24)

<a id="source-b2d2c0e2392468"></a> 在本实现 `barrier_t`。绑定 cuda::barrier（剩余模板参数见原行）。 [mbarrier_arrive.rst，46](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/mbarrier_arrive.rst#L46)

<a id="source-ff3dc95ea60608"></a> 在本实现 `MainloopPipeline`。绑定 cutlass::PipelineAsync（剩余模板参数见原行）。 [pipeline.md，133](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/pipeline.md#L133)

<a id="source-670c1572b5e163"></a> 在本实现 `MainloopPipeline`。绑定 cutlass::PipelineAsync（剩余模板参数见原行）。 [pipeline.md，133](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/pipeline.md#L133)

<a id="source-052437924fb22c"></a> 在本实现 `MainloopPipeline`。绑定 cutlass::PipelineAsync（剩余模板参数见原行）。 [pipeline.md，133](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/pipeline.md#L133)

<a id="source-49ec4491b14d15"></a> 在本实现 `PipelineState`。绑定 cutlass::PipelineState（剩余模板参数见原行）。 [pipeline.md，134](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/pipeline.md#L134)

<a id="source-7852ded1844a7f"></a> 在本实现 `PipelineState`。绑定 cutlass::PipelineState（剩余模板参数见原行）。 [pipeline.md，134](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/pipeline.md#L134)

<a id="source-4b513c6a895c42"></a> 在本实现 `PipelineState`。绑定 cutlass::PipelineState（剩余模板参数见原行）。 [pipeline.md，134](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/pipeline.md#L134)

<a id="source-bbece5b94ba389"></a> 在本实现 `MainloopPipeline`。绑定 cutlass::PipelineAsync（剩余模板参数见原行）。 [pipeline.md，133](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/pipeline.md#L133)

<a id="source-b1c351bbfe2419"></a> 在本实现 `PipelineState`。绑定 cutlass::PipelineState（剩余模板参数见原行）。 [pipeline.md，134](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/pipeline.md#L134)

<a id="source-aea0f0b84f9b72"></a> `visit_AsyncFunctionDef(self,node)`：该函数显式返回 node。 [_jit.py，666](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L666)

<a id="source-7c05a72fa30631"></a> 入口 `sync(self)` 转调 cuda.cuMemcpyDtoH。静态转调只能确定调用链，不证明一次指定输入实际运行。 [epilogue.py，138](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/epilogue.py#L138)

<a id="source-8468e6289c4d1e"></a> 入口 `sync(self)` 转调 cuda.cuMemcpyDtoH。静态转调只能确定调用链，不证明一次指定输入实际运行。 [epilogue.py，139](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/epilogue.py#L139)

<a id="source-f8d1284c6f7c22"></a> 入口 `sync(self)` 转调 cuda.cuMemcpyDtoH。静态转调只能确定调用链，不证明一次指定输入实际运行。 [epilogue.py，139](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/epilogue.py#L139)

[返回接口的参数、形状和实际转调专题](launch-and-data-movement.md#synchronization) · [GPU Wiki 目录](../../README.md)
