# SM100 attention · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-02c08cca41c124"></a> **`::FMHACutlassSM100Run`**。

<a id="type-02c08cca41c124-0303ad"></a> `TileShapeQK` 的形状在该实例绑定为 `Shape<TILE_Q, TILE_KV, D_QK>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fmha_cutlass_sm100.cu#L120)

<a id="type-02c08cca41c124-bb8156"></a> `TileShapePV` 的形状在该实例绑定为 `Shape<TILE_Q, D_VO, TILE_KV>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fmha_cutlass_sm100.cu#L121)

<a id="type-cef4f4b04455ff"></a> **`::call_run_fmha_bwd`**。

<a id="type-cef4f4b04455ff-c96017"></a> tile 几何 `TileShape` 在此特化采用 `std::conditional_t<IsMla, Shape<_64, _128, _192, _128>, Shape<_128, _128, _128, _128>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cu#L21)

<a id="type-357f1d1dad3da4"></a> **`BwdRunner`**。

<a id="type-357f1d1dad3da4-8abf7a"></a> 问题形状类型 `ProblemShape` 在此特化采用 `std::conditional_t< kIsVarlen, tuple<VariableLength, VariableLength, int, int, tuple<int, int>>, tuple<int, int, int, int, tuple<int, int>> >`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L75)

<a id="type-357f1d1dad3da4-2c1782"></a> `TensorStride` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<int, int>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L83)

<a id="type-357f1d1dad3da4-63d65a"></a> 坐标步长 `StrideQ` 在此特化采用 `TensorStride`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L84)

<a id="type-357f1d1dad3da4-284127"></a> 坐标步长 `StrideK` 在此特化采用 `TensorStride`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L85)

<a id="type-357f1d1dad3da4-4e8ddb"></a> 坐标步长 `StrideV` 在此特化采用 `TensorStride`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L86)

<a id="type-357f1d1dad3da4-8c917e"></a> 坐标步长 `StrideO` 在此特化采用 `TensorStride`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L87)

<a id="type-357f1d1dad3da4-951807"></a> `StrideLSE` 的步幅描述在该实例绑定为 `Stride<_1, Stride<int, int>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L88)

<a id="type-357f1d1dad3da4-3c54ee"></a> 坐标步长 `StrideDQ` 在此特化采用 `TensorStride`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L91)

<a id="type-357f1d1dad3da4-e543c6"></a> 坐标步长 `StrideDK` 在此特化采用 `TensorStride`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L92)

<a id="type-357f1d1dad3da4-cc0520"></a> 坐标步长 `StrideDV` 在此特化采用 `TensorStride`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L93)

<a id="type-357f1d1dad3da4-e52753"></a> 坐标步长 `StrideDO` 在此特化采用 `TensorStride`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L94)

<a id="type-6543ca6fc5c0aa"></a> **`FwdRunner`**。

<a id="type-6543ca6fc5c0aa-1e5061"></a> 元素或操作数表示 `ElementAccumulatorQK` 在此特化采用 `float`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L48)

<a id="type-6543ca6fc5c0aa-18aee8"></a> 元素或操作数表示 `ElementAccumulatorPV` 在此特化采用 `float`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L49)

<a id="type-6543ca6fc5c0aa-1527b1"></a> `TileShapeMla` 的形状在该实例绑定为 `Shape<_256, _128, HeadDim>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L54)

<a id="type-6543ca6fc5c0aa-fceb26"></a> `TileShapeFmha` 的形状在该实例绑定为 256×128×128。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L55)

<a id="type-6543ca6fc5c0aa-af8924"></a> tile 几何 `TileShape` 在此特化采用 `std::conditional_t<kIsMla, TileShapeMla, TileShapeFmha>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L56)

<a id="type-6543ca6fc5c0aa-365f43"></a> 问题形状类型 `ProblemShapeType` 在此特化采用 `std::conditional_t<kIsVarlen, ProblemShapeVarlen, ProblemShapeRegular>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L70)

<a id="type-6543ca6fc5c0aa-2bee50"></a> 坐标步长 `StrideQ` 在此特化采用 `tuple<int, _1, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L73)

<a id="type-6543ca6fc5c0aa-a730d8"></a> 坐标步长 `StrideK` 在此特化采用 `tuple<int, _1, tuple<tuple<_0, int>, int>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L74)

<a id="type-6543ca6fc5c0aa-bf1d9e"></a> 坐标步长 `StrideV` 在此特化采用 `StrideK`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L75)

<a id="type-6543ca6fc5c0aa-2ee62f"></a> 坐标步长 `StrideO` 在此特化采用 `StrideQ`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L76)

<a id="type-6543ca6fc5c0aa-2223c6"></a> 坐标步长 `StrideLSE` 在此特化采用 `tuple<_1, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L77)

<a id="type-6543ca6fc5c0aa-5381ee"></a> 回写路径 `OrderLoadEpilogue` 在此特化采用 `std::conditional_t<IsOrderLoadEpilogue, true_type, false_type>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L94)

<a id="type-6543ca6fc5c0aa-d91588"></a> 主循环路径 `Mainloop` 在此特化采用 `std::conditional_t<kIsMla, MainloopMla, MainloopFmha>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L120)

<a id="type-93cf2e78f1a76c"></a> **`FwdRunner`**。

<a id="type-93cf2e78f1a76c-1e5061"></a> 元素或操作数表示 `ElementAccumulatorQK` 在此特化采用 `float`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/fmha_cutlass_sm100.cuh#L44)

<a id="type-93cf2e78f1a76c-18aee8"></a> 元素或操作数表示 `ElementAccumulatorPV` 在此特化采用 `float`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/fmha_cutlass_sm100.cuh#L45)

<a id="type-93cf2e78f1a76c-d9fb23"></a> 问题形状类型 `ProblemShapeVarlen` 在此特化采用 `tuple<VariableLength, VariableLength, int, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/fmha_cutlass_sm100.cuh#L49)

<a id="type-93cf2e78f1a76c-7746f2"></a> 坐标步长 `StrideQ` 在此特化采用 `tuple<int, _1, tuple<int, int>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/fmha_cutlass_sm100.cuh#L52)

<a id="type-93cf2e78f1a76c-9349ff"></a> 坐标步长 `StrideK` 在此特化采用 `tuple<int, _1, tuple<_0, int>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/fmha_cutlass_sm100.cuh#L53)

<a id="type-93cf2e78f1a76c-50a4bc"></a> 坐标步长 `StrideV` 在此特化采用 `tuple<_1, int, tuple<_0, int>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/fmha_cutlass_sm100.cuh#L54)

<a id="type-93cf2e78f1a76c-4343c7"></a> 坐标步长 `StrideO` 在此特化采用 `tuple<int, _1, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/fmha_cutlass_sm100.cuh#L56)

<a id="type-93cf2e78f1a76c-295243"></a> 坐标步长 `StrideLSE` 在此特化采用 `tuple<int, tuple<_1, int>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/fmha_cutlass_sm100.cuh#L58)

<a id="type-93cf2e78f1a76c-81bb47"></a> 回写路径 `Epilogue` 在此特化采用 `fmha::collective::Sm100FmhaFwdEpilogueTmaWarpspecialized< ElementOut, ElementAccumulatorPV, typename Mainloop::TileShapePV>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/fmha_cutlass_sm100.cuh#L63)

<a id="type-ba4373dfb5c7db"></a> **`MLA`**。

<a id="type-ba4373dfb5c7db-1c261c"></a> 最终 kernel 类型 `KernelArguments` 随 `Kernel` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/device/sm100_mla.hpp#L80)

<a id="type-ba4373dfb5c7db-3d7247"></a> 最终 kernel 类型 `KernelParams` 随 `Kernel` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/device/sm100_mla.hpp#L86)

<a id="type-16cc44ff1e882d"></a> **`MLA`**。

<a id="type-16cc44ff1e882d-1c261c"></a> 最终 kernel 类型 `KernelArguments` 随 `Kernel` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/device/sm100_mla.hpp#L72)

<a id="type-16cc44ff1e882d-3d7247"></a> 最终 kernel 类型 `KernelParams` 随 `Kernel` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/device/sm100_mla.hpp#L78)

<a id="type-bf901976b6b7a5"></a> **`Sm100FmhaBwdKernelTmaWarpSpecialized`**。

<a id="type-bf901976b6b7a5-b6fb98"></a> tile 几何 `TileShapeQ` 在此特化采用 `decltype(get<0>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L63)

<a id="type-bf901976b6b7a5-b2358e"></a> tile 几何 `TileShapeK` 在此特化采用 `decltype(get<1>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L65)

<a id="type-bf901976b6b7a5-8878cb"></a> tile 几何 `TileShapeDQK` 在此特化采用 `decltype(get<2>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L67)

<a id="type-bf901976b6b7a5-c19b97"></a> tile 几何 `TileShapeDVO` 在此特化采用 `decltype(get<2>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L68)

<a id="type-bf901976b6b7a5-b5cf54"></a> `TensorStrideContiguousK` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<Stride<int,int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L122)

<a id="type-bf901976b6b7a5-e68b5b"></a> `TensorStrideContiguousMN` 的步幅描述在该实例绑定为 `Stride<_1, int, Stride<Stride<int,int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L123)

<a id="type-bf901976b6b7a5-247973"></a> `TensorStrideContiguousK_GQA` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<Stride<_0,int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L124)

<a id="type-bf901976b6b7a5-4ac636"></a> `TensorStrideContiguousMN_GQA` 的步幅描述在该实例绑定为 `Stride<_1, int, Stride<Stride<_0,int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L125)

<a id="type-bf901976b6b7a5-9e782b"></a> tile 几何 `TileShapeKQ` 随 `CollectiveMmaKQ` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L136)

<a id="type-bf901976b6b7a5-8a0388"></a> 矩阵乘加路径 `TiledMmaKQ` 随 `CollectiveMmaKQ` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L137)

<a id="type-bf901976b6b7a5-721d24"></a> tile 几何 `TileShapeVDO` 随 `CollectiveMmaVDO` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L148)

<a id="type-bf901976b6b7a5-aba2b3"></a> 矩阵乘加路径 `TiledMmaVDO` 随 `CollectiveMmaVDO` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L149)

<a id="type-bf901976b6b7a5-0d8511"></a> tile 几何 `TileShapePDO` 随 `CollectiveMmaPDO` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L161)

<a id="type-bf901976b6b7a5-06b9cf"></a> 矩阵乘加路径 `TiledMmaPDO` 在此特化采用 `decltype(to_tiled_mma_sm100_ts(typename CollectiveMmaPDO::TiledMma{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L162)

<a id="type-bf901976b6b7a5-9cad25"></a> tile 几何 `TileShapeDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L174)

<a id="type-bf901976b6b7a5-cb21bf"></a> 矩阵乘加路径 `TiledMmaDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L175)

<a id="type-bf901976b6b7a5-8b43b4"></a> tile 几何 `TileShapeDSK` 随 `CollectiveMmaDSK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L187)

<a id="type-bf901976b6b7a5-3fbd50"></a> 矩阵乘加路径 `TiledMmaDSK` 随 `CollectiveMmaDSK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L188)

<a id="type-bf901976b6b7a5-f54ad4"></a> 矩阵乘加路径 `PipelineLoadMmaQ` 在此特化采用 `PipelineTmaUmmaAsync<2, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L192)

<a id="type-bf901976b6b7a5-53267e"></a> 矩阵乘加路径 `PipelineLoadMmaDO` 在此特化采用 `PipelineTmaUmmaAsync<1, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L193)

<a id="type-bf901976b6b7a5-0f2e0f"></a> 矩阵乘加路径 `PipelineMmaComputeS` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L196)

<a id="type-bf901976b6b7a5-264214"></a> 矩阵乘加路径 `PipelineMmaComputeDP` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L197)

<a id="type-bf901976b6b7a5-177333"></a> 矩阵乘加路径 `PipelineMmaReduceDQ` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L198)

<a id="type-bf901976b6b7a5-14c00c"></a> 矩阵乘加路径 `PipelineComputeMmaP` 在此特化采用 `PipelineUmmaConsumerAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L199)

<a id="type-bf901976b6b7a5-24ab08"></a> 矩阵乘加路径 `PipelineComputeMmaDS` 在此特化采用 `PipelineUmmaConsumerAsync<kStagesComputeSmem>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L200)

