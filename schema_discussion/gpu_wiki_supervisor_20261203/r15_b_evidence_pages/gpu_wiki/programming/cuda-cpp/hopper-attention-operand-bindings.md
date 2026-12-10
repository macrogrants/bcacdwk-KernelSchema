# HOPPER attention · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-fe4035c0ca3c944a"></a> `BwdRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)。元素类型采用 `half_t`；累加元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [88_hopper_fmha.cu，543 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L543-L544)

<a id="binding-3a19b351e756e2f0"></a> `FwdRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)，编译分支 FP8。元素类型采用 `float_e4m3_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [88_hopper_fmha.cu，238 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L238)

<a id="binding-966baba92841f719"></a> `FwdRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)，编译分支 FP8，前项的 else 分支。元素类型采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [88_hopper_fmha.cu，241 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L241)

<a id="binding-0c2ba40a5409ee29"></a> `FmhaBuilder`。tile 调度器采用 `std::conditional_t<kIsPersistent, fmha::kernel::PersistentTileScheduler, fmha::kernel::IndividualTileScheduler>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_kernel_builder.hpp，118 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_builder.hpp#L118)

<a id="binding-682bc86fe537e0e5"></a> `FmhaKernelBwdConvert`。目标架构采用 SM90；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_kernel_bwd_convert.hpp，64 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_convert.hpp#L64-L69)

<a id="binding-13909d0a60603ec8"></a> `FmhaKernelBwdSumOdO`。目标架构采用 SM90；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_kernel_bwd_sum_OdO.hpp，58 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L58-L63)

<a id="binding-802da6742284c814"></a> `FmhaKernelTma`。目标架构采用 SM90；cluster 形状采用 `typename CollectiveMainloop::ClusterShape`；元素类型采用 `typename CollectiveMainloop::Element`；累加元素采用 `typename CollectiveMainloop::ElementAccumulator`；问题形状类型采用 `tuple<int, int, int, int, int>`；tile 调度器采用 `IndividualTileScheduler`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_kernel_tma.hpp，53 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_tma.hpp#L53-L110)

<a id="binding-fbbaec1d3d242212"></a> `FmhaKernelTma`。目标架构采用 SM90；cluster 形状采用 `typename CollectiveMainloop::ClusterShape`；元素类型采用 `typename CollectiveMainloop::Element`；累加元素采用 `typename CollectiveMainloop::ElementAccumulator`；问题形状类型采用 `tuple<int, int, int, int, int>`；tile 调度器采用 `IndividualTileScheduler`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_kernel_tma.hpp，53 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/88_hopper_fmha/kernel/fmha_kernel_tma.hpp#L53-L110)

<a id="binding-0db9a441f4720cc2"></a> `FmhaKernelTmaWarpSpecialized`。目标架构采用 SM90；cluster 形状采用 `typename CollectiveMainloop::ClusterShape`；问题形状类型采用 `tuple<int, int, int, int, int>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_kernel_tma_warpspecialized.hpp，62 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L62-L129)

<a id="binding-1cdf12a6cc7b043f"></a> `FmhaKernelTmaWarpSpecialized`。目标架构采用 SM90；cluster 形状采用 `typename CollectiveMainloop::ClusterShape`；问题形状类型采用 `tuple<int, int, int, int, int>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_kernel_tma_warpspecialized.hpp，62 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L62-L129)

<a id="binding-d1b01fed1017755d"></a> `::fmha_bwd_reference_dK_kernel`。元素类型采用 `typename TensorO::value_type`；累加元素采用 `typename TensorLSE::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_bwd_reference.hpp，116 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/fmha_bwd_reference.hpp#L116-L117)

<a id="binding-df545daf92882a85"></a> `::fmha_bwd_reference_dQ_kernel`。元素类型采用 `typename TensorO::value_type`；累加元素采用 `typename TensorLSE::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_bwd_reference.hpp，55 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/fmha_bwd_reference.hpp#L55-L56)

<a id="binding-cd33c890a8b28f87"></a> `::fmha_bwd_reference_dV_kernel`。元素类型采用 `typename TensorO::value_type`；累加元素采用 `typename TensorLSE::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_bwd_reference.hpp，177 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/fmha_bwd_reference.hpp#L177-L178)

<a id="binding-6377a8f9cdcb6cb6"></a> `::fmha_reference_kernel`。元素类型采用 `typename TensorO::value_type`；累加元素采用 `typename TensorLSE::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_reference.hpp，54 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/fmha_reference.hpp#L54-L55)

<a id="binding-39b3447f5c0018a5"></a> `::run_flash_bwd`。目标架构采用 `std::conditional_t<Arch >= 90, arch::Sm90, arch::Sm80>`；cluster 形状采用 `Shape<_1, Int<1>, _1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [flash_bwd_launch_template.h，36 行起](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L36-L78)

<a id="binding-7536fdee1cd629e2"></a> `::run_flash_fwd_combine`。目标架构采用 `std::conditional_t<Arch >= 90, arch::Sm90, arch::Sm80>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [flash_fwd_combine_launch_template.h，23 行起](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_launch_template.h#L23)

<a id="binding-f68d105f24df119d"></a> `::run_flash_fwd`。目标架构采用 `std::conditional_t<Arch >= 90, arch::Sm90, arch::Sm80>`；cluster 形状采用 `Shape<Int<ClusterM>, _1, _1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [flash_fwd_launch_template.h，37 行起](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_launch_template.h#L37-L52)

<a id="binding-c6b6c3daaddce91c"></a> `SmemTransposeFP8_64x64`。编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_KERNEL_TRAITS_CUH_。元素类型采用 `typename Ktraits::DTypeKV`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [kernel_traits.cuh，99 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L99)

[返回HOPPER attention 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-types-guide.md#category-68531528e)
