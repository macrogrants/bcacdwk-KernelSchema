# PORTABLE · 目标选择（2）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-4e2f323c973b5c"></a> 编译分支提到 `SM103F`：`#if (!defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) && CUDA_ARCH_FAMILY(1030))`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/arch/config.h#L190)

<a id="site-f62b00bd92216f"></a> 编译分支提到 `SM103,__CUDA_ARCH__ == 1030`：`#if (!defined(CUTLASS_ARCH_MMA_SM103_ENABLED) && defined(__CUDA_ARCH__) && __CUDA_ARCH__ == 1030)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/config.h#L178)

<a id="site-e1be446bc406e9"></a> 编译分支提到 `SM103A,SM103`：`#if (!defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) && defined(__CUDA_ARCH_FEAT_SM103_ALL))`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/config.h#L181)

<a id="site-c63a2baddfa31b"></a> 编译分支提到 `SM103F`：`#if (!defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) && CUDA_ARCH_FAMILY(1030))`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/config.h#L190)

<a id="site-19828ab31fb6b2"></a> 构建清单在 `sm103` 相关位置登记 `89_sm103_fp4_ultra_gemm`。这项是可生成/选择的构建对象；启动和输出需要另查。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/CMakeLists.txt#L169)

<a id="site-5f7c57bf8c4504"></a> 构建清单在 `sm103` 相关位置登记 `90_sm103_fp4_ultra_grouped_gemm`。这项是可生成/选择的构建对象；启动和输出需要另查。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/CMakeLists.txt#L170)

<a id="site-3fc97dc8d1f74d"></a> `80`。80。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/util.py#L38)

<a id="site-6da926c23502a7"></a> `86`。80。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/util.py#L38)

<a id="site-042ad69c6c25a9"></a> `89`。80。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/util.py#L38)

<a id="site-d0d8d580f750e1"></a> `90`。90。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/util.py#L38)

<a id="site-17166f9656a128"></a> 编译分支提到 `SM103`：`#ifndef COMPILE_BLACKWELL_SM103_TMA_GROUPED_GEMMS`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L126)

<a id="site-7c9f1e89a5b2cc"></a> 编译分支提到 `SM103`：`#ifndef COMPILE_BLACKWELL_SM103_TMA_GROUPED_GEMMS`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws.h#L141)

<a id="site-b5af592f3c69b5"></a> 编译分支提到 `SM103`：`#if defined(ENABLE_FP4) && defined(COMPILE_BLACKWELL_SM103_TMA_GROUPED_GEMMS)`。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws.h#L456)

<a id="site-4055bcfbd3020d"></a> 构建清单在 `sm103` 相关位置登记 `89_sm103_fp4_ultra_gemm`。这项是可生成/选择的构建对象；启动和输出需要另查。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/CMakeLists.txt#L169)

<a id="site-e0e3ddd87e5982"></a> 构建清单在 `sm103` 相关位置登记 `90_sm103_fp4_ultra_grouped_gemm`。这项是可生成/选择的构建对象；启动和输出需要另查。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/examples/CMakeLists.txt#L170)

<a id="site-ae1752ef4fda95"></a> 构建清单在 `sm103` 相关位置登记 `89_sm103_fp4_ultra_gemm`。这项是可生成/选择的构建对象；启动和输出需要另查。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/CMakeLists.txt#L169)

<a id="site-16ea331643f282"></a> 构建清单在 `sm103` 相关位置登记 `90_sm103_fp4_ultra_grouped_gemm`。这项是可生成/选择的构建对象；启动和输出需要另查。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/CMakeLists.txt#L170)

[返回PORTABLE 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-827dc408d)