<a id="type-bf901976b6b7a5-107649"></a> 矩阵乘加路径 `PipelineMmaComputeDKDV` 在此特化采用 `PipelineUmmaAsync<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L201)

<a id="type-bf901976b6b7a5-d5cad7"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(restage(typename CollectiveMmaKQ::SmemLayoutA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L223)

<a id="type-bf901976b6b7a5-c0d68f"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(restage(typename CollectiveMmaVDO::SmemLayoutA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L224)

<a id="type-bf901976b6b7a5-eaad5d"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(restage(typename CollectiveMmaKQ::SmemLayoutB{}, _2{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L225)

<a id="type-bf901976b6b7a5-864663"></a> 共享内存映射 `SmemLayoutDO` 在此特化采用 `decltype(restage(typename CollectiveMmaVDO::SmemLayoutB{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L226)

<a id="type-bf901976b6b7a5-3219fc"></a> 共享内存映射 `SmemLayoutDS` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L227)

<a id="type-bf901976b6b7a5-916295"></a> `SmemLayoutLSE` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L228)

<a id="type-bf901976b6b7a5-65e53e"></a> `SmemLayoutSumOdO` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L229)

<a id="type-bf901976b6b7a5-971944"></a> 共享内存映射 `SmemLayoutQT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutB{}, _2{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L231)

<a id="type-bf901976b6b7a5-244a64"></a> 共享内存映射 `SmemLayoutKT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L232)

<a id="type-bf901976b6b7a5-e0b844"></a> 共享内存映射 `SmemLayoutDST` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L233)

<a id="type-bf901976b6b7a5-7e3db3"></a> 共享内存映射 `SmemLayoutDOT` 在此特化采用 `decltype(restage(typename CollectiveMmaPDO::SmemLayoutB{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L234)

<a id="type-bf901976b6b7a5-0a0724"></a> tile 几何 `TileShapeDQ` 在此特化采用 `_32`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L236)

<a id="type-bf901976b6b7a5-1854c3"></a> `SmemShapeDQ` 的形状在该实例绑定为 `Shape<TileShapeQ, TileShapeDQ, Int<kStagesReduceTmaStore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L240)

<a id="type-bf901976b6b7a5-814369"></a> 共享内存映射 `SmemLayoutDQ` 在此特化采用 `decltype(tile_to_shape(SmemAtomDQ{}, SmemShapeDQ{}, Step<_2, _1, _3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L241)

<a id="type-bf901976b6b7a5-bf71ae"></a> 坐标步长 `TensorStride` 在此特化采用 `TensorStrideContiguousK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L282)

<a id="type-bf901976b6b7a5-4274d9"></a> 坐标步长 `TensorStride_GQA` 在此特化采用 `TensorStrideContiguousK_GQA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L283)

<a id="type-bf901976b6b7a5-933c8d"></a> `RowTensorStride` 的步幅描述在该实例绑定为 `Stride<_1, Stride<Stride<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L284)

<a id="type-7b42807fbc3510"></a> **`Sm100FmhaBwdKernelTmaWarpSpecialized`**。

<a id="type-7b42807fbc3510-b6fb98"></a> tile 几何 `TileShapeQ` 在此特化采用 `decltype(get<0>(TileShape{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L64)

<a id="type-7b42807fbc3510-b2358e"></a> tile 几何 `TileShapeK` 在此特化采用 `decltype(get<1>(TileShape{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L66)

<a id="type-7b42807fbc3510-8878cb"></a> tile 几何 `TileShapeDQK` 在此特化采用 `decltype(get<2>(TileShape{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L68)

<a id="type-7b42807fbc3510-c19b97"></a> tile 几何 `TileShapeDVO` 在此特化采用 `decltype(get<2>(TileShape{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L69)

<a id="type-7b42807fbc3510-66d07a"></a> `TensorStrideContiguousK` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<int, int>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L123)

<a id="type-7b42807fbc3510-b141b8"></a> `TensorStrideContiguousMN` 的步幅描述在该实例绑定为 `Stride<_1, int, Stride<int, int>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L124)

<a id="type-7b42807fbc3510-9e782b"></a> tile 几何 `TileShapeKQ` 随 `CollectiveMmaKQ` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L135)

<a id="type-7b42807fbc3510-8a0388"></a> 矩阵乘加路径 `TiledMmaKQ` 随 `CollectiveMmaKQ` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L136)

<a id="type-7b42807fbc3510-721d24"></a> tile 几何 `TileShapeVDO` 随 `CollectiveMmaVDO` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L147)

<a id="type-7b42807fbc3510-aba2b3"></a> 矩阵乘加路径 `TiledMmaVDO` 随 `CollectiveMmaVDO` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L148)

<a id="type-7b42807fbc3510-0d8511"></a> tile 几何 `TileShapePDO` 随 `CollectiveMmaPDO` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L160)

<a id="type-7b42807fbc3510-06b9cf"></a> 矩阵乘加路径 `TiledMmaPDO` 在此特化采用 `decltype(to_tiled_mma_sm100_ts(typename CollectiveMmaPDO::TiledMma{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L161)

<a id="type-7b42807fbc3510-9cad25"></a> tile 几何 `TileShapeDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L173)

<a id="type-7b42807fbc3510-cb21bf"></a> 矩阵乘加路径 `TiledMmaDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L174)

<a id="type-7b42807fbc3510-8b43b4"></a> tile 几何 `TileShapeDSK` 随 `CollectiveMmaDSK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L186)

<a id="type-7b42807fbc3510-3fbd50"></a> 矩阵乘加路径 `TiledMmaDSK` 随 `CollectiveMmaDSK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L187)

<a id="type-7b42807fbc3510-f54ad4"></a> 矩阵乘加路径 `PipelineLoadMmaQ` 在此特化采用 `PipelineTmaUmmaAsync<2, ClusterShape>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L191)

<a id="type-7b42807fbc3510-53267e"></a> 矩阵乘加路径 `PipelineLoadMmaDO` 在此特化采用 `PipelineTmaUmmaAsync<1, ClusterShape>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L192)

<a id="type-7b42807fbc3510-0f2e0f"></a> 矩阵乘加路径 `PipelineMmaComputeS` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L195)

<a id="type-7b42807fbc3510-264214"></a> 矩阵乘加路径 `PipelineMmaComputeDP` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L196)

<a id="type-7b42807fbc3510-177333"></a> 矩阵乘加路径 `PipelineMmaReduceDQ` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L197)

<a id="type-7b42807fbc3510-14c00c"></a> 矩阵乘加路径 `PipelineComputeMmaP` 在此特化采用 `PipelineUmmaConsumerAsync<1>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L198)

<a id="type-7b42807fbc3510-24ab08"></a> 矩阵乘加路径 `PipelineComputeMmaDS` 在此特化采用 `PipelineUmmaConsumerAsync<kStagesComputeSmem>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L199)

<a id="type-7b42807fbc3510-107649"></a> 矩阵乘加路径 `PipelineMmaComputeDKDV` 在此特化采用 `PipelineUmmaAsync<2>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L200)

<a id="type-7b42807fbc3510-d5cad7"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(restage(typename CollectiveMmaKQ::SmemLayoutA{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L222)

<a id="type-7b42807fbc3510-c0d68f"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(restage(typename CollectiveMmaVDO::SmemLayoutA{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L223)

<a id="type-7b42807fbc3510-eaad5d"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(restage(typename CollectiveMmaKQ::SmemLayoutB{}, _2{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L224)

<a id="type-7b42807fbc3510-864663"></a> 共享内存映射 `SmemLayoutDO` 在此特化采用 `decltype(restage(typename CollectiveMmaVDO::SmemLayoutB{}, _1{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L225)

<a id="type-7b42807fbc3510-3219fc"></a> 共享内存映射 `SmemLayoutDS` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L226)

<a id="type-7b42807fbc3510-916295"></a> `SmemLayoutLSE` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L227)

<a id="type-7b42807fbc3510-65e53e"></a> `SmemLayoutSumOdO` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L228)

<a id="type-7b42807fbc3510-971944"></a> 共享内存映射 `SmemLayoutQT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutB{}, _2{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L230)

<a id="type-7b42807fbc3510-244a64"></a> 共享内存映射 `SmemLayoutKT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutB{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L231)

<a id="type-7b42807fbc3510-e0b844"></a> 共享内存映射 `SmemLayoutDST` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L232)

<a id="type-7b42807fbc3510-7e3db3"></a> 共享内存映射 `SmemLayoutDOT` 在此特化采用 `decltype(restage(typename CollectiveMmaPDO::SmemLayoutB{}, _1{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L233)

<a id="type-7b42807fbc3510-0a0724"></a> tile 几何 `TileShapeDQ` 在此特化采用 `_32`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L235)

<a id="type-7b42807fbc3510-1854c3"></a> `SmemShapeDQ` 的形状在该实例绑定为 `Shape<TileShapeQ, TileShapeDQ, Int<kStagesReduceTmaStore>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L239)

<a id="type-7b42807fbc3510-814369"></a> 共享内存映射 `SmemLayoutDQ` 在此特化采用 `decltype(tile_to_shape(SmemAtomDQ{}, SmemShapeDQ{}, Step<_2, _1, _3>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L240)

<a id="type-7b42807fbc3510-bf71ae"></a> 坐标步长 `TensorStride` 在此特化采用 `TensorStrideContiguousK`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L281)

<a id="type-7b42807fbc3510-9ab915"></a> `RowTensorStride` 的步幅描述在该实例绑定为 `Stride<_1, Stride<int, int>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L282)

<a id="type-ff4108e9319f1d"></a> **`Sm100FmhaBwdKernelTmaWarpSpecialized`**。

<a id="type-ff4108e9319f1d-b6fb98"></a> tile 几何 `TileShapeQ` 在此特化采用 `decltype(get<0>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L63)

<a id="type-ff4108e9319f1d-b2358e"></a> tile 几何 `TileShapeK` 在此特化采用 `decltype(get<1>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L65)

<a id="type-ff4108e9319f1d-8878cb"></a> tile 几何 `TileShapeDQK` 在此特化采用 `decltype(get<2>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L67)

<a id="type-ff4108e9319f1d-c19b97"></a> tile 几何 `TileShapeDVO` 在此特化采用 `decltype(get<2>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L68)

<a id="type-ff4108e9319f1d-b5cf54"></a> `TensorStrideContiguousK` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<Stride<int,int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L122)

<a id="type-ff4108e9319f1d-e68b5b"></a> `TensorStrideContiguousMN` 的步幅描述在该实例绑定为 `Stride<_1, int, Stride<Stride<int,int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L123)

<a id="type-ff4108e9319f1d-247973"></a> `TensorStrideContiguousK_GQA` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<Stride<_0,int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L124)

<a id="type-ff4108e9319f1d-4ac636"></a> `TensorStrideContiguousMN_GQA` 的步幅描述在该实例绑定为 `Stride<_1, int, Stride<Stride<_0,int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L125)

<a id="type-ff4108e9319f1d-9e782b"></a> tile 几何 `TileShapeKQ` 随 `CollectiveMmaKQ` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L136)

<a id="type-ff4108e9319f1d-8a0388"></a> 矩阵乘加路径 `TiledMmaKQ` 随 `CollectiveMmaKQ` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L137)

<a id="type-ff4108e9319f1d-721d24"></a> tile 几何 `TileShapeVDO` 随 `CollectiveMmaVDO` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L148)

<a id="type-ff4108e9319f1d-aba2b3"></a> 矩阵乘加路径 `TiledMmaVDO` 随 `CollectiveMmaVDO` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L149)

<a id="type-ff4108e9319f1d-0d8511"></a> tile 几何 `TileShapePDO` 随 `CollectiveMmaPDO` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L161)

<a id="type-ff4108e9319f1d-06b9cf"></a> 矩阵乘加路径 `TiledMmaPDO` 在此特化采用 `decltype(to_tiled_mma_sm100_ts(typename CollectiveMmaPDO::TiledMma{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L162)

<a id="type-ff4108e9319f1d-9cad25"></a> tile 几何 `TileShapeDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L174)

<a id="type-ff4108e9319f1d-cb21bf"></a> 矩阵乘加路径 `TiledMmaDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L175)

<a id="type-ff4108e9319f1d-8b43b4"></a> tile 几何 `TileShapeDSK` 随 `CollectiveMmaDSK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L187)

<a id="type-ff4108e9319f1d-3fbd50"></a> 矩阵乘加路径 `TiledMmaDSK` 随 `CollectiveMmaDSK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L188)

<a id="type-ff4108e9319f1d-f54ad4"></a> 矩阵乘加路径 `PipelineLoadMmaQ` 在此特化采用 `PipelineTmaUmmaAsync<2, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L192)

