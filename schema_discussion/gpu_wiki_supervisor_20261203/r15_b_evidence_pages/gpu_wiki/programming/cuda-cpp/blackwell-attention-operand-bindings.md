# BLACKWELL attention · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-19c6cc555b2667a3"></a> `FwdRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。输出元素采用 `half_t`；tile 调度器采用 `std::conditional_t<kIsPersistent, fmha::kernel::PersistentTileScheduler, fmha::kernel::IndividualTileScheduler>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [77_blackwell_fmha.cu，420 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L420-L434)

<a id="binding-bb2de98cc780c239"></a> `FwdRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)，编译分支 FP8。元素类型采用 `float_e4m3_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [77_blackwell_fmha.cu，413 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L413)

<a id="binding-2041eaead40f4a47"></a> `FwdRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)，编译分支 FP8，前项的 else 分支。元素类型采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [77_blackwell_fmha.cu，415 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L415)

<a id="binding-d5ec2b725d3d1180"></a> `BwdRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。累加元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [77_blackwell_fmha_bwd.cu，410 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L410)

<a id="binding-2c091f1d47beeb4f"></a> `BwdRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)，编译分支 FP8。元素类型采用 `float_e4m3_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [77_blackwell_fmha_bwd.cu，406 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L406)

<a id="binding-84c52a93d06a6705"></a> `BwdRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)，编译分支 FP8，前项的 else 分支。元素类型采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [77_blackwell_fmha_bwd.cu，408 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L408)

<a id="binding-668c490cfe74ebf2"></a> `ExampleRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。元素类型采用 `float_e5m2_t`；累加元素采用 `float`；输出元素采用 `half_t`；问题形状类型采用 `Shape<_1, int, int, Shape<Shape<int, int>, int>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [77_blackwell_fmha_gen.cu，329 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L329-L333)

<a id="binding-30da0eb99e537130"></a> `ExampleRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。元素类型采用 `float_e5m2_t`；累加元素采用 `float`；输出元素采用 `half_t`；问题形状类型采用 `Shape<_1, int, int, Shape<Shape<int, int>, int>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [77_blackwell_fmha_gen.cu，329 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L329-L333)

<a id="binding-e6580d54c557a718"></a> `Runner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。累加元素采用 `float`；输出元素采用 `half_t`；问题形状类型采用 `tuple<TileShapeH, int, TileShapeD, int>`；tile 调度器采用 `std::conditional_t< PersistenceOption::value, Sm100MlaPersistentTileScheduler, Sm100MlaIndividualTileScheduler >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [77_blackwell_mla.cu，288 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/77_blackwell_mla.cu#L288-L302)

<a id="binding-f2fa225c5ce42e77"></a> `Runner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)，编译分支 FP8。元素类型采用 `float_e4m3_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [77_blackwell_mla.cu，281 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/77_blackwell_mla.cu#L281)

<a id="binding-267e29d9230fd986"></a> `Runner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)，编译分支 FP8，编译分支 FP16。元素类型采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [77_blackwell_mla.cu，283 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/77_blackwell_mla.cu#L283)

<a id="binding-a39fb23855aab1dd"></a> `Runner`。编译分支 (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED))。累加元素采用 `float`；输出元素采用 `half_t`；问题形状类型采用 `tuple<TileShapeH, int, TileShapeD, int>`；tile 调度器采用 `std::conditional_t< PersistenceOption::value, Sm100MlaPersistentTileScheduler, Sm100MlaIndividualTileScheduler >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [77_blackwell_mla.cu，292 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L292-L306)

<a id="binding-a8972072cd8505fb"></a> `Runner`。编译分支 (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED))，编译分支 FP8。元素类型采用 `float_e4m3_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [77_blackwell_mla.cu，285 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L285)

<a id="binding-dd85d40201b9dcad"></a> `Runner`。编译分支 (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED))，编译分支 FP8，编译分支 FP16。元素类型采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [77_blackwell_mla.cu，287 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L287)

