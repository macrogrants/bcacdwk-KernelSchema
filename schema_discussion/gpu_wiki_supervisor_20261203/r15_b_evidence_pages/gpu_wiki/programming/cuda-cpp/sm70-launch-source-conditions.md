# SM70 · 实际启动几何

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f9c6838670d09"></a> `::gemm_nt`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L315)

<a id="rule-69ec7dd151f28"></a> `::gemm_nt`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L315)

<a id="rule-d6dafd49ea36d"></a> `::gemm_nt`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L315)

<a id="rule-48f09bdbd00c7"></a> `::gemm_tn`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L388)

<a id="rule-2ce724a1cdee3"></a> `::gemm_tn`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L388)

<a id="rule-b491d7f168ddb"></a> `::gemm_tn`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L388)

[返回SM70 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-2d0674909)