<a id="type-ff4108e9319f1d-53267e"></a> 矩阵乘加路径 `PipelineLoadMmaDO` 在此特化采用 `PipelineTmaUmmaAsync<1, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L193)

<a id="type-ff4108e9319f1d-0f2e0f"></a> 矩阵乘加路径 `PipelineMmaComputeS` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L196)

<a id="type-ff4108e9319f1d-264214"></a> 矩阵乘加路径 `PipelineMmaComputeDP` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L197)

<a id="type-ff4108e9319f1d-177333"></a> 矩阵乘加路径 `PipelineMmaReduceDQ` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L198)

<a id="type-ff4108e9319f1d-14c00c"></a> 矩阵乘加路径 `PipelineComputeMmaP` 在此特化采用 `PipelineUmmaConsumerAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L199)

<a id="type-ff4108e9319f1d-24ab08"></a> 矩阵乘加路径 `PipelineComputeMmaDS` 在此特化采用 `PipelineUmmaConsumerAsync<kStagesComputeSmem>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L200)

<a id="type-ff4108e9319f1d-107649"></a> 矩阵乘加路径 `PipelineMmaComputeDKDV` 在此特化采用 `PipelineUmmaAsync<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L201)

<a id="type-ff4108e9319f1d-d5cad7"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(restage(typename CollectiveMmaKQ::SmemLayoutA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L223)

<a id="type-ff4108e9319f1d-c0d68f"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(restage(typename CollectiveMmaVDO::SmemLayoutA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L224)

<a id="type-ff4108e9319f1d-eaad5d"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(restage(typename CollectiveMmaKQ::SmemLayoutB{}, _2{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L225)

<a id="type-ff4108e9319f1d-864663"></a> 共享内存映射 `SmemLayoutDO` 在此特化采用 `decltype(restage(typename CollectiveMmaVDO::SmemLayoutB{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L226)

<a id="type-ff4108e9319f1d-3219fc"></a> 共享内存映射 `SmemLayoutDS` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L227)

<a id="type-ff4108e9319f1d-916295"></a> `SmemLayoutLSE` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L228)

<a id="type-ff4108e9319f1d-65e53e"></a> `SmemLayoutSumOdO` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L229)

<a id="type-ff4108e9319f1d-971944"></a> 共享内存映射 `SmemLayoutQT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutB{}, _2{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L231)

<a id="type-ff4108e9319f1d-244a64"></a> 共享内存映射 `SmemLayoutKT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L232)

<a id="type-ff4108e9319f1d-e0b844"></a> 共享内存映射 `SmemLayoutDST` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L233)

<a id="type-ff4108e9319f1d-7e3db3"></a> 共享内存映射 `SmemLayoutDOT` 在此特化采用 `decltype(restage(typename CollectiveMmaPDO::SmemLayoutB{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L234)

<a id="type-ff4108e9319f1d-0a0724"></a> tile 几何 `TileShapeDQ` 在此特化采用 `_32`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L236)

<a id="type-ff4108e9319f1d-1854c3"></a> `SmemShapeDQ` 的形状在该实例绑定为 `Shape<TileShapeQ, TileShapeDQ, Int<kStagesReduceTmaStore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L240)

<a id="type-ff4108e9319f1d-814369"></a> 共享内存映射 `SmemLayoutDQ` 在此特化采用 `decltype(tile_to_shape(SmemAtomDQ{}, SmemShapeDQ{}, Step<_2, _1, _3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L241)

<a id="type-ff4108e9319f1d-bf71ae"></a> 坐标步长 `TensorStride` 在此特化采用 `TensorStrideContiguousK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L282)

<a id="type-ff4108e9319f1d-4274d9"></a> 坐标步长 `TensorStride_GQA` 在此特化采用 `TensorStrideContiguousK_GQA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L283)

<a id="type-ff4108e9319f1d-933c8d"></a> `RowTensorStride` 的步幅描述在该实例绑定为 `Stride<_1, Stride<Stride<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L284)

<a id="type-d466ec8613cef4"></a> **`Sm100FmhaBwdKernelTmaWarpSpecialized`**。

<a id="type-d466ec8613cef4-b6fb98"></a> tile 几何 `TileShapeQ` 在此特化采用 `decltype(get<0>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L63)

<a id="type-d466ec8613cef4-b2358e"></a> tile 几何 `TileShapeK` 在此特化采用 `decltype(get<1>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L65)

<a id="type-d466ec8613cef4-8878cb"></a> tile 几何 `TileShapeDQK` 在此特化采用 `decltype(get<2>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L67)

<a id="type-d466ec8613cef4-c19b97"></a> tile 几何 `TileShapeDVO` 在此特化采用 `decltype(get<2>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L68)

<a id="type-d466ec8613cef4-b5cf54"></a> `TensorStrideContiguousK` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<Stride<int,int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L122)

<a id="type-d466ec8613cef4-e68b5b"></a> `TensorStrideContiguousMN` 的步幅描述在该实例绑定为 `Stride<_1, int, Stride<Stride<int,int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L123)

<a id="type-d466ec8613cef4-247973"></a> `TensorStrideContiguousK_GQA` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<Stride<_0,int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L124)

<a id="type-d466ec8613cef4-4ac636"></a> `TensorStrideContiguousMN_GQA` 的步幅描述在该实例绑定为 `Stride<_1, int, Stride<Stride<_0,int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L125)

<a id="type-d466ec8613cef4-9e782b"></a> tile 几何 `TileShapeKQ` 随 `CollectiveMmaKQ` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L136)

<a id="type-d466ec8613cef4-8a0388"></a> 矩阵乘加路径 `TiledMmaKQ` 随 `CollectiveMmaKQ` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L137)

<a id="type-d466ec8613cef4-721d24"></a> tile 几何 `TileShapeVDO` 随 `CollectiveMmaVDO` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L148)

<a id="type-d466ec8613cef4-aba2b3"></a> 矩阵乘加路径 `TiledMmaVDO` 随 `CollectiveMmaVDO` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L149)

<a id="type-d466ec8613cef4-0d8511"></a> tile 几何 `TileShapePDO` 随 `CollectiveMmaPDO` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L161)

<a id="type-d466ec8613cef4-06b9cf"></a> 矩阵乘加路径 `TiledMmaPDO` 在此特化采用 `decltype(to_tiled_mma_sm100_ts(typename CollectiveMmaPDO::TiledMma{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L162)

<a id="type-d466ec8613cef4-9cad25"></a> tile 几何 `TileShapeDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L174)

<a id="type-d466ec8613cef4-cb21bf"></a> 矩阵乘加路径 `TiledMmaDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L175)

<a id="type-d466ec8613cef4-8b43b4"></a> tile 几何 `TileShapeDSK` 随 `CollectiveMmaDSK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L187)

<a id="type-d466ec8613cef4-3fbd50"></a> 矩阵乘加路径 `TiledMmaDSK` 随 `CollectiveMmaDSK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L188)

<a id="type-d466ec8613cef4-f54ad4"></a> 矩阵乘加路径 `PipelineLoadMmaQ` 在此特化采用 `PipelineTmaUmmaAsync<2, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L192)

<a id="type-d466ec8613cef4-53267e"></a> 矩阵乘加路径 `PipelineLoadMmaDO` 在此特化采用 `PipelineTmaUmmaAsync<1, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L193)

<a id="type-d466ec8613cef4-0f2e0f"></a> 矩阵乘加路径 `PipelineMmaComputeS` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L196)

<a id="type-d466ec8613cef4-264214"></a> 矩阵乘加路径 `PipelineMmaComputeDP` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L197)

<a id="type-d466ec8613cef4-177333"></a> 矩阵乘加路径 `PipelineMmaReduceDQ` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L198)

<a id="type-d466ec8613cef4-14c00c"></a> 矩阵乘加路径 `PipelineComputeMmaP` 在此特化采用 `PipelineUmmaConsumerAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L199)

<a id="type-d466ec8613cef4-24ab08"></a> 矩阵乘加路径 `PipelineComputeMmaDS` 在此特化采用 `PipelineUmmaConsumerAsync<kStagesComputeSmem>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L200)

<a id="type-d466ec8613cef4-107649"></a> 矩阵乘加路径 `PipelineMmaComputeDKDV` 在此特化采用 `PipelineUmmaAsync<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L201)

<a id="type-d466ec8613cef4-d5cad7"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(restage(typename CollectiveMmaKQ::SmemLayoutA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L223)

<a id="type-d466ec8613cef4-c0d68f"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(restage(typename CollectiveMmaVDO::SmemLayoutA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L224)

<a id="type-d466ec8613cef4-eaad5d"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(restage(typename CollectiveMmaKQ::SmemLayoutB{}, _2{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L225)

<a id="type-d466ec8613cef4-864663"></a> 共享内存映射 `SmemLayoutDO` 在此特化采用 `decltype(restage(typename CollectiveMmaVDO::SmemLayoutB{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L226)

<a id="type-d466ec8613cef4-3219fc"></a> 共享内存映射 `SmemLayoutDS` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L227)

<a id="type-d466ec8613cef4-916295"></a> `SmemLayoutLSE` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L228)

<a id="type-d466ec8613cef4-65e53e"></a> `SmemLayoutSumOdO` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L229)

<a id="type-d466ec8613cef4-971944"></a> 共享内存映射 `SmemLayoutQT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutB{}, _2{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L231)

<a id="type-d466ec8613cef4-244a64"></a> 共享内存映射 `SmemLayoutKT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L232)

<a id="type-d466ec8613cef4-e0b844"></a> 共享内存映射 `SmemLayoutDST` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L233)

<a id="type-d466ec8613cef4-7e3db3"></a> 共享内存映射 `SmemLayoutDOT` 在此特化采用 `decltype(restage(typename CollectiveMmaPDO::SmemLayoutB{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L234)

<a id="type-d466ec8613cef4-0a0724"></a> tile 几何 `TileShapeDQ` 在此特化采用 `_32`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L236)

<a id="type-d466ec8613cef4-1854c3"></a> `SmemShapeDQ` 的形状在该实例绑定为 `Shape<TileShapeQ, TileShapeDQ, Int<kStagesReduceTmaStore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L240)

<a id="type-d466ec8613cef4-814369"></a> 共享内存映射 `SmemLayoutDQ` 在此特化采用 `decltype(tile_to_shape(SmemAtomDQ{}, SmemShapeDQ{}, Step<_2, _1, _3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L241)

<a id="type-d466ec8613cef4-bf71ae"></a> 坐标步长 `TensorStride` 在此特化采用 `TensorStrideContiguousK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L282)

<a id="type-d466ec8613cef4-4274d9"></a> 坐标步长 `TensorStride_GQA` 在此特化采用 `TensorStrideContiguousK_GQA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L283)

<a id="type-d466ec8613cef4-933c8d"></a> `RowTensorStride` 的步幅描述在该实例绑定为 `Stride<_1, Stride<Stride<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L284)

<a id="type-d69e8b4f0daf98"></a> **`Sm100FmhaBwdKernelTmaWarpSpecialized`**。