<a id="binding-99df968989e7d472"></a> `MlaFwdRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。输出元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [77_blackwell_mla_fwd.cu，387 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L387)

<a id="binding-02f6ad393463e490"></a> `MlaFwdRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)，编译分支 FP8。元素类型采用 `float_e4m3_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [77_blackwell_mla_fwd.cu，380 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L380)

<a id="binding-be73c3ecc526760d"></a> `MlaFwdRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)，编译分支 FP8，前项的 else 分支。元素类型采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [77_blackwell_mla_fwd.cu，382 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L382)

<a id="binding-99ec517374e6b255"></a> `FmhaKernelBwdConvert`。目标架构采用 SM90；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_kernel_bwd_convert.hpp，67 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L67-L72)

<a id="binding-5ccb693e049cf20d"></a> `FmhaKernelBwdConvert`。目标架构采用 SM100；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_kernel_bwd_convert.hpp，67 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L67-L72)

<a id="binding-0a06b3b2c8f9cc8a"></a> `FmhaKernelBwdSumOdO`。目标架构采用 SM100；cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fmha_kernel_bwd_sum_OdO.hpp，68 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L68-L73)

<a id="binding-6bd38fc7093690b6"></a> `::fmha_bwd_reference_dK_kernel`。元素类型采用 `typename TensorO::value_type`；累加元素采用 `typename TensorLSE::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_bwd_reference.hpp，139 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/reference/fmha_bwd_reference.hpp#L139-L140)

<a id="binding-01eb5a6cd0674119"></a> `::fmha_bwd_reference_dK_kernel`。元素类型采用 `typename TensorO::value_type`；累加元素采用 `typename TensorLSE::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_bwd_reference.hpp，139 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/fmha_bwd_reference.hpp#L139-L140)

<a id="binding-88af0d541300a5d4"></a> `::fmha_bwd_reference_dQ_kernel`。元素类型采用 `typename TensorO::value_type`；累加元素采用 `typename TensorLSE::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_bwd_reference.hpp，58 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/reference/fmha_bwd_reference.hpp#L58-L59)

<a id="binding-6299aea4ef2f6f86"></a> `::fmha_bwd_reference_dQ_kernel`。元素类型采用 `typename TensorO::value_type`；累加元素采用 `typename TensorLSE::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_bwd_reference.hpp，58 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/fmha_bwd_reference.hpp#L58-L59)

<a id="binding-b27dbc53bc12bc95"></a> `::fmha_bwd_reference_dV_kernel`。元素类型采用 `typename TensorO::value_type`；累加元素采用 `typename TensorLSE::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_bwd_reference.hpp，238 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/reference/fmha_bwd_reference.hpp#L238-L239)

<a id="binding-36b90cf580745179"></a> `::fmha_bwd_reference_dV_kernel`。元素类型采用 `typename TensorO::value_type`；累加元素采用 `typename TensorLSE::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_bwd_reference.hpp，238 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/fmha_bwd_reference.hpp#L238-L239)

<a id="binding-6c5059d3ddb57afa"></a> `::fmha_reference_kernel`。元素类型采用 `typename TensorO::value_type`；累加元素采用 `typename TensorLSE::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_fwd_reference.hpp，56 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/fmha_fwd_reference.hpp#L56-L57)

<a id="binding-2a610ae461c6b4a2"></a> `::fmha_reference_kernel`。元素类型采用 `typename TensorO::value_type`；累加元素采用 `typename TensorLSE::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_fwd_reference.hpp，56 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/reference/fmha_fwd_reference.hpp#L56-L57)

<a id="binding-8efe05ea5a18a5b3"></a> `::fmha_mla_reference_kernel`。元素类型采用 `typename TensorO::value_type`；累加元素采用 `typename TensorLSE::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_mla_reference.hpp，62 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/reference/fmha_mla_reference.hpp#L62-L63)

<a id="binding-dfd84a16b76c215a"></a> `::fmha_mla_reference_kernel`。元素类型采用 `typename TensorO::value_type`；累加元素采用 `typename TensorLSE::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fmha_mla_reference.hpp，62 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/fmha_mla_reference.hpp#L62-L63)

[返回BLACKWELL attention 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-types-guide.md#category-1c09fb176)
