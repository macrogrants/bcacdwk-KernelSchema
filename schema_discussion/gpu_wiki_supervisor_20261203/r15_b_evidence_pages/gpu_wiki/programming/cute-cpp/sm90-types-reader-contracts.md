# SM90 · 专用类型的来源

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-ac2e0d4f1712ac"></a> `BytesPerSmemSwizzleUnit = 16`。共享内存侧类型 `BytesPerSmemSwizzleUnit` 在此特化采用 `16`。 [sm90_wgmma_transpose.hpp 第 177 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L177)

<a id="read-fe3998deb0e239"></a> `BytesPerSmemSwizzleUnit = 16`。共享内存侧类型 `BytesPerSmemSwizzleUnit` 在此特化采用 `16`。 [sm90_wgmma_transpose.hpp 第 177 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L177)

<a id="read-4d885f877803da"></a> `BytesPerSmemSwizzleUnit = 16`。共享内存侧类型 `BytesPerSmemSwizzleUnit` 在此特化采用 `16`。 [sm90_wgmma_transpose.hpp 第 177 行等 3 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L177)

<a id="read-32ceea821e965c"></a> `BytesPerSmemSwizzleUnit = 16`。共享内存侧类型 `BytesPerSmemSwizzleUnit` 在此特化采用 `16`。 [sm90_wgmma_transpose.hpp 第 177 行等 3 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L177)

<a id="read-70b777199a480f"></a> `InitialProducerStage = 0`。流水级 `InitialProducerStage` 在此特化采用 `0`。 [sm90_pipeline.hpp 第 256 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L256)

<a id="read-8fc6a2692500c5"></a> `InitialProducerStage = 0`。流水级 `InitialProducerStage` 在此特化采用 `0`。 [sm90_pipeline.hpp 第 256 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L256)

<a id="read-8f1cf6d475e03d"></a> `InitialProducerStage = 0`。流水级 `InitialProducerStage` 在此特化采用 `0`。 [sm90_pipeline.hpp 第 256 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L256)

<a id="read-26614a8001a353"></a> `InitialProducerStage = 0`。流水级 `InitialProducerStage` 在此特化采用 `0`。 [sm90_pipeline.hpp 第 188 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L188)

[返回SM90 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