<a id="type-d69e8b4f0daf98-b6fb98"></a> tile 几何 `TileShapeQ` 在此特化采用 `decltype(get<0>(TileShape{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L63)

<a id="type-d69e8b4f0daf98-b2358e"></a> tile 几何 `TileShapeK` 在此特化采用 `decltype(get<1>(TileShape{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L65)

<a id="type-d69e8b4f0daf98-8878cb"></a> tile 几何 `TileShapeDQK` 在此特化采用 `decltype(get<2>(TileShape{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L67)

<a id="type-d69e8b4f0daf98-c19b97"></a> tile 几何 `TileShapeDVO` 在此特化采用 `decltype(get<2>(TileShape{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L68)

<a id="type-d69e8b4f0daf98-66d07a"></a> `TensorStrideContiguousK` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<int, int>>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L122)

<a id="type-d69e8b4f0daf98-b141b8"></a> `TensorStrideContiguousMN` 的步幅描述在该实例绑定为 `Stride<_1, int, Stride<int, int>>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L123)

<a id="type-d69e8b4f0daf98-9e782b"></a> tile 几何 `TileShapeKQ` 随 `CollectiveMmaKQ` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L134)

<a id="type-d69e8b4f0daf98-8a0388"></a> 矩阵乘加路径 `TiledMmaKQ` 随 `CollectiveMmaKQ` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L135)

<a id="type-d69e8b4f0daf98-721d24"></a> tile 几何 `TileShapeVDO` 随 `CollectiveMmaVDO` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L146)

<a id="type-d69e8b4f0daf98-aba2b3"></a> 矩阵乘加路径 `TiledMmaVDO` 随 `CollectiveMmaVDO` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L147)

<a id="type-d69e8b4f0daf98-0d8511"></a> tile 几何 `TileShapePDO` 随 `CollectiveMmaPDO` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L159)

<a id="type-d69e8b4f0daf98-06b9cf"></a> 矩阵乘加路径 `TiledMmaPDO` 在此特化采用 `decltype(to_tiled_mma_sm100_ts(typename CollectiveMmaPDO::TiledMma{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L160)

<a id="type-d69e8b4f0daf98-9cad25"></a> tile 几何 `TileShapeDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L172)

<a id="type-d69e8b4f0daf98-cb21bf"></a> 矩阵乘加路径 `TiledMmaDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L173)

<a id="type-d69e8b4f0daf98-8b43b4"></a> tile 几何 `TileShapeDSK` 随 `CollectiveMmaDSK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L185)

<a id="type-d69e8b4f0daf98-3fbd50"></a> 矩阵乘加路径 `TiledMmaDSK` 随 `CollectiveMmaDSK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L186)

<a id="type-d69e8b4f0daf98-f54ad4"></a> 矩阵乘加路径 `PipelineLoadMmaQ` 在此特化采用 `PipelineTmaUmmaAsync<2, ClusterShape>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L190)

<a id="type-d69e8b4f0daf98-53267e"></a> 矩阵乘加路径 `PipelineLoadMmaDO` 在此特化采用 `PipelineTmaUmmaAsync<1, ClusterShape>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L191)

<a id="type-d69e8b4f0daf98-0f2e0f"></a> 矩阵乘加路径 `PipelineMmaComputeS` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L194)

<a id="type-d69e8b4f0daf98-264214"></a> 矩阵乘加路径 `PipelineMmaComputeDP` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L195)

<a id="type-d69e8b4f0daf98-177333"></a> 矩阵乘加路径 `PipelineMmaReduceDQ` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L196)

<a id="type-d69e8b4f0daf98-14c00c"></a> 矩阵乘加路径 `PipelineComputeMmaP` 在此特化采用 `PipelineUmmaConsumerAsync<1>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L197)

<a id="type-d69e8b4f0daf98-24ab08"></a> 矩阵乘加路径 `PipelineComputeMmaDS` 在此特化采用 `PipelineUmmaConsumerAsync<kStagesComputeSmem>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L198)

<a id="type-d69e8b4f0daf98-107649"></a> 矩阵乘加路径 `PipelineMmaComputeDKDV` 在此特化采用 `PipelineUmmaAsync<2>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L199)

<a id="type-d69e8b4f0daf98-d5cad7"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(restage(typename CollectiveMmaKQ::SmemLayoutA{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L221)

<a id="type-d69e8b4f0daf98-c0d68f"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(restage(typename CollectiveMmaVDO::SmemLayoutA{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L222)

<a id="type-d69e8b4f0daf98-eaad5d"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(restage(typename CollectiveMmaKQ::SmemLayoutB{}, _2{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L223)

<a id="type-d69e8b4f0daf98-864663"></a> 共享内存映射 `SmemLayoutDO` 在此特化采用 `decltype(restage(typename CollectiveMmaVDO::SmemLayoutB{}, _1{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L224)

<a id="type-d69e8b4f0daf98-3219fc"></a> 共享内存映射 `SmemLayoutDS` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L225)

<a id="type-d69e8b4f0daf98-916295"></a> `SmemLayoutLSE` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L226)

<a id="type-d69e8b4f0daf98-65e53e"></a> `SmemLayoutSumOdO` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L227)

<a id="type-d69e8b4f0daf98-971944"></a> 共享内存映射 `SmemLayoutQT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutB{}, _2{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L229)

<a id="type-d69e8b4f0daf98-244a64"></a> 共享内存映射 `SmemLayoutKT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutB{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L230)

<a id="type-d69e8b4f0daf98-e0b844"></a> 共享内存映射 `SmemLayoutDST` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L231)

<a id="type-d69e8b4f0daf98-7e3db3"></a> 共享内存映射 `SmemLayoutDOT` 在此特化采用 `decltype(restage(typename CollectiveMmaPDO::SmemLayoutB{}, _1{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L232)

<a id="type-d69e8b4f0daf98-0a0724"></a> tile 几何 `TileShapeDQ` 在此特化采用 `_32`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L234)

<a id="type-d69e8b4f0daf98-1854c3"></a> `SmemShapeDQ` 的形状在该实例绑定为 `Shape<TileShapeQ, TileShapeDQ, Int<kStagesReduceTmaStore>>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L238)

<a id="type-d69e8b4f0daf98-814369"></a> 共享内存映射 `SmemLayoutDQ` 在此特化采用 `decltype(tile_to_shape(SmemAtomDQ{}, SmemShapeDQ{}, Step<_2, _1, _3>{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L239)

<a id="type-d69e8b4f0daf98-bf71ae"></a> 坐标步长 `TensorStride` 在此特化采用 `TensorStrideContiguousK`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L280)

<a id="type-d69e8b4f0daf98-9ab915"></a> `RowTensorStride` 的步幅描述在该实例绑定为 `Stride<_1, Stride<int, int>>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L281)

<a id="type-b816f5979180e6"></a> **`Sm100FmhaBwdMlaKernelTmaWarpSpecialized`**。

<a id="type-b816f5979180e6-b6fb98"></a> tile 几何 `TileShapeQ` 在此特化采用 `decltype(get<0>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L63)

<a id="type-b816f5979180e6-b2358e"></a> tile 几何 `TileShapeK` 在此特化采用 `decltype(get<1>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L64)

<a id="type-b816f5979180e6-8878cb"></a> tile 几何 `TileShapeDQK` 在此特化采用 `decltype(get<2>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L65)

<a id="type-b816f5979180e6-14aeb0"></a> tile 几何 `TileShapeDVO` 在此特化采用 `decltype(get<3>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L66)

<a id="type-b816f5979180e6-66d07a"></a> `TensorStrideContiguousK` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L123)

<a id="type-b816f5979180e6-b141b8"></a> `TensorStrideContiguousMN` 的步幅描述在该实例绑定为 `Stride<_1, int, Stride<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L124)

<a id="type-b816f5979180e6-7f67c4"></a> tile 几何 `TileShapeQK` 随 `CollectiveMmaQK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L135)

<a id="type-b816f5979180e6-430d8d"></a> 矩阵乘加路径 `TiledMmaQK` 随 `CollectiveMmaQK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L136)

<a id="type-b816f5979180e6-25969f"></a> tile 几何 `TileShapeDOV` 随 `CollectiveMmaDOV` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L147)

<a id="type-b816f5979180e6-7b95c6"></a> 矩阵乘加路径 `TiledMmaDOV` 随 `CollectiveMmaDOV` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L148)

<a id="type-b816f5979180e6-0d8511"></a> tile 几何 `TileShapePDO` 随 `CollectiveMmaPDO` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L160)

<a id="type-b816f5979180e6-2d69d1"></a> 矩阵乘加路径 `TiledMmaPDO` 随 `CollectiveMmaPDO` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L161)

<a id="type-b816f5979180e6-9cad25"></a> tile 几何 `TileShapeDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L173)

<a id="type-b816f5979180e6-cb21bf"></a> 矩阵乘加路径 `TiledMmaDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L174)

<a id="type-b816f5979180e6-8b43b4"></a> tile 几何 `TileShapeDSK` 随 `CollectiveMmaDSK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L186)

<a id="type-b816f5979180e6-3fbd50"></a> 矩阵乘加路径 `TiledMmaDSK` 随 `CollectiveMmaDSK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L187)

<a id="type-b816f5979180e6-f54ad4"></a> 矩阵乘加路径 `PipelineLoadMmaQ` 在此特化采用 `PipelineTmaUmmaAsync<2, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L191)

<a id="type-b816f5979180e6-53267e"></a> 矩阵乘加路径 `PipelineLoadMmaDO` 在此特化采用 `PipelineTmaUmmaAsync<1, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L192)

<a id="type-b816f5979180e6-0f2e0f"></a> 矩阵乘加路径 `PipelineMmaComputeS` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L195)

<a id="type-b816f5979180e6-264214"></a> 矩阵乘加路径 `PipelineMmaComputeDP` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L196)

<a id="type-b816f5979180e6-177333"></a> 矩阵乘加路径 `PipelineMmaReduceDQ` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L197)

<a id="type-b816f5979180e6-14c00c"></a> 矩阵乘加路径 `PipelineComputeMmaP` 在此特化采用 `PipelineUmmaConsumerAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L198)

<a id="type-b816f5979180e6-24ab08"></a> 矩阵乘加路径 `PipelineComputeMmaDS` 在此特化采用 `PipelineUmmaConsumerAsync<kStagesComputeSmem>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L199)

<a id="type-b816f5979180e6-107649"></a> 矩阵乘加路径 `PipelineMmaComputeDKDV` 在此特化采用 `PipelineUmmaAsync<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L200)

