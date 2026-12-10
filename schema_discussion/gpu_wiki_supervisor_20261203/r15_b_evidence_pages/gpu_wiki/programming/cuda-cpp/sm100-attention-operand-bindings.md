# SM100 attention · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-717ef9141f672dec"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。目标架构采用 SM100；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp，111 行起](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L111-L113)

<a id="binding-5defc52293339ec6"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。目标架构采用 SM100；cluster 形状采用 `conditional_t<kIs2Sm, Shape<_2, _1, _1>, Shape<_1, _1, _1>>`；问题形状类型采用 `Shape<TileShapeH, int, TileShapeD, int>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_mla_tma_warpspecialized.hpp，69 行起](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L69-L81)

<a id="binding-9c90a4bf7a245b5b"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。目标架构采用 SM100；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp，110 行起](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L110-L112)

<a id="binding-a8d820d59c9a6697"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp，73 行起](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L73)

<a id="binding-a7eae9ac0d0acc7a"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized::correction_epilogue`。输出元素采用 `typename TensorO::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp，742 行起](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L742)

<a id="binding-69727638241bdcdb"></a> `::FMHACutlassSM100BwdRun`。条件分支 (scalar_type_in == at::ScalarType::BFloat16 && scalar_type_out == at::ScalarType::BFloat16)。元素类型采用 `bfloat16_t`；输出元素采用 `bfloat16_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_cutlass_bwd_sm100.cu，44 行起](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cu#L44-L45)

<a id="binding-31678fa9d46bc1bb"></a> `BwdRunner`。元素类型采用 `DType`；累加元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_cutlass_bwd_sm100.cuh，71 行起](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L71-L72)

<a id="binding-eda44552196417a3"></a> `::FMHACutlassSM100FwdRun`。条件分支 (scalar_type_in == at::ScalarType::BFloat16 && scalar_type_out == at::ScalarType::BFloat16)。元素类型采用 `bfloat16_t`；输出元素采用 `bfloat16_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_cutlass_fwd_sm100.cu，46 行起](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cu#L46-L47)

<a id="binding-03583d7d17d79c58"></a> `FmhaKernelBwdConvert`。目标架构采用 SM90；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_kernel_bwd_convert.hpp，68 行起](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/fmha_kernel_bwd_convert.hpp#L68-L73)

<a id="binding-6730b8527f16aa44"></a> `FmhaKernelBwdSumOdO`。目标架构采用 SM100；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_kernel_bwd_sum_OdO.hpp，69 行起](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/fmha_kernel_bwd_sum_OdO.hpp#L69-L74)

<a id="binding-c97e60104fff1efe"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。目标架构采用 SM100；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp，111 行起](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L111-L113)

<a id="binding-42f5626fc45dfa6a"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。目标架构采用 SM100；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp，112 行起](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L112-L114)

<a id="binding-6d50c9889fb00e38"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。目标架构采用 SM100；cluster 形状采用 `typename CollectiveMainloop::ClusterShape`；问题形状类型采用 `ProblemShapeIn`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_fwd_kernel_tma_warpspecialized.hpp，139 行起](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L139-L221)

<a id="binding-d416e4bb47a9867b"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。目标架构采用 SM100；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp，110 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L110-L112)

<a id="binding-562b5906ec6b85bd"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。目标架构采用 SM100；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp，110 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L110-L112)

<a id="binding-0d78cfbeaff15e62"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。目标架构采用 SM100；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp，110 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L110-L112)

<a id="binding-618fe657025658c8"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。目标架构采用 SM100；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp，111 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L111-L113)

<a id="binding-0531acb4033acffc"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。目标架构采用 SM100；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp，111 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L111-L113)

<a id="binding-791089a9be1d767d"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。目标架构采用 SM100；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp，111 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L111-L113)

<a id="binding-bd489c815286342c"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。目标架构采用 SM100；cluster 形状采用 `typename CollectiveMainloop::ClusterShape`；问题形状类型采用 `ProblemShapeIn`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_fwd_kernel_tma_warpspecialized.hpp，138 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L138-L220)

<a id="binding-d4b2e6520d96a6be"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。目标架构采用 SM100；cluster 形状采用 `typename CollectiveMainloop::ClusterShape`；问题形状类型采用 `ProblemShapeIn`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_fwd_kernel_tma_warpspecialized.hpp，138 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L138-L220)

<a id="binding-af8cfa74e813c7ee"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。目标架构采用 SM100；cluster 形状采用 `typename CollectiveMainloop::ClusterShape`；问题形状类型采用 `ProblemShapeIn`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_fwd_kernel_tma_warpspecialized.hpp，138 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L138-L220)

<a id="binding-a8e3fc6a9965b04d"></a> `Sm100FmhaGenKernelWarpspecialized`。目标架构采用 SM100；cluster 形状采用 `typename CollectiveMainloop::ClusterShape`；元素类型采用 `typename CollectiveMainloop::Element`；累加元素采用 `typename CollectiveMainloop::ElementAcc`；输出元素采用 `typename CollectiveMainloop::ElementOut`；问题形状类型采用 `decltype(replace<0>(ProblemShapeIn{}, 0))`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_gen_kernel_warpspecialized.hpp，93 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L93-L185)

<a id="binding-52a85d41994d58ff"></a> `Sm100FmhaGenKernelWarpspecialized`。目标架构采用 SM100；cluster 形状采用 `typename CollectiveMainloop::ClusterShape`；元素类型采用 `typename CollectiveMainloop::Element`；累加元素采用 `typename CollectiveMainloop::ElementAcc`；输出元素采用 `typename CollectiveMainloop::ElementOut`；问题形状类型采用 `decltype(replace<0>(ProblemShapeIn{}, 0))`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_gen_kernel_warpspecialized.hpp，93 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L93-L185)

<a id="binding-0d536842c8ab3f96"></a> `Sm100FmhaGenKernelWarpspecialized`。目标架构采用 SM100；cluster 形状采用 `typename CollectiveMainloop::ClusterShape`；元素类型采用 `typename CollectiveMainloop::Element`；累加元素采用 `typename CollectiveMainloop::ElementAcc`；输出元素采用 `typename CollectiveMainloop::ElementOut`；问题形状类型采用 `decltype(replace<0>(ProblemShapeIn{}, 0))`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_gen_kernel_warpspecialized.hpp，93 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L93-L185)

<a id="binding-5d742fd5aba897ad"></a> `Sm100FmhaMlaReductionKernel`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_fmha_mla_reduction.hpp，55 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_reduction.hpp#L55)

<a id="binding-e557a78ac56c424d"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。目标架构采用 SM100；cluster 形状采用 `conditional_t<kIs2Sm, Shape<_2, _1, _1>, Shape<_1, _1, _1>>`；问题形状类型采用 `Shape<TileShapeH, int, TileShapeD, int>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_mla_tma_warpspecialized.hpp，80 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L80-L92)

