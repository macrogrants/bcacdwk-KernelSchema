# SM89 · 内核配置如何取值

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-7377e5883057e"></a> `AdaBlockwiseGemmTraits`。MMA 组织 `kMmaPermK` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L150)

<a id="rule-e02bb67793051"></a> `AdaBlockwiseGemmTraits`。MMA 组织 `kMmaPermM` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L148)

<a id="rule-695f0312053dc"></a> `AdaBlockwiseGemmTraits`。MMA 组织 `kMmaPermN` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L149)

<a id="rule-5ec9fe9ae634f"></a> `AdaBlockwiseGemmTraits`。tile 配置 `kTileK` 取 `TileK_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L129)

<a id="rule-da9be9b31d9df"></a> `AdaBlockwiseGemmTraits`。tile 配置 `kTileM` 取 `TileM_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L127)

<a id="rule-7d70e2674b315"></a> `AdaBlockwiseGemmTraits`。tile 配置 `kTileN` 取 `TileN_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L128)

<a id="rule-5eead2549f903"></a> `AdaBlockwiseGemmTraits`。warp 数 `kWarpsCount` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L132)

<a id="rule-afe6a9e0b936f"></a> `AdaBlockwiseGemmTraits`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L126)

<a id="rule-9657020cc80b1"></a> `AdaBlockwiseGemmTraits`。线程布局 `kThreadCount` 取 `kWarpsCount * 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L133)

<a id="rule-5063a1b67649c"></a> `AdaBlockwiseGemmTraits`。缩放项 `ScaleGranularityK` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L137)

<a id="rule-982638ac80928"></a> `AdaBlockwiseGemmTraits`。缩放项 `ScaleGranularityM` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L135)

<a id="rule-4be57857318bc"></a> `AdaBlockwiseGemmTraits`。缩放项 `ScaleGranularityN` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L136)

<a id="rule-fbe1429c2c9b3"></a> `AdaBlockwiseGemmTraits`。缩放项 `ScaleKsPerTile` 取 `(kTileK + ScaleGranularityK - 1) / ScaleGranularityK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L141)

<a id="rule-86f4d5bec63c7"></a> `AdaBlockwiseGemmTraits`。缩放项 `ScaleMsPerTile` 取 `(kTileM + ScaleGranularityM - 1) / ScaleGranularityM`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L139)

<a id="rule-001cf649fe06d"></a> `AdaBlockwiseGemmTraits`。缩放项 `ScaleNsPerTile` 取 `(kTileN + ScaleGranularityN - 1) / ScaleGranularityN`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L140)

[返回SM89 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-e089fb2dc)