<a id="type-b816f5979180e6-a14099"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(restage(typename CollectiveMmaQK::SmemLayoutB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L222)

<a id="type-b816f5979180e6-0cbba9"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(restage(typename CollectiveMmaDOV::SmemLayoutB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L223)

<a id="type-b816f5979180e6-c82757"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(restage(typename CollectiveMmaQK::SmemLayoutA{}, _2{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L224)

<a id="type-b816f5979180e6-25bb21"></a> 共享内存映射 `SmemLayoutDO` 在此特化采用 `decltype(restage(typename CollectiveMmaDOV::SmemLayoutA{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L225)

<a id="type-b816f5979180e6-3219fc"></a> 共享内存映射 `SmemLayoutDS` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L226)

<a id="type-b816f5979180e6-916295"></a> `SmemLayoutLSE` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L227)

<a id="type-b816f5979180e6-65e53e"></a> `SmemLayoutSumOdO` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L228)

<a id="type-b816f5979180e6-971944"></a> 共享内存映射 `SmemLayoutQT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutB{}, _2{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L230)

<a id="type-b816f5979180e6-244a64"></a> 共享内存映射 `SmemLayoutKT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L231)

<a id="type-b816f5979180e6-e0b844"></a> 共享内存映射 `SmemLayoutDST` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L232)

<a id="type-b816f5979180e6-7e3db3"></a> 共享内存映射 `SmemLayoutDOT` 在此特化采用 `decltype(restage(typename CollectiveMmaPDO::SmemLayoutB{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L233)

<a id="type-b816f5979180e6-3e904b"></a> 共享内存映射 `SmemLayoutP` 在此特化采用 `decltype(restage(typename CollectiveMmaPDO::SmemLayoutA{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L234)

<a id="type-b816f5979180e6-ae4c91"></a> 共享内存映射 `SmemLayoutPT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutA{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L235)

<a id="type-b816f5979180e6-0a0724"></a> tile 几何 `TileShapeDQ` 在此特化采用 `_32`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L237)

<a id="type-b816f5979180e6-1854c3"></a> `SmemShapeDQ` 的形状在该实例绑定为 `Shape<TileShapeQ, TileShapeDQ, Int<kStagesReduceTmaStore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L241)

<a id="type-b816f5979180e6-814369"></a> 共享内存映射 `SmemLayoutDQ` 在此特化采用 `decltype(tile_to_shape(SmemAtomDQ{}, SmemShapeDQ{}, Step<_2, _1, _3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L242)

<a id="type-b816f5979180e6-bf71ae"></a> 坐标步长 `TensorStride` 在此特化采用 `TensorStrideContiguousK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L287)

<a id="type-b816f5979180e6-9ab915"></a> `RowTensorStride` 的步幅描述在该实例绑定为 `Stride<_1, Stride<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L288)

<a id="type-25bc155c8ec6a8"></a> **`Sm100FmhaBwdMlaKernelTmaWarpSpecialized`**。

<a id="type-25bc155c8ec6a8-b6fb98"></a> tile 几何 `TileShapeQ` 在此特化采用 `decltype(get<0>(TileShape{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L64)

<a id="type-25bc155c8ec6a8-b2358e"></a> tile 几何 `TileShapeK` 在此特化采用 `decltype(get<1>(TileShape{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L65)

<a id="type-25bc155c8ec6a8-8878cb"></a> tile 几何 `TileShapeDQK` 在此特化采用 `decltype(get<2>(TileShape{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L66)

<a id="type-25bc155c8ec6a8-14aeb0"></a> tile 几何 `TileShapeDVO` 在此特化采用 `decltype(get<3>(TileShape{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L67)

<a id="type-25bc155c8ec6a8-66d07a"></a> `TensorStrideContiguousK` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<int, int>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L124)

<a id="type-25bc155c8ec6a8-b141b8"></a> `TensorStrideContiguousMN` 的步幅描述在该实例绑定为 `Stride<_1, int, Stride<int, int>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L125)

<a id="type-25bc155c8ec6a8-7f67c4"></a> tile 几何 `TileShapeQK` 随 `CollectiveMmaQK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L136)

<a id="type-25bc155c8ec6a8-430d8d"></a> 矩阵乘加路径 `TiledMmaQK` 随 `CollectiveMmaQK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L137)

<a id="type-25bc155c8ec6a8-25969f"></a> tile 几何 `TileShapeDOV` 随 `CollectiveMmaDOV` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L148)

<a id="type-25bc155c8ec6a8-7b95c6"></a> 矩阵乘加路径 `TiledMmaDOV` 随 `CollectiveMmaDOV` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L149)

<a id="type-25bc155c8ec6a8-0d8511"></a> tile 几何 `TileShapePDO` 随 `CollectiveMmaPDO` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L161)

<a id="type-25bc155c8ec6a8-2d69d1"></a> 矩阵乘加路径 `TiledMmaPDO` 随 `CollectiveMmaPDO` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L162)

<a id="type-25bc155c8ec6a8-9cad25"></a> tile 几何 `TileShapeDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L174)

<a id="type-25bc155c8ec6a8-cb21bf"></a> 矩阵乘加路径 `TiledMmaDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L175)

<a id="type-25bc155c8ec6a8-8b43b4"></a> tile 几何 `TileShapeDSK` 随 `CollectiveMmaDSK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L187)

<a id="type-25bc155c8ec6a8-3fbd50"></a> 矩阵乘加路径 `TiledMmaDSK` 随 `CollectiveMmaDSK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L188)

<a id="type-25bc155c8ec6a8-f54ad4"></a> 矩阵乘加路径 `PipelineLoadMmaQ` 在此特化采用 `PipelineTmaUmmaAsync<2, ClusterShape>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L192)

<a id="type-25bc155c8ec6a8-53267e"></a> 矩阵乘加路径 `PipelineLoadMmaDO` 在此特化采用 `PipelineTmaUmmaAsync<1, ClusterShape>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L193)

<a id="type-25bc155c8ec6a8-0f2e0f"></a> 矩阵乘加路径 `PipelineMmaComputeS` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L196)

<a id="type-25bc155c8ec6a8-264214"></a> 矩阵乘加路径 `PipelineMmaComputeDP` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L197)

<a id="type-25bc155c8ec6a8-177333"></a> 矩阵乘加路径 `PipelineMmaReduceDQ` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L198)

<a id="type-25bc155c8ec6a8-14c00c"></a> 矩阵乘加路径 `PipelineComputeMmaP` 在此特化采用 `PipelineUmmaConsumerAsync<1>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L199)

<a id="type-25bc155c8ec6a8-24ab08"></a> 矩阵乘加路径 `PipelineComputeMmaDS` 在此特化采用 `PipelineUmmaConsumerAsync<kStagesComputeSmem>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L200)

<a id="type-25bc155c8ec6a8-107649"></a> 矩阵乘加路径 `PipelineMmaComputeDKDV` 在此特化采用 `PipelineUmmaAsync<2>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L201)

<a id="type-25bc155c8ec6a8-a14099"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(restage(typename CollectiveMmaQK::SmemLayoutB{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L223)

<a id="type-25bc155c8ec6a8-0cbba9"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(restage(typename CollectiveMmaDOV::SmemLayoutB{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L224)

<a id="type-25bc155c8ec6a8-c82757"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(restage(typename CollectiveMmaQK::SmemLayoutA{}, _2{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L225)

<a id="type-25bc155c8ec6a8-25bb21"></a> 共享内存映射 `SmemLayoutDO` 在此特化采用 `decltype(restage(typename CollectiveMmaDOV::SmemLayoutA{}, _1{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L226)

<a id="type-25bc155c8ec6a8-3219fc"></a> 共享内存映射 `SmemLayoutDS` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L227)

<a id="type-25bc155c8ec6a8-916295"></a> `SmemLayoutLSE` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L228)

<a id="type-25bc155c8ec6a8-65e53e"></a> `SmemLayoutSumOdO` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L229)

<a id="type-25bc155c8ec6a8-971944"></a> 共享内存映射 `SmemLayoutQT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutB{}, _2{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L231)

<a id="type-25bc155c8ec6a8-244a64"></a> 共享内存映射 `SmemLayoutKT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutB{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L232)

<a id="type-25bc155c8ec6a8-e0b844"></a> 共享内存映射 `SmemLayoutDST` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L233)

<a id="type-25bc155c8ec6a8-7e3db3"></a> 共享内存映射 `SmemLayoutDOT` 在此特化采用 `decltype(restage(typename CollectiveMmaPDO::SmemLayoutB{}, _1{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L234)

<a id="type-25bc155c8ec6a8-3e904b"></a> 共享内存映射 `SmemLayoutP` 在此特化采用 `decltype(restage(typename CollectiveMmaPDO::SmemLayoutA{}, _1{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L235)

<a id="type-25bc155c8ec6a8-ae4c91"></a> 共享内存映射 `SmemLayoutPT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutA{}, _1{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L236)

<a id="type-25bc155c8ec6a8-0a0724"></a> tile 几何 `TileShapeDQ` 在此特化采用 `_32`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L238)

<a id="type-25bc155c8ec6a8-1854c3"></a> `SmemShapeDQ` 的形状在该实例绑定为 `Shape<TileShapeQ, TileShapeDQ, Int<kStagesReduceTmaStore>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L242)

<a id="type-25bc155c8ec6a8-814369"></a> 共享内存映射 `SmemLayoutDQ` 在此特化采用 `decltype(tile_to_shape(SmemAtomDQ{}, SmemShapeDQ{}, Step<_2, _1, _3>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L243)

<a id="type-25bc155c8ec6a8-bf71ae"></a> 坐标步长 `TensorStride` 在此特化采用 `TensorStrideContiguousK`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L288)

<a id="type-25bc155c8ec6a8-9ab915"></a> `RowTensorStride` 的步幅描述在该实例绑定为 `Stride<_1, Stride<int, int>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L289)

<a id="type-c1d83f76426417"></a> **`Sm100FmhaBwdMlaKernelTmaWarpSpecialized`**。

<a id="type-c1d83f76426417-b6fb98"></a> tile 几何 `TileShapeQ` 在此特化采用 `decltype(get<0>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L63)

<a id="type-c1d83f76426417-b2358e"></a> tile 几何 `TileShapeK` 在此特化采用 `decltype(get<1>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L64)

<a id="type-c1d83f76426417-8878cb"></a> tile 几何 `TileShapeDQK` 在此特化采用 `decltype(get<2>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L65)

<a id="type-c1d83f76426417-14aeb0"></a> tile 几何 `TileShapeDVO` 在此特化采用 `decltype(get<3>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L66)

<a id="type-c1d83f76426417-66d07a"></a> `TensorStrideContiguousK` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L123)

<a id="type-c1d83f76426417-b141b8"></a> `TensorStrideContiguousMN` 的步幅描述在该实例绑定为 `Stride<_1, int, Stride<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L124)

<a id="type-c1d83f76426417-7f67c4"></a> tile 几何 `TileShapeQK` 随 `CollectiveMmaQK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L135)

<a id="type-c1d83f76426417-430d8d"></a> 矩阵乘加路径 `TiledMmaQK` 随 `CollectiveMmaQK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L136)

<a id="type-c1d83f76426417-25969f"></a> tile 几何 `TileShapeDOV` 随 `CollectiveMmaDOV` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L147)

<a id="type-c1d83f76426417-7b95c6"></a> 矩阵乘加路径 `TiledMmaDOV` 随 `CollectiveMmaDOV` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L148)

<a id="type-c1d83f76426417-0d8511"></a> tile 几何 `TileShapePDO` 随 `CollectiveMmaPDO` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L160)

<a id="type-c1d83f76426417-2d69d1"></a> 矩阵乘加路径 `TiledMmaPDO` 随 `CollectiveMmaPDO` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L161)

<a id="type-c1d83f76426417-9cad25"></a> tile 几何 `TileShapeDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L173)

<a id="type-c1d83f76426417-cb21bf"></a> 矩阵乘加路径 `TiledMmaDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L174)

<a id="type-c1d83f76426417-8b43b4"></a> tile 几何 `TileShapeDSK` 随 `CollectiveMmaDSK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L186)

<a id="type-c1d83f76426417-3fbd50"></a> 矩阵乘加路径 `TiledMmaDSK` 随 `CollectiveMmaDSK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L187)

<a id="type-c1d83f76426417-f54ad4"></a> 矩阵乘加路径 `PipelineLoadMmaQ` 在此特化采用 `PipelineTmaUmmaAsync<2, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L191)

<a id="type-c1d83f76426417-53267e"></a> 矩阵乘加路径 `PipelineLoadMmaDO` 在此特化采用 `PipelineTmaUmmaAsync<1, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L192)

<a id="type-c1d83f76426417-0f2e0f"></a> 矩阵乘加路径 `PipelineMmaComputeS` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L195)

<a id="type-c1d83f76426417-264214"></a> 矩阵乘加路径 `PipelineMmaComputeDP` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L196)

<a id="type-c1d83f76426417-177333"></a> 矩阵乘加路径 `PipelineMmaReduceDQ` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L197)

<a id="type-c1d83f76426417-14c00c"></a> 矩阵乘加路径 `PipelineComputeMmaP` 在此特化采用 `PipelineUmmaConsumerAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L198)

<a id="type-c1d83f76426417-24ab08"></a> 矩阵乘加路径 `PipelineComputeMmaDS` 在此特化采用 `PipelineUmmaConsumerAsync<kStagesComputeSmem>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L199)

<a id="type-c1d83f76426417-107649"></a> 矩阵乘加路径 `PipelineMmaComputeDKDV` 在此特化采用 `PipelineUmmaAsync<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L200)

<a id="type-c1d83f76426417-a14099"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(restage(typename CollectiveMmaQK::SmemLayoutB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L222)

<a id="type-c1d83f76426417-0cbba9"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(restage(typename CollectiveMmaDOV::SmemLayoutB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L223)

<a id="type-c1d83f76426417-c82757"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(restage(typename CollectiveMmaQK::SmemLayoutA{}, _2{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L224)

<a id="type-c1d83f76426417-25bb21"></a> 共享内存映射 `SmemLayoutDO` 在此特化采用 `decltype(restage(typename CollectiveMmaDOV::SmemLayoutA{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L225)

<a id="type-c1d83f76426417-3219fc"></a> 共享内存映射 `SmemLayoutDS` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L226)

<a id="type-c1d83f76426417-916295"></a> `SmemLayoutLSE` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L227)

<a id="type-c1d83f76426417-65e53e"></a> `SmemLayoutSumOdO` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L228)

<a id="type-c1d83f76426417-971944"></a> 共享内存映射 `SmemLayoutQT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutB{}, _2{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L230)

<a id="type-c1d83f76426417-244a64"></a> 共享内存映射 `SmemLayoutKT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L231)

<a id="type-c1d83f76426417-e0b844"></a> 共享内存映射 `SmemLayoutDST` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L232)

<a id="type-c1d83f76426417-7e3db3"></a> 共享内存映射 `SmemLayoutDOT` 在此特化采用 `decltype(restage(typename CollectiveMmaPDO::SmemLayoutB{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L233)

<a id="type-c1d83f76426417-3e904b"></a> 共享内存映射 `SmemLayoutP` 在此特化采用 `decltype(restage(typename CollectiveMmaPDO::SmemLayoutA{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L234)

<a id="type-c1d83f76426417-ae4c91"></a> 共享内存映射 `SmemLayoutPT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutA{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L235)

<a id="type-c1d83f76426417-0a0724"></a> tile 几何 `TileShapeDQ` 在此特化采用 `_32`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L237)

<a id="type-c1d83f76426417-1854c3"></a> `SmemShapeDQ` 的形状在该实例绑定为 `Shape<TileShapeQ, TileShapeDQ, Int<kStagesReduceTmaStore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L241)

<a id="type-c1d83f76426417-814369"></a> 共享内存映射 `SmemLayoutDQ` 在此特化采用 `decltype(tile_to_shape(SmemAtomDQ{}, SmemShapeDQ{}, Step<_2, _1, _3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L242)

<a id="type-c1d83f76426417-bf71ae"></a> 坐标步长 `TensorStride` 在此特化采用 `TensorStrideContiguousK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L287)