<a id="binding-0388a05ccaac9f99"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。目标架构采用 SM100；cluster 形状采用 `conditional_t<kIs2Sm, Shape<_2, _1, _1>, Shape<_1, _1, _1>>`；问题形状类型采用 `Shape<TileShapeH, int, TileShapeD, int>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_mla_tma_warpspecialized.hpp，80 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L80-L92)

<a id="binding-349054ece98ba752"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。目标架构采用 SM100；cluster 形状采用 `conditional_t<kIs2Sm, Shape<_2, _1, _1>, Shape<_1, _1, _1>>`；问题形状类型采用 `Shape<TileShapeH, int, TileShapeD, int>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_mla_tma_warpspecialized.hpp，80 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L80-L92)

<a id="binding-86165f1aeaf75b2b"></a> `FwdRunner`。元素类型采用 `DTypeIn`；输出元素采用 `DTypeOut`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_cutlass_sm100.cuh，43 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/fmha_cutlass_sm100.cuh#L43-L46)

<a id="binding-b30ff67545f03ac9"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。目标架构采用 SM100；cluster 形状采用 `typename CollectiveMainloop::ClusterShape`；问题形状类型采用 `ProblemShapeIn`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_fwd_kernel_tma_warpspecialized.hpp，80 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L80-L146)

<a id="binding-93bd596ee67f0a6b"></a> `Sm100FmhaMlaReductionKernel`。目标架构采用 SM100。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_fmha_mla_reduction.hpp，48 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_reduction.hpp#L48)

<a id="binding-bb0fb8b2c60895c0"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。目标架构采用 SM100；cluster 形状采用 `conditional_t<kIs2Sm, Shape<_2, _1, _1>, Shape<_1, _1, _1>>`；问题形状类型采用 `Shape<TileShapeH, int, TileShapeD, int>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm100_fmha_mla_tma_warpspecialized.hpp，69 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L69-L81)

[返回SM100 attention 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-types-guide.md#category-175f8a7c1)
