# SM120 primitives · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-05195e0630139faf"></a> `SM120BlockScaledBuilder`。cluster 形状采用 1×1×1；A 元素采用 `float_e4m3_t`；B 元素采用 `float_e4m3_t`；D 元素采用 `bfloat16_t`；问题形状类型采用 `Shape<int, int, int, int>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [builder.cuh，522 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L522-L543)

<a id="binding-e1d571d63d9d6408"></a> `Sm120BlockScaledABLoadConfig`。A 的 stride采用 `Stride<int64_t, Int<1>, int64_t>`；B 的 stride采用 `Stride<int64_t, Int<1>, int64_t>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [builder.cuh，380 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L380-L381)

<a id="binding-a7097fe43063fe6a"></a> `Sm120BlockScaledSFConfig`。问题形状类型采用 `Shape<int, int, int, int>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [builder.cuh，116 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L116)

<a id="binding-34d0a359e9e15957"></a> `Sm120BlockScaledSwapABR2GStoreConfig`。D 的 stride采用 `Stride<Int<1>, int64_t, int64_t>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [builder.cuh，501 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L501)

<a id="binding-6144432e6af5e4be"></a> `Sm120BlockScaledSwapABTmaStoreConfig`。D 的 stride采用 `Stride<Int<1>, int64_t, int64_t>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [builder.cuh，461 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L461)

<a id="binding-67f42d0e392cafdc"></a> `Sm120BlockScaledSwapABTmaStoreConfig<kTileM, kTileN, ElementD, /*kEnabled=*/false>`。D 的 stride采用 `Stride<Int<1>, int64_t, int64_t>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [builder.cuh，493 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L493)

<a id="binding-3f21282c87a22dfa"></a> `Sm120BlockScaledTmaStoreConfig`。D 的 stride采用 `Stride<int64_t, Int<1>, int64_t>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [builder.cuh，404 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L404)

<a id="binding-daa27e3d09e376d3"></a> `Sm120BlockScaledTmaStoreConfig<kTileM, kTileN, ElementD, /*kEnabled=*/false>`。D 的 stride采用 `Stride<int64_t, Int<1>, int64_t>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [builder.cuh，434 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L434)

<a id="binding-a1e2aedc24fc942f"></a> `SM120BlockScaledGemmKernel`。问题形状类型采用 `typename KT::ProblemShape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [kernel_impl.cuh，36 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L36)

[返回SM120 primitives 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-types-guide.md#category-d01936de9)