<a id="type-c1d83f76426417-9ab915"></a> `RowTensorStride` 的步幅描述在该实例绑定为 `Stride<_1, Stride<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L288)

<a id="type-29e7796d82cddb"></a> **`Sm100FmhaBwdMlaKernelTmaWarpSpecialized`**。

<a id="type-29e7796d82cddb-b6fb98"></a> tile 几何 `TileShapeQ` 在此特化采用 `decltype(get<0>(TileShape{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L63)

<a id="type-29e7796d82cddb-b2358e"></a> tile 几何 `TileShapeK` 在此特化采用 `decltype(get<1>(TileShape{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L64)

<a id="type-29e7796d82cddb-8878cb"></a> tile 几何 `TileShapeDQK` 在此特化采用 `decltype(get<2>(TileShape{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L65)

<a id="type-29e7796d82cddb-14aeb0"></a> tile 几何 `TileShapeDVO` 在此特化采用 `decltype(get<3>(TileShape{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L66)

<a id="type-29e7796d82cddb-66d07a"></a> `TensorStrideContiguousK` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<int, int>>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L123)

<a id="type-29e7796d82cddb-b141b8"></a> `TensorStrideContiguousMN` 的步幅描述在该实例绑定为 `Stride<_1, int, Stride<int, int>>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L124)

<a id="type-29e7796d82cddb-7f67c4"></a> tile 几何 `TileShapeQK` 随 `CollectiveMmaQK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L135)

<a id="type-29e7796d82cddb-430d8d"></a> 矩阵乘加路径 `TiledMmaQK` 随 `CollectiveMmaQK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L136)

<a id="type-29e7796d82cddb-25969f"></a> tile 几何 `TileShapeDOV` 随 `CollectiveMmaDOV` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L147)

<a id="type-29e7796d82cddb-7b95c6"></a> 矩阵乘加路径 `TiledMmaDOV` 随 `CollectiveMmaDOV` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L148)

<a id="type-29e7796d82cddb-0d8511"></a> tile 几何 `TileShapePDO` 随 `CollectiveMmaPDO` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L160)

<a id="type-29e7796d82cddb-2d69d1"></a> 矩阵乘加路径 `TiledMmaPDO` 随 `CollectiveMmaPDO` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L161)

<a id="type-29e7796d82cddb-9cad25"></a> tile 几何 `TileShapeDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L173)

<a id="type-29e7796d82cddb-cb21bf"></a> 矩阵乘加路径 `TiledMmaDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L174)

<a id="type-29e7796d82cddb-8b43b4"></a> tile 几何 `TileShapeDSK` 随 `CollectiveMmaDSK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L186)

<a id="type-29e7796d82cddb-3fbd50"></a> 矩阵乘加路径 `TiledMmaDSK` 随 `CollectiveMmaDSK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L187)

<a id="type-29e7796d82cddb-f54ad4"></a> 矩阵乘加路径 `PipelineLoadMmaQ` 在此特化采用 `PipelineTmaUmmaAsync<2, ClusterShape>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L191)

<a id="type-29e7796d82cddb-53267e"></a> 矩阵乘加路径 `PipelineLoadMmaDO` 在此特化采用 `PipelineTmaUmmaAsync<1, ClusterShape>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L192)

<a id="type-29e7796d82cddb-0f2e0f"></a> 矩阵乘加路径 `PipelineMmaComputeS` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L195)

<a id="type-29e7796d82cddb-264214"></a> 矩阵乘加路径 `PipelineMmaComputeDP` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L196)

<a id="type-29e7796d82cddb-177333"></a> 矩阵乘加路径 `PipelineMmaReduceDQ` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L197)

<a id="type-29e7796d82cddb-14c00c"></a> 矩阵乘加路径 `PipelineComputeMmaP` 在此特化采用 `PipelineUmmaConsumerAsync<1>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L198)

<a id="type-29e7796d82cddb-24ab08"></a> 矩阵乘加路径 `PipelineComputeMmaDS` 在此特化采用 `PipelineUmmaConsumerAsync<kStagesComputeSmem>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L199)

<a id="type-29e7796d82cddb-107649"></a> 矩阵乘加路径 `PipelineMmaComputeDKDV` 在此特化采用 `PipelineUmmaAsync<2>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L200)

<a id="type-29e7796d82cddb-a14099"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(restage(typename CollectiveMmaQK::SmemLayoutB{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L222)

<a id="type-29e7796d82cddb-0cbba9"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(restage(typename CollectiveMmaDOV::SmemLayoutB{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L223)

<a id="type-29e7796d82cddb-c82757"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(restage(typename CollectiveMmaQK::SmemLayoutA{}, _2{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L224)

<a id="type-29e7796d82cddb-25bb21"></a> 共享内存映射 `SmemLayoutDO` 在此特化采用 `decltype(restage(typename CollectiveMmaDOV::SmemLayoutA{}, _1{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L225)

<a id="type-29e7796d82cddb-3219fc"></a> 共享内存映射 `SmemLayoutDS` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L226)

<a id="type-29e7796d82cddb-916295"></a> `SmemLayoutLSE` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L227)

<a id="type-29e7796d82cddb-65e53e"></a> `SmemLayoutSumOdO` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L228)

<a id="type-29e7796d82cddb-971944"></a> 共享内存映射 `SmemLayoutQT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutB{}, _2{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L230)

<a id="type-29e7796d82cddb-244a64"></a> 共享内存映射 `SmemLayoutKT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutB{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L231)

<a id="type-29e7796d82cddb-e0b844"></a> 共享内存映射 `SmemLayoutDST` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L232)

<a id="type-29e7796d82cddb-7e3db3"></a> 共享内存映射 `SmemLayoutDOT` 在此特化采用 `decltype(restage(typename CollectiveMmaPDO::SmemLayoutB{}, _1{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L233)

<a id="type-29e7796d82cddb-3e904b"></a> 共享内存映射 `SmemLayoutP` 在此特化采用 `decltype(restage(typename CollectiveMmaPDO::SmemLayoutA{}, _1{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L234)

<a id="type-29e7796d82cddb-ae4c91"></a> 共享内存映射 `SmemLayoutPT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutA{}, _1{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L235)

<a id="type-29e7796d82cddb-0a0724"></a> tile 几何 `TileShapeDQ` 在此特化采用 `_32`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L237)

<a id="type-29e7796d82cddb-1854c3"></a> `SmemShapeDQ` 的形状在该实例绑定为 `Shape<TileShapeQ, TileShapeDQ, Int<kStagesReduceTmaStore>>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L241)

<a id="type-29e7796d82cddb-814369"></a> 共享内存映射 `SmemLayoutDQ` 在此特化采用 `decltype(tile_to_shape(SmemAtomDQ{}, SmemShapeDQ{}, Step<_2, _1, _3>{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L242)

<a id="type-29e7796d82cddb-bf71ae"></a> 坐标步长 `TensorStride` 在此特化采用 `TensorStrideContiguousK`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L287)

<a id="type-29e7796d82cddb-9ab915"></a> `RowTensorStride` 的步幅描述在该实例绑定为 `Stride<_1, Stride<int, int>>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L288)

<a id="type-4de98ec4864801"></a> **`Sm100FmhaBwdMlaKernelTmaWarpSpecialized`**。

<a id="type-4de98ec4864801-b6fb98"></a> tile 几何 `TileShapeQ` 在此特化采用 `decltype(get<0>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L63)

<a id="type-4de98ec4864801-b2358e"></a> tile 几何 `TileShapeK` 在此特化采用 `decltype(get<1>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L64)

<a id="type-4de98ec4864801-8878cb"></a> tile 几何 `TileShapeDQK` 在此特化采用 `decltype(get<2>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L65)

<a id="type-4de98ec4864801-14aeb0"></a> tile 几何 `TileShapeDVO` 在此特化采用 `decltype(get<3>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L66)

<a id="type-4de98ec4864801-66d07a"></a> `TensorStrideContiguousK` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L123)

<a id="type-4de98ec4864801-b141b8"></a> `TensorStrideContiguousMN` 的步幅描述在该实例绑定为 `Stride<_1, int, Stride<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L124)

<a id="type-4de98ec4864801-7f67c4"></a> tile 几何 `TileShapeQK` 随 `CollectiveMmaQK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L135)

<a id="type-4de98ec4864801-430d8d"></a> 矩阵乘加路径 `TiledMmaQK` 随 `CollectiveMmaQK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L136)

<a id="type-4de98ec4864801-25969f"></a> tile 几何 `TileShapeDOV` 随 `CollectiveMmaDOV` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L147)

<a id="type-4de98ec4864801-7b95c6"></a> 矩阵乘加路径 `TiledMmaDOV` 随 `CollectiveMmaDOV` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L148)

<a id="type-4de98ec4864801-0d8511"></a> tile 几何 `TileShapePDO` 随 `CollectiveMmaPDO` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L160)

<a id="type-4de98ec4864801-2d69d1"></a> 矩阵乘加路径 `TiledMmaPDO` 随 `CollectiveMmaPDO` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L161)

<a id="type-4de98ec4864801-9cad25"></a> tile 几何 `TileShapeDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L173)

<a id="type-4de98ec4864801-cb21bf"></a> 矩阵乘加路径 `TiledMmaDSQ` 随 `CollectiveMmaDSQ` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L174)

<a id="type-4de98ec4864801-8b43b4"></a> tile 几何 `TileShapeDSK` 随 `CollectiveMmaDSK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L186)

<a id="type-4de98ec4864801-3fbd50"></a> 矩阵乘加路径 `TiledMmaDSK` 随 `CollectiveMmaDSK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L187)

<a id="type-4de98ec4864801-f54ad4"></a> 矩阵乘加路径 `PipelineLoadMmaQ` 在此特化采用 `PipelineTmaUmmaAsync<2, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L191)

<a id="type-4de98ec4864801-53267e"></a> 矩阵乘加路径 `PipelineLoadMmaDO` 在此特化采用 `PipelineTmaUmmaAsync<1, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L192)

<a id="type-4de98ec4864801-0f2e0f"></a> 矩阵乘加路径 `PipelineMmaComputeS` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L195)

<a id="type-4de98ec4864801-264214"></a> 矩阵乘加路径 `PipelineMmaComputeDP` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L196)

<a id="type-4de98ec4864801-177333"></a> 矩阵乘加路径 `PipelineMmaReduceDQ` 在此特化采用 `PipelineUmmaAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L197)

<a id="type-4de98ec4864801-14c00c"></a> 矩阵乘加路径 `PipelineComputeMmaP` 在此特化采用 `PipelineUmmaConsumerAsync<1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L198)

<a id="type-4de98ec4864801-24ab08"></a> 矩阵乘加路径 `PipelineComputeMmaDS` 在此特化采用 `PipelineUmmaConsumerAsync<kStagesComputeSmem>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L199)

<a id="type-4de98ec4864801-107649"></a> 矩阵乘加路径 `PipelineMmaComputeDKDV` 在此特化采用 `PipelineUmmaAsync<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L200)

