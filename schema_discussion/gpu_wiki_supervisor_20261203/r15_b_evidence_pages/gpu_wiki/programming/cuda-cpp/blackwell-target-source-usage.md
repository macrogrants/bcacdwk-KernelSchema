# BLACKWELL · 目标选择

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-282784d891fbd9"></a> 编译分支提到 `SM103`：`#if (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED))`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L267)

<a id="site-82ee914aed0896"></a> 编译分支提到 `SM103`：`#if (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED))`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L803)

[返回BLACKWELL 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-39860143e)
