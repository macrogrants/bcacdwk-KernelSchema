# PORTABLE · 目标选择

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-6e5893f77f9879"></a> 编译分支提到 `SM103A`：`#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103A_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L73)

<a id="site-76008901137d9e"></a> 编译分支提到 `SM103F`：`#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L89)

<a id="site-633093ff1d8cbf"></a> 编译分支提到 `SM103F`：`#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L172)

<a id="site-65557b68adab96"></a> 编译分支提到 `SM103`：`#if defined(CUTLASS_ARCH_MMA_SM103_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L208)

<a id="site-c810109e7c7c97"></a> 编译分支提到 `SM103A,SM103F`：`#if (defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED))`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L212)

<a id="site-117a703a7f88cb"></a> 编译分支提到 `SM103A`：`#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103A_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L73)

<a id="site-2bc1c0eabee34b"></a> 编译分支提到 `SM103F`：`#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L89)

<a id="site-23ecbfda7ac2a6"></a> 编译分支提到 `SM103F`：`#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L169)

<a id="site-cbfcdf139f6161"></a> 编译分支提到 `SM103`：`#if defined(CUTLASS_ARCH_MMA_SM103_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L205)

<a id="site-d60b0aeed2dcb7"></a> 编译分支提到 `SM103A`：`#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103A_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L73)

<a id="site-ddc4ba696633c0"></a> 编译分支提到 `SM103F`：`#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L89)

<a id="site-9dee62a4ac9dd4"></a> 编译分支提到 `SM103F`：`#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L177)

<a id="site-a0b2aaffebd842"></a> 编译分支提到 `SM103`：`#if defined(CUTLASS_ARCH_MMA_SM103_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L213)

<a id="site-039526a87ca4c7"></a> 编译分支提到 `SM103A`：`#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103A_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L73)

<a id="site-6eea4cbeb5e70e"></a> 编译分支提到 `SM103F`：`#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L89)

<a id="site-08f13c271516d0"></a> 编译分支提到 `SM103F`：`#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L169)

<a id="site-a421782d99d750"></a> 编译分支提到 `SM103`：`#if defined(CUTLASS_ARCH_MMA_SM103_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L205)

<a id="site-ca947788300f48"></a> 编译分支提到 `SM103A`：`#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103A_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L73)

<a id="site-7d3f01924686ff"></a> 编译分支提到 `SM103F`：`#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L89)

<a id="site-da6d9e4e8fe4ca"></a> 编译分支提到 `SM103F`：`#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L172)

<a id="site-7c5f2129d830fd"></a> 编译分支提到 `SM103`：`#if defined(CUTLASS_ARCH_MMA_SM103_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L208)

<a id="site-2c2418136ff687"></a> 编译分支提到 `SM103A`：`#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103A_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cute/arch/config.hpp#L73)

<a id="site-c174ce290621be"></a> 编译分支提到 `SM103F`：`#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cute/arch/config.hpp#L89)

<a id="site-66a88267f53713"></a> 编译分支提到 `SM103F`：`#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cute/arch/config.hpp#L172)

<a id="site-c6f07dfb1a2bc5"></a> 编译分支提到 `SM103`：`#if defined(CUTLASS_ARCH_MMA_SM103_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cute/arch/config.hpp#L208)

[返回PORTABLE 专题](../cuda-cpp/target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](../cuda-cpp/target-selection-target-evidence-guide.md#category-827dc408d)