<a id="type-4de98ec4864801-a14099"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(restage(typename CollectiveMmaQK::SmemLayoutB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L222)

<a id="type-4de98ec4864801-0cbba9"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(restage(typename CollectiveMmaDOV::SmemLayoutB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L223)

<a id="type-4de98ec4864801-c82757"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(restage(typename CollectiveMmaQK::SmemLayoutA{}, _2{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L224)

<a id="type-4de98ec4864801-25bb21"></a> 共享内存映射 `SmemLayoutDO` 在此特化采用 `decltype(restage(typename CollectiveMmaDOV::SmemLayoutA{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L225)

<a id="type-4de98ec4864801-3219fc"></a> 共享内存映射 `SmemLayoutDS` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L226)

<a id="type-4de98ec4864801-916295"></a> `SmemLayoutLSE` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L227)

<a id="type-4de98ec4864801-65e53e"></a> `SmemLayoutSumOdO` 的坐标映射在该实例绑定为 `Layout<Shape<TileShapeQ, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L228)

<a id="type-4de98ec4864801-971944"></a> 共享内存映射 `SmemLayoutQT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutB{}, _2{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L230)

<a id="type-4de98ec4864801-244a64"></a> 共享内存映射 `SmemLayoutKT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L231)

<a id="type-4de98ec4864801-e0b844"></a> 共享内存映射 `SmemLayoutDST` 在此特化采用 `decltype(restage(typename CollectiveMmaDSQ::SmemLayoutA{}, Int<kStagesComputeSmem>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L232)

<a id="type-4de98ec4864801-7e3db3"></a> 共享内存映射 `SmemLayoutDOT` 在此特化采用 `decltype(restage(typename CollectiveMmaPDO::SmemLayoutB{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L233)

<a id="type-4de98ec4864801-3e904b"></a> 共享内存映射 `SmemLayoutP` 在此特化采用 `decltype(restage(typename CollectiveMmaPDO::SmemLayoutA{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L234)

<a id="type-4de98ec4864801-ae4c91"></a> 共享内存映射 `SmemLayoutPT` 在此特化采用 `decltype(restage(typename CollectiveMmaDSK::SmemLayoutA{}, _1{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L235)

<a id="type-4de98ec4864801-0a0724"></a> tile 几何 `TileShapeDQ` 在此特化采用 `_32`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L237)

<a id="type-4de98ec4864801-1854c3"></a> `SmemShapeDQ` 的形状在该实例绑定为 `Shape<TileShapeQ, TileShapeDQ, Int<kStagesReduceTmaStore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L241)

<a id="type-4de98ec4864801-814369"></a> 共享内存映射 `SmemLayoutDQ` 在此特化采用 `decltype(tile_to_shape(SmemAtomDQ{}, SmemShapeDQ{}, Step<_2, _1, _3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L242)

<a id="type-4de98ec4864801-bf71ae"></a> 坐标步长 `TensorStride` 在此特化采用 `TensorStrideContiguousK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L287)

<a id="type-4de98ec4864801-9ab915"></a> `RowTensorStride` 的步幅描述在该实例绑定为 `Stride<_1, Stride<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L288)

<a id="type-18f757bd4b382c"></a> **`Sm100FmhaFwdKernelTmaWarpspecialized::SharedStorage`**。

<a id="type-18f757bd4b382c-aadb58"></a> 回写路径 `MainloopEpilogueStorage` 在此特化采用 `std::conditional_t<IsPersistent, std::conditional_t<IsMla, std::conditional_t<CollectiveMainloop::IsOrderLoadEpilogue, UnionType, StructType>, StructType>, UnionType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L179)

<a id="type-9971de48f1568a"></a> **`Sm100FmhaFwdKernelTmaWarpspecialized::SharedStorage`**。

<a id="type-9971de48f1568a-aadb58"></a> 回写路径 `MainloopEpilogueStorage` 在此特化采用 `std::conditional_t<IsPersistent, std::conditional_t<IsMla, std::conditional_t<CollectiveMainloop::IsOrderLoadEpilogue, UnionType, StructType>, StructType>, UnionType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L179)

<a id="type-c8f056d6790cf9"></a> **`Sm100FmhaFwdKernelTmaWarpspecialized::SharedStorage`**。

<a id="type-c8f056d6790cf9-aadb58"></a> 回写路径 `MainloopEpilogueStorage` 在此特化采用 `std::conditional_t<IsPersistent, std::conditional_t<IsMla, std::conditional_t<CollectiveMainloop::IsOrderLoadEpilogue, UnionType, StructType>, StructType>, UnionType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L179)

<a id="type-a4a4f58ab7079b"></a> **`Sm100FmhaFwdKernelTmaWarpspecialized::SharedStorage`**。

<a id="type-a4a4f58ab7079b-aadb58"></a> 回写路径 `MainloopEpilogueStorage` 在此特化采用 `std::conditional_t<IsPersistent, std::conditional_t<IsMla, std::conditional_t<CollectiveMainloop::IsOrderLoadEpilogue, UnionType, StructType>, StructType>, UnionType>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L180)

<a id="type-5793db2e0e596c"></a> **`Sm100FmhaFwdMainloopTmaWarpspecialized`**。

<a id="type-5793db2e0e596c-f2ef33"></a> tile 几何 `TileShape` 在此特化采用 `decltype(select<0, 1>(TileShapeQK_{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L58)

<a id="type-5793db2e0e596c-697a12"></a> tile 几何 `TileShapeQK` 在此特化采用 `decltype(shape_div(TileShapeQK_{}, ThreadShape{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L59)

<a id="type-5793db2e0e596c-bb2468"></a> tile 几何 `TileShapePV` 在此特化采用 `decltype(shape_div(TileShapePV_{}, ThreadShape{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L60)

<a id="type-5793db2e0e596c-f35cbd"></a> 流水级 `StagesQ` 在此特化采用 `gemm::collective::StageCount<StageCountQ>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L70)

<a id="type-5793db2e0e596c-de5e3d"></a> 流水级 `StagesKV` 在此特化采用 `gemm::collective::StageCount<StageCountKV>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L71)

<a id="type-5793db2e0e596c-88053a"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StageCountQ>{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L90)

<a id="type-5793db2e0e596c-30282f"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L92)

<a id="type-5793db2e0e596c-44c4c1"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L94)

<a id="type-5793db2e0e596c-a69c13"></a> 同步对象 `OrderBarrierSoftmax` 在此特化采用 `OrderedSequenceBarrier< /*stages*/ 1, /*groups*/ 2>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L146)

<a id="type-18a1605a781fd6"></a> **`Sm100FmhaMlaKernelTmaWarpspecialized`**。

<a id="type-18a1605a781fd6-430c84"></a> tile 几何 `TileShapeH` 在此特化采用 `tuple_element_t<0, TileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L84)

<a id="type-18a1605a781fd6-9b92be"></a> tile 几何 `TileShapeS` 在此特化采用 `tuple_element_t<1, TileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L85)

<a id="type-18a1605a781fd6-0fa063"></a> tile 几何 `TileShapeD` 在此特化采用 `tuple_element_t<2, TileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L86)

<a id="type-18a1605a781fd6-db0382"></a> tile 几何 `TileShapeL` 在此特化采用 `tuple_element_t<0, TileShapeD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L88)

<a id="type-18a1605a781fd6-585dbd"></a> tile 几何 `TileShapeR` 在此特化采用 `tuple_element_t<1, TileShapeD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L89)

<a id="type-18a1605a781fd6-894037"></a> `TensorStride` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L93)

<a id="type-18a1605a781fd6-6331c8"></a> `TileShapeQK` 的形状在该实例绑定为 `Shape<TileShapeH, TileShapeS, decltype(TileShapeR{} / _1{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L115)

<a id="type-18a1605a781fd6-430d8d"></a> 矩阵乘加路径 `TiledMmaQK` 随 `CollectiveMmaQK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L129)

<a id="type-18a1605a781fd6-e7ae45"></a> CTA tile `CtaShapeQK` 随 `CollectiveMmaQK` 的关联类型 `CtaShape_MNK` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L130)

<a id="type-18a1605a781fd6-72761d"></a> `TileShapePV` 的形状在该实例绑定为 `Shape<TileShapeH, _256, _32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L133)

<a id="type-18a1605a781fd6-6d880b"></a> 坐标步长 `TransposeTensorStride` 在此特化采用 `decltype(select<1,0,2>(TensorStride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L134)

<a id="type-18a1605a781fd6-5a2c1b"></a> CTA tile `CtaShapePV` 随 `CollectiveMmaPV` 的关联类型 `CtaShape_MNK` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L146)

<a id="type-18a1605a781fd6-1e0b50"></a> 矩阵乘加路径 `TiledMmaPV` 随 `CollectiveMmaPV` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L149)

<a id="type-18a1605a781fd6-eecef3"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<IterationsQK>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L182)

<a id="type-18a1605a781fd6-3c5907"></a> 共享内存映射 `SmemLayoutKC` 随 `CollectiveMmaQK` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L183)

<a id="type-18a1605a781fd6-46bcba"></a> 共享内存映射 `SmemLayoutVC` 随 `CollectiveMmaPV` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L184)

<a id="type-18a1605a781fd6-cf56f2"></a> 共享内存映射 `SmemLayoutP` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutA{}, make_shape(Int<IterationsPV_K>{}, _2{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L185)

<a id="type-18a1605a781fd6-997bfe"></a> 共享内存映射 `SmemLayoutOut` 在此特化采用 `decltype(take<0,2>(typename CollectiveMmaQK::CtaShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L186)

<a id="type-18a1605a781fd6-b39e42"></a> tile 几何 `TileShapeAcc` 在此特化采用 `decltype(take<0,2>(typename CollectiveMmaPV::CtaShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L187)

<a id="type-18a1605a781fd6-76ff84"></a> 全局内存映射 `GmemLayout` 在此特化采用 `decltype(make_layout(Shape<int,int,int>{}, Stride<int64_t, _1, int64_t>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L300)

<a id="type-18a1605a781fd6-d4f258"></a> 共享内存映射 `SmemLayout` 在此特化采用 `decltype(make_layout(TileShapeAcc{}, LayoutRight{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L301)

<a id="type-4bb0f9a8cc1694"></a> **`Sm100FmhaMlaKernelTmaWarpspecialized`**。

<a id="type-4bb0f9a8cc1694-430c84"></a> tile 几何 `TileShapeH` 在此特化采用 `tuple_element_t<0, TileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L84)

<a id="type-4bb0f9a8cc1694-9b92be"></a> tile 几何 `TileShapeS` 在此特化采用 `tuple_element_t<1, TileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L85)

<a id="type-4bb0f9a8cc1694-0fa063"></a> tile 几何 `TileShapeD` 在此特化采用 `tuple_element_t<2, TileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L86)

<a id="type-4bb0f9a8cc1694-db0382"></a> tile 几何 `TileShapeL` 在此特化采用 `tuple_element_t<0, TileShapeD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L88)

<a id="type-4bb0f9a8cc1694-585dbd"></a> tile 几何 `TileShapeR` 在此特化采用 `tuple_element_t<1, TileShapeD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L89)

<a id="type-4bb0f9a8cc1694-894037"></a> `TensorStride` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L93)

<a id="type-4bb0f9a8cc1694-6331c8"></a> `TileShapeQK` 的形状在该实例绑定为 `Shape<TileShapeH, TileShapeS, decltype(TileShapeR{} / _1{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L115)

<a id="type-4bb0f9a8cc1694-430d8d"></a> 矩阵乘加路径 `TiledMmaQK` 随 `CollectiveMmaQK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L129)

<a id="type-4bb0f9a8cc1694-e7ae45"></a> CTA tile `CtaShapeQK` 随 `CollectiveMmaQK` 的关联类型 `CtaShape_MNK` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L130)

<a id="type-4bb0f9a8cc1694-72761d"></a> `TileShapePV` 的形状在该实例绑定为 `Shape<TileShapeH, _256, _32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L133)

<a id="type-4bb0f9a8cc1694-6d880b"></a> 坐标步长 `TransposeTensorStride` 在此特化采用 `decltype(select<1,0,2>(TensorStride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L134)

<a id="type-4bb0f9a8cc1694-5a2c1b"></a> CTA tile `CtaShapePV` 随 `CollectiveMmaPV` 的关联类型 `CtaShape_MNK` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L146)

<a id="type-4bb0f9a8cc1694-1e0b50"></a> 矩阵乘加路径 `TiledMmaPV` 随 `CollectiveMmaPV` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L149)

<a id="type-4bb0f9a8cc1694-eecef3"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<IterationsQK>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L182)

<a id="type-4bb0f9a8cc1694-3c5907"></a> 共享内存映射 `SmemLayoutKC` 随 `CollectiveMmaQK` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L183)

<a id="type-4bb0f9a8cc1694-46bcba"></a> 共享内存映射 `SmemLayoutVC` 随 `CollectiveMmaPV` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L184)

<a id="type-4bb0f9a8cc1694-cf56f2"></a> 共享内存映射 `SmemLayoutP` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutA{}, make_shape(Int<IterationsPV_K>{}, _2{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L185)

<a id="type-4bb0f9a8cc1694-997bfe"></a> 共享内存映射 `SmemLayoutOut` 在此特化采用 `decltype(take<0,2>(typename CollectiveMmaQK::CtaShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L186)

<a id="type-4bb0f9a8cc1694-b39e42"></a> tile 几何 `TileShapeAcc` 在此特化采用 `decltype(take<0,2>(typename CollectiveMmaPV::CtaShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L187)

<a id="type-4bb0f9a8cc1694-76ff84"></a> 全局内存映射 `GmemLayout` 在此特化采用 `decltype(make_layout(Shape<int,int,int>{}, Stride<int64_t, _1, int64_t>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L300)

<a id="type-4bb0f9a8cc1694-d4f258"></a> 共享内存映射 `SmemLayout` 在此特化采用 `decltype(make_layout(TileShapeAcc{}, LayoutRight{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L301)

<a id="type-61220f2e27c8d7"></a> **`Sm100FmhaMlaKernelTmaWarpspecialized`**。

<a id="type-61220f2e27c8d7-430c84"></a> tile 几何 `TileShapeH` 在此特化采用 `tuple_element_t<0, TileShape>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L73)

<a id="type-61220f2e27c8d7-9b92be"></a> tile 几何 `TileShapeS` 在此特化采用 `tuple_element_t<1, TileShape>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L74)

<a id="type-61220f2e27c8d7-0fa063"></a> tile 几何 `TileShapeD` 在此特化采用 `tuple_element_t<2, TileShape>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L75)

<a id="type-61220f2e27c8d7-db0382"></a> tile 几何 `TileShapeL` 在此特化采用 `tuple_element_t<0, TileShapeD>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L77)

<a id="type-61220f2e27c8d7-585dbd"></a> tile 几何 `TileShapeR` 在此特化采用 `tuple_element_t<1, TileShapeD>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L78)

<a id="type-61220f2e27c8d7-894037"></a> `TensorStride` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L82)

<a id="type-61220f2e27c8d7-6331c8"></a> `TileShapeQK` 的形状在该实例绑定为 `Shape<TileShapeH, TileShapeS, decltype(TileShapeR{} / _1{})>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L110)

<a id="type-61220f2e27c8d7-430d8d"></a> 矩阵乘加路径 `TiledMmaQK` 随 `CollectiveMmaQK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L122)

<a id="type-61220f2e27c8d7-e7ae45"></a> CTA tile `CtaShapeQK` 随 `CollectiveMmaQK` 的关联类型 `CtaShape_MNK` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L123)

<a id="type-61220f2e27c8d7-72761d"></a> `TileShapePV` 的形状在该实例绑定为 `Shape<TileShapeH, _256, _32>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L126)

<a id="type-61220f2e27c8d7-b23acf"></a> 坐标步长 `TransposeTensorStride` 在此特化采用 `decltype(select<1, 0, 2>(TensorStride{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L127)

<a id="type-61220f2e27c8d7-5a2c1b"></a> CTA tile `CtaShapePV` 随 `CollectiveMmaPV` 的关联类型 `CtaShape_MNK` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L136)

<a id="type-61220f2e27c8d7-1e0b50"></a> 矩阵乘加路径 `TiledMmaPV` 随 `CollectiveMmaPV` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L139)

<a id="type-61220f2e27c8d7-eecef3"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<IterationsQK>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L176)

<a id="type-61220f2e27c8d7-3c5907"></a> 共享内存映射 `SmemLayoutKC` 随 `CollectiveMmaQK` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L178)

<a id="type-61220f2e27c8d7-46bcba"></a> 共享内存映射 `SmemLayoutVC` 随 `CollectiveMmaPV` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L179)

<a id="type-61220f2e27c8d7-cf56f2"></a> 共享内存映射 `SmemLayoutP` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutA{}, make_shape(Int<IterationsPV_K>{}, _2{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L180)

<a id="type-530d32167f4f1d"></a> **`Sm100FmhaMlaKernelTmaWarpspecialized`**。

<a id="type-530d32167f4f1d-430c84"></a> tile 几何 `TileShapeH` 在此特化采用 `tuple_element_t<0, TileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L84)

<a id="type-530d32167f4f1d-9b92be"></a> tile 几何 `TileShapeS` 在此特化采用 `tuple_element_t<1, TileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L85)

<a id="type-530d32167f4f1d-0fa063"></a> tile 几何 `TileShapeD` 在此特化采用 `tuple_element_t<2, TileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L86)

<a id="type-530d32167f4f1d-db0382"></a> tile 几何 `TileShapeL` 在此特化采用 `tuple_element_t<0, TileShapeD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L88)

<a id="type-530d32167f4f1d-585dbd"></a> tile 几何 `TileShapeR` 在此特化采用 `tuple_element_t<1, TileShapeD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L89)

<a id="type-530d32167f4f1d-894037"></a> `TensorStride` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L93)

<a id="type-530d32167f4f1d-6331c8"></a> `TileShapeQK` 的形状在该实例绑定为 `Shape<TileShapeH, TileShapeS, decltype(TileShapeR{} / _1{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L115)

<a id="type-530d32167f4f1d-430d8d"></a> 矩阵乘加路径 `TiledMmaQK` 随 `CollectiveMmaQK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L129)

<a id="type-530d32167f4f1d-e7ae45"></a> CTA tile `CtaShapeQK` 随 `CollectiveMmaQK` 的关联类型 `CtaShape_MNK` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L130)

<a id="type-530d32167f4f1d-72761d"></a> `TileShapePV` 的形状在该实例绑定为 `Shape<TileShapeH, _256, _32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L133)

<a id="type-530d32167f4f1d-6d880b"></a> 坐标步长 `TransposeTensorStride` 在此特化采用 `decltype(select<1,0,2>(TensorStride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L134)

<a id="type-530d32167f4f1d-5a2c1b"></a> CTA tile `CtaShapePV` 随 `CollectiveMmaPV` 的关联类型 `CtaShape_MNK` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L146)

<a id="type-530d32167f4f1d-1e0b50"></a> 矩阵乘加路径 `TiledMmaPV` 随 `CollectiveMmaPV` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L149)

<a id="type-530d32167f4f1d-eecef3"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<IterationsQK>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L182)

<a id="type-530d32167f4f1d-3c5907"></a> 共享内存映射 `SmemLayoutKC` 随 `CollectiveMmaQK` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L183)

<a id="type-530d32167f4f1d-46bcba"></a> 共享内存映射 `SmemLayoutVC` 随 `CollectiveMmaPV` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L184)

<a id="type-530d32167f4f1d-cf56f2"></a> 共享内存映射 `SmemLayoutP` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutA{}, make_shape(Int<IterationsPV_K>{}, _2{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L185)

<a id="type-530d32167f4f1d-997bfe"></a> 共享内存映射 `SmemLayoutOut` 在此特化采用 `decltype(take<0,2>(typename CollectiveMmaQK::CtaShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L186)

<a id="type-530d32167f4f1d-b39e42"></a> tile 几何 `TileShapeAcc` 在此特化采用 `decltype(take<0,2>(typename CollectiveMmaPV::CtaShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L187)

<a id="type-530d32167f4f1d-76ff84"></a> 全局内存映射 `GmemLayout` 在此特化采用 `decltype(make_layout(Shape<int,int,int>{}, Stride<int64_t, _1, int64_t>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L300)

<a id="type-530d32167f4f1d-d4f258"></a> 共享内存映射 `SmemLayout` 在此特化采用 `decltype(make_layout(TileShapeAcc{}, LayoutRight{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L301)

<a id="type-ef073349f1dc44"></a> **`Sm100FmhaMlaKernelTmaWarpspecialized`**。

<a id="type-ef073349f1dc44-430c84"></a> tile 几何 `TileShapeH` 在此特化采用 `tuple_element_t<0, TileShape>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L73)

<a id="type-ef073349f1dc44-9b92be"></a> tile 几何 `TileShapeS` 在此特化采用 `tuple_element_t<1, TileShape>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L74)

<a id="type-ef073349f1dc44-0fa063"></a> tile 几何 `TileShapeD` 在此特化采用 `tuple_element_t<2, TileShape>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L75)

<a id="type-ef073349f1dc44-db0382"></a> tile 几何 `TileShapeL` 在此特化采用 `tuple_element_t<0, TileShapeD>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L77)

<a id="type-ef073349f1dc44-585dbd"></a> tile 几何 `TileShapeR` 在此特化采用 `tuple_element_t<1, TileShapeD>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L78)

<a id="type-ef073349f1dc44-894037"></a> `TensorStride` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L82)

<a id="type-ef073349f1dc44-6331c8"></a> `TileShapeQK` 的形状在该实例绑定为 `Shape<TileShapeH, TileShapeS, decltype(TileShapeR{} / _1{})>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L110)

<a id="type-ef073349f1dc44-430d8d"></a> 矩阵乘加路径 `TiledMmaQK` 随 `CollectiveMmaQK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L122)

<a id="type-ef073349f1dc44-e7ae45"></a> CTA tile `CtaShapeQK` 随 `CollectiveMmaQK` 的关联类型 `CtaShape_MNK` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L123)

<a id="type-ef073349f1dc44-72761d"></a> `TileShapePV` 的形状在该实例绑定为 `Shape<TileShapeH, _256, _32>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L126)

<a id="type-ef073349f1dc44-b23acf"></a> 坐标步长 `TransposeTensorStride` 在此特化采用 `decltype(select<1, 0, 2>(TensorStride{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L127)

<a id="type-ef073349f1dc44-5a2c1b"></a> CTA tile `CtaShapePV` 随 `CollectiveMmaPV` 的关联类型 `CtaShape_MNK` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L136)

<a id="type-ef073349f1dc44-1e0b50"></a> 矩阵乘加路径 `TiledMmaPV` 随 `CollectiveMmaPV` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L139)

<a id="type-ef073349f1dc44-eecef3"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<IterationsQK>{}))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L176)

<a id="type-ef073349f1dc44-3c5907"></a> 共享内存映射 `SmemLayoutKC` 随 `CollectiveMmaQK` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L178)

<a id="type-ef073349f1dc44-46bcba"></a> 共享内存映射 `SmemLayoutVC` 随 `CollectiveMmaPV` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L179)

<a id="type-ef073349f1dc44-cf56f2"></a> 共享内存映射 `SmemLayoutP` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutA{}, make_shape(Int<IterationsPV_K>{}, _2{})))`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L180)

<a id="type-9188e1cf8f8e5a"></a> **`Sm100FmhaMlaKernelTmaWarpspecialized::epilogue`**。条件 `条件分支 (epilogue_args.ptr_o_acc != nullptr)`。

<a id="type-9188e1cf8f8e5a-00887a"></a> 元素或操作数表示 `ElementOutAcc` 在此特化采用 `ElementAcc`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1710)

<a id="type-d2e92582d0ebbc"></a> **`Sm100FmhaMlaKernelTmaWarpspecialized::epilogue`**。条件 `条件分支 (epilogue_args.ptr_o_acc != nullptr)`。

<a id="type-d2e92582d0ebbc-00887a"></a> 元素或操作数表示 `ElementOutAcc` 在此特化采用 `ElementAcc`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L1710)

<a id="type-33b59e10b986fa"></a> **`Sm100FmhaMlaKernelTmaWarpspecialized::epilogue`**。条件 `条件分支 (split_kv > 1)`。

<a id="type-33b59e10b986fa-00887a"></a> 元素或操作数表示 `ElementOutAcc` 在此特化采用 `ElementAcc`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1845)

<a id="type-8dcedb5d305674"></a> **`Sm100FmhaMlaKernelTmaWarpspecialized::epilogue`**。条件 `条件分支 (split_kv > 1)`。

<a id="type-8dcedb5d305674-00887a"></a> 元素或操作数表示 `ElementOutAcc` 在此特化采用 `ElementAcc`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1844)

<a id="type-270344faf27fd4"></a> **`Sm100FmhaMlaKernelTmaWarpspecialized::epilogue`**。条件 `条件分支 (split_kv > 1)`。

<a id="type-270344faf27fd4-00887a"></a> 元素或操作数表示 `ElementOutAcc` 在此特化采用 `ElementAcc`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1844)

<a id="type-84cc6bc3eab76c"></a> **`Sm100FmhaMlaKernelTmaWarpspecialized::epilogue_reduction`**。

<a id="type-84cc6bc3eab76c-30746e"></a> 回写路径 `EpilogueLinearCombination` 在此特化采用 `epilogue::thread::LinearCombination<ElementOut, 1, ElementAcc, ElementAcc, epilogue::thread::ScaleType::OnlyAlphaScaling>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2027)

<a id="type-b97c9ea00e6d4d"></a> **`Sm100FmhaMlaKernelTmaWarpspecialized::epilogue_reduction`**。

<a id="type-b97c9ea00e6d4d-30746e"></a> 回写路径 `EpilogueLinearCombination` 在此特化采用 `epilogue::thread::LinearCombination<ElementOut, 1, ElementAcc, ElementAcc, epilogue::thread::ScaleType::OnlyAlphaScaling>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2026)

<a id="type-4e57159544d4d5"></a> **`Sm100FmhaMlaKernelTmaWarpspecialized::epilogue_reduction`**。

<a id="type-4e57159544d4d5-30746e"></a> 回写路径 `EpilogueLinearCombination` 在此特化采用 `epilogue::thread::LinearCombination<ElementOut, 1, ElementAcc, ElementAcc, epilogue::thread::ScaleType::OnlyAlphaScaling>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2026)

[返回SM100 attention 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
